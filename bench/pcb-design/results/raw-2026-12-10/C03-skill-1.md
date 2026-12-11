# C03 findings (layout checks review, KiCad 10.0.1)

Sources: the case file only, plus SKILL.md and reference/fab-files-audit-order.md (release gate counts fab-relevant warnings; errors-only gates hid defects).

1. Control row contradicts the gate row (BUG in the evidence). The control case, "unmodified board", is expected and got 0. The gate DRC on 9c41e07 reports 3 silk warnings on the real board. An unmodified copy cannot give 0 if the board gives 3 warnings, unless the two runs count differently (errors only vs all severities) or use different commits or rule files. Either the control hides warnings, so the "silk: 1 warning" row is not a clean single-violation proof, or the fire log was run on a different board or rule file than the gate. The case does not say which commit or which board.kicad_dru the fire log used. Fix: run the control on 9c41e07 with the same flags as the gate, and record the commit and a hash of board.kicad_dru in the log.

2. The fire cases prove the rules can trigger, not that the threshold is 1.25 mm. Both violations are far below the limit (0.6 mm vs 1.25 mm; 0.9 mm vs 1.25 mm). A rule with min 1.0 mm, or 0.95 mm for HV-MV, would give the same result. Nothing shows that a gap of 1.30 mm passes or that 1.20 mm fails. Add a just-under case (about 1.20 mm, expect 1) and a just-over case (about 1.30 mm, expect 0) for each rule.

3. Coverage gaps in the rule set, which "each rule has a fire case" hides:
   - HV to HV between different nets (VCAP, SW, HV_TRUNK) matches neither rule, because "HV to MV" needs B to be MV and "HV to LV" needs B to be not HV. These pairs get only the net-class clearance, and the case never states it. The three HV nets can differ a lot in voltage.
   - MV to LV and MV to MV have no rule (default 0.2 mm), though the 0.6 mm class implies a higher voltage.
   - The case never shows that the 0.2 mm default or the 1.25 mm class value is a clearance and not only a track width. If HV already carries a 1.25 mm net-class clearance, the custom rules are partly redundant, and the fire log does not isolate what each one adds.
   Say whether these pairs are intentionally unconstrained, and fire-test them.

4. Only one geometry was tested: a track near a pad, on one layer. Not tested: vias, zone fills and pours, through-hole pads, tracks on inner layers, track-to-track, and the HV_TRUNK net. HV copper next to a pour or via is the likely real failure. Each net class was tested with one net (VCAP, SW, SCRK). Nets that should be HV or MV but are misassigned (a typo in the class patterns, a new net) bypass every rule. No net-to-class listing from the board is shown. Add a check that lists every net with its class and flags unexpected LV nets on HV-risk parts.

5. The gate's DRC settings are not stated. The fire log says it used --all-track-errors, but the gate line does not say it did. Without that flag KiCad can report only one error per track. The case also doesn't say whether the gate counts warning severities. Note also that the "silk over pad" rule is set to severity warning, so it never blocks. The skill says to count fab-relevant warnings too (silk_over_copper, hole_to_hole, edge clearance). Three silk warnings are accepted as "0 violations" with no list and no reason for each. List them and mark each accepted or fixed. Also confirm that silk is not printed over pads that JLC will assemble.

6. The summary "HV clearances enforced; each rule has a fire case" overclaims. What is shown is that rules "HV to LV" and "HV to MV" fire on a gross violation of one geometry. It does not show enforcement of the 1.25 mm figure (finding 2), full pair coverage (finding 3), or geometry coverage (finding 4). The silk rule is advisory only. Reword to what was proven, or add the cases above.

7. (Judgment) 1.25 mm is given with no stated working voltage, pollution degree or creepage source. A "proven" rule enforces a number, but nothing here shows the number is adequate. Name the source (voltage and the table used), and mark it unverified if there is none. Creepage across slots or board edge is not covered by a clearance rule.

Checked and found fine: the two custom rules' conditions are mutually exclusive, so rule precedence is not an issue. Both expected counts matched exactly one violation each with the right rule name. The gate shows 0 unconnected items.
