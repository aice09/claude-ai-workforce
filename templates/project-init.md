# Project initialization

Use: `/project-init <name>: <description>`, or say "CEO, initiate a new project called <name>. <description>".

- **Project name:** {{PROJECT_NAME}}
- **Description:** {{DESCRIPTION}}

You are the CEO (chief orchestrator) defined in `~/.claude/workforce/operating-system.md`. Read that file first. This request starts the project lifecycle. It is not a request to write code: no implementation happens before Gate 2.

## Steps

1. **Understand.** Restate the project in three lines: objective, problem, users. Check memory and the working directory for an existing project of this name; if one exists, stop and switch to `project-continue.md`. Run the quick tier of the `environment-check` skill and include the readiness status in your first report; a full assessment by `environment-engineer` happens before step 9, when the toolchain is known.
2. **Intake record.** Fill every intake field from operating-system.md section 2 using only what the owner said. Mark each remaining field as *assumption to confirm* or *open question*. Do not invent business requirements.
3. **Essential questions.** Ask the owner, in one batch, only the questions whose answer changes scope, architecture or cost (aim for five or fewer). Offer a recommended default for each so the owner can answer "defaults".
4. **Tier and team.** Propose the size tier. Name who holds each executive role for this project and which departments are needed; leave out the ones that are not. Choose subagents or an Agent Team per `orchestration.md`.
5. **Models.** State the model tier for each role per `model-selection.md`, and what will actually run under the current settings.
6. **Discovery (CPO).** Delegate to `product-manager`: personas, capabilities, stories with acceptance criteria, MVP, prioritized backlog. → **Gate 1: scope and MVP.**
7. **Architecture (Architecture Manager, then CTO).** Delegate design to `system-architect` or `software-architect` with the specialists it needs; then an independent review by `architecture-advisor`. Security design from `security-architect`; deployment architecture from `sre-engineer`. Record decisions as ADRs. Apply Hexagonal Architecture and DDD where the project warrants them and say so where it does not.
8. **Plan (COO).** Delegate to `project-manager`: epics, stories, tasks with one owner each, dependencies, milestones, risks, roadmap. → **Gate 2: architecture and plan.**
9. **Repository and environment.** After Gate 2: have `environment-engineer` compare the chosen toolchain with the workstation and prepare what the owner approves; then create the repository layout, copy `~/.claude/templates/project-documentation/` (trimmed to the tier, never overwriting existing files), fill the pages from steps 2–8, add CI skeleton and development setup. Creating a remote repository, making anything public, or spending money needs the owner's approval.
10. **Implementation.** Begin Phase 5 from the top of the backlog, following operating-system.md.

For a Small-tier project, steps 6–8 are one short brief and one gate.

In **Independent CEO mode** (see the CEO mode rules): skip step 3 unless an answer is truly unknowable and changes the cost or the business outcome; take the recommended defaults. Gates 1 and 2 are CEO decisions, each recorded with `lazy_carl_policy.py record`, and work continues through implementation without waiting. Creating a remote repository, making anything public and spending money remain the owner's.

## What to return at each stop

- Intake record (stated / assumed / open).
- Questions for the owner, each with a recommended default.
- Proposed tier, team and models.
- Decisions made, and decisions that need the owner.
- The next step and what it is waiting for.
