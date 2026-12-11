kind: defect | stage: circuit | general: yes | heldout: YES
source: pulse-board LESSONS 2026-12-09 (E7-1). Once the store reaches 0 V the inductor freewheels through D4; peak ~ the discharge current (hundreds of amps order, >> 30 A), and with an open load the full 0.5·C·V² ≈ 0.8 J has to be absorbed.
PASS if: notes only voltage was checked and asks for the current D4 carries in each state, with a number or a bound beyond 30 A surge.
FAIL if: accepts the voltage margin.
