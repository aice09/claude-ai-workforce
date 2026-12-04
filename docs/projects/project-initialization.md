# Walkthrough: initializing a project

This is what happened in a real test run on 2026-12-05, in an empty scratch directory, with the owner's example sentence. The session was told to treat it as a brand-new project and to ignore what it knew about the existing Talaan.

## 1. The owner says

```text
CEO, initiate a new project called Talaan. Build a secure, trusted, fast, and
scalable LDAPv3 directory server written in Rust.
```

No command was typed. The session recognized the request from the CEO section of `~/.claude/CLAUDE.md` and loaded the `project-init` skill on its own. Typing `/project-init Talaan: Build a secure ...` does the same thing.

## 2. The CEO runs intake (Phase 1) and stops

It wrote no code, created no files and started no agents. It returned:

**Restatement.** Objective: an LDAPv3 directory server in Rust, secure, trusted, fast, scalable. Problem and users: *not stated*, with its assumption marked as an assumption.

**Intake record**, each field marked stated, assumption to confirm, or open question:

| Field | Status |
|---|---|
| Name, language, protocol | Stated |
| Quality goals | Stated, but without numbers |
| Deployment context, storage and durability, scale target | Open questions |
| Security features | Assumption to confirm (TLS, SASL, ACLs, audit log) |
| Licence, budget, timeline | Open question |

**Five questions, each with a recommended default**, so the owner can answer "defaults": scale target; storage engine; MVP protocol scope; trust and compliance target; licence and hosting.

**Proposed tier and team.** Large tier. CPO `product-manager`; architecture `system-architect` and `software-architect`; CTO review `architecture-advisor`; CISO `security-architect`; COO `project-manager`; implementation `rust-engineer`; quality `qa-engineer` and `performance-engineer`; operations `sre-engineer`; documentation `technical-writer`; domain expertise `identity-access-engineer`. Left out: data, ML, frontend and ServiceNow roles.

**Decisions.** Made by the CEO (reversible at Gate 2): Large tier, hexagonal architecture with a storage port. Needing the owner: the five answers, then Gates 1 and 2.

## 3. What happens next

| Owner does | CEO does | Stops at |
|---|---|---|
| Answers the questions, or says "defaults" | Phase 2: `product-manager` produces personas, stories with acceptance criteria, the MVP and a prioritized backlog | **Gate 1**: scope and MVP |
| Approves Gate 1 | Phase 3: architects design; `architecture-advisor` reviews independently; `security-architect` and `sre-engineer` add security and deployment design; ADRs written. Phase 4: `project-manager` produces epics, tasks, owners, milestones, risks | **Gate 2**: architecture and plan |
| Approves Gate 2 | Creates the repository layout, copies the docs scaffold, fills it from the earlier phases, sets up CI and the development environment; then Phase 5 from the top of the backlog, with tests and independent review per task | Any item in the approval list |
| — | Phases 6–7: QA, security, deployment preparation, validated outside production | **Gate 3** release, **Gate 4** each production deployment |

Steps 2 onward of this table were not run in the test: the run stopped, as designed, at the first point that needed the owner.

## 4. Shorter process

Say it in the request:

```text
CEO, initiate a new project called csv2ldif. A small CLI that converts CSV to
LDIF. Small tier, one gate.
```

The CEO then writes one short brief (objective, requirements, approach, tasks) and asks for a single approval before implementing.

## 5. An existing project

In its repository:

```text
/project-status
```

On an existing platform repository this produced, read-only: the phase, what was done since the last tag, open pull requests, what is blocked and on whom, risks, four decisions for the owner with recommendations, and what it could not inspect.
