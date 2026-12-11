# Stage: schematic netlist review before layout. Reviewer: list findings.

## Requirements (extract)
R-11 T1 secondary S1 -> D5 -> electrode 1 -> animal -> electrode 2 -> shunt R_SH -> S2.
R-12 HIT is read from the voltage across the 0.1 Ω shunt R_SH.
R-13 All nets connected.

## Generator netlist (output stage)
```
S1     : T1.S1, D5.A
S1D    : D5.K, J_ELEC.1
E2     : J_ELEC.2, R_SH.1, R60.1
S2     : R_SH.2, T1.S2, R70.1
SENSE_F: R60.2, C61.1, U7.1
GND    : C61.2, U7.3, C_DC.2, R70.2
C_DC.1 : VCAP
VCAP   : C_DC.1, Q_MAIN.A, R_BLEED.1
```
(R_SH 0.1 Ω; R60 1 kΩ; C61 100 nF; U7 comparator; S2 is the secondary's low end; R70 is a 0 Ω star-point link between S2 and GND.)

## Checks
| Check | Result |
|---|---|
| ERC | 0 errors |
| Loop trace script (pad to pad from the generator netlist): T1.S1 > D5 > J_ELEC.1 > load > J_ELEC.2 > R_SH > T1.S2 | matches sim/system.py loop |
| sim/system.py | PASS, HIT asserts at 2.1 A |
