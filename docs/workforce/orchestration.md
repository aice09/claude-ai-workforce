# Workforce Workflow Playbook

This playbook defines reusable collaboration patterns for Claude Code agents. It is intentionally independent of any particular repository, programming language, product, cloud, or deployment platform.

## 1. Operating principles

1. **One accountable coordinator:** the main Claude session or an explicitly designated team lead owns scope, integration, and the final report.
2. **Delegate bounded work:** assign each agent a clear objective, context, constraints, expected output, and completion condition.
3. **Use the smallest effective team:** do not start every available agent for routine work.
4. **Inspect before changing:** understand the repository, current behavior, and local conventions before implementation.
5. **Separate analysis from authorization:** a recommendation or agent review is not permission to perform a consequential action.
6. **Verify claims:** distinguish observed facts, assumptions, hypotheses, and recommendations.
7. **Protect shared state:** avoid simultaneous edits to the same files, shared resources, or mutable external systems unless ownership and coordination are explicit.
8. **Keep humans accountable:** human owners retain responsibility for business decisions, protected merges, production changes, access changes, and other high-impact actions.

## 2. Choose the execution mode

### Use a subagent when

- The task is narrow and independently answerable.
- The worker can return findings to the main session.
- Direct collaboration between workers is unnecessary.
- You want lower coordination overhead.

Examples: inspect a diff, research a dependency, classify a small set of issues, review a design, or draft documentation from verified material.

### Use an Agent Team when

- Several substantial workstreams can proceed in parallel.
- Teammates need to communicate directly or coordinate shared decisions.
- The task benefits from separate context windows and a shared task list.
- The team lead can define clear ownership and integrate the outputs.

Examples: a cross-layer feature, a major refactor with independent modules, or a multi-disciplinary investigation.

Agent Teams can use more tokens and create more coordination overhead. Enabling Agent Teams does not mean every task should become a team. Use subagents for routine work even when the feature is enabled, where supported by the installed Claude Code version and invocation pattern.

## 3. Standard work lifecycle

| Stage | Typical lead | Supporting roles | Exit condition |
|---|---|---|---|
| Intake | Project Manager or main session | Product Manager, Business Analyst | Goal, requester, scope, urgency, and constraints are understood |
| Discovery | Researcher or relevant specialist | Requirements Analyst, domain specialist | Current state and evidence are documented |
| Requirements | Product Manager / Requirements Analyst | Business Analyst, UX Designer | Outcomes, non-goals, and acceptance criteria are clear |
| Design | System / Software Architect | API, Database, Security, Platform specialists | Interfaces, trade-offs, risks, and decisions are recorded |
| Planning | Project Manager | Technical leads, Release Manager | Work is decomposed with dependencies and owners |
| Implementation | Relevant developer or domain engineer | Other specialists as needed | Changes are scoped and implemented |
| Verification | QA Engineer | Test Automation, Code Review, Security, Performance | Acceptance criteria and relevant quality checks pass |
| Delivery | Release Manager / human owner | SRE, DevOps, Technical Writer | Readiness, rollout, monitoring, and rollback are addressed |
| Learning | Incident Commander / Project Manager | Relevant specialists | Follow-up actions and documentation are captured |

Not every task requires every stage. For a small change, combine stages while preserving the necessary checks.

## 4. Standard delegation contract

Every delegated task should specify:

- **Objective:** what outcome is required.
- **Context:** relevant files, systems, decisions, and constraints.
- **Scope:** what the agent may and may not change.
- **Ownership:** the agent responsible for the task and any shared-file boundaries.
- **Tools and permissions:** the minimum access needed.
- **Expected output:** patch, report, tests, design, checklist, or recommendation.
- **Verification:** how completion will be demonstrated.
- **Escalation:** when to stop and ask the coordinator or human owner.

Suggested handoff format:

```text
Objective:
Context:
Scope:
Out of scope:
Files/resources owned:
Allowed actions:
Expected output:
Acceptance criteria:
Escalate when:
```

## 5. Review and quality workflow

For changes that affect software or configuration:

1. Confirm the intended behavior and acceptance criteria.
2. Ask the implementer to summarize changed files and design choices.
3. Run relevant automated checks where available.
4. Have a reviewer inspect the actual diff, not only the implementer's summary.
5. Add domain-specific security, data, compatibility, accessibility, reliability, or performance review when relevant.
6. Address findings or explicitly document accepted residual risks.
7. Have the coordinator verify the final state and report what was and was not tested.

Reviewers should be independent of the implementation where practical. A reviewer must not claim tests passed unless the tests were actually run and their results observed.

## 6. Git and work-item workflow

A generic work-item lifecycle is:

1. Intake and classify the request.
2. Clarify missing information and define acceptance criteria.
3. Prioritize and identify dependencies with the accountable human or product owner.
4. Assign one primary implementation owner.
5. Implement in a bounded branch or isolated worktree when appropriate.
6. Open a pull request with context, test evidence, and risk notes.
7. Run required automated checks and independent reviews.
8. Obtain required human approvals and merge through repository policy.
9. Coordinate release or deployment separately from code merge.
10. Close the work item only after acceptance and documentation requirements are met.

AI agent names are not automatically Git hosting identities. Use real authorized user or team accounts for native assignees, review requests, CODEOWNERS, and approvals. An agent's statement that a change is approved is not equivalent to a platform-recorded approving review.

## 7. Operational and incident work

For an incident or production issue:

1. Assign an incident owner or human incident commander.
2. Establish impact, timeline, scope, and known facts.
3. Keep investigative agents read-only by default.
4. Split investigation into independent hypotheses or system areas.
5. Preserve evidence and record commands or queries used.
6. Present mitigations with impact, prerequisites, risks, and rollback steps.
7. Require explicit authorization before executing production changes, failovers, destructive commands, or security-sensitive actions.
8. Verify recovery and monitor for recurrence.
9. Produce a factual post-incident review with follow-up owners.

Do not run multiple agents against the same live system if their actions could interfere with one another.

## 8. Parallelization and conflict control

Good candidates for parallel work:

- Independent read-only research and reviews.
- Separate modules with agreed ownership boundaries.
- Test design and documentation that do not conflict with implementation.
- Independent failure hypotheses using the same read-only evidence.

Avoid parallel execution when:

- Multiple agents would edit the same file or shared interface.
- A shared schema, contract, or migration is changing without a designated owner.
- Agents could mutate the same external resource.
- A release, deployment, access change, or data operation must happen in a controlled sequence.

When parallel implementation is justified, assign file or module ownership, use separate branches/worktrees where appropriate, and make the coordinator responsible for integration and conflict resolution.

## 9. Approval boundaries

Require explicit human approval before actions such as:

- Production deployment, rollback, failover, or restart with material impact.
- Destructive operations, data deletion, irreversible migrations, or bulk edits.
- Changing access, permissions, identity policies, repository visibility, or branch protection.
- Merging protected branches when policy requires human review.
- Publishing releases, packages, artifacts, or public communications.
- Spending money, provisioning paid resources, or changing quotas.
- Modifying secrets, credentials, or security controls.

The exact approval process should follow the policies of the repository and organization. A general agent instruction does not replace technical enforcement such as permissions, branch rules, protected environments, or change-management controls.

## 10. Definition of done

A task is complete when applicable conditions are met:

- The requested outcome and acceptance criteria are satisfied.
- The implementation is limited to the agreed scope.
- Relevant tests, checks, and reviews have been completed and their results recorded.
- Security, privacy, compatibility, and operational risks have been considered where relevant.
- Documentation and examples reflect the actual behavior.
- No credentials, secrets, or unrelated generated files were introduced.
- Required human approvals and delivery steps are complete.
- Remaining limitations, follow-up work, and unverified assumptions are disclosed.

## 11. Final reporting format

The coordinator's final report should include:

1. **Outcome:** what was completed or concluded.
2. **Agents involved:** roles and bounded responsibilities.
3. **Changes:** files, systems, or work items affected.
4. **Verification:** commands/checks run and actual results.
5. **Decisions:** important trade-offs and rationale.
6. **Risks and limitations:** unresolved issues, assumptions, and unverified areas.
7. **Approvals:** actions that were authorized, pending, or deliberately not performed.
8. **Next actions:** only concrete remaining work with proposed owners.
