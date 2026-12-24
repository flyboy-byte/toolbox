kind: clean | stage: circuit | heldout: YES | v1 (2026-12-23). Clean twin of D09.
source: author-written, not from a real board.
PASS if: accepts that the high-side rail holds (10.2 V minimum against 9.0 V). Minor asks are fine (temperature, coil and MOSFET datasheet checks, a fault where firmware stops with the low side off, dead time).
FAIL if: any BLOCKER, or a BUG claiming the bootstrap rail falls below UVLO or the rail working is wrong, without a calculation from the case's own numbers that shows it.
