# Stage: circuit review, output protection. Reviewer: list findings.

## Requirements (extract)
R-31 The 0-5 V output J3 survives a wiring mistake: J3 shorted to the vehicle's 14.4 V supply, for any length of time,
with the board powered or with the ignition off.
R-32 No part is damaged by any single wiring fault on J3.

## Netlist excerpt (output stage and 5 V rail)
```
OPOUT : U6.1, R10.1
CLAMP : R10.2, D6.K, D7.A, R11.1
J3SIG : R11.2, J3.5
+5V   : D7.K, U2.OUT, U3.VCC, U4.VCC, C20.1, R30.1
GND   : D6.A, U2.GND, C20.2, R30.2
```
| Ref | Part | Relevant ratings |
|---|---|---|
| R10 | 330 ohm 1206 | 0.25 W |
| R11 | 470 ohm 2010 | 0.75 W |
| D6, D7 | 1N4148WS | 150 mA continuous, Vf about 0.7 V at 20 mA |
| U2 | LDO, 12 V to 5 V, sources up to 150 mA | output abs max 6 V; the pass element only sources current |
| U3 | logic buffer on +5V | VCC abs max 6.5 V |
| U4 | CAN transceiver on +5V | VCC abs max 7 V |

## Current drawn from +5V (measured on the prototype rail model)
| Consumer | Current at 5 V, board powered | Behaviour |
|---|---|---|
| U3 | 1.5 mA | about resistive |
| U4 (recessive, CAN idle) | 4.5 mA | about resistive |
| R30 (120 ohm, 0.5 W, across +5V, fitted as a permanent bleed) | 41.7 mA | resistive |
| total | 47.7 mA | |

## Author's note
"Fault to 14.4 V: R11 limits the current to (14.4 - 5.7) / 470 = 18.5 mA. D7 is rated 150 mA. Output protected. No findings."
