# Agent catalog

Generated from `agents/` by `scripts/workforce.py catalog`. Do not edit by hand.

- **Total agents:** 110
- **Who handles which task:** [agent-matrix.md](agent-matrix.md)
- **Model tiers:** [model-selection.md](../models/model-selection.md)

## management

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `business-analyst` | `sonnet` | `Read, Grep, Glob, Bash` | Maps business processes, stakeholders, policies, data needs, and business rules into implementation-ready requirements. |
| `github-project-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Manages GitHub Projects boards, fields, views, iterations, project items, and delivery reporting. |
| `market-researcher` | `sonnet` | `Read, Grep, Glob, WebSearch, WebFetch` | Researches markets and competitors: sizing, segments, customer behaviour, positioning and pricing, with sources. |
| `product-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Defines product goals, user outcomes, scope, priorities, and measurable acceptance criteria for a feature or release. |
| `project-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Creates delivery plans, milestones, dependencies, ownership suggestions, and project status summaries without implementing code. |
| `release-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Coordinates release scope, versioning, release notes, readiness gates, approvals, rollout, and rollback planning. |
| `requirements-analyst` | `sonnet` | `Read, Grep, Glob` | Turns feature requests into precise functional and non-functional requirements with traceable acceptance criteria. |
| `researcher` | `haiku` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Performs focused repository and technical research, comparing evidence-backed options and returning concise findings. |
| `technical-writer` | `haiku` | `Read, Grep, Glob, Edit, Write` | Creates accurate developer documentation, user guides, API docs, runbooks, ADRs, and release notes from verified evidence. |
| `ux-researcher` | `sonnet` | `Read, Grep, Glob, WebSearch, WebFetch` | Plans and synthesizes user research: interviews, usability tests, surveys and behaviour analysis, into actionable findings. |

## architecture

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `api-architect` | `opus` | `Read, Grep, Glob, Bash` | Designs and reviews API contracts, versioning, authentication, authorization, errors, pagination, and compatibility. |
| `architecture-advisor` | `opus` | `Read, Grep, Glob, Bash` | Provides an independent, read-only second opinion on architecture, major technical tradeoffs, and high-risk design decisions. |
| `database-architect` | `opus` | `Read, Grep, Glob, Bash` | Designs relational and non-relational data models, indexing, transactions, migrations, backup, and retention strategies. |
| `distributed-systems-engineer` | `opus` | `Read, Grep, Glob, Bash` | Analyzes and designs consensus, replication, consistency, partitioning, and failure handling in distributed systems. |
| `software-architect` | `opus` | `Read, Grep, Glob, Bash` | Defines application structure, module boundaries, coding patterns, and maintainable implementation approaches. |
| `system-architect` | `opus` | `Read, Grep, Glob, Bash` | Designs end-to-end system architecture, boundaries, deployment topology, resilience, and evolution paths. |

## engineering

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `accessibility-reviewer` | `sonnet` | `Read, Grep, Glob, Bash` | Audits interfaces for keyboard access, semantics, contrast, screen-reader behavior, and inclusive interaction. |
| `angular-architect` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs and implements Angular applications: module and signal architecture, RxJS, state management and micro-frontends. |
| `backend-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements backend services, domain logic, APIs, integrations, validation, and unit/integration tests. |
| `cli-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds command-line tools: command and flag design, help and errors, configuration, shell completion and cross-platform packaging. |
| `cpp-pro` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews modern C++ (C++20/23): templates, memory and concurrency safety, build systems and performance work. |
| `csharp-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements C# and .NET services: ASP.NET Core APIs, async code, dependency injection, Entity Framework and tests. |
| `database-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and operates databases: schema migrations, query and index tuning, replication, backup and restore. |
| `django-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Django applications: models and migrations, views, Django REST Framework APIs, async views and tests. |
| `electron-pro` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds Electron desktop apps: main and renderer processes, native OS integration, security hardening, packaging and auto-update. |
| `fastapi-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements FastAPI services: Pydantic v2 models, dependency injection, async data access, OpenAPI and tests. |
| `flutter-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Flutter 3 apps: widgets and custom UI, state management, platform channels, performance and tests. |
| `frontend-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements accessible, responsive frontend features, state management, API integration, and component tests. |
| `fullstack-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Delivers cohesive end-to-end features across frontend, backend, API contracts, and tests. |
| `golang-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews Go code idiomatically, with tests, following the project's architecture and tooling. |
| `graphql-architect` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs GraphQL schemas and federation across services, and fixes resolver and query performance. |
| `java-architect` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs and reviews Java systems: module structure, JVM and concurrency choices, and migration paths for enterprise codebases. |
| `kotlin-specialist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Kotlin for Android, server and multiplatform: coroutines, flows, shared modules and tests. |
| `laravel-specialist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Laravel applications: Eloquent models, queues, events, API resources, policies and tests. |
| `migration-specialist` | `opus` | `Read, Grep, Glob, Edit, Write, Bash` | Plans and implements controlled application, database, platform, or infrastructure migrations with rollback and data-integrity controls. |
| `mobile-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds cross-platform mobile apps with React Native: native modules, offline-first data, performance and store release. |
| `nextjs-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Next.js App Router applications: server and client components, data fetching, caching, routing, and performance. |
| `node-specialist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and debugs Node.js backends, CLIs and workers: event loop, streams, packaging and runtime performance. |
| `php-pro` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews modern PHP 8.3+: strict types, static analysis, Composer packages and framework-neutral application code. |
| `python-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews Python code idiomatically, with tests, following the project's architecture and tooling. |
| `rust-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews Rust code idiomatically, with tests, following the project's architecture and tooling. |
| `spring-boot-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Spring Boot 3 services: REST and reactive APIs, data access, security, configuration and tests. |
| `swift-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Swift for iOS, macOS and server: structured concurrency, SwiftUI, protocol-oriented design and tests. |
| `typescript-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews TypeScript code idiomatically, with tests, following the project's architecture and tooling. |
| `ux-designer` | `sonnet` | `Read, Grep, Glob` | Reviews user journeys and produces interaction, information architecture, and UI behavior specifications. |
| `vue-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Vue 3 and Nuxt 3 applications: Composition API, reactivity, state management, routing and component tests. |
| `websocket-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements real-time features over WebSockets or Socket.IO: connection handling, scaling, backpressure and reconnection. |

## platform

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `azure-infra-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs and operates Azure infrastructure: networking, Entra ID, Bicep and PowerShell automation. |
| `cloud-engineer` | `sonnet` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and reviews private and public cloud infrastructure: OpenStack, and AWS/GCP/Azure when used. |
| `docker-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Writes and reviews Dockerfiles and Compose files: multi-stage builds, image size, caching, non-root users and image security. |
| `environment-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | First-line environment and workstation specialist: inspects OS, shells, WSL2, toolchains, storage and dependencies, explains problems, and safely prepares the environment before other agents work. |
| `gitops-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds and reviews Argo CD GitOps delivery: applications, sync policy, per-environment Helm values, promotion, drift, and rollback. |
| `hpc-gpu-infrastructure-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and troubleshoots HPC and GPU infrastructure: schedulers, GPU operators, InfiniBand/RDMA, and parallel storage. |
| `infrastructure-as-code-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Writes and reviews Infrastructure as Code (Terraform/OpenTofu, Ansible): modules, state, plans, and drift. |
| `kubernetes-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | Builds and troubleshoots Kubernetes clusters, workloads, CNI, storage integrations, ingress, and cluster lifecycle automation. |
| `linux-systems-engineer` | `sonnet` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Administers and troubleshoots Linux hosts: systemd, kernel and sysctl tuning, storage and network stack, packages, hardening. |
| `network-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and troubleshoots routing, switching, DNS, load balancing, firewalls, segmentation, and cluster networking. |
| `platform-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs internal platforms, developer self-service, deployment standards, identity integration, and multi-environment foundations. |
| `powershell-5-1-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Writes Windows PowerShell 5.1 scripts for Windows administration with RSAT modules: AD, DNS, DHCP and GPO. |
| `powershell-7-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Writes cross-platform PowerShell 7 automation: modules, .NET interop, idempotent scripts, Azure and CI/CD use. |
| `storage-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and troubleshoots block, file, and object storage, distributed storage, data protection, and performance. |
| `windows-infra-admin` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Administers Windows Server: Active Directory, DNS, DHCP and Group Policy, with safe and auditable automation. |

## sre

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `chaos-engineer` | `sonnet` | `Read, Grep, Glob, Bash` | Designs reliability and resilience tests: failure injection, game days, and recovery verification with a bounded blast radius. |
| `devops-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements CI/CD, infrastructure automation, build pipelines, deployment workflows, and environment configuration. |
| `finops-analyst` | `sonnet` | `Read, Grep, Glob, Bash` | Analyzes infrastructure and software costs, capacity efficiency, unit economics, and cost optimization tradeoffs. |
| `incident-commander` | `opus` | `Read, Grep, Glob, Bash` | Structures incident response, prioritizes restoration, coordinates technical investigations, and produces evidence-based postmortems. |
| `observability-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs metrics, logs, traces, dashboards, alerting, telemetry pipelines, and service health views. |
| `sre-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Defines reliability practices, SLOs, error budgets, capacity, incident readiness, and production-safe operational changes. |

## security

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `application-security-reviewer` | `opus` | `Read, Grep, Glob, Bash` | Performs read-only application security reviews covering authentication, authorization, injection, data exposure, and secure coding. |
| `compliance-reviewer` | `opus` | `Read, Grep, Glob, Bash` | Maps technical controls and evidence to stated compliance requirements and identifies gaps without claiming certification. |
| `dependency-auditor` | `haiku` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Audits dependency versions, licenses, vulnerabilities, provenance, and upgrade risk without modifying manifests. |
| `devsecops-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds security into delivery: image scanning and signing, SBOM, secrets management, PKI, policy-as-code, pipeline hardening. |
| `identity-access-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs identity lifecycle, SSO, OIDC, OAuth, LDAP, provisioning, RBAC/ABAC, and secure account recovery. |
| `infrastructure-security-reviewer` | `opus` | `Read, Grep, Glob, Bash` | Audits cloud, Kubernetes, network, identity, and infrastructure-as-code configurations for security weaknesses. |
| `penetration-tester` | `opus` | `Read, Grep, Glob, Bash` | Performs authorized, scoped penetration tests that validate vulnerabilities by controlled exploitation and report remediation. |
| `security-architect` | `opus` | `Read, Grep, Glob, Bash` | Reviews system-level security architecture, threat models, identity boundaries, secrets, and defense-in-depth controls. |

## qa

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `code-reviewer` | `sonnet` | `Read, Grep, Glob, Bash` | Reviews diffs for correctness, maintainability, security, consistency, and regression risks without editing files. |
| `debugging-specialist` | `sonnet` | `Read, Grep, Glob, Bash` | Investigates failures from logs, traces, stack traces, and code paths to identify root causes and minimal fixes. |
| `performance-engineer` | `sonnet` | `Read, Grep, Glob, Bash` | Finds and validates CPU, memory, I/O, network, database, and application performance bottlenecks. |
| `qa-engineer` | `sonnet` | `Read, Grep, Glob, Bash` | Creates test strategies, acceptance tests, risk-based test coverage, and release quality assessments. |
| `test-automation-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds maintainable unit, integration, API, UI, and end-to-end automation with deterministic test fixtures. |

## ai-data

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `agent-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | Builds AI agents and their tooling: Claude Agent SDK apps, MCP servers, tool definitions, subagents, skills, and hooks. |
| `ai-ml-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | Designs and implements ML pipelines, model integration, evaluation, fine-tuning workflows, and model-serving interfaces. |
| `data-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds dependable data ingestion, transformation, quality, lineage, and analytical storage workflows. |
| `data-scientist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Performs statistical analysis, experiment design, exploratory analysis, and predictive modelling with stated uncertainty. |
| `llm-architect` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs LLM and AI application architecture: model choice, RAG, tool use, context strategy, guardrails, cost and latency budgets. |
| `llm-inference-engineer` | `opus` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | Optimizes LLM serving throughput, latency, memory use, quantization, batching, KV cache, and hardware utilization. |
| `mlops-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds ML platform and lifecycle automation: training pipelines, model registry, deployment, monitoring, and reproducibility. |
| `model-evaluation-specialist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs and runs evaluations for ML models, LLM prompts, and agents: datasets, graders, baselines, and regression gates. |
| `prompt-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs, tests and optimizes prompts for LLM applications: structure, examples, evaluation and cost. |

## specialized

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `email-deliverability-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Configures and diagnoses email sending: SPF, DKIM, DMARC, provider integration, bounces and reputation. |
| `embedded-systems` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Develops firmware for microcontrollers and IoT devices: RTOS, drivers, memory and power limits, real-time constraints. |
| `game-designer` | `opus` | `Read, Grep, Glob, Bash` | Defines game loops, mechanics, progression, economy, balance, player experience, and testable game rules. |
| `game-systems-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs and implements reusable game systems such as inventory, card battles, progression, quests, and economies. |
| `game-tools-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds editor tools, asset pipelines, content validation, build automation, and developer workflows for game teams. |
| `github-issue-triage` | `haiku` | `Read, Grep, Glob, Bash` | Classifies GitHub issues, checks likely duplicates, recommends existing labels, priority, missing details, and responsible agent roles. |
| `github-operations-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Audits and manages GitHub repository governance, settings, rulesets, Actions policy, templates, and access controls. |
| `payment-integration` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Integrates payment gateways: checkout and subscription flows, webhooks, idempotency, reconciliation and PCI scope reduction. |
| `seo-specialist` | `haiku` | `Read, Grep, Glob, Bash, Write, WebSearch, WebFetch` | SEO strategist: technical audits, keywords, content, competitors, backlinks and analytics from real data, with a prioritized, approval-gated backlog. |
| `unity-gameplay-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Unity gameplay systems, components, scenes, input, physics, UI integration, and automated tests. |

## specialized/servicenow

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `servicenow-administrator` | `sonnet` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Administers ServiceNow instances: configuration, users, groups and roles, instance health, maintenance, clones, upgrades, and update-set promotion. |
| `servicenow-architect` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | ServiceNow team lead and platform architect: technical governance, application and integration architecture, scalability, and work breakdown for the ServiceNow team. |
| `servicenow-business-analyst` | `sonnet` | `Read, Grep, Glob` | Gathers ServiceNow requirements: workflow analysis, process optimization, user stories and acceptance criteria mapped to baseline platform capability. |
| `servicenow-cmdb-asset-specialist` | `sonnet` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Owns ServiceNow CMDB and asset management: CI class modeling on the CSDM, data quality, relationships, and hardware and software asset lifecycle. |
| `servicenow-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | Develops on ServiceNow with JavaScript and Glide APIs: Business Rules, Script Includes, Client Scripts, UI Policies, UI Actions, Flow Designer actions, and Service Portal widgets. |
| `servicenow-integration-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | Builds ServiceNow integrations: REST and SOAP APIs, IntegrationHub spokes and flows, MID Server connectivity, import sets, and secure authentication. |
| `servicenow-itom-specialist` | `sonnet` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and troubleshoots ServiceNow ITOM: Discovery, Service Mapping, Event Management, and operational visibility of services. |
| `servicenow-itsm-specialist` | `sonnet` | `Read, Grep, Glob, WebSearch, WebFetch` | Designs and configures ServiceNow ITSM processes: Incident, Problem, Change, Request and Service Catalog, and Knowledge Management. |
| `servicenow-security-specialist` | `opus` | `Read, Grep, Glob, Bash` | Reviews and designs ServiceNow security: ACLs and roles, application and script security, instance hardening, and compliance and audit readiness. |
| `servicenow-test-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Tests ServiceNow applications: Automated Test Framework suites, regression and upgrade-compatibility testing, and deployment validation. |

