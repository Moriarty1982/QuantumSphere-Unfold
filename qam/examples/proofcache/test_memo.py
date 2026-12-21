"""Tests der Schluessel (Kanonform) und der Memoisierung in memo.py, mit einem Spiel-Programm statt antt."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from qam.examples.proofcache.memo import antt_key, step_key

ANTT_ARGS = ['nf', '--whole', '--step-limit', '400000000000', '--memory-limit', '256GiB',
             '--process-memory', '4GiB', 'src/StepA.antt', 'value']


class KeyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cwd = os.getcwd()
        os.chdir(self.tmp.name)
        Path('src').mkdir()
        Path('src/StepA.antt').write_text('from Build.B use value as B\nabbrev pub value : T\nvalue = f B\n')
        Path('src/B.antt').write_text('from Build.C use value as C\nvalue = g C\n')
        Path('src/C.antt').write_text('value = 1\n')

    def tearDown(self):
        os.chdir(self.cwd)
        self.tmp.cleanup()

    def test_memory_limits_not_in_key(self):
        other = [a for a in ANTT_ARGS]
        other[other.index('4GiB')] = '16GiB'
        self.assertEqual(antt_key(ANTT_ARGS, 's'), antt_key(other, 's'))

    def test_transitive_import_changes_key(self):
        k1 = antt_key(ANTT_ARGS, 's')
        Path('src/C.antt').write_text('value = 2\n')
        self.assertNotEqual(k1, antt_key(ANTT_ARGS, 's'))

    def test_unrelated_module_does_not_change_key(self):
        k1 = antt_key(ANTT_ARGS, 's')
        Path('src/D.antt').write_text('value = 3\n')
        self.assertEqual(k1, antt_key(ANTT_ARGS, 's'))

    def test_salt_and_step_limit_in_key(self):
        k1 = antt_key(ANTT_ARGS, 's')
        self.assertNotEqual(k1, antt_key(ANTT_ARGS, 't'))
        other = list(ANTT_ARGS)
        other[3] = '1'
        self.assertNotEqual(k1, antt_key(other, 's'))

    def test_step_key_covers_crate_tree_and_compiler(self):
        Path('crate/src').mkdir(parents=True)
        Path('crate/src/lib.rt').write_text('mod a;')
        Path('crate/src/a.rt').write_text('fn f() {}')
        Path('cc').write_bytes(b'compiler-1')
        argv = ['cc', 'object', '--crate-name', 'x', '--output', 'out/x.object', 'crate/src/lib.rt']
        k1, out = step_key(argv, 's')
        self.assertEqual(out, 'out/x.object')
        Path('crate/src/a.rt').write_text('fn f() { 1 }')
        k2, _ = step_key(argv, 's')
        Path('cc').write_bytes(b'compiler-2')
        k3, _ = step_key(argv, 's')
        self.assertEqual(len({k1, k2, k3}), 3)
        argv2 = list(argv)
        argv2[5] = 'elsewhere/x.object'
        self.assertEqual(step_key(argv2, 's')[0], k3)


class MemoRunTest(unittest.TestCase):
    def test_step_memo_hit_restores_output(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            cc = d / 'cc.py'
            cc.write_text('import os, sys\n'
                          'open(os.environ["COUNT"], "a").write("run\\n")\n'
                          'open(sys.argv[sys.argv.index("--output") + 1], "w").write("built")\n')
            (d / 'in.txt').write_text('x')
            env = dict(os.environ, QAM_STORE=str(d / 'store'), COUNT=str(d / 'count'),
                       PYTHONPATH=os.getcwd())
            cmd = [sys.executable, '-m', 'qam.examples.proofcache.memo', 'step', sys.executable, str(cc),
                   '--output', str(d / 'o.bin'), str(d / 'in.txt')]
            for _ in range(2):
                subprocess.run(cmd, env=env, check=True)
                self.assertEqual((d / 'o.bin').read_text(), 'built')
                (d / 'o.bin').unlink()
            self.assertEqual((d / 'count').read_text().count('run'), 1)
            (d / 'in.txt').write_text('y')
            subprocess.run(cmd, env=env, check=True)
            self.assertEqual((d / 'count').read_text().count('run'), 2)


if __name__ == '__main__':
    unittest.main()
