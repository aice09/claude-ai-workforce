"""Command line: every command prints one JSON document and stores it under --store (default .seo/)."""
import argparse, json, logging, os, sys
from dataclasses import asdict

from . import audit
from .adapters import google, thirdparty
from .adapters.crawler import Crawler
from .adapters.store import FileStore
from .domain import CAPABILITIES, STATUSES, BacklogItem, Finding, envelope, prioritize, transition
from .ports import NotConfigured, SourceError

SOURCES = {"pagespeed": "PAGESPEED_API_KEY (recommended: keyless calls often hit HTTP 429)", "search-console": "SEO_GOOGLE_ACCESS_TOKEN or GOOGLE_APPLICATION_CREDENTIALS",
           "ga4": "SEO_GOOGLE_ACCESS_TOKEN or GOOGLE_APPLICATION_CREDENTIALS", "semrush": "SEMRUSH_API_KEY", "ahrefs": "AHREFS_API_KEY"}


def _configured(src):
    if src == "pagespeed":
        return True
    if src in ("search-console", "ga4"):
        return bool(os.environ.get("SEO_GOOGLE_ACCESS_TOKEN") or os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"))
    return bool(os.environ.get(SOURCES[src].split()[0]))


def run_source(command, target, fn):
    """Runs one data source and wraps the outcome. Missing credentials give status 'unavailable', not numbers."""
    try:
        metrics, rest = fn()
        findings = rest if isinstance(rest, list) and rest and isinstance(rest[0], Finding) else []
        data = None if findings else rest
        return envelope(command, target, "ok", metrics, findings, data)
    except NotConfigured as e:
        return envelope(command, target, "unavailable", errors=["not configured: %s" % e])
    except SourceError as e:
        return envelope(command, target, "error", errors=[str(e)])


KEYS = {"PAGESPEED_API_KEY", "SEO_GOOGLE_ACCESS_TOKEN", "GOOGLE_APPLICATION_CREDENTIALS", "SEMRUSH_API_KEY", "AHREFS_API_KEY"}


def credentials_file():
    return os.environ.get("SEO_ENV_FILE") or os.path.join(os.path.expanduser("~"), ".config", "lazy-carl", "seo.env")


def load_credentials(path):
    """Reads KEY=value lines for the known keys; variables already set in the environment win."""
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            k, _, v = line.strip().removeprefix("export ").partition("=")
            if k.strip() in KEYS and v.strip() and not os.environ.get(k.strip()):
                os.environ[k.strip()] = v.strip().strip("'\"")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="seo.py", description=__doc__)
    ap.add_argument("--store", default=".seo", help="directory for reports, history and backlog (default .seo)")
    ap.add_argument("--no-save", action="store_true", help="print only, do not store the report")
    ap.add_argument("-v", "--verbose", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", help="which data sources are configured (never prints keys)")
    c = sub.add_parser("crawl", help="crawl a site and run the technical audit")
    c.add_argument("url"); c.add_argument("--max-pages", type=int, default=50)
    c.add_argument("--delay", type=float, default=1.0, help="seconds between requests (default 1)")
    c.add_argument("--render", action="store_true", help="render pages with Playwright (JavaScript sites)")
    c = sub.add_parser("pagespeed", help="Core Web Vitals: CrUX field data and Lighthouse lab data")
    c.add_argument("url"); c.add_argument("--strategy", choices=("mobile", "desktop"), default="mobile")
    c = sub.add_parser("gsc", help="Search Console performance (clicks, impressions, CTR, position)")
    c.add_argument("site", help="property, e.g. https://example.org/ or sc-domain:example.org")
    c.add_argument("--start", required=True); c.add_argument("--end", required=True)
    c.add_argument("--dimensions", default="query", help="comma-separated: query,page,country,device,date")
    c.add_argument("--limit", type=int, default=1000)
    c = sub.add_parser("ga4", help="GA4 report (sessions, users, key events)")
    c.add_argument("property_id"); c.add_argument("--start", required=True); c.add_argument("--end", required=True)
    c.add_argument("--metrics", default="sessions,totalUsers,keyEvents")
    c.add_argument("--dimensions", default="sessionDefaultChannelGroup")
    c = sub.add_parser("semrush", help="organic keywords of a domain (estimates)")
    c.add_argument("domain"); c.add_argument("--database", default="us"); c.add_argument("--limit", type=int, default=100)
    c = sub.add_parser("ahrefs", help="backlink and referring-domain counts (estimates)")
    c.add_argument("domain"); c.add_argument("--mode", default="subdomains")
    sub.add_parser("history", help="recent runs").add_argument("--limit", type=int, default=20)
    b = sub.add_parser("backlog", help="the prioritized SEO backlog")
    bs = b.add_subparsers(dest="action", required=True)
    bs.add_parser("list").add_argument("--all", action="store_true", help="include done and rejected")
    x = bs.add_parser("add")
    x.add_argument("title"); x.add_argument("--capability", required=True, choices=sorted(CAPABILITIES))
    for k in ("impact", "effort", "urgency"):
        x.add_argument("--" + k, type=int, required=True, choices=(1, 2, 3))
    x.add_argument("--evidence", required=True); x.add_argument("--no-approval", action="store_true",
                   help="only for work that changes nothing public (research, drafts)")
    x = bs.add_parser("import", help="add proposed items from a crawl report's findings"); x.add_argument("report")
    x = bs.add_parser("set"); x.add_argument("id", type=int); x.add_argument("status", choices=STATUSES)
    x.add_argument("--approved-by", default="", help="who approved; required to move an item that needs approval")
    a = ap.parse_args(argv)
    load_credentials(credentials_file())
    logging.basicConfig(level=logging.INFO if a.verbose else logging.WARNING, stream=sys.stderr,
                        format="%(levelname)s %(name)s: %(message)s")
    store = FileStore(a.store)

    if a.cmd == "status":
        out = {s: {"configured": _configured(s), "needs": n} for s, n in SOURCES.items()}
        return _print(dict(out, credentials_file={"path": credentials_file(), "exists": os.path.isfile(credentials_file())}))
    if a.cmd == "history":
        return _print(store.history(a.limit))
    if a.cmd == "backlog":
        return _backlog(a, store)

    if a.cmd == "crawl":
        crawl = Crawler(a.delay, a.render).crawl(a.url, a.max_pages)
        metrics, findings = audit.technical_audit(crawl)
        env = envelope("crawl", a.url, "ok", metrics, findings, {k: v for k, v in crawl.items() if k != "pages"} |
                       {"pages": [{k: v for k, v in p.items() if k != "links"} for p in crawl["pages"]]})
    elif a.cmd == "pagespeed":
        env = run_source("pagespeed", a.url, lambda: google.pagespeed(a.url, a.strategy))
    elif a.cmd == "gsc":
        env = run_source("gsc", a.site, lambda: google.search_console(a.site, a.start, a.end, a.dimensions.split(","), a.limit))
    elif a.cmd == "ga4":
        env = run_source("ga4", a.property_id, lambda: google.ga4(a.property_id, a.start, a.end, a.metrics.split(","), a.dimensions.split(",")))
    elif a.cmd == "semrush":
        env = run_source("semrush", a.domain, lambda: thirdparty.semrush_keywords(a.domain, a.database, a.limit))
    else:
        env = run_source("ahrefs", a.domain, lambda: thirdparty.ahrefs_backlinks(a.domain, a.mode))
    if not a.no_save:
        env["report"] = store.save_report(env).replace(os.sep, "/")
    _print(env)
    return 2 if env["status"] == "error" else 0


def _backlog(a, store):
    items = store.load_backlog()
    if a.action == "list":
        return _print([asdict(i) for i in prioritize(items) if a.all or i.status not in ("done", "rejected")])
    if a.action == "add":
        new = [BacklogItem(max([i.id for i in items] + [0]) + 1, a.title, a.capability, a.impact, a.effort, a.urgency,
                           a.evidence, requires_approval=not a.no_approval)]
    elif a.action == "import":
        with open(a.report, encoding="utf-8") as f:
            new = audit.findings_to_backlog(json.load(f)["findings"], items, a.report.replace(os.sep, "/"))
    else:
        item = next((i for i in items if i.id == a.id), None)
        if not item:
            raise SystemExit("no backlog item %d" % a.id)
        try:
            transition(item, a.status, a.approved_by)
        except ValueError as e:
            raise SystemExit(str(e))
        new = []
    store.save_backlog(items + new)
    return _print([asdict(i) for i in new] if a.action != "set" else asdict(item))


def _print(obj):
    json.dump(obj, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0
