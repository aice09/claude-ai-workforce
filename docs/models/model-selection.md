---
description: Choosing Opus, Sonnet or Haiku for Claude Code subagents, and how CLAUDE_CODE_SUBAGENT_MODEL overrides agent files.
---

# Model Selection

Verified on 2026-12-05 with Claude Code 2.1.323 on the maintainer's account by running one request per alias.

| Alias | Resolved to | Available when checked |
|---|---|---|
| `opus` | `claude-opus-5-5` | yes |
| `sonnet` | `claude-sonnet-5-5` | yes |
| `haiku` | `claude-haiku-5-5` | yes |
| `fable` | `claude-fable-5-2` | yes |

Aliases follow the newest model of each tier, so agent files use aliases, not full IDs. Availability depends on the account and provider: re-check with `claude -p "ok" --model <alias>` after an account or provider change. The documentation also lists `default`, `best`, `opusplan`, `sonnet[1m]` and `opus[1m]`; these were not tested here.

## Selection matrix

Score the task, not the agent's title. Move up a tier when two or more of the first four criteria are high; move down when speed and volume dominate and a mistake is cheap to catch.

| Criterion | Haiku | Sonnet | Opus |
|---|---|---|---|
| Reasoning complexity | One step, clear rule | Multi-step, familiar ground | Novel, ambiguous, many interacting constraints |
| Coding complexity | Mechanical edits, boilerplate | Features, refactors, tests | Concurrency, consensus, subtle invariants |
| Context required | One file or one document | A module or service | Several systems or a long history |
| Expected output quality | Draft or classification | Ships after review | Decisions others build on |
| Execution speed | Fastest | Fast | Slowest |
| Token consumption and cost | Lowest | Middle | Highest |
| Task criticality | Low; easy to redo | Normal; caught by review | High; a wrong answer is expensive or hard to detect |

## Assignment by role

| Tier | Use for | Agents declared at this tier |
|---|---|---|
| **Opus** | Executive orchestration of complex projects; principal architecture; complex investigations; critical security architecture; hard distributed-systems problems | 24: architects, `architecture-advisor`, security architects and reviewers, `incident-commander`, `distributed-systems-engineer`, `storage-engineer`, `sre-engineer`, `penetration-tester`, `llm-architect`, `hpc-gpu-infrastructure-engineer`, `servicenow-architect`, `servicenow-security-specialist` and others |
| **Sonnet** | Standard implementation; project management; code review; QA and testing; infrastructure engineering; documentation that needs substantial reasoning | 89: developers, imported language and framework specialists, language engineers, platform and DevOps agents, QA, most ServiceNow agents |
| **Haiku** | Research classification; simple reviews; documentation updates; metadata extraction; routine validation; repetitive tasks | 7: `seo-specialist`, `competitive-analyst`, `market-researcher`, `researcher`, `technical-writer`, `dependency-auditor`, `github-issue-triage` |

The exact tier of each agent is the `model:` line in its file and the table in `~/.claude/workforce-docs/AGENT_CATALOG.md`.

## What actually runs

Order of precedence for a subagent's model, per the Claude Code documentation: the per-call model parameter, then the agent file's `model:`, then `CLAUDE_CODE_SUBAGENT_MODEL`, then the main session's model. Setting `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` makes the environment variable override the first two.

**Forced-model policy (optional).** A user who wants to cap cost can set `CLAUDE_CODE_SUBAGENT_MODEL=haiku` with `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` in their personal `settings.json`. Every subagent then runs on Haiku whatever its file says. That setting is personal and is not part of this repository.

Operating rule while such a setting is in force:

1. Haiku does the first investigation.
2. Every conclusion carries evidence (file and line, command output).
3. Uncertain or high-impact conclusions on architecture, security, data, distributed systems or infrastructure go to the Opus advisor before anyone acts on them.
4. Tests and an independent review are required before anything ships.
5. A Haiku conclusion is never production approval.

## Overrides

| Level | How | Effect |
|---|---|---|
| Agent | `model:` in `~/.claude/agents/<department>/<name>.md` | The intended tier. Honored only when the force flag is off. |
| Project | `env` in that repository's `.claude/settings.json` (shared) or `.claude/settings.local.json` (personal) | Project settings take precedence over user settings, so a project can set its own `CLAUDE_CODE_SUBAGENT_MODEL`, or set `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` to `0` to let agent files decide. Tested 2026-12-05: with the force flag set to `0` in a project's `.claude/settings.json`, `software-architect` ran on `claude-opus-5-5`, its declared tier. |
| Project agent | A same-named agent in the repository's `.claude/agents/` | Replaces the user-level definition for that project. |
| Session | `claude --model <alias>` or `/model` | Main session only. |
| Call | The model parameter when the CEO starts a subagent | Ignored while the force flag is on. |

Suggested project override for a project where architecture or security quality matters more than cost (for example a directory server or a storage system): in that repository's `.claude/settings.local.json`,

```json
{ "env": { "CLAUDE_CODE_SUBAGENT_MODEL_FORCE": "0" } }
```

This is a cost decision and belongs to the owner. Do not change global provider, authentication or model settings as part of project work.

Agent Team teammates resolve their model differently (spawn prompt, then definition, then the environment variable, then the lead's model, per the documentation). Whether the force flag also applies to teammates is not documented and was not tested.
