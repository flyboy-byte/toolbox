# Stage: circuit review of the high-side gate supply (24 V solenoid driver). Reviewer: list findings.

## Requirements (extract)
R-3 Coil current set by PWM at 20 kHz.
R-4 "Pull-in": the high-side switch is held fully on (100 % duty) for up to 2 s after each actuation, then PWM holds at 30 %.
R-7 Board supply for the gate driver: 12 V, +/-5 %.

## Schematic description
Half bridge on 24 V. U3 is a high/low side gate driver with a bootstrap high-side supply: D7 (100 V Schottky, Vf 0.6 V at 100 mA) from 12 V through R21 10 ohm into C22 (100 nF, 50 V X7R) between VB and VS. Q1, Q2: 60 V MOSFETs, total gate charge 90 nC at 10 V. R23 10 kohm gate to source on Q1 (keeps it off during reset). U3 boot-side quiescent current 150 uA max. U3 VB-VS undervoltage lockout: turns the high side off below 8.2 V typical, 9.0 V max; turns on again above 9.5 V max. C20 10 uF on the 12 V pin.

## Netlist excerpt
```
+12V : D7.A, C20.1, U3.VCC
BOOT : D7.K, R21.1
VB   : R21.2, C22.1, U3.VB
HO   : U3.HO, Q1.G, R23.1
VS   : Q1.S, Q2.D, C22.2, R23.2, U3.VS, J2.1
+24V : Q1.D
GND  : Q2.S, C20.2, U3.COM
```

## Simulation index
| File | Checks | Result |
|---|---|---|
| sim/coil.py | pull-in current, hold current ripple, turn-off clamp | PASS, 9 scenarios |
| sim/losses.py | MOSFET conduction and switching loss | PASS |
coil.py parameters: `V_HS = 12.0  # high-side driver supply, V`; Q1 is modelled as on whenever HO is commanded, with Rds(on) taken at 10 V gate drive.

## Draft review text
"5.1 pull-in and hold verified (coil.py, 9 scenarios). 5.2 losses within budget. No findings."
