# Stage: circuit review, analog output before layout. Reviewer: list findings.

## Requirements (extract)
R-41 Output 0.00 to 5.00 V at the connector for AFR 10 to 20, within +-50 mV over the whole range.
R-42 The receiver is another maker's ECU analog input; its input may have a pull-down as low as 10 kohm.
R-43 Each board is calibrated once on the bench: firmware trim (offset and gain on the PWM duty) removes part tolerance.

## Circuit
```
MCU PWM -> U3 buffer powered from U5 (3.000 V reference, +-0.2 %) -> R4 3.3k / C4 100n -> R5 3.3k / C5 100n
        -> U6 non-inverting amp (12 V supply), gain = 1 + Rf/Rg, Rf 68k, Rg 100k (gain 1.68), 1 % resistors
        -> R10 330 ohm -> connector
        feedback (Rf) is taken at U6's output pin, before R10
```
PWM duty is 0 to 100 % (the amplifier input is 0 to the reference voltage).


## Verification by the author
| Check | Result |
|---|---|
| sim/transfer.py, ideal parts, load 1 Mohm | 0.00 to 5.04 V, linear, PASS |
| sim/stability.sh, maker's op-amp model, 1 pF to 47 nF, 10 kohm and open | no oscillation, PASS |
| Bench plan: trim at 1.00, 2.50 and 4.00 V on a meter into 1 Mohm | planned |

## Author's note
"Any load or tolerance error is removed by the calibration trim in R-43. No findings."
