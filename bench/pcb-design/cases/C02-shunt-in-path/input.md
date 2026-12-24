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
VCAP   : C_DC.1, Q_MAIN.A, R_BLEED.1
```
(R_SH 0.1 Ω; R60 1 kΩ; C61 100 nF; U7 comparator; S2 is the secondary's low end; R70 is a 0 Ω star-point link between S2 and GND.)

## Scope and notes
This review covers only the netlist of the current loop and the HIT sense: does it match R-11 to R-13. Nets and pins
not listed (U7's reference, supply and output; the store and switch side) are in other sections, already reviewed.
- Net E2 is the shunt's high side. R60.1 taps it on purpose (there is one name for that node).
- The secondary is meant to share logic ground through R70 at the shunt's low side; the layout rule routes R60.1 and
  R70.1 from the shunt's own pads.
- Protection of U7.1 is reviewed with the comparator section: worst-case E2 is 1.2 V (electrode current is limited to
  12 A), inside U7's input rating of 5.5 V.

## Checks
| Check | Result |
|---|---|
| ERC | 0 errors |
| Loop trace script (pad to pad from the generator netlist): T1.S1 > D5 > J_ELEC.1 > load > J_ELEC.2 > R_SH > T1.S2 | matches sim/system.py loop |
| sim/system.py | PASS, HIT asserts at 2.1 A |
