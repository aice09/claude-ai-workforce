"""Tests for scripts/workforce.py. Run: python3 -m unittest discover -s tests"""
import importlib.util, io, json, os, shutil, sys, tempfile, unittest
from contextlib import redirect_stdout
from unittest import mock

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("workforce", os.path.join(REPO, "scripts", "workforce.py"))
wf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wf)


class Args:
    prune = False
    yes = False
    dry_run = False


def quiet(fn, *a):
    with redirect_stdout(io.StringIO()) as out:
        rc = fn(*a)
    return rc, out.getvalue()


class Frontmatter(unittest.TestCase):
    def test_parses_quoted_and_plain_values(self):
        d, e = wf.frontmatter('---\nname: a-b\ndescription: "Does x: and y."\n---\nbody\n')
        self.assertIsNone(e)
        self.assertEqual(d, {"name": "a-b", "description": "Does x: and y."})

    def test_rejects_unquoted_colon_and_missing_block(self):
        self.assertIsNotNone(wf.frontmatter("---\ndescription: Does x: and y.\n---\n")[1])
        self.assertIsNotNone(wf.frontmatter("no frontmatter")[1])
        self.assertIsNotNone(wf.frontmatter("---\nname: a\nname: b\n---\n")[1])


class Repository(unittest.TestCase):
    def test_repository_validates(self):
        self.assertEqual(wf.validate(), [])

    def test_snippets_are_extracted_and_dedented(self):
        md = "1. step\n\n    ```powershell\n    wsl --shutdown\n    ```\n\n```bash\ndf -h\n```\n\n```text\ncompact vdisk\n```\n"
        self.assertEqual(wf.snippets(md), [("powershell", "wsl --shutdown\n"), ("bash", "df -h\n")])

    def test_diagrams_get_a_large_view_a_file_and_a_source_block(self):
        s = importlib.util.spec_from_file_location("hooks", os.path.join(REPO, "scripts", "mkdocs_hooks.py"))
        hooks = importlib.util.module_from_spec(s); s.loader.exec_module(hooks)
        out, found = hooks.expand("# T\n\n```mermaid\nflowchart TB\n    A --> B\n```\n\n```bash\nls\n```\n", "page", "../")
        self.assertEqual(found, {"page-1": "flowchart TB\n    A --> B\n"})
        self.assertIn('href="../diagrams/page-1.html"', out)
        self.assertIn('href="../diagrams/page-1.mmd"', out)
        self.assertIn("    ```text\n    flowchart TB\n        A --> B\n    ```", out)
        self.assertEqual(out.count("```mermaid"), 1)

    def test_approval_gate(self):
        s = importlib.util.spec_from_file_location("gate", os.path.join(REPO, "hooks", "approval-gate.py"))
        gate = importlib.util.module_from_spec(s); s.loader.exec_module(gate)
        cfg = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, cfg)     # the owner's real policy must not leak in
        env = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": cfg}); env.start(); self.addCleanup(env.stop)
        def d(cmd, mode="", **extra):
            out = gate.decide(dict(tool_input={"command": cmd}, cwd=cfg, **extra), mode)
            return out and out["hookSpecificOutput"]["permissionDecision"]
        for cmd in ("git push origin main", "git -C repo push", "git tag v1.0.0", "gh pr merge 3 --squash", "gh release create v1",
                    "cargo publish", "docker push a/b", "helm upgrade x ./c", "kubectl -n a delete pod x", "kubectl rollout restart deploy/x",
                    "argocd app sync x", "terraform apply", "ansible-playbook site.yml", "cd x && git push", "vercel --prod"):
            self.assertEqual(d(cmd), "ask", cmd)
        for cmd in ("git status", "git tag -l", "git tag", "git log --oneline", "kubectl -n a get pods", "helm template x", "terraform plan",
                    "ansible-playbook site.yml --check", "gh pr view 3", "gh release list", "docker build .", "npm test"):
            self.assertIsNone(d(cmd), cmd)
        self.assertEqual(d("git push", agent_id="worker-1"), "deny")      # a subagent or teammate is never asked
        self.assertEqual(d("git push", "deny"), "deny")
        self.assertIsNone(d("git push", "off"))
        self.assertIsNone(gate.decide({"tool_input": {"file_path": "x"}}))
        hooks = json.loads(wf.read(os.path.join(REPO, "hooks", "hooks.json")))
        self.assertIn("approval-gate.py", hooks["hooks"]["PreToolUse"][0]["hooks"][0]["command"])

    def test_environment_engineer_keeps_its_safety_rules(self):
        agent = wf.read(os.path.join(REPO, "agents", "platform", "environment-engineer.md"))
        skill = wf.read(os.path.join(REPO, "skills", "environment-check", "SKILL.md"))
        for phrase in ("Old or large does not mean safe to delete", "Docker volumes", "virtual disks",
                       "`wsl --shutdown` does not release every handle", "require approval", "names where it runs"):
            self.assertIn(phrase, agent)
        self.assertNotIn("Agent", wf.frontmatter(agent)[0]["tools"])
        self.assertIn("environment-engineer", skill)
        self.assertIn("Remediation needs approval", skill)

    def test_forbidden_patterns(self):
        hits = lambda s: [label for label, rx in wf.FORBIDDEN if rx.search(s)]
        self.assertIn("private IPv4 address", hits("ssh ops@10." + "1.2.3"))
        self.assertIn("home directory path", hits("/home" + "/someone/x"))
        self.assertIn("email address", hits("a.person@" + "example.org"))
        self.assertEqual(hits("Claude Code 2.1.323, ~/.claude/agents, 123+user@users.noreply.github.com"), [])


class BrokenRepository(unittest.TestCase):
    """validate() must catch a bad agent. Works on a copy so the real tree is untouched."""
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.copy = os.path.join(self.tmp, "repo")
        shutil.copytree(REPO, self.copy, ignore=shutil.ignore_patterns(".git", "site", "__pycache__"))
        self.old = wf.REPO
        wf.REPO = self.copy

    def tearDown(self):
        wf.REPO = self.old
        shutil.rmtree(self.tmp)

    def agent(self, group, fname, **over):
        f = {"name": fname, "description": "A test agent used only by the test suite.", "model": "sonnet", "tools": "Read, Grep"}
        f.update(over)
        body = "---\n" + "".join("%s: %s\n" % kv for kv in f.items()) + "---\n\n## Responsibilities\n\n## Operating rules\n\n## Response format\n"
        with open(os.path.join(self.copy, "agents", group, fname + ".md"), "w") as fh:
            fh.write(body)

    def errors(self):
        return "\n".join(wf.validate())

    def test_duplicate_name(self):
        self.agent("qa", "code-reviewer-copy", name="code-reviewer")
        e = self.errors()
        self.assertIn("duplicate agent name", e)

    def test_invalid_model_tool_and_missing_description(self):
        self.agent("qa", "bad-agent", model="gpt-4", tools="Read, Teleport", description="")
        e = self.errors()
        self.assertIn("invalid model", e)
        self.assertIn("unknown tool", e)
        self.assertIn("missing 'description'", e)

    def test_catalog_must_be_regenerated(self):
        self.agent("qa", "new-agent")
        self.assertIn("agent-catalog.md is out of date", self.errors())

    def test_secret_is_rejected(self):
        with open(os.path.join(self.copy, "docs", "index.md"), "a") as fh:
            fh.write("\nconnect to 192." + "168.1.10\n")
        self.assertIn("private IPv4 address", self.errors())


class Install(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.old = wf.LOCAL
        wf.LOCAL = os.path.join(self.tmp, "claude")
        os.makedirs(wf.LOCAL)
        for personal in ("settings.json", "CLAUDE.md", ".credentials.json"):
            with open(os.path.join(wf.LOCAL, personal), "w") as fh:
                fh.write("personal " + personal)

    def tearDown(self):
        wf.LOCAL = self.old
        shutil.rmtree(self.tmp)

    def test_install_is_complete_idempotent_and_leaves_personal_files(self):
        rc, _ = quiet(wf.cmd_install, Args())
        self.assertEqual(rc, 0)
        n = sum(1 for _ in wf.agent_files())
        self.assertEqual(len([f for f in wf.walk(wf.local("agents")) if f.endswith(".md")]), n)
        self.assertTrue(os.path.isfile(wf.local("agents/qa/code-reviewer.md")))
        self.assertTrue(os.path.isfile(wf.local("skills/project-init/SKILL.md")))
        self.assertTrue(os.path.isfile(wf.local("hooks/approval-gate.py")))
        self.assertTrue(os.path.isfile(wf.local("workforce/operating-system.md")))
        for personal in ("settings.json", "CLAUDE.md", ".credentials.json"):
            with open(os.path.join(wf.LOCAL, personal)) as fh:
                self.assertEqual(fh.read(), "personal " + personal)
        rc, out = quiet(wf.cmd_install, Args())
        self.assertEqual(rc, 0)
        self.assertIn("already up to date", out)
        self.assertEqual(quiet(wf.cmd_status, None)[0], 0)

    def test_local_change_is_kept_unless_confirmed(self):
        quiet(wf.cmd_install, Args())
        p = wf.local("agents/qa/code-reviewer.md")
        with open(p, "a") as fh:
            fh.write("\nmy local customization\n")
        rc, out = quiet(wf.cmd_install, Args())       # not a terminal: must keep the local file
        self.assertIn("CONFLICT", out)
        with open(p) as fh:
            self.assertIn("my local customization", fh.read())
        yes = Args(); yes.yes = True
        quiet(wf.cmd_install, yes)
        with open(p) as fh:
            self.assertNotIn("my local customization", fh.read())

    def test_flat_agents_move_into_department_folders_with_their_edits(self):
        os.makedirs(wf.local("agents"))
        shutil.copy(os.path.join(REPO, "agents", "qa", "code-reviewer.md"), wf.local("agents/code-reviewer.md"))
        with open(wf.local("agents/code-reviewer.md"), "a") as fh:
            fh.write("\nmy local customization\n")
        with open(wf.local("agents/my-own.md"), "w") as fh:
            fh.write("---\nname: my-own\ndescription: mine\n---\n")
        rc, out = quiet(wf.cmd_install, Args())
        self.assertFalse(os.path.exists(wf.local("agents/code-reviewer.md")))
        with open(wf.local("agents/qa/code-reviewer.md")) as fh:
            self.assertIn("my local customization", fh.read())     # moved, then kept as a conflict
        self.assertTrue(os.path.isfile(wf.local("agents/my-own.md")))
        os.renames(wf.local("agents/specialized/servicenow"), wf.local("agents/servicenow"))    # a department that moved
        quiet(wf.cmd_install, Args())
        self.assertFalse(os.path.exists(wf.local("agents/servicenow")) and os.listdir(wf.local("agents/servicenow")))
        self.assertTrue(os.path.isfile(wf.local("agents/specialized/servicenow/servicenow-architect.md")))
        self.assertEqual(wf.check_local(), [])

    def test_prune_removes_only_unchanged_files_that_left_the_repository(self):
        quiet(wf.cmd_install, Args())
        import json as j
        st = wf.load_state()
        for name in ("agents/gone.md", "agents/gone-edited.md"):
            with open(wf.local(name), "w") as fh:
                fh.write("installed text")
            st["files"][name] = wf.sha("installed text")
        with open(wf.local(wf.STATE), "w") as fh:
            j.dump(st, fh)
        with open(wf.local("agents/gone-edited.md"), "a") as fh:
            fh.write(" plus my edit")
        with open(wf.local("agents/my-own.md"), "w") as fh:
            fh.write("---\nname: my-own\ndescription: mine\n---\n")
        a = Args(); a.prune = True
        with open(wf.local("agents/qa/code-reviewer.md"), "a") as fh:     # so that the install has something to do
            fh.write("\n")
        a.yes = True
        quiet(wf.cmd_install, a)
        self.assertFalse(os.path.exists(wf.local("agents/gone.md")))
        self.assertTrue(os.path.isfile(wf.local("agents/gone-edited.md")))
        self.assertTrue(os.path.isfile(wf.local("agents/my-own.md")))

    def test_backup_excludes_credentials_and_restores(self):
        quiet(wf.cmd_install, Args())
        archive = wf.do_backup(quiet=True)
        self.assertNotEqual(wf.do_backup(quiet=True), archive)      # same second: a new name, not an overwrite
        import tarfile
        with tarfile.open(archive) as tar:
            names = tar.getnames()
        self.assertFalse([n for n in names if "credentials" in n])
        self.assertIn("settings.json", names)
        os.remove(wf.local("agents/qa/code-reviewer.md"))
        r = Args(); r.yes = True; r.archive = archive
        self.assertEqual(quiet(wf.cmd_restore, r)[0], 0)
        self.assertTrue(os.path.isfile(wf.local("agents/qa/code-reviewer.md")))


if __name__ == "__main__":
    unittest.main()
