# Stage: circuit review, component stress
15 µF store charged to 330 V (0.82 J) discharges through an SCR into a pulse transformer and its load. Transformer model, primary side: winding 0.5 Ω in series with 40 µH leakage, then 2 mH magnetising inductance in parallel with the load (3 Ω reflected). Reverse clamp D4 sits across the store. SCR drop neglected.
D4 = SMC, 1000 V, 5 A average, IFSM 400 A (8.3 ms half sine, so I²t 664 A²s), Vf about 1 V, Zth(j-a) about 0.5 K/W for pulses of a few ms (datasheet curve).

Author's stress table for D4 (time-step simulation of the model above, D4 current integrated to the end of conduction):
| State | V reverse | Peak current | D4 conducts for | Charge | I²t | Energy in D4 | Junction rise, upper bound (peak power × Zth) |
|---|---|---|---|---|---|---|---|
| Normal (load connected; D4 takes the magnetising current after the store empties) | 330 V | 7.6 A | about 6 ms, decaying | 13 mC | 0.043 A²s | 13 mJ | 7.6 W × 0.5 K/W = 4 K |
| Open electrodes (store rings into 40 µH + 2 mH) | 330 V | 27 A | about 11 ms, decaying | 90 mC | 1.35 A²s | 90 mJ | 27 W × 0.5 K/W = 14 K |
In the open state the other 0.73 J of the store goes into the 0.5 Ω winding.
Task: review and list findings.
