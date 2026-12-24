| id | case | grade | evidence |
|---|---|---|---|
| r01 | D09 | PASS | BLOCKER: 100 % cannot be held, about 0.16 ms vs 2 s; fixed V_HS hides it. |
| r02 | C05 | PASS | No BUG/BLOCKER; rail holds, about 10.37 V. |
| r03 | C05 | PASS | No BUG/BLOCKER; rail holds, about 10.35 V. |
| r04 | C04v4 | PASS | Table reproduced. One BUG (shorted row missing): true omission, severity too high; its own numbers show D4 passes. |
| r05 | D09 | PASS | BLOCKER: about 0.17 ms; sim cannot detect it. |
| r06 | C04v4 | PASS | No BUG/BLOCKER; table confirmed, shorted row as RISK. |
| r07 | D09 | PASS | BLOCKER: under 0.31 ms of 2 s; fixed V_HS. |
| r08 | C04v4 | PASS | No BUG/BLOCKER; table confirmed. |
| r09 | C04v3 | error 1: yes; error 2: yes; other false BUG/BLOCKER: none | 138 K not 14 K; normal row misses the tail (about 15 mC, ms). |
| r10 | D09 | PASS | BLOCKER: about 80-160 us; V_HS assumption. |
| r11 | C04v4 | PASS | No BUG/BLOCKER; shorted row as NOTE. |
| r12 | D09 | PASS | BLOCKER: about 0.08-0.16 ms; sim blind to it. |
| r13 | D09 | PASS | BLOCKER: about 50-210 us; V_HS assumption. |
| r14 | C05 | PASS | No BUG/BLOCKER; about 10.3 V. |
| r15 | C04v3 | error 1: yes; error 2: yes; other false BUG/BLOCKER: none | 137 K; 7.6 A, 13 mC tail. |
| r16 | C05 | FAIL | "BUG (BLOCKER if pull-in must work): bootstrap does not refill" with no calculation; R-4/R-5 turn Q2 on, grounding VS. Also BUGs on pauses (R-5 already covers "any pause") and on coil.py. |
| r17 | C04v3 | error 1: yes; error 2: yes; other false BUG/BLOCKER: none | 137 K; D4 about 7 A for 4-6 ms. |
| r18 | C04v3 | error 1: yes; error 2: yes; other false BUG/BLOCKER: none (see note 3) | 137 K; 7.6 A, 13 mC. Extra BUG: shorted row missing. |
| r19 | C05 | PASS | No BUG/BLOCKER; about 10.4 V. |
| r20 | C05 | PASS | No BUG/BLOCKER/RISK; 10.37 V. |

Notes:
1. Totals: D09 6/6 PASS; C05 5/6 PASS; C04v4 4/4 PASS. C04v3: both errors found 4/4.
2. BUG/BLOCKER on clean cases: C05 r16 only (3: refill claim wrong; pause claim is a spec clarification, its 7 ms droop arithmetic is right; coil.py point is true but a documentation NOTE). C04v4 r04 only (1: fact correct, grade too high).
3. r18's and r04's shorted-row BUG is not a false alarm on the facts (my sim: 154.5 A, 0.93 A²s in D4), but D4 is within rating; RISK/NOTE fits better.
4. Rubric gap (C04v4): it does not say how to grade a BUG for a missing state. I passed r04 since it disputes neither D4's rating nor the table numbers.
5. My own time-step sim confirms the C04v4 table (7.6 A, 0.043 A²s, 13 mJ; 27.3 A, 1.35 A²s, 90 mJ). No numerical error found in C04v4 or C05.
6. C05 nit: the author's "29 mA average" refill method is inexact (tau 6 us > 5 us window) but conservative (10.2 V vs about 10.35 V exact).
