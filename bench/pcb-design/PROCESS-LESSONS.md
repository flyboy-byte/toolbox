# What the pulse-board development process showed (2026-12-10, from what is recorded)

Sources read: fencecraft `docs/decisions.md` (#129, #120), `hardware/stimulus/LESSONS.md`, the review framework and its PR thread, the
review prompts, the reassessment. **Not recorded anywhere I could read:** the individual prompt corrections made in the owner's local
sessions (for example "more engineering, not just more reasoning"). Decision #129 has "Why: not recorded". Those need the owner or
his local session; the intake step above now logs them going forward.

## The three-stage idea (#129: 1 design, 2 audits + engineering + math, 3 ready to order; any stage can send work back)
- Worked: stage 2 caught real problems before money (weak points E13, F-B7, shunt, clamp, driver). Letting a later stage send work back is right.
- Weak: exit conditions were proposed by the agent, not tested. A verdict was attached to a board, not to a version: rounds 3-4 said ORDER
  for copper sha 5f5ad726 while six copper commits followed. **Fix: every stage result is stamped with the exact commit and expires on any copper/value change.**
- Weak: stage 2 reviewers were mostly the same kind of agent that designed it. Independent models and a multimeter-level bring-up are stronger.

## "Engineering" versus "reasoning"
From LESSONS, every costly defect was a *reasoned-but-not-computed* claim: a sim fed an ideal source, a diode checked for voltage only,
"DRC clean" with a rule that could not fire, a verdict with no version. Working definition that fits all of them:
- **Reasoning** = a prose argument that something is fine.
- **Engineering** = a number from the real circuit or a test that was shown able to fail: compute it, simulate the real stage and load,
  tabulate each part's stress in each state, break a copy and see the check fire, tag the evidence (DOC / sim / phys / INF / RECALLED).
The bench cases show models already do some of this when the case invites it (D02/D03/D07 caught by both arms) and still miss the
quantitative step (D05: nobody computed the loaded pump output). So the useful skill content is the *quantitative checklist*, not more exhortation.

## Candidate separate skills (for the owner's local session to decide)
1. **engineering-evidence**: the evidence tags, "prove every check by breaking something", "model the real stage", per-part stress budget. Not PCB-only (firmware and sim use it too).
2. **circuit-review (pre-layout, fresh context)**: the stage the reviews showed was missing; hands a fresh agent the schematic and requirements only.
3. **skill-bench / improve-a-skill**: this pipeline, usable for any skill.
4. **review-handoff**: paste-ready prompts for independent reviewers (Codex, ChatGPT), as already used in `review/PROMPT-v1.md`.
5. **correction-log**: record each owner correction (did / said / wanted) so repeated redirects become rules.
