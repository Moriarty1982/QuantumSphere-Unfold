"""Tests der Schluessel (Kanonform) und der Memoisierung in memo.py, mit einem Spiel-Programm statt antt."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import json

from qam.examples.proofcache.memo import LibraryHashes, antt_key, antt_parts, step_key, why_changed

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


class LibraryKeyTest(unittest.TestCase):
    """Schluessel je Bibliothek: Projekt Build haengt LibA ein, LibA haengt LibB ein; LibC liegt daneben."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cwd = os.getcwd()
        root = Path(self.tmp.name)
        for name, mounts in (('LibA', {'LibB': '../LibB'}), ('LibB', {}), ('LibC', {})):
            (root / name / 'src').mkdir(parents=True)
            (root / name / 'antt-project.json').write_text(json.dumps({'name': name, 'mounts': mounts}))
            (root / name / 'src' / 'Lib.antt').write_text(f'value = {name}\n')
        (root / 'work' / 'src').mkdir(parents=True)
        (root / 'work' / 'antt-project.json').write_text(json.dumps({'name': 'Build', 'mounts': {'LibA': '../LibA'}}))
        (root / 'work' / 'src' / 'StepA.antt').write_text('from LibA use value\nvalue = 1\n')
        self.root = root
        os.chdir(root / 'work')

    def tearDown(self):
        os.chdir(self.cwd)
        self.tmp.cleanup()

    def test_transitive_library_changes_key_and_is_named(self):
        p1 = antt_parts(ANTT_ARGS, 's')
        self.assertEqual(sorted(p1['libs']), ['LibA', 'LibB'])
        (self.root / 'LibB' / 'src' / 'Lib.antt').write_text('value = 2\n')
        p2 = antt_parts(ANTT_ARGS, 's')
        self.assertNotEqual(p1, p2)
        self.assertEqual(why_changed(p1, p2), ['bibliothek:LibB'])

    def test_unmounted_library_and_other_files_keep_key(self):
        k1 = antt_key(ANTT_ARGS, 's')
        (self.root / 'LibC' / 'src' / 'Lib.antt').write_text('value = 3\n')
        (self.root / 'LibA' / 'README.md').write_text('docs\n')
        self.assertEqual(k1, antt_key(ANTT_ARGS, 's'))

    def test_cached_library_hash_follows_changes(self):
        cache = LibraryHashes(self.root / 'cache')
        lib = self.root / 'LibB'
        h1 = cache(lib)
        self.assertEqual(h1, cache(lib))
        f = lib / 'src' / 'Lib.antt'
        f.write_text('value = 22\n')
        os.utime(f, ns=(1, 1))
        self.assertNotEqual(h1, cache(lib))
        self.assertEqual(cache(lib), LibraryHashes()(lib))

    def test_frozen_hashes_hold_within_one_run(self):
        frozen = self.root / 'frozen.json'
        lib = self.root / 'LibB'
        h1 = LibraryHashes(frozen=frozen)(lib)
        (lib / 'src' / 'Lib.antt').write_text('value = 23\n')
        self.assertEqual(LibraryHashes(frozen=frozen)(lib), h1)
        frozen.unlink()
        self.assertNotEqual(LibraryHashes(frozen=frozen)(lib), h1)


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
