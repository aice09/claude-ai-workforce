#!/usr/bin/env python3
"""lazy-carl approval gate: a Claude Code PreToolUse hook for shell commands.

A command that pushes, tags, merges, publishes, deploys or destroys is not run on the model's say-so:
the main session is sent to the permission prompt (the owner decides), and a subagent or teammate is denied.
Set LAZY_CARL_GATE=deny to deny in the main session too, or LAZY_CARL_GATE=off to switch the gate off.
"""
import json, os, re, sys

GATES = [  # (what it is, pattern). A false match only costs one extra prompt.
    ("pushes commits", r"\bgit\s+(?:-\S+\s+\S+\s+)*push\b"),
    ("creates or deletes a tag", r"\bgit\s+tag\s+(?:-[asfdm]\b|[A-Za-z0-9])"),
    ("merges a pull request", r"\bgh\s+pr\s+merge\b"),
    ("publishes or changes a release", r"\bgh\s+release\s+(?:create|delete|edit|upload)\b"),
    ("changes or deletes a repository", r"\bgh\s+repo\s+(?:delete|rename|edit|archive)\b"),
    ("publishes a package", r"\b(?:npm|pnpm|yarn|cargo)\s+publish\b|\btwine\s+upload\b|\bgem\s+push\b"),
    ("pushes a container image", r"\b(?:docker|podman)\s+(?:image\s+)?push\b|\bskopeo\s+copy\b"),
    ("changes a Helm release", r"\bhelm\s+(?:install|upgrade|uninstall|delete|rollback)\b"),
    ("changes a Kubernetes cluster", r"\bkubectl\b.*\s(?:apply|delete|drain|cordon|scale|patch|replace|edit|create)\b|\bkubectl\b.*\srollout\s+(?:restart|undo)\b"),
    ("changes an Argo CD application", r"\bargocd\s+app\s+(?:sync|delete|rollback|set|create)\b"),
    ("applies or destroys infrastructure", r"\b(?:terraform|tofu|terragrunt)\s+(?:apply|destroy)\b|\bpulumi\s+(?:up|destroy)\b"),
    ("runs an Ansible playbook", r"\bansible-playbook\b(?!.*--check)"),
    ("deploys", r"\b(?:vercel|wrangler|netlify|flyctl|fly)\s+(?:deploy|publish)\b|\bvercel\b.*--prod\b"),
]


def decide(event, mode=""):
    """Returns the hook output for one PreToolUse event, or None to leave the decision to Claude Code."""
    command = (event.get("tool_input") or {}).get("command") or ""
    if mode == "off" or not isinstance(command, str):
        return None
    for what, pattern in GATES:
        if re.search(pattern, command, re.S):
            worker = bool(event.get("agent_id"))
            decision = "deny" if worker or mode == "deny" else "ask"
            reason = ("lazy-carl approval gate: this command %s. " % what) + (
                "Workers do not do this; report back so the main session can ask the owner." if worker
                else "Blocked by LAZY_CARL_GATE=deny; the owner runs it." if decision == "deny"
                else "The owner approves it here.")
            return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                           "permissionDecisionReason": reason}}
    return None


if __name__ == "__main__":
    try:
        out = decide(json.load(sys.stdin), os.environ.get("LAZY_CARL_GATE", "").lower())
    except Exception as e:      # a broken gate must not stop every shell command; say so and step aside
        print("lazy-carl approval gate could not read the event: %s" % e, file=sys.stderr)
        sys.exit(1)
    if out:
        print(json.dumps(out))
