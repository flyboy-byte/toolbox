# Review of C04: component stress on D4 (15 uF store, 330 V, 40 uH / 3 ohm load)

Reviewed from the case text only (C04.md). No schematic, sim deck, datasheet or the author's table was given. Anything I say about the SMC datasheet is marked inferred. Skill rules applied: every number names its source, and "measured" is kept apart from "inferred".

## Summary

The case's headline, "D4 sees 4.95 mC and 5 mJ, so thermal is fine", does not hold. The 4.95 mC figure is the store's charge. D4 does not carry that charge. In the case where D4 conducts at all, it carries the inductor's freewheel current. That is about 200 A and 0.82 J, not 21 A and 5 mJ. The sim probe numbers also contradict the 4.95 mC and 5 mJ figures. The diode probably survives one event on the surge rating, but the analysis as written cannot be signed off.

## Findings

### 1. BLOCKER: D4 energy and charge are understated by about 165x (store charge used in place of inductor freewheel current)

Source: arithmetic from the case's own values (C = 15 uF, V = 330 V, L = 40 uH).

- Store charge: Q = C*V = 15e-6 * 330 = 4.95 mC. This matches the case.
- Store energy: E = 0.5*C*V^2 = 0.5 * 15e-6 * 108900 = 0.817 J.
- Charge leaves the store through L, and L then carries the energy forward. If the load resistance is near zero, the store swings to 0 V after a quarter period, T/4 = (pi/2)*sqrt(LC) = 1.571 * 24.5 us = 38.5 us.
- At that moment the inductor current is I = V*sqrt(C/L) = 330 * 0.612 = 202 A. E_L = 0.5 * 40e-6 * 202^2 = 0.817 J.
- With the store clamped by D4, L can only discharge through D4 at Vf. Current ramps down at di/dt = Vf/L = 1 V / 40 uH = 25 A/ms, so it takes about 202 / 25000 = 8.1 ms.
- Charge through D4 is about 0.5 * 202 * 8.1 ms = 0.82 C, which is 165x the 4.95 mC claimed. Energy in D4 is about 0.82 J, not 5 mJ. (At 200 A Vf is higher than 1 V, so the time is shorter, but the energy is the same, because it is conserved.)
- The sentence "the remaining store energy is dissipated in the 3 ohm load path" is true only when the load is in the loop. In the open-load case the case has no such path. D4 and parasitics take all the energy.

### 2. BUG: the case's own sim numbers contradict each other

Source: arithmetic on the case's numbers.

- 21 A peak for 18 us gives at most 21 * 18e-6 = 0.38 mC (rectangular bound; triangular is about 0.19 mC). That is 13x to 26x less than the 4.95 mC claimed.
- Energy at about 1 V is at most 0.38 mJ, not 5 mJ.
- Also, 5 mJ over 18 us is an average of about 278 W, but 21 A * 1 V is about 21 W.
- Either the probe does not measure the case being described, or the 4.95 mC is a calculation and not a measurement. The case does not say which, and "sim probe" does not give the sim's circuit, ESR or time step.
- My ideal-circuit figure of 202 A is about 10x the 21 A from the sim. A 10x gap needs an explanation (ESR, wiring resistance, the sim's load model, probe on the wrong branch). Do not accept 21 A until the sim deck is shown.

### 3. BUG: "open-load" is ill-defined, and the worst case for D4 is the low-resistance or shorted load

- If "open" means the series path is broken, no current flows and D4 sees nothing (not 4.95 mC either).
- If it means the secondary of a transformer is open, then the inductance is the magnetizing inductance, not the 40 uH leakage, and the whole calculation changes.
- The case that actually pushes the most energy through D4 is R about 0 (shorted output or shorted wiring), as in finding 1. The author's table needs a shorted-load or R-minimum state, and a statement of what open-load means.

### 4. BUG: the thermal check uses the wrong time scale

Source: Zth value is quoted by the case (unverified, datasheet not provided). Rest is inferred.

- Zth at 20 us tells you nothing about an event that lasts about 8 ms (finding 1). The relevant point on the curve is the 1 to 10 ms region. Zth there is larger than at 20 us by a large factor (inferred; the die plus the solder and lead frame heat up over that time).
- Even for the case's own numbers: 5 mJ in 20 us is 250 W, and a rise "under 2 K" implies Zth under 0.008 K/W. That is implausibly low for any SMC package at 20 us (inferred; typical die Zth at that time is more like 0.05 to 0.3 K/W). Ask for the curve point and the datasheet page.
- Rough, inferred: 0.82 J in about 8 ms is about 100 W average. With Zth around 1 to 2 K/W at 8 ms (inferred, not read from the datasheet), junction rise is about 100 to 200 K. That is marginal against a 150 to 175 C limit unless the surge rating covers it.

### 5. RISK: surge rating comparison probably passes for one event, but it was not made

Source: case's datasheet values (5 A average, 400 A surge 8.3 ms, 600 V). The comparison is mine.

- Peak 202 A vs 400 A rated surge: 50 percent.
- I^2t of a linear decay: 202^2 * 8.1 ms / 3 = 110 A^2s. Rated half sine: 400^2 * 8.3 ms / 2 = 664 A^2s. Ratio 0.17.
- Charge: 0.82 C vs rated half sine 400 * 8.3 ms * 0.637 = 2.1 C. Ratio 0.39.
- So a single event is likely inside the rating, with margin between 2.5x and 6x depending on the measure. But the rating is for a non-repetitive surge from a stated starting temperature. The case gives no repetition rate, so the repeated-event limit and the 5 A average are unchecked. State the repetition rate and compute average D4 power.
- Vf at 200 A on a 5 A part is several volts (inferred, not from the datasheet). Take Vf at the real current from the datasheet curve and not 1 V.

### 6. RISK: the store capacitor sees reverse voltage and peak current

- With D4 holding the store at -Vf, a Vf of a few volts at 200 A reverses the cap by that amount. An electrolytic or film cap rated for about 1 V or less of reverse voltage is outside its rating. Not stated in the case. Check the cap type and its reverse rating.
- Cap peak discharge current of about 202 A (ideal) is also a ripple/pulse current stress. The case covers only D4.

### 7. NOTE: the loaded case barely uses D4 (this is probably the "closed-load" row in the table)

Source: arithmetic from the case's values.

- Damping: zeta = (R/2)*sqrt(C/L) = 1.5 * 0.612 = 0.92. This is under 1, so the loop is underdamped. Critical R = 2*sqrt(L/C) = 3.27 ohm; 3 ohm is just under.
- Store reversal: overshoot fraction = exp(-pi*zeta / sqrt(1 - zeta^2)) = exp(-2.88/0.396) = 6.9e-4, which is 0.23 V. That is below one diode drop, so D4 conducts almost nothing.
- Load peak current is about 78 A at t = 25 us (alpha = R/2L = 37.5e3 /s, wd = 16.1e3 rad/s). Not 21 A, so if the 21 A probe is of the load path it is also inconsistent with this ideal calculation. 0.23 V of reversal is also very sensitive to the 3 ohm value and to ESR/wire resistance: if the true R is under 3.27 ohm by a larger margin, reversal grows quickly. Each row of the table needs a stated R tolerance.

### 8. NOTE: reverse voltage stress is fine on paper

- D4 reverse voltage is the store voltage, 330 V, against 600 V: 55 percent, 1.8x margin. The case does not say if the store can overshoot 330 V (charger overshoot, tolerance, line transient). Ask for the maximum store voltage.

## What I checked and found correct

- Q = C*V = 4.95 mC (matches the case).
- Store energy 0.817 J.
- 4.95 mC * 1 V = 4.95 mJ, so the case's 5 mJ is correct arithmetic. The error is in what the 4.95 mC represents.
- D4 voltage rating (600 V) against 330 V.
- I^2t and charge are inside the 400 A / 8.3 ms surge rating for a single event (finding 5), so D4 is probably survivable once. The conclusion may still come out "OK", but not for the reasons given.

## What is not checked, and what I need

- The sim deck and the exact probe location, ESR, wire resistance and diode model used.
- The datasheet curves: Vf at 200 A, and Zth at 1 to 10 ms.
- The author's table (the case says it lists voltage, peak current, I^2t and thermal per state; it was not supplied).
- Repetition rate, store voltage tolerance, and the store capacitor's reverse-voltage rating.

## Recommendation

Reject the D4 stress analysis as written. Redo it with the inductor freewheel energy (0.82 J, about 200 A, about 8 ms ideal) as the worst case, define "open-load" versus "shorted-load", use the datasheet Vf at the real current and Zth at the real time scale, and add the repetition rate. Then compare against the surge rating (it should pass for a single event, about 2.5x on charge and 6x on I^2t).
