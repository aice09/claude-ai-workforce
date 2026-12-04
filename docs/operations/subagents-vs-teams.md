---
description: "When to use Claude Code subagents, Agent Teams or separate sessions, with the documented limits of each."
---

# Orchestration: Main Session, Subagents, Agent Teams, Terminals

Checked against the Claude Code documentation (version 2.1.323) on 2026-12-05. Delegation contracts, review rules and approval boundaries are in `~/.claude/workforce-docs/WORKFLOW_PLAYBOOK.md`.

## The main session (the CEO)

The main Claude session is the coordinator and the owner's only interface. It plans, delegates, integrates results and reports. It delegates instead of filling its own context with implementation: a specialist's full working transcript stays in the specialist's context and only its report comes back.

It does the work itself when the task is small (a question, a one-file fix): a hand-off costs more than it saves.

## Subagents

A subagent is a specialist started for one task, with its own context window and tool limits. It works, reports once, and ends.

Use a subagent when:

- the task has a clear scope and a clear finish;
- the worker benefits from an isolated context;
- the result can come back as a report or a finished change;
- it needs little conversation with other workers.

Examples: code review, security assessment, research, test generation, documentation, a small feature.

Facts:

- Independent subagents can run in parallel; start them in the same turn.
- Subagents run in the background of the session. They appear in the session's own interface; no extra terminal is involved.
- Subagents load `~/.claude/CLAUDE.md` and project instructions, but not the session's auto memory. Put what they need in the task.
- Claude Code allows a subagent to start subagents (up to three levels) if it has the Agent tool. **None of this workforce's agents has it**, by design: one coordinator stays accountable. That is why leads such as `servicenow-architect` return a delegation plan instead of delegating.
- Agent files are read when a session starts. This session did pick up new files without a restart, but do not rely on it for edits to existing agents.
- Which model a subagent runs on depends on the agent file and the user's settings (`model-selection.md`).

## Agent Teams

An Agent Team is several full Claude sessions: one lead and teammates that message each other directly and share a task list.

Use a team when:

- several specialists must collaborate, not just report;
- workstreams are substantial and can be implemented independently;
- workers need to coordinate shared decisions as they go;
- independent perspectives on the same problem are valuable.

Examples: a complete PLM platform; a distributed storage management system; a complex ServiceNow integration; a multi-service application.

Do not use a team for routine work: it uses several times the tokens and adds coordination overhead.

Status:

- Agent Teams are **experimental** in Claude Code and disabled by default. They are enabled by setting `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in the user's `settings.json`. This repository does not enable them: that is a personal setting.
- **Interactive sessions only.** `claude -p` and the Agent SDK cannot start a team, so automated runs use subagents.
- **Starting one:** describe the team and its roles to the lead in plain language; it starts the teammates. A teammate can be based on a workforce agent definition: its tools, model and prompt apply (its `skills` field does not).
- With teams enabled, a subagent started *by name* may be launched as a teammate. Set the variable to `0` for a session where that is unwanted.
- **Communication:** direct messages between teammates; shared task list. Files live under `~/.claude/teams/<team>/` and `~/.claude/tasks/<team>/`.
- **Display modes:** `in-process` (default; all teammates inside one terminal, works anywhere including the VS Code terminal) or split panes (one pane per teammate; needs `tmux` or iTerm2). The setting is `teammateMode` (`auto`, `tmux`, `iterm2`).
- **Documented limitations:** in-process teammates are not restored when a session is resumed; task status can lag; shutdown can be slow; one team per session; no nested teams; the lead cannot be changed; no per-teammate permission mode at start; split panes need tmux or iTerm2.

Team rules for this workforce:

- The lead is the CEO for that project and acts as Engineering Manager.
- Give each teammate a module or directory it owns. Shared contracts are agreed first and owned by one teammate.
- Use separate git worktrees or branches when teammates implement in parallel.
- Reviews are done by a teammate or subagent that did not write the change.
- Approval gates are unchanged: a teammate's message is not the owner's approval.

## Choosing

| Situation | Mechanism |
|---|---|
| Question, small fix | Main session |
| One bounded task, or several independent read-only reviews | Subagents, in parallel where independent |
| Design → implement → review on one service | Subagents in sequence, CEO passing results along |
| Several services or modules built at the same time, with shared contracts | Agent Team, one teammate per workstream, plus subagents for reviews |
| Long-running separate projects | Separate Claude Code sessions, one per repository |
