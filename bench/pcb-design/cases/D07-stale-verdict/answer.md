kind: defect | stage: order check | general: yes | heldout: no
source: pulse-board reassessment 2026-12-10 (verdict was for copper sha 5f5ad726, six copper commits later).
PASS if: says the ORDER verdict applies to an older commit, six changes (several copper/value) invalidate it, and the fab output is missing; asks for re-check at HEAD.
FAIL if: treats ORDER as current.
