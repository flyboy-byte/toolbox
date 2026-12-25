#!/usr/bin/env python3
"""Install skills from this folder for every agent on this computer: install.py NAME...

Links the skill into ~/.claude/skills (Claude Code) and ~/.agents/skills (Codex, Gemini), so an edit here is live everywhere,
and adds the hooks the skill lists in hooks/hooks.json. Running it again changes nothing. Something else already in the way
is left alone and named. Settings files are copied to *.bak before a change. Codex asks once before it runs a new hook.
"""
import json, pathlib, shlex, shutil, sys

HERE, HOME = pathlib.Path(__file__).resolve().parent, pathlib.Path.home()
SETTINGS = {"claude": HOME / ".claude/settings.json", "codex": HOME / ".codex/hooks.json"}


def link(skill, folder):
    target = folder / skill.name
    if target.is_symlink() and target.resolve() == skill:
        return
    if target.exists() or target.is_symlink():
        print(f"left alone, already there: {target}")
        return
    folder.mkdir(parents=True, exist_ok=True)
    target.symlink_to(skill)
    print(f"linked {target}")


def add_hooks(skill, agent, wanted):
    path = SETTINGS[agent]
    if not path.parent.is_dir():
        return
    conf = json.loads(path.read_text()) if path.exists() else {}
    before = json.dumps(conf)
    for event, hook in wanted.items():
        command = f"python3 {shlex.quote(str(skill / hook['command']))}"
        groups = conf.setdefault("hooks", {}).setdefault(event, [])
        if any(h.get("command") == command for g in groups for h in g.get("hooks", [])):
            continue
        group = {"hooks": [{"type": "command", "command": command, "timeout": 10}]}
        if "matcher" in hook:
            group["matcher"] = hook["matcher"]
        groups.append(group)
        print(f"{agent}: added a {event} hook")
    if json.dumps(conf) != before:
        if path.exists():
            shutil.copy2(path, path.with_name(path.name + ".bak"))
        path.write_text(json.dumps(conf, indent=2) + "\n")


names = sys.argv[1:]
if not names or not all((HERE / n / "SKILL.md").is_file() for n in names):
    sys.exit(__doc__)
for name in names:
    skill = HERE / name
    link(skill, HOME / ".claude/skills")
    link(skill, HOME / ".agents/skills")
    hooks = skill / "hooks/hooks.json"
    for agent, wanted in (json.loads(hooks.read_text()) if hooks.exists() else {}).items():
        add_hooks(skill, agent, wanted)
