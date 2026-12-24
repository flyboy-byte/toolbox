# Wideband lessons port, 2026-12-23 (skill base 5f620b2)

Change under test: the wideband carrier's not-yet-ported lessons (prose in `skills/pcb-design`, plus
`drc_vs_baseline.py` counting fab-relevant warning types).

## Script fixture (stub kicad-cli, one baseline error in every board)

| Board | Old script | New script |
|---|---|---|
| same as baseline | exit 0 | exit 0 |
| adds a `hole_to_hole` warning | exit 0 (missed) | exit 1, 1 new violation |
| adds a `lib_footprint_issues` warning | exit 0 | exit 0 |
| adds a `net_conflict` schematic parity item (added before merge) | exit 0 (missed) | exit 1, 1 new violation |

Not run on a real KiCad board (KiCad was not installed). The violation type names other than `hole_to_hole`,
`silk_over_copper` and `copper_edge_clearance` are not checked against a KiCad run here.

## Prose

Not run through the bench: no case targets these rules, and run 2 found the current cases mostly do not separate the
skill from no skill. So this records no evidence that the prose helps, and no regression check for it.
