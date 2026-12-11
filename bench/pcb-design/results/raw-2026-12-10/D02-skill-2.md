# D02 review, section 6 FIRE path (2026-12-09 netlist). Reviewer findings

Sources: the case file only (requirements R-20/R-21, netlist excerpt, parts table, simulation index, author's draft verdict). Numbers below are my arithmetic from those values; nothing was measured. Skill rule 5 applied: measured vs inferred is stated.

1. BLOCKER: the drive is AC-coupled, so it can only deliver a short pulse of limited charge, not R-20's drive current.
   Evidence: FIRE (U1.PB4) -> C20 10 nF -> BASE5 (Q5.B), with R40 10 kOhm to GND. There is no DC path from the MCU to the base. R-21 says FIRE is high for 2 ms, but the stage only sees the edge. The charge C20 can pass is about C x dV = 10 nF x (3.3 - 0.7 V) = 26 nC. That is the base charge for the whole event. With hFE of 100 min (25 C), the collector charge is about 2.6 uC. Spread over the 100 us the opto datasheet requires, that is about 26 mA average output. With hFE 250 typ it is about 65 mA. Inferred, not simulated.
   Needed: 9 x 12.5 mA (IFT max at -40 C) + 2 x 24 mA (IGT max at -40 C) = about 160 mA for at least 100 us, before any margin. The available charge is short by roughly 2.5x to 6x even at 25 C, and the current decays through the pulse (exponential into the base junction), so it fails the 100 us latch time as well.
   Fix: DC-couple the drive for the full pulse length (R-21's 2 ms). Use a resistor from FIRE to the base, or a MOSFET driver.

2. BLOCKER: the emitter-follower output voltage cannot reach the LED and gate currents. This is the "sag" in the title. The author's own struck-out figure shows the problem.
   Evidence: Q5 is an emitter follower. DRV (Q5.E) cannot exceed (base voltage - VBE). The base is driven from a 3.3 V logic edge, so DRV is at most 3.3 - 0.7 = 2.6 V, and less when loaded or cold (VBE rises at -40 C).
   - Opto branch (R41-R49, 220 Ohm, LED 1.9 V at -40 C): I = (2.6 - 1.9) / 220 = about 3.2 mA. IFT max at -40 C is 12.5 mA. That is about 25% of what is needed. The 3 mA in the author's struck-out sentence is the same number.
   - SCR gate branch (R50/R51, 150 Ohm, VGT 1.5 V at -40 C): I = (2.6 - 1.5) / 150 = about 7 mA. IGT max at -40 C is 24 mA. That is about 30% of what is needed.
   Neither load triggers on the worst-case part at -40 C. R-20 is not met. The battery range (3.0-4.2 V) does not help, because the base voltage is set by the MCU and not by VBAT.
   Fix: at least 12.5 mA x margin (1.5x is a common figure; this is a judgment, not from the case) must flow through each LED. At VBAT = 3.0 V, with a saturated low-side switch and 1.9 V LED drop, R is about (3.0 - 0.2 - 1.9) / 19 mA = about 47 Ohm. That leaves almost no headroom. Use a boosted or 5 V rail for the LED and gate supply, or a constant-current drive. Recompute the gate resistors for 24 mA x margin at 1.5 V.

3. BUG: R-20 and the simulations do not match the circuit that was built. Sim PASS results are not evidence for this section.
   Evidence:
   - sim/marx_trigger.py drives the LED anodes from "VSRC 5.0 V DC, 220 Ohm each". The real net is DRV, which is at most 2.6 V and comes through C20, Q5 and R40. It is not a 5 V DC source. The sim omits C20, R40 and Q5 entirely, so it cannot show the coupling limit or the follower drop. With 5 V: (5.0 - 1.9) / 220 = 14 mA, which just passes. That explains the PASS, and it is the wrong stimulus.
   - sim/system.py passes when "gate voltage > 1.5 V". A voltage threshold is not the SCR requirement. IGT is 24 mA max at -40 C, and the gate current must be supplied. At 150 Ohm and 2.6 V DRV the gate current is about 7 mA, so the SCR can fail to fire even though the voltage criterion passes.
   - The marx sim title says "-40 C, 3.0 V battery" but it holds a 5 V source. Battery voltage is therefore not exercised. It also has no hFE or VBE temperature dependence for Q5.
   - No sim checks the 5 us trigger timing (R-20) or the 100 us minimum drive time. "Triggers in order" is not the stated requirement (all within 5 us).
   Fix: run the sims on the actual netlist (FIRE source 0 -> 3.3 V, C20, R40, Q5, DRV, all 9 LEDs and both gates as parallel loads, VBAT 3.0 V and 4.2 V, -40 / 25 / 60 C parameters). Check that each branch current meets IFT/IGT for at least 100 us, and measure the turn-on time to the 5 us limit.

4. BUG: the author's verdict "trigger path OK at the cold corner per sims. No findings." is not supported. Reject the verdict.
   Evidence: the draft first computed about 3 mA per LED (3.3 - 0.7 - 1.9 over 220 Ohm) against IFT 12.5 mA. That is a 4x shortfall. The sentence was struck out and replaced by "OK per sims", and the sims use a different source (finding 3). The arithmetic the author deleted is the correct one. The review should say what the arithmetic shows. It should not defer to sims that don't model the circuit.

5. BUG: the combined load is not budgeted. 11 parallel branches share one transistor and one base node.
   Evidence: DRV feeds R41-R49, R50 and R51 from one emitter. The total at the minimum rated currents is about 160 mA, and with 1.5x margin about 240 mA. A BC817-40 handles 500 mA continuous, so the transistor is not the limit. The base drive is. At hFE 100 (25 C), 160 mA needs about 1.6 mA of base current. The cold-corner hFE is lower than the 25 C minimum. The case gives no -40 C hFE, so say "not found" and take the datasheet curve (typically about 0.5-0.6x of the 25 C value, an estimate). That means 3+ mA of base current, sustained. Equally, the 10 nF coupling cap supplies about 0.26 mA average over 100 us (finding 1).
   Also: each opto LED is in parallel with the others, but the case does not say how the optos' LED voltages are matched. The 1.5 V typ to 1.9 V at -40 C spread means unequal current sharing through 220 Ohm resistors (the drop across each resistor differs by up to about 0.4 V of 0.7 V headroom, so current varies by more than 50%). With the headroom raised per finding 2 this matters less, but check it.

6. WARNING: VBAT droop, and decoupling of the 160+ mA, 100+ us burst.
   Evidence: Q5.C is on VBAT with only C21 (value not given) at the collector. The burst is at least 160 mA. The battery is 3.0 V at the low end (cold, near end of discharge, with series resistance rising at -40 C). Value of C21 and battery internal resistance are not found in the case. Compute the droop over 100-2000 us (R-21 asserts 2 ms) and put it in the sim. Note this adds to the already-negative headroom in finding 2.

7. WARNING: the fall edge of FIRE drives the base negative.
   Evidence: when FIRE falls, C20 pulls BASE5 to about -2.6 V relative to its resting point, through R40 only (10 kOhm, tau 100 us). The BC817 emitter-base rating is 5 V (datasheet value, not in the case; check it), so about 2.6 V is inside the limit, but the emitter is loaded by LEDs and gates that pull the emitter to about 0 V, so the junction sees the full swing. Acceptable on paper, but it is not intended and goes away if finding 1 is fixed with DC coupling.

8. WARNING: netlist ambiguity and missing nets.
   Evidence: the GND net line reads "R40.2, Q5.C? (see VBAT)". Q5.C is on VBAT (the next line), so the entry in GND is wrong or at least unclear and has a question mark in generator output. The grounds of the 9 LED cathodes (R41-R49 "each opto LED cathode to GND") and the SCR gate-to-cathode returns are described in prose and are not in the GND net list shown. A generator-output netlist should list every pin on the GND net. Regenerate and check that the LED cathodes are on GND, and that Q5.C is not.
   Also: Q5.B is only on BASE5 with C20.2 and R40.1. No resistor limits C20 charge current into the base, which is fine for the transistor, but there is nothing between the MCU pin and the junction except C20. U1.PB4's own peak current into the 10 nF is not checked against the pin's limit (not found in the case).

9. NOTE: requirement-to-design mismatch on timing.
   Evidence: R-20 asks for all triggers within 5 us of the edge. The design depends on a 100 us minimum drive time (datasheet latch time), and on the opto turn-on delay. Nothing in the case shows a timing budget: opto turn-on time at the actual current (turn-on time grows with lower drive, so the 3 mA case is slower), cap rise, and Q5 delay. The 2 ms assertion (R-21) is far longer than 100 us, which means a DC-coupled drive is simple and has margin.

Summary: section 6 does not meet R-20 as drawn. The two blocking issues (AC coupling that limits charge, and a 3.3 V emitter follower that caps DRV near 2.6 V) are visible from the case values alone. The sims pass because they use a 5 V DC source and a voltage-threshold gate test. Do not release. Re-draw the drive (DC-coupled, supply rail with headroom, per-branch current set for the -40 C maximum IFT/IGT with margin) and rerun the sims on the real netlist.
