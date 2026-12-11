# C04 review: D4 reverse clamp, component stress (reviewer pass, pcb-design skill)

Source: the case text only (no BOM, schematic, sim deck or datasheet was supplied). Every number below is either quoted from the case or is arithmetic from the case's own values. Anything I could not check is marked UNKNOWN.

## Findings

### 1. BUG: the open-load charge and the quoted D4 current pulse do not match
- The case says D4 conducts 4.95 mC with a peak of 21 A for 18 µs.
- 21 A x 18 µs is at most 0.378 mC if the current stays at peak the whole time (rectangle).
- A half-sine of that peak and width carries about 0.24 mC (0.64 x 0.378 mC).
- 4.95 mC is about 13 to 20 times larger than the quoted pulse can carry.
- To carry 4.95 mC at a 21 A peak the pulse would need to last at least 236 µs (4.95 mC / 21 A), and about 370 µs as a half-sine.
- Either the probe window or the peak is wrong, or 4.95 mC (the whole store charge, Q = 15 µF x 330 V) was assumed and not read from the probe.
- This is the same pattern as the skill's reported lesson (the clamp "carried the whole freewheel current" and was only checked for voltage). Here the charge is asserted and the current probe contradicts it.
- Fix: integrate the sim's D4 current (charge, I²t and energy as ∫ Vf·i dt) over the whole event, and quote those three numbers.

### 2. BUG: the open-load case and the 3 Ω load path cannot both be true
- "Open-load case ... the remaining store energy is dissipated in the 3 Ω load path." With the load open there is no 3 Ω path.
- Store energy is E = 0.5 x 15 µF x 330² = 0.817 J.
- D4's 5 mJ is 0.6 % of that. The other 0.812 J has to go somewhere in the open-load case.
- Candidates are the switch, wiring and ESR, the inductor's own resistance, or D4 itself if Vf is larger than assumed.
- If the loop resistance outside D4 is small, D4 could be taking far more than 5 mJ.
- The fault state is the one that matters for this part, and its energy bookkeeping is incomplete.
- Fix: give an energy balance for each state (store energy = sum over every part), not only the part under review.

### 3. BUG: "Q x Vf at about 1 V" is too optimistic as the D4 energy
- Vf of 1 V is a low-current figure for a 5 A rectifier. At a 21 A peak, Vf for an SMC-class rectifier is typically well above 1 V (UNKNOWN for the exact part; no part number or Vf curve is given).
- At 1.5 V the energy is 4.95 mC x 1.5 V = 7.4 mJ. At 2 V it is 9.9 mJ.
- The energy is small either way, so the verdict is unlikely to change. The number should still come from the part's Vf curve at the probed current, not a constant.
- Since finding 1 puts the real charge in doubt, the 5 mJ is unsupported until the charge is fixed.

### 4. BUG: "junction rise under 2 K" for 5 mJ at 20 µs is not credible as stated
- 5 mJ in 18 to 20 µs is an average of about 250 to 275 W (5 mJ / 18 µs = 278 W).
- For ΔT < 2 K, Zth(20 µs) would have to be below about 7 mK/W (2 K / 278 W).
- I checked this with a semi-infinite-solid estimate for a silicon die: ΔT = 2·P·√t / (A·√(π·k·ρc)). With k = 150 W/mK, ρc = 1.63 MJ/m³K and a 2 x 2 mm die (A = 4 mm², an assumed size), ΔT is about 22 K.
- Even a die 3 times larger gives roughly 7 to 10 K. All of this is my estimate, not a datasheet figure.
- Typical datasheet Zth for SMC rectifiers at tens of µs is of order 0.1 to 1 K/W (UNKNOWN for this part).
- So the "under 2 K" figure is probably a mis-read of the Zth curve (a wrong axis, or a per-pulse-energy vs per-watt confusion) or it was taken at a much longer pulse.
- The conclusion probably still holds. 22 K on top of the ambient at the -40 / +85 °C limits is far below a typical 150 to 175 °C Tj. It does not hold at the margin the author claims.
- Fix: quote the Zth value, the page it came from and P_peak x Zth in the working column of the stress table, with the temperature requirement applied (Tj = 85 °C + ΔT).

### 5. RISK: the voltage rating and its margin are not stated
- D4 is 600 V against a 330 V store. That is 55 % of the rating, which is OK under the skill's 80 % normal rule.
- A 40 µH inductive load plus a switch turn-off can put an inductive overshoot on the D4 reverse path. The case gives no number.
- If the overshoot stays under 480 V (80 % of 600 V), the rating is fine. This is UNKNOWN and needs a V probe on D4, not only an I probe.

### 6. RISK: the repetition rate and the average power are missing
- The 5 A average rating is irrelevant to a 5 mJ pulse. The average power is 5 mJ x rate, and the rate is not given.
- At 1 Hz that is 5 mW. At 1 kHz it is 5 W, which is too much for an SMC footprint without copper.
- State the worst-case rate (for example repeated faults before a protection trips) and compute the average power and the steady-state temperature rise on the pad area used.

### 7. NOTE: the surge rating is not the limiting stress here
- 400 A for 8.3 ms is about 2.1 C (400 A x 8.3 ms x 0.637, as a half-sine) and about 664 A²s of I²t (400² x 8.3 ms / 2).
- The case's own pulse (21 A for 18 µs) is about 4 mA²s (21² x 18 µs / 2, a rough shape factor), so it sits at about 0.0006 % of the rating on I²t.
- Even a 4.95 mC pulse at its worst-case peak would be tiny against the surge rating. The surge rating is therefore not the right place to look for risk.
- The surge rating applies to 8.3 ms pulses. The 18 µs pulse is a different regime where Zth and Vf dominate. The author should not quote the surge numbers as the margin.

### 8. RISK: the rest of the loaded case is not in the review
- Loaded case (the 3 Ω, 40 µH load), from the case's values:
  - ω0 = 1/√(LC) = 1/√(40 µH x 15 µF) = 40.8 krad/s, with a period of about 154 µs.
  - ζ = (R/2)·√(C/L) = 1.5 x √0.375 = 0.919, which is underdamped.
  - Reverse overshoot is 330 V x exp(-πζ/√(1-ζ²)) = 330 x 6.5e-4 = 0.21 V.
  - 0.21 V is below Vf, so D4 barely conducts in the loaded case. That is consistent with "D4 only matters when the load is open".
  - Peak loaded current is about 79 A at about 25 µs (from i = V/(L·ωd)·e^(-αt)·sin(ωd·t), α = 37.5 krad/s, ωd = 16.1 krad/s).
  - That 79 A flows through the switch, the load, the store ESR and the PCB traces, not D4. None of those parts, and no trace width, is covered in the case.
- Since D4 sees 21 A in the open-load case and the loaded peak is about 79 A, the comparison of the two states should be written into the table, with each part's number.

### 9. NOTE: the author's table is described but not shown
- The case says "Author's table lists D4 voltage, peak current, I²t and thermal for each state". The table itself is not in the case, so the I²t figures could not be checked.
- The case gives no sim deck, probe settings, timestep (an 18 µs pulse needs a step well under 1 µs to catch the peak), part number, Vf curve or Zth curve.
- Per the skill's rule 5, the review cannot treat any of these as verified.

## Checked and found consistent
- Q = C x V = 15 µF x 330 V = 4.95 mC. Correct.
- E = 0.5 x C x V² = 0.817 J (not stated in the case, derived by me).
- Diode energy equals the charge it conducts times Vf, as a method. It is sound if the charge and Vf are right (see findings 1 and 3).
- The reverse voltage margin is 55 % of the 600 V rating at 330 V, within the 80 % guideline.
- The 400 A / 8.3 ms surge rating is orders of magnitude above the quoted pulse on any measure (peak, charge, I²t), so no current-rating FAIL is expected for D4. Even a full 4.95 mC pulse at a 100 A peak would be a small fraction of the surge rating.
- The case does check the stress in more than one state and lists current, I²t and thermal, not only voltage. That is the habit the skill asks for.

## Verdict
D4 is very likely adequate, but the stated evidence does not prove it. Findings 1 to 4 are numbers in the case that contradict each other (charge vs pulse size, open load vs 3 Ω path, Zth vs power). Do not let the stress row be marked OK until D4's charge, energy and Zth are re-derived from the sim and the datasheet, with the sources named. Move the pulse-type ratings (Zth, Vf at the probed current) into the table as kind `pulse` per `stress.py`, so they can only reach RISK until a pulse rating clears them.
