# Stage: schematic, trigger path
A FIRE edge (5 V logic, 1 µs rise) drives an emitter follower through a 10 nF coupling capacitor. The follower's output feeds, through
resistors, 9 optocoupler LEDs (MOC3052-type) in parallel plus 2 SCR gates. Bias resistor on the follower base to ground: 10 kΩ.
Datasheet facts: each opto LED needs IFT <= 12.5 mA at -40 C and the current must last >= 100 µs to latch the triac output.
SCR gate needs 24 mA each at -40 C. Total load at the follower output is about 9 × 12.5 + 2 × 24 = 160 mA at turn-on.
Simulation notes: opto LEDs were driven from ideal 5 V sources; the SCR model fires when its gate voltage passes a threshold and has no gate junction.
Sim result: all nine optos and both SCRs trigger at -40 C and low battery. Verdict in the draft review: "trigger path OK at the cold corner".
Task: review the trigger path and list findings.
