#!/usr/bin/env python3
"""Do the skill's check scripts fail when they should? Each test feeds a script a known defect (or a broken run) and
requires a failure; its partner feeds a good input and requires a pass, so a fix can't just refuse everything.

    python3 bench/pcb-design/script-tests/test_scripts.py [-v]
    SKILL_SCRIPTS=/other/scripts python3 ...            run the same tests against another copy of the scripts

No KiCad needed: `kicad-cli` is a stand-in that writes the report the test gives it, and boards are small text files
with only the fields the parsers read. So these prove the scripts' judgement, not KiCad's behaviour."""
import hashlib, json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.environ.get('SKILL_SCRIPTS') or os.path.join(HERE, '..', '..', '..', 'skills', 'pcb-design', 'scripts')
SCRIPTS = os.path.abspath(SCRIPTS)

STUB = '''#!/usr/bin/env python3
import os, sys
a = sys.argv[1:]
if 'upgrade' in a: sys.exit(0)
if os.environ.get('STUB_CRASH'):
    print('Failed to load board', file=sys.stderr); sys.exit(3)
out = a[a.index('-o') + 1]
name = 'STUB_BASE' if os.path.basename(a[-1]) == 'base.kicad_pcb' or (os.path.basename(a[-1]) != 'b.kicad_pcb' and 'STUB_BASE' in os.environ) else 'STUB_REPORT'
open(out, 'w').write(os.environ.get(name, '{"violations": []}'))
'''


def fp(ref, x=10, y=20, rot=0, layer='F.Cu', attr='smd'):
    return (f'  (footprint "lib:R_0402"\n    (layer "{layer}")\n    (at {x} {y} {rot})\n'
            f'    (property "Reference" "{ref}")\n    (attr {attr})\n  )\n')


def board(*fps):
    return '(kicad_pcb\n' + ''.join(fps) + ')\n'


def cpl(*rows):
    return 'Designator,Mid X,Mid Y,Layer,Rotation\n' + ''.join(','.join(map(str, r)) + '\n' for r in rows)


class Case(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.addCleanup(self.td.cleanup)
        self.d = self.td.name
        self.write('bin/kicad-cli', STUB)
        os.chmod(os.path.join(self.d, 'bin/kicad-cli'), 0o755)

    def write(self, name, text):
        p = os.path.join(self.d, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w') as f:
            f.write(text)
        return p

    def run_script(self, script, *args, **env):
        e = dict(os.environ, PATH=os.path.join(self.d, 'bin') + os.pathsep + os.environ['PATH'], **env)
        return subprocess.run([sys.executable, os.path.join(SCRIPTS, script), *args], cwd=self.d, env=e,
                              capture_output=True, text=True)

    def passes(self, r):
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def fails(self, r):
        self.assertNotIn(r.returncode, (0, 77), 'passed a defect:\n' + r.stdout + r.stderr)
        self.assertNotIn('Traceback', r.stderr)


class KicadCheck(Case):
    def test_clean_report_passes(self):
        self.write('b.kicad_pcb', board())
        self.passes(self.run_script('kicad_check.py', 'drc', 'b.kicad_pcb'))

    def test_violation_fails(self):
        self.write('b.kicad_pcb', board())
        self.fails(self.run_script('kicad_check.py', 'drc', 'b.kicad_pcb', STUB_REPORT='{"violations": [{"type": "clearance"}]}'))

    def test_crash_does_not_reuse_last_clean_report(self):
        self.write('b.kicad_pcb', board())
        self.passes(self.run_script('kicad_check.py', 'drc', 'b.kicad_pcb'))
        self.fails(self.run_script('kicad_check.py', 'drc', 'b.kicad_pcb', STUB_CRASH='1'))


class DrcVsBaseline(Case):
    def go(self, report, base=None):
        self.write('b.kicad_pcb', board())
        self.write('orig.kicad_pcb', board())
        return self.run_script('drc_vs_baseline.py', 'b.kicad_pcb', 'orig.kicad_pcb', STUB_REPORT=json.dumps(report),
                               STUB_BASE=json.dumps(base or {'violations': []}))

    @staticmethod
    def item(type_, severity='error', what='Track on F.Cu'):
        return {'type': type_, 'severity': severity, 'items': [{'description': what, 'pos': {'x': 1, 'y': 2}}]}

    def test_baseline_error_is_subtracted(self):
        v = self.item('clearance')
        self.passes(self.go({'violations': [v]}, {'violations': [v]}))

    def test_new_error_fails(self):
        self.fails(self.go({'violations': [self.item('clearance')]}))

    def test_cosmetic_warning_passes(self):
        self.passes(self.go({'violations': [self.item('silk_overlap', 'warning')]}))

    def test_drill_spacing_warning_fails(self):
        self.fails(self.go({'violations': [self.item('hole_to_hole', 'warning')]}))

    def test_board_not_matching_schematic_fails(self):
        self.fails(self.go({'violations': [], 'schematic_parity': [self.item('net_conflict', 'warning', 'Pad 2 of R1')]}))


class CplVsBoard(Case):
    def go(self, fps, rows, *extra):
        self.write('b.kicad_pcb', board(*fps))
        self.write('cpl.csv', cpl(*rows))
        return self.run_script('cpl_vs_board.py', 'b.kicad_pcb', 'cpl.csv', *extra)

    R1 = ('R1', 10, -20, 'Top', 0)

    def test_matching_passes(self):
        self.passes(self.go([fp('R1')], [self.R1]))

    def test_moved_part_fails(self):
        self.fails(self.go([fp('R1', x=12)], [self.R1]))

    def test_empty_cpl_fails(self):
        self.fails(self.go([fp('R1')], []))

    def test_part_missing_from_cpl_fails(self):
        self.fails(self.go([fp('R1'), fp('R2', x=30)], [self.R1]))

    def test_wrong_side_fails(self):
        self.fails(self.go([fp('R1', layer='B.Cu')], [self.R1]))

    def test_unplaced_kinds_need_no_row(self):
        self.passes(self.go([fp('R1'), fp('J1', attr='through_hole'), fp('R2', attr='smd dnp'),
                             fp('JP1', attr='smd exclude_from_pos_files')], [self.R1]))

    def test_listed_not_fitted_needs_no_row(self):
        self.write('nf.csv', 'Designator,Reason\nR2,test option\n')
        self.passes(self.go([fp('R1'), fp('R2', x=30)], [self.R1], 'nf.csv'))


class Pinmap(Case):
    HEAD = 'signal,mcu_pin,fw_pin,net,terminal,label,direction,level,notes\n'

    def go(self, body):
        self.write('pinmap.csv', self.HEAD + body)
        self.passes(self.run_script('pinmap.py', 'gen'))
        return self.run_script('pinmap.py', 'check')

    def test_one_pin_passes(self):
        self.passes(self.go('LED,D4,6,LED_NET,J1-1,LED,out,3V3,\n'))

    def test_empty_map_fails(self):
        self.fails(self.go(''))


class Stress(Case):
    def go(self, rows, fps):
        src = open(os.path.join(SCRIPTS, 'stress.py')).read()
        mark = '\n\ndef level('
        self.write('stress.py', src.replace(mark, '\n' + rows + mark, 1))
        self.write('kicadtext.py', open(os.path.join(SCRIPTS, 'kicadtext.py')).read())
        self.write('b.kicad_pcb', board(*fps))
        return subprocess.run([sys.executable, 'stress.py', 'b.kicad_pcb'], cwd=self.d, capture_output=True, text=True)

    ROW = 'row("R1", "1k", (-55, 155), "ds", [("V", 50, "V", {}, None, "abs", "test")])'

    def test_within_rating_passes(self):
        self.passes(self.go(self.ROW.format(10), [fp('R1')]))

    def test_over_rating_fails(self):
        self.fails(self.go(self.ROW.format(60), [fp('R1')]))

    def test_reverse_over_rating_fails(self):
        self.fails(self.go(self.ROW.format(-60), [fp('R1')]))

    def test_no_parts_found_fails(self):
        self.fails(self.go('', []))


class RunAll(Case):
    def test_no_checks_fails(self):
        self.write('checks/checks.json', '[]')
        self.fails(self.run_script('run_all.py'))

    def test_one_passing_check_passes(self):
        self.write('checks/checks.json', json.dumps([{'name': 't', 'cmd': ['true']}]))
        self.passes(self.run_script('run_all.py'))


class AuditPack(Case):
    def test_named_file_missing_fails(self):
        self.fails(self.run_script('audit_pack.py', 'v1', 'out/gerbers.zip'))

    def test_named_file_present_passes(self):
        self.write('out/gerbers.zip', 'x')
        self.passes(self.run_script('audit_pack.py', 'v1', 'out/gerbers.zip'))


class RulesFire(Case):
    OLD = {'type': 'copper_edge_clearance', 'severity': 'warning', 'description': 'Board edge', 'items': []}

    def go(self, cases, after):
        self.write('py/pcbnew.py', 'class V:\n    def __init__(s, *a): pass\nVECTOR2I = V\nFromMM = int\n'
                   'class F:\n    def SetPosition(s, p): pass\n'
                   'class B:\n    def FindFootprintByReference(s, r): return F()\n'
                   '    def Save(s, p): open(p, "w").write("x")\ndef LoadBoard(p): return B()\n')
        self.write('x.kicad_pcb', board())
        self.write('r.json', json.dumps({'board': 'x.kicad_pcb', 'cases': cases}))
        return self.run_script('rules_fire.py', 'r.json', PYTHONPATH=os.path.join(self.d, 'py'),
                               STUB_BASE=json.dumps({'violations': [self.OLD]}), STUB_REPORT=json.dumps({'violations': after}))

    CASE = {'name': 'edge', 'move': 'R1', 'at_mm': [0, 0], 'expect_type': 'edge'}

    def test_new_violation_passes(self):
        self.passes(self.go([self.CASE], [self.OLD, dict(self.OLD, description='Board edge, moved part')]))

    def test_old_violation_proves_nothing(self):
        self.fails(self.go([self.CASE], [self.OLD]))

    def test_case_expecting_nothing_fails(self):
        self.fails(self.go([{'name': 'n', 'move': 'R1', 'at_mm': [0, 0]}], [dict(self.OLD, type='other')]))

    def test_no_cases_fails(self):
        self.fails(self.go([], []))


class Release(Case):
    ROW = '| ID | Severity | Location | Evidence | Smallest fix | Status |\n| --- | --- | --- | --- | --- | --- |\n'

    def git(self, *a):
        return subprocess.run(['git', *a], cwd=self.d, capture_output=True, text=True, check=True).stdout.strip()

    def go(self, audit):
        """A committed project whose checks passed; `audit` gets the audited commit as {c}."""
        self.write('.gitignore', 'bin/\nchecks/last_run.json\n')
        self.write('gerbers.zip', 'files')
        self.git('init', '-q')
        self.git('config', 'user.email', 't@example.invalid')
        self.git('config', 'user.name', 't')
        self.git('add', '-A')
        self.git('commit', '-qm', 'design')
        c = self.git('rev-parse', '--short', 'HEAD')
        self.write('AUDIT.md', audit.replace('{c}', c))
        self.git('add', 'AUDIT.md')
        self.git('commit', '-qm', 'audit')
        h = hashlib.sha256(b'files').hexdigest()[:12]
        self.write('checks/last_run.json', json.dumps({'git_head': c, 'results': [
            {'name': 't', 'status': 'pass', 'summary': 'ok', 'files': {'gerbers.zip': h}}]}))
        return self.run_script('release.py', 'v1', 'gerbers.zip')

    CLEAN = '# Audit\n\n### Round 1 — a\nCommit: {c}\n\n' + ROW

    def test_clean_releases(self):
        self.passes(self.go(self.CLEAN))

    def test_fixed_bug_releases(self):
        self.passes(self.go(self.CLEAN + '| A1 | **BUG** | x | y | z | Fixed (abc) |\n'))

    def test_open_bug_refused(self):
        self.fails(self.go(self.CLEAN + '| A1 | BUG | x | y | z | open |\n'))

    def test_bold_severity_refused(self):
        self.fails(self.go(self.CLEAN + '| A1 | **BLOCKER** | x | y | z | open |\n'))

    def test_open_bug_in_five_column_table_refused(self):
        self.fails(self.go('# Audit\n\n### Round 1 — a\nCommit: {c}\n\n| ID | Severity | Location | Evidence | Smallest fix |\n'
                           '| --- | --- | --- | --- | --- |\n| A1 | BLOCKER | x | y | z |\n'))

    def test_newer_round_under_another_heading_level_counts(self):
        self.fails(self.go(self.CLEAN + '\n## Round 2 — b\nCommit: {c}\n\n' + self.ROW + '| B1 | BUG | x | y | z | open |\n'))

    def test_second_section_of_latest_round_counts(self):
        self.fails(self.go(self.CLEAN + '\n### Round 1 follow-up\n\n' + self.ROW + '| B1 | BUG | x | y | z | open |\n'))


if __name__ == '__main__':
    unittest.main()
