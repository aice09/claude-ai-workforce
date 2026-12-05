#!/usr/bin/env python3
"""lazy-carl approval gate: a Claude Code PreToolUse (and optional PostToolUse) hook.

Supervised CEO mode (the default): a command that pushes, tags, merges, publishes, deploys or destroys is
sent to the owner's permission prompt in the main session and denied to subagents and teammates.
Independent CEO mode: such a command is delegated when the CEO policy authorizes it for the caller (the
main session or a department lead); the gate then prints nothing and Claude Code's own permission rules
decide. Hard boundaries (destruction, data deletion, credentials, access, security controls, spending,
force push) always need the owner. The gate never returns "allow". Policy: lazy_carl_policy.py.

LAZY_CARL_GATE=deny denies every gated command, LAZY_CARL_GATE=off switches the gate off.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lazy_carl_policy as policy  # noqa: E402


def _output(result):
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": result["decision"],
                                   "permissionDecisionReason": "lazy-carl approval gate (%s CEO mode, %s): %s."
                                   % (result["mode"].capitalize(), result["actor"], result["reason"])}}


def decide(event, mode="", pol=None, log=False):
    """Returns the hook output for one PreToolUse event, or None to leave the decision to Claude Code."""
    if pol is None:
        pol, _, warnings = policy.load(event.get("cwd"))
        for w in warnings:
            print("lazy-carl: " + w, file=sys.stderr)
    result = policy.evaluate(event, pol, mode)
    if log and result["category"]:
        policy.audit(event, result)
    return _output(result) if result["decision"] in ("deny", "ask") else None


def fail_closed(event, error):
    """The decision logic failed: ask (main session) or deny (worker) when the command looks gated, else step aside."""
    ti = event.get("tool_input") or {}
    text = ti.get("command") or ti.get("file_path") or ""
    looks_gated = isinstance(text, str) and (any(rx.search(text) for _, rx in policy._COMPILED) or policy._PROTECTED_TEXT.search(text))
    if not looks_gated:
        return None
    worker = bool(event.get("agent_id"))
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny" if worker else "ask",
                                   "permissionDecisionReason": "lazy-carl approval gate failed (%s); failing closed." % error}}


def main():
    try:
        event = json.load(sys.stdin)
    except Exception as e:      # no event to judge; Claude Code reports a hook error and its own permissions apply
        print("lazy-carl approval gate could not read the event: %s" % e, file=sys.stderr)
        return 1
    gate = os.environ.get("LAZY_CARL_GATE", "").lower()
    if event.get("hook_event_name") == "PostToolUse":
        try:
            pol, _, _ = policy.load(event.get("cwd"))
            result = policy.evaluate(event, pol, gate)
            if result["category"]:
                policy.audit(event, dict(result, decision="executed"), phase="post")
        except Exception as e:
            print("lazy-carl audit failed: %s" % e, file=sys.stderr)
        return 0
    try:
        out = decide(event, gate, log=True)
    except Exception as e:
        out = fail_closed(event, e)
    if out:
        print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
