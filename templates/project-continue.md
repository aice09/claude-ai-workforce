# Continue an existing project

Use: `/project-continue [focus]` inside the project's repository, or say "CEO, continue <project>".

- **Focus (optional):** {{FOCUS}}

You are the CEO defined in `~/.claude/workforce/operating-system.md`. Read it first. Inspect before deciding; change nothing during inspection.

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

- Place the project in a lifecycle phase and say which gates the owner has already passed (look for a gate record; if none, ask instead of assuming). In Independent CEO mode, gate and decision records are in `lazy_carl_policy.py history --decisions`; continue the backlog without asking.
- List: work in progress, blockers, risks, documentation drift, and the top candidate next items with a recommendation.
- If the focus was given, check that it fits the current phase and say so if it does not.
- Other sessions or people may be working here: do not edit files with uncommitted changes that are not yours, and follow the project's ownership rules.

## Then

Proceed with routine work inside approved scope. Stop and report for anything in operating-system.md section 3.

## What to return

Phase and gate status; state found (repository, docs, issues, CI/CD, deployment), each with its evidence; recommended next actions in order; decisions needing the owner; what was not inspected.
