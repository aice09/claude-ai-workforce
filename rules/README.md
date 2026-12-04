# Rules

No rules are shipped. Claude Code loads personal rules from `~/.claude/rules/*.md` into every session and every subagent, so a rule placed here would change behavior in all projects. The workforce keeps its standing instructions in two places instead: the playbook imported by the user's own `CLAUDE.md` (see `examples/CLAUDE.md.snippet`) and the short summary inside each `project-*` skill.

If a rule is added later, it goes in this directory and the installer will copy it to `~/.claude/rules/`.
