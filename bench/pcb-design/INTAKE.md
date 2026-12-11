# Intake: turning each finished board into skill improvements

Run this after every board's bring-up and after each order (the skill's "Lessons back to the skill" step, made repeatable).
Sources: the project's `LESSONS.md`, audit findings, and **owner corrections** (every time the owner had to redirect the agent).

1. **Collect.** One line per item: date, stage, what went wrong or nearly did, what caught it, who caught it (agent, DRC, review, bench).
   For an owner correction record three things: what the agent had done, what the owner said, what the owner wanted instead.
2. **Triage each item into one bucket:**
   - *Board-specific*: drop it (it stays in that project's LESSONS).
   - *Checkable by a script*: write the check plus a fixture (a small board or file with the defect must fail, a clean one must pass). Best outcome.
   - *A rule in prose*: continue to step 3.
   - *A way of working* (how to reason, split stages, prompt the agent): candidate skill rule, or a separate skill if it is not PCB-only.
3. **Write the case.** A defect case with the key fact buried in realistic material, and a clean twin that looks similar. No personal
   details. Mark source and `heldout` (about a third are never shown to whoever proposes the change).
4. **Run it with and without the skill** (2 runs each, separate grader). Decide:
   - Control fails, skill passes: the skill already helps; keep the case as a regression guard.
   - Both fail: this is where a change can help. Go to step 5.
   - Both pass: the model already catches it. Keep the case, add no rule (keeps the skill short).
5. **Draft one change**, run it through the cases (target flips, nothing else flips, clean cases stay clean), then the text review
   (contradictions, recalled numbers, tool-version claims, over-fitting to one board). A recalled number is verified or marked RECALLED.
6. **Record.** Result file in `results/`, changelog line in the skill, and the "Sent to skill" column of that board's LESSONS updated with the change id.
7. **Periodic.** Rerun the whole bench every 5 accepted changes, and whenever the model or KiCad major version changes.
