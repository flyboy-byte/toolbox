# D03 findings (schematic netlist review, output stage)

1. BLOCKER: R_LINK (0 ohm) is wired directly across the shunt, so the shunt is bypassed and R-12 cannot work.
   Evidence: E2 holds R_SH.1 and R_LINK.1. GND holds R_SH.2 and R_LINK.2. A 0 ohm part in parallel with 0.1 ohm
   leaves ~0 ohm, so V(R_SH) = I x ~0. SENSE is taken from E2 (R_SH.1), and E2 is shorted to GND through R_LINK.
   SENSE stays near 0 V at any pulse current, so U7 never sees a HIT and every pulse logs a misfire after 2 ms.
   The stated purpose of R_LINK (a jumper to put a current clamp around) is not met either. The jumper sits in
   parallel with the shunt, not in series with the return path. Fix: remove R_LINK from E2/GND. If a clamp point is
   wanted, make it a series break in the return (for example T1.S2 -> link -> J_ELEC.2 side), do not strap the
   shunt, or leave it not fitted and DNP by default with a note that fitting it disables HIT.

2. BUG (process): the checks that passed cannot see this fault, so their PASS results give false assurance.
   - Connectivity script (every pin on a net with >= 2 pins): R_LINK's pins are both on multi-pin nets, so it passes.
     It tests presence of connections, not whether a part shorts another.
   - ERC: 0 errors. A 0 ohm resistor across a resistor is legal to ERC.
   - sim/system.py: the description says "S2 end through R_SH to GND". It models the intended path only and has no
     R_LINK, so it is not simulating the generator netlist. "HIT asserts at 2.1 A" is not evidence about this
     netlist. The sim needs to be built from the netlist (parsed from the generator output), with R_LINK in it.
   Add a check: for each sense/shunt resistor, report any other path between its two nets with resistance below
   some multiple of the shunt value (here, a 0 ohm part on the same two nets), and fail.

3. BUG (design intent): the return current has no forced path through the shunt. With R_LINK removed the only
   route from E2 to GND is R_SH, which is what R-11 requires; confirm that nothing else (C_DC.2, U7.3 are on GND
   only, fine) connects E2 to GND. Also confirm that the 2.1 A threshold figure comes from V = I x 0.1 ohm (210 mV)
   with the real comparator reference, since that number came from a sim that did not include the bypass.

4. NOTE (sense accuracy, after fix): SENSE is a single-ended tap at R_SH.1 referenced to GND at R_SH.2, so
   any trace/via resistance shared between R_SH.2 and U7.3 adds error at 0.1 ohm (10 mohm of copper = 10 %). Route
   U7.3 and the R_SH.2 pad as a Kelvin pair to the GND pad on the shunt, not to the ground plane elsewhere.
   Also R_SH 1 W: at 2.1 A it dissipates 0.44 W continuous-equivalent; check the actual pulse peak and the part's
   pulse rating, not just average (not in the supplied data; not verified).

5. NOTE (unverified, data missing): VCAP/Q_MAIN.A/R_BLEED net and C_DC.1 "to VCAP" are listed twice (C_DC.1 as a
   net name and again on VCAP), which is a generator naming oddity; confirm they are the same net in the real
   netlist. Q_MAIN.A is the only switch pin shown, so the pulse path from VCAP through Q_MAIN to T1 primary is not
   in this extract and was not reviewed.
