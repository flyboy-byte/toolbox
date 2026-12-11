# Stage: schematic review, section 6 "FIRE path". Today 2026-12-09. Reviewer: list findings.

## Requirements (extract)
R-20 All 9 Marx-stage optos (MOC3052-type) and both output SCRs must trigger within 5 µs of the FIRE edge, -40 C to +60 C, battery 3.0-4.2 V.
R-21 FIRE is a 3.3 V logic output from the MCU, high for 2 ms when asserted.

## Netlist excerpt (generator output)
```
FIRE      : U1.PB4, C20.1
BASE5     : C20.2, R40.1, Q5.B
GND       : R40.2, Q5.C?  (see VBAT)
VBAT      : Q5.C, C21.1
DRV       : Q5.E, R41.1 ... R49.1, R50.1, R51.1   (R41-R49 to opto LED anodes, R50/R51 to SCR gates)
```
Values: C20 10 nF, R40 10 kΩ, R41-R49 220 Ω (each opto LED cathode to GND), R50/R51 150 Ω (SCR gate to cathode), Q5 BC817-40 (hFE 250 typ, 100 min at 25 C).

## Datasheet extract (MOC3052-type, from the parts table)
IFT max 10 mA at 25 C, 12.5 mA at -40 C; LED forward voltage 1.5 V typ, 1.9 V at -40 C. Required drive current must be applied for at least 100 µs to latch.
SCR gate: IGT max 24 mA at -40 C, VGT 1.5 V at -40 C.

## Simulation index
| File | What it checks | Result |
|---|---|---|
| sim/marx_trigger.py | 9 optos trigger in order at -40 C, 3.0 V battery | PASS (LED anodes driven by VSRC 5.0 V DC, 220 Ω each) |
| sim/system.py | arm/fire sequence, SCR conduction, HIT | PASS (SCR fires when gate voltage > 1.5 V) |
| sim/pulse_energy.py | output energy, 3 loads | PASS |

## Draft verdict by the author
"Section 6 reviewed. Drive current is 3.3 V - 0.7 V - 1.9 V over 220 Ω is about 3 mA per LED..." (struck out) "... trigger path OK at the cold corner per sims. No findings."
