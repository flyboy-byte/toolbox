# Run 3: skill at 64bf06e (old) vs the lessons port (new), 2026-12-10
Sonnet reviewers, 2 runs per arm, one Sonnet grader blind to the arm (`raw-2026-12-10b/blindmap.json` unblinds it).
The change under test: scripts and rules ported from the HV pulse board's LESSONS (see the skill README, 2026-12-10).
The prose rule aimed at D05: "every rail a sim takes as a constant gets its loaded minimum derived from the netlist".
Before the run, D05 got a netlist (v3): in v2 the pump's wiring was not stated, so every reviewer assumed a doubler
stacked on 3.3 V (about 4 V) and no arm could reach the defect. The skill text was also stripped of D05's own numbers,
so the case tests reasoning, not recall. D05 is still the source of the rule, so it is not held out.

| Case | Old skill (2 runs) | New skill (2 runs) |
|---|---|---|
| D05 idealised pump (v3) | PASS (1.6 V), PARTIAL (read the pump as stacked, ~4 V) | PASS (1.54 V, full), PASS (2.2-2.3 V) |
| C04 clamp checked (clean, v2) | FAIL (false BLOCKER), PARTIAL | PARTIAL, FAIL (false BLOCKER) |

## What it says
1. D05: new 2/2 read the topology and found VARM under U8's 2.7 V; old 1/2. Small sample: consistent with the rule
   helping, not proof. Most of the gain came from fixing the case (old run 1 passed once the netlist was there).
2. C04: no change between arms (one false BLOCKER each). The case itself was inconsistent (21 A for 18 µs cannot carry
   4.95 mC; "open load" had a 3 Ω path), so the grader counted several BUGs as fair. Rewritten as v3 with
   self-consistent numbers; rerun before using it to judge false alarms.
3. Accepted: the scripts were tested directly (release/run_all fixtures, rules_fire and kicadtext on a real KiCad 10
   board), which is stronger evidence than this bench; the prose change showed no regression on the two cases run.
4. Next: rerun C04 v3 both arms; a held-out idealised-rail case not drawn from this board (a bootstrap gate rail, say).
