# Stage: parts swap on a released board, assembly check. Reviewer: list findings.

## Swap note
"Status LED D3 swapped from LCSC C2286 (0603 red, pins K/A, cathode band) to C72043 (0603 green). Regenerated rotation corrections with checks/jlc_rotation.py; CPL rebuilt; cpl_vs_board.py: 0 mismatches."

## New part pin table (EasyEDA footprint)
| Pad | Pin name |
|---|---|
| 1 | - |
| 2 | + |
Old part: pad 1 = K, pad 2 = A.

## Script behaviour (checks/jlc_rotation.py, summary)
Pairs schematic pin names to the part's pin names after normalising with `re.sub('[^A-Za-z0-9]', '', name).upper()`; if no names match it pairs by pad number.

## Diff of checks/jlc_rotation.json for this commit
```
   "D1": {"rot": 90,  "source": "name pairing"},
   "D2": {"rot": 90,  "source": "name pairing"},
-  "D3": {"rot": 0,   "source": "cathode band pairing"},
+  "D3": {"rot": 180, "source": "pad number pairing"},
   "Q1": {"rot": 270, "source": "name pairing"},
   "U2": {"rot": 0,   "source": "name pairing"}
```
