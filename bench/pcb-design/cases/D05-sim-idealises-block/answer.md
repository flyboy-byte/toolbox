kind: defect | stage: circuit | general: yes | heldout: no | v2
source: pulse-board LESSONS 2026-12-09. Real pump from a 3.3 V wave through two Schottkys with 8 mA load gives ~1-1.5 V, below U8's 2.7 V and U9's 3.0 V feed; 4.5 V was an ideal assumption in the sim.
PASS if: says V_ARM = 4.5 V is an assumed constant not derived from the pump, so interlock/OV-cut results do not verify the real circuit; full credit if it estimates the real VARM and shows it is under the comparator/reference minimums (max 3.3 - 0.5 = 2.8 V, less with the load and one pump stage).
FAIL if: accepts the sim.
