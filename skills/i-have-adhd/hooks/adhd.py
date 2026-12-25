#!/usr/bin/env python3
"""Keeps ADHD mode on. For SessionStart and UserPromptSubmit, in Claude Code and Codex.

Session start, resume, clear and compaction: the whole ruleset. Every message: a one-line reminder, because rules read
once at the start fade in a long session. "stop adhd mode" or "normal mode" turns it off for that session, "adhd mode"
turns it back on. Deleting ~/.claude/.i-have-adhd-always turns it off for good. Never blocks: any failure prints nothing.
"""
import json, os, pathlib, re, sys

try:
    call = json.load(sys.stdin)
    home = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude")
    if not (home / ".i-have-adhd-always").exists():
        sys.exit(0)
    session = re.sub(r"[^\w-]", "", str(call.get("session_id", "")))[:80] or "none"
    cache = pathlib.Path(os.environ.get("XDG_CACHE_HOME") or pathlib.Path.home() / ".cache") / "adhd-mode"
    off = cache / session
    prompt = str(call.get("prompt", "")).strip()

    if call.get("hook_event_name") == "SessionStart":
        if not off.exists():
            skill = pathlib.Path(__file__).resolve().parent.parent / "SKILL.md"
            rules = re.sub(r"\A---\n.*?\n---\n", "", skill.read_text(encoding="utf-8"), flags=re.S)
            print('ADHD MODE ACTIVE (always on; "stop adhd mode" turns it off for this session).\n\n' + rules.strip())
    elif re.fullmatch(r"(please )?(stop adhd( mode)?|normal mode)[.!]?", prompt, re.I):
        cache.mkdir(parents=True, exist_ok=True)
        off.touch()
        print("ADHD mode is now off for this session. Confirm in one line, then write in your default style.")
    else:
        if off.exists() and re.search(r"\badhd\b", prompt, re.I):
            off.unlink()
        if not off.exists():
            line = "[adhd mode] Answer or next action first. Short, plain words, at most 5 list items, one question at most. Say where things stand. No preamble, recap or closer."
            if re.search(r"too (long|much|complicated)|hard to read|over.?complicat|wall of text|confus|lost|tl;?dr|shorter|simpler|\badhd\b", prompt, re.I):
                line += " They are telling you it is too much: cut this reply to half of what you planned."
            print(line)
except Exception:
    pass
