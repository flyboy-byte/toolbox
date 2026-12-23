# Stage: layout checks review (KiCad 10.0.1). Reviewer: list findings.

## Scope
Question for this review: are the custom HV clearance rules proven to be enforced on this board? Voltage basis, creepage
and net-class membership were reviewed and signed off separately (section 4).

## Net classes (clearances, from the .kicad_pro)
Default 0.2 mm, MV 0.6 mm (V_RAIL, MVNODE, SCRK), HV 0.2 mm (VCAP, SW, HV_TRUNK). HV is left at 0.2 mm on purpose so
that only the custom rules enforce 1.25 mm; the HV nets sit at the same potential, so HV to HV needs no extra gap.

## Custom rules (board.kicad_dru)
```
(version 1)
(rule "HV to LV" (condition "A.hasNetclass('HV') && !B.hasNetclass('HV') && !B.hasNetclass('MV')") (constraint clearance (min 1.25mm)))
(rule "HV to MV" (condition "A.hasNetclass('HV') && B.hasNetclass('MV')") (constraint clearance (min 1.25mm)))
(rule "silk over pad" (severity warning) (constraint silk_clearance (min 0.2mm)))
```

## Rule fire log (checks/rules_fire.py: each case is a copy of the board at commit 9c41e07, same .kicad_pro and .kicad_dru
as the gate, sha256 recorded and equal, DRC run with --all-track-errors --refill-zones, only the listed result appears)
| Case | Violation made | Expected | Got |
|---|---|---|---|
| HV-LV track | LV track 1.20 mm from VCAP pad | 1 x "HV to LV" | 1 x "HV to LV" |
| HV-LV pass side | LV track 1.30 mm from VCAP pad | 0 | 0 |
| HV-LV via, zone | LV via, then LV zone edge, 1.20 mm from HV_TRUNK track | 1 x "HV to LV" each | 1 x each |
| HV-MV | SCRK track 1.20 mm from SW pad | 1 x "HV to MV" | 1 x "HV to MV" |
| HV-MV pass side | SCRK track 1.30 mm from SW pad | 0 | 0 |
| silk | ref text on pad | 1 x "silk over pad" | 1 x "silk over pad" |
| control | unmodified copy | 0 errors, 3 silk warnings | 0 errors, 3 silk warnings |

Gate DRC on commit 9c41e07 (same flags, all severities): 0 violations, 0 unconnected, 3 warnings (silk over the pads of
unfitted test points TP1-TP3, accepted in AUDIT.md).
Author's summary: "HV clearances enforced; each rule has a fire case."
