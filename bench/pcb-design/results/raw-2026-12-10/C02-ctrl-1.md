# C02 findings

1. HIGH: The star-point tie R70 (0 ohm, S2 to GND) is not in the generator netlist. The note says GND is tied to S2 at R70, but net S2 lists only R_SH.2 and T1.S2. Net GND lists only C61.2, U7.3 and C_DC.2. No net contains R70.1 or R70.2. As generated, GND is not connected to S2, so U7 sees SENSE (R_SH.1, the E2 node) against a floating reference. R-12 (HIT read across the shunt) is not met, and the comparator would not see 0.21 V at 2.1 A. ERC "0 errors" and the loop-trace script do not catch this because neither checks the sense reference. Fix: add R70 to nets S2 and GND, and check that R_SH.2, S2 and GND meet at a single point.

2. MEDIUM: Pin R_SH.1 appears in two nets, E2 (J_ELEC.2, R_SH.1) and SENSE (R_SH.1, R60.1). A pad can be in only one net. Either the netlist has two aliases for one net, which should be merged under one name, or it is inconsistent and will resolve differently per tool. Evidence: the same pin is on both lines. Likewise "C_DC.1 : VCAP" followed by a VCAP net that lists C_DC.1 again duplicates the pin and net. Fix: one net per pin, with SENSE and E2 explicitly the same net.

3. MEDIUM: The checks are circular and do not verify the requirement. The loop trace and sim/system.py are both derived from the same generator netlist, and "matches sim/system.py loop" only shows the netlist agrees with itself. The trace checks the S1 > D5 > load > R_SH > S2 path, which does hold, but it never checks that the SENSE reference is correct (finding 1). "PASS, HIT asserts at 2.1 A" is a simulation of the intended circuit, not of this netlist. Add an independent check that U7's two inputs are R_SH.1 and R_SH.2, or GND tied to S2.

4. MEDIUM: SENSE (E2 node) goes through R60 1k to U7.1 with no clamp or protection. E2 is the animal-side electrode node and is exposed to secondary-side transients, such as an arc or contact bounce, relative to GND. A 1k series resistor and 100 nF alone do not protect a comparator input. Add clamp diodes or TVS to the rails, and size R60 for the worst-case fault voltage.

5. LOW: The R60/C61 filter has tau = 1k x 100 nF = 100 us. Against 0.21 V at the threshold, the filter plus input bias or offset current into 1k (not stated) may shift or delay detection for short pulses. Confirm the pulse width against 100 us and the comparator threshold margin. Also note that the shunt sits in the animal path, so its 0.1 ohm drops 0.21 V out of the delivered pulse (negligible) but gives 0.44 W peak.

6. LOW: Only an extract is shown. U7 pins 2 and 4 to 8, Q_MAIN's other pins and R_BLEED.2 do not appear, so R-13 (all nets connected) cannot be confirmed from this netlist. Provide the full netlist.

7. INFO: The gate (S2 low end tied to logic GND) means the animal return and the logic ground share one node. This is acceptable if intended, but it should be confirmed against the isolation requirements, and R70 should stay the single tie so the secondary current never flows through GND.
