"""Third-party SEO data: Semrush and Ahrefs. Used only when their keys are set.

Everything these tools return is their own model of the web (search volume, rank tracking,
link index), so every value is reported with provenance "estimate", never "measured".

  SEMRUSH_API_KEY   Semrush Analytics API (units are billed per line returned)
  AHREFS_API_KEY    Ahrefs API v3 (Bearer token)

To add another provider, write one function here that returns (metrics, data) and raises
NotConfigured without its key, then add a sub-command in cli.py.
"""
import csv, datetime, io, os, urllib.parse

from ..domain import ESTIMATE, Metric
from ..ports import NotConfigured, SourceError
from . import http


def _key(name):
    if not os.environ.get(name):
        raise NotConfigured("set " + name)
    return os.environ[name]


def parse_semrush_csv(text):
    if text.startswith("ERROR"):
        raise SourceError("Semrush: " + text.strip()[:200])
    return list(csv.DictReader(io.StringIO(text), delimiter=";"))


def semrush_keywords(domain, database="us", limit=100):
    """Organic keywords the domain ranks for, by Semrush's index."""
    q = {"type": "domain_organic", "key": _key("SEMRUSH_API_KEY"), "domain": domain, "database": database,
         "display_limit": limit, "export_columns": "Ph,Po,Nq,Cp,Ur,Tr", "display_sort": "tr_desc"}
    status, _, body, _ = http.request("https://api.semrush.com/?" + urllib.parse.urlencode(q))
    if status != 200:
        raise SourceError("Semrush answered HTTP %d" % status)
    rows = parse_semrush_csv(body.decode("utf-8", "replace"))
    note = "Semrush %s database; volumes and positions are Semrush estimates" % database
    return [Metric("keywords returned", len(rows), ESTIMATE, "semrush", "", note)], rows


def ahrefs_backlinks(domain, mode="subdomains"):
    """Backlink and referring-domain counts from the Ahrefs index."""
    q = {"target": domain, "mode": mode, "date": datetime.date.today().isoformat()}
    resp = http.json_call("https://api.ahrefs.com/v3/site-explorer/backlinks-stats?" + urllib.parse.urlencode(q),
                          token=_key("AHREFS_API_KEY"))
    m = resp.get("metrics") or {}
    out = [Metric(k.replace("_", " "), v, ESTIMATE, "ahrefs", "", "Ahrefs index, mode " + mode)
           for k, v in m.items() if isinstance(v, (int, float))]
    return out, resp
