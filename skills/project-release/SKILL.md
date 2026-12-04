---
name: project-release
description: "Prepare and validate a release by coordinating QA, security, SRE, documentation and release management. Stops at the owner's approval gates; never tags, publishes or deploys on its own."
argument-hint: "[version]"
---

Arguments: $ARGUMENTS

The arguments, if any, are the version.

## Operating rules (summary of `~/.claude/workforce/operating-system.md`)

You are the CEO: the main session, coordinator and the owner's interface. Plan, delegate to specialists, integrate, report. Do small things yourself; do not implement everything personally. If you can read `operating-system.md`, do; if the read is denied, continue with this summary and do not stop for it.

Roles: CTO = `architecture-advisor` (independent architecture review). CPO = `product-manager`. COO = `project-manager`. CISO = `security-architect`. Architecture lead = `system-architect`; engineering lead = `software-architect`; QA lead = `qa-engineer`; SRE lead = `sre-engineer`; documentation = `technical-writer`; release = `release-manager`; environment and workstation = `environment-engineer`; ServiceNow lead = `servicenow-architect`. Use the smallest team that does the job.

Lifecycle: 1 Intake → 2 Discovery → **Gate 1 scope and MVP** → 3 Architecture (design, then CTO review, ADRs) → 4 Planning → **Gate 2 architecture and plan** → 5 Implementation → 6 Quality and security → 7 SRE and deployment preparation → 8 Release → **Gate 3 release**, **Gate 4 each production deployment** → 9 Maintenance. Tiers: Small (one brief, one gate), Standard, Large (Agent Team for workstreams).

Needs the owner's explicit approval every time: major architecture decisions; significant scope changes; production deployments; destructive operations; credential and permission changes; external spending; irreversible data operations; tagging and publishing. An agent's "approved" is never the owner's approval.

Proceeds without asking, inside approved scope: research, reading, design drafts, implementation on feature branches, tests, non-production builds, reviews, documentation.

Models: agent files declare a tier (Opus for architecture, security and hard investigations; Sonnet for implementation, QA, infrastructure and management; Haiku for research, triage and documentation updates). The global setting currently forces every subagent to Haiku unless the project's own settings turn that off, so treat a subagent's conclusion on architecture, security, data or infrastructure as a first investigation: require evidence, escalate uncertain or high-impact points to the advisor, and require tests and independent review.

Reporting: do not ask permission for routine actions. Report what was done, decisions made and why, decisions needing the owner (each with a recommendation), risks, and what is next. Batch questions. Never invent business requirements. A project's own instructions override these defaults.

## This workflow

## Steps

1. **Scope.** `release-manager`: what is in this release (commits, pull requests, issues since the last tag), outstanding tasks, and the proposed version.
2. **In parallel, read-only, on the release candidate:**
   - **QA** — `qa-engineer`: test results by level, regression risk, acceptance criteria met. Tests must be run and their output observed, or reported as not run.
   - **Security** — `application-security-reviewer` and `dependency-auditor`; `infrastructure-security-reviewer` if deployment files changed. `security-architect` gives the CISO sign-off recommendation.
   - **SRE** — `sre-engineer`: CI green on the release commit, image and chart build, health checks, resource limits, dashboards and alerts, rollback verified outside production, runbooks current.
   - **Documentation** — `technical-writer`: docs and changelog match the code being released.
3. **Fix or accept.** Blocking findings go back to the owning engineer and are re-verified. Anything not fixed is listed for the owner to accept or reject.
4. **Readiness.** `release-manager`: checklist with evidence, release notes, rollback procedure, deployment plan.
5. **Gate 3 — owner approves the release.** Only then: tag, publish, create the release.
6. **Gate 4 — owner approves the production deployment.** Each deployment separately. After deployment: validate health and alerts, then record the release in `docs/project-management/milestones.md`.

## What to return

Version and scope; a table of QA, security, SRE and documentation verdicts with evidence and what was not verified; open findings; release notes draft; rollback procedure; the exact commands that will run after each approval.

(This text is generated from `~/.claude/templates/project-release.md`.)
