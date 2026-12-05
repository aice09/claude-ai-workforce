"""File store in the target project (default `.seo/`): reports, an execution history and the backlog.

    .seo/reports/<timestamp>-<command>.json   one envelope per run
    .seo/history.jsonl                        one line per run
    .seo/backlog.json                         the prioritized SEO backlog

Plain JSON, so it diffs in git and any agent or tool can read it. Holds no credentials.
Reports and history can hold private analytics, so a `.seo/.gitignore` keeps them out of git
by default; the backlog is committed. Edit that file to change it per project.
"""
import datetime, json, os
from dataclasses import asdict

from ..domain import BacklogItem


class FileStore:
    def __init__(self, root=".seo"):
        self.root = root

    def _path(self, *p):
        return os.path.join(self.root, *p)

    def _write(self, path, text):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        ignore = self._path(".gitignore")
        if not os.path.exists(ignore):
            with open(ignore, "w", encoding="utf-8", newline="\n") as f:
                f.write("# private analytics stay out of git; the backlog is committed\nreports/\nhistory.jsonl\n")
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.replace(tmp, path)     # a crash mid-write never leaves a half-written backlog

    def save_report(self, env):
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        path = self._path("reports", "%s-%s.json" % (stamp, env["command"]))
        self._write(path, json.dumps(env, indent=2) + "\n")
        line = {k: env[k] for k in ("generated_at", "command", "target", "status")}
        line.update(report=os.path.relpath(path, self.root).replace(os.sep, "/"), errors=env["errors"][:3])
        with open(self._path("history.jsonl"), "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(line) + "\n")
        return path

    def history(self, limit=20):
        p = self._path("history.jsonl")
        if not os.path.isfile(p):
            return []
        with open(p, encoding="utf-8") as f:
            return [json.loads(x) for x in f.read().splitlines() if x.strip()][-limit:]

    def load_backlog(self):
        p = self._path("backlog.json")
        if not os.path.isfile(p):
            return []
        with open(p, encoding="utf-8") as f:
            return [BacklogItem(**d) for d in json.load(f)]

    def save_backlog(self, items):
        self._write(self._path("backlog.json"), json.dumps([asdict(i) for i in items], indent=2) + "\n")
