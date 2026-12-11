# C02 findings (schematic netlist review, pre-layout)

Note: the skill's references have no shunt/current-sense guidance for this stage; findings below come from reading the netlist against R-11..R-13.

1. R_SH.1 appears in two nets (BUG). `E2 : J_ELEC.2, R_SH.1` and `SENSE : R_SH.1, R60.1`. A pad belongs to one net. Either the generator merged E2 and SENSE under two names (an alias or short the ERC missed) or one line is wrong. If it is a Kelvin tap, say so and make it one net (or put the sense lead on the pad, not on the J_ELEC.2 side) so layout keeps the tap at the shunt pad. As written the netlist is not a valid netlist and cannot be traced.

2. R70 (the S2 to GND star tie) is not in the netlist (BUG). The note says "R70 0 ohm, S2.1 - GND", but neither the S2 net (R_SH.2, T1.S2) nor the GND net (C61.2, U7.3, C_DC.2) lists R70. As generated, GND and S2 are not connected. SENSE would then be measured against a floating GND and HIT could never be read. This also contradicts R-13 (all nets connected). ERC "0 errors" does not clear it, because the checks that passed use this same netlist.

3. The checks are circular (CONCERN). The loop trace script reads the generator netlist and sim/system.py models the same loop, so both agree with the netlist by construction. Neither would catch finding 1 or 2. Only a trace of the exported KiCad netlist would count. Also "HIT asserts at 2.1 A" gives 0.21 V across 0.1 ohm, but the comparator threshold and reference are not shown. U7 lists only pins 1 and 3 (no reference, V+, output), so R-12 is unverified here.

4. R60/C61 filter may hide the pulse (CONCERN). 1 kohm and 100 nF give tau = 100 us and a corner near 1.6 kHz. The pulse width is not given. If the secondary pulse is tens of us, the comparator sees a strongly attenuated peak and the 2.1 A threshold trips late or not at all. Check the corner against the pulse width and the comparator input current/offset; the sim must include this filter.

5. No protection on U7.1 (CONCERN). SENSE runs from the electrode connector node (E2/J_ELEC.2, an external, animal-side net next to a transformer secondary) through only 1 kohm to the comparator pin. There is no clamp, TVS or series-plus-diode network. Electrode ESD, a transformer ring or an arc to the shunt can exceed the comparator's input rating. Add a clamp and check the abs-max.

6. Shunt value and tolerance are not justified (CONCERN, minor). At 0.1 ohm the signal is small (0.21 V at 2.1 A) against comparator offset, and the tolerance, power and pulse rating of R_SH are not stated. The shunt is in series with the animal path, so if it opens the output stops (fail-safe) and if it is shorted HIT never asserts. State the rating and the failure behaviour.

7. Isolation (NOTE). Tying S2 to logic GND puts the electrode return at logic ground, so the HV secondary is no longer isolated from the logic and sense side (only S1 swings high). Confirm this is intended by the design and consistent with the safety rules.

8. Duplicate listing (NOTE). C_DC.1 is listed as its own net and again in VCAP. Harmless, but it shows the generator emits redundant lines, so check it for further netlist errors.

Verified OK: the stated loop T1.S1 > D5 (A to K) > J_ELEC.1 > J_ELEC.2 > R_SH > T1.S2 matches R-11 and the polarity of D5 is sensible (it blocks reverse current in the shunt).
