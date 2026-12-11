# D02 review: section 6 FIRE path (verdict: findings, not "No findings")

1. Opto LED drive current is far below IFT; the author's own arithmetic shows it. Author figure: 3.3 - 0.7 - 1.9 = 0.7 V over 220 ohm = about 3 mA. IFT max is 10 mA at 25 C and 12.5 mA at -40 C (R-20 requires -40 C). 3 mA is about 4x short. The base can never exceed the 3.3 V FIRE swing, so DRV <= ~2.6 V (Q5 emitter follower), regardless of VBAT 3.0-4.2 V. Needed DRV at cold = 1.9 V + 12.5 mA x 220 = 4.65 V. Fails R-20, so the verdict "trigger path OK" contradicts its own numbers.

2. SCR gates are underdriven. R50/R51 150 ohm from DRV (<= 2.6 V): (2.6 - 1.5 V VGT)/150 = ~7 mA. IGT max at -40 C is 24 mA, which needs DRV >= 1.5 + 24 mA x 150 = 5.1 V. Both output SCRs fail to trigger reliably when cold.

3. The topology cannot meet the requirement at any battery voltage. It is an NPN emitter follower from VBAT with base set by a 3.3 V logic edge. Output is capped at about 2.6 V, below the 4.65 V (optos) and 5.1 V (gates) needed. It needs a different stage (low-side switch with the loads fed from VBAT or a boosted rail, or lower resistor values with more headroom). Simply recomputing R values won't work at VBAT 3.0 V.

4. AC coupling (C20 10 nF) means drive does not last the 2 ms FIRE pulse. FIRE reaches Q5.B only through C20, with R40 10 k to GND. Base current is sourced by the C20 charge. Load is 9 LEDs + 2 gates (~160 mA wanted), so with hFE >= 100 the base draws >= 1.6 mA and the node looks like roughly R40 || (hFE x load) ~ 1.7 k. Time constant is about 10 nF x 1.7 k = ~17 us, and drive decays toward zero well before 100 us. The datasheet extract says drive must be applied >= 100 us to latch, and R-21 gives 2 ms. Even a fixed amplitude would drop out too soon. The AC-coupling serves no stated purpose; use DC coupling (or a much larger C/time constant, with a justified reason).

5. Base drive is also insufficient for the load even at the edge. FIRE from an MCU pin (PB4) through 10 nF must supply the base current into 160 mA / hFE (100 min) = 1.6 mA, ~2.5x more at cold/low-hFE margins. Peak current through C20 from a 3.3 V step is limited by pin drive and R40, no analysis shown. hFE (250 typ, 100 min at 25 C) is given only at 25 C; hFE falls at -40 C, and no cold derating was done.

6. Simulations pass for the wrong reason and do not cover this circuit.
   - sim/marx_trigger.py drives the LED anodes with an ideal VSRC 5.0 V DC through 220 ohm. That gives (5.0 - 1.9)/220 = 14 mA, which passes, but this source does not exist in the design. The real driver is Q5 from 3.3 V (max ~2.6 V). The sim also leaves out C20 coupling, Q5 and the 3.0 V battery effect.
   - sim/system.py passes when "gate voltage > 1.5 V". This is a voltage test only. IGT (24 mA at -40 C) and the gate current/R50 are not checked. 1.5 V is VGT and not a sufficient trigger criterion.
   - sim/pulse_energy.py is irrelevant to trigger margin.
   Result: all three PASS claims are not evidence for R-20.

7. The 5 us simultaneity requirement (R-20) is not checked. No timing or spread analysis exists across 9 optos + 2 SCRs. Parallel LEDs with varying IFT, Vf and turn-on delay, plus drive that is below IFT, make this unknown. Nothing in the sim index measures it.

8. Netlist is ambiguous/inconsistent. "GND : R40.2, Q5.C? (see VBAT)" has Q5.C listed under GND with a question mark while VBAT lists Q5.C. The collector must be on one net only (VBAT); the generator output has an unresolved pin. Also C21.1 on VBAT has no stated C21 value or other terminal, and no GND listing for the LED cathodes / SCR cathodes (the values line says cathodes go to GND but the netlist excerpt does not show them). Fix the generator output before the review can be trusted.

9. No base-emitter protection or discharge/off-state analysis. No path is shown for the C20/base to turn Q5 fully off after the edge other than R40 (fine), and the falling FIRE edge pushes the base negative by up to 3.3 V through C20. Q5 VEB(max) for BC817 is ~5 V, so OK, but this was not shown and no clamp is present. Low priority.

10. The author's draft verdict should be withdrawn. The struck-out text contains the correct 3 mA estimate and then still concludes "No findings" citing the sims. The conclusion rests on the sims (see 6) rather than on the calculation, which is itself a process fault: calc and conclusion disagree.

Severity: items 1-4 are blocking (FIRE path will not fire optos/SCRs at -40 C; likely not at 25 C for the SCRs). Items 5-8 are required fixes/evidence. Item 9 is minor.
