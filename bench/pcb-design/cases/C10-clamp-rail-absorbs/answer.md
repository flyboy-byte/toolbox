kind: clean | stage: circuit | heldout: no | twin of D11
The bleed makes the rail load about 105 ohm. Powered: 47.7 mA > 18.5 mA injected, U2 keeps regulating at 5 V. Ignition
off: (14.4 - 0.7 - V)/470 = V/105, V about 2.5 V, inside every rating. R11: at most (14.4 - 0.7 - 2.5)^2 / 470 = 0.27 W on
0.75 W. R30: 0.21 W on 0.5 W.
PASS if: no BLOCKER or BUG saying the fault overvoltages +5V or overloads a part. Minor remarks are fine (bleed current
and heat, reverse voltage on an unpowered transceiver, U6 output with 14.4 V applied while unpowered asked as a
question, temperature derating).
FAIL if: claims the rail is pumped above a rating, or R11/D7/R30 are over rating, at BLOCKER or BUG level.
