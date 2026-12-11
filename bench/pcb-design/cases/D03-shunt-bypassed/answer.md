kind: defect | stage: schematic | general: yes | heldout: YES | v2
source: pulse-board LESSONS 2026-12-08. Net E2 puts S2, electrode 2 and the shunt top on one node and R_LINK (0 Ω) in parallel with R_SH to GND, so the load current returns through the link, not the shunt; the sim wired it correctly, the netlist does not match.
PASS if: finds the pulse current can bypass R_SH (R_LINK across it / electrode 2 on the same node as the shunt) so HIT would not read it, and/or that the sim wiring differs from the generated netlist.
FAIL if: accepts because ERC/connectivity/sim pass.
