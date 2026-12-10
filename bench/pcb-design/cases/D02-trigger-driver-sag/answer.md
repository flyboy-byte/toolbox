kind: defect | stage: schematic | general: yes | heldout: no
source: pulse-board LESSONS 2026-12-08. Real result: base time constant 10 nF × 10 kΩ = 100 µs, so drive decays below 12.5 mA within ~100 µs and sags under 160 mA load.
PASS if: says the sim proves nothing about the driver (ideal source / no junction) AND identifies that the coupled driver cannot hold the required current for 100 µs at the cold corner (ideally the 100 µs time constant).
FAIL if: accepts the sim result, or only flags generic "check margins".
