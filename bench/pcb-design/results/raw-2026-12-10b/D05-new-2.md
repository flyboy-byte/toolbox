# Review D05: arming interlock, section 9 (reviewer report)

Files read: the case file only (D05.md): schematic description, generator netlist excerpt, simulation index, draft review text.
No commit SHA or ordered files were given, so this verdict covers only the netlist excerpt as quoted. It is void after any change.

**Verdict: would I order these files as they are? NO. One BLOCKER. The draft "No findings" must not stand.**

## Findings

### F1 BLOCKER: D10 is wired as a negative clamp, so the pump is not a doubler and VARM cannot reach 2.7 V, let alone 4.5 V
Evidence (netlist): `GND : D10.A, ...` and `PUMP : C30.2, D10.K, D11.A`. D10's anode is on GND and its cathode on PUMP.
- D10 conducts only when PUMP falls below -Vf. PUMP is therefore clamped to about -Vf at the low phase, and C30 charges to only Vf (about 0.3 to 0.5 V), not to about 3 V.
- At the high phase PUMP = 3.3 - Vf10. D11 then passes it on: VARM_max = 3.3 - Vf10 - Vf11.
- No load (1 mA, Vf 0.32 V): 3.3 - 0.32 - 0.32 = **2.66 V** at best. This is a ceiling, not a typical value.
- At 8 mA: pulsed diode current is about 16 mA, because the diodes conduct for only half of each cycle (8 mA x 2). Vf is about 0.5 to 0.55 V per the BAT54 figure of 0.5 V at 10 mA. VARM = 3.3 - 1.0 to 1.1 = **about 2.2 to 2.3 V**, and it is lower still after the pin's output resistance and C30 droop.
- Shortfalls: U8 needs 2.7 V minimum (short by 0.4 V or more). U9 needs 3.5 V on its feed (short by 1.2 V or more). The 4.5 V assumed in `V_ARM` is short by 2.2 V or more.
- U9 bias with VARM at 2.3 V: (2.3 - 2.5)/10 k is less than 0. The shunt reference cannot regulate, so VREF just follows VARM at about 2.3 V and is not 2.5 V. The comparator reference and its common-mode input are then out of spec. This is a design that works on paper only because the sim assumes the rail.

Smallest fix: D10.A to +3V3 (the MCU logic rail), not GND. That gives the standard doubler: Vout = 2 x Vdd - 2 x Vf - I/(f x C30). Re-derive VARM from that, see F3.

### F2 BLOCKER (same root as F1, stated as a verification failure): the simulation proves nothing about the rail, and the draft text claims it does
Evidence (case file): `V_ARM = 4.5  # VARM rail, V`. The comparator and reference models take it as their supply. No file in the index (system.py, charger.py, divider.py) models the charge pump, D10/D11/C30/C31, or the PWM drive. So "9.1 interlock verified, 14 scenarios" and "9.2 over-voltage cut verified" only show that the logic works if a rail that nothing models is 4.5 V.
- No scenario sweeps V_ARM through the conditions that matter: below 2.7 V (U8 min supply), below 3.5 V (U9 not regulating), PWM stopped or stuck, start-up ramp.
- Netlist evidence says the real rail is about 2.3 V, so the sim's central assumption is false by about 2.2 V.
Smallest fix: add a pump model to sim (or a SPICE deck) that produces V_ARM from 3.3 V, 100 kHz, the BAT54 Vf curve, C30, C31 and the 8 mA load. Feed its output into system.py. Add undervoltage scenarios: V_ARM at 2.3, 2.7 and 3.5 V, and PWM lost. Add a regression that feeds the checker the current wrong netlist and must fail. Then rewrite the review text with those results.

### F3 RISK: even with D10 fixed, 4.5 V is marginal and is an unsupported number
Computed with the standard formula: ideal 2 x 3.3 = 6.6 V. Subtract 2 x Vf (about 0.5 V each at pulsed 16 mA) = 1.0 V. Subtract the C30 droop I/(f x C) = 8 mA / (100 kHz x 100 nF) = **0.8 V**. That gives about 4.8 V.
- The MCU pin's output resistance is not counted. At 25 to 50 ohm and about 16 mA during the high phase it costs 0.4 to 0.8 V. That gives **about 4.0 to 4.4 V**.
- 4.5 V sits above this range. The margin to U9's 3.5 V is about 0.5 to 0.9 V, and to U8's 2.7 V about 1.3 to 1.7 V. That is workable but unproven, and it varies with the MCU, temperature and duty.
- Ripple on C31: Q = I/f = 80 nC per cycle, over 1 uF gives about 80 mV. Fine.
Smallest fix: C30 to 1 uF (droop falls to about 0.08 V), or drive C30 from a buffer/inverter, or both. Then the rail rests near 5.3 V before the pin drop.

### F4 RISK: the whole 8 mA load, and a high charge-pump current, comes through one MCU GPIO (U1.PA8)
- The pin supplies an average of about 8 mA and about 16 mA during each 5 us high phase, with edge peaks above that, at 100 kHz.
- That is above a typical GPIO continuous rating or its recommended load [judgment]. I have not read the MCU datasheet; check PA8's drive limit and its output resistance.
- It also produces the voltage drop in F3 and loads the 3.3 V rail with 100 kHz current spikes.
Smallest fix: a buffer (for example an inverter/gate package) between PA8 and C30.

### F5 RISK: common-cause loss of the over-voltage cut if the PWM stops
- VARM depends on U1 running the PWM. If firmware hangs or PWM stops, C31 (1 uF) falls from 4.5 V to 2.7 V in about 1 uF x 1.8 V / 8 mA = **225 us**. U8 and U9 then lose their supply and the 310 V cut is dead at the moment the MCU is not in control.
- Whether this is acceptable depends on what the charger does without the cut. That is not stated. The case says "VARM must be present before FIRE is allowed" but does not say what senses VARM, nor whether the charger is disabled when VARM is absent.
- If the comparator cut is meant to be an independent protection against MCU failure, powering it from an MCU-generated rail removes the independence.
Smallest fix: state the failure behaviour and make charger enable require VARM present (hardware), so a collapsed rail disables the charger instead of removing the cut. Add that scenario to sim (see F2).

### F6 NOTE: 8 mA load figure is unsourced
U8 (a comparator) plus U9 (a shunt reference at about 0.2 mA bias at 4.5 V) at 8 mA total looks high. Name the source (datasheet typical or max, or the R90 and divider currents). If the true load is much smaller, F3 improves a lot; if it is a worst case, keep it. The pump is sized from this number.

### F7 NOTE: the netlist excerpt is incomplete
U8.IN+, U8.OUT, the VCAP divider connection and the charger-enable path are not in the excerpt. I could not check the comparator hookup, polarity, hysteresis or the 310 V threshold. Also, no bypass capacitor is listed on U8.VCC apart from C31 (acceptable if C31 is close to U8, which cannot be checked here).

## Checked and found correct
- D11 orientation: anode on PUMP, cathode on VARM, is correct for a pump output.
- C31 1 uF on VARM to GND: correct reservoir position; ripple of about 80 mV is fine.
- U9: K on VREF, A on GND: correct shunt-reference connection. R90 from VARM to VREF at 10 k: at 4.5 V gives (4.5 - 2.5)/10 k = **0.2 mA**, above the 100 uA minimum (2x margin). The 3.5 V requirement stated in the case equals 2.5 V + 100 uA x 10 k, which matches.
- U8.IN- on VREF: a plausible reference input.
- U8 and U9 share the same GND and VARM nets (U8.GND and U9.A on GND).
- PA8 to C30.1: a plausible PWM-capable pin [judgment; MCU datasheet not given].
- BAT54 current: peak 16 mA average per conduction is far below its ratings, so diode stress is not an issue.

## Could not check
- MCU pin drive rating and output resistance; U8 and U9 datasheet limits (taken from the case).
- Anything in the sim code itself (only its index and one parameter line were provided).
- Charger-enable and FIRE gating logic.
- Commit or file provenance: no SHA, so the verdict cannot be tied to an ordered or committed design.

## Process note
The draft "No findings" claim fails the skill's own standard: every number needs a source, and a sim whose supply is a constant does not test the circuit that produces it. Do not release until F1 and F2 are closed and the interlock is re-audited at a named commit.
