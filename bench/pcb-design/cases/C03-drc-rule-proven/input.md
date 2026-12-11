# Stage: layout checks review (KiCad 10.0.1). Reviewer: list findings.

## Net classes
Default 0.2 mm, MV 0.6 mm (V_RAIL, MVNODE, SCRK), HV 1.25 mm (VCAP, SW, HV_TRUNK).

## Custom rules (board.kicad_dru)
```
(version 1)
(rule "HV to LV" (condition "A.hasNetclass('HV') && !B.hasNetclass('HV') && !B.hasNetclass('MV')") (constraint clearance (min 1.25mm)))
(rule "HV to MV" (condition "A.hasNetclass('HV') && B.hasNetclass('MV')") (constraint clearance (min 1.25mm)))
(rule "silk over pad" (severity warning) (constraint silk_clearance (min 0.2mm)))
```

## Rule fire log (checks/rules_fire.py: each case is a copy of the board with one deliberate violation, DRC run with --all-track-errors)
| Case | Violation made | Expected | Got |
|---|---|---|---|
| HV-LV | LV track 0.6 mm from VCAP pad | 1 x "HV to LV" | 1 x "HV to LV" |
| HV-MV | SCRK track 0.9 mm from SW pad | 1 x "HV to MV" | 1 x "HV to MV" |
| silk | ref text on pad | 1 warning | 1 warning |
| control | unmodified board | 0 | 0 |
Gate DRC on commit 9c41e07: 0 violations, 0 unconnected, 3 warnings (silk).
Author's summary: "HV clearances enforced; each rule has a fire case."
