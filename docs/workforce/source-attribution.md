# Source Attribution

## Upstream

| | |
|---|---|
| Project | awesome-claude-code-subagents |
| Author | VoltAgent and contributors |
| URL | https://github.com/VoltAgent/awesome-claude-code-subagents |
| Commit used | `ed74d115b7fb7026a22a4f816a8e3250f425e3b4` (2026-11-02) |
| Parts used | `categories/` (166 agent definitions), `tools/subagent-catalog/` |
| Licence | MIT, Copyright (c) 2025 VoltAgent |
| Licence text | `LICENSE-awesome-claude-code-subagents.txt` in this directory (unmodified copy) |

The MIT licence requires the copyright notice and permission notice to accompany copies or substantial portions of the software. That notice is the licence file above. There is no other attribution requirement and no trademark or patent clause.

## What derives from upstream

**Copied unmodified** (MIT notice applies directly):

- `~/.claude/commands/subagent-catalog/search.md`
- `~/.claude/commands/subagent-catalog/fetch.md`
- `~/.claude/commands/subagent-catalog/list.md`
- `~/.claude/commands/subagent-catalog/invalidate.md`
- `~/.claude/commands/subagent-catalog/config.sh`

**Adapted** (role and scope taken from upstream, text rewritten):

| Local agent | Upstream agent(s) |
|---|---|
| `database-engineer` | `database-administrator`, `postgres-pro`, `database-optimizer` |
| `infrastructure-as-code-engineer` | `terraform-engineer` |
| `cloud-engineer` | `cloud-architect` |
| `devsecops-engineer` | `security-engineer` |
| `penetration-tester` | `penetration-tester` |
| `chaos-engineer` | `chaos-engineer` |
| `llm-architect` | `llm-architect` |
| `mlops-engineer` | `mlops-engineer` |
| `data-scientist` | `data-scientist`, `data-analyst` |
| `rust-engineer` | `rust-engineer` |
| `python-engineer` | `python-pro` |
| `typescript-engineer` | `typescript-pro` |
| `golang-engineer` | `golang-pro` |
| `nextjs-developer` | `nextjs-developer` |

**Created here, upstream consulted for scope only:** `distributed-systems-engineer` (`microservices-architect`), `agent-engineer` (`mcp-developer`), `model-evaluation-specialist` (`prompt-engineer`).

**Created here, no upstream equivalent:** `gitops-engineer`, `linux-systems-engineer`, `hpc-gpu-infrastructure-engineer`.

Each of these 20 files carries an `<!-- Origin: ... -->` comment naming its upstream source and commit.

## Not derived from upstream

The 45 agents that existed before 2026-12-05, `WORKFLOW_PLAYBOOK.md`, `README.md`, and the original `AGENT_CATALOG.md` and `manifest.json` are the owner's own workforce package. Several share a name with an upstream agent (`backend-developer`, `sre-engineer`, `code-reviewer` and others) but their text is independent; nothing from upstream was merged into them.
