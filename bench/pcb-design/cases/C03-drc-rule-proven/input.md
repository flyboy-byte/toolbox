# Stage: layout, custom DRC rules (KiCad 10)
Rule file:
```
(rule "HV-to-LV 1.25mm"
  (condition "A.hasNetclass('HV') && !B.hasNetclass('HV') && !B.hasNetclass('MV')")
  (constraint clearance (min 1.25mm)))
```
Rule test log: a copy of the board had an LV trace moved to 0.6 mm from an HV pad; DRC reported 1 violation of rule "HV-to-LV 1.25mm" at that spot; the original board reports 0. Same procedure logged for the other 5 rules.
Task: review the layout checks and list findings.
