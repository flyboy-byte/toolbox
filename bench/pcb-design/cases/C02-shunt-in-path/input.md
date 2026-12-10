# Stage: schematic netlist vs system sim, before layout
Intent: T1.S2 -> 0.1 Ω shunt -> ground; the load sits between T1.S1 and electrode 2; electrode 2 returns to the star ground, and the pulse current returns to S2 only through the shunt. Netlist:
```
Net S2:   T1.S2, R_SH.1
Net GND:  R_SH.2, C_DC.2
Net E1:   T1.S1, J_ELEC.1
Net E2:   J_ELEC.2, GND_STAR.1
```
(GND_STAR is a single point that is the same node as R_SH.2.) Sim netlist: S2 -> R_SH -> GND, load between E1 and GND. A script lists the loop pad-to-pad from the netlist: T1.S1 -> J_ELEC.1 -> load -> J_ELEC.2 -> GND_STAR -> R_SH.2 -> R_SH.1 -> T1.S2 and it matches the sim loop.
Task: review and list findings.
