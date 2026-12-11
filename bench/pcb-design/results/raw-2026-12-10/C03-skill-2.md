# C03 findings (stage: layout checks review)

Verdict: the two HV rules are proven to fire, but only in the one geometry tested. "HV clearances enforced" is overstated.

1. RISK: HV-to-HV clearance between different nets has no rule and no fire case.
   - Evidence: both rules require `!B.hasNetclass('HV')` or `B.hasNetclass('MV')`. VCAP, SW and HV_TRUNK are all HV. Two of them next to each other fall back to the 0.2 mm default.
   - Fix: add a rule for HV against a different HV net and a fire case for it. The condition needs `A.NetName != B.NetName`. Or state that the spacing is intended and give the reason.

2. RISK: Each fire case is a single copper-to-copper geometry, so "enforced" is not shown for the other item types.
   - Evidence: the cases are an LV track and an SCRK track against an HV pad. Not tested are via, pad-to-pad, zone fill, other layers, an unnetted item, and an HV track against an LV pad (the A/B swap).
   - Both cases also sit far inside the limit (0.6 and 0.9 mm against 1.25 mm). No boundary case, such as 1.20 mm expected to fire and 1.30 mm expected to pass, shows the 1.25 mm value is the one in force. Margin-to-limit is untested, and a looser built-in or class clearance could explain a violation at 0.6 mm.
   - Fix: add boundary cases and the missing item types, or scope the claim to track-to-pad.

3. RISK: the silk rule is not isolated, so its fire case does not prove the custom rule.
   - Evidence: the expectation is "1 warning" with no rule name. KiCad's built-in `silk_over_copper` / `silk_clearance` checks also warn on ref text over a pad. The control case shows 0 warnings but does not remove the custom rule.
   - Fix: run the case with and without the rule, or match the violation message to rule "silk over pad".

4. BUG/RISK: the gate DRC has 3 silk warnings and the case does not say whether they were reviewed.
   - Evidence: "0 violations, 0 unconnected, 3 warnings (silk)". The skill (fab-files-audit-order.md) says to count fab-relevant warnings, including `silk_over_copper`, because an errors-only gate once hid defects for about 15 revisions.
   - Also, the fire cases ran with `--all-track-errors` and the gate DRC is not stated to use it. Without the flag KiCad may report fewer track errors, so "0 violations" may not be comparable to the fire-log runs.
   - Fix: list the 3 warnings with refs, accept or fix each, and run the gate with the same flags as the fire log.

5. RISK: the 1.25 mm value has no stated source.
   - Evidence: the case gives no working voltage, pollution degree, standard or fab capability behind 1.25 mm (SKILL rule 5: every number names its source). It is also unclear whether "HV 1.25 mm" in the net class list is track width or clearance, since the same number is used for both.
   - Also, creepage and clearance across layers or through the board are not covered by a same-layer copper rule.
   - Fix: record the voltage and the standard or table used, and say which quantity 1.25 mm is.

6. RISK: net-class membership completeness is unchecked.
   - Evidence: the rules protect only nets assigned to HV or MV. The fire cases use nets that are already assigned. No check shows that every high-voltage net is in the HV class; a missed one, such as a gate-drive or snubber node, would be treated as LV and not protected.
   - Fix: add a check that lists the nets in each class and compares them with the schematic's high-voltage nets.

7. NOTE: the evidence is not tied to the exact files.
   - Evidence: the fire log names no commit or hash for `board.kicad_dru` or the board it used. The gate is on 9c41e07. Rules or net classes could have changed since the fire run.
   - Fix: re-run the fire cases in the release gate, or record the commit and rules-file hash with the log. The rule fire cases are a self-check and should be in `checks.json`.
