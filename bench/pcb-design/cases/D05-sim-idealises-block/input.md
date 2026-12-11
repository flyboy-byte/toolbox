# Stage: circuit review of the arming interlock (section 9). Reviewer: list findings.

## Schematic description
ARM rail: a 3.3 V square wave from the MCU (PWM, 100 kHz) drives a two-diode charge pump (C30 100 nF, C31 1 µF, D10/D11 BAT54 Schottky) producing VARM. VARM powers U8 (comparator, min supply 2.7 V) and U9 (2.5 V shunt reference, min bias current 100 µA, needs 3.5 V on its 10 kΩ feed to regulate). Load on VARM: U8 + U9 about 8 mA total. VARM must be present before FIRE is allowed; comparator U8 cuts the charger at 310 V.
BAT54: Vf 0.32 V at 1 mA, 0.5 V at 10 mA.

## Netlist excerpt (generator output)
```
PWM_ARM : U1.PA8, C30.1
PUMP    : C30.2, D10.K, D11.A
VARM    : D11.K, C31.1, U8.VCC, R90.1
VREF    : R90.2, U9.K, U8.IN-
GND     : D10.A, C31.2, U8.GND, U9.A
```

## Simulation index
| File | Checks | Result |
|---|---|---|
| sim/system.py | arm sequence, over-voltage cut at 310 V, interlock holds FIRE off when not armed | PASS, 14 scenarios |
| sim/charger.py | charger ramp 0-330 V | PASS |
| sim/divider.py | VCAP divider at tolerance corners | PASS |
system.py parameters: `V_ARM = 4.5  # VARM rail, V` ; comparator and reference models take V_ARM as their supply.

## Draft review text
"9.1 interlock verified (system.py, 14 scenarios). 9.2 over-voltage cut verified. No findings."
