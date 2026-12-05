<p align="center"><img src="docs/assets/lazy-carl-logo.png" alt="A person lying on their back with a cat, doing nothing" width="320"></p>
<p align="center"><sub>Illustration by NikoHayesss on TikTok (<a href="https://ph.pinterest.com/pin/890657263820899902/">source</a>).</sub></p>

# lazy-carl

**The Claude AI Workforce Operating System.** Carl lies down; the workforce does the work.

Documentation: https://aice09.github.io/lazy-carl/

A version-controlled Claude Code configuration: 110 specialist agents organized into departments, a CEO role for the main session, a nine-phase project lifecycle with owner approval gates, project templates, ten `project-*` skills, an `environment-check` startup skill and `/ceo-mode`. It includes an SEO specialist with a Python toolkit for real search data (`/project-seo`).

This repository is the source of truth. `~/.claude` is where an approved version is installed.

## Install

Three steps. You need Git, Python 3.9 or newer, and Claude Code.

**1. Copy the workforce into your Claude Code configuration.**

Linux, WSL2 or macOS:

```bash
git clone https://github.com/aice09/lazy-carl.git ~/lazy-carl && ~/lazy-carl/scripts/install.sh
```

Windows (PowerShell):

```powershell
git clone https://github.com/aice09/lazy-carl.git $HOME\lazy-carl; & $HOME\lazy-carl\scripts\install.ps1
```

The script copies the agents, skills, commands and templates into `~/.claude` (on Windows, `.claude` in your user folder). It backs up what is there first, asks before overwriting anything you changed, and never touches `settings.json`, `CLAUDE.md`, credentials, MCP configuration, plugins or session data. Add `--dry-run` to see what it would do without changing anything.

**2. Turn on the CEO role.** Paste the text of [examples/CLAUDE.md.snippet](examples/CLAUDE.md.snippet) into your own `~/.claude/CLAUDE.md` (create the file if you have none). The installer never edits that file for you.

**3. Start a new Claude Code session** and type `/agents`: the agents are listed. Then try `/project-status` in any repository.

Later:

| To | Linux, WSL2, macOS | Windows |
|---|---|---|
| Get the latest version | `~/lazy-carl/scripts/update.sh` | `& $HOME\lazy-carl\scripts\update.ps1` |
| See what differs from the repository | `~/lazy-carl/scripts/status.sh` | `& $HOME\lazy-carl\scripts\status.ps1` |
| Undo: restore a backup | `~/lazy-carl/scripts/restore.sh <archive>` | `& $HOME\lazy-carl\scripts\restore.ps1 <archive>` |

Backups are in `~/.claude/backups/`.

### Or install as a Claude Code plugin

```bash
claude plugin marketplace add aice09/lazy-carl
claude plugin install lazy-carl@lazy-carl
```

Inside a session the same is `/plugin marketplace add aice09/lazy-carl`, then `/plugin install lazy-carl@lazy-carl`. Remove it with `claude plugin uninstall lazy-carl@lazy-carl`.

The plugin gives you the agents, the skills, the catalog commands and the approval gate (switched on), and nothing is copied into `~/.claude`. Two differences from the script install: names carry the plugin prefix (`/lazy-carl:project-init`, agent `lazy-carl:backend-developer`), and the templates and reference documents are not included. Use one method, not both, or every agent appears twice.

Only want the agents, without the scripts? Copy the folders yourself: `cp -r agents/* ~/.claude/agents/`. You then manage updates by hand.

## Platforms

| Platform | Install | Checked by CI |
|---|---|---|
| Linux, WSL2 | `./scripts/install.sh` | Yes: validate, tests, install |
| Windows (PowerShell 7 or Windows PowerShell 5.1) | `.\scripts\install.ps1` | Yes: validate, tests, install |
| macOS | `./scripts/install.sh` | No |

Every script exists as `.sh` and `.ps1` and calls the same Python tool. The agents, skills and templates are plain Markdown and are the same on every platform.

## Optional first step: check your workstation

Before a project starts you can have the Environment Engineer inspect the machine. It is optional: `project-init` already runs a quick readiness check. Use this when the machine is new, the disk is tight, or builds fail for reasons that are not the code.

```text
CEO, before starting this project, ask the Environment Engineer to inspect
my workstation.

Identify missing dependencies, outdated tools, storage issues, cleanup
opportunities, and configuration problems.

Give me a report of what needs fixing. Do not delete anything or perform
destructive cleanup without approval.

Once the environment is ready, proceed with project initialization.
```

It reports first and changes nothing until you approve. `/environment-check full` does the same. See [environment engineering](docs/operations/environment-engineering.md).

## Use

```text
CEO, initiate a new project called Talaan. Build a secure, trusted, fast, and
scalable LDAPv3 directory server written in Rust.
```

More prompts, with the model to choose for each and what the workers run on: [prompt playbook](docs/projects/prompt-playbook.md).

In an existing repository: `/project-status`, `/project-continue`, `/project-review`, `/project-security`, `/project-architecture`, `/project-deploy`, `/project-document`, `/project-release`.

## CEO Mode

The CEO works in one of two modes:

- **Supervised** (the default): you approve the designated decisions, and every push, merge, release and deployment.
- **Independent**: say "CEO, make this happen. Finish the project and deliver everything." The CEO decides implementation and architecture, runs the backlog to the end, and pushes, merges, releases and deploys as far as your policy allows. Department leads approve within their delegation. You get one completion report instead of a stream of questions.

Hard boundaries stay yours in both modes: deleting data or infrastructure, credentials, access, security controls, spending and force-push. In your own policy file you can hand data deletion, infrastructure destruction and force pushes to non-protected branches to the CEO, which consults the advisor when it needs a second opinion; backup and home-folder wipes, credentials and force pushes to main stay yours (see [CEO Mode](docs/operations/ceo-mode.md#handing-more-to-the-ceo)).

```bash
./scripts/ceo-mode.sh status        # or /ceo-mode status in a session
./scripts/ceo-mode.sh independent   # or "CEO, switch to Independent CEO mode"
```

The policy is `~/.claude/lazy-carl/ceo-policy.json` (example: [examples/ceo-policy.json](examples/ceo-policy.json)). See [CEO Mode](docs/operations/ceo-mode.md).

## Approval gate

Pushing, tagging, merging, publishing, deploying and destroying are stopped by a hook, not only by instructions:

- **Supervised:** the main session must get your approval at the permission prompt, and subagents and teammates are denied.
- **Independent:** the gate lets through what the CEO policy authorizes for that caller, and leaves the decision to your own Claude Code permissions. It never grants anything itself.

Every decision is logged to `~/.claude/lazy-carl/audit.jsonl`. The plugin switches the gate on; with the script install you merge [examples/hooks-settings.json](examples/hooks-settings.json) into your `settings.json`. See [approval gate](docs/operations/approval-gate.md).

## Subagents, Agent Teams or separate sessions

| Use | When | What you do |
|---|---|---|
| The main session alone | A question, a one-file fix | Just ask |
| **Subagents** (the default) | One bounded task, or several independent tasks whose results only need to come back as reports: a review, a security check, research, tests, one feature | Ask the CEO, or name the agent. They run inside your session |
| **Agent Team** | Several substantial workstreams built at the same time, where the workers must talk to each other and agree shared contracts | One prompt in one session (below). Costs much more: every teammate is a full session |
| **Separate sessions** you open yourself | Different repositories, or long unrelated work | One terminal and one `claude` per repository; tell each what the other owns |

### Agent Teams

**You do not open multiple sessions.** You type one prompt in one interactive session. That session becomes the lead and starts the teammates itself, all in the same terminal. Up and Down select a teammate, Enter lets you type to it.

Teams are experimental in Claude Code and off by default: set `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in the `env` of your own `settings.json`. Say "agent team" in the prompt, otherwise Claude may use ordinary subagents.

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

Customizing the team:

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

More prompts and the model to choose for each: [prompt playbook](docs/projects/prompt-playbook.md). Details: [subagents vs Agent Teams](docs/operations/subagents-vs-teams.md).

## Layout

| Path | Contents | Installed to |
|---|---|---|
| `agents/<department>/` | Agent definitions | `~/.claude/agents/<department>/` |
| `skills/` | `project-*` skills, generated from `templates/` | `~/.claude/skills/` |
| `commands/` | Upstream catalog commands | `~/.claude/commands/` |
| `templates/` | Project prompts and the MkDocs documentation scaffold | `~/.claude/templates/` |
| `rules/` | None shipped | `~/.claude/rules/` |
| `docs/` | Documentation site; some pages are also installed as runtime references | see `install-map.tsv` |
| `scripts/` | Install, update, publish, validate, backup, restore, status | not installed |
| `tests/` | Tests for the scripts | not installed |
| `examples/` | `CLAUDE.md` snippet, project settings override, prompts | not installed |

## Scripts

| Script | Does |
|---|---|
| `scripts/install.sh` | Back up, install, validate. `--dry-run` shows the plan; `--yes` overwrites local changes without asking. |
| `scripts/update.sh` | `git pull --ff-only`, then install |
| `scripts/status.sh` | Show differences between this repository and the local install |
| `scripts/publish.sh` | Copy local edits into a new branch here for review; never commits or pushes |
| `scripts/validate.sh` | Run every repository check (the same ones CI runs) |
| `scripts/backup.sh`, `scripts/restore.sh <archive>` | Archive or restore the managed local files |

Each has a `.ps1` twin.

## Documentation

`docs/` builds with MkDocs: `pip install -r requirements-docs.txt && mkdocs serve`. Start at [docs/getting-started.md](docs/getting-started.md). Changing the workforce: [CONTRIBUTING.md](CONTRIBUTING.md). Versions: [CHANGELOG.md](CHANGELOG.md).

## Licence

MIT. Parts derive from VoltAgent/awesome-claude-code-subagents (MIT); see [docs/workforce/source-attribution.md](docs/workforce/source-attribution.md).
