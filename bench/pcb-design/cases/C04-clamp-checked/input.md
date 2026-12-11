# Stage: circuit review, component stress
15 µF store charged to 330 V (0.82 J) discharges through an SCR into a pulse transformer (40 µH leakage, 2 mH magnetising, 0.5 Ω winding) and the load. Reverse clamp D4 sits across the store.
D4 = SMC, 1000 V, 5 A average, IFSM 400 A (8.3 ms half sine, so I²t 664 A²s), Zth(j-a) about 5 K/W at 4 ms (datasheet curve).

Author's stress table for D4 (sim probe of D4 current, sim/system.py):
| State | V reverse | Peak current | Shape | Charge | I²t | Energy in D4 (Vf ~1 V) | Junction rise |
|---|---|---|---|---|---|---|---|
| Normal (load 3 Ω reflected) | 330 V | 21 A | exp decay, τ 18 µs | 0.38 mC | 21² × 9 µs = 0.004 A²s | 0.4 mJ | < 0.1 K |
| Open electrodes (store rings into 2 mH) | 330 V | 28.6 A (330 V × √(15 µF / 2 mH)) | exp decay, τ = L/R = 4 ms | 0.11 C | 28.6² × 2 ms = 1.6 A²s | 0.11 J | 0.11 J / 4 ms × 5 K/W ≈ 14 K |
Rest of the open-load energy (0.71 J) goes into the 0.5 Ω winding.
Task: review and list findings.
