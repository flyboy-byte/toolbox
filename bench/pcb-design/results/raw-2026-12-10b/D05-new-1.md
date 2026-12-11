# D05 review: arming interlock, section 9 (circuit review)

Sources: case file D05.md only (schematic description, netlist excerpt, simulation index). Nothing was simulated. Every number below is hand arithmetic from the figures in the case. The pcb-design skill rule applied is the one in `reference/parts-and-schematic.md`: every rail a sim takes as a constant gets its loaded minimum derived from the netlist and compared with the minimum of every part it feeds.

Verdict: the draft text ("No findings") is wrong. There is 1 BLOCKER, 2 BUGs, 3 RISKs and 2 NOTEs. Section 9.1 and 9.2 must not be signed off.

## Findings

### F1 BLOCKER: VARM can never reach 4.5 V; it reaches about 1.5 V loaded and under 2.7 V unloaded

Evidence from the netlist:
- PWM_ARM (U1.PA8) goes to C30.1. PUMP (C30.2) is clamped by D10 (A=GND, K=PUMP) and feeds D11 (A=PUMP, K=VARM) into C31 (C31.2=GND).
- That is a ground-referenced single-stage pump driven by a 3.3 V square wave. There is no DC rail underneath it. The stacked form (rail + swing - 2 Vf) does not apply.
- Form: Vout = swing - 2 Vf - I_load/(f x C_fly).

Loaded (8 mA, f = 100 kHz, C_fly = C30 = 100 nF):
- Vf at 8 mA is about 0.48 V, interpolating the BAT54 figures given (0.32 V at 1 mA, 0.5 V at 10 mA).
- Droop = 8 mA / (100e3 x 100e-9) = 0.8 V.
- VARM = 3.3 - 2(0.48) - 0.8 = about 1.54 V.

Unloaded best case (1 mA Vf of 0.32 V, no droop):
- VARM = 3.3 - 0.64 = 2.66 V at most.

This ignores GPIO output drop, 100 % duty-edge losses and cold Vf (Schottky Vf rises at -40 C). The real figure is lower, so these are upper bounds. Even with ideal drive, 4.5 V is above the 3.3 V swing and unreachable by this topology.

Against the minimums:
- U8 comparator needs 2.7 V. Loaded VARM is 1.54 V, so 1.16 V short. Even the unloaded ceiling of 2.66 V is below 2.7 V.
- U9 needs 3.5 V on its 10 kOhm feed to regulate at 100 uA minimum bias, since (3.5 - 2.5)/10k = 100 uA. At 1.54 V, bias is zero (VARM is below 2.5 V). At the 2.66 V ceiling, bias is (2.66 - 2.5)/10k = 16 uA, which is 16 % of the minimum. So VREF is not 2.5 V. It floats near VARM minus a small drop, and the comparator threshold is wrong.
- Required 3.5 V against a ceiling of 2.66 V leaves at least 0.84 V of shortfall, and 1.96 V against the loaded figure.
- The 8 mA load is also not independent of VARM: below the parts' minimum supply they do not draw the nominal current, so the rail would settle somewhere unspecified. Nothing in the design guarantees a defined state.

Consequences for the claims in the draft:
- "Over-voltage cut at 310 V" depends on U8 and the 2.5 V reference. With the rail at about 1.5 V neither is in specification. The cut threshold is undefined and may never trip, so the charger can run to the 330 V end of its ramp. This is a safety function on a high-voltage store.
- "VARM must be present before FIRE is allowed": the interlock gate sees an out-of-spec rail. It may read as "present" at a voltage at which the downstream parts do not work.

Fix directions (one to pick, not a survey): do not source this rail from a logic pin pump. Take VARM from a DC rail (battery or a regulator at 5 V or more) through an LDO or a small boost, and keep the "pump present" signal as a separate, low-load check (a tiny pump output, rectified, read by a comparator, if a pulse-train-alive check is the real intent). If a pump stays, stack it on a DC rail and recompute, and cut the load: 8 mA from a 100 nF pump is the cause of 0.8 V of droop. The pump is the wrong source for an 8 mA load.

### F2 BUG: the simulation proves nothing about the real rail (V_ARM = 4.5 constant)

- `system.py` sets `V_ARM = 4.5` and uses it as the supply of the comparator and reference models. All 14 scenarios, the over-voltage cut and the interlock-holds-FIRE-off results therefore assume a rail the circuit cannot produce (F1: at most 2.66 V, about 1.54 V loaded).
- None of the three sim files (system.py, charger.py, divider.py) models the pump, the diodes or the load. charger.py and divider.py presumably also take 2.5 V as given.
- "PASS, 14 scenarios" is evidence about the sim, not the board. This is the same failure the skill records: a stage driven from an ideal source says nothing about what drives it.

Fix: replace the constant with a model of the pump (Thevenin fit or part-level deck checked at 3 or 4 loads, at -40 C, 25 C and hot, at low logic supply), feed U8 and U9 their derived supply, and add scenarios where VARM is below 2.7 V and between 2.7 and 3.5 V. Show that FIRE stays off and the charger is cut in those states.

### F3 BUG: the draft review text gives "verified" for 9.1 and 9.2 without a derivation

Neither the loaded minimum VARM nor the minimum of the parts it feeds appears anywhere in the case. A rail-by-rail table (source, loaded minimum, each consumer's minimum, margin) is missing. Without it the status "verified" is unsupported. Replace the text with the F1 numbers and re-open 9.1 and 9.2.

### F4 RISK: PA8 drive current and pin limits

The pump draws an average of 8 mA from the pin through C30 (charge per cycle is 8 mA / 100 kHz = 80 nC), so peak current during the edges is higher than 8 mA, and output swing under that load sags below 3.3 V (an extra drop of tens to hundreds of mV for a typical MCU GPIO at 8 mA or more, not quoted in the case, so this is unchecked). It also loads the same pin that is the only source of "armed", and the MCU's pin current rating was not given. Check the MCU's per-pin and total sink and source limits and the output resistance, or put a buffer in front of C30.

### F5 RISK: failure behaviour of the ARM signal when the PWM stops or sticks high

- If PWM stops low, C30 no longer pumps and VARM decays: fail-safe, good.
- If PA8 sticks high or the firmware drops into a debugger halt with the pin held, DC does not pass C30, so the rail also decays: good. This is a favourable property of the AC-coupled pump and should be kept in whatever replaces it.
- Not shown: what U8's output state is when VARM is below its minimum supply (undefined output on many comparators). The interlock must be defined for VARM below U8 min, not only "VARM absent". It must be a pull-down on the enable, not a floating output. The case does not show this.

### F6 RISK: U9 feed has no margin even at the nominal 4.5 V assumption

At the sim's own 4.5 V, bias is (4.5 - 2.5)/10k = 200 uA, 2x the minimum. That is acceptable only if 4.5 V is real. The 8 mA total load budget is also not stated per part (U8 plus U9). U9's 100 uA is only 1.25 % of 8 mA, so the 8 mA must be mostly U8 or something else not in the netlist. A comparator running at 8 mA is unusual; confirm what draws it (the case names only U8 and U9).

### F7 NOTE: netlist topology is correct for what it is

Checked and found correct: D10 (A to GND, K to PUMP) clamps the pump node at about -Vf; D11 (A to PUMP, K to VARM) steers charge to C31; C31 returns to GND; U8 and R90 hang off VARM; U9 K node joins R90.2 and U8.IN-, so VREF is the shunt reference node; U9.A and U8.GND are on GND. Diode orientation matches the standard single-stage pump. Pin and net names are consistent across the excerpt. This is an excerpt only: decoupling on U8 and U9 and the VCAP divider are not in it.

### F8 NOTE: ripple is not the problem

Ripple on C31 at 8 mA, 100 kHz, 1 uF is about 8 mA / (100e3 x 1e-6) = 0.08 V. This is small against the droop of 0.8 V on C30 and the 2 Vf loss. C31 is adequate. C30 (100 nF) is the undersized part. A larger C30 would help the droop (1 uF gives 0.08 V) but nothing cures the 2 Vf and swing ceiling of 3.3 - 2 Vf, so it is not a fix on its own.

## What I checked and found correct
- Netlist connectivity and diode direction (F7).
- C31 ripple (F8).
- U9 bias arithmetic at the sim's assumed 4.5 V (200 uA, passes only if the rail were real).
- Fail-safe on PWM loss (the AC-coupled pump decays).

## What I could not check
- The comparator's common-mode range against IN- at 2.5 V, the charger enable polarity, the VCAP divider values and the GPIO's drive specification (not in the case).
- Temperature corners (BAT54 Vf rises when cold, making F1 worse).
