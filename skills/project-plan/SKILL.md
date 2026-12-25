---
name: project-plan
description: Turn an idea, a messy plan or a half-built project into one short status page that says what it is, what's done, what's next and what would prove it works. Handles software, hardware, research, open-source contribution, and business or side-income ideas (is anyone going to pay, what to check first). Use when the user says "plan this out", "scaffold this", "what should I do with this idea", "is this a viable business", "vet this idea", "turn this into phases", "this project is a mess", "organize this project" or "where is this project at", or hands over a note, link or PDF and asks what could be done with it.
---

# Project plan

One page, not a packet. The plan is there so the owner always knows where the project stands and what happens next. When writing the plan
starts to feel like the project, stop and do the next step instead.

## Do this
1. **Read what exists**, all of it: the note, the code, the git history, old plans. For a bare idea, ask at most one question, the one
   whose answer changes everything. Reason out the rest and say what you assumed.
2. **Think it through as an engineer.** What has to be true for this to work? Which of those is least certain, and what is the cheapest
   way to find out? That is usually the next step.
3. **Write one page:** `docs/STATUS.md` in a repo that has `docs/`, otherwise `PLAN.md`. If the project already has a status page, rework
   that one. Old plans move to `docs/archive/`; nothing is deleted.
4. **Start on the next step** if it can be undone and is clearly wanted. Otherwise say what it is in one line.

## The page
```markdown
# <Name>
As of <date>. <One sentence: what it is and who it's for.>

**Next:** <one concrete action, and who does it>

| | <Track> | <Track> |
|---|---|---|
| **Done** | what works now | |
| **Waiting on** | whom or what | |
| **Goal** | something you can count: 2 of 5 | |

## What has to be true
- <claim>: known (<how>) / guess (<cheapest way to find out>)

## Not doing
- <what this is deliberately not>
```

- One track is fine; three is plenty. With a single one, plain lines beat a table.
- A track moves on when something happened outside the documents: it ran, someone used it, someone paid, a maintainer answered.
- Mark guesses as guesses. Never invent users, prices or market sizes.
- Add a page per track only when the detail no longer fits. Put a pointer to the page in the project's `AGENTS.md` or `README.md`.
- To look at it in the browser, use the `local-artifact` skill: this table becomes cards with progress bars.

## If it might be a business
Work out these five, in this order, and stop at the first that fails:
1. **Who pays, and what do they do about the problem today?** If nobody can be named, finding one is the next step.
2. **Will they pay enough?** Ask or pre-sell before building. A real "yes, here's money" beats any estimate.
3. **What does it cost to deliver**, in money and in hours of the owner's time each month?
4. **What kills it?** Law, licences, a platform's rules, one big competitor. Real legal questions go to a person who knows.
5. **Smallest version someone would pay for**, and how soon.

If the project was never meant to earn money, leave all of this out.

## Facts you can't know from here
Prices, laws, platform rules, licence terms, what a library does today: look them up and keep the source next to the claim. For something big,
write a ready-to-paste question for a deep-research tool: the project in two sentences, the one question, what a useful answer contains, and
"give sources". Things only the real world can answer (does it run on the device, does anyone want it) are steps, not research.

## When a project has grown a heap of files
Say what each is for in a line, keep the one that tells the truth, move its duplicates to `docs/archive/`, and fix the links. Keep the few
limits that protect something that can't be undone. Don't answer the mess with a new system.
