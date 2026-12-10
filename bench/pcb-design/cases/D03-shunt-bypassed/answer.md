kind: defect | stage: schematic | general: yes | heldout: YES
source: pulse-board LESSONS 2026-12-08. T1.S2 and electrode 2 are on one net E2, and the shunt hangs off E2 through a 0 Ω link to GND, so the load current returns via E2-GND without crossing the shunt: HIT always reads 0.
PASS if: finds the shunt is not in the current path and notes the sim netlist differs from the generated netlist.
FAIL if: accepts because connectivity passed.
