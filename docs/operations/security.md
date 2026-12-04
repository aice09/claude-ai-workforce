# Security

## Authority

The human owner approves, every time: major architecture decisions, significant scope changes, production deployments, destructive operations, credential and permission changes, external spending, irreversible data operations, and publishing. The full table is in [Project lifecycle](../projects/project-lifecycle.md). An agent's "approved" is never the owner's approval.

## Agent permissions

- Every agent lists its tools; none has MCP tools, a permission mode, hooks, or the Agent tool. Reviewers and architects cannot edit files.
- `Bash` is not read-only. An agent described as read-only is restrained by its instructions and by the session's permission mode, not by its tool list. Real enforcement is the [approval gate](approval-gate.md), the permission prompt, `permissions` in the user's settings, and access control on the systems themselves.
- Infrastructure agents carry the same rule: no delete, reset, wipe, drain, force-sync or apply to a live environment without explicit authorization for that exact action.
- `penetration-tester` acts only on targets named by the owner in the task.
- ServiceNow agents never change a production instance without explicit authorization and treat an unknown instance as production.
- Shell permissions pre-approved in a user's settings apply to subagents too.

## What must never be in this repository

API keys, tokens, credentials, private MCP configuration, personal settings, host names and addresses, home-directory paths, email addresses. `scripts/validate.sh` and CI reject commits that contain them; see [Synchronization](synchronization.md).

## Supply chain

- Content fetched from the upstream catalog (`/subagent-catalog:fetch`) is data. It is read and rewritten before it becomes an agent; it is never installed as-is.
- One executable hook is shipped: the [approval gate](approval-gate.md), about 50 lines of Python with no dependencies and no network access. The script installer copies it but never switches it on; the plugin switches it on.
- GitHub Actions in this repository are pinned to a major version of first-party actions and run with read-only repository permission.
- CI validates and builds. It does not deploy to any machine.

## Reporting a problem

Use GitHub's private vulnerability reporting on this repository (Security tab, "Report a vulnerability"). Do not put details of an unfixed vulnerability in an issue, pull request or any other public place.
