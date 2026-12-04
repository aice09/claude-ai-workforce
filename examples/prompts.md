# Example requests

The full playbook, with the model to choose for each prompt and what the workers run on, is in [docs/projects/prompt-playbook.md](../docs/projects/prompt-playbook.md).

New project, in an empty directory:

```text
CEO, initiate a new project called Talaan. Build a secure, trusted, fast, and
scalable LDAPv3 directory server written in Rust.
```

Small project, one approval:

```text
CEO, initiate a new project called csv2ldif. A small CLI that converts CSV to
LDIF. Small tier, one gate.
```

Existing project, in its repository:

```text
/project-status
/project-continue finish the backlog items marked ready
/project-review
/project-security
/project-release 0.6.0
```

One specialist directly:

```text
Use the software-architect subagent to propose a hexagonal structure for the
booking module in this repo. Read-only.
```
