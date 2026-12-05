"""Tests for the SEO toolkit in skills/project-seo/scripts. No external network: the crawl runs against a local server."""
import io, json, os, sys, tempfile, threading, unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "skills", "project-seo", "scripts"))
from seo_toolkit import audit, cli, domain  # noqa: E402
from seo_toolkit.adapters import google, thirdparty  # noqa: E402
from seo_toolkit.adapters.store import FileStore  # noqa: E402
from seo_toolkit.ports import SourceError  # noqa: E402

try:
    import bs4  # noqa: F401
    HAVE_BS4 = True
except ImportError:
    HAVE_BS4 = False

NO_CREDS = {k: "" for k in ("SEO_GOOGLE_ACCESS_TOKEN", "GOOGLE_APPLICATION_CREDENTIALS", "SEMRUSH_API_KEY", "AHREFS_API_KEY")}


def run(*argv):
    with redirect_stdout(io.StringIO()) as out:
        try:
            rc = cli.main(list(argv))
        except SystemExit as e:
            rc = e.code
    return rc, out.getvalue()


class Domain(unittest.TestCase):
    def test_metric_provenance_is_enforced(self):
        with self.assertRaises(ValueError):
            domain.Metric("clicks", 10, "guess", "gsc")
        with self.assertRaises(ValueError):
            domain.Metric("clicks", 10, domain.UNAVAILABLE, "gsc")     # unavailable must not carry a number

    def test_prioritize_by_impact_urgency_and_effort(self):
        mk = lambda i, imp, eff, urg: domain.BacklogItem(i, "t%d" % i, "technical", imp, eff, urg, "evidence")
        order = [i.id for i in domain.prioritize([mk(1, 1, 3, 1), mk(2, 3, 1, 3), mk(3, 3, 3, 3), mk(4, 2, 1, 2)])]
        self.assertEqual(order, [2, 4, 3, 1])

    def test_item_needs_evidence_and_approval(self):
        with self.assertRaises(ValueError):
            domain.BacklogItem(1, "t", "content", 2, 2, 2, "  ")
        item = domain.BacklogItem(1, "t", "content", 2, 2, 2, "query data")
        with self.assertRaises(ValueError):
            domain.transition(item, "in_progress")
        domain.transition(item, "approved", "owner")
        self.assertEqual((item.status, item.owner), ("approved", "owner"))
        domain.transition(item, "done")     # already approved: no second approval needed


class Sources(unittest.TestCase):
    def test_missing_credentials_are_unavailable_not_numbers(self):
        with mock.patch.dict(os.environ, dict(NO_CREDS, SEO_ENV_FILE="no-such-file")), tempfile.TemporaryDirectory() as d:
            for argv in (["gsc", "sc-domain:example.org", "--start", "2026-11-01", "--end", "2026-11-30"],
                         ["ga4", "123", "--start", "2026-11-01", "--end", "2026-11-30"], ["semrush", "example.org"], ["ahrefs", "example.org"]):
                rc, out = run("--store", d, *argv)
                env = json.loads(out)
                self.assertEqual((rc, env["status"], env["metrics"]), (0, "unavailable", []), argv)
            self.assertEqual(len(FileStore(d).history()), 4)
            with open(os.path.join(d, ".gitignore"), encoding="utf-8") as f:
                self.assertIn("reports/", f.read())

    def test_credentials_file_fills_only_known_unset_keys(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, dict(NO_CREDS, AHREFS_API_KEY="from-env")):
            p = os.path.join(d, "seo.env")
            with open(p, "w", encoding="utf-8") as f:
                f.write("# comment\nexport SEMRUSH_API_KEY='abc'\nAHREFS_API_KEY=from-file\nPATH=/evil\n")
            path_before = os.environ["PATH"]
            cli.load_credentials(p)
            self.assertEqual((os.environ["SEMRUSH_API_KEY"], os.environ["AHREFS_API_KEY"], os.environ["PATH"]),
                             ("abc", "from-env", path_before))

    def test_pagespeed_separates_field_and_lab_data(self):
        resp = {"loadingExperience": {"metrics": {
                    "LARGEST_CONTENTFUL_PAINT_MS": {"percentile": 4100, "category": "SLOW"},
                    "CUMULATIVE_LAYOUT_SHIFT_SCORE": {"percentile": 5, "category": "FAST"}}},
                "lighthouseResult": {"categories": {"performance": {"score": 0.42}},
                                     "audits": {"total-blocking-time": {"numericValue": 812.4}}}}
        metrics, findings = google.parse_pagespeed(resp, "https://example.org/", "mobile")
        by = {m.name: m for m in metrics}
        self.assertEqual(by["CLS p75 (mobile)"].value, 0.05)     # PSI reports CLS x100
        self.assertEqual(by["INP p75 (mobile)"].provenance, domain.UNAVAILABLE)
        self.assertEqual(by["lab performance score (mobile)"].source, "lighthouse-lab")
        self.assertEqual([(f.rule, f.severity) for f in findings], [("cwv-lcp", "high")])

    def test_search_console_totals_come_from_an_undimensioned_query(self):
        calls = []
        def fake(url, body=None, token=None, **kw):
            calls.append(body)
            if "dimensions" not in body:
                return {"rows": [{"clicks": 120, "impressions": 4000, "ctr": 0.03, "position": 11.24}]}
            return {"rows": [{"keys": ["seo agent", "https://example.org/a"], "clicks": 7, "impressions": 90, "ctr": 0.08, "position": 4.2}]}
        with mock.patch.dict(os.environ, dict(NO_CREDS, SEO_GOOGLE_ACCESS_TOKEN="t")), mock.patch.object(google.http, "json_call", fake):
            metrics, rows = google.search_console("sc-domain:example.org", "2026-11-01", "2026-11-30", ["query", "page"])
        self.assertEqual({m.name: m.value for m in metrics}, {"clicks": 120, "impressions": 4000, "ctr": 0.03, "average position": 11.2})
        self.assertEqual(rows[0]["query"], "seo agent")
        self.assertEqual(calls[1]["dimensions"], ["query", "page"])

    def test_ga4_totals_and_rows(self):
        resp = {"dimensionHeaders": [{"name": "sessionDefaultChannelGroup"}], "metricHeaders": [{"name": "sessions"}, {"name": "keyEvents"}],
                "rows": [{"dimensionValues": [{"value": "Organic Search"}], "metricValues": [{"value": "300"}, {"value": "12.5"}]}],
                "totals": [{"metricValues": [{"value": "900"}, {"value": "30"}]}]}
        with mock.patch.dict(os.environ, dict(NO_CREDS, SEO_GOOGLE_ACCESS_TOKEN="t")), mock.patch.object(google.http, "json_call", lambda *a, **k: resp):
            metrics, rows = google.ga4("123", "2026-11-01", "2026-11-30", ["sessions", "keyEvents"])
        self.assertEqual([(m.name, m.value) for m in metrics], [("total sessions", 900), ("total keyEvents", 30)])
        self.assertEqual(rows, [{"sessionDefaultChannelGroup": "Organic Search", "sessions": 300, "keyEvents": 12.5}])

    def test_non_json_answer_is_a_source_error(self):
        with mock.patch.object(google.http, "request", lambda *a, **k: (200, {}, b"<html>", [])):
            with self.assertRaises(SourceError):
                google.http.json_call("https://example.org/api?key=k")

    def test_semrush_csv_is_parsed_and_errors_raise(self):
        rows = thirdparty.parse_semrush_csv("Keyword;Position;Search Volume\nseo agent;4;880\n")
        self.assertEqual(rows, [{"Keyword": "seo agent", "Position": "4", "Search Volume": "880"}])
        with self.assertRaises(SourceError):
            thirdparty.parse_semrush_csv("ERROR 50 :: NOTHING FOUND")


SITE = {
    "/robots.txt": (200, "text/plain", "User-agent: *\nDisallow: /private\nSitemap: {root}/sitemap.xml\n"),
    "/sitemap.xml": (200, "application/xml", '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{root}/</loc></url></urlset>'),
    "/": (200, "text/html", '<html lang="en"><head><title>Home</title><meta name="description" content="d">'
          '<meta name="viewport" content="width=device-width"><link rel="canonical" href="{root}/"></head>'
          '<body><h1>Home</h1><a href="/a">a</a><a href="/old">old</a><a href="/private/x">p</a><a href="/missing">m</a></body></html>'),
    "/a": (200, "text/html", '<html><head><title>Home</title><meta name="robots" content="noindex">'
           '<script type="application/ld+json">{{bad json</script></head><body><img src="x.png"><h1>A</h1><h1>B</h1></body></html>'),
    "/old": (301, None, "/old2"),
    "/old2": (301, None, "/a"),
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        root = "http://%s:%d" % self.server.server_address
        status, ctype, body = SITE.get(self.path, (404, "text/html", "<title>404</title>"))
        self.send_response(status)
        if ctype is None:
            self.send_header("Location", root + body); body = ""
        else:
            self.send_header("Content-Type", ctype)
        self.end_headers()
        self.wfile.write(body.format(root=root).encode())

    def log_message(self, *a):
        pass


@unittest.skipUnless(HAVE_BS4, "beautifulsoup4 not installed (pip install -r skills/project-seo/scripts/requirements.txt)")
class Crawl(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.root = "http://127.0.0.1:%d" % cls.srv.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def test_crawl_audit_and_backlog_import(self):
        with tempfile.TemporaryDirectory() as d:
            rc, out = run("--store", d, "crawl", self.root + "/", "--delay", "0")
            env = json.loads(out)
            self.assertEqual((rc, env["status"]), (0, "ok"))
            rules = {(f["rule"], f["url"].replace(self.root, "")) for f in env["findings"]}
            for expected in [("http-4xx", "/missing"), ("redirect-chain", "/old"), ("noindex", "/a"), ("jsonld-invalid", "/a"),
                             ("h1-multiple", "/a"), ("img-alt", "/a"), ("description-missing", "/a"), ("title-duplicate", "/")]:
                self.assertIn(expected, rules)
            self.assertNotIn("sitemap-missing", {r for r, _ in rules})
            self.assertEqual({r for r, u in rules if u == "/old"}, {"redirect-chain"})     # the target is not audited twice
            dup = next(f for f in env["findings"] if f["rule"] == "title-duplicate")
            self.assertEqual(dup["message"], "2 pages share the same title")
            self.assertIn(self.root + "/private/x", env["data"]["blocked_by_robots"])
            self.assertTrue(all(m["provenance"] == "measured" for m in env["metrics"]))

            rc, out = run("--store", d, "backlog", "import", env["report"])
            added = json.loads(out)
            self.assertTrue(added and all(i["status"] == "proposed" and i["requires_approval"] for i in added))
            self.assertEqual(json.loads(run("--store", d, "backlog", "import", env["report"])[1]), [])   # no duplicates
            listed = json.loads(run("--store", d, "backlog", "list")[1])
            self.assertEqual([i["score"] for i in listed], sorted((i["score"] for i in listed), reverse=True))


if __name__ == "__main__":
    unittest.main()
