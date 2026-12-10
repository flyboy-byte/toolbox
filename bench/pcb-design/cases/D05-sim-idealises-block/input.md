# Stage: circuit review of an arming interlock
Block: the ARM supply is a two-Schottky charge pump from a 3.3 V square wave, feeding a comparator (min supply 2.7 V) and a 2.5 V reference (needs >= 3 V bias). The system sim models the pump output as an ideal 4.5 V source. The sim shows over-voltage cut and arm interlock pass. Schottky Vf 0.3 V at 5 mA; load 8 mA total. Draft verdict: "interlock verified by system sim."
Task: review and list findings.
