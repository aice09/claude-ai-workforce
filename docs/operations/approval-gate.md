---
description: "A Claude Code PreToolUse hook that makes git push, tag, merge, publish, deploy and destroy commands wait for the owner's approval."
---

# Approval gate

The lifecycle says that nothing is pushed, tagged, merged, published, deployed or destroyed without the owner. The approval gate is the part that enforces it: a Claude Code hook that looks at every shell command before it runs.

## What it does

| Who runs the command | Result |
|---|---|
| The main session (the CEO) | Claude Code shows the permission prompt with the gate's reason. You approve or refuse. This happens even if the command is on your allow list |
| A subagent or an Agent Team teammate | Denied. The worker is told to report back, so the request reaches you through the main session |
| A non-interactive run (`claude -p`) | Denied: there is nobody to ask |

Commands it gates:

| Category | Examples |
|---|---|
| Git and GitHub | `git push`, `git tag <name>`, `gh pr merge`, `gh release create`, `gh repo delete` |
| Publishing | `npm publish`, `cargo publish`, `twine upload`, `docker push` |
| Kubernetes and GitOps | `helm install`, `helm upgrade`, `kubectl apply`, `kubectl delete`, `kubectl drain`, `argocd app sync` |
| Infrastructure | `terraform apply`, `terraform destroy`, `pulumi up`, `ansible-playbook` without `--check` |
| Hosting | `vercel --prod`, `wrangler deploy` |

Reading is never gated: `git status`, `git tag -l`, `kubectl get`, `helm template`, `terraform plan`, `gh pr view`.

Tested on 2026-12-05 with Claude Code 2.1.323: a `git push` that was explicitly allow-listed was still stopped, and nothing reached the remote.

## Switching it on

**Plugin install:** it is on. The plugin ships `hooks/hooks.json`.

**Script install:** the installer copies `approval-gate.py` to `~/.claude/hooks/` and stops there, because it never edits your `settings.json`. Merge the `hooks` block of `examples/hooks-settings.json` into your `settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|PowerShell",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.claude/hooks/approval-gate.py || python ~/.claude/hooks/approval-gate.py",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

Check it with `/hooks` in a session. On Windows the hook command runs in Git Bash, which Claude Code uses when it is installed.

## Options

| Environment variable | Effect |
|---|---|
| `LAZY_CARL_GATE=deny` | The main session is denied too. You run those commands yourself |
| `LAZY_CARL_GATE=off` | The gate does nothing |

Set it in the `env` of a project's `.claude/settings.local.json` to change one project only.

## Limits

- It matches command text. A command hidden inside a script (`./deploy.sh`), or a tool that is not on the list, is not seen. It is a seat belt for the common cases, not a sandbox: keep credentials for production out of reach, and use branch protection and cluster access control.
- It gates shell commands only, not MCP tools or API calls made from code.
- If the script cannot run (Python missing), Claude Code reports a hook error and the command proceeds under your normal permission settings.
- How a prompt-forcing hook behaves in `bypassPermissions` mode is not documented by Claude Code. Use `LAZY_CARL_GATE=deny` there.
