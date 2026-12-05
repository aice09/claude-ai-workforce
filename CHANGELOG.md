# Changelog

All notable changes to this project are recorded here. The format follows Keep a Changelog, and the project uses semantic versioning.

## [1.7.1] - 2026-12-05

### Added

- SEO toolkit reads credentials from a private file (`~/.config/lazy-carl/seo.env`, or `SEO_ENV_FILE`), so no shell profile has to change; environment variables still win. `seo.py status` shows whether the file exists.

## [1.7.0] - 2026-12-05

### Added

- `/project-seo` skill: runs an SEO engagement with `seo-specialist` through an eleven-step flow, from intake to monitoring, with the owner approving each backlog item that changes a site or publishes content.
- SEO toolkit in `skills/project-seo/scripts/` (Python, ports and adapters): a robots-aware crawler with technical audit (BeautifulSoup, optional Playwright rendering), PageSpeed Insights, Search Console, GA4, Semrush and Ahrefs adapters, JSON reports, execution history and a prioritized backlog stored in the target project's `.seo/`; a generated `.seo/.gitignore` keeps reports and history (private analytics) out of git and commits the backlog. Every metric is labelled measured, estimate or unavailable. HTTP calls retry with backoff.
- SEO specialist documentation page (`docs/workforce/seo.md`), installed as `workforce-docs/SEO.md`.
- Tests for the toolkit, including a crawl against a local server; CI installs `beautifulsoup4` for them.

### Changed

- `seo-specialist` rewritten as an SEO strategist with six capabilities (technical, keywords, content, competitors, backlinks, analytics), data provenance and no-fabrication rules, a white-hat rule and structured output. **Tools widened:** `Bash` (to run the toolkit) and `Write` (reports under `.seo/`, briefs under `docs/seo/`) added.

## [1.6.0] - 2026-12-05

### Added

- Approval gate: a PreToolUse hook that sends push, tag, merge, publish, deploy and destroy commands to the owner's permission prompt and denies them to subagents and teammates. On with the plugin; one settings block to merge with the script install.
- `install --prune` removes unchanged files that the installer put in place and that have left the repository.

### Changed

- Imported agents curated: ten that duplicated an existing agent are removed (110 agents in total), the other 31 have rewritten descriptions and a named general owner.
- Numeric targets removed from all domain checklists.

## [1.5.0] - 2026-12-05

### Added

- The repository is a Claude Code plugin marketplace: `claude plugin marketplace add aice09/lazy-carl`, then `claude plugin install lazy-carl@lazy-carl`. The manifests are generated and checked by `validate`.
- Documentation site: descriptive home page title, page descriptions, Open Graph and Twitter card tags.
- README: three-step install, when to use subagents, Agent Teams or separate sessions, and how to customize a team.

### Fixed

- A backup taken in the same second as an earlier one overwrote it; restoring right after a backup could fail. Backup names are now unique.

### Changed

- The README and the site use the transparent image, with a credit to the illustrator; the site header shows the name only.

## [1.4.0] - 2026-12-05

### Added

- 41 agents imported from VoltAgent/awesome-claude-code-subagents (MIT) and reformatted: languages and frameworks, mobile, Docker, Windows and PowerShell, Azure, prompt and NLP engineering, payments, SEO, embedded and IoT, email deliverability, Scrum, UX and market research. 120 agents in total.

### Changed

- 48 existing agents gain a `## Domain checklist` section adapted from their upstream counterpart.

## [1.3.0] - 2026-12-05

### Added

- Prompt playbook: ten prompts with the session model to choose, what the workers run on, and how to start an Agent Team from one session.
- The optional workstation check before a project is described in the README, getting started and environment engineering.
- Every diagram on the documentation site has a full-size view, a downloadable Mermaid file and a copyable source block.
- CI validates and runs the tests on Windows, and runs the scripts under Windows PowerShell 5.1.

### Changed

- ServiceNow is a sub-department of Specialized Engineering (`agents/specialized/servicenow/`). The installer moves installed agents to their new folder.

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
