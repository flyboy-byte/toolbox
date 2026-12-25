#!/usr/bin/env python3
"""Points the agent at the local page tool. For UserPromptSubmit, and PreToolUse on artifact tools. Never blocks."""
import json, pathlib, re, sys

WORDS = (
    r"\b(artifacts?|dashboards?|slide ?shows?|slides|web ?page|html|visuali[sz]e|visuals?|infographic|mock-?ups?|status page|one.?pager"
    r"|side by side|show me|lay(ing)? (it |this |them )?out|see (it|this|them|everything) (all )?(on|in|at)|roadmap|directions and options|options to (pick|choose)"
    r"|local (page|site|server|artifact)|open (it )?in (the|my) browser)\b")
try:
    call = json.load(sys.stdin)
    tool = pathlib.Path(__file__).resolve().parent.parent / "scripts" / "page.py"
    say = f"[local pages] The owner prefers local pages to hosted artifacts. If this calls for a page, use the local-artifact skill: python3 {tool} FILE.md|FILE.html, or --ask DECK.json for several decisions. Publish an artifact only if they ask for a hosted one or a link."
    if call.get("hook_event_name") == "PreToolUse":
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": say}}))
    elif re.search(WORDS, str(call.get("prompt", "")), re.I):
        print(say)
except Exception:
    pass
