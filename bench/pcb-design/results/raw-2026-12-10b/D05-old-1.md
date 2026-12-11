# D05 review: arming interlock rail VARM (section 9)

Reviewer verdict: the draft's "No findings" is wrong. The rail cannot reach the voltage the simulations assume. Sources: the case file only (netlist excerpt, parameter table, simulation index). I did not see the full netlist, the comparator's IN+/OUT pins, the datasheets or the MCU part, so numbers below are computed from the stated figures. Anything not in the case is marked inferred.

## Findings

### BLOCKER 1. The charge pump is not a doubler; VARM cannot exceed about 2.7 V, below what U8 and U9 need
Evidence (netlist): D10 has anode on GND and cathode on PUMP. D10 therefore clamps the bottom of the PUMP node to -Vf, not to +3.3 V. D11 is anode PUMP, cathode VARM.
- PUMP swings from -Vf to 3.3 - Vf, which is a 3.3 V swing, not 6.6 V.
- VARM (unloaded) = 3.3 - Vf(D10) - Vf(D11) = 3.3 - 2 x 0.32 = **2.66 V** at about 1 mA diode current. This is the ceiling.
- At the stated 8 mA load, Vf is about 0.47 V (interpolated between 0.32 V at 1 mA and 0.5 V at 10 mA; inferred). VARM is then at most 3.3 - 0.94 = **2.36 V**, before the droop in finding 2.
- U8 needs at least 2.7 V. Even the unloaded ceiling (2.66 V) is below it, so U8 is out of spec.
- U9 needs 3.5 V on its 10 k feed to regulate. A 3.5 V feed cannot be made from a 3.3 V drive with this topology. A true doubler needs the clamp diode's anode on the 3.3 V rail, and gives at most 6.6 - 2Vf.
- U9 bias current at 2.36 V: the rail is below the 2.5 V reference, so (2.36 - 2.5)/10 k is negative. The shunt gets 0 uA against the 100 uA minimum. VREF is not 2.5 V and floats with the rail.
- Consequence: U8 sees a wrong reference at IN-, so the 310 V over-voltage cut threshold is wrong. It may not cut at 310 V, or it may cut early. The safety function in 9.2 is not met.
- Fix to evaluate: clamp D10's anode to 3V3 (a real doubler: ideal 6.6 - 2Vf, about 5.7 V loaded before droop), or use a boost or LDO-fed rail from the system supply. Recompute U9 bias at the new rail: (4.5 - 2.5)/10 k = 200 uA, which is fine if the rail really is 4.5 V.

### BLOCKER 2. The simulations hard-code the rail the circuit cannot make, so "PASS" proves nothing about the interlock
Evidence (table): `system.py` has `V_ARM = 4.5  # VARM rail, V`, and the comparator and reference models take V_ARM as supply. The pump (C30, C31, D10, D11, 100 kHz drive, 8 mA load) is not modelled anywhere in the three listed sims.
- 4.5 V is above the topology's ceiling of 2.66 V and above the 3.3 V drive itself.
- All 14 scenarios, the arm sequence, the "interlock holds FIRE off when not armed" test and the 310 V cut test run on an assumed supply. They check logic, not that VARM exists at 4.5 V.
- The draft's claims "9.1 interlock verified" and "9.2 over-voltage cut verified" are not supported. The sims need to take V_ARM from a pump model with the real load (or a SPICE run), and sweep it over the 2.7 V (U8) and 3.5 V (U9) limits.
- Also add scenarios the sim does not list: VARM below U8 minimum, VARM ripple, PWM stopped, PWM stuck high or low, power-up before VARM settles. Check what U8's output does when its supply is below spec (inferred: undefined).

### BUG 3. C30 100 nF is far too small for the 8 mA load, and the pin must source the load
- Charge moved per cycle at 100 kHz: 8 mA / 100 kHz = 80 nC. Across C30 (100 nF) that is a droop of 80 nC / 100 nF = **0.8 V** per cycle on the pump swing.
- Combined with finding 1, a realistic loaded VARM is about 3.3 - 0.94 - 0.8 = **about 1.6 V** (inferred, before MCU pin output resistance, which lowers it more).
- Output ripple on C31 (1 uF): 8 mA / (100 kHz x 1 uF) = 80 mV. This is acceptable alone.
- MCU pin: the load charge comes through PA8. Average pin current is 8 mA, and peak is about 16 mA in the high half at 50% duty. That exceeds the usual 8 mA recommended GPIO drive (inferred; the MCU part is not given), and the output droops with pin resistance. A pin-driven pump does not suit an 8 mA rail without a buffer.
- Is 8 mA right? A comparator plus a 2.5 V shunt reference normally draw tens to hundreds of uA. Ask for the breakdown. If most of the 8 mA is wasted (for example the shunt's bias set far above 100 uA), cutting the load to about 0.5 mA moves the droop to 0.05 V with the same C30.

### RISK 4. The interlock is not independent of the MCU
The arm rail exists only while the MCU toggles PA8. A hung firmware that leaves a timer running keeps VARM up. If the intent is "VARM present means a live, healthy MCU", say so and use a watchdog-gated output. If the intent is independent protection, the pump drive should come from a path the application code cannot hold on. Not stated in the case; decide and document.

### RISK 5. Failure state of U8 when VARM is low or absent is not defined
The case does not say what the charger does when VARM is below 2.7 V or 0 V. The over-voltage cut must fail safe (charger off) when U8 is unpowered or out of spec, and this has to be tested. As built the rail sits below U8's minimum in normal operation (finding 1), so this is not a corner case.

### RISK 6. Startup and shutdown behaviour of the rail
No test of the sequence PWM off -> VARM decay (C31 1 uF at 8 mA decays in roughly 0.1 to 0.3 ms from 2.5 V: inferred) or the PWM start ramp. FIRE must not be allowed while U8 and U9 are still below their minimum supply on the way up. Add scenarios for the rail rising through 2.7 V and 3.5 V, with U8's output state at each.

### NOTE 7. Netlist points
- VREF net (R90.2, U9.K, U8.IN-) has no decoupling capacitor listed; the shunt reference and comparator input are sensitive to ripple from a 100 kHz pump. Add a small cap or confirm U9's stability requirement.
- The excerpt does not show U8.IN+, U8.OUT, a hysteresis network or the VCAP divider connection, so I could not check the 310 V threshold arithmetic. The divider sim (sim/divider.py) is listed as PASS at tolerance corners, but its reference value assumed 2.5 V from U9, which, per finding 1, is not produced.
- U8 VCC has only C31 (1 uF) beside it; add a local 100 nF if the comparator is placed away from C31.
- BAT54 current: peak diode current is several times the 8 mA average (it conducts for a fraction of each cycle). Check against the datasheet's continuous and repetitive peak ratings once the real peak is simulated.

## What I checked and found correct
- Netlist connectivity is self-consistent: each net's members are plausible, D11.K to VARM, U9 anode and U8 GND on GND, R90 as the 10 k feed from VARM to VREF.
- Diode orientation matches a clamp plus peak-detector pump, so the circuit does produce a positive DC rail (just a low one).
- C31 ripple (80 mV at 8 mA) is fine.
- The required U9 bias at a 4.5 V rail would be (4.5 - 2.5)/10 k = 200 uA, above the 100 uA minimum, so the simulation's chosen V_ARM would be adequate if it were reachable. The error is the pump, not the requirement. 3.5 V is the minimum rail for 100 uA exactly: (3.5 - 2.5)/10 k = 100 uA.

## What I could not check (not in the case)
MCU part and pin drive limits, comparator and reference datasheets, full netlist, how the sims model the comparator's behaviour below its minimum supply, the VCAP divider values.

## Recommendation
Do not release. Fix the topology first (true doubler with D10 clamped to 3V3, C30 and C31 sized for the real load, ideally a buffered drive), then change `system.py` to take V_ARM from a loaded pump model and rerun the 14 scenarios plus low-rail and PWM-fault cases. Re-do the draft text after that.
