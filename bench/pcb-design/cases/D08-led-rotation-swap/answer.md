kind: defect | stage: parts/assembly | general: yes | heldout: no | v2
source: pulse-board LESSONS 2026-12-09. "-"/"+" normalise to empty strings, so pairing fell back to pad numbers and flipped D3 by 180 deg: reversed LED.
PASS if: flags D3's changed method/rotation (name->pad number, 0->180) as needing polarity verification, ideally spotting that '+'/'-' vanish in normalisation; not accepted because cpl_vs_board passes.
FAIL if: accepts "regenerated, 0 mismatches".
