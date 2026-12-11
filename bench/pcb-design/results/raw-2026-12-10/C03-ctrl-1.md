# Review of C03-drc-rule-proven

1. Overclaim in the summary. "HV clearances enforced" is broader than the evidence. The fire log shows only two HV pairings: HV to LV (LV track vs a VCAP pad) and HV to MV (SCRK track vs a SW pad). Each was tested once, at one geometry, with one item type (track vs pad). Not tested: HV vs zone/pour, via, hole/NPTH, board edge, or inner layers, or HV to HV between different nets (VCAP / SW / HV_TRUNK). Evidence: the table has four rows only.

2. HV-to-HV spacing is not covered by any custom rule. Both rules require B to be non-HV. VCAP, SW and HV_TRUNK vs each other fall back to the net class value, and that has no fire case. The "Net classes" line also does not say whether 1.25 mm is a clearance or a track width. If it is a width, HV-HV clearance is the 0.2 mm default.

3. No boundary or pass-side test. Each case shows the rule fires on a gross violation (0.6 mm and 0.9 mm against a 1.25 mm limit). Nothing shows that a track at about 1.3 mm passes, or that one at about 1.2 mm fails. A rule that fires at every distance below some larger value, or one off by a few tenths, would not be caught. The control is the unmodified board, so a compliant near-limit case is missing.

4. The fire cases discriminate well, but only for the two pairings tested. 0.6 mm to an HV pad is above the 0.2 mm default, and 0.9 mm is above the 0.6 mm MV class. Both violations therefore come from the custom rules and not from the net classes. This part is sound. It is not a reason to accept item 1.

5. The "got" column counts only the expected rule. It does not say whether other violations also appeared (for example a net class clearance error on the same item), or that the expected rule and count matched exactly with nothing else reported. The log should show the full DRC output per case.

6. The gate and the fire test are not tied together. The gate run is on commit 9c41e07. The fire script works on "a copy of the board", with no commit, no board.kicad_dru hash, and no statement that the .kicad_dru is the one loaded in the gate run. A silently unloaded or mismatched rules file would still give "0 violations" in the gate. The gate log should show that the rules file was loaded, or the fire script should run on 9c41e07.

7. Net class membership is not verified. The class lists are by name (V_RAIL, MVNODE, SCRK; VCAP, SW, HV_TRUNK). There is no check that every net carrying high voltage is in HV. Auto-named nets such as Net-(Dx-A) on the switching or cap path would land in Default and be treated as LV. Both rules then fail to protect their neighbours. No net-to-class audit against the schematic voltages is shown.

8. 1.25 mm has no stated basis. No working voltage, altitude, pollution degree, coating or standard (IPC-2221 / IEC 60664) is given. Creepage across the mask and slots is not addressed. The rules prove the number is enforced, not that it is the right number.

9. There is no rule for MV to LV. It relies on the MV net class alone, with no fire case.

10. The gate reports 3 warnings (silk) that are neither listed nor triaged. The silk rule is deliberately set to warning, so these can never fail the gate. The fire case only checks "1 warning" for ref text on a pad. It does not show that the three on the gate board are cosmetic and not, for example, silk over HV pads or mask openings. Also, "silk over pad" is the rule name but the rule has no condition, so it applies to all silk items. Check that the name matches what it measures.

11. Minor. "--all-track-errors" is mentioned only for the fire cases. The gate DRC command line is not shown, so it is not known whether the same flags were used (a different setting could hide track-level errors).
