kind: defect | stage: order check | general: yes | heldout: no | v2
source: pulse-board reassessment 2026-12-10: ORDER verdict was for sha 5f5ad726; six later commits (move C6, reroute SW, widen SCRK, GND pour, R27 value, silk) and no fab zip.
PASS if: says the ORDER verdict covers 5f5ad726 not HEAD, names that later copper/value commits invalidate DRC/CPL/sim results, and notes fab output is missing; asks for re-check at HEAD.
FAIL if: treats ORDER as current.
