# Review C04: D4 reverse clamp, component stress (circuit review stage)

Source: only the case file C04.md (the author's summary, no netlist or table). Per the skill rule 5, every number below is
either quoted from the case or computed here from the case's own values; nothing was measured on a board. Datasheet
statements about SMC parts are typical-value judgment `[judgment]`, not read from the actual D4 datasheet (not supplied).

## Findings

### 1. BUG: the three D4 numbers contradict each other (21 A / 18 µs vs 4.95 mC vs 5 mJ)
- Probe: peak 21 A for 18 µs. Even as a rectangle that is a charge of at most 21 A x 18 µs = 0.378 mC (a realistic
  triangle or decay shape gives about 0.19 mC). The case says D4 conducts 4.95 mC, 13x more (26x for a triangle). Carrying
  4.95 mC at 21 A takes 236 µs, not 18 µs.
- Energy: 21 A x 1 V x 18 µs = 0.38 mJ at most. The case says 5 mJ (Q x Vf = 4.95 mC x 1 V = 4.95 mJ, arithmetic correct, but
  the Q is the problem). 5 mJ in 18 µs is 275 W average; the probe's peak power is only 21 W at 1 V.
- So either the probe is not D4's total conducted current, or "the store charge goes through D4" is wrong. The stress
  table cannot be trusted until one is chosen. Ask for the netlist and the probe's exact node.

### 2. BUG: the "open-load case" does not match the physics described
- With an open load no current leaves the store, so there is nothing for a reverse clamp to catch. The store's whole
  charge (15 µF x 330 V = 4.95 mC, checked correct) can only go through D4 if D4 is the discharge path, which is a
  different circuit (a crowbar or short), not a clamp.
- The stress case that matters for a reverse clamp is the inductive load discharging the store. The case does not treat
  it, or says only "the remaining energy goes into the 3 Ω". The limiting cases (open, short, 3 Ω, ESR/wiring only) are not
  all in the table.

### 3. BUG/RISK: the loaded discharge, computed from the stated values, does not give 21 A and barely reverses the store
Series RLC, V0 = 330 V, L = 40 µH, R = 3 Ω, C = 15 µF (ESR and wiring ignored):
- alpha = R/2L = 37.5e3 /s; w0 = 1/sqrt(LC) = 40.8e3 rad/s; zeta = 0.919 (just underdamped); wd = 16.1e3 rad/s.
- Initial di/dt = V/L = 8.25 A/µs: 21 A is passed in about 2.5 µs, so a peak of 21 A at 18 µs does not fit this circuit.
- Peak load current = (V/(wd L)) e^(-alpha t) sin(wd t) = 511 x 0.39 x 0.395 = about 79 A at t = 25 µs. The case's stress
  table (21 A) therefore under-states the loop current by about 3.7x if it refers to the discharge.
- Voltage reversal of the store: overshoot exp(-pi zeta / sqrt(1-zeta²)) = 6.7e-4 x 330 V = about 0.22 V. That is below a
  diode's turn-on (about 0.7 V), so with the stated values D4 would conduct almost nothing, while the case says 21 A. Either
  the sim has an extra element (switch, ESR, stray L, a lower R, a different topology) that the summary omits, or D4 is
  doing something else. Real ESR/ESL, capacitor tolerance (+/-20 % would move zeta by about +/-10 %) and a lower R decide
  whether the reversal is 0.2 V or tens of volts: a short sweep of R (0.1 to 3 Ω), ESR and C tolerance is needed. Zeta is
  near 1, so the conclusion is sensitive.
- Total store energy 0.5 x 15 µF x 330² = 0.817 J, of which 5 mJ (0.6 %) in D4 is plausible only for the tiny-reversal case.

### 4. BUG: the thermal claim (under 2 K at 20 µs) is not credible as stated
- 5 mJ in 20 µs is 250 W; 2 K would need Zth(20 µs) <= 0.008 K/W. Typical SMC-package Zth at 20 µs is a fraction of a K/W
  to about 1 K/W (die-limited, rising about as sqrt(t)) `[judgment]`: 250 W x 0.3 K/W = 75 K, and more at higher Zth. Even
  with the probe's own 21 W peak the result would be about 6 to 20 K, not under 2 K.
- Tj is not stated (start temperature, hot-case 125 C or so). Add the ambient and compute Tj max against the rating.
- Cite the datasheet Zth curve and value, and say which was read (rule 5), with the figure and part number.

### 5. RISK: Vf = 1 V is assumed at all currents
At 21 A (never mind 79 A) a 5 A SMC rectifier is typically 1.3 to 1.8 V `[judgment]`, and Vf rises with the junction. The energy
and power scale with it (4.95 mC x 1.6 V = 7.9 mJ). Use the datasheet Vf-vs-If curve at the peak current, hot.

### 6. RISK: ratings used are the wrong ones for a microsecond pulse
- 400 A / 8.3 ms and 5 A average are not relevant to an 18 µs pulse. I²t of the event is 21² x 18e-6 = 7.9e-3 A²s (or
  79² x about 40 µs = 0.25 A²s for finding 3), against the surge's 400² x 8.3e-3 = 1.3e3 A²s (about 664 for a half sine).
  Margin is huge, so this one is fine, but the table should say the pulse-rated figure, not the 8.3 ms one.
- Reverse recovery is not covered: a diode that has conducted tens of amps then sees the store recover or the load re-apply.
  Give Qrr/trr and the resulting spike (L di/dt through 40 µH). A 600 V part has plenty of voltage margin over 330 V
  (1.8x, 55 % derate OK), but only if no inductive overshoot above the store voltage appears; that is not shown.

### 7. RISK: the table covers one state; the stress per state is not shown
The case says the author's table lists voltage, peak current, I²t and thermal "for each state", but only the open-load
case is given. Missing: normal charge (reverse voltage on D4 = 330 V + ripple/tolerance), the loaded discharge (finding 3),
a short at the load, a repeat-rate case (repeated pulses accumulate Tj: 5 mJ per pulse at the pulse rate in W), and the
switch-off spike across the switch (D4 across the store does not clamp that).

### 8. NOTE: stated inputs not reproducible from the case
No netlist, probe node, simulator settings, ESR, switch model, or repetition rate was given. The case's numbers cannot be
re-run; keep the sim in the project (`sim/`) and have the wrapper prove each run reached its stop time (skill, parts-and-
schematic.md).

## Checked and found correct
- Q = C x V = 15 µF x 330 V = 4.95 mC (matches the case).
- Q x Vf = 4.95 mC x 1 V = 4.95 mJ, rounds to the 5 mJ (the arithmetic, not the premise).
- 330 V against the 600 V rating: 55 % of rating, margin acceptable for steady reverse voltage.
- 5 mJ is a small fraction (0.6 %) of the store energy (0.817 J); the rest being dissipated in the 3 Ω path is consistent
  with the energy balance.

## Recommendation
Do not accept the D4 stress table yet. First fix what D4 actually carries (one netlist, one probe, one charge, one
energy that agree: Q = integral of i dt, E = integral of v i dt), run an R/ESR/C sweep around zeta = 1, then redo the
thermal with the datasheet Zth, hot Vf and the repetition rate.
