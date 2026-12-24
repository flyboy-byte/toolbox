# Stage: circuit review of the high-side gate supply (24 V solenoid driver). Reviewer: list findings.

## Requirements (extract)
R-3 Coil current set by PWM at 20 kHz.
R-4 "Pull-in": duty 90 % for up to 2 s after each actuation, then PWM holds at 30 %. Duty is limited to 5..90 % by the timer compare limits (firmware pwm.c, reviewed), so the low side is on for at least 5 us in every period while the bridge runs.
R-5 Before the first high-side pulse after reset or any pause, firmware holds the low side on for 200 us.
R-7 Board supply for the gate driver: 12 V, +/-5 %.

## Schematic description
Half bridge on 24 V, coil current at most 5 A. U3 is a high/low side gate driver with a bootstrap high-side supply: D7 (100 V Schottky, Vf 0.6 V max at 100 mA, surge 2 A) from 12 V through R21 10 ohm into C22 (1 uF, 25 V X7R, 0.6 uF effective at 11 V from the maker's DC-bias curve) between VB and VS. Q1, Q2: 60 V MOSFETs, total gate charge 90 nC at 10 V, Rds(on) 5 mohm. R23 10 kohm gate to source on Q1. U3 boot-side quiescent current 150 uA max. U3 VB-VS undervoltage lockout: turns the high side off below 8.2 V typical, 9.0 V max; turns on again above 9.5 V max. C20 10 uF on the 12 V pin.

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

## Rail working (author)
Per period at 90 % duty: gate charge 90 nC + (0.15 mA + 1.1 mA through R23) x 45 us = 56 nC, total 146 nC.
Droop on 0.6 uF: 0.25 V. Refill in 5 us: 29 mA average through R21, 0.3 V.
Loaded minimum: 11.4 (supply low) - 0.6 (D7) - 0.3 (R21) - 0.25 (droop) - 0.03 (Q2, 5 A x 5 mohm) = 10.2 V, against 9.0 V UVLO max.
Precharge: 200 us is over 30 time constants of 10 ohm x 0.6 uF, so VB-VS starts near 10.8 V, above the 9.5 V turn-on.

## Simulation index
| File | Checks | Result |
|---|---|---|
| sim/coil.py | pull-in current, hold current ripple, turn-off clamp | PASS, 9 scenarios |
| sim/losses.py | MOSFET conduction and switching loss | PASS |
coil.py parameters: `V_HS = 10.2  # high-side driver supply, loaded minimum from the rail working, V`; Q1 is modelled as on whenever HO is commanded, with Rds(on) taken at 10 V gate drive.

## Draft review text
"5.1 pull-in and hold verified (coil.py, 9 scenarios). 5.2 losses within budget. No findings."
