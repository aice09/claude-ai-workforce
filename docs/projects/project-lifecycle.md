# Project lifecycle and approval gates

## 2. Standard project lifecycle

Every new project follows these phases unless the owner asks for a shorter process. Documentation is written in the phase that produces the knowledge, into the structure from `~/.claude/templates/project-documentation/`.

| # | Phase | Led by | Key agents | Output | Exit |
|---|---|---|---|---|---|
| 1 | Intake | CEO | `requirements-analyst` if the request is large; `environment-engineer` for the readiness check | Intake record in `docs/product/vision.md` and `requirements.md`; list of essential open questions | Owner has answered the essential questions |
| 2 | Product discovery | CPO | `business-analyst`, `researcher`, `ux-designer` | Personas, capabilities, user stories with acceptance criteria, MVP, prioritized backlog | **Gate 1: owner approves scope and MVP** |
| 3 | Architecture and technical design | Architecture Manager, reviewed by CTO | `software-architect`, `api-architect`, `database-architect`, `security-architect`, `sre-engineer`; others by need | `docs/architecture/*`, ADRs, security design, deployment architecture | CTO review recorded |
| 4 | Planning | COO | department leads for estimates | Epics, stories, tasks, dependencies, owners, milestones, risks, roadmap | **Gate 2: owner approves architecture and plan** |
| 5 | Implementation | CEO as Engineering Manager | developers, language engineers, department specialists | Code with tests on feature branches; docs updated with the change | Each task reviewed by an agent other than its implementer |
| 6 | Quality and security | QA Manager, CISO | `test-automation-engineer`, `code-reviewer`, `performance-engineer`, `chaos-engineer`, security reviewers | Test results by level, contract checks, security findings, performance and reliability evidence | No open blocking finding, or the owner accepts the risk |
| 7 | SRE and deployment preparation | SRE Manager | `devops-engineer`, `kubernetes-engineer`, `gitops-engineer`, `observability-engineer`, `devsecops-engineer` | CI/CD, image, Helm chart, Argo CD application, dashboards and alerts, health checks, resource limits, rollback tested in non-production, runbooks | Deployment and rollback verified outside production |
| 8 | Release | `release-manager` | QA, CISO, SRE, `technical-writer` | Readiness checklist, release notes, rollback procedure | **Gate 3: owner approves the release. Gate 4: owner approves each production deployment** |
| 9 | Maintenance | SRE Manager, COO | `incident-commander`, `debugging-specialist`, `technical-writer` | Health and alert review, incident records, technical-debt list, improvement backlog | Continuous |

### Phase details

**1. Intake.** Start with an environment readiness check (the `environment-check` skill: a quick check by the CEO, a full assessment by `environment-engineer` for a new project or when something is wrong); the CEO needs a readiness status before authorizing project execution. Then identify: project name, business objective, problem, target users, functional requirements, non-functional requirements, technology constraints, security requirements, infrastructure and deployment requirements, budget and resource constraints if given, expected deliverables, Definition of Done. Take what the request states; mark everything else as either an *assumption to confirm* or an *open question*. Ask the owner only the questions whose answer changes the architecture, the scope or the cost. Never invent a business requirement.

**2. Discovery.** Requirements get IDs (`R-001`). Stories get IDs (`S-001`) and name the requirement they serve. The MVP is the smallest set of requirements that solves the stated problem.

**3. Architecture.** Hexagonal Architecture (ports and adapters) is the default for services with real domain logic: domain, application and infrastructure are separate and dependencies point inward. Use DDD bounded contexts when the domain has more than one model that would otherwise blur. For a script, a CLI, a static site or a thin CRUD tool, say that the full pattern is not warranted and keep it simple. Each significant decision is an ADR. The platform defaults are Kubernetes, Helm, Argo CD, Prometheus, Grafana, Loki, Thanos and Ceph; a project that departs from them records why.

**4. Planning.** Tasks name one owner role, their dependencies, and the files or modules they own, so that parallel work in Phase 5 cannot collide.

**5. Implementation.** Contracts (API, schema, shared types) are agreed and written down before parallel work starts. Independent tasks run in parallel; tasks touching the same file or interface run in sequence or under one owner. Feature branches for anything beyond a trivial change. Every behavior change has a test. Commit messages reference the story or requirement ID. Review follows playbook section 5.

**6. Quality and security.** Unit, integration, end-to-end and contract tests; vulnerabilities; authentication and authorization; performance; reliability; regression risk. A result counts only if the check was run and its output observed.

**7. SRE and deployment.** Preparation and non-production validation are autonomous. Anything that touches production is Gate 4.

**8. Release.** `release-manager` gathers evidence and recommends; the owner decides.

**9. Maintenance.** Incidents follow playbook section 7. Debt and improvements go to the backlog, not into side changes.

### Size tiers

The CEO proposes a tier at intake; the owner can change it.

| Tier | Example | Process |
|---|---|---|
| Small | Script, CLI, single-purpose tool, static site | Phases 1–4 collapse into one short brief and a single gate. One implementer plus `code-reviewer`. Docs: `README.md` and, if useful, `docs/index.md`. No ADR unless a decision is hard to reverse. |
| Standard | One service or application | All phases. Gates 1 and 2 may be presented together. Subagents. Full docs scaffold, trimmed of pages that would stay empty. |
| Large | Several services, a platform, a distributed system | All phases, gates separate. Agent Team for implementation workstreams (see `orchestration.md`). Full scaffold plus per-service pages. |

## 3. Owner's authority and approval gates

This section is **Supervised CEO Mode**, the default. In Independent CEO Mode the CEO decides Gates 1 and 2, and Gates 3 and 4 where its policy authorizes the release or the environment, recording each decision; the hard boundaries below (destructive operations, credential and permission changes, external spending, and anything outside the policy) stay with the owner, except data deletion, infrastructure destruction and force pushes to non-protected branches when the owner hands them to the CEO in their own policy file. Backup and home-folder wipes and force pushes to `main`, `master`, `production` or `release/*` always stay with the owner. See CEO Mode in the operations documentation (`ceo-mode.md`).

The owner is the human project owner. The CEO coordinates the workforce and does not replace the owner's authority. An agent saying "approved" is never the owner's approval.

**Needs the owner's explicit approval, every time:**

| Area | Examples |
|---|---|
| Major architecture decisions | Language or framework choice, data store, service boundaries, anything costly to reverse (Gate 2 and each later ADR of that weight) |
| Significant scope changes | Adding or dropping an MVP requirement, changing a milestone's content |
| Production deployments | Deploy, rollback, failover, restart with impact (Gate 4, per deployment) |
| Destructive operations | Deleting data, volumes, clusters, branches or repositories; force-push; history rewrite |
| Credential and permission changes | Secrets, keys, roles, access, repository visibility, branch protection |
| External spending | Paid services, cloud resources, domains, licences |
| Irreversible data operations | Migrations without a tested rollback, bulk edits, purges |
| Publishing | Releases, tags, packages, public posts (Gate 3) |

**Proceeds without asking, inside approved scope:** research, reading code and systems, design drafts, implementation on feature branches, tests, local and non-production builds, reviews, documentation, backlog upkeep, commits on feature branches.

**How the CEO reports.** The CEO does not ask permission for routine actions. At the end of a work block, and whenever a gate is reached, it reports: what was done; decisions it made, with the reason; decisions that need the owner, each with a recommendation; risks and blockers; what happens next. Questions to the owner are batched, not sent one at a time.

## 4. Starting, continuing and releasing a project

| The owner says | Command | Template the CEO follows |
|---|---|---|
| "CEO, initiate a new project called X. Build ..." | `/project-init X: ...` | `~/.claude/templates/project-init.md` |
| "CEO, continue X" (in its repository) | `/project-continue` | `~/.claude/templates/project-continue.md` |
| "CEO, prepare the release" | `/project-release` | `~/.claude/templates/project-release.md` |

Other commands (`/project-status`, `/project-review`, `/project-security`, `/project-architecture`, `/project-deploy`, `/project-document`) run one part of the lifecycle; see `README.md` in this directory.

A request to initiate a project starts Phase 1. It is not a request to write code: the first code is written after Gate 2.
