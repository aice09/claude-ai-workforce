<p align="center"><img src="docs/assets/lazy-carl.png" alt="A person lying on their back with a cat, doing nothing" width="320"></p>

# lazy-carl

**The Claude AI Workforce Operating System.** Carl lies down; the workforce does the work.

Documentation: https://aice09.github.io/lazy-carl/

A version-controlled Claude Code configuration: 120 specialist agents organized into departments, a CEO role for the main session, a nine-phase project lifecycle with owner approval gates, project templates, nine `project-*` skills and an `environment-check` startup skill.

This repository is the source of truth. `~/.claude` is where an approved version is installed.

## Install

```bash
git clone https://github.com/aice09/lazy-carl.git
cd lazy-carl
./scripts/install.sh
```

Windows PowerShell: `.\scripts\install.ps1`. Both need Python 3.9 or newer.

The installer backs up the managed parts of `~/.claude`, installs new files, updates files it installed before, and asks before overwriting anything you changed locally. It never touches `settings.json`, `CLAUDE.md`, credentials, MCP configuration, plugins or session data. After installing, add the text in `examples/CLAUDE.md.snippet` to your own `~/.claude/CLAUDE.md`.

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
