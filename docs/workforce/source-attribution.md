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

## Added 2026-12-05 (version 1.4.0)

**Copied and reformatted** (31 agents after curation in 1.6.0): upstream introduction and domain lists kept, frontmatter normalized, the upstream "context manager" protocol and progress-report templates removed, and this workforce's scope, operating rules and response format added. `powershell-5.1-expert` is named `powershell-5-1-expert` here.

`angular-architect`, `azure-infra-engineer`, `cli-developer`, `cpp-pro`, `csharp-developer`, `django-developer`, `docker-expert`, `electron-pro`, `email-deliverability-engineer`, `embedded-systems`, `fastapi-developer`, `flutter-expert`, `graphql-architect`, `java-architect`, `kotlin-specialist`, `laravel-specialist`, `market-researcher`, `mobile-developer`, `node-specialist`, `payment-integration`, `php-pro`, `powershell-5-1-expert`, `powershell-7-expert`, `prompt-engineer`, `seo-specialist`, `spring-boot-engineer`, `swift-expert`, `ux-researcher`, `vue-expert`, `websocket-engineer`, `windows-infra-admin`

**Domain checklist added to existing agents** (48 agents): a `## Domain checklist` section taken from the upstream agent named beside each. The rest of each file is unchanged. This supersedes the statement below that nothing from upstream was merged into the owner's original agents.

`accessibility-reviewer` (from accessibility-tester), `agent-engineer` (from mcp-developer), `ai-ml-engineer` (from machine-learning-engineer), `api-architect` (from api-designer), `application-security-reviewer` (from security-auditor), `architecture-advisor` (from architect-reviewer), `backend-developer` (from backend-developer), `business-analyst` (from business-analyst), `chaos-engineer` (from chaos-engineer), `cloud-engineer` (from cloud-architect), `code-reviewer` (from code-reviewer), `compliance-reviewer` (from compliance-auditor), `data-engineer` (from data-engineer), `data-scientist` (from data-scientist), `database-architect` (from database-optimizer), `database-engineer` (from database-administrator), `debugging-specialist` (from debugger), `dependency-auditor` (from dependency-manager), `devops-engineer` (from devops-engineer), `devsecops-engineer` (from security-engineer), `fullstack-developer` (from fullstack-developer), `game-systems-engineer` (from game-developer), `github-operations-manager` (from git-workflow-manager), `gitops-engineer` (from deployment-engineer), `golang-engineer` (from golang-pro), `incident-commander` (from incident-responder), `infrastructure-as-code-engineer` (from terraform-engineer), `kubernetes-engineer` (from kubernetes-specialist), `llm-architect` (from llm-architect), `migration-specialist` (from legacy-modernizer), `mlops-engineer` (from mlops-engineer), `network-engineer` (from network-engineer), `nextjs-developer` (from nextjs-developer), `penetration-tester` (from penetration-tester), `performance-engineer` (from performance-engineer), `platform-engineer` (from platform-engineer), `product-manager` (from product-manager), `project-manager` (from project-manager), `python-engineer` (from python-pro), `qa-engineer` (from qa-expert), `researcher` (from research-analyst), `rust-engineer` (from rust-engineer), `software-architect` (from refactoring-specialist), `sre-engineer` (from sre-engineer), `system-architect` (from microservices-architect), `technical-writer` (from technical-writer), `test-automation-engineer` (from test-automator), `typescript-engineer` (from typescript-pro)

**Curated in 1.6.0:** ten imports that duplicated an existing agent were removed (build-engineer, covered by devops-engineer; competitive-analyst, covered by market-researcher; dotnet-core-expert, covered by csharp-developer; iot-engineer, covered by embedded-systems; javascript-pro, covered by typescript-engineer and node-specialist; nlp-engineer, covered by ai-ml-engineer; react-specialist, covered by frontend-developer and nextjs-developer; scrum-master, covered by project-manager; sql-pro, covered by database-engineer; webhook-engineer, covered by backend-developer); the remaining imports got rewritten descriptions and a named general owner; numeric targets were removed from all domain checklists.

Every one of these files carries a comment naming its upstream source and commit.

## Not derived from upstream

The 45 agents that existed before 2026-12-05, `WORKFLOW_PLAYBOOK.md`, `README.md`, and the original `AGENT_CATALOG.md` and `manifest.json` are the owner's own workforce package. Several share a name with an upstream agent (`backend-developer`, `sre-engineer`, `code-reviewer` and others) but their text is independent; nothing from upstream was merged into them.
