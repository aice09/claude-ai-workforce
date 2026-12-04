# Changelog

All notable changes to this project are recorded here. The format follows Keep a Changelog, and the project uses semantic versioning.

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
