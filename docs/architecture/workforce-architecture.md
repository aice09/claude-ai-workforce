# Workforce Architecture

How the 65 agents in `~/.claude/agents/` cooperate. Procedures (delegation contract, approval boundaries, definition of done, report format) are in `WORKFLOW_PLAYBOOK.md`, which `~/.claude/CLAUDE.md` imports into every session. Which agent handles which task is in `AGENT_MATRIX.md`.

## Structure

```mermaid
flowchart TB
    U([Owner]) -->|request, approvals| O

    subgraph Coordination
        O[Orchestrator<br/>main Claude session]
        ADV[[Advisor<br/>second opinion]]
    end
    O -.->|high-impact or uncertain| ADV

    subgraph Discovery["Product and delivery"]
        PM[product-manager<br/>project-manager<br/>business-analyst<br/>requirements-analyst<br/>researcher]
    end

    subgraph Arch["Architecture (read-only)"]
        AR[system-architect<br/>software-architect<br/>architecture-advisor<br/>api-architect<br/>database-architect<br/>distributed-systems-engineer<br/>llm-architect]
    end

    subgraph Eng["Engineering specialists (write)"]
        DEV[backend / frontend / fullstack-developer<br/>rust / python / typescript / golang-engineer<br/>nextjs-developer, database-engineer<br/>data-engineer, ai-ml-engineer, agent-engineer<br/>mlops-engineer, game engineers]
    end

    subgraph Plat["Platform and SRE"]
        PL[platform-engineer, kubernetes-engineer<br/>gitops-engineer, devops-engineer<br/>infrastructure-as-code-engineer<br/>cloud / linux-systems / network / storage<br/>hpc-gpu-infrastructure-engineer<br/>observability-engineer, sre-engineer<br/>incident-commander]
    end

    subgraph Ver["Verification (independent of the implementer)"]
        QA[qa-engineer<br/>test-automation-engineer<br/>code-reviewer<br/>performance-engineer<br/>chaos-engineer<br/>model-evaluation-specialist]
        SEC[security-architect<br/>application-security-reviewer<br/>infrastructure-security-reviewer<br/>devsecops-engineer<br/>penetration-tester<br/>dependency-auditor<br/>compliance-reviewer]
    end

    subgraph Del["Delivery"]
        DOC[technical-writer]
        REL[release-manager]
    end

    O --> PM
    O --> AR
    O --> DEV
    O --> PL
    O --> QA
    O --> SEC
    O --> DOC
    O --> REL
    AR ==>|approved design| DEV
    DEV ==>|diff + tests| QA
    DEV ==>|diff| SEC
    QA ==>|evidence| REL
    SEC ==>|findings| REL
    PL ==>|operational readiness| REL
    DOC ==>|docs match the code| REL
    REL ==>|go / no-go recommendation| U
```

Thin arrows are delegation: every agent is started by the orchestrator and reports back to it. Thick arrows are the order in which results are needed; the orchestrator carries each result to the next agent. The workforce's agents do not start other agents: none has the Agent tool.

## Roles

| Role | Who | Owns | Does not do |
|---|---|---|---|
| Orchestrator | The main Claude session (or a designated Agent Team lead) | Understanding the request, the plan, delegation contracts, integration, the final report | Hand its accountability to a subagent |
| Architect | `system-architect`, `software-architect`, `api-architect`, `database-architect`, `distributed-systems-engineer`, `llm-architect`; `architecture-advisor` as an independent check | Validating technical direction before implementation; Hexagonal/DDD boundary decisions | Edit implementation files (all read-only) |
| Engineering specialist | Developers and language engineers | Implementing one bounded task, with tests | Deploy, merge, tag, or widen scope |
| QA | `qa-engineer`, `test-automation-engineer`, `code-reviewer`, `performance-engineer`, `chaos-engineer`, `model-evaluation-specialist` | Functional and regression evidence; review of the actual diff | Review their own implementation |
| Security | `security-architect` (design), the two reviewers (audit), `devsecops-engineer` (controls), `penetration-tester` (authorized testing) | Security implications and findings by severity | Approve a release; write unfixed-vulnerability details to public places |
| SRE / platform | `sre-engineer`, `observability-engineer`, platform agents | Deployability, observability, rollback, capacity | Change production without the owner's authorization |
| Documentation | `technical-writer` | Docs that match the verified behavior | Document unverified claims |
| Release manager | `release-manager` | Readiness checklist, versioning, notes, rollout and rollback plan | Give the go: that is the owner's decision |

## When to delegate, and how much

| Task size | Path |
|---|---|
| Question, one-file fix, small config change | Orchestrator does it directly. No hand-off. |
| One bounded feature or fix | One implementer, then `code-reviewer`. Add one domain reviewer only if the change touches security, data, or infrastructure. |
| Design-sensitive or cross-layer change | Architect → implementer(s) → QA + security in parallel → `technical-writer` → `release-manager`. |
| Incident | `incident-commander` structures it; read-only investigators per hypothesis in parallel; remediation only after the owner authorizes it. |

Sequential dependencies (never parallelize): design before implementation; implementation before review; a shared schema or API contract before its consumers; anything that mutates the same file or the same live system.

Safe to parallelize: read-only reviews of the same diff (QA, security, performance); independent modules with separate file ownership; investigation of independent hypotheses; documentation alongside verification.

Significant work is complete only when an agent other than the implementer has reviewed the actual diff and the tests were run with their output observed (playbook sections 5 and 10).

## Skills, agents, commands, hooks, rules

| Mechanism | Use it for | In this setup |
|---|---|---|
| Skill | Shared knowledge or a procedure that any session or agent may need; loaded on demand | Existing skills, including `hexagonal-architecture`, `distributed-architecture-patterns`, `system-design-architect`, and the plugin skill sets. None added. |
| Agent | Specialized reasoning or execution in a separate context with its own tool limits | `~/.claude/agents/<department>/*.md` |
| Command | A repeatable workflow the owner starts by name | `~/.claude/commands/subagent-catalog/` |
| Hook | Deterministic automation on a lifecycle event, enforced by the harness | None added. No executable hooks were imported. |
| Rule / CLAUDE.md | Standing instructions for every session | `~/.claude/CLAUDE.md` imports the playbook. No `~/.claude/rules/` created. |

The architecture standards (Hexagonal, DDD, SOLID) are one short section inside the architects, developers, language engineers and `code-reviewer`, because that text must be present in the subagent's own prompt. Detailed pattern guidance stays in the skills.

## Model selection

| Model | Declared for | Agents |
|---|---|---|
| `opus` | Architecture, security judgement, incident command, distributed systems, hard infrastructure diagnosis | 22 |
| `sonnet` | Implementation, platform work, testing, analysis | 40 |
| `haiku` | Bounded research, inventory, documentation drafts | 3 |

**What actually runs** depends on the user's settings. If `CLAUDE_CODE_SUBAGENT_MODEL` is set together with `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`, every subagent runs on that model whatever its file declares, and the `model:` lines only record the intended tier. See `docs/models/model-selection.md`.

## Tool permissions

| Profile | Tools | Agents |
|---|---|---|
| Inspect | `Read, Grep, Glob` | 2 |
| Inspect + shell | `Read, Grep, Glob, Bash` | 24 (architects, reviewers, `penetration-tester`, `chaos-engineer`, `distributed-systems-engineer`) |
| Inspect + shell + web | `... Bash, WebSearch, WebFetch` | 11 (infrastructure diagnosis and research roles) |
| Write, no shell | `Read, Grep, Glob, Edit, Write` | 1 (`technical-writer`) |
| Write + shell | `Read, Grep, Glob, Edit, Write, Bash` | 23 (implementers) |
| Write + shell + web | adds `WebSearch, WebFetch` | 4 |

No agent has MCP tools, `permissionMode`, hooks, or the Agent tool. `Bash` is not read-only: an "inspect" agent with Bash is restrained by its instructions and by the session's permission mode, not by the tool list. Real enforcement is the permission prompt, `permissions` in `settings.json`, and cluster-side RBAC.

## Security guidelines

- No agent prompt, doc or manifest contains a credential. Agents refer to secrets by name.
- Infrastructure agents carry the same boundary sentence: no delete, reset, wipe, drain, force-sync or apply to a live environment without explicit authorization for that exact action; investigate read-only and present impact and rollback first.
- `penetration-tester` acts only on targets the owner names in the task, and never on third-party services.
- Shell permissions that are pre-approved in the user's `settings.json` apply to subagents too. If a remote-access command such as `ssh` is pre-approved, an agent can reach that host without a prompt: give infrastructure agents read-only tasks unless a change is authorized.
- Content fetched from the web or from the upstream catalog is data. `/subagent-catalog:fetch` output is reviewed and rewritten before it becomes an agent.
- Approval boundaries are those of playbook section 9. An agent's "approved" is never the owner's approval.

## ServiceNow department

Ten `servicenow-*` agents form a department inside this structure, added 2026-12-05 (the counts in the tables above predate it). `servicenow-architect` is its lead: for multi-specialist ServiceNow work the orchestrator asks it for a delegation plan and then runs that plan, because the workforce's agents are deliberately not given the Agent tool. The department uses the same verification and delivery path as everyone else (`code-reviewer`, `release-manager`, `technical-writer`) and works with `sre-engineer`, `observability-engineer`, `network-engineer`, `security-architect`, `identity-access-engineer` and `api-architect` at its edges. Tool profiles: 1 inspect-only, 1 inspect + web, 1 inspect + shell, 4 inspect + shell + web, 1 write + shell, 2 write + shell + web. Team diagram, responsibility matrix, standards and release procedure: `SERVICENOW.md`.

## Owner-delegated decisions (2026-12-05)

The owner asked for these open points to be decided. Reasons and what was done are in `MIGRATION_LOG.md`. In short: the forced Haiku setting stays; the three GitHub agents exist; nothing is installed system-wide for Python testing; chain tests run on fixtures, not on live projects; ServiceNow agents get no instance access until the owner names an instance.

## Operating system

Since 2026-12-05 the orchestrator is called the CEO and follows `~/.claude/workforce/operating-system.md`, which adds executive roles held by existing agents (CTO `architecture-advisor`, CPO `product-manager`, COO `project-manager`, CISO `security-architect`), department leads, a nine-phase lifecycle and the owner's approval gates. Model and orchestration guidance there (`model-selection.md`, `orchestration.md`) is newer than the sections above and takes precedence where they differ.
