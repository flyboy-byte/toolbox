#!/usr/bin/env python3
"""Compare a fab CPL with the footprints in a .kicad_pcb: every row's position, rotation and side, and every part that
should be placed has a row. Exit 1 on any mismatch.
Usage: cpl_vs_board.py BOARD.kicad_pcb CPL.csv [NOT_FITTED.csv]   (CPL Y is negated, as KiCad exports it for JLC)

A part should be placed when its footprint is SMD and not marked DNP or "exclude from position files". NOT_FITTED.csv
(a Designator column) names others deliberately left off."""
import csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kicadtext


def placement(text):
    """{reference: (side, should be placed)} from each footprint's layer and attributes."""
    out = {}
    for m in kicadtext._FP.finditer(text):
        body = m.group(2)
        ref = re.search(r'(?:\(property "Reference" "|\(fp_text reference "?)([^"\s)]+)', body)
        layer = re.search(r'\(layer "?([FB])\.Cu', body)
        attr = re.search(r'\(attr ([^)]*)\)', body)
        flags = attr.group(1).split() if attr else []
        if ref:
            placed = 'smd' in flags and not {'dnp', 'exclude_from_pos_files'} & set(flags) and not re.search(r'\(dnp yes\)', body)
            out[ref.group(1)] = ({'F': 'top', 'B': 'bottom'}.get(layer.group(1)) if layer else None, placed)
    return out


def main(board, cpl, not_fitted=None):
    text = open(board).read()
    fps, place = kicadtext.footprints(text), placement(text)
    bad, seen = 0, set()
    for r in csv.DictReader(open(cpl)):
        d = r['Designator']; f = fps.get(d)
        if d in seen:
            print(f'{d}: twice in CPL'); bad += 1
        seen.add(d)
        if not f:
            print(f'{d}: in CPL, not on board'); bad += 1; continue
        if abs(f[0] - float(r['Mid X'])) > 0.01 or abs(-f[1] - float(r['Mid Y'])) > 0.01 or (f[2] - float(r['Rotation'])) % 360:
            print(f'{d}: board ({f[0]}, {-f[1]}, {f[2]}) vs CPL ({r["Mid X"]}, {r["Mid Y"]}, {r["Rotation"]})'); bad += 1
        side, said = place[d][0], (r.get('Layer') or '').strip().lower()
        said = {'top': 'top', 't': 'top', 'f.cu': 'top', 'bottom': 'bottom', 'b': 'bottom', 'b.cu': 'bottom'}.get(said, said)
        if said and side and said != side:
            print(f'{d}: on the {side} of the board, {said} in CPL'); bad += 1
    left_off = {r['Designator'] for r in csv.DictReader(open(not_fitted))} if not_fitted else set()
    for d in sorted(d for d, (_, placed) in place.items() if placed and d not in seen | left_off):
        print(f'{d}: SMD on the board, no CPL row (mark it DNP, or list it in NOT_FITTED.csv)'); bad += 1
    if not seen:
        print('CPL has no rows'); bad += 1
    print(f'{len(seen)} CPL rows, {len(fps)} board footprints, {bad} mismatches')
    return 1 if bad else 0


if __name__ == '__main__':
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
