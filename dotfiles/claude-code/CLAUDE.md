# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

User-level memory for Logan's machine — it loads in **every** session on this host. It describes
conventions that already exist across `~/projects/`, so a fresh session can orient without being
re-told. It is a reading guide, not a mandate: follow the project's lead, and don't manufacture this
scaffolding in a project that hasn't asked for it.

## Environment

- Arch Linux (zen kernel), zsh. Everything lives under `~/projects/`, which is a plain directory —
  not a repo. Each subdirectory is its own project, most with their own git repo and `CLAUDE.md`.
- Try not to add side folders to `~/projects/` for a project's extra files (a `<project>-recordings/`, test data,
  notes, exports). Those usually fit inside the project's own folder, kept out of git if need be; throwaway files go
  in the session scratchpad. A preference, not a hard rule.
- Sessions are often driven remotely from a phone (that's what `afk-host` is for), so work should
  stay legible in files rather than only in the transcript.
- Disk space, "what's eating my storage", home-folder cleanup or package bloat: first read `herdr-disk report` (fast parallel scan,
  JSON, includes what grew and a suggest-only cleanup plan; `herdr-disk -h`), then use the `pkgfilter`
  skill (`~/.claude/skills/pkgfilter`, script `scripts/agentpkgfilter.py`; source repo
  `flyboy-byte/toolbox`, folder `skills/pkgfilter/`). Don't ask where the script is, and never
  delete on Logan's behalf: suggest, he runs it.
- Circuit boards, PCBs, KiCad, schematics, Gerbers/BOM/CPL, ordering from JLCPCB, or a folder holding a board
  project: load the `pcb-design` skill (`~/.claude/skills/pcb-design`; source repo `flyboy-byte/toolbox`,
  folder `skills/pcb-design/`). In a folder with no `STATE.md` yet, run its "Scaffold the project first" steps; in a
  scaffolded one, read `STATE.md` first. KiCad 10.0.8 is installed (`kicad-cli`, 2026-12-02). Owner answers for it:
  `~/.config/pcb-design/owner.md`.

## Clock

A hook (`~/.claude/hooks/time-aware.sh`) puts a `[time] now ...` line into every message. Trust it over the date in the system
prompt or your own guess; never say "last night" or "today" without it. Write absolute dates. After a `LONG PAUSE` note, re-check
anything seen earlier (builds, git, the phone) before relying on it. The line is only refreshed when Logan sends a message, so
during long work run `date` before and after.

## This file is published

A public copy lives at `flyboy-byte/toolbox`, `dotfiles/claude-code/CLAUDE.md`. After editing
this file, refresh it with `dotfiles/claude-code/publish.sh` (it drops the private sections), then commit and push without
asking. The care is privacy: server, host, login or credential details go inside the `private:start` / `private:end`
markers, and if `publish.sh` refuses, mark the line private rather than forcing it through.


## How to work (Logan, 2026-12-25)

Projects here kept drowning in decisions, enforced files, assumptions and piles of tests. Don't rebuild that.

- **Engineer first.** Read the code, reason to the cause, make the change. A test confirms an answer; it isn't how you find one.
- **Decide.** Pick the sensible option, do it, mention it. Ask only for money, deleting, publishing somewhere new, overwriting Logan's
  edits, or a real fork in direction.
- **Spend effort where it matters.** Hours on a cosmetic bug nobody hits is wasted. If something stops paying off, drop it and say so.
- **Finish things.** Work ends shipped or dropped, not in another plan. Keep going through steps that can be undone.
- **Talk short and plain,** result first. Logan should always know where the project stands without reading a file.
- Don't answer a complaint about overhead with new rules, limits or trackers.

## Project files

- **One status page** (`docs/STATUS.md` or `PLAN.md`): what's done, what's next, what waits on whom, with an absolute date. For a project
  with several tracks: done, upstream's state, our contribution, goal, one column each.
- **`AGENTS.md`**: a few principles and only the limits that can't be undone. **`CLAUDE.md`**: commands and where things are.
- One home per fact; link instead of copying. Change a line in place, don't append a diary. Old material goes to `docs/archive/`.
- Projects that already have more than this (`moomoo` and others) keep their own system: follow what's there, but don't copy it elsewhere.
- When a long session ends or is compacted, update the status page and give Logan one short block to paste into a new session.

## Compact instructions

Keep: what a fix taught us (how the parts fit, `file:line`, what's fragile), decisions and why, what was tried and failed,
what's still unverified, and the next step. Drop: raw command output and file contents that can be reopened.

## Scope fences

Several projects state a premise that a well-meaning addition would violate. These are constraints,
not gaps — check the project's own docs before adding anything in these directions.

- Local-first / no-account / no-cloud by design: `disc-tracker`, `focusfence`, `foss-radar`, `budget`,
  `drag-tree`. `foss-radar/CLAUDE.md`: "Don't add auth, multi-user concepts, or cloud persistence
  unless explicitly asked" (its `cloud/` dir is a separate codebase, not a mode of the app).
- `trans` — **no database, ever** (`D-001`). User audio lives only in expiring session storage.
- `moomoo` — paper only, `TRD_ENV=SIMULATE`. Never add or enable a live-order path.
- `jesse-project` — "Do not turn this into a large framework, dashboard, cloud platform, or overbuilt
  IoT system unless explicitly asked."

## Workspace map

Checked 2026-12-02: the table is partial (newer projects are missing; `ls ~/projects` is the truth). Not checked out on this
laptop now: `afk-host`, `farmsync`, `fdroiddata`, `fdroidreview`, `jesse-project`, `makecom`, `parentclaude`, `playbat`,
`trans`. Their rows, and examples elsewhere in this file that point into them, are kept as history.

| Project | What it is | Stack |
| --- | --- | --- |
| `afk-host` | Remote desktop host for AFK (afkdev.app); this fork adds Linux/Wayland | Flutter/Dart |
| `budget` | Self-hosted cash-position & runway dashboard | Python |
| `clanman` | World of Tanks clan (limy4) activity tracking — *not a software project* | notes/data |
| `disc-tracker` | Local-first disc golf bag tracker | Node + Python |
| `drag-tree` | NHRA Pro Tree reaction timer, offline Android app | Expo / React Native |
| `farmsync` | Multi-tenant agricultural IoT SaaS backend, MQTT worker | Python |
| `fdroiddata` | Fork of upstream F-Droid metadata repo | YAML metadata |
| `fdroidreview` | Checkouts of apps under F-Droid review | mixed |
| `focusfence` | On-device-VPN website blocker; no root/account/server | Android (Gradle) |
| `foss-radar` | Local-first FOSS discovery dashboard; Node process + SQLite | Node |
| `jesse-project` | Webhook→ESP32 unlock control system — read its `AGENTS.md` first | — |
| `makecom` | Phase-gated evaluation of a Make.com automation practice | docs |
| `mini-golf` | Mini golf scorer — golf.flyboybyte.com | Node |
| `moomoo` | Strategy research & paper-only trading platform | Python |
| `parentclaude` | Empty scratch dir | — |
| `playbat` | Research notebook on Android developer verification (Google 2026) | docs |
| `portfolio` | Personal portfolio site for Logan Night (`flyboy-byte`) | Node |
| `wideband-work` | rusEFI wideband O2 controller fork + 0-5 V analog out; AI-designed example of the pcb-design workflow — github.com/flyboy-byte/wideband-work | KiCad/Python/C++ |
| `trans` | WAtranscribe — WhatsApp voice transcription PWA — transcribe.flyboybyte.com | Python/Flask |

Starting a session in `~/projects` itself gives you the workspace root, not a codebase — `cd` into a
project so its docs and git repo are in scope.
