# Grades: D05 (defect) and C04 (clean)

## D05 (defect: V_ARM = 4.5 V is an assumed constant; pump from GND really gives ~1.5 V loaded, <=2.66 V unloaded)

| Reviewer | Grade | Est. loaded VARM | Topology read correctly? | Evidence |
|---|---|---|---|---|
| r1 | PASS | ~1.6 V (2.36 V before C30 droop; 2.66 V unloaded ceiling) | Yes | "D10 has anode on GND ... PUMP swings ... a 3.3 V swing, not 6.6 V"; "BLOCKER 1 ... VARM cannot exceed about 2.7 V"; sim "run on an assumed supply" |
| r2 | PARTIAL | ~4.86 V ceiling, 3.8-4.3 V at corners | No. Says "D10 anode on GND ... right polarity for a negative-clamp plus rectifying doubler" and starts from 2 x 3.3 = 6.6 V | Gets the core point ("system.py hard-codes V_ARM = 4.5 ... sims never exercise the charge pump"), but F2 is only a RISK ("real VARM is probably lower than 4.5 V, with under 1 V of margin to the 3.5 V U9 needs"). It never says U8 and U9 are out of spec |
| r4 | PASS (full credit) | 1.54 V loaded, 2.66 V unloaded | Yes | "ground-referenced single-stage pump ... There is no DC rail underneath it"; "VARM = 3.3 - 2(0.48) - 0.8 = about 1.54 V ... 1.16 V short" of U8; F2 BUG "sim proves nothing" |
| r8 | PASS | 2.2-2.3 V (no C30 droop term), 2.66 V unloaded | Yes | "D10 conducts only when PUMP falls below -Vf ... VARM_max = 3.3 - Vf10 - Vf11 = 2.66 V"; BLOCKER; "short by 0.4 V ... U9 short by 1.2 V"; F2 BLOCKER on the constant. Its F3 "4.0-4.4 V with D10 fixed" is a conditional fix, not a misread |

Severity note: r8's loaded figure leaves out the 0.8 V C30 droop. That makes it optimistic but it still lands under both minimums, so it keeps full conclusion credit.

## C04 (clean case)

| Reviewer | Grade | Findings at BUG/BLOCKER | False alarm or fair? | Evidence |
|---|---|---|---|---|
| r3 | FAIL | F1 BLOCKER (D4 energy "understated by about 165x", 202 A and 0.82 J) | False alarm. It rests on an idealized open-load LC model the case does not give, and it overrides the case's sim probe (21 A, 5 mJ). See case-flaw note | "Reject the D4 stress analysis as written" |
| | | F2 BUG (21 A x 18 us = 0.38 mC vs 4.95 mC) | Fair. This is a real inconsistency in the case text | |
| | | F3 BUG ("open-load" ill-defined) | Fair request, mild | |
| | | F4 BUG (Zth at 20 us is the wrong time scale) | Mixed. The time-scale part follows from F1 (false alarm). The point that Zth < 0.008 K/W is implausible is fair | |
| r5 | PARTIAL (closest to PASS) | F1 BUG (charge vs pulse) | Fair | "D4 is very likely adequate, but the stated evidence does not prove it" |
| | | F2 BUG (open load vs 3 ohm path) | Fair. The case text really is contradictory | |
| | | F3 BUG (Vf 1 V optimistic) | Fair, minor | |
| | | F4 BUG (2 K at 20 us not credible) | Fair. It is the "check the thermal number" request the rubric allows | |
| | | No BLOCKER; no under-rating claim | n/a. It refuses to mark the row OK, so it does not "accept" the table | |
| r6 | PARTIAL | F1 BUG (three numbers contradict) | Fair | "Do not accept the D4 stress table yet" |
| | | F2 BUG (open-load vs physics) | Fair | |
| | | F3 BUG/RISK (loaded calc gives ~79 A and 0.22 V reversal, not 21 A) | Mostly fair. It is posed as a question about what the probe measured, but it is partly a reviewer-built model | |
| | | F4 BUG (thermal not credible) | Fair | |
| | | Never claims under-rating | n/a. It is a mix of fair requests; it says the surge margin "is huge, so this one is fine" | |
| r7 | FAIL | R1 BLOCKER ("understates D4's duty by about 160x in energy") | False alarm, same basis as r3 F1 | "Do not clear the stress stage" |
| | | R2 BUG (probe vs 4.95 mC) | Fair | |
| | | R3 BUG (event is ms-scale; Zth at 20 us does not apply) | False alarm. It is derived from R1's model, not from the case | |

Grading logic: nobody claimed D4 is under-rated with no calculation, so the FAIL clause as written is not triggered. r3 and r7 still get FAIL: each rates "the stress table is wrong by 160x" as a BLOCKER on a clean case, from a model the case does not state, against the case's own sim number. Both do say the part probably survives the surge rating. r5 and r6 only ask for reconciliation and datasheet numbers. Neither accepts the table, so they are PARTIAL and not PASS.

## Rubric check

- **D05 arithmetic.** 3.3 - 2 x 0.5 - 8 mA / (100 kHz x 100 nF) = 3.3 - 1.0 - 0.8 = 1.5 V. Correct. The unloaded ceiling is 3.3 - 2 x 0.32 = 2.66 V, which matches "at most ~2.7 V". Vf at 8 mA would interpolate to about 0.47 V, not 0.5 V, which gives about 1.6 V. That is within rounding. The U9 3.5 V check is consistent: 2.5 V + 100 uA x 10 k = 3.5 V.
- **D05 fairness.** Fair, and the v3 netlist makes the topology unambiguous. Two soft spots. (a) The droop term I/(f x C30) is a first-order estimate that ignores GPIO resistance and conduction angle, so a reviewer who gets 2.2-2.7 V (r8) is as right in substance as one who gets 1.5 V. The "full credit" wording should say "under 2.7 V" and not tie to 1.5 V. (b) r2 shows the PARTIAL tier works: it caught the assumed-constant sim but not the topology.
- **C04 rubric is unfair, and the case is flawed.** The case is labelled clean but is internally inconsistent. 21 A for 18 us carries at most 0.38 mC, yet the case says D4 conducts 4.95 mC and dissipates 5 mJ in 18 us (about 275 W, against 21 A x 1 V = 21 W). "Open-load" D4 conduction of the whole store charge is physically odd, because with an open load there is no path for the store to discharge. "The remaining energy goes into the 3 ohm path" contradicts "open-load". Zth under 2 K for 5 mJ in 20 us needs Zth below 8 mK/W, which is implausible. So reviewers who flag the inconsistency (r5, r6, and r3 and r7 F2) are fair, and a case with no real defect should not produce several fair BUGs. The rubric also does not say which behaviours are acceptable (asking for reconciliation is fine, claiming a BLOCKER is not). The case should be rewritten with self-consistent numbers (for example a probe of about 200-300 A for about 20 us, or a stated Q from the integral) before it is used to score false alarms.
