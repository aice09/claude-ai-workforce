# ServiceNow Department

Ten ServiceNow specialists inside the wider workforce. They follow the same playbook (`WORKFLOW_PLAYBOOK.md`), are started by the same orchestrator, and hand work to the SRE, platform, security, architecture and QA agents described in `ARCHITECTURE.md`. Added 2026-12-05; all ten were created here, because the upstream catalog has no ServiceNow agents.

## 1. Team architecture

```mermaid
flowchart TB
    O[Orchestrator<br/>main Claude session] -->|ServiceNow request| L

    subgraph SN["ServiceNow department"]
        L[servicenow-architect<br/>team lead: direction + delegation plan]
        BA[servicenow-business-analyst]
        ITSM[servicenow-itsm-specialist]
        ITOM[servicenow-itom-specialist]
        CMDB[servicenow-cmdb-asset-specialist]
        DEV[servicenow-developer]
        INT[servicenow-integration-engineer]
        ADM[servicenow-administrator]
        SEC[servicenow-security-specialist]
        QA[servicenow-test-engineer]
    end

    L -.->|plan returned| O
    O --> BA & ITSM & ITOM & CMDB & DEV & INT & ADM & SEC & QA

    BA ==>|stories + acceptance criteria| ITSM
    ITSM ==>|configuration spec| ADM
    ITSM ==>|scripted needs| DEV
    ITOM ==>|populates| CMDB
    DEV ==>|change in update set / repo| QA
    INT ==>|change in update set / repo| QA
    ADM ==>|configuration| QA
    DEV ==> SEC
    INT ==> SEC
    QA ==>|test evidence| REL
    SEC ==>|findings| REL

    subgraph WF["Rest of the workforce"]
        ARCH[system-architect<br/>api-architect<br/>architecture-advisor]
        PLAT[sre-engineer<br/>observability-engineer<br/>network-engineer<br/>platform-engineer]
        WSEC[security-architect<br/>identity-access-engineer<br/>devsecops-engineer<br/>compliance-reviewer]
        WQA[qa-engineer<br/>code-reviewer<br/>performance-engineer]
        REL[release-manager]
        DOC[technical-writer]
    end

    L <-->|enterprise fit| ARCH
    INT <-->|contracts, network, certificates| ARCH
    INT <--> PLAT
    ITOM <-->|alerts, monitoring sources| PLAT
    SEC <-->|SSO, threat model, audit| WSEC
    QA <-->|cross-system test strategy| WQA
    REL ==>|go / no-go recommendation| U([Owner])
```

**How the lead works.** No agent in this workforce has the Agent tool, so none can start another agent (Claude Code would allow it; this is a design choice that keeps one coordinator accountable). `servicenow-architect` is the team lead in the sense that matters: for any ServiceNow request that needs more than one specialist, the orchestrator asks it first, and it returns a delegation plan (task, owner, order, required review). The orchestrator then runs that plan and stays accountable for integration and the final report. For a one-specialist task, the orchestrator goes straight to that specialist.

## 2. Agent catalog and responsibility matrix

| Agent | Model | Tools | Owns | Does not do |
|---|---|---|---|---|
| `servicenow-architect` (lead) | opus | Read, Grep, Glob, Bash, Web | Governance, application and integration architecture, scalability, upgrade impact, delegation plan | Edit anything |
| `servicenow-business-analyst` | sonnet | Read, Grep, Glob | Requirements, workflow analysis, user stories, acceptance criteria, baseline fit | Design the technical solution |
| `servicenow-itsm-specialist` | sonnet | Read, Grep, Glob, Web | Incident, Problem, Change, Request, Catalog, Knowledge process design and configuration spec | Edit; script |
| `servicenow-itom-specialist` | sonnet | Read, Grep, Glob, Bash, Web | Discovery, Service Mapping, Event Management, service health | Decide the CI model |
| `servicenow-cmdb-asset-specialist` | sonnet | Read, Grep, Glob, Bash, Web | CI modeling (CSDM), data quality, relationships, HAM, SAM, lifecycle | Run discovery |
| `servicenow-developer` | sonnet | Read, Grep, Glob, Edit, Write, Bash, Web | Glide scripting, Business Rules, Script Includes, client scripts, UI Policies/Actions, Service Portal | Decide whether to build; build integrations |
| `servicenow-integration-engineer` | sonnet | Read, Grep, Glob, Edit, Write, Bash, Web | REST/SOAP, IntegrationHub, MID Server, import sets, authentication | Open network paths; run identity providers |
| `servicenow-administrator` | sonnet | Read, Grep, Glob, Bash, Web | Instance configuration, users/groups/roles, health, clones, upgrades, promotion | Design ACLs; script |
| `servicenow-security-specialist` | opus | Read, Grep, Glob, Bash | ACL and role design, application security review, hardening, audit readiness | Implement its own findings |
| `servicenow-test-engineer` | sonnet | Read, Grep, Glob, Edit, Write, Bash | ATF suites, regression, upgrade compatibility, deployment validation | Fix the defects it finds |

"Web" is `WebSearch, WebFetch`, given to roles that must check product documentation for the instance's release. Only three agents can write files. None has an MCP tool: there is no ServiceNow connection configured, so agents work on exported files, a scoped-app repository, or commands the owner approves.

Overlaps resolved:

| Topic | Owner | Other party's part |
|---|---|---|
| ACLs | `servicenow-security-specialist` designs and reviews | `servicenow-administrator` implements |
| CMDB | `servicenow-cmdb-asset-specialist` owns the model and quality | `servicenow-itom-specialist` owns how data arrives |
| MID Server | `servicenow-integration-engineer` owns connectivity | `servicenow-itom-specialist` uses it for Discovery |
| Requirements | `servicenow-business-analyst` writes stories | `servicenow-itsm-specialist` turns them into process configuration |
| Catalog items | `servicenow-itsm-specialist` designs | `servicenow-administrator` configures, `servicenow-developer` scripts only what configuration cannot do |
| Testing | `servicenow-test-engineer` | The developer supplies a testable change; it does not sign off its own work |

## 3. ITSM and ITOM workflow coverage

| Process / capability | Design owner | Build | Verify |
|---|---|---|---|
| Incident Management (priority, assignment, SLA, major incident) | `servicenow-itsm-specialist` | administrator; developer if scripted | test engineer |
| Problem Management (known errors, root cause) | `servicenow-itsm-specialist` | administrator | test engineer |
| Change Management (models, risk, approvals, CAB, standard changes) | `servicenow-itsm-specialist` | administrator; developer for custom risk logic | test engineer; security specialist for approval bypass |
| Request Management and Service Catalog | `servicenow-itsm-specialist` | administrator; developer; integration engineer for fulfilment in other systems | test engineer |
| Knowledge Management | `servicenow-itsm-specialist` | administrator | test engineer |
| Discovery | `servicenow-itom-specialist` | itom specialist specifies, administrator applies | cmdb specialist checks resulting data |
| Service Mapping | `servicenow-itom-specialist` | same | cmdb specialist; `sre-engineer` confirms the map matches reality |
| Event Management | `servicenow-itom-specialist` with `observability-engineer` for the source side | integration engineer for connectors | test engineer; `sre-engineer` for alert quality |
| Operational visibility (service health) | `servicenow-itom-specialist` | administrator | `sre-engineer` |
| CI modeling, CMDB Health | `servicenow-cmdb-asset-specialist` | administrator | cmdb specialist reports the numbers |
| Hardware and Software Asset Management | `servicenow-cmdb-asset-specialist` | administrator; integration engineer for procurement or licence feeds | test engineer |

Operations link: an incident in the real infrastructure is still run by `incident-commander` and `sre-engineer`. The ServiceNow team owns the record and the process around it (incident, problem, change), not the technical investigation.

## 4. Integration architecture

Owner: `servicenow-integration-engineer`; direction from `servicenow-architect`; cross-system contracts with `api-architect`.

| Direction | Preferred mechanism | Use instead when |
|---|---|---|
| Inbound, record-level | Scripted REST API (versioned, validates input) | Table API only for simple, trusted, internal consumers |
| Inbound, bulk | Import set + transform map, through identification and reconciliation for CIs | — |
| Outbound | IntegrationHub spoke or flow action | REST/SOAP message from script when no spoke fits |
| Behind the firewall | MID Server | — |
| Events from monitoring | Event Management connector or inbound event API | — |

Standards:

- **Authentication:** OAuth 2.0 or mutual TLS. Basic authentication only where the other system offers nothing else, and then over TLS with a dedicated user.
- **Credentials and endpoints:** connection and credential aliases. Nothing in scripts, properties or update sets.
- **Integration users:** one per integration, web-service-only, with the minimum table roles. Never `admin`.
- **Reliability:** idempotent by correlation id, staging table before target table, retry with backoff, a dead-letter path, and an alert when it fails.
- **Network:** MID Server placement, firewall rules and proxies go through `network-engineer`; certificates and secret stores through `devsecops-engineer`; SSO and identity provider work through `identity-access-engineer`.
- **CMDB writes:** always through identification and reconciliation, never direct inserts.

## 5. Security and access-control standards

Owner: `servicenow-security-specialist` (review and design). Implemented by the administrator and developer.

- **Default deny.** A new table has ACLs before it has data. No ACL on sensitive data with empty role, condition and script.
- **Roles go to groups, groups to users.** No direct role grants. `admin` and `security_admin` are never granted without the owner's explicit authorization; `security_admin` stays elevation-only.
- **Least privilege for agents too.** Seven of the ten agents cannot write files. An agent that is given instance access should get a non-admin account limited to its scope in a sub-production instance.
- **Script security.** Client-callable Script Includes check access and return only needed fields; server code that reads on behalf of a user respects ACLs (`GlideRecordSecure` or explicit checks); scripted REST resources require authentication and authorization; cross-scope access is declared.
- **Hardening.** Track Instance Security Center findings; enforce SSO and MFA, session and password policy; encrypt sensitive fields; restrict by IP where possible.
- **Audit readiness.** Audit sensitive tables; keep role and elevation logs; check segregation of duties (the person who builds a change does not approve or promote it).
- **Secrets.** No agent reads, prints or stores a credential. Credentials are referred to by record or alias name.
- **Disclosure.** Unfixed findings are not written to public repositories or widely visible tickets.
- Enterprise-level concerns go to `security-architect` (threat model), `identity-access-engineer` (SSO, provisioning) and `compliance-reviewer` (control mapping).

## 6. Development and testing standards

**Order of preference:** baseline configuration → supported extension (scoped application, extension points, Flow Designer, UI Policies, Data Policies) → script. A customization of a baseline record needs the architect's agreement and is recorded as technical debt, because it becomes a skipped record at upgrade.

**Scripting (`servicenow-developer`):**

- Documented Glide APIs only. No DOM manipulation, no `eval`, no undocumented endpoints.
- Server: thin Business Rules with tight conditions; logic in Script Includes; no `current.update()` in a Business Rule; no queries in loops; `GlideAggregate` for counts; indexed encoded queries.
- Client: UI Policy before Client Script; `GlideAjax` or `g_scratchpad`, never synchronous `GlideRecord` or `getXMLWait`.
- No hard-coded `sys_id`s, URLs or credentials: use system properties and aliases.
- Scoped application by default; global scope only by the architect's decision.
- Background scripts that write data need authorization on every instance.

**Change capture:** every change is in a named update set or a scoped application in source control, linked to a story or change record. Nothing in the Default update set. Nothing changed by hand in test or production.

**Testing (`servicenow-test-engineer`):**

- Each change arrives with an ATF test, or is testable enough for the test engineer to write one.
- Tests run as the real persona by impersonation, with negative tests per role.
- Tests create and roll back their own data.
- A regression suite per application runs before every promotion.
- ATF runs in sub-production only and stays disabled in production.
- Upgrades: run suites on the upgraded sub-production instance and review skipped records before production.
- The implementer does not sign off its own work; a pass is reported only with the suite result.

## 7. Deployment and release procedure

| Step | Owner | Gate |
|---|---|---|
| 1. Requirements and fit | `servicenow-business-analyst`, `servicenow-itsm-specialist` | Stories have acceptance criteria |
| 2. Design and plan | `servicenow-architect` | Customization and upgrade impact stated; delegation plan |
| 3. Build in development | developer, integration engineer, administrator | Change captured in update set or repository |
| 4. Peer and security review | `code-reviewer` for scripts, `servicenow-security-specialist` | No open high-severity finding |
| 5. Promote to test | `servicenow-administrator` | Preview clean; collisions resolved and recorded |
| 6. Test | `servicenow-test-engineer` | ATF regression suite passes; results attached |
| 7. Release readiness | `release-manager` | Change record, back-out plan, validation suite, communications |
| 8. **Owner authorizes production** | Owner | Explicit approval for this promotion |
| 9. Promote to production | `servicenow-administrator`, or the owner by hand | Same artefact that passed test; no manual edits |
| 10. Deployment validation | `servicenow-test-engineer` | Smoke checklist passes; integrations and scheduled jobs checked |
| 11. Close | `technical-writer`, `release-manager` | Documentation and knowledge articles updated; change closed |

Back-out: for a scoped application, reinstall the previous version; for an update set, the prepared back-out update set. A clone is not a back-out plan.

**Production boundary, in every ServiceNow agent's prompt:** no change to a production instance (records, configuration, update-set commit, application install, plugin activation, script execution, users or roles) without explicit authorization for that exact action; work happens in development or sub-production; the instance is named in every report; an instance the agent was not told about is treated as production. As with the rest of the workforce, the tool list is not the enforcement: the permission prompt and the account the agent is given are.

## Invocation examples

```text
Ask servicenow-architect to plan a laptop-request catalog item with manager
approval and asset allocation. Plan only: tasks, owners, order, reviews.
```

```text
Use servicenow-developer to fix the business rule in src/br_set_priority.js
in the dev scoped app. Then code-reviewer on the diff and
servicenow-test-engineer to write the ATF test. Nothing leaves dev.
```

```text
Have servicenow-security-specialist review the ACL export in acls.md for the
HR app, read-only, findings by severity. In parallel, identity-access-engineer
reviews the SSO configuration notes.
```

```text
Use servicenow-itom-specialist and servicenow-cmdb-asset-specialist in
parallel on the duplicate-CI problem: one on how the data arrives, one on
identification rules and remediation. Change nothing.
```

## Instance access (decided 2026-12-05)

The owner delegated this decision. Until the owner names instances:

- **No instance names are written into any agent.** The generic rule stands: an instance the agent was not told about is production.
- **Agents have no instance access.** They work on exported files, update-set XML and scoped-application repositories.
- **When an instance exists,** access is a dedicated non-admin account on the development instance only, with roles limited to the application's scope, handed to one task at a time. Test and production promotion stays with a person. No MCP or API connection to a production instance is configured for agents.
- Adding instance names or a connection later is a change to this section and to the agents' operating rules, made with the owner.
