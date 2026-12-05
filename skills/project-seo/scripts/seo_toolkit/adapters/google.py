"""Google data sources: PageSpeed Insights, Search Console and GA4 Data API.

Credentials (never printed or stored):
  PAGESPEED_API_KEY               recommended; keyless calls share one daily quota and often get HTTP 429
  SEO_GOOGLE_ACCESS_TOKEN         an OAuth access token, e.g. from `gcloud auth print-access-token`
  GOOGLE_APPLICATION_CREDENTIALS  or a service-account JSON file (needs `pip install google-auth requests`);
                                  add the account as a user of the Search Console property / GA4 property
"""
import os, urllib.parse

from ..domain import MEASURED, UNAVAILABLE, Finding, Metric
from ..ports import NotConfigured, SourceError
from . import http

SCOPES = {"gsc": "https://www.googleapis.com/auth/webmasters.readonly",
          "ga4": "https://www.googleapis.com/auth/analytics.readonly"}


def access_token(scope):
    if os.environ.get("SEO_GOOGLE_ACCESS_TOKEN"):
        return os.environ["SEO_GOOGLE_ACCESS_TOKEN"]
    path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if not path:
        raise NotConfigured("set SEO_GOOGLE_ACCESS_TOKEN or GOOGLE_APPLICATION_CREDENTIALS")
    try:
        from google.auth.exceptions import GoogleAuthError
        from google.auth.transport.requests import Request
        from google.oauth2 import service_account
    except ImportError:
        raise NotConfigured("GOOGLE_APPLICATION_CREDENTIALS needs: pip install google-auth requests")
    try:
        creds = service_account.Credentials.from_service_account_file(path, scopes=[scope])
        creds.refresh(Request())
    except (ValueError, OSError, GoogleAuthError) as e:     # e.g. a gcloud user-credentials file, not a service account
        raise SourceError("GOOGLE_APPLICATION_CREDENTIALS is not a usable service-account file: %s" % type(e).__name__)
    return creds.token


# ------------------------------------------------------------------ PageSpeed Insights

FIELD = {"LARGEST_CONTENTFUL_PAINT_MS": ("LCP", "ms", 1), "INTERACTION_TO_NEXT_PAINT": ("INP", "ms", 1),
         "CUMULATIVE_LAYOUT_SHIFT_SCORE": ("CLS", "", 100), "FIRST_CONTENTFUL_PAINT_MS": ("FCP", "ms", 1),
         "EXPERIMENTAL_TIME_TO_FIRST_BYTE": ("TTFB", "ms", 1)}
LAB = {"largest-contentful-paint": ("lab LCP", "ms"), "cumulative-layout-shift": ("lab CLS", ""),
       "total-blocking-time": ("lab TBT", "ms"), "speed-index": ("lab Speed Index", "ms")}


def parse_pagespeed(resp, url, strategy):
    """Field data (real Chrome users, CrUX) and lab data (one simulated Lighthouse run) are kept apart."""
    metrics, findings = [], []
    field = (resp.get("loadingExperience") or {}).get("metrics") or {}
    for key, (name, unit, div) in FIELD.items():
        m = field.get(key)
        if m and "percentile" in m:
            metrics.append(Metric("%s p75 (%s)" % (name, strategy), m["percentile"] / div, MEASURED,
                                  "crux-field", unit, "category " + m.get("category", "?")))
            if m.get("category") in ("SLOW", "AVERAGE") and name in ("LCP", "INP", "CLS"):
                findings.append(Finding("cwv-" + name.lower(), "high" if m["category"] == "SLOW" else "medium", "technical",
                                        "%s is rated %s for real users on %s" % (name, m["category"], strategy), url,
                                        "CrUX p75 = %s%s" % (m["percentile"] / div, unit)))
        else:
            metrics.append(Metric("%s p75 (%s)" % (name, strategy), None, UNAVAILABLE, "crux-field", unit,
                                  "no field data for this URL or origin"))
    lh = resp.get("lighthouseResult") or {}
    perf = ((lh.get("categories") or {}).get("performance") or {}).get("score")
    if perf is not None:
        metrics.append(Metric("lab performance score (%s)" % strategy, round(perf * 100), MEASURED, "lighthouse-lab", "/100",
                              "one simulated run; varies between runs"))
    for key, (name, unit) in LAB.items():
        a = (lh.get("audits") or {}).get(key) or {}
        if "numericValue" in a:
            metrics.append(Metric("%s (%s)" % (name, strategy), round(a["numericValue"], 3), MEASURED, "lighthouse-lab", unit))
    return metrics, findings


def pagespeed(url, strategy="mobile"):
    q = {"url": url, "strategy": strategy, "category": "performance"}
    if os.environ.get("PAGESPEED_API_KEY"):
        q["key"] = os.environ["PAGESPEED_API_KEY"]
    resp = http.json_call("https://www.googleapis.com/pagespeedonline/v5/runPagespeed?" + urllib.parse.urlencode(q), timeout=120)
    return parse_pagespeed(resp, url, strategy)


# ------------------------------------------------------------------ Search Console

def search_console(site, start, end, dimensions=("query",), row_limit=1000):
    """Totals come from a query without dimensions, so they match Search Console's own numbers."""
    token = access_token(SCOPES["gsc"])
    api = "https://www.googleapis.com/webmasters/v3/sites/%s/searchAnalytics/query" % urllib.parse.quote(site, safe="")
    base = {"startDate": start, "endDate": end}
    totals = (http.json_call(api, base, token).get("rows") or [{}])[0]
    rows = http.json_call(api, dict(base, dimensions=list(dimensions), rowLimit=row_limit), token).get("rows") or []
    src = "search-console"
    metrics = [Metric("clicks", totals.get("clicks", 0), MEASURED, src),
               Metric("impressions", totals.get("impressions", 0), MEASURED, src),
               Metric("ctr", round(totals.get("ctr", 0), 4), MEASURED, src, "ratio"),
               Metric("average position", round(totals.get("position", 0), 1), MEASURED, src, "",
                      "impression-weighted average across all queries")]
    data = [dict(zip(dimensions, r.get("keys", [])), clicks=r.get("clicks"), impressions=r.get("impressions"),
                 ctr=r.get("ctr"), position=r.get("position")) for r in rows]
    return metrics, data


# ------------------------------------------------------------------ GA4

def ga4(property_id, start, end, metrics=("sessions", "totalUsers", "keyEvents"), dimensions=("sessionDefaultChannelGroup",)):
    token = access_token(SCOPES["ga4"])
    body = {"dateRanges": [{"startDate": start, "endDate": end}], "metrics": [{"name": m} for m in metrics],
            "dimensions": [{"name": d} for d in dimensions], "metricAggregations": ["TOTAL"]}
    resp = http.json_call("https://analyticsdata.googleapis.com/v1beta/properties/%s:runReport" % property_id, body, token)
    names = [h["name"] for h in resp.get("metricHeaders", [])]
    dnames = [h["name"] for h in resp.get("dimensionHeaders", [])]
    totals = (resp.get("totals") or [{}])[0].get("metricValues") or []
    out = [Metric("total " + n, _num(v.get("value")), MEASURED, "ga4") for n, v in zip(names, totals)]
    data = [dict(zip(dnames, [d.get("value") for d in r.get("dimensionValues", [])]),
                 **{n: _num(v.get("value")) for n, v in zip(names, r.get("metricValues", []))}) for r in resp.get("rows", [])]
    return out, data


def _num(v):
    try:
        f = float(v)
        return int(f) if f.is_integer() else f
    except (TypeError, ValueError):
        return v
