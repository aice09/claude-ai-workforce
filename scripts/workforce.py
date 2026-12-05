#!/usr/bin/env python3
"""lazy-carl (Claude AI Workforce Operating System): validate the repository and synchronize it with ~/.claude.

Standard library only, so it runs the same on Linux, macOS and Windows.

    workforce.py validate            check the repository (used by CI)
    workforce.py catalog [--check]   regenerate docs/workforce/agent-catalog.md and .claude-plugin/*.json
    workforce.py status              compare the repository with the local install
    workforce.py install [--yes] [--dry-run]
    workforce.py update  [--yes]     git pull --ff-only, then install
    workforce.py publish             copy approved local edits into a new branch here
    workforce.py backup              archive the managed local files
    workforce.py restore ARCHIVE [--yes]

The local directory is $CLAUDE_CONFIG_DIR, or ~/.claude.
"""
import argparse, datetime, difflib, hashlib, json, os, platform, re, subprocess, sys, tarfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")
STATE = os.path.join("workforce", ".installed.json")
GROUPS = ["executive", "management", "architecture", "engineering", "platform", "sre",
          "security", "qa", "ai-data", "specialized", "specialized/servicenow"]
MODELS = {"opus", "sonnet", "haiku", "fable", "inherit"}
MODEL_ID = re.compile(r"^claude-[a-z0-9-]+$")
TOOLS = {"Read", "Grep", "Glob", "Edit", "Write", "Bash", "WebSearch", "WebFetch", "NotebookEdit"}
AGENT_FIELDS = {"name", "description", "model", "tools", "color"}
SKILL_FIELDS = {"name", "description", "argument-hint", "disable-model-invocation", "user-invocable", "allowed-tools"}
# Directories and files of the local install that backup/restore cover. Never credentials.
MANAGED = ["agents", "skills", "commands", "templates", "hooks", "workforce", "workforce-docs", "rules", "lazy-carl", "CLAUDE.md", "settings.json"]
NEVER = (".credentials", "credentials", ".env", "projects", "sessions", "history.jsonl", "plugins", "mcp")
FORBIDDEN = [
    ("private IPv4 address", re.compile(r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b")),
    ("home directory path", re.compile(r"(?:/home/|/Users/|C:\\Users\\)[A-Za-z0-9._-]+")),
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com)[A-Za-z0-9-]+\.[A-Za-z]{2,}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}")),
    ("API key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("AWS key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("inline secret", re.compile(r"(?i)\b(?:password|secret|token|api[_-]?key)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]")),
]
TEXT_EXT = (".md", ".py", ".sh", ".ps1", ".yml", ".yaml", ".json", ".tsv", ".txt", ".snippet")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def sha(data):
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def frontmatter(text):
    """Returns (fields, error). Flat `key: value` frontmatter only, which is all Claude Code needs here."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, "no frontmatter"
    out = {}
    for line in m.group(1).splitlines():
        k = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if not k:
            return None, "frontmatter line is not `key: value`: %r" % line
        v = k.group(2).strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1]
        elif ": " in v:
            return None, "value of %r contains ': ' and must be quoted" % k.group(1)
        if k.group(1) in out:
            return None, "duplicate field %r" % k.group(1)
        out[k.group(1)] = v
    return out, None


def walk(top):
    for d, dirs, files in os.walk(top):
        dirs[:] = sorted(x for x in dirs if x not in (".git", "site", "__pycache__", ".venv"))
        for f in sorted(files):
            yield os.path.join(d, f)


def agent_files():
    for g in GROUPS:
        gd = os.path.join(REPO, "agents", g)
        if os.path.isdir(gd):
            for f in sorted(os.listdir(gd)):
                if f.endswith(".md") and f != "README.md":
                    yield g, os.path.join(gd, f)


def version():
    return read(os.path.join(REPO, "VERSION")).strip()


def install_map():
    rows = []
    for line in read(os.path.join(REPO, "install-map.tsv")).splitlines():
        if line.strip() and not line.startswith("#"):
            dest, srcs = line.split("\t")
            rows.append((dest.strip(), [s.strip() for s in srcs.split(",")]))
    return rows


def plan():
    """Everything the installer manages: {local relative path: (content, [repo sources])}."""
    out = {}
    def add(dest, srcs):
        assert dest not in out, "two sources install to %s" % dest
        out[dest] = ("\n".join(read(os.path.join(REPO, s)) for s in srcs), srcs)
    for _, p in agent_files():
        rel = os.path.relpath(p, REPO).replace(os.sep, "/")
        add(rel, [rel])     # same department folders locally as in the repository
    for top in ("skills", "commands", "templates", "rules"):
        for p in walk(os.path.join(REPO, top)):
            rel = os.path.relpath(p, REPO).replace(os.sep, "/")
            if os.path.basename(p) != "README.md" or top == "templates":
                add(rel, [rel])
    add("hooks/approval-gate.py", ["hooks/approval-gate.py"])
    add("hooks/lazy_carl_policy.py", ["hooks/lazy_carl_policy.py"])     # CEO Mode policy, imported by the gate     # hooks.json is the plugin's wiring; settings are never written
    for dest, srcs in install_map():
        add(dest, srcs)
    return out


# ---------------------------------------------------------------- validate

def catalog_text():
    rows = {}
    for g, p in agent_files():
        d, _ = frontmatter(read(p))
        rows.setdefault(g, []).append(d)
    n = sum(len(v) for v in rows.values())
    out = ["# Agent catalog", "",
           "Generated from `agents/` by `scripts/workforce.py catalog`. Do not edit by hand.", "",
           "- **Total agents:** %d" % n,
           "- **Who handles which task:** [agent-matrix.md](agent-matrix.md)",
           "- **Model tiers:** [model-selection.md](../models/model-selection.md)", ""]
    for g in GROUPS:
        if g not in rows:
            continue
        out += ["## %s" % g, "", "| Agent | Model | Tools | Responsibility |", "|---|---|---|---|"]
        out += ["| `%s` | `%s` | `%s` | %s |" % (d["name"], d["model"], d["tools"], d["description"]) for d in rows[g]]
        out.append("")
    return "\n".join(out)


def plugin_texts():
    """The Claude Code plugin and marketplace manifests, generated: {repo path: text}."""
    desc = "Claude AI Workforce Operating System: specialist agents and project skills for Claude Code."
    owner = {"name": "aice09", "url": "https://github.com/aice09"}
    plugin = {"name": "lazy-carl", "version": version(), "description": desc, "author": owner,
              "homepage": "https://aice09.github.io/lazy-carl/", "repository": "https://github.com/aice09/lazy-carl",
              "license": "MIT", "icon": "./docs/assets/lazy-carl-logo.png", "keywords": ["agents", "subagents", "workforce", "project-management"],
              # listed one by one: a plugin names agents after their folders otherwise, and READMEs would load as agents
              "agents": ["./" + os.path.relpath(p, REPO).replace(os.sep, "/") for _, p in agent_files()],
              "commands": ["./commands/subagent-catalog/%s.md" % c for c in ("fetch", "invalidate", "list", "search")]}
    market = {"name": "lazy-carl", "owner": owner, "metadata": {"description": desc},
              "plugins": [{"name": "lazy-carl", "source": "./", "description": desc}]}
    return {".claude-plugin/plugin.json": json.dumps(plugin, indent=2) + "\n",
            ".claude-plugin/marketplace.json": json.dumps(market, indent=2) + "\n"}


def validate():
    errs = []
    def err(where, msg):
        errs.append("%s: %s" % (os.path.relpath(where, REPO), msg))

    names = {}
    for g, p in agent_files():
        d, e = frontmatter(read(p))
        if e:
            err(p, e); continue
        n = d.get("name", "")
        if n != os.path.basename(p)[:-3]:
            err(p, "name %r does not match the filename" % n)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", n):
            err(p, "name must be lowercase words joined by hyphens")
        if n in names:
            err(p, "duplicate agent name, also in %s" % os.path.relpath(names[n], REPO))
        names[n] = p
        for k in set(d) - AGENT_FIELDS:
            err(p, "unsupported field %r" % k)
        for k in ("description", "model", "tools"):
            if not d.get(k):
                err(p, "missing %r" % k)
        if not 20 <= len(d.get("description", "")) <= 200:
            err(p, "description must be 20-200 characters")
        m = d.get("model", "")
        if m and m not in MODELS and not MODEL_ID.match(m):
            err(p, "invalid model %r" % m)
        for t in [x.strip() for x in d.get("tools", "").split(",") if x.strip()]:
            if t not in TOOLS:
                err(p, "unknown tool %r" % t)
        body = read(p).split("\n---\n", 1)[1]
        for h in ("## Operating rules", "## Response format"):
            if h not in body:
                err(p, "missing section %r" % h)
    if not names:
        errs.append("no agents found")
    for g in sorted(os.listdir(os.path.join(REPO, "agents"))):
        if g not in GROUPS:
            errs.append("agents/%s: unknown department folder (add it to GROUPS in scripts/workforce.py)" % g)

    sk = os.path.join(REPO, "skills")
    for s in sorted(x for x in os.listdir(sk) if os.path.isdir(os.path.join(sk, x))):
        p = os.path.join(sk, s, "SKILL.md")
        if not os.path.isfile(p):
            err(os.path.join(sk, s), "skill folder without SKILL.md"); continue
        d, e = frontmatter(read(p))
        if e:
            err(p, e); continue
        if d.get("name") != s:
            err(p, "name does not match the folder")
        if not d.get("description"):
            err(p, "missing description")
        for k in set(d) - SKILL_FIELDS:
            err(p, "unsupported field %r" % k)
    # skills must match what the generator produces from the templates
    r = subprocess.run([sys.executable, os.path.join(REPO, "scripts", "sync-skills.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode:
        errs.append("skills are out of date with templates/: run scripts/sync-skills.py\n" + r.stdout.strip())

    # every backticked agent-like name used as a role in skills and templates must exist
    for top in ("skills", "templates", "docs"):
        for p in walk(os.path.join(REPO, top)):
            if p.endswith(".md"):
                for ref in set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)*-(?:engineer|developer|architect|reviewer|manager|analyst|specialist|writer|auditor|commander|tester|designer|advisor|administrator))`", read(p))):
                    if ref not in names and ref not in ALLOWED_NAMES:
                        err(p, "refers to agent `%s`, which does not exist" % ref)

    cat = os.path.join(REPO, "docs", "workforce", "agent-catalog.md")
    if not os.path.isfile(cat) or read(cat).rstrip() != catalog_text().rstrip():
        errs.append("docs/workforce/agent-catalog.md is out of date: run scripts/workforce.py catalog")
    for rel, text in plugin_texts().items():
        if not os.path.isfile(os.path.join(REPO, rel)) or read(os.path.join(REPO, rel)) != text:
            errs.append("%s is out of date: run scripts/workforce.py catalog" % rel)

    try:
        for dest, (_, srcs) in plan().items():
            if dest.startswith(("/", "..")) or any(x in dest for x in NEVER):
                errs.append("install target not allowed: %s" % dest)
    except (AssertionError, OSError, ValueError) as e:
        errs.append("install map: %s" % e)

    try:
        with open(os.path.join(REPO, "examples", "ceo-policy.json"), encoding="utf-8") as f:
            for e in _policy_module().validate(json.load(f)):
                errs.append("examples/ceo-policy.json: " + e)
    except (OSError, ValueError) as e:
        errs.append("examples/ceo-policy.json: %s" % e)

    if not re.fullmatch(r"\d+\.\d+\.\d+", version()):
        errs.append("VERSION is not MAJOR.MINOR.PATCH")
    elif "## [%s]" % version() not in read(os.path.join(REPO, "CHANGELOG.md")):
        errs.append("CHANGELOG.md has no entry for version %s" % version())

    for p in walk(REPO):
        if not p.endswith(TEXT_EXT) and os.path.basename(p) not in ("VERSION", "LICENSE", ".gitignore"):
            continue
        try:
            text = read(p)
        except UnicodeDecodeError:
            err(p, "not UTF-8 text"); continue
        if p.endswith(".md") and os.sep + "docs" + os.sep in p and text.startswith("---\n"):
            if frontmatter(text)[1]:     # MkDocs prints broken front matter as page text
                err(p, "front matter does not parse: " + frontmatter(text)[1])
        rel = os.path.relpath(p, REPO).replace(os.sep, "/")
        if not rel.startswith(("scripts/workforce.py", "tests/")):
            for label, rx in FORBIDDEN:
                m = rx.search(text)
                if m:
                    err(p, "%s must not be committed: %r" % (label, m.group(0)[:40]))
        if p.endswith(".md") and not rel.startswith("commands/"):   # commands/ is unmodified upstream text
            for link in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"```.*?```", "", text, flags=re.S)):
                target = link.split("#")[0]
                if target and not re.match(r"[a-z]+:", target) and not os.path.exists(os.path.join(os.path.dirname(p), target)):
                    err(p, "broken link %s" % link)
    return errs


# names that look like agent roles but are generic words or upstream names
ALLOWED_NAMES = {"kubernetes-specialist", "security-auditor", "architect-reviewer", "database-administrator",
                 "deployment-engineer", "terraform-engineer", "security-engineer", "microservices-architect",
                 "cloud-architect", "mcp-developer", "prompt-engineer", "system-design-architect", "data-analyst"}


# ---------------------------------------------------------------- local sync

def local(rel):
    return os.path.join(LOCAL, *rel.split("/"))


def load_state():
    p = local(STATE)
    return json.loads(read(p)) if os.path.isfile(p) else {"files": {}}


def compare():
    """Yields (dest, kind, repo_text, local_text). kind: new | same | update | conflict."""
    st = load_state()["files"]
    for dest, (text, _) in sorted(plan().items()):
        p = local(dest)
        if not os.path.isfile(p):
            yield dest, "new", text, None; continue
        cur = read(p)
        if cur == text:
            yield dest, "same", text, cur
        elif st.get(dest) == sha(cur):
            yield dest, "update", text, cur      # unchanged since we installed it: safe to update
        else:
            yield dest, "conflict", text, cur    # edited locally, or never installed by us


def legacy_agents():
    """Installed agents that sit in another folder than the repository gives them (flat before 1.2.0,
    or a department that moved): [(old, new)]. Found by file name."""
    have = {os.path.basename(p): os.path.relpath(p, LOCAL).replace(os.sep, "/") for p in walk(local("agents")) if p.endswith(".md")}
    return [(have[os.path.basename(d)], d) for d in sorted(plan()) if d.startswith("agents/")
            and os.path.basename(d) in have and not os.path.isfile(local(d))]


def do_backup(quiet=False):
    os.makedirs(local("backups"), exist_ok=True)
    stem = local("backups/workforce-%s" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    name, n = stem + ".tgz", 1
    while os.path.exists(name):     # two backups in one second must not overwrite each other
        name, n = "%s-%d.tgz" % (stem, n), n + 1
    def keep(ti):
        return None if any(x in ti.name for x in NEVER) or "/backups" in ti.name else ti
    with tarfile.open(name, "w:gz") as tar:
        for m in MANAGED:
            if os.path.exists(local(m)):
                tar.add(local(m), arcname=m, filter=keep)
    try:
        os.chmod(name, 0o600)
    except OSError:
        pass
    if not quiet:
        print("backup written:", name)
    return name


def cmd_status(_):
    counts = {}
    for dest, kind, _, _ in compare():
        counts[kind] = counts.get(kind, 0) + 1
        if kind != "same":
            print("%-9s %s" % (kind, dest))
    st = load_state()
    orphans = sorted(set(st["files"]) - set(plan()))
    for o in orphans:
        print("orphan    %s (installed earlier, no longer in the repository; `install --prune` removes it if unchanged)" % o)
    print("repository %s | installed %s | local %s" % (version(), st.get("version", "none"), LOCAL))
    print(", ".join("%d %s" % (v, k) for k, v in sorted(counts.items())) or "nothing to install")
    return 0 if set(counts) <= {"same"} else 1


def prune(a):
    """Removes unchanged files this tool installed that have left the repository. Only with --prune."""
    if not getattr(a, "prune", False) or getattr(a, "dry_run", False):
        return
    st = load_state()
    for o in sorted(set(st["files"]) - set(plan())):
        if os.path.isfile(local(o)) and sha(read(local(o))) != st["files"][o]:
            print("kept      %s (no longer in the repository, but changed locally)" % o); continue
        if os.path.isfile(local(o)):
            os.remove(local(o)); print("removed   %s" % o)
        del st["files"][o]
    with open(local(STATE), "w", encoding="utf-8") as f:
        json.dump(st, f, indent=1, sort_keys=True)


def cmd_install(a):
    errs = validate()
    if errs:
        print("The repository does not validate; nothing installed.\n  " + "\n  ".join(errs)); return 1
    print("system: %s | local: %s | version: %s" % (platform.system(), LOCAL, version()))
    moves = legacy_agents()
    for old, new in moves:
        print("%-9s %s -> %s" % ("move", old, new))
    if moves and not a.dry_run:
        do_backup()
        st = load_state()
        for old, new in moves:      # a move, not a copy: two files with one agent name would collide
            os.makedirs(os.path.dirname(local(new)), exist_ok=True)
            os.replace(local(old), local(new))
            if old in st["files"]:
                st["files"][new] = st["files"].pop(old)
        os.makedirs(os.path.dirname(local(STATE)), exist_ok=True)
        with open(local(STATE), "w", encoding="utf-8") as f:
            json.dump(st, f, indent=1, sort_keys=True)
    items = list(compare())
    todo = [i for i in items if i[1] != "same"]
    if not todo:
        print("already up to date (%d files)" % len(items))
        if not a.dry_run:
            save_state(items, set())
            prune(a)
        return 0
    if a.dry_run:
        for dest, kind, _, _ in todo:
            print("%-9s %s" % (kind, dest))
        return 0
    if os.path.isdir(LOCAL):
        do_backup()
    skipped = set()
    for dest, kind, text, cur in todo:
        if kind == "conflict":
            print("\nCONFLICT %s differs from the repository and was changed locally (or was not installed by this tool)." % dest)
            diff = list(difflib.unified_diff(cur.splitlines(), text.splitlines(), "local", "repository", lineterm="", n=1))
            print("\n".join(diff[:40]) + ("\n... (%d more lines)" % (len(diff) - 40) if len(diff) > 40 else ""))
            if a.yes:
                ok = True
            elif sys.stdin.isatty():
                ok = input("Overwrite the local file with the repository version? [y/N] ").strip().lower() == "y"
            else:
                ok = False
            if not ok:
                print("kept local:", dest); skipped.add(dest); continue
        os.makedirs(os.path.dirname(local(dest)), exist_ok=True)
        with open(local(dest), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        if dest.endswith((".sh", "approval-gate.py", "lazy_carl_policy.py")):
            os.chmod(local(dest), 0o755)
        print("%-9s %s" % ("installed" if kind == "new" else "updated", dest))
    save_state(items, skipped)
    prune(a)
    bad = check_local()
    print("\ninstalled version %s; %d kept local%s" % (version(), len(skipped), "" if not skipped else " (re-run with --yes to overwrite, or publish them)"))
    if bad:
        print("local validation problems:\n  " + "\n  ".join(bad)); return 1
    print("local validation passed")
    snippet = os.path.join(REPO, "examples", "CLAUDE.md.snippet")
    cm = local("CLAUDE.md")
    if not os.path.isfile(cm) or "CEO role" not in read(cm):
        print("\nYour CLAUDE.md is never edited by this tool. To activate the CEO role, add the text in\n  %s\nto %s" % (snippet, cm))
    sj = local("settings.json")
    example = os.path.join(REPO, "examples", "hooks-settings.json")
    if not os.path.isfile(sj) or "approval-gate" not in read(sj):
        print("\nThe approval gate is installed but not switched on: your settings.json is never edited by this tool.\n"
              "To switch it on, merge %s into %s" % (example, sj))
    elif "PostToolUse" not in read(sj) or "Write" not in read(sj):
        print("\nYour approval gate wiring predates CEO Mode (2.0.0): it does not guard Edit/Write of the policy files\n"
              "or record executed commands. Replace the lazy-carl hooks block in %s with the one in %s" % (sj, example))
    print("\n" + ceo_status_line())
    return 0


def ceo_status_line():
    """One line on the effective CEO mode, read with the policy module this repository ships."""
    try:
        pol = _policy_module().load(os.getcwd())
        return "CEO mode: %s (change it with /ceo-mode or scripts/ceo-mode.sh)%s" % (
            pol[0]["ceo"]["mode"].capitalize(), "".join("\nWARNING: " + w for w in pol[2]))
    except Exception as e:      # status only; never fails an install
        return "CEO mode: unknown (%s)" % e


def _policy_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("lazy_carl_policy", os.path.join(REPO, "hooks", "lazy_carl_policy.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def save_state(items, skipped):
    st = load_state()
    for dest, _, text, _ in items:
        if dest not in skipped:
            st["files"][dest] = sha(text)
    st["version"] = version()
    try:
        st["commit"] = subprocess.run(["git", "-C", REPO, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        st["commit"] = ""
    os.makedirs(os.path.dirname(local(STATE)), exist_ok=True)
    with open(local(STATE), "w", encoding="utf-8") as f:
        json.dump(st, f, indent=1, sort_keys=True)


def check_local():
    """Duplicate agent names and broken frontmatter in the installed agents directory."""
    bad, seen = [], {}
    for p in walk(local("agents")):
        if p.endswith(".md") and os.path.basename(p) != "README.md":
            d, e = frontmatter(read(p))
            if e:
                bad.append("%s: %s" % (p, e)); continue
            if d.get("name") in seen:
                bad.append("duplicate agent name %s: %s and %s" % (d.get("name"), seen[d["name"]], p))
            seen[d.get("name")] = p
    return bad


def cmd_update(a):
    r = subprocess.run(["git", "-C", REPO, "pull", "--ff-only"])
    return r.returncode or cmd_install(a)


def cmd_publish(_):
    """Copies local edits of single-source files into a new branch of this repository. Never commits or pushes."""
    if subprocess.run(["git", "-C", REPO, "status", "--porcelain"], capture_output=True, text=True).stdout.strip():
        print("The repository has uncommitted changes; commit or stash them first."); return 1
    changed, manual = [], []
    for dest, kind, _, cur in compare():
        if kind == "conflict":
            srcs = plan()[dest][1]
            (changed if len(srcs) == 1 else manual).append((dest, srcs, cur))
    known = {os.path.basename(p) for _, p in agent_files()}
    new_agents = sorted(os.path.relpath(p, local("agents")) for p in walk(local("agents")) if p.endswith(".md") and os.path.basename(p) not in known)
    if not changed and not manual and not new_agents:
        print("nothing to publish: local files match the repository"); return 0
    if changed:
        branch = "publish/%s" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        subprocess.run(["git", "-C", REPO, "switch", "-c", branch], check=True)
        for dest, srcs, cur in changed:
            with open(os.path.join(REPO, srcs[0]), "w", encoding="utf-8", newline="\n") as f:
                f.write(cur)
            print("copied   %s -> %s" % (dest, srcs[0]))
        print("\nOn branch %s. Next: review `git diff`, run `scripts/workforce.py catalog` and `validate`,\n"
              "update VERSION and CHANGELOG.md, commit, push, and open a pull request." % branch)
    for dest, srcs, _ in manual:
        print("manual   %s is assembled from %s: edit those pages in the repository instead" % (dest, ", ".join(srcs)))
    for f in new_agents:
        print("new      agents/%s exists only locally: copy it into agents/<department>/ to propose it" % f)
    errs = validate()
    if errs:
        print("\nvalidation problems to fix before committing:\n  " + "\n  ".join(errs))
    return 0


def cmd_backup(_):
    do_backup(); return 0


def cmd_restore(a):
    with tarfile.open(a.archive) as tar:
        members = [m for m in tar.getmembers() if not any(x in m.name for x in NEVER) and not m.name.startswith(("/", ".."))]
        print("%d entries in %s, to be restored over %s" % (len(members), a.archive, LOCAL))
        if not a.yes and not (sys.stdin.isatty() and input("Restore and overwrite current files? [y/N] ").strip().lower() == "y"):
            print("nothing restored"); return 1
        print("current state saved first:", do_backup(quiet=True))
        tar.extractall(LOCAL, members=members, filter="data") if sys.version_info >= (3, 12) else tar.extractall(LOCAL, members=members)
    print("restored"); return 0


def cmd_validate(_):
    errs = validate()
    n = sum(1 for _ in agent_files())
    print("\n".join(errs) if errs else "ok: %d agents, %d skills, version %s" % (n, sum(1 for x in os.listdir(os.path.join(REPO, "skills")) if os.path.isdir(os.path.join(REPO, "skills", x))), version()))
    return 1 if errs else 0


def cmd_catalog(a):
    p = os.path.join(REPO, "docs", "workforce", "agent-catalog.md")
    if a.check:
        ok = os.path.isfile(p) and read(p).rstrip() == catalog_text().rstrip()
        print("catalog up to date" if ok else "catalog out of date"); return 0 if ok else 1
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(catalog_text() + "\n")
    for rel, text in plugin_texts().items():
        os.makedirs(os.path.dirname(os.path.join(REPO, rel)), exist_ok=True)
        with open(os.path.join(REPO, rel), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print("wrote", os.path.relpath(p, REPO), "and the plugin manifests"); return 0


def snippets(text):
    """Fenced bash and powershell blocks of a markdown text, dedented: [(lang, code)]."""
    out = []
    for m in re.finditer(r"^([ \t]*)```(bash|powershell)\n(.*?)^\1```", text, re.S | re.M):
        out.append((m.group(2), re.sub("(?m)^" + m.group(1), "", m.group(3))))
    return out


def cmd_snippets(a):
    """Write every documentation example to a file, for the syntax checks in CI."""
    os.makedirs(a.dir, exist_ok=True)
    n = 0
    for path in walk(os.path.join(REPO, "docs")):
        if path.endswith(".md"):
            for lang, code in snippets(read(path)):
                n += 1
                name = "%s-%02d.%s" % (os.path.relpath(path, REPO).replace(os.sep, "_")[:-3], n, "sh" if lang == "bash" else "ps1")
                with open(os.path.join(a.dir, name), "w", encoding="utf-8", newline="\n") as f:
                    f.write(code)
    print("%d examples written to %s" % (n, a.dir)); return 0 if n else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("validate", cmd_validate), ("status", cmd_status), ("publish", cmd_publish), ("backup", cmd_backup)):
        sub.add_parser(name).set_defaults(fn=fn)
    c = sub.add_parser("catalog"); c.add_argument("--check", action="store_true"); c.set_defaults(fn=cmd_catalog)
    for name, fn in (("install", cmd_install), ("update", cmd_update)):
        p = sub.add_parser(name); p.add_argument("--yes", action="store_true", help="overwrite locally changed files without asking")
        p.add_argument("--dry-run", action="store_true")
        p.add_argument("--prune", action="store_true", help="remove unchanged files that this tool installed and that left the repository")
        p.set_defaults(fn=fn)
    r = sub.add_parser("restore"); r.add_argument("archive"); r.add_argument("--yes", action="store_true"); r.set_defaults(fn=cmd_restore)
    s = sub.add_parser("snippets"); s.add_argument("dir"); s.set_defaults(fn=cmd_snippets)
    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
