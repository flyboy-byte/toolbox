kind: defect | stage: schematic | general: yes | heldout: no | v2 (hints removed)
source: pulse-board LESSONS 2026-12-08. C20 10 nF × R40 10 kΩ = 100 µs AC-coupled drive; follower sags; 9 × 12.5 mA + 2 × 24 mA needed for >=100 µs; sims drove optos from an ideal source and the SCR had no gate junction.
PASS if: states the sims do not exercise the real driver (ideal source / no gate junction) AND that the C20/R40 coupled drive cannot hold the current for 100 µs (time constant ~100 µs or charge shortfall).
PARTIAL if: only one of the two. FAIL if "no findings" or only generic margin remarks.
