---
description: "Copyable Claude Code prompts for subagents and Agent Teams, with the model to choose for each and how to name and customize a team."
---

# Prompt playbook

Prompts to copy, with the model to pick for the session and what happens to the workers.

## Two different model choices

| Choice | Who it affects | How you set it |
|---|---|---|
| The session model | The CEO only: the session you type into | `claude --model opus`, or `/model` inside the session |
| The worker model | Each subagent or teammate | The `model:` line of its agent file, unless your settings force one model (below) |

Changing the CEO's model does not change the workers. A worker's model is resolved in this order: a model named in the request, the agent file, `CLAUDE_CODE_SUBAGENT_MODEL`, then the session's model. If your settings contain `CLAUDE_CODE_SUBAGENT_MODEL` together with `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`, every worker runs on that model whatever the prompt or the agent file says. Details: [model selection](../models/model-selection.md).

Which CEO model, and why:

| CEO model | Use it when | Why |
|---|---|---|
| `opus` (or `fable` where your account has it) | Initiating a project, architecture, security, a release decision, an incident | The CEO's plan and its reading of the workers' reports decide everything downstream; a weak plan is multiplied by every worker |
| `sonnet` | Continuing planned work, status, reviews, documentation, routine fixes | The plan exists; the CEO mostly routes and integrates |
| `haiku` | Not for the CEO | It is for bounded worker tasks |

## Playbook

Each entry: the prompt, the CEO model, what the workers do.

### 1. Check the workstation (optional, before a project)

```text
CEO, before starting this project, ask the Environment Engineer to inspect
my workstation.

Identify missing dependencies, outdated tools, storage issues, cleanup
opportunities, and configuration problems.

Give me a report of what needs fixing. Do not delete anything or perform
destructive cleanup without approval.

Once the environment is ready, proceed with project initialization.
```

- **CEO model:** `sonnet`. The work is inspection and a report.
- **Workers:** one subagent, `environment-engineer` (declares `sonnet`). It reads and measures, writes `docs/operations/environment-assessment.md`, and waits for approval before any install or cleanup.

### 2. Start a new project

```text
CEO, initiate a new project called Talaan. Build a secure, trusted, fast, and
scalable LDAPv3 directory server written in Rust.
```

- **CEO model:** `opus`. Intake, scope and the team plan are the expensive decisions.
- **Workers:** none write code yet. The CEO returns questions, a proposed team and the first approval gate. After you approve, it starts `requirements-analyst`, then architects (declared `opus`), then implementers (declared `sonnet`), one after another.

### 3. Small project, one approval

```text
CEO, initiate a new project called csv2ldif. A small CLI that converts CSV to
LDIF. Small tier, one gate.
```

- **CEO model:** `sonnet`.
- **Workers:** one implementer and `code-reviewer`. No architecture phase.

### 4. Continue an existing project

```text
/project-continue finish the backlog items marked ready
```

- **CEO model:** `sonnet`; switch to `opus` with `/model` if it reports a design problem.
- **Workers:** the CEO inspects the repository itself, then starts one implementer per independent item and a reviewer that did not write the change.

### 5. One specialist directly

```text
Use the software-architect subagent to propose a hexagonal structure for the
booking module in this repo. Read-only. Return ports, adapters and aggregate
boundaries, with the files that would move.
```

- **CEO model:** any; the CEO only passes the task on.
- **Workers:** that one agent, on its declared model (`opus`), unless your settings force another.

### 6. Parallel read-only review

```text
Have kubernetes-engineer review charts/api for production readiness, and
infrastructure-security-reviewer review the same chart in parallel.
Read-only; do not contact the cluster. Findings by severity with file:line.
```

- **CEO model:** `sonnet`.
- **Workers:** two subagents at the same time, each in its own context. They do not talk to each other; the CEO merges the two reports.

### 7. Ask for a stronger worker for one task

```text
Use distributed-systems-engineer on Opus to check the safety argument of the
snapshot-install RPC in crates/raft. Read-only.
```

- **CEO model:** `opus`.
- **Workers:** the named model is used for this call. It is ignored if your settings force a worker model; then lift the force for that project (see [model selection](../models/model-selection.md#overrides)).

### 8. Incident

```text
Use incident-commander to structure this: the API has returned 502 since
14:10. Investigators stay read-only. Separate confirmed facts from
hypotheses and list mitigations with rollback; execute nothing.
```

- **CEO model:** `opus`.
- **Workers:** `incident-commander` returns the structure; the CEO starts read-only investigators per hypothesis in parallel. Nothing is changed until you authorize a mitigation.

### 9. Release

```text
/project-release 0.6.0
```

- **CEO model:** `opus`. A go or no-go recommendation rests on reading several reports correctly.
- **Workers:** QA, security, SRE and documentation agents report; `release-manager` gives a recommendation. Nobody tags, publishes or deploys: that is your decision.

### 10. ServiceNow work

```text
CEO, ask servicenow-architect for a delegation plan: add a catalog item for
laptop requests with manager approval, on the dev instance only.
```

- **CEO model:** `sonnet`.
- **Workers:** `servicenow-architect` returns who does what; the CEO then starts those specialists. No agent touches an instance you have not named.

## Agent Teams

Checked against the Claude Code documentation on 2026-12-05.

**You do not open several sessions.** You type one prompt in one session; that session becomes the lead and starts the teammates itself. Each teammate is a full Claude session with its own context, and teammates message each other and share a task list.

Before the first team:

- Teams are experimental and off by default. Enable them yourself with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in your `settings.json` `env`. This repository does not set it.
- Use an interactive session. A team cannot be started from `claude -p`.
- Say "agent team" and "teammates" in the prompt. Otherwise Claude may use ordinary subagents.

Team prompts:

```text
Create an agent team for this repository. Spawn three teammates and name
them api, web and deploy:
- api: use the backend-developer agent type; owns services/api
- web: use the nextjs-developer agent type; owns apps/web
- deploy: use the kubernetes-engineer agent type; owns deploy/helm
Agree the API contract first; api owns it. Each teammate works in its own
git worktree. Use Sonnet for each teammate. Wait for your teammates to
complete their tasks before proceeding. Do not merge or deploy.
```

```text
Create an agent team to review PR 142. Spawn three teammates: one on security
implications, one on performance impact, one on test coverage. Read-only.
Have them challenge each other's findings, then give me one report.
```

```text
Ask the web teammate to shut down.
```

Customizing a team:

| You want | Put this in the prompt |
|---|---|
| Names you can use later | "Name them `api`, `web` and `deploy`." The lead assigns names; telling it what to call each teammate makes them predictable. Then: "Ask the `web` teammate to..." |
| How many | "Spawn 3 teammates." Three to five works for most work |
| A role for each | One line per teammate: what it focuses on and what it owns |
| One of this workforce's agents | "using the `backend-developer` agent type". Its tools, model and instructions apply |
| A model | "Use Sonnet for each teammate", or a model per teammate |
| Who owns which files | A directory per teammate; two teammates editing one file overwrite each other |
| The lead to coordinate, not code | "Wait for your teammates to complete their tasks before proceeding." |
| An end | "Ask the `web` teammate to shut down." The team is removed when the lead's session exits |

Not customizable: the team's own name (it is derived from the session), a permission mode per teammate at start, and the team's files under `~/.claude/teams/`, which Claude Code overwrites: do not edit them.

What to expect:

| Topic | Fact |
|---|---|
| Terminals | One. By default every teammate runs inside the lead's terminal ("in-process"), which works in any terminal, including on Windows and in an editor's terminal |
| Talking to a teammate | Up and Down select a teammate, Enter opens it so you can type to it, Escape goes back; Ctrl+T shows the task list |
| Split panes | Optional: one pane per teammate needs `tmux` or iTerm2 (`teammateMode` in `settings.json`: `auto`, `tmux`, `iterm2`). On Windows run Claude Code inside WSL with `tmux` if you want panes |
| Teammate model | A model named in the prompt, else the agent type's `model:`, else `CLAUDE_CODE_SUBAGENT_MODEL`, else the lead's model. The force flag overrides the first two |
| Lead model | `opus`: the lead plans, splits the work and integrates |
| Size | Three to five teammates, about five or six tasks each |
| Files | Give each teammate its own directory; two teammates editing one file overwrite each other |
| Cost | Much higher than one session: every teammate is a full session |
| Limits | One team per session; teammates cannot start teams; in-process teammates are not restored by `/resume`; the lead cannot be changed |
| Approval | A teammate's message is never your approval. The gates are unchanged |

When separate sessions that you open yourself are the right tool: different repositories, or long-running unrelated work. Then each session is its own CEO, and you tell each one what the other owns. See [subagents vs Agent Teams](../operations/subagents-vs-teams.md) and [terminal management](../operations/terminal-management.md).
