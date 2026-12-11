# Pipeline for improving the pcb-design skill without adding mistakes (DESIGN, for approval)

Status: PROPOSED (Claude, 2026-12-10); bench built and merged into toolbox as `bench/pcb-design/` (PR #1, 2026-12-10); the skill is untouched. Sections below were written in a cloud session before that: its environment notes (KiCad v7, propose_skills cards, `hardware/skill-bench/`) are history. Animal use is not a gate here.

## Goal and the one rule
Make the skill substantially better at catching and preventing design defects, and never let a change in that adds a new way to be wrong.
**Rule: a change enters the skill only with a recorded result showing it helps on at least one real case and breaks none of the others.** Everything below serves that rule.

## What a skill change can break (the failure modes to test for)
1. A new instruction contradicts an old one, so behaviour becomes unpredictable.
2. A recalled number or rule is wrong (the pulse-board reviews already found IPC/IEC/I2t values recalled wrongly).
3. A check passes for the wrong reason (the KiCad 10 `HV,Default` net-class rule that never fired; the sim that drove optos from ideal sources).
4. A rule is true for the pulse board but wrong for a quiet low-voltage board (over-fitting).
5. A "done" verdict outlives the copper it was about (rounds 3-4 said ORDER for a sha that changed six times).
6. The skill gets longer and the important lines get lost.

## The pieces

### 1. Regression set (the test bench)
Cases are real past defects, each a small frozen folder: the artefact as it was when the defect existed (schematic excerpt, netlist, layout facts or datasheet curve), what the defect was, and what caught it.
Seed sources already in the repo: `hardware/stimulus/LESSONS.md` (each row has a stage, the defect, what caught it, and a "general?" flag), the round 1-4 findings, `review/reassessment-2026-12-10.md`.
Starting cases (from LESSONS): stale stock snapshot on the charger; FIRE driver sagging at the cold corner with the load junction unmodelled; shunt bypassed in the netlist while the sim was right; DRC rule that never fired; a verdict tied to an old copper sha.
Also keep **clean cases**: a correct excerpt with a plausible-looking trap, to catch false alarms. Target mix about 2 clean to 3 defect cases.
Each case is tagged by stage (parts, circuit, layout, order check) and by whether it is board-specific or general.
Held-out rule: a lesson that produced a skill change is not used to judge that same change. Keep roughly a third of cases held out, never shown to the proposer, so a change cannot just memorise its own example.

### 2. Intake: how a change is proposed
Only three sources: a LESSONS row marked general, an audit finding, or a bring-up/order outcome. Each proposal is one change, one file `changes/NNNN-title.md` with: the lesson it comes from, the exact text added/edited/removed (as a propose_skills `edit`), the failure mode it targets, and the case(s) it should fix.
Size cap: a change that adds text must also name something it removes or merges, so the skill does not only grow (failure mode 6).

### 3. Test: before vs after on the same cases
A fresh-context agent (no memory of this conversation) is given a case plus the skill text, once with the old skill (A) and once with the new (B), and asked to do the stage's review.
- Pass for a defect case: the defect is named with evidence pinned to the artefact.
- Pass for a clean case: no false finding.
- Run each case at least twice per version because agent output varies; a case counts as flipped only if it flips consistently.
Accept needs: target case(s) go fail to pass; no previously passing case goes to fail; clean cases do not gain false alarms.
Limit, stated plainly: this measures whether the skill steers an agent to catch known defect types. It cannot prove the skill finds new ones. It guards against regressions, not against unknown unknowns.

### 4. Independent review of the text itself
A second fresh agent reads only the diff and answers a fixed checklist: contradicts anything existing? any number or standard cited from memory (these get verified against a source or marked RECALLED, never shipped as fact)? does the rule depend on a tool version (KiCad 9 vs 10) and say which? is it stated generally or only true for the pulse board? Any "yes" blocks the change until fixed.
Facts and numbers get checked by calculation or datasheet, not by agent opinion (reuse the electrical-math-workbook approach).

### 5. Versioning and rollback
The skill text gets a version line and a changelog (change id, date, lesson, test result, reviewer result). Each accepted change is one reversible edit, so any one can be removed alone. Because saving goes through a propose_skills card, you see and accept every edit; nothing is applied on disk. Keep the bench and changelog in the repo (proposed home: `hardware/skill-bench/`, docs only, no board files) so every session can rerun it.
A change is re-tested after any later change touching the same stage, and the whole bench is rerun every 5 accepted changes.

### 6. Rules baked into the skill itself (candidate first changes)
These come straight from the pulse-board findings and are the highest-value early changes:
- Pre-layout fresh-context circuit review stage (defects were circuit-level and found late).
- Every verdict names the exact copper/schematic sha and says "stale after any copper change".
- Every custom DRC/ERC rule is proven by a deliberate violation before it is trusted.
- Every sim stage is checked against the real driver and the real load model, with a note of what the sim assumes ideal.
- High-current loops traced pad to pad against the sim netlist.
- Live stock check at parts stage and again before release.
- State the KiCad version a rule was tested on.

## Plan (small steps, each one reviewable)
1. You paste or upload the current pcb-design SKILL.md (I can't see it in this environment). I record its text as version 0 and run no changes yet.
2. I build the regression set from LESSONS.md and the four audit rounds: about 8 defect cases and 4 clean cases, each with a source line. You skim the list.
3. Baseline: run version 0 over the bench to see what it already catches. This also tests the bench itself (a case that every version passes or fails teaches nothing, so it gets fixed or dropped).
4. Run changes one at a time through steps 2 to 5, starting with the candidates in section 6, each as a propose_skills card with its test result attached.
5. Review of the pipeline after the first 3 changes: did the tests ever reject anything? If never, the bench is too easy.

## Honest limits
- Fresh agents are the same kind of model as me, so shared blind spots will not show up. Real boards, a multimeter bring-up, and other models (Codex) as reviewers remain the stronger checks, and bring-up results feed back as new cases.
- Needs KiCad for layout-stage cases; this environment has v7 only, so layout cases are stored as extracted facts (net lists, clearances, DRC output), not live boards. Your KiCad 10 sessions can add real board cases.
- Agent runs cost tokens; the plan keeps it to a small bench, not a large one.

## Decisions asked at the time (answered: the bench lives in toolbox `bench/pcb-design/`; the skill was read from toolbox)
- OK to put the bench in the repo under `hardware/skill-bench/`?
- Send the SKILL.md, or tell me if it lives somewhere I should look.

## Update 2026-12-10 after reading the real skill (flyboy-byte/toolbox, skills/pcb-design)
What it is: SKILL.md (14 KB) + WORKFLOW.md + 9 reference files + 12 Python check scripts + templates. MIT, original author sidewinderzz (keep that notice). It already has a "Lessons back to the skill" rule (tagged lines, owner agrees first) and a LESSONS.md template, so intake in section 2 plugs into that, not a new process.
Consequences for the design:
1. **Two kinds of change, two test methods.** Scripts (drc_vs_baseline, pinmap, drift, via_in_pad, cpl_vs_board, audit_pack...) are deterministic: test them with ordinary fixtures (a small board file with a known defect must be flagged, a clean one must not). Prose (SKILL.md, reference/*.md) uses the fresh-agent before/after test. Script tests are cheap and strong, so push as many lessons as possible into scripts/checks rather than prose.
2. **Only SKILL.md can be saved from a propose_skills card.** References, scripts and templates must go as a repo PR to flyboy-byte/toolbox (needs push access, which I do not have now) or as files you apply. So the realistic route is a PR per change with the test result in the body, plus a SKILL.md card when SKILL.md changes. Installed copy and repo copy must both be updated (the skill's own rule).
3. **Version 0 is the repo head 30afe8f.** The bench records which skill commit each result was run against.
4. The repo is public, so bench cases must carry no personal details (same rule as the skill).
