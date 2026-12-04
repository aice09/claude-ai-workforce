# Synchronization and configuration separation

## Two places, one direction

| | Role |
|---|---|
| GitHub repository | Canonical source of truth. Every change is reviewed and validated here. |
| Local `~/.claude` | Installed runtime. Claude Code reads it. It receives approved versions from the repository. |

Changes flow repository → local through `install` and `update`. A local experiment flows back only through `publish`, a branch and a pull request. CI never writes to anyone's machine: installing is always a command the owner runs.

## What is managed and what is personal

| Managed by the repository | Personal: never read, written or committed |
|---|---|
| `agents/<department>/*.md` | `settings.json`, `settings.local.json` |
| `skills/project-*/` | `CLAUDE.md` (a snippet is provided to paste) |
| `commands/subagent-catalog/` | `.credentials.json`, tokens, API keys |
| `templates/` | MCP server configuration (`.claude.json`, `.mcp.json`) |
| `workforce/*.md`, `workforce-docs/*.md` listed in `install-map.tsv` | Plugins, marketplaces |
| `rules/` (none shipped) | `projects/`, `sessions/`, memory, history |
| | Model, provider and authentication choices |
| | Host names, IP addresses, paths, anything about one machine |

`.gitignore` blocks the personal files by name, and `scripts/validate.sh` fails if a commit contains a private IP address, a home-directory path, an email address, a token, a key or an inline secret.

Local files the installer does not know about (your own agents, extra skills, notes) are left alone. They are reported by `publish` as candidates, never copied automatically.

## Commands

| Task | Command | Behavior |
|---|---|---|
| First install | `scripts/install.sh` | Validate, back up, install, validate the result |
| See differences | `scripts/status.sh` | `new`, `update`, `conflict`, `orphan`; exit 1 if anything differs |
| Update from GitHub | `scripts/update.sh` | `git pull --ff-only`, then install |
| Publish a local change | `scripts/publish.sh` | New branch with your local edits copied in; you review, commit, push and open a pull request |
| Validate | `scripts/validate.sh` | The checks CI runs |
| Back up | `scripts/backup.sh` | `~/.claude/backups/workforce-<time>.tgz`, without credentials or session data |
| Restore | `scripts/restore.sh <archive>` | Saves the current state first, then restores after confirmation |

## How overwriting is decided

The installer records a hash of each file it installs. On the next run, for a file that differs from the repository:

- local file unchanged since the last install → **update**, applied without asking;
- local file changed, or present before the first install → **conflict**: the difference is shown and you are asked. The default is to keep the local file. `--yes` overwrites all conflicts.

A file removed from the repository is reported as an **orphan** and left in place; delete it yourself if you no longer want it.

## Pages installed under two names

Some local files are assembled from several documentation pages (`operating-system.md` is five pages joined). `publish` cannot split a local edit back into pages, so it reports those as `manual`: edit the pages in the repository.
