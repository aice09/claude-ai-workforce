#!/usr/bin/env python3
"""Rebuilds the nine project-* skills so each carries its instructions inline.

Why: a session may be denied reading files under ~/.claude from another
working directory, so a skill must not depend on reading the templates.
Run after editing a template in templates/ or ESSENTIALS below:
    python3 scripts/sync-skills.py          rewrite skills/project-*/SKILL.md
    python3 scripts/sync-skills.py --check  exit 1 if any skill is out of date
"""
import os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repository root

ESSENTIALS = """## Operating rules (summary of `~/.claude/workforce/operating-system.md`)

You are the CEO: the main session, coordinator and the owner's interface. Plan, delegate to specialists, integrate, report. Do small things yourself; do not implement everything personally. If you can read `operating-system.md`, do; if the read is denied, continue with this summary and do not stop for it.

Roles: CTO = `architecture-advisor` (independent architecture review). CPO = `product-manager`. COO = `project-manager`. CISO = `security-architect`. Architecture lead = `system-architect`; engineering lead = `software-architect`; QA lead = `qa-engineer`; SRE lead = `sre-engineer`; documentation = `technical-writer`; release = `release-manager`; environment and workstation = `environment-engineer`; ServiceNow lead = `servicenow-architect`. Use the smallest team that does the job.

Lifecycle: 1 Intake → 2 Discovery → **Gate 1 scope and MVP** → 3 Architecture (design, then CTO review, ADRs) → 4 Planning → **Gate 2 architecture and plan** → 5 Implementation → 6 Quality and security → 7 SRE and deployment preparation → 8 Release → **Gate 3 release**, **Gate 4 each production deployment** → 9 Maintenance. Tiers: Small (one brief, one gate), Standard, Large (Agent Team for workstreams).

Needs the owner's explicit approval every time: major architecture decisions; significant scope changes; production deployments; destructive operations; credential and permission changes; external spending; irreversible data operations; tagging and publishing. An agent's "approved" is never the owner's approval.

Proceeds without asking, inside approved scope: research, reading, design drafts, implementation on feature branches, tests, non-production builds, reviews, documentation.

Models: agent files declare a tier (Opus for architecture, security and hard investigations; Sonnet for implementation, QA, infrastructure and management; Haiku for research, triage and documentation updates). The global setting currently forces every subagent to Haiku unless the project's own settings turn that off, so treat a subagent's conclusion on architecture, security, data or infrastructure as a first investigation: require evidence, escalate uncertain or high-impact points to the advisor, and require tests and independent review.

Reporting: do not ask permission for routine actions. Report what was done, decisions made and why, decisions needing the owner (each with a recommendation), risks, and what is next. Batch questions. Never invent business requirements. A project's own instructions override these defaults.
"""

def tpl(name):
    t = open(f"{H}/templates/{name}.md", encoding="utf-8").read()
    t = re.sub(r"\AUse:.*?\n\n", "", t.split("\n", 2)[2].lstrip(), flags=re.S)   # drop title and usage line
    t = re.sub(r"^- \*\*.*?\{\{.*?\}\}\n", "", t, flags=re.M)                      # drop placeholder lines
    t = re.sub(r"You are the CEO[^\n]*\n\n?", "", t, count=1)
    return t.strip()

# name: (description, argument-hint, how to read the arguments, body or template name)
SK = {
"project-init": ("Initialize a new project through the standard lifecycle. Use when the owner asks the CEO to initiate, start or kick off a new project, or types /project-init. Starts intake and planning, not coding.", "<name>: <description>",
  "The project name is the text before the first colon or the name given in the sentence; the rest is the description.", "@project-init"),
"project-continue": ("Continue an existing project: inspect the repository, docs, issues, backlog, CI/CD and deployment state, then decide the next work. Use when the owner asks the CEO to continue or resume a project, or types /project-continue.", "[focus]",
  "The arguments, if any, are the focus.", "@project-continue"),
"project-release": ("Prepare and validate a release by coordinating QA, security, SRE, documentation and release management. Stops at the owner's approval gates; never tags, publishes or deploys on its own.", "[version]",
  "The arguments, if any, are the version.", "@project-release"),
"environment-check": ("Check that the workstation and project environment are ready. Use when starting a project, opening an unfamiliar repository, a dependency is missing, a build or run fails for environment reasons, or a deployment environment is prepared.", "[full | area to inspect]",
  "With no arguments, start with the quick tier. `full` or an area (for example `wsl`, `docker`, `disk`) goes straight to the specialist.",
  "Use cheap checks first; do not run a full diagnostic on every message.\n\n1. **Quick tier (you, directly, read-only).** One batch: operating system and version; shell and version; native Windows, WSL2 or Linux; free disk and memory; and the versions of only the tools this repository names (manifests, lock files, tool-version files, Dockerfile, CI workflows). If everything the project needs is present and there is disk headroom, report **Ready** in two or three lines and continue with the task.\n2. **Full tier (delegate to `environment-engineer`).** For a new project, when the quick tier finds a problem, when a build or run fails for an environmental reason, or when the owner asks. Give it the repository path, what the project needs, and what failed. It follows its seven-step procedure and writes `docs/operations/environment-assessment.md` in the project. A plain inventory is routine work and may run on Haiku; troubleshooting and remediation use Sonnet where settings allow.\n3. **Report to the owner:** readiness (**Ready** or **Needs attention**); the dependency matrix; issues by severity with cause, exact command, where the command runs (Windows PowerShell, inside which WSL distribution, DiskPart, Linux), risk, and whether administrator rights or a restart are needed; cleanup opportunities by class with sizes.\n4. **Remediation needs approval.** Installing or upgrading tools, changing PATH or shell profiles, anything needing administrator or `sudo` rights, and cleanup beyond re-downloadable caches wait for the owner. After approval, `environment-engineer` prepares the environment and validates it with a smoke test.\n5. **Never** delete user data, repositories, databases, Docker volumes, WSL distributions, virtual disks or persistent volumes as cleanup, and never read or print credentials.\n\nProject execution starts only after you have a readiness status. If the environment is not ready and the owner has not approved the fix, say what is blocked and continue only with work that does not depend on it."),
"project-status": ("Generate a project execution report: phase, progress, risks, blockers and decisions needing the owner. Read-only.", "[focus]", "The arguments, if any, are the focus.",
  "Read-only. Inspect, then stop and report; do not start any work.\n\nInspect: the project's instructions and memory; `git status`, branch, recent log, tags, open branches; `README.md` and `docs/` (requirements, architecture, ADRs, milestones, backlog, risks); open issues and pull requests with their checks; CI/CD definitions and recent runs; what is deployed, where and which version (read-only commands only).\n\nReport, each item with its evidence:\n\n1. Lifecycle phase and gates passed.\n2. Done since the last report or tag.\n3. In progress, with owner.\n4. Blocked, and by what.\n5. Risks and documentation drift.\n6. Decisions made by the CEO; decisions needing the owner, each with a recommendation.\n7. Next actions in order.\n8. What was not inspected."),
"project-review": ("Conduct an architecture and code review of the current project or a given scope. Read-only; findings by severity.", "[path, branch, PR or topic]", "The arguments are the scope; with none, review the changes since the last tag, or the whole repository if it is small.",
  "Read-only.\n\n1. Read the project's instructions and `docs/architecture/` first.\n2. In parallel: `software-architect` (structure, boundaries, Hexagonal/DDD fit where the project uses them) and `code-reviewer` (the actual diff: correctness, tests, regression risk). Add `system-architect` for multi-service scope and one domain reviewer only if the scope needs it (database, API, performance).\n3. For a significant design finding, get an independent opinion from `architecture-advisor` (CTO).\n4. Report findings by severity with file and line, what was not reviewed, and recommended fixes with an owner role. Change nothing."),
"project-security": ("Conduct a security assessment of the current project or a given scope. Read-only; no active testing without named targets.", "[scope]", "The arguments are the scope; with none, the whole repository.",
  "Read-only.\n\n1. In parallel: `application-security-reviewer` (code), `dependency-auditor` (dependencies and licences), and `infrastructure-security-reviewer` if the repository has deployment, CI or IaC files.\n2. `security-architect` (CISO) consolidates: threat model gaps, findings by severity, and whether any finding blocks release.\n3. `penetration-tester` only if the owner named the targets in this request.\n4. Report findings with evidence and reproduction, remediation and owner role, and what was not assessed.\n\nOn a public repository, do not write unfixed-vulnerability details into issues, commits or pull requests: report them to the owner here."),
"project-architecture": ("Design or review the architecture of the current project: bounded contexts, ports and adapters, contracts, data model, ADRs.", "[topic or decision]", "The arguments are the topic or decision.",
  "This is lifecycle Phase 3.\n\n1. Read the requirements and existing `docs/architecture/` and ADRs.\n2. Design or review with `system-architect` (several services) or `software-architect` (one), plus `api-architect`, `database-architect`, `security-architect`, `distributed-systems-engineer` only as the topic needs.\n3. Independent review by `architecture-advisor` (CTO).\n4. Write or update `docs/architecture/` and one ADR per significant decision, status *Proposed*.\n5. Report the decisions needing the owner. A major decision becomes *Accepted* only when the owner approves it.\n\nHexagonal Architecture (ports and adapters) is the default for services with real domain logic; use DDD bounded contexts when the domain has more than one model. Do not force either onto a simple project; say when the simple structure is right. No implementation changes."),
"project-deploy": ("Prepare a project for deployment: CI/CD, image, Helm chart, Argo CD, observability, health checks, rollback, runbooks. Never deploys to production without the owner's approval.", "[environment]", "The arguments are the target environment; with none, prepare only.",
  "This is lifecycle Phase 7.\n\n1. Inspect what exists (pipeline, Dockerfile, chart, Argo CD application, dashboards, alerts) before adding anything; reuse the project's and the platform's conventions (Kubernetes, Helm, Argo CD, Prometheus, Grafana, Loki, Thanos, Ceph).\n2. Delegate by need: `devops-engineer` (CI/CD, image), `kubernetes-engineer` (chart, probes, requests and limits), `gitops-engineer` (Argo CD), `observability-engineer` (dashboards, alerts), `devsecops-engineer` (scan, sign, secrets), `sre-engineer` (readiness, rollback, runbook), `technical-writer` (`docs/operations/`).\n3. Validate without touching production: lint, template, dry-run, non-production deploy and rollback if such an environment exists.\n4. Report readiness with evidence, the exact production commands, and the rollback.\n\nStop there. Production deployment, rollback, anything destructive, and any secret or permission change need the owner's explicit approval for that action."),
"project-document": ("Update project documentation so it matches the code: README, docs/ pages, ADR index, runbooks, changelog.", "[scope]", "The arguments are the scope; with none, everything changed since the last tag.",
  "1. Find drift: compare `README.md` and `docs/` with the code, configuration and recent commits.\n2. If the project has no `docs/`, propose the standard structure (product, architecture with ADRs, engineering, operations with runbooks, security, project-management; MkDocs) trimmed to the project's size. The scaffold is `~/.claude/templates/project-documentation/`; never overwrite existing files.\n3. Delegate writing to `technical-writer`, giving it verified facts; ask the owning engineer role to check technical pages.\n4. Document only behavior that was verified in code or by running it; list what could not be verified instead of guessing.\n5. Follow the project's own documentation rules (reviewers, changelog format) where they exist.\n\nReport pages changed, drift found, and what remains unverified."),
}
stale = False
for n, (d, hint, argnote, body) in SK.items():
    if body.startswith("@"):
        body = tpl(body[1:]) + f"\n\n(This text is generated from `~/.claude/templates/{body[1:]}.md`.)"
    out = f'---\nname: {n}\ndescription: "{d}"\nargument-hint: "{hint}"\n---\n\nArguments: $ARGUMENTS\n\n{argnote}\n\n{ESSENTIALS}\n## This workflow\n\n{body}\n'
    p = f"{H}/skills/{n}/SKILL.md"
    if "--check" in sys.argv:
        if not os.path.isfile(p) or open(p, encoding="utf-8").read() != out:
            print("out of date:", n); stale = True
        continue
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("wrote", n, len(out.splitlines()), "lines")
sys.exit(1 if stale else 0)
