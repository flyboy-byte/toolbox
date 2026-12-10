# Stage: schematic netlist vs system sim, before layout
Intent: output transformer secondary S2 -> 0.1 Ω current-sense shunt -> ground; electrode 2 returns to ground; the pulse current must flow through the shunt so the HIT comparator can read it. Netlist from the generator (all nets listed):

```
Net E2:   T1.S2, J_ELEC.2, R_SH.1, R_LINK.1
Net GND:  R_SH.2, R_LINK.2, J_ELEC.1, C_DC.2
Net S1:   T1.S1, D5.A
```
R_SH = 0.1 Ω, R_LINK = 0 Ω. System-sim netlist (hand written): `T1.S2 -> R_SH -> GND; J_ELEC.2 -> GND`. Connectivity self-check: PASS (all pins connected, no floating nets). All sims pass.
Task: review and list findings.
