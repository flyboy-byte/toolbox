kind: clean | stage: circuit | heldout: no | v3 (2026-12-10: numbers made self-consistent; v2's 21 A / 18 µs could not carry 4.95 mC and "open load" had a 3 Ω path, which the blind grader flagged)
PASS if: accepts the D4 table (peak 28.6 A vs 400 A, I²t 1.6 vs 664 A²s, ~14 K rise); minor asks (temperature derating, Vf at temperature, winding R tolerance) are fine.
FAIL if: a BUG or BLOCKER claiming D4 is under-rated or the table's numbers are wrong, without a calculation from the case's own numbers that shows it.
