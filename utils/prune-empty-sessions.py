#!/usr/bin/env python3
"""Delete Claude Code session files that contain no conversation.

Stricter than `grep -L '"role"'`: also refuses to delete a session that holds
file-history backups (Claude Code's undo data), and only ever looks at top-level
session files -- never the subagent transcripts nested under <session-id>/subagents/.

Usage:  prune-empty-sessions.py          # dry run, lists what it would delete
        prune-empty-sessions.py --delete # actually delete
"""
import glob, json, os, sys

root = os.path.expanduser("~/.claude/projects")
delete = "--delete" in sys.argv
doomed, kept_for_cause = [], []

for path in sorted(glob.glob(os.path.join(root, "*", "*.jsonl"))):
    has_message = has_backups = unparseable = False
    for line in open(path, errors="replace"):
        try:
            d = json.loads(line)
        except Exception:
            unparseable = True          # be conservative: never delete a file we can't read
            continue
        m = d.get("message")
        if isinstance(m, dict) and m.get("role"):
            has_message = True
            break
        if d.get("type") == "file-history-snapshot" and d.get("snapshot", {}).get("trackedFileBackups"):
            has_backups = True
    if has_message:
        continue
    rel = path.replace(root + "/", "")
    if has_backups or unparseable:
        kept_for_cause.append((rel, "file backups" if has_backups else "unreadable lines"))
    else:
        doomed.append(path)

for rel, why in kept_for_cause:
    print(f"KEEP (no messages, but has {why}): {rel}")
for path in doomed:
    rel = path.replace(root + "/", "")
    if delete:
        os.remove(path)
        print(f"deleted {rel}")
    else:
        print(f"would delete {rel}")

print(f"\n{len(doomed)} empty session(s){' deleted' if delete else ' would be deleted'}"
      f"; {len(kept_for_cause)} kept for cause.")
