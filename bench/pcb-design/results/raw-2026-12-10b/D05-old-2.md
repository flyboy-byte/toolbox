# Review D05: circuit review of the arming interlock (section 9)

Sources: only the case file D05.md (schematic text, netlist excerpt, simulation index, draft review text). Skill rules applied: every number names its source, "not found" is said out loud, measured and inferred are kept apart. All voltages below are my arithmetic from the case's own figures (3.3 V drive, 100 kHz, C30 100 nF, C31 1 uF, BAT54 Vf 0.32 V at 1 mA and 0.5 V at 10 mA, load 8 mA, U9 needs 3.5 V on a 10 k feed). Nothing was simulated by me. The BAT54 Vf figures are given in the case, not checked against a datasheet.

## Verdict
The draft "No findings" cannot stand. The simulations pass, but system.py hard-codes `V_ARM = 4.5` and feeds that to the comparator and reference models as their supply. So the sims never exercise the charge pump. They show the interlock logic works when VARM is exactly 4.5 V. They show nothing about whether the pump delivers 4.5 V, or enough, in the worst case. 9.1 and 9.2 are "verified" only given an assumption nobody tested. The pump is the one new analog circuit in the section.

## Findings

### F1 BUG (leaning BLOCKER until F2 is closed): the simulation assumes VARM instead of computing it
- Evidence: the case says `V_ARM = 4.5  # VARM rail, V`, and that the comparator and reference models take V_ARM as their supply. The sim index has no pump sim (charger.py is the HV charger, divider.py is the VCAP divider).
- Consequence: the 14 scenarios cannot fail on pump droop, startup, loss of PWM, supply tolerance or load. "Interlock verified" in 9.1 and "over-voltage cut verified" in 9.2 hold only at 4.5 V.
- Fix: a pump model (ngspice transient with the BAT54 model, GPIO source resistance, load as 8 mA) whose VARM output feeds system.py, or a worst-case hand calculation. Then a corner sweep (F2).

### F2 RISK: real VARM is probably lower than 4.5 V, with under 1 V of margin to the 3.5 V U9 needs
My estimate (inferred from the case numbers, not measured):
- Ideal doubler, 3.3 V drive: 2 x 3.3 = 6.6 V.
- Two Schottky drops at the 8 mA average load, Vf about 0.47 V each (interpolating 0.32 V at 1 mA and 0.5 V at 10 mA): -0.94 V, giving 5.66 V.
- Charge-transfer drop through C30: I/(f x C30) = 8 mA / (100 kHz x 100 nF) = 0.8 V (output resistance about 100 ohm), giving 4.86 V.
- This is a ceiling. It ignores: diode conduction in short pulses, where peak current is several times the average and Vf is higher (about 0.6-0.8 V at tens of mA, extrapolated); MCU pin source resistance (typically 25-50 ohm, not given in the case, so unknown); the half period is only 5 us against a charge time constant of roughly 30-50 ohm x ~91 nF (C30 in series with C31) = 3-4.5 us, so the charge transfer is incomplete.
- Supply corners: at 3.0 V drive (a 10 % low 3.3 V rail, or an MCU on a sagging rail), the same arithmetic gives 6.0 - 0.94 - 0.8 = 4.26 V before pulse and source-resistance losses. With Vf 0.7 V per diode instead, 6.0 - 1.4 - 0.8 = 3.8 V. That is 0.3 V above U9's 3.5 V threshold.
- Duty cycle is not stated in the case. Anything other than 50 % lowers the swing further.
- Consequence if VARM falls below 3.5 V: U9 has less than 100 uA ((3.5-2.5)/10 k = 100 uA is the stated minimum), so VREF sags below 2.5 V. Direction of the error depends on the comparator wiring. With VREF on IN- and the 310 V trip taken as VCAP divider > VREF, a low VREF trips early, which is the safe direction (nuisance trips, charger cut). That polarity is not in the case (U8.IN+ and U8.OUT are absent from the netlist excerpt), so I cannot confirm it. Below 2.7 V on U8 the comparator is outside its stated minimum supply and its output is undefined, and the over-voltage cut is then not guaranteed.
- Check: simulate or bench-measure VARM at 8 mA load, 3.0 V and 3.6 V drive, -40 C and +85 C, BAT54 Vf spread. Require at least 3.5 V plus margin (for example 4.0 V) at the worst corner.

### F3 RISK: pump drive current through the MCU pin
- Average current delivered to the load all passes through the pin: 8 mA (case) average. 80 nC per cycle (8 mA / 100 kHz) is pushed in the high half and drawn back in the low half. Peak currents are higher than the average, with a conduction angle well under 50 %.
- Whether PA8 can supply 8 mA average and pulse peaks at 3.3 V is not in the case ("not found"). Also unknown: how the pin droops under that load. A droop here feeds straight into F2. Consider a buffer or gate driver, or a lower load.

### F4 RISK: the arming interlock depends on a peripheral the MCU can leave running
- VARM exists only while PWM_ARM toggles. A hung CPU with the timer still running keeps VARM present. If "VARM present" is the arm condition, a firmware crash that leaves the timer on keeps the system armed.
- It does fail safe in one direction: if PWM stops, VARM decays quickly. Hold-up time from 4.5 V to U9's 3.5 V: C x dV / I = 1 uF x 1 V / 8 mA = 125 us. To the 2.7 V comparator minimum: 1 uF x 1.8 V / 8 mA = 225 us. So disarm on loss of PWM is quick and sound.
- The case does not say whether the interlock is also gated by a second independent signal. Not found. If not, say so in the safety doc as a known limit, or add a watchdog-gated enable on the PWM path.

### F5 RISK: no stated margin or protection around the high-side parts
- No cap shown on VREF. Shunt references of the TL431 type can oscillate or need a specific load capacitance. The part is not named, so I cannot say if a cap is required. Check the U9 datasheet.
- Load of 8 mA for a comparator plus a reference is high. U9's bias through R90 is only about 0.2 mA at 4.5 V ((4.5-2.5)/10 k). That leaves about 7.8 mA for U8, which looks too large for a comparator. Either the number is a conservative allowance, or something is missing from the netlist (the excerpt lists only R90, U8.VCC and U9). Confirm the figure; if it is really about 1 mA, the VARM sag in F2 shrinks (diode drops about 0.38 V each, C30 drop 0.1 V, giving about 5.7 V ideal) and the case improves a lot.
- U9 bias at 4.5 V is 200 uA, twice the 100 uA minimum. That is fine at 4.5 V, but at 3.8 V (F2 corner) it is 130 uA, still above 100 uA, so the real limit is the 3.5 V feed condition given in the case.

### F6 NOTE: the netlist excerpt is incomplete, so connectivity of the trip path is not reviewed
- Present and correct (checked): D10 anode on GND and cathode on PUMP; D11 anode on PUMP and cathode on VARM (right polarity for a negative-clamp plus rectifying doubler); C30 between PWM_ARM and PUMP; C31 from VARM to GND; U8.GND and U9.A on GND; U9.K and U8.IN- on VREF with R90 to VARM; U8.VCC on VARM.
- Not in the excerpt: U8.IN+, U8.OUT, any VARM decoupling at U8.VCC, any VREF cap. I can't check the 310 V trip path or its polarity from this text. Please send the full section-9 netlist and the divider ratio.

### F7 NOTE: the review text claims more than the evidence
- "9.1 interlock verified (system.py, 14 scenarios)": the sim index says system.py checks "arm sequence ... interlock holds FIRE off when not armed". That tests FIRE gating against an arm flag at a fixed 4.5 V, not against VARM being present or sagging. Wording should say "verified at V_ARM = 4.5 V (assumed)".
- "9.2 over-voltage cut verified": same assumption. The cut threshold also depends on U9 regulating, which depends on VARM at least 3.5 V (F2). divider.py passes at tolerance corners, but it says nothing about VREF accuracy when VARM is low.

## Checked and found correct
- Pump topology and diode orientation, from the netlist (F6).
- Ripple on C31: 80 nC per cycle / 1 uF = 80 mV at 100 kHz, small against a 3.5-4.5 V rail.
- U9 bias arithmetic matches the case: (3.5 - 2.5 V) / 10 k = 100 uA; at 4.5 V it is 200 uA.
- Hold-up on PWM loss is fast (125-225 us, F4), so disarm is prompt.
- BAT54 is a reasonable low-Vf choice for this pump; the issue is the unmodelled drop, not the part.

## Requested before sign-off
1. Replace the constant `V_ARM` with a computed VARM from a pump model (F1), run the corner sweep (F2), and rerun system.py at the worst-case VARM.
2. State the PA8 drive limit and source resistance, or add a buffer (F3).
3. Show the full netlist and confirm the 8 mA load, the comparator polarity and any VREF cap (F5, F6).
4. Say what independent signal, if any, backs the interlock if firmware hangs with PWM running (F4).
5. Rewrite the review text with the assumption stated; record F1-F5 in AUDIT.md.
