"""Polite same-host crawler: obeys robots.txt, waits between requests, parses with BeautifulSoup.

`render=True` loads pages in headless Chromium through Playwright, for sites that build
their content with JavaScript. Both libraries are imported only when used.
"""
import json, logging, time, urllib.parse, urllib.robotparser
import xml.etree.ElementTree as ET

from . import http

log = logging.getLogger("seo.crawl")


def _soup(html):
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        raise SystemExit("beautifulsoup4 is required: pip install -r requirements.txt")
    return BeautifulSoup(html, "html.parser")


def parse_page(url, status, html, headers=None, redirects=()):
    """Extracts what the technical and on-page audit needs from one HTML document."""
    s = _soup(html or "")
    meta = lambda name: (s.find("meta", attrs={"name": lambda v: v and v.lower() == name}) or {}).get("content")
    canon = s.find("link", rel=lambda v: v and "canonical" in v)
    json_ld, ld_errors = [], []
    for tag in s.find_all("script", type="application/ld+json"):
        try:
            json_ld.append(json.loads(tag.string or ""))
        except ValueError as e:
            ld_errors.append(str(e))
    links = []
    for a in s.find_all("a", href=True):
        href = urllib.parse.urljoin(url, a["href"]).split("#")[0]
        if href.startswith(("http://", "https://")):
            links.append(href)
    secure = url.startswith("https://")
    mixed = [t.get("src") for t in s.find_all(["img", "script", "iframe"], src=True) if secure and t["src"].startswith("http://")]
    h = {k.lower(): v for k, v in (headers or {}).items()}
    return {
        "url": url, "status": status, "redirects": list(redirects),
        "content_type": h.get("content-type", ""), "x_robots_tag": h.get("x-robots-tag", ""),
        "title": s.title.get_text(strip=True) if s.title else None,
        "meta_description": meta("description"), "meta_robots": meta("robots"), "viewport": meta("viewport"),
        "canonical": urllib.parse.urljoin(url, canon["href"]) if canon and canon.get("href") else None,
        "lang": s.html.get("lang") if s.html else None,
        "h1": [x.get_text(strip=True) for x in s.find_all("h1")],
        "images_without_alt": sum(1 for i in s.find_all("img") if i.get("alt") is None),     # alt="" is valid for decoration
        "json_ld_types": sorted({str(d.get("@type")) for d in json_ld if isinstance(d, dict) and d.get("@type")}),
        "json_ld_errors": ld_errors, "mixed_content": mixed,
        "word_count": len(s.get_text(" ", strip=True).split()), "links": sorted(set(links)),
    }


def _sitemap_urls(url, limit=50000):
    status, _, body, _ = http.request(url)
    if status != 200:
        return None
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        return None
    return [e.text.strip() for e in root.iter() if e.tag.endswith("loc") and e.text][:limit]


class Crawler:
    def __init__(self, delay=1.0, render=False):
        self.delay, self.render = delay, render

    def _fetch(self, url):
        if not self.render:
            status, headers, body, chain = http.request(url, attempts=2)
            return status, headers, body.decode("utf-8", "replace"), chain
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise SystemExit("--render needs Playwright: pip install playwright && python -m playwright install chromium")
        with sync_playwright() as p:
            b = p.chromium.launch()
            try:
                page = b.new_page(user_agent=http.USER_AGENT)
                r = page.goto(url, wait_until="networkidle")
                return (r.status if r else 0), (r.headers if r else {}), page.content(), []
            finally:
                b.close()

    def crawl(self, start_url, max_pages=50):
        base = urllib.parse.urlsplit(start_url)
        root = "%s://%s" % (base.scheme, base.netloc)
        rstatus, _, rbody, _ = http.request(root + "/robots.txt", attempts=2)
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(rbody.decode("utf-8", "replace").splitlines() if rstatus == 200 else [])
        sitemap_refs = (rp.site_maps() or []) if rstatus == 200 else []
        sitemaps = {u: _sitemap_urls(u) for u in (sitemap_refs or [root + "/sitemap.xml"])}

        queue, seen, pages, blocked = [start_url], {start_url}, [], []
        while queue and len(pages) < max_pages:
            url = queue.pop(0)
            if not rp.can_fetch(http.USER_AGENT, url):
                blocked.append(url); continue
            log.info("fetch %s", url)
            try:
                status, headers, html, chain = self._fetch(url)
            except Exception as e:     # one bad page must not end the crawl
                pages.append({"url": url, "status": 0, "error": str(e)}); continue
            if chain:     # audit the redirect here; the target is crawled under its own URL
                pages.append({"url": url, "status": chain[0]["status"], "redirects": chain, "final_url": chain[-1]["to"]})
                targets = [chain[-1]["to"]]
            else:
                ctype = {k.lower(): v for k, v in headers.items()}.get("content-type", "")
                page = parse_page(url, status, html if "html" in ctype or self.render else "", headers, chain)
                pages.append(page)
                targets = page["links"]
            for link in targets:
                if urllib.parse.urlsplit(link).netloc == base.netloc and link not in seen:
                    seen.add(link); queue.append(link)
            time.sleep(self.delay)
        return {"pages": pages, "blocked_by_robots": blocked, "queued_not_crawled": len(queue),
                "robots": {"url": root + "/robots.txt", "status": rstatus, "sitemaps_declared": sitemap_refs},
                "sitemaps": {u: (None if v is None else len(v)) for u, v in sitemaps.items()}}
