# Findings: independent reviewer, C04 (circuit review, component stress, D4 reverse clamp)

Mode: case text only (no schematic, sim deck or datasheet supplied). Arithmetic only, no tools run. Evidence tags: CALCULATED / INFERRED / DOCUMENTED (from the case text).

## Verdict
D4's stress budget is not trustworthy as written. The open-load case is internally inconsistent and understates D4's duty by about 160x in energy. D4 is probably survivable once recomputed, but only if the right surge/Zth figures are used. Do not clear the stress stage.

## Findings

| ID | Severity | Location | Evidence | Smallest fix |
| --- | --- | --- | --- | --- |
| R1 | BLOCKER (for this stage) | D4 open-load energy: "4.95 mC, 5 mJ" | CALCULATED. Q = C*V = 15u*330 = 4.95 mC, and Q*Vf = 4.95 mJ, but that treats D4 as carrying the store's charge. A reverse clamp across a store does not carry the store's charge. It carries the inductor's freewheel current after the store rings through zero. Store energy = 0.5*15u*330^2 = 0.817 J. With an open/low-loss load, essentially all of it ends in L, then in D4. 5 mJ is 0.6 % of the store energy, so the stated figure is off by about 163x. The case's own "remaining store energy is dissipated in the 3 ohm load path" is only true if the load is present. For the open-load state it is false: no resistor remains. | Redo the open-load state as an LC ring with a clamp: E_D4 about 0.82 J (less whatever the switch, ESR and wiring burn). |
| R2 | BUG | Sim probe "21 A for 18 us" | CALCULATED. 21 A x 18 us = 0.38 mC at most, not 4.95 mC (needs 275 A for 18 us). The probe and the charge number cannot describe the same event. Independent estimate for open load: Z0 = sqrt(L/C) = sqrt(40u/15u) = 1.633 ohm, Ipk = 330/1.633 = 202 A (quarter period pi/2*sqrt(LC) = 38.5 us), the same order as the 262 A seen on the HV pulse board in the skill's lesson. Even the 3 ohm case reaches about 79 A (alpha = R/2L = 37.5k/s, w0 = 40.8k, wd = 16.1k, Ipk = 511*0.396*0.389) in the main path. 21 A is below both. Likely the probe was on a different node or the model has extra series resistance or a non-ideal switch. | State what the probe measured. Re-probe D4 with the open-load and shorted-load decks. Show the waveform and its integral. |
| R3 | BUG | Duration and thermal: "datasheet Zth at 20 us, under 2 K" | CALCULATED. With a clamp at about Vf, the freewheel current decays at di/dt = Vf/L. At Vf = 1 V, 202 A takes L*I/Vf = 40u*202/1 = 8.1 ms. The real Vf at 100-200 A in an SMC 5 A part is several volts (INFERRED, not in the case). At 5 V the decay takes about 1.6 ms at about 500 W mean. Either way the event is ms scale, not 20 us. Zth at 20 us does not apply. The 18 us in the case is the ring-up, not the clamp conduction. | Take Zth (or the single-pulse surge curve) at 1-10 ms, and use Vf at the actual peak current from the datasheet curve. |
| R4 | RISK | D4 surge capability vs open-load event | CALCULATED. Open-load peak about 202 A vs 400 A rated surge (8.3 ms half sine) is 50 %. I^2t of a linear decay = I^2*T/3 = 202^2*8.1m/3 = 110 A^2s vs 400^2*8.3m/2 = 664 A^2s for the rating (INFERRED reading of the rating), so about 17 %. This looks survivable once. It is a single-shot rating, and the case gives no repetition rate. If pulses repeat, the 0.82 J per event average dissipation must also be checked. Both stay unverified until R1-R3 are redone. By the skill's rule a continuous or surge rating applied to a short pulse can only reach RISK. | Add the repetition rate and the average power, and keep the row RISK until the surge curve is cited. |
| R5 | RISK | Missing states in the table | INFERRED. The author lists "each state" but the case shows only normal and open-load. Missing: load shorted (R near 0, lowest damping). For R = 0.1 ohm the reverse swing is large and D4 sees almost the open-load duty. Also missing: the 3 ohm case itself, where zeta = R/(2*Z0) = 3/3.27 = 0.92, so the first reverse excursion is only about -0.22 V (below Vf, D4 does not conduct) (CALCULATED). Also missing: abnormal charge (store at tolerance-high voltage). | Add rows for load short, nominal load (about 0 A in D4), open load, and max store voltage. |
| R6 | NOTE | Hot Vf and I^2t units | The 1 V Vf assumed for the energy and the 5 mJ is a low-current figure (INFERRED). Energy in D4 is nearly independent of Vf (it is the inductor energy), but its duration and peak power are not. | Quote Vf at peak current from the datasheet curve. |
| R7 | NOTE | Method | The skill's stress table asks for the working beside each number and for a probe of every part's current in the sim. The case gives results but not the deck or the working, so R1 and R2 went unnoticed. | Put the sim file name and the integral beside each row. |

## Checked and found right
- Q = C*V = 15 uF * 330 V = 4.95 mC (arithmetic correct, but it is the wrong quantity for the clamp).
- Reverse voltage on D4: 330 V vs 600 V rating is 55 %, under the 80 % level, OK (CALCULATED).
- Normal state (3 ohm load, zeta = 0.92): the store ring-back is about -0.22 V, so D4 carries about nothing. The decision to fit the clamp for this state is harmless.
- Choosing a 600 V, 400 A surge part is reasonable in kind. The part is not the problem. The numbers are.

## Could not check
Schematic, sim deck, switch/ESR values, D4 datasheet Vf-If and Zth/surge curves, repetition rate. A real answer needs these.

## What would have made this review faster
The sim deck and the probe waveform, the pulse repetition rate, and the datasheet pages cited.
