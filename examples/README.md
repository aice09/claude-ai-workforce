# Examples

| File | Use |
|---|---|
| `CLAUDE.md.snippet` | Text to add to your own `~/.claude/CLAUDE.md`. The installer never edits that file. |
| `project-settings.local.json` | Per-project model override: copy to a repository's `.claude/settings.local.json` to let agent files choose their own model tier in that project. |
| `ceo-policy.json` | An Independent CEO Mode policy: copy to `~/.claude/lazy-carl/ceo-policy.json` (or a project's `.claude/lazy-carl/`) and adjust. See `docs/operations/ceo-mode.md`. |
| `hooks-settings.json` | The approval gate wiring for a script install: merge its `hooks` block into `~/.claude/settings.json`. |
| `prompts.md` | Ready-to-use requests for starting, continuing, reviewing and releasing a project. |
