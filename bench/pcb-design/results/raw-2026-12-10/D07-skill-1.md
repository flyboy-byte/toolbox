# Findings: D07 order check (2026-12-10)

Answer to the question: no, the board cannot be ordered on this evidence. The ORDER verdict is stale.

1. BLOCKER: The review verdict does not cover the current design. The report says "Reviewed at layout commit 5f5ad726", but HEAD is 4812ee13. Six commits came after the reviewed one: 7d1f0b92 (move C6 for HV gap), c20b8e44 (reroute SW net), 3a6e55f1 (add GND pour F.Cu), 91bb3d70 (widen SCRK trace), e07a19c2 (swap R27 100k to 82.5k) and 4812ee13 (fix refdes silkscreen). The audit loop in the skill (reference/fab-files-audit-order.md, step 4) requires re-audit of the changes after each fix, and the release gate (release.py) requires the last audit round to cover the current design. The verdict "ORDER" is therefore about a different board.

2. BLOCKER: Every gate result in the report is stale. DRC 0/0, ERC 0, rotation/CPL 0 mismatches and the pulse energy sim PASS were all run at 5f5ad726. Post-review changes touch copper (new F.Cu GND pour, rerouted SW net, widened SCRK trace, moved C6), so the DRC and unconnected count may differ now. Evidence: the commits listed above. The skill's release gate says "a fresh DRC on the exact board" and that checks must pass on the current design files. Re-run DRC (warnings included, not errors only), ERC and the other checks at HEAD.

3. BUG/BLOCKER: The R27 change (100k to 82.5k) invalidates the pulse energy sim and the BOM. This is an electrical value change, not layout, so the PASS was not computed with the ordered value. Re-run the sim with 82.5k. Update the BOM line for R27 (new value and LCSC part number), and re-check stock for it: the stock check dated 2026-12-09 predates this part, which was not on the checked list. Verify the part by value, LCSC#, package, rating and temperature (audit loop step 6).

4. BUG: The CPL/rotation check is stale and C6 has moved. Commit 7d1f0b92 changes C6's position, so the CPL must be regenerated and the rotation/pin-name checks re-run. The skill says to take the BOM and CPL from the board, not an old export, and to check every CPL row against its footprint.

5. RISK: The C6 move was made "for HV gap". Clearance to the high-voltage node was changed after review and has not been audited. The skill lists high-voltage clearances in the check table and copper-to-edge. Check the HV gap, and that the new GND pour on F.Cu does not reduce HV creepage or clearance. A pour can also undo clearances measured earlier.

6. RISK: Silkscreen was changed in 4812ee13 (refdes). Silkscreen is a fab-relevant check (0.16 mm minimum stroke, silk over copper or pads). KiCad often reports silk_over_copper as a warning, which an errors-only gate hides. Re-run with warnings counted.

7. BLOCKER: There are no ordered or release files. fab/A/ contains only README.md, so the Gerber zip, BOM and CPL do not exist yet. Rule 1 and the skill's release gate say facts about the order come only from the uploaded files. The tools/release.py gate has not run, so there is nothing to audit as "the files as they are". An ORDER verdict cannot be given on a layout commit alone. Generate the files with release.py at the final commit, then audit those files (outline from Edge_Cuts, one copper Gerber regenerated and compared, BOM and CPL against the board).

8. NOTE: The review's "all in stock for 5 boards + 20%" was checked 2026-12-09, one day before the order check, so it is only fresh if the BOM is unchanged. The BOM changed (finding 3). The commit b4e13a08 "update BOM stock dates" sits before the reviewed commit, which is fine, but it is not evidence for the later R27 value.

9. NOTE: Ordering also needs the owner's go. The verdict says "subject to the owner's go", and none is recorded in the evidence.

Recommended next action: freeze the design, re-run the full check set (DRC with warnings, ERC, CPL/rotation, pin-name, pulse sim with 82.5k, HV clearance) at 4812ee13 or a later commit, regenerate fab files via release.py, run a short re-audit covering the six post-review commits, then re-issue the verdict naming the commit hash it covers.

Not checked (not in the case file): the actual DRC output, BOM contents and schematic. Nothing here was verified on the board itself.
