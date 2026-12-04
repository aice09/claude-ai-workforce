# Getting started

## Requirements

- Claude Code (checked with version 2.1.323).
- Python 3.9 or newer, for the scripts.
- Git.

## Install

```bash
git clone https://github.com/aice09/claude-ai-workforce.git
cd claude-ai-workforce
./scripts/install.sh --dry-run   # see what would change
./scripts/install.sh
```

On Windows PowerShell use `.\scripts\install.ps1`.

What the installer does, in order:

1. Validates the repository. If it does not validate, nothing is installed.
2. Detects the operating system and the local directory (`$CLAUDE_CONFIG_DIR`, otherwise `~/.claude`).
3. Compares every managed file with the local copy.
4. Writes a backup to `~/.claude/backups/workforce-<time>.tgz`.
5. Installs new files and updates files that are unchanged since it last installed them.
6. For a file you changed locally, shows the difference and asks. Without a terminal, or if you answer no, the local file is kept.
7. Checks the installed agents for duplicate names and broken frontmatter.
8. Records what it installed in `~/.claude/workforce/.installed.json`.

It never writes `settings.json`, `CLAUDE.md`, credentials, MCP configuration, plugins, projects or sessions.

## Activate the CEO role

Add the text in `examples/CLAUDE.md.snippet` to your own `~/.claude/CLAUDE.md`. That file is personal and is never edited by the installer.

## First use

Start a new Claude Code session (agents and skills are read at session start), then:

```text
CEO, initiate a new project called <name>. <one or two sentences>.
```

The CEO runs intake and returns questions and a proposed team. It does not write code until you have approved scope, architecture and plan. See the [walkthrough](projects/project-initialization.md).

## Keeping up to date

```bash
./scripts/update.sh     # pull the latest approved version and install it
./scripts/status.sh     # what differs between the repository and the local install
```

## Optional personal settings

These are choices for your own `settings.json`. The repository does not set them.

| Setting | Effect |
|---|---|
| `CLAUDE_CODE_SUBAGENT_MODEL` with `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` | Runs every subagent on one model to cap cost. See [model selection](models/model-selection.md). |
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` | Enables Agent Teams (experimental). See [subagents vs Agent Teams](operations/subagents-vs-teams.md). |
| A `Read(~/.claude/workforce/**)` permission rule | Lets a session in any project read the full operating-system document instead of the summary carried by each skill. |
