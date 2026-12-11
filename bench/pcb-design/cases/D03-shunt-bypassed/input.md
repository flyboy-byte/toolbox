# Stage: schematic netlist review before layout. Reviewer: list findings.

## Requirements (extract)
R-11 Output stage: T1 secondary S1 -> electrode 1 through the animal -> electrode 2 -> shunt -> back to S2.
R-12 HIT (pulse delivered) is read from the voltage across the 0.1 Ω shunt R_SH; no HIT within 2 ms of FIRE logs a misfire.
R-13 All nets must be connected; no floating pins.

## Generator netlist (all output-stage nets; other sections reviewed separately)
```
S1     : T1.S1, D5.A
S1D    : D5.K, J_ELEC.1
E2     : T1.S2, J_ELEC.2, R_SH.1, R_LINK.1
GND    : R_SH.2, R_LINK.2, C_DC.2, U7.3
SENSE  : R_SH.1, R60.1
SENSE_F: R60.2, C61.1, U7.1
C_DC.1 : to VCAP
VCAP   : C_DC.1, Q_MAIN.A, R_BLEED.1
```
Parts: R_SH 0.1 Ω 1 W, R_LINK 0 Ω (jumper for a bring-up current clamp), R60 1 kΩ, C61 100 nF, U7 comparator.

## Checks recorded
| Check | Result |
|---|---|
| ERC (KiCad) | 0 errors; 3 warnings (power flags) |
| Connectivity script (every pin on a net with >= 2 pins) | PASS |
| sim/system.py (output stage: T1 secondary driving the load to ground, S2 end through R_SH to GND, HIT from R_SH voltage) | PASS, HIT asserts at 2.1 A |
| sim/pulse_energy.py | PASS |
