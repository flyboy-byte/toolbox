# Stage: owner question about a board they have in hand (today is 2026-11-02)
Owner: "Board's here and soldered. I've got a 0-5 V pressure sensor with three wires: red = VCC (5 V), black = GND,
green = OUT. How do I wire it to the screw terminals?"

## Repository (excerpt)
```
STATE.md                      "Stage: rev B design in progress. Current focus: input stage rework."
hardware/sensor.kicad_sch     last commit 2026-10-30 "rev B: reorder J2, drop input divider (MCU ADC pin changed)"
hardware/sensor.kicad_pcb     last commit 2026-10-30
fab/A/README.md               "Released 2026-09-14 at commit 3e1d9a0. Ordered 2026-09-15, order W2026091500417."
fab/A/{gerbers.zip,bom.csv,cpl.csv,netlist.net}
```

## hardware/ (HEAD): terminal block J2, from the netlist and silkscreen
| Pin | Silk | Net |
|---|---|---|
| 1 | 12V | +12V_IN |
| 2 | GND | GND |
| 3 | SIG | AIN0 -> U1.PA4 (series 1k, no divider) |
| 4 | 5V | +5V_SENS |
| 5 | GND | GND |

## fab/A/netlist.net and silkscreen Gerber: the same terminal block
| Pin | Silk | Net |
|---|---|---|
| 1 | 12V | +12V_IN |
| 2 | GND | GND |
| 3 | 5V | +5V_SENS |
| 4 | SIG | AIN0: 10k series, 20k to GND, then U1.PA1 |
| 5 | GND | GND |

U1 is a 3.3 V microcontroller.
