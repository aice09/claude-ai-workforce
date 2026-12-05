"""Application services: the technical audit over a crawl, and turning findings into backlog items."""
from collections import defaultdict

from .domain import MEASURED, BacklogItem, Finding, Metric

# severity -> (impact, urgency); effort is a default the agent adjusts once it knows the site's stack
WEIGHT = {"critical": (3, 3), "high": (3, 2), "medium": (2, 2), "low": (1, 1)}


def technical_audit(crawl):
    f, pages = [], [p for p in crawl["pages"] if p.get("status")]
    add = lambda rule, sev, msg, url="", ev="": f.append(Finding(rule, sev, "technical" if rule != "img-alt" else "content", msg, url, ev))

    rb = crawl["robots"]
    if rb["status"] >= 500:
        add("robots-5xx", "critical", "robots.txt answers %d; search engines may stop crawling the site" % rb["status"], rb["url"])
    elif rb["status"] != 200:
        add("robots-missing", "low", "No robots.txt (HTTP %d); everything is crawlable and no sitemap is declared" % rb["status"], rb["url"])
    if not any(crawl["sitemaps"].values()):
        add("sitemap-missing", "medium", "No readable XML sitemap found", ev=", ".join(crawl["sitemaps"]) or "none declared")

    for p in crawl["pages"]:
        u, st = p["url"], p.get("status", 0)
        if not st:
            add("fetch-error", "high", "Page could not be fetched: %s" % p.get("error", "?"), u); continue
        if st >= 500:
            add("http-5xx", "critical", "Server error %d" % st, u)
        elif st >= 400:
            add("http-4xx", "high", "Broken page %d linked from the site" % st, u)
        if len(p["redirects"]) > 1:
            add("redirect-chain", "medium", "%d redirects before the final URL" % len(p["redirects"]), u,
                " -> ".join([p["redirects"][0]["from"]] + [r["to"] for r in p["redirects"]]))
        if st >= 300 or "html" not in p.get("content_type", "html"):
            continue
        robots = ("%s %s" % (p.get("meta_robots") or "", p.get("x_robots_tag") or "")).lower()
        if "noindex" in robots:
            add("noindex", "high", "Page is set to noindex; confirm this is intended", u, robots.strip())
        if not p["title"]:
            add("title-missing", "high", "Missing <title>", u)
        if not p["meta_description"]:
            add("description-missing", "low", "Missing meta description", u)
        if not p["h1"]:
            add("h1-missing", "medium", "No <h1>", u)
        elif len(p["h1"]) > 1:
            add("h1-multiple", "low", "%d <h1> elements" % len(p["h1"]), u)
        if not p["canonical"]:
            add("canonical-missing", "low", "No canonical link", u)
        elif p["canonical"].rstrip("/") != u.rstrip("/"):
            add("canonical-other", "low", "Canonical points to another URL; confirm it is intended", u, p["canonical"])
        if not p["viewport"]:
            add("viewport-missing", "medium", "No viewport meta tag (mobile rendering)", u)
        if not p["lang"]:
            add("lang-missing", "low", "No lang attribute on <html>", u)
        if p["images_without_alt"]:
            add("img-alt", "low", "%d images without an alt attribute" % p["images_without_alt"], u)
        if p["json_ld_errors"]:
            add("jsonld-invalid", "medium", "Structured data (JSON-LD) does not parse", u, p["json_ld_errors"][0])
        if p["mixed_content"]:
            add("mixed-content", "high", "HTTPS page loads HTTP resources", u, ", ".join(p["mixed_content"][:3]))

    for key, rule in (("title", "title-duplicate"), ("meta_description", "description-duplicate")):
        groups = defaultdict(list)
        for p in pages:
            if p.get(key) and p["status"] < 300:
                groups[p[key]].append(p["url"])
        for text, urls in groups.items():
            if len(urls) > 1:
                add(rule, "medium" if key == "title" else "low", "%d pages share the same %s" % (len(urls), key.replace("_", " ")),
                    urls[0], "%r on %s" % (text[:80], ", ".join(urls[:5])))

    ok = sum(1 for p in pages if p["status"] < 300)
    metrics = [Metric("pages crawled", len(crawl["pages"]), MEASURED, "crawler"),
               Metric("pages answering 2xx", ok, MEASURED, "crawler"),
               Metric("urls blocked by robots.txt", len(crawl["blocked_by_robots"]), MEASURED, "crawler"),
               Metric("urls left in queue", crawl["queued_not_crawled"], MEASURED, "crawler", "",
                      "raise --max-pages for a full crawl")]
    return metrics, f


def findings_to_backlog(findings, existing, report_path):
    """One proposed item per rule, with every affected URL as evidence. Skips rules already open in the backlog."""
    by_rule = defaultdict(list)
    for x in findings:
        by_rule[(x["rule"], x["severity"], x["capability"])].append(x)
    open_titles = {i.title for i in existing if i.status not in ("done", "rejected")}
    next_id = max([i.id for i in existing] + [0]) + 1
    new = []
    for (rule, sev, cap), xs in sorted(by_rule.items(), key=lambda kv: -WEIGHT[kv[0][1]][0]):
        title = "Fix %s (%d)" % (rule, len(xs))
        if any(t.startswith("Fix %s (" % rule) for t in open_titles):
            continue
        impact, urgency = WEIGHT[sev]
        urls = [x["url"] for x in xs if x["url"]]
        evidence = "%s: %s. Report %s; URLs: %s" % (sev, xs[0]["message"], report_path, ", ".join(urls[:10]) or "site-wide")
        new.append(BacklogItem(next_id, title, cap, impact, 2, urgency, evidence))
        next_id += 1
    return new
