---
name: big-picture
description: Give the user a top-down, ADHD-friendly rundown of where a project stands - the headline first, then the map, where we are on it, the one biggest risk and the one next step, in under ~20 short lines. Use when they say "big picture", "rundown", "zoom out", "how are we doing", "where do we stand", "assess", "catch me up", "tldr" or "ADHD", in any project. Not for a resume checklist (a project's own where-are-we skill does that) or a decision (use the question tool).
---

# Big picture rundown (top down, built for ADHD)

The rundown-shaped companion to `i-have-adhd` (ayghri/i-have-adhd, MIT, the i-have-adhd plugin):
if it is installed, that skill sets how every reply reads; this one sets the shape of a whole-project rundown. Where they differ, a rundown
leads with the verdict (their rule 5: the task wins, the shape stays) and still ends on one doable action.

The reader reads in short bursts, often on a phone. A rundown works when they can stop reading after any
line and still have the most important thing. So: **widest view first, detail only on request, same shape every time.**

## Gather (quick, read-only, no long runs)
1. The project's state doc: whatever its `CLAUDE.md`/`AGENTS.md` points at (`PLAN.md`, `STATE.md`, `FRAMEWORK.md`,
   `ROADMAP.md`). Read the status line, the phases/goals and "next". Don't read the whole repo.
2. `git log --oneline -15` and `git status -sb` for what actually moved; `gh pr list` for anything waiting on them.
3. What this session did, if anything.
Never run test suites, sims or builds for a rundown. Never guess: if a doc is stale, say "stale since <date>".

## The shape (always this order, always these headings)

```
**Headline:** <one sentence: the verdict. Good / on track / stuck, and why in a few words>

**The goal:** <one line: what the whole thing is for>

**The map** (the 3-6 big parts, one line each)
- ✅ <part>: done (<one fact>)
- 🔨 <part>: moving (<where>)
- ⏸️ <part>: waiting on <what / whom>
- ⬜ <part>: not started

**You are here:** <one line: which part, which step>

**Biggest risk:** <one thing, one line, and why it matters>

**Wins since last time:** <1-3 concrete things that now work, if any>

**Next step:** <one concrete action, who does it, and a time estimate in real units>
```

Then stop, with at most one line offering detail ("Want the detail on X?"). No sign-off paragraph.

## Rules
- **The headline carries the answer.** If they read only line 1, they know how it's going.
- **One idea per line.** No paragraphs. Lines under ~15 words where possible. No nested bullets.
- **Top down, never bottom up.** Parts before pieces, phases before tasks. Don't list everything that happened: group it
  under the part it moved.
- **Max 5 items** in the map or any list; group the rest and keep them for when they ask (i-have-adhd rule 9).
- **Wins visible:** name what now works in concrete terms, not "progress was made" (rule 7).
- **Time in real units:** "~2 h", "a weekend", not "some work" (rule 6).
- **One risk, one next step.** Pick. A list of five risks reads as noise; the others are there if they ask.
- **Status words, not adjectives.** Done / moving / waiting / not started / stuck. Status chips (✅ 🔨 ⏸️ ⬜ ⚠️) are
  anchors for the eye; use only these.
- **Bold the one word that matters** in a line, not whole sentences.
- **Plain words.** A term the user wouldn't use gets a three-word gloss or gets replaced.
- **Big choices surface as choices**, never buried in a line. If a
  rundown uncovers a decision only the user can make, end with it through the question tool, not as text.
- **Honest.** "No users yet" and "stuck since Tuesday" go in plainly. Separate done from claimed, and tested from not.
- **Same shape every time**, so they know where to look. Under ~20 lines total.
- For praise or excitement from the user, match it in one short line at most, then the rundown.

## Pre-send check
If they read only the first and last lines, do they know how it's going and what to do next? Delete any opening that
announces, any closing pleasantry, any "by the way". Then send.

## Drill-down
If they ask about one part, use the same shape one level down (that part's headline, its pieces, where we are, its risk,
its next step). Never more than one level per reply.
