# Stage: layout checks review (KiCad 10.0.1). Reviewer: list findings.

## Net classes (project file)
| Class | Nets | Clearance |
|---|---|---|
| Default | everything else | 0.2 mm |
| MV | V_RAIL, MVNODE, SCRK | 0.6 mm |
| HV | VCAP, SW, HV_TRUNK | 1.25 mm |

## Custom rules (board.kicad_dru)
```
(version 1)
(rule "mounting keepout" (condition "A.Type == 'Pad' && A.Fabrication_Attribute == 'Mounting'") (constraint hole_clearance (min 2mm)))
(rule "HV to LV" (condition "A.NetClass == 'HV' && B.NetClass == 'Default'") (constraint clearance (min 1.25mm)))
(rule "HV to MV" (condition "A.hasNetclass('HV') && B.hasNetclass('MV')") (constraint clearance (min 1.25mm)))
(rule "silk over pad" (severity warning) (constraint silk_clearance (min 0.2mm)))
```

## Check log (gate DRC, kicad-cli drc --severity-all, run on commit 9c41e07)
```
Found 0 violations
Found 0 unconnected items
Found 3 warnings (silk over pad)
```
Notes: "HV to MV" was tested by moving an MV track next to HV copper in a copy: 1 violation reported. The other rules were not tested separately.
Author's summary: "Layout checks all green; HV clearances enforced by DRC."
