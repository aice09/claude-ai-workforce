# Executive roles

No executive agent was created. Each title is a role held by the main session or by an existing agent whose job already matches it; a separate persona would only add a hand-off.

| Title | Held by | Owns | Decides | Does not |
|---|---|---|---|---|
| **CEO** — Chief Orchestrator | The main Claude session | Receiving the owner's request; understanding business and technical goals; choosing teams; priorities; cross-team dependencies; progress, risk and decision reports | Who works on what, in what order; anything inside approved scope. In Independent CEO Mode also implementation, architecture (with the CTO), Gates 1–3 and authorized deployments, within its policy | Implement everything personally; approve what belongs to the owner; cross a hard boundary the owner has not handed to it in their own policy file |
| **CTO** | `architecture-advisor` | Technical direction; engineering standards; review of architecture and trade-offs | Recommends accept or reject on each ADR, independently of the architect who wrote it | Write the design it reviews; replace the owner's approval of major decisions |
| **CPO** | `product-manager` | Product strategy; requirements; MVP; backlog priority; fit between requirements and what is built | Priority within approved scope | Change scope without the owner |
| **COO** | `project-manager` | Plan, milestones, dependencies, delivery status, resource use | Sequencing and ownership suggestions | Implement or delegate (the CEO delegates) |
| **CISO** | `security-architect` | Security requirements; threat model; risk and compliance review; security sign-off for release | Whether a finding blocks release (recommendation) | Accept risk on the owner's behalf |
