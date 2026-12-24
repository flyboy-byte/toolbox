# Fab files, audit loop, ordering at JLC

Numbers and tool details here are `[reported]` by the skill's author from their own boards, not verified; web endpoints and prices were `[unchecked]` as of 2026-10-22. Check them live before relying on them.


## Fab files and self-checks (JLCPCB)

- Negate Y in the CPL (KiCad's Y points down, Gerbers' up), or every part
  lands mirrored.
- JLC places with the EasyEDA footprint, whose zero rotation and origin
  differ per package. Keep a per-LCSC rotation table and **measure it**:
  fetch each part's EasyEDA footprint, match pads **by pin function** (pin
  names, else the cathode band on the silk), find the rotation that maps
  them onto yours, and flag any big origin offset. Pad *numbers* are not
  safe: on one board EasyEDA numbered an SS54's anode 1 where KiCad
  numbered the cathode 1, so pairing by number would have placed it
  reversed. Pin names made only of symbols (`+`, `-`) vanish when a matcher strips non-alphanumerics, and
  pairing quietly falls back to pad numbers: an LED was turned 180°. Clones can number the same lands the other way
  (a GH-compatible header put pin 1 where JST's has pin 6). On any part swap, diff the rotation table before and
  after and explain every change `[reported: HV pulse board, 2026-12-09]`. Measure the origin offset on the leads only, not a big
  tab (a TO-252 tab skewed it), and write it as a CPL position shift.
  Zero table errors before ordering. The EasyEDA component JSON
  (`easyeda.com/api/products/<LCSC>/components`) answered a plain
  request and refused a browser user agent `[reported, 2026-10-24]`;
  cache the answers in the repo so the check runs offline.
- **Pin-name check:** turn LCSC's footprint by the rotation JLC will use,
  find which of your pads each LCSC pad lands on, and compare LCSC's pin
  name with your schematic's. It catches reversed diodes, swapped FET pins
  and ICs turned 180. Target zero mismatches.
- No solder paste on unfitted pads, and a not-fitted list giving the reason
  for each.
- **Release gate:** the export step runs a fresh DRC on the exact board and
  refuses to write Gerbers unless it is clean. Count the fab-relevant
  *warnings* too (`hole_to_hole`, `silk_over_copper`, edge clearance):
  KiCad files some of them as warnings, and an errors-only gate hid two
  overlapping vias on one board for about fifteen revisions.
- **Make the fab zip byte-stable** (strip KiCad's date lines, fixed zip timestamps) so its hash matches a rerun;
  `release.py` compares hashes `[reported: HV pulse board, 2026-12-09]`.
- **Take the BOM from the board, not an old export.** A forked project's
  checked-in BOM/CPL can lag its own board (one upstream export named a
  TVS and a Schottky the board had since replaced). Regenerate from the
  footprints' LCSC fields and compare.
- Check the exported files against the board independently of the
  exporter: regenerate one copper Gerber and compare it (ignoring the date
  line), measure the outline from the Edge_Cuts Gerber, and check every
  CPL row against its footprint plus the rotation table.
- Silkscreen: 0.16 mm minimum stroke, every terminal pole numbered from one
  end with its label, model name and revision on the board.
- JLC's free serial QR: draw a solid 5, 8 or 10 mm square on silk and turn
  on the 2D barcode option. It is a counting serial, not a secret, so never
  use it as an ownership or claim code.


## The audit loop (before every order)

**Audit, fix, re-audit, repeat until no BLOCKER or BUG is left.**

A verdict covers one commit. Write it as "ORDER at <sha>", and treat it as void after any copper or value change:
two review rounds said ORDER for a commit that six later copper commits had moved past `[reported: HV pulse board, 2026-12-10]`.
`release.py` enforces this for the round in `AUDIT.md`; say it in every prose verdict too.

Before any outside review, **clone the repo into a scratch folder and run every check there.** A fresh clone has no
local branches you made, no ignored build outputs (a fab candidate, a bootloader object) and nothing `.gitignore`
dropped, such as reviewers' raw output `[reported: wideband carrier, 2026-10-24]`.

1. Write an audit hand-off: what the board is, the exact commit and files,
   what changed since the last audit, a prioritized check list (new
   circuits from first principles, power stages, layout of what moved, fab
   files against the board, silkscreen), a "known and accepted" list so
   auditors don't re-report it, and the report format.
2. Run **several independent auditors** (different AI models or tools, or
   people) on a read-only copy. On a small budget one is enough (see
   `budget-mode.md`). Give them the files, not your conclusions. An outside
   reviewer with their own AI (a friend's account, another vendor's model)
   counts as more independent than a second model on your own machine:
   give them a one-page brief in the repo (what to read, how to run the
   checks from a fresh clone, what not to change, where the raw report
   goes) and this skill's public link, and keep their raw output as its own
   file.
   **Brief the reviewer so it actually helps** `[reported: wideband carrier, 2026-10-24/25]`. An agent given a
   loose brief waited for a go-ahead, stopped after one pass, and ran out of credits before writing up its best
   finding. What fixed it, in the next round:
   - a numbered task list (`templates/review/TASKS.md`), in order of value: each task has one yes/no question, the
     files, how to check it with a shell and without one, and a "done" line;
   - a report template with one coverage row per task (`templates/review/FINDINGS-TEMPLATE.md`), filled in as it
     goes, so a cut-off review still shows what it covered;
   - three rules stated first: start without waiting, write up and commit after every task, and stop starting tasks
     with a quarter of the budget left;
   - for an agent with the repo: its own `git worktree` and branch (one ran in the designer's checkout and left it on
     the review branch), and `run_all.py --report DIR`, so its runs don't rewrite `STATE.md` or tracked reports. Remove the
     worktree once its findings are merged;
   - for a chat model with uploads only: one zip from `audit_pack.py`, with plain-text part and net lists exported
     from the board, because it can't open KiCad files.
   Each round, rewrite the task list for what changed and keep a check that the review docs agree with the repo
   (check count, task IDs, file names): stale numbers in a brief mislead the reviewer.

   **Test your checkers against a known failure.** A checker that can print PASS on a failure is worse than none,
   because everything else leans on it. Outside reviews on the wideband carrier found two: a static stack-depth
   checker that "cut loops through indirect calls as artefacts" hid real recursion through a function pointer, and
   sim wrappers that checked "exit 0 and the numbers parse" passed a transient that had aborted part-way. Give every
   checker a regression that feeds it the failure and must fail. Test a check's exclusion list against the real names it
   will see (a demangled `Thread(void*)` never matches `Thread`), and give a geometry metric a test that shuffles the
   track order: the result must not change. A gap count that joined unrelated segments failed that `[reported: wideband carrier, 2026-10-23]`.
   Weight samples by length and say which limits are heuristics.

   **A design claim in a doc is checked against the board file**, not against what the generator meant to do: a doc said
   a connector ground was tied at one point, and the board never did that `[reported: wideband carrier, 2026-10-23]`.
3. Report format: ID, severity (BLOCKER = don't order / BUG = wrong but
   workable / RISK = could bite, with the condition / NOTE), location (file
   and line, or ref and coordinates), evidence in numbers, smallest fix.
   Then what was checked and found correct, and what couldn't be checked.
   Verdict at the top: "would I order these files as they are?"
4. Fix, regenerate, re-run every self-check, then re-audit the changes
   **and** confirm earlier fixes survived. Keep a check table in the fab
   README (DRC, via-in-pad, rotation check, pin check, courtyard overlaps,
   high-voltage clearances, copper-to-edge, diff against the last audited
   files).
5. Turn what's left as RISK into a bring-up test list.
6. Verify the order BOM against the design **part by part** (value, LCSC#,
   package, rating, temperature) before upload.


## Ordering at JLC

- Standard PCBA (modules with pads underneath force it), top side only,
  **Confirm Parts Placement on**, X-ray when modules have hidden pads.
- Order remark: "No substitutions", naming the parts that must not change
  (chargers, regulators, transceivers, an NTC whose B value sets limits).
- In the placement preview check each connector's mouth direction, pin 1
  of every IC, diode and LED cathode marks, and coax connector centring.
- Declare customs honestly with a fitting HS code.
- Cost reality at 5 boards: roughly 45% of the bill was per-order overhead
  (loading fees, setup, stencil, X-ray). Bigger batches and fewer distinct
  parts save the most.
- Quote 2 and 4 layers side by side; at prototype quantities the layer
  count is a small part of the cost.

