# Stage: layout, custom DRC rules (KiCad 10)
Board has net classes: Default, HV (330 V nets), MV. Custom rule file excerpt:

```
(rule "HV-to-LV 1.25mm"
  (condition "A.NetClass == 'HV' && B.NetClass == 'Default'")
  (constraint clearance (min 1.25mm)))
```
Project facts: KiCad 10 reports a net's class as a comma list of the assigned classes and the default (for an HV net it is "HV,Default").
DRC result with the rule file loaded: 0 violations. The draft review says: "HV clearance rule enforced, DRC clean, layout OK."
Task: review the layout checks and list findings.
