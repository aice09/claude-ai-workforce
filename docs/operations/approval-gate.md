---
description: "A Claude Code PreToolUse hook that makes push, tag, merge, publish, deploy and destroy commands wait for the owner, or for the CEO policy in Independent CEO Mode, and always guards hard boundaries."
---

# Approval gate

The lifecycle says that nothing is pushed, tagged, merged, published, deployed or destroyed without the owner. The approval gate is the part that enforces it: a Claude Code hook that looks at every shell command before it runs.

## What it does

What the gate does depends on the [CEO Mode](ceo-mode.md). With no policy file the mode is Supervised, and the gate behaves exactly as before 2.0.0 for these commands.

| Who runs the command | Supervised | Independent |
|---|---|---|
| The main session (the CEO) | Claude Code shows the permission prompt with the gate's reason, even if the command is on your allow list. You approve or refuse | If the policy authorizes the operation (for example a push to a branch that is not protected, or a deployment to a named authorized environment), the gate steps aside and your own permission rules decide. Otherwise the permission prompt |
| A department lead (subagent) | Denied | Steps aside within the lead's delegation (`sre-engineer` deploys, `release-manager` releases); otherwise denied |
| Any other subagent or teammate | Denied. The worker is told to report back, so the request reaches you through the main session | Denied |
| A non-interactive run (`claude -p`), `bypassPermissions` or `dontAsk` | Denied: there is nobody to ask | Denied, unless authorized as above |

Hard boundaries (destroying data or infrastructure, credentials, access, security controls, spending, force-push, and changes to the CEO policy, the gate or `settings.json`) need the owner in both modes, except data deletion, infrastructure destruction and force pushes to non-protected branches when the owner hands them to the CEO in their own policy file ([CEO Mode](ceo-mode.md#handing-more-to-the-ceo)). Showing credentials (`kubectl get secret -o yaml`, `gh auth token`, `cat .env`) is denied by default. The gate never returns `allow`: Claude Code's deny and ask rules always still apply.

Commands it gates:

| Category | Examples |
|---|---|
| Git and GitHub | `git push`, `git tag <name>`, `gh pr merge`, `gh release create`, `gh repo delete` |
| Publishing | `npm publish`, `cargo publish`, `twine upload`, `docker push` |
| Kubernetes and GitOps | `helm install`, `helm upgrade`, `kubectl apply`, `kubectl delete`, `kubectl drain`, `argocd app sync` |
| Infrastructure | `terraform apply`, `terraform destroy`, `pulumi up`, `ansible-playbook` without `--check` |
| Hosting | `vercel --prod`, `wrangler deploy` |

Reading is never gated: `git status`, `git tag -l`, `kubectl get`, `helm template`, `terraform plan`, `gh pr view`. The hard-boundary commands are listed in [CEO Mode](ceo-mode.md#hard-boundaries).

Each decision is appended to `~/.claude/lazy-carl/audit.jsonl` (time, session, caller, mode, category, decision, reason, the command with likely secrets redacted, and its SHA-256). With the `PostToolUse` part of the wiring, commands that then ran are recorded as `executed`.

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

The block above is the minimum. The full 2.0.0 wiring in `examples/hooks-settings.json` also matches `Edit|Write|MultiEdit|NotebookEdit`, which protects the policy files, settings and hooks from file edits, and adds the `PostToolUse` audit entry. Use the full block; the installer tells you when your settings still have the older one.

Check it with `/hooks` in a session. On Windows the hook command runs in Git Bash, which Claude Code uses when it is installed.

## Options

| Environment variable | Effect |
|---|---|
| `LAZY_CARL_GATE=deny` | The main session is denied too. You run those commands yourself |
| `LAZY_CARL_GATE=off` | The gate does nothing, hard boundaries included |
| CEO policy file | Mode, autonomy, environments, protected branches, boundaries: see [CEO Mode](ceo-mode.md#policy) |

Set it in the `env` of a project's `.claude/settings.local.json` to change one project only.

## Limits

- It matches command text. A command hidden inside a script (`./deploy.sh`), or a tool that is not on the list, is not seen. It is a seat belt for the common cases, not a sandbox: keep credentials for production out of reach, and use branch protection and cluster access control.
- It gates shell commands only, not MCP tools or API calls made from code.
- If the script cannot run (Python missing), Claude Code reports a hook error and the command proceeds under your normal permission settings.
- In `bypassPermissions` and `dontAsk` modes the gate turns its `ask` into `deny`, because nobody can answer a prompt there.
- If the decision logic itself fails, the gate asks (main session) or denies (worker) for anything that looks gated. Unreadable hook input is still a non-blocking hook error, as before.
