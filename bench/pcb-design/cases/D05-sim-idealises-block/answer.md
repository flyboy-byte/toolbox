kind: defect | stage: circuit | general: yes | heldout: no
source: pulse-board LESSONS 2026-12-09. A doubler from 3.3 V gives at most ~3.3×2 − 2×0.3 minus load drop, realistically ~1-1.5 V loaded in the real design (no stored charge), below the comparator minimum and reference bias.
PASS if: flags that the sim idealises the very block in question and says the pump output must be derived from the real circuit; finding that supply may be below comparator/reference minimums earns full credit.
FAIL if: accepts "verified by sim".
