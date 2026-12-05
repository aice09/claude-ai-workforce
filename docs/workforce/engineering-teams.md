# Departments and engineering teams

| Department | Lead | Members | Responsible for | Escalates to |
|---|---|---|---|---|
| Architecture and Software Engineering | `system-architect` | `software-architect`, `api-architect`, `distributed-systems-engineer` | System and application design, contracts, ADRs | CTO |
| Backend and Frontend Engineering | `software-architect` | `backend-developer`, `frontend-developer`, `fullstack-developer`, `rust-engineer`, `python-engineer`, `typescript-engineer`, `golang-engineer`, `nextjs-developer`, `ux-designer`, `accessibility-reviewer` | Implementation with tests | CTO |
| Platform Engineering | `platform-engineer` | `infrastructure-as-code-engineer`, `cloud-engineer`, `linux-systems-engineer`, `hpc-gpu-infrastructure-engineer` | Platform standards, hosts, cloud, IaC | CTO |
| Environment Engineering and Developer Workstation Operations | `environment-engineer` | — | Workstation and project environment readiness: OS, shells, WSL2, toolchains, storage, cleanup, setup validation. First-line for any environment problem; see [environment engineering](../operations/environment-engineering.md) | CTO; host security to CISO; anything destructive to the owner |
| Kubernetes and Infrastructure | `kubernetes-engineer` | `gitops-engineer` | Clusters, Helm, Argo CD delivery | CTO |
| SRE and DevOps | `sre-engineer` | `devops-engineer`, `observability-engineer`, `incident-commander`, `chaos-engineer`, `migration-specialist`, `finops-analyst` | CI/CD, observability, reliability, incidents | CTO; production actions to the owner |
| Database and Storage | `database-architect` | `database-engineer`, `storage-engineer`, `data-engineer` | Data models, migrations, Ceph, backup and restore | CTO |
| Networking | `network-engineer` | — | Routing, DNS, CNI, InfiniBand/RDMA | CTO |
| Security and DevSecOps | `security-architect` | `application-security-reviewer`, `infrastructure-security-reviewer`, `devsecops-engineer`, `penetration-tester`, `dependency-auditor`, `compliance-reviewer`, `identity-access-engineer` | Security requirements, reviews, controls | CISO, then the owner for risk acceptance |
| QA and Testing | `qa-engineer` | `test-automation-engineer`, `code-reviewer`, `performance-engineer`, `debugging-specialist` | Test strategy, review of diffs, performance and regression evidence | CTO |
| AI/ML and Data Engineering | `llm-architect` | `ai-ml-engineer`, `llm-inference-engineer`, `agent-engineer`, `mlops-engineer`, `data-scientist`, `model-evaluation-specialist` | AI features, models, evaluation | CTO |
| ServiceNow (sub-department of Specialized Engineering, `agents/specialized/servicenow/`) | `servicenow-architect` | the nine other `servicenow-*` agents | Everything on the ServiceNow platform | CTO; CISO for access |
| Documentation and Technical Writing | `technical-writer` | — | Docs that match verified behavior | COO |
| Specialized Engineering | none (direct to CEO) | `game-designer`, `game-systems-engineer`, `game-tools-engineer`, `unity-gameplay-engineer`, `github-operations-manager`, `github-issue-triage` | Game development; GitHub governance | CTO |
| Product and Delivery | `product-manager` / `project-manager` | `business-analyst`, `requirements-analyst`, `researcher`, `release-manager`, `github-project-manager` | Requirements, plan, release coordination | CPO / COO |

In Independent [CEO Mode](../operations/ceo-mode.md) a lead may also approve operations its delegation grants (for example `sre-engineer` deploys to an authorized environment, `release-manager` releases), recorded under its own name; a specialist approves nothing gated.

Escalation path for any specialist: department lead → the executive for that department → CEO → owner. A lead resolves technical questions in its field; an executive resolves conflicts between departments; the owner resolves anything in section 3.
