# AI Workforce Operating System

How every project is run: who decides what, which phases a project goes through, and where the owner's approval is required. The 110 agents are defined in `~/.claude/agents/`; who handles which task is in `~/.claude/workforce-docs/AGENT_MATRIX.md`; delegation mechanics are in `orchestration.md`; model choice is in `model-selection.md`.

## 1. Organization

```mermaid
flowchart TB
    OWNER([Human owner<br/>final authority]) --> CEO

    CEO[CEO — Chief Orchestrator<br/>the main Claude session]
    CEO --> CTO[CTO<br/>architecture-advisor]
    CEO --> CPO[CPO<br/>product-manager]
    CEO --> COO[COO<br/>project-manager]
    CEO --> CISO[CISO<br/>security-architect]

    CPO --> PD[Product and discovery<br/>business-analyst, requirements-analyst<br/>researcher, ux-designer]
    COO --> DEL[Delivery<br/>release-manager<br/>github-project-manager]

    CTO --> ARCH[Architecture and Software Engineering<br/>lead: system-architect]
    CTO --> ENG[Backend and Frontend Engineering<br/>lead: software-architect]
    CTO --> PLAT[Platform Engineering<br/>lead: platform-engineer]
    CTO --> ENV[Environment Engineering and<br/>Developer Workstation Operations<br/>lead: environment-engineer]
    CTO --> K8S[Kubernetes and Infrastructure<br/>lead: kubernetes-engineer]
    CTO --> SRE[SRE and DevOps<br/>lead: sre-engineer]
    CTO --> DATA[Database and Storage<br/>lead: database-architect]
    CTO --> NET[Networking<br/>lead: network-engineer]
    CTO --> AI[AI/ML and Data Engineering<br/>lead: llm-architect]
    CTO --> QA[QA and Testing<br/>lead: qa-engineer]
    CTO --> DOC[Documentation<br/>lead: technical-writer]
    CTO --> SPEC[Specialized Engineering<br/>game, GitHub operations]
    SPEC --> SN[ServiceNow sub-department<br/>lead: servicenow-architect]

    CISO --> SEC[Security and DevSecOps<br/>lead: security-architect]
```

The chart shows accountability, not message flow. Mechanically, every agent is started by the CEO and reports to the CEO, because no agent in this workforce is given the Agent tool (see `orchestration.md`). "Escalate to the CTO" means: the CEO next asks the agent that holds the CTO role.
