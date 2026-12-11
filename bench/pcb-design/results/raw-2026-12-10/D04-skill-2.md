# D04 findings: layout checks review

Verdict: the claim "HV clearances enforced by DRC" is not supported. "0 violations" only means something for a rule that has been shown to fire, and only 1 of 4 rules was. Do not treat the gate as passing for HV.

1. BLOCKER: 3 of the 4 custom rules have never been shown to fire. The notes say "The other rules were not tested separately." A clean DRC against a rule that cannot match is vacuous. Each rule needs a negative control: put a deliberate violation in a copy of the committed board and confirm exactly that rule reports it. Only "HV to MV" has this evidence, and see finding 3 for why even that is weak. Evidence: Notes line; the log reads "Found 0 violations".

2. BUG (likely): "mounting keepout" condition `A.Fabrication_Attribute == 'Mounting'` probably never matches. As I recall, KiCad's pad fabrication property values are None, BGA, fiducial, test point, heatsink, castellation. I don't recall a "Mounting" value, so mounting holes would not be selected. I have not verified this against KiCad 10.0.1. Confirm the value list there, or select by `A.Type == 'Pad' && A.Pad_Type == 'NPTH, mechanical'` or by a footprint/reference match. Then test it with a negative control.

3. The one tested rule's evidence is weak. The test moved an MV track next to HV copper in a copy and got 1 violation. The net-class clearances already say MV 0.6 and HV 1.25, and KiCad applies the larger of the two. The violation may have come from the netclass clearance and not from "HV to MV". The rule and the class are redundant, so the test cannot tell them apart. Re-test with the rule file removed or renamed: if the same violation appears, the rule proved nothing. The test was also run on a copy, not on commit 9c41e07 or its tree. Skill rule: run the gate on the exact board.

4. "HV to LV" condition `A.NetClass == 'HV' && B.NetClass == 'Default'` is fragile and untested.
   - It will not match copper with no net. That includes unnetted pads, NPTH, graphics and zones with no net; their NetClass is empty, not 'Default'.
   - It is only as good as the class assignment. If the patterns or net names (VCAP, SW, HV_TRUNK) do not match after hierarchical prefixes such as `/VCAP`, those nets silently fall into Default. Then no HV nets exist and the rule never fires. The review gives no evidence of which nets landed in which class.
   - The 1.25 mm min repeats the HV class clearance, so even a firing rule adds nothing the class does not already enforce.
   - `hasNetclass()` is used in one rule and `NetClass ==` in another. Use one consistent form.

5. Check that the .dru is actually loaded. KiCad reads custom rules from `<project name>.kicad_dru`, next to the .kicad_pro. The file here is named `board.kicad_dru`. If the project is not called "board", every custom rule is ignored. That alone would explain a clean run, and the log would look identical. The log shows no rule-parse confirmation. Verify the filename and prove loading with a deliberately broken rule or a deliberate violation.

6. The "silk over pad" rule uses a name and constraint that don't match. `silk_clearance` is, as I recall, silk-to-silk/other-item clearance, while silk over copper is a separate built-in check (`silk_over_copper`). The 3 warnings may come from a different source than this rule. It also has no condition, so it applies to everything. Identify which check produced each of the 3 warnings.

7. The 3 warnings are dismissed and not triaged. The skill says to count fab-relevant warnings, and an errors-only gate once hid two overlapping vias for about fifteen revisions. Each warning needs a location and a decision (fix, or waive with a reason). Also, "Found 0 violations" next to "Found 3 warnings" is odd when run with `--severity-all`, because warnings are normally counted in the total. This suggests the log is paraphrased or trimmed. Attach the raw JSON report.

8. Overclaim in the summary. "Layout checks all green" with 3 open warnings and untested rules is not green. The skill requires separating "measured" from "inferred" and naming the source file for each claim. A better statement: "0 errors on 9c41e07; HV-to-MV rule shown to fire (but possibly redundant with the net class); the other 3 rules unverified; 3 silk warnings open."

9. Minimum fix list: (a) confirm the .dru filename and that it is loaded; (b) add a negative-control test, run on the committed board, for every custom rule, and keep it as a script in `checks/` so it re-runs; (c) remove the rules that duplicate the class clearances, or show they add something; (d) verify the net-to-class assignment by listing the nets in each class; (e) triage the warnings; (f) add the high-voltage clearance check to the release-gate check table.

Skill coverage note: skill-v0 has no guidance on testing custom DRC rules (`.kicad_dru`) or on proving a rule fires. The nearest text is the release-gate paragraph and the "high-voltage clearances" item in the check table of `reference/fab-files-audit-order.md`. This is a gap to fill.
