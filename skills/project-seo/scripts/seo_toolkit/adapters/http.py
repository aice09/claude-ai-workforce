"""HTTP with retries, backoff and logging. Standard library only."""
import json, logging, time, urllib.error, urllib.request

from ..ports import SourceError

log = logging.getLogger("seo.http")
USER_AGENT = "lazy-carl-seo-audit/1.7 (+https://github.com/aice09/lazy-carl)"
RETRY_STATUS = {429, 500, 502, 503, 504}


class _Recorder(urllib.request.HTTPRedirectHandler):
    def __init__(self):
        self.chain = []

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.chain.append({"status": code, "from": req.full_url, "to": newurl})
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def request(url, data=None, headers=None, method=None, timeout=30, attempts=3, backoff=1.0):
    """Returns (status, headers, body bytes, redirect chain). HTTP 4xx other than 429 is returned, not raised."""
    hdrs = {"User-Agent": USER_AGENT, **(headers or {})}
    for n in range(1, attempts + 1):
        rec = _Recorder()
        opener = urllib.request.build_opener(rec)
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
        try:
            with opener.open(req, timeout=timeout) as r:
                return r.status, dict(r.headers), r.read(), rec.chain
        except urllib.error.HTTPError as e:
            with e:
                body = e.read() or b""
            if e.code not in RETRY_STATUS or n == attempts:
                return e.code, dict(e.headers or {}), body, rec.chain
            reason = "HTTP %d" % e.code
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if n == attempts:
                raise SourceError("%s: %s" % (url.split("?")[0], getattr(e, "reason", e)))
            reason = str(getattr(e, "reason", e))
        wait = backoff * 2 ** (n - 1)
        log.warning("%s: %s, retry %d/%d in %.1fs", url.split("?")[0], reason, n, attempts - 1, wait)
        time.sleep(wait)


def json_call(url, body=None, token=None, method=None, **kw):
    """JSON request; raises SourceError on a non-2xx answer. The URL is logged without its query (keys live there)."""
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None
    if body is not None:
        data, headers["Content-Type"] = json.dumps(body).encode(), "application/json"
    status, _, raw, _ = request(url, data=data, headers=headers, method=method, **kw)
    if not 200 <= status < 300:
        raise SourceError("%s answered HTTP %d: %s" % (url.split("?")[0], status, raw[:300].decode("utf-8", "replace")))
    try:
        return json.loads(raw or b"{}")
    except ValueError:
        raise SourceError("%s answered HTTP %d with a body that is not JSON" % (url.split("?")[0], status))
