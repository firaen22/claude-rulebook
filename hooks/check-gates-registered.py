#!/usr/bin/env python3
"""Warn when a rulebook gate is missing from ~/.claude/settings.json.

Why: all gates vanished from settings.json between 2026-10-05 and 2026-11-15 and
nothing noticed until 2026-12-29. Register this from a DIFFERENT settings file (a
project's .claude/settings.local.json, SessionStart), or it vanishes with them.

Silent when all gates are registered. Otherwise prints one warning on stdout, which
SessionStart adds to the session. Always exits 0; --strict exits 1 on a warning.
Checks registration only, not that a gate works: run hooks/test-gate-*.sh for that.
"""
import json
import os
import shlex
import sys

GATES = ("gate-before-commit.sh", "gate-credential-destruction.py", "gate-opencode-stdin.py")


def problems(path):
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        if data.get("disableAllHooks"):
            return ["disableAllHooks is on"]
        words = []
        for group in data.get("hooks", {}).get("PreToolUse", []):
            if group.get("matcher", "") in ("", "*", "Bash"):
                for hook in group.get("hooks", []):
                    words += shlex.split(hook.get("command", ""))
    except (OSError, ValueError, AttributeError, TypeError) as exc:
        return ["cannot read the hook settings (%s)" % type(exc).__name__]
    out = []
    for gate in GATES:
        paths = [os.path.expanduser(w) for w in words if os.path.basename(w) == gate]
        if not paths:
            out.append("%s is not registered" % gate)
        elif not any(os.path.isfile(p) for p in paths):
            out.append("%s is registered but the file is missing" % gate)
    return out


def main():
    args = [a for a in sys.argv[1:] if a != "--strict"]
    path = args[0] if args else os.path.expanduser("~/.claude/settings.json")
    found = problems(path)
    if found:
        print("WARNING: safety gates are off in %s: %s. Tell the user; "
              "~/.claude/settings.example.json has the registration." % (path, "; ".join(found)))
    return 1 if found and "--strict" in sys.argv[1:] else 0


if __name__ == "__main__":
    sys.exit(main())
