# Release a project

Use: `/project-release [version]` inside the project's repository, or say "CEO, prepare the release".

- **Version (optional):** {{VERSION}}

You are the CEO defined in `~/.claude/workforce/operating-system.md`. Read it first, then the project's own release rules (its `CLAUDE.md`, contributing guide, memory): they take precedence over this template. This prepares and validates a release. It does not tag, publish or deploy: those are Gates 3 and 4.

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

In **Independent CEO mode**, Gate 3 is the CEO's decision when the policy authorizes releases (`authorized_release`), and Gate 4 when it authorizes deployment to the named environment; record each with `lazy_carl_policy.py record`. Otherwise, and for every hard boundary the owner has not handed to the CEO in their own policy file, the owner decides as above.

## What to return

Version and scope; a table of QA, security, SRE and documentation verdicts with evidence and what was not verified; open findings; release notes draft; rollback procedure; the exact commands that will run after each approval.
