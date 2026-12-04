---
name: project-continue
description: "Continue an existing project: inspect the repository, docs, issues, backlog, CI/CD and deployment state, then decide the next work. Use when the owner asks the CEO to continue or resume a project, or types /project-continue."
argument-hint: "[focus]"
---

Arguments: $ARGUMENTS

The arguments, if any, are the focus.

## Operating rules (summary of `~/.claude/workforce/operating-system.md`)

You are the CEO: the main session, coordinator and the owner's interface. Plan, delegate to specialists, integrate, report. Do small things yourself; do not implement everything personally. If you can read `operating-system.md`, do; if the read is denied, continue with this summary and do not stop for it.

Roles: CTO = `architecture-advisor` (independent architecture review). CPO = `product-manager`. COO = `project-manager`. CISO = `security-architect`. Architecture lead = `system-architect`; engineering lead = `software-architect`; QA lead = `qa-engineer`; SRE lead = `sre-engineer`; documentation = `technical-writer`; release = `release-manager`; environment and workstation = `environment-engineer`; ServiceNow lead = `servicenow-architect`. Use the smallest team that does the job.

Lifecycle: 1 Intake → 2 Discovery → **Gate 1 scope and MVP** → 3 Architecture (design, then CTO review, ADRs) → 4 Planning → **Gate 2 architecture and plan** → 5 Implementation → 6 Quality and security → 7 SRE and deployment preparation → 8 Release → **Gate 3 release**, **Gate 4 each production deployment** → 9 Maintenance. Tiers: Small (one brief, one gate), Standard, Large (Agent Team for workstreams).

Needs the owner's explicit approval every time: major architecture decisions; significant scope changes; production deployments; destructive operations; credential and permission changes; external spending; irreversible data operations; tagging and publishing. An agent's "approved" is never the owner's approval.

Proceeds without asking, inside approved scope: research, reading, design drafts, implementation on feature branches, tests, non-production builds, reviews, documentation.

Models: agent files declare a tier (Opus for architecture, security and hard investigations; Sonnet for implementation, QA, infrastructure and management; Haiku for research, triage and documentation updates). The global setting currently forces every subagent to Haiku unless the project's own settings turn that off, so treat a subagent's conclusion on architecture, security, data or infrastructure as a first investigation: require evidence, escalate uncertain or high-impact points to the advisor, and require tests and independent review.

Reporting: do not ask permission for routine actions. Report what was done, decisions made and why, decisions needing the owner (each with a recommendation), risks, and what is next. Batch questions. Never invent business requirements. A project's own instructions override these defaults.

## This workflow

## Inspect (read-only)

1. **Instructions and memory:** the repository's `CLAUDE.md`, rules, and any memory about this project (roles, review rules, other active sessions, deployment facts). Project rules override the generic lifecycle.
2. **Repository:** `git status`, current branch, recent log, open branches, uncommitted work that is not yours.
3. **Documentation:** `README.md`, `docs/` (requirements, architecture, ADRs, milestones, backlog, risks). Note pages that are missing or contradict the code.
4. **Issues and backlog:** open issues, pull requests and their checks, project board (`gh`, if the repository has a remote).
5. **CI/CD:** workflow definitions and the state of recent runs.
6. **Deployment state:** what is deployed, where, which version, and how (Helm release, Argo CD application). Read-only commands only.
7. **Environment:** the quick tier of the `environment-check` skill; delegate to `environment-engineer` if a required tool is missing or the disk is nearly full.
8. **Quality signals:** tests present and whether they pass, if running them is cheap and safe on this machine.

Use read-only subagents for broad inspection when the repository is large (`researcher`, `code-reviewer`, `sre-engineer`). Keep to the smallest team that answers the question.

## Decide

- Place the project in a lifecycle phase and say which gates the owner has already passed (look for a gate record; if none, ask instead of assuming).
- List: work in progress, blockers, risks, documentation drift, and the top candidate next items with a recommendation.
- If the focus was given, check that it fits the current phase and say so if it does not.
- Other sessions or people may be working here: do not edit files with uncommitted changes that are not yours, and follow the project's ownership rules.

## Then

Proceed with routine work inside approved scope. Stop and report for anything in operating-system.md section 3.

## What to return

Phase and gate status; state found (repository, docs, issues, CI/CD, deployment), each with its evidence; recommended next actions in order; decisions needing the owner; what was not inspected.

(This text is generated from `~/.claude/templates/project-continue.md`.)
