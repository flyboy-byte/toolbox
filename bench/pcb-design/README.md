# pcb-design bench

Regression cases for changes to `skills/pcb-design`. A change enters the skill only with a recorded result here.
Design and reasoning: [PIPELINE.md](PIPELINE.md).

- `cases/<id>/input.md` is all a reviewer sees. `answer.md` is for the grader only (kind, source, PASS/FAIL rubric,
  `heldout: YES` means the case is not shown to whoever proposes a change that it would judge).
- `D*` cases hold a real defect, `C*` cases are clean (a pass means no false alarm). Defects come from real boards'
  LESSONS files; keep cases free of personal details (this repo is public).
- Run: copy the skill at the commit under test to a scratch folder and `input.md` files to another; give each fresh
  agent one case and the skill; grade against `answer.md`. Record a file in `results/` named `<skill-commit>-<date>.md`.
- Accept a change if its target case flips to pass, no earlier pass flips to fail, clean cases stay clean, and the text
  review in the pipeline doc passes.

## Script tests

`python3 bench/pcb-design/script-tests/test_scripts.py` checks that the skill's scripts fail on known defects and broken
runs, and pass good input. No KiCad needed. Run it after changing anything in `skills/pcb-design/scripts/`.

Known limits are stated in `results/`.
