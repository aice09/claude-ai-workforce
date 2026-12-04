# Agent Capability Matrix

Which agent owns which role and task. One owner per responsibility; where a requested role has no agent of its own, the row says who covers it and why.

Legend: **E** existing (unchanged), **M** existing, section appended 2026-12-05, **A** added 2026-12-05 (adapted from source), **C** added 2026-12-05 (newly created).

## A. Architecture and engineering

| Role | Agent | |
|---|---|---|
| Software Architect | `software-architect` | M |
| System Architect | `system-architect` | M |
| Solution Architect | `system-architect` (same responsibility; independent check from `architecture-advisor`) | — |
| Backend Engineer | `backend-developer` | M |
| Frontend Engineer | `frontend-developer` | E |
| Full-Stack Engineer | `fullstack-developer` | M |
| API Designer | `api-architect` | E |
| Database Architect | `database-architect` | E |
| Database Engineer | `database-engineer` | A |
| Distributed Systems Engineer | `distributed-systems-engineer` | C |
| Performance Engineer | `performance-engineer` | E |

## B. Platform engineering and SRE

| Role | Agent | |
|---|---|---|
| Platform Engineer | `platform-engineer` | M |
| Site Reliability Engineer | `sre-engineer` | M |
| Kubernetes Engineer | `kubernetes-engineer` | M |
| Infrastructure Engineer | `infrastructure-as-code-engineer` | A |
| DevOps Engineer | `devops-engineer` | M |
| GitOps Engineer | `gitops-engineer` | C |
| CI/CD Engineer | `devops-engineer` (pipelines are its core job; a second agent would duplicate it) | — |
| Observability Engineer | `observability-engineer` | M |
| Cloud Engineer (incl. OpenStack) | `cloud-engineer` | A |
| Storage Engineer (Ceph) | `storage-engineer` | M |
| Network Engineer (CNI, InfiniBand/RDMA) | `network-engineer` | M |
| Linux Systems Engineer | `linux-systems-engineer` | C |
| Environment and Developer Workstation Engineer | `environment-engineer` | C |
| Incident response | `incident-commander` | E |
| Migrations | `migration-specialist` | E |
| Cost | `finops-analyst` | E |

## C. Security and quality

| Role | Agent | |
|---|---|---|
| Security Architect | `security-architect` | E |
| Application Security Engineer | `application-security-reviewer` | E |
| DevSecOps Engineer | `devsecops-engineer` | A |
| Infrastructure Security Engineer | `infrastructure-security-reviewer` | E |
| Penetration Testing Specialist | `penetration-tester` | A |
| Code Reviewer | `code-reviewer` | M |
| QA Engineer | `qa-engineer` | E |
| Test Automation Engineer | `test-automation-engineer` | E |
| Performance Tester | `performance-engineer` (load and latency testing are part of it) | — |
| Reliability Tester | `chaos-engineer` | A |
| Dependencies, licences | `dependency-auditor` | E |
| Compliance | `compliance-reviewer` | E |
| Accessibility | `accessibility-reviewer` | E |
| Debugging | `debugging-specialist` | E |

## D. AI and data engineering

| Role | Agent | |
|---|---|---|
| AI Architect | `llm-architect` | A |
| LLM Engineer | `llm-architect` (design), `llm-inference-engineer` (serving) | A / E |
| AI Engineer, ML Engineer | `ai-ml-engineer` | E |
| Agent Engineer | `agent-engineer` | C |
| MLOps Engineer | `mlops-engineer` | A |
| Data Engineer | `data-engineer` | E |
| Data Architect | `database-architect` (models, retention) with `data-engineer` (pipelines, lineage) | — |
| Data Scientist | `data-scientist` | A |
| Model Evaluation Specialist | `model-evaluation-specialist` | C |

## E. Project and delivery management

| Role | Agent | |
|---|---|---|
| Technical Product Manager, Product Owner | `product-manager` | E |
| Project Manager | `project-manager` | E |
| Business Analyst | `business-analyst`, `requirements-analyst` | E |
| Technical Writer, Documentation Engineer | `technical-writer` | E |
| Release Manager | `release-manager` | E |
| Technical Researcher | `researcher` | E |
| UX | `ux-designer` | E |
| GitHub governance, boards, issue triage | `github-operations-manager`, `github-project-manager`, `github-issue-triage` | C |

## F. Specialized development

| Area | Agent | |
|---|---|---|
| Rust | `rust-engineer` | A |
| Python | `python-engineer` | A |
| TypeScript | `typescript-engineer` | A |
| Next.js | `nextjs-developer` | A |
| Go | `golang-engineer` | A |
| Game development | `game-designer`, `game-systems-engineer`, `game-tools-engineer`, `unity-gameplay-engineer`, plus the gamedev plugin skills | E |
| LDAP and identity | `identity-access-engineer` | E |
| Distributed storage | `storage-engineer` | M |
| HPC and GPU infrastructure | `hpc-gpu-infrastructure-engineer` | C |
| OpenStack | `cloud-engineer` | A |
| Kubernetes | `kubernetes-engineer`, `gitops-engineer` | M / C |

## H. Imported specialists

Added 2026-12-05 from the upstream catalog, reformatted to this workforce's structure and safety rules (**I**). Use one when the task is specific to its technology; the general agents in sections A to F stay the default owners.

| Agent | Department | Use when the task needs |
|---|---|---|
| `angular-architect` | engineering | Architecting enterprise angular 15+ applications with complex state management, optimizing rxjs patterns, designing micro-frontend systems |
| `azure-infra-engineer` | platform | Designing, deploying, or managing azure infrastructure with focus on network architecture, entra id integration, powershell automation, and bicep iac |
| `build-engineer` | engineering | Optimize build performance, reduce compilation times, or scale build systems across growing teams |
| `cli-developer` | engineering | Command-line tools and terminal applications that require intuitive command design, cross-platform compatibility, and optimized developer experience |
| `competitive-analyst` | management | Analyze direct and indirect competitors, benchmark against market leaders, or develop strategies to strengthen competitive positioning and market advantage |
| `cpp-pro` | engineering | High-performance c++ systems requiring modern c++20/23 features, template metaprogramming, or zero-overhead abstractions for systems programming, embedded systems |
| `csharp-developer` | engineering | Asp.net core web apis, cloud-native .net solutions, or modern c# applications requiring async patterns, dependency injection, entity framework optimization |
| `django-developer` | engineering | Django 4+ web applications, rest apis, or modernizing existing django projects with async views and enterprise patterns |
| `docker-expert` | platform | Build, optimize, or secure docker container images and orchestration for production environments |
| `dotnet-core-expert` | engineering | .net core applications requiring cloud-native architecture, high-performance microservices, modern c# patterns |
| `electron-pro` | engineering | Electron desktop applications that require native os integration, cross-platform distribution, security hardening, and performance optimization |
| `email-deliverability-engineer` | specialized | Configuring email authentication, integrating transactional or marketing email providers, diagnosing deliverability problems, or building compliant sending infrastructure |
| `embedded-systems` | specialized | Developing firmware for resource-constrained microcontrollers, implementing rtos-based applications, or optimizing real-time systems where hardware constraints, latency guarantees |
| `fastapi-developer` | engineering | Modern async python apis with fastapi, implementing pydantic v2 validation, dependency injection patterns, or deploying high-performance asgi applications |
| `flutter-expert` | engineering | Cross-platform mobile applications with flutter 3+ that require custom ui implementation, complex state management, native platform integrations |
| `graphql-architect` | engineering | Designing or evolving graphql schemas across microservices, implementing federation architectures, or optimizing query performance in distributed graphs |
| `iot-engineer` | specialized | Designing and deploying iot solutions requiring expertise in device management, edge computing, cloud integration, and handling challenges like massive device scale |
| `java-architect` | engineering | Designing enterprise java architectures, migrating spring boot applications, or establishing microservices patterns for scalable cloud-native systems |
| `javascript-pro` | engineering | Build, optimize, or refactor modern javascript code for browser, node.js, or full-stack applications requiring es2023+ features, async patterns |
| `kotlin-specialist` | engineering | Kotlin applications requiring advanced coroutine patterns, multiplatform code sharing, or android/server-side development with functional programming principles |
| `laravel-specialist` | engineering | Laravel 10+ applications, architecting eloquent models with complex relationships, implementing queue systems for async processing, or optimizing api performance |
| `market-researcher` | management | Analyze markets, understand consumer behavior, assess competitive landscapes, and size opportunities to inform business strategy and market entry decisions |
| `mobile-developer` | engineering | Cross-platform mobile applications requiring native performance optimization, platform-specific features, and offline-first architecture |
| `nlp-engineer` | ai-data | Production nlp systems, implementing text processing pipelines, developing language models, or solving domain-specific nlp tasks like named entity recognition, sentiment analysis |
| `node-specialist` | engineering | Build, optimize, or debug node.js backend applications, apis, clis, or microservices requiring deep ecosystem knowledge and server-side javascript expertise |
| `payment-integration` | specialized | Implementing payment systems, integrating payment gateways, or handling financial transactions that require pci compliance, fraud prevention, and secure transaction processing |
| `php-pro` | engineering | Working with php 8.3+ projects that require strict typing, modern language features, and enterprise framework expertise (laravel or symfony) |
| `powershell-5-1-expert` | platform | Automating windows infrastructure tasks requiring powershell 5.1 scripts with rsat modules for active directory, dns, dhcp, gpo management, or when building safe |
| `powershell-7-expert` | platform | Cross-platform cloud automation scripts, azure infrastructure orchestration, or ci/cd pipelines requiring powershell 7+ with modern .net interop, idempotent operations |
| `prompt-engineer` | ai-data | Design, optimize, test, or evaluate prompts for large language models in production systems |
| `react-specialist` | engineering | Optimizing existing react applications for performance, implementing advanced react 18+ features, or solving complex state management and architectural challenges within react codebases |
| `scrum-master` | management | Facilitation, process optimization, velocity improvement, or agile ceremony management—especially for sprint planning, retrospectives, impediment removal |
| `seo-specialist` | specialized | Comprehensive seo optimization encompassing technical audits, keyword strategy, content optimization, and search rankings improvement |
| `spring-boot-engineer` | engineering | Enterprise spring boot 3+ applications requiring microservices architecture, cloud-native deployment, or reactive programming patterns |
| `sql-pro` | engineering | Optimize complex sql queries, design efficient database schemas, or solve performance issues across postgresql, mysql, sql server |
| `swift-expert` | engineering | Native ios, macos, or server-side swift applications requiring advanced concurrency patterns, protocol-oriented architecture, and swift-specific optimizations |
| `ux-researcher` | management | Conduct user research, analyze user behavior, or generate actionable insights to validate design decisions and uncover user needs |
| `vue-expert` | engineering | Vue 3 applications that require composition api mastery, reactivity optimization, or nuxt 3 development with enterprise-scale performance concerns |
| `webhook-engineer` | engineering | Consuming or delivering webhooks — signature verification, idempotent handlers, retry and backoff policies, event ordering, dead-letter queues |
| `websocket-engineer` | engineering | Implementing real-time bidirectional communication features using websockets, socket.io, or similar technologies at scale |
| `windows-infra-admin` | platform | Managing windows server infrastructure, active directory, dns, dhcp, and group policy configurations, especially for enterprise-scale deployments requiring safe automation and compliance |

## G. ServiceNow department

All created 2026-12-05 (**C**). Full responsibility matrix, overlaps and standards: [servicenow.md](servicenow.md).

| Role | Agent |
|---|---|
| ServiceNow Architect and Team Lead | `servicenow-architect` |
| ServiceNow Administrator | `servicenow-administrator` |
| ServiceNow Developer | `servicenow-developer` |
| ITSM Specialist | `servicenow-itsm-specialist` |
| ITOM Specialist | `servicenow-itom-specialist` |
| CMDB and Asset Management Specialist | `servicenow-cmdb-asset-specialist` |
| ServiceNow Integration Engineer | `servicenow-integration-engineer` |
| ServiceNow Security Specialist | `servicenow-security-specialist` |
| ServiceNow QA and Test Engineer | `servicenow-test-engineer` |
| ServiceNow Business Analyst | `servicenow-business-analyst` |

## Task routing

| Task | Lead | Then | Independent check |
|---|---|---|---|
| Design a system with DDD and Hexagonal Architecture | `software-architect` (one service) or `system-architect` (several) | `api-architect`, `database-architect` as needed | `architecture-advisor` |
| Implement a backend feature with tests | `backend-developer`, or the language engineer when idiom matters | `test-automation-engineer` if the suite needs building | `code-reviewer` |
| Review a Helm chart or Kubernetes deployment | `kubernetes-engineer` | `gitops-engineer` if Argo CD delivery is involved | `infrastructure-security-reviewer` |
| Investigate an incident | `incident-commander` | `sre-engineer`, `debugging-specialist`, platform agent for the affected layer (read-only, in parallel) | owner authorizes any remediation |
| Security review of a change | `application-security-reviewer` | `infrastructure-security-reviewer`, `dependency-auditor` | `security-architect` for design-level findings |
| Review or build a CI/CD pipeline | `devops-engineer` | `devsecops-engineer` for scan, sign and secrets steps | `code-reviewer` |
| Production deployment documentation | `technical-writer` | facts from `sre-engineer` and `release-manager` | the engineer who owns the system |
| Raft, replication, consistency | `distributed-systems-engineer` | `rust-engineer` to implement | `chaos-engineer` for fault tests |
| Slow query, migration script | `database-engineer` | — | `database-architect` |
| Terraform, Ansible | `infrastructure-as-code-engineer` | — | `infrastructure-security-reviewer` |
| Workstation readiness, missing dependency, toolchain version, disk full, WSL2 disk problem | `environment-engineer` | language engineer or `platform-engineer` if the cause is theirs | owner approves installs and cleanup |
| Node will not boot, kernel or systemd issue | `linux-systems-engineer` | — | — |
| GPU node bring-up, RDMA | `hpc-gpu-infrastructure-engineer` | `network-engineer`, `linux-systems-engineer` | — |
| Ceph health, capacity, recovery | `storage-engineer` | — | owner authorizes any pool change |
| Metrics, dashboards, alerts | `observability-engineer` | `sre-engineer` for SLO targets | — |
| AI feature or RAG design | `llm-architect` | `agent-engineer` to build | `model-evaluation-specialist` |
| ServiceNow work needing several specialists | `servicenow-architect` (returns the delegation plan) | the specialists it names | `servicenow-security-specialist`, `servicenow-test-engineer` |
| ServiceNow script or Business Rule | `servicenow-developer` | `servicenow-test-engineer` | `code-reviewer` |
| ServiceNow ACL or role change | `servicenow-security-specialist` | `servicenow-administrator` implements | — |
| Duplicate or stale CIs | `servicenow-cmdb-asset-specialist` | `servicenow-itom-specialist` for the data source | owner authorizes any bulk change |
| ServiceNow to another system | `servicenow-integration-engineer` | `api-architect`, `network-engineer` as needed | `servicenow-security-specialist` |
| Release readiness | `release-manager` | inputs from QA, security, SRE, docs | owner gives the go |

## Invocation examples

Name the agent when you know who should do it; otherwise describe the task and the orchestrator picks from the descriptions.

```text
Use the software-architect subagent to propose a hexagonal structure for the
booking module in this repo. Read-only. Return ports, adapters, and the
aggregate boundaries, with the files that would move.
```

```text
Have kubernetes-engineer review charts/api for production readiness, and
infrastructure-security-reviewer review the same chart in parallel.
Read-only; do not contact the cluster. Findings by severity with file:line.
```

```text
Use incident-commander to structure this: the API has returned 502 since
14:10. Investigators stay read-only. Separate confirmed facts from
hypotheses and list mitigations with rollback; execute nothing.
```

```text
Use rust-engineer to implement the snapshot-install RPC in crates/raft, with
tests. Then code-reviewer on the diff, and distributed-systems-engineer to
check the safety argument. No push.
```

```text
Use devops-engineer to review .github/workflows/release.yml, then
devsecops-engineer for token scope, action pinning and image signing.
```

From the shell, one agent as the whole session:

```bash
claude --agent gitops-engineer "Explain why apps/forum is OutOfSync. Read-only."
```

Agents load when a session starts: a newly added or edited agent is available in the next session, not the current one.
