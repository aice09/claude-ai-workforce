# Changelog

All notable changes to this project are recorded here. The format follows Keep a Changelog, and the project uses semantic versioning.

## [1.2.0] - 2026-12-05

### Changed

- The repository is named `lazy-carl`; "Claude AI Workforce Operating System" stays as its description. The old URL redirects.
- Agents install into the same department folders as in the repository (`~/.claude/agents/<department>/`). On the first install after this change, agents found directly in `agents/` are moved into their folder, local edits included, after a backup.

### Added

- Project image in the README and the documentation site.
- The documentation site is published to GitHub Pages from `main`.

## [1.1.0] - 2026-12-05

### Added

- Environment Engineering and Developer Workstation Operations department with one agent, `environment-engineer` (79 agents).
- `environment-check` skill: a tiered readiness check that runs at project start and on environment failures.
- Guides: environment engineering, WSL2 troubleshooting, developer workstation cleanup.
- CI: the PowerShell and bash examples in the documentation are syntax-checked.

### Changed

- `project-init` and `project-continue` include the environment readiness check.

## [1.0.1] - 2026-12-05

### Changed

- The repository is public. Vulnerabilities are reported through GitHub's private vulnerability reporting.
- `main` is protected by a ruleset: pull request required, CI checks required, no force-push or deletion.

## [1.0.0] - 2026-12-05

First release.

### Added

- 78 agents in ten department folders: architecture, engineering, platform, SRE, security, QA, AI and data, ServiceNow, management, specialized.
- Executive roles (CEO, CTO, CPO, COO, CISO) defined as roles held by the main session and existing agents; management roles; departments with leads and escalation paths.
- Nine-phase project lifecycle with four owner approval gates and three size tiers.
- Templates: `project-init`, `project-continue`, `project-release`, and a MkDocs project documentation scaffold.
- Nine `project-*` skills, generated from the templates.
- Upstream `subagent-catalog` commands (MIT, VoltAgent).
- Model selection guide, orchestration guide (subagents, Agent Teams, terminals), ServiceNow department guide.
- Scripts for install, update, status, publish, validate, backup and restore, for bash and PowerShell.
- CI: agent and configuration validation, script syntax, tests, MkDocs build.

### Migration

None: first release. On a machine that already has these files, the first install reports files that differ as conflicts and asks before overwriting.
