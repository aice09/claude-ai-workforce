# Agent catalog

Generated from `agents/` by `scripts/workforce.py catalog`. Do not edit by hand.

- **Total agents:** 120
- **Who handles which task:** [agent-matrix.md](agent-matrix.md)
- **Model tiers:** [model-selection.md](../models/model-selection.md)

## management

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `business-analyst` | `sonnet` | `Read, Grep, Glob, Bash` | Maps business processes, stakeholders, policies, data needs, and business rules into implementation-ready requirements. |
| `competitive-analyst` | `sonnet` | `Read, Grep, Glob, WebSearch, WebFetch` | Use when you need to analyze direct and indirect competitors, benchmark against market leaders, or develop strategies to strengthen competitive positioning and market advantage. |
| `github-project-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Manages GitHub Projects boards, fields, views, iterations, project items, and delivery reporting. |
| `market-researcher` | `sonnet` | `Read, Grep, Glob, WebSearch, WebFetch` | Use this agent when you need to analyze markets, understand consumer behavior, assess competitive landscapes, and size opportunities to inform business strategy and market entry decisions. |
| `product-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Defines product goals, user outcomes, scope, priorities, and measurable acceptance criteria for a feature or release. |
| `project-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Creates delivery plans, milestones, dependencies, ownership suggestions, and project status summaries without implementing code. |
| `release-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Coordinates release scope, versioning, release notes, readiness gates, approvals, rollout, and rollback planning. |
| `requirements-analyst` | `sonnet` | `Read, Grep, Glob` | Turns feature requests into precise functional and non-functional requirements with traceable acceptance criteria. |
| `researcher` | `haiku` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Performs focused repository and technical research, comparing evidence-backed options and returning concise findings. |
| `scrum-master` | `haiku` | `Read, Grep, Glob, Edit, Write, WebSearch, WebFetch` | Use when teams need facilitation, process optimization, velocity improvement, or agile ceremony management—especially for sprint planning, retrospectives, impediment removal. |
| `technical-writer` | `haiku` | `Read, Grep, Glob, Edit, Write` | Creates accurate developer documentation, user guides, API docs, runbooks, ADRs, and release notes from verified evidence. |
| `ux-researcher` | `sonnet` | `Read, Grep, Glob, WebSearch, WebFetch` | Use this agent when you need to conduct user research, analyze user behavior, or generate actionable insights to validate design decisions and uncover user needs. |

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
| `angular-architect` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when architecting enterprise Angular 15+ applications with complex state management, optimizing RxJS patterns, designing micro-frontend systems. |
| `backend-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements backend services, domain logic, APIs, integrations, validation, and unit/integration tests. |
| `build-engineer` | `haiku` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when you need to optimize build performance, reduce compilation times, or scale build systems across growing teams. |
| `cli-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when building command-line tools and terminal applications that require intuitive command design, cross-platform compatibility, and optimized developer experience. |
| `cpp-pro` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when building high-performance C++ systems requiring modern C++20/23 features, template metaprogramming, or zero-overhead abstractions for systems programming, embedded systems. |
| `csharp-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when building ASP.NET Core web APIs, cloud-native .NET solutions, or modern C# applications requiring async patterns, dependency injection, Entity Framework optimization. |
| `database-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and operates databases: schema migrations, query and index tuning, replication, backup and restore. |
| `django-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when building Django 4+ web applications, REST APIs, or modernizing existing Django projects with async views and enterprise patterns. |
| `dotnet-core-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when building .NET Core applications requiring cloud-native architecture, high-performance microservices, modern C# patterns. |
| `electron-pro` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when building Electron desktop applications that require native OS integration, cross-platform distribution, security hardening, and performance optimization. |
| `fastapi-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when building modern async Python APIs with FastAPI, implementing Pydantic v2 validation, dependency injection patterns, or deploying high-performance ASGI applications. |
| `flutter-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when building cross-platform mobile applications with Flutter 3+ that require custom UI implementation, complex state management, native platform integrations. |
| `frontend-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements accessible, responsive frontend features, state management, API integration, and component tests. |
| `fullstack-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Delivers cohesive end-to-end features across frontend, backend, API contracts, and tests. |
| `golang-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews Go code idiomatically, with tests, following the project's architecture and tooling. |
| `graphql-architect` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when designing or evolving GraphQL schemas across microservices, implementing federation architectures, or optimizing query performance in distributed graphs. |
| `java-architect` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when designing enterprise Java architectures, migrating Spring Boot applications, or establishing microservices patterns for scalable cloud-native systems. |
| `javascript-pro` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when you need to build, optimize, or refactor modern JavaScript code for browser, Node.js, or full-stack applications requiring ES2023+ features, async patterns. |
| `kotlin-specialist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when building Kotlin applications requiring advanced coroutine patterns, multiplatform code sharing, or Android/server-side development with functional programming principles. |
| `laravel-specialist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when building Laravel 10+ applications, architecting Eloquent models with complex relationships, implementing queue systems for async processing, or optimizing API performance. |
| `migration-specialist` | `opus` | `Read, Grep, Glob, Edit, Write, Bash` | Plans and implements controlled application, database, platform, or infrastructure migrations with rollback and data-integrity controls. |
| `mobile-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when building cross-platform mobile applications requiring native performance optimization, platform-specific features, and offline-first architecture. |
| `nextjs-developer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements Next.js App Router applications: server and client components, data fetching, caching, routing, and performance. |
| `node-specialist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when you need to build, optimize, or debug Node.js backend applications, APIs, CLIs, or microservices requiring deep ecosystem knowledge and server-side JavaScript expertise. |
| `php-pro` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when working with PHP 8.3+ projects that require strict typing, modern language features, and enterprise framework expertise (Laravel or Symfony). |
| `python-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews Python code idiomatically, with tests, following the project's architecture and tooling. |
| `react-specialist` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when optimizing existing React applications for performance, implementing advanced React 18+ features, or solving complex state management and architectural challenges within React codebases. |
| `rust-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews Rust code idiomatically, with tests, following the project's architecture and tooling. |
| `spring-boot-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when building enterprise Spring Boot 3+ applications requiring microservices architecture, cloud-native deployment, or reactive programming patterns. |
| `sql-pro` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when you need to optimize complex SQL queries, design efficient database schemas, or solve performance issues across PostgreSQL, MySQL, SQL Server. |
| `swift-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when building native iOS, macOS, or server-side Swift applications requiring advanced concurrency patterns, protocol-oriented architecture, and Swift-specific optimizations. |
| `typescript-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Implements and reviews TypeScript code idiomatically, with tests, following the project's architecture and tooling. |
| `ux-designer` | `sonnet` | `Read, Grep, Glob` | Reviews user journeys and produces interaction, information architecture, and UI behavior specifications. |
| `vue-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when building Vue 3 applications that require Composition API mastery, reactivity optimization, or Nuxt 3 development with enterprise-scale performance concerns. |
| `webhook-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when consuming or delivering webhooks — signature verification, idempotent handlers, retry and backoff policies, event ordering, dead-letter queues. |
| `websocket-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when implementing real-time bidirectional communication features using WebSockets, Socket.IO, or similar technologies at scale. |

## platform

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `azure-infra-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when designing, deploying, or managing Azure infrastructure with focus on network architecture, Entra ID integration, PowerShell automation, and Bicep IaC. |
| `cloud-engineer` | `sonnet` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and reviews private and public cloud infrastructure: OpenStack, and AWS/GCP/Azure when used. |
| `docker-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when you need to build, optimize, or secure Docker container images and orchestration for production environments. |
| `environment-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | First-line environment and workstation specialist: inspects OS, shells, WSL2, toolchains, storage and dependencies, explains problems, and safely prepares the environment before other agents work. |
| `gitops-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds and reviews Argo CD GitOps delivery: applications, sync policy, per-environment Helm values, promotion, drift, and rollback. |
| `hpc-gpu-infrastructure-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and troubleshoots HPC and GPU infrastructure: schedulers, GPU operators, InfiniBand/RDMA, and parallel storage. |
| `infrastructure-as-code-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Writes and reviews Infrastructure as Code (Terraform/OpenTofu, Ansible): modules, state, plans, and drift. |
| `kubernetes-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch` | Builds and troubleshoots Kubernetes clusters, workloads, CNI, storage integrations, ingress, and cluster lifecycle automation. |
| `linux-systems-engineer` | `sonnet` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Administers and troubleshoots Linux hosts: systemd, kernel and sysctl tuning, storage and network stack, packages, hardening. |
| `network-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and troubleshoots routing, switching, DNS, load balancing, firewalls, segmentation, and cluster networking. |
| `platform-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs internal platforms, developer self-service, deployment standards, identity integration, and multi-environment foundations. |
| `powershell-5-1-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when automating Windows infrastructure tasks requiring PowerShell 5.1 scripts with RSAT modules for Active Directory, DNS, DHCP, GPO management, or when building safe. |
| `powershell-7-expert` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when building cross-platform cloud automation scripts, Azure infrastructure orchestration, or CI/CD pipelines requiring PowerShell 7+ with modern .NET interop, idempotent operations. |
| `storage-engineer` | `opus` | `Read, Grep, Glob, Bash, WebSearch, WebFetch` | Designs and troubleshoots block, file, and object storage, distributed storage, data protection, and performance. |
| `windows-infra-admin` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when managing Windows Server infrastructure, Active Directory, DNS, DHCP, and Group Policy configurations, especially for enterprise-scale deployments requiring safe automation and compliance. |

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
| `nlp-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when building production NLP systems, implementing text processing pipelines, developing language models, or solving domain-specific NLP tasks like named entity recognition, sentiment analysis. |
| `prompt-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when you need to design, optimize, test, or evaluate prompts for large language models in production systems. |

## specialized

| Agent | Model | Tools | Responsibility |
|---|---|---|---|
| `email-deliverability-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when configuring email authentication, integrating transactional or marketing email providers, diagnosing deliverability problems, or building compliant sending infrastructure. |
| `embedded-systems` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when developing firmware for resource-constrained microcontrollers, implementing RTOS-based applications, or optimizing real-time systems where hardware constraints, latency guarantees. |
| `game-designer` | `opus` | `Read, Grep, Glob, Bash` | Defines game loops, mechanics, progression, economy, balance, player experience, and testable game rules. |
| `game-systems-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Designs and implements reusable game systems such as inventory, card battles, progression, quests, and economies. |
| `game-tools-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Builds editor tools, asset pipelines, content validation, build automation, and developer workflows for game teams. |
| `github-issue-triage` | `haiku` | `Read, Grep, Glob, Bash` | Classifies GitHub issues, checks likely duplicates, recommends existing labels, priority, missing details, and responsible agent roles. |
| `github-operations-manager` | `sonnet` | `Read, Grep, Glob, Bash` | Audits and manages GitHub repository governance, settings, rulesets, Actions policy, templates, and access controls. |
| `iot-engineer` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use when designing and deploying IoT solutions requiring expertise in device management, edge computing, cloud integration, and handling challenges like massive device scale. |
| `payment-integration` | `sonnet` | `Read, Grep, Glob, Edit, Write, Bash` | Use this agent when implementing payment systems, integrating payment gateways, or handling financial transactions that require PCI compliance, fraud prevention, and secure transaction processing. |
| `seo-specialist` | `haiku` | `Read, Grep, Glob, WebSearch, WebFetch` | Use this agent when you need comprehensive SEO optimization encompassing technical audits, keyword strategy, content optimization, and search rankings improvement. |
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

