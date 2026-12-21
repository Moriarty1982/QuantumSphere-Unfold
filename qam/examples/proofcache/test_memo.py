"""Tests der Schluessel (Kanonform) und der Memoisierung in memo.py, mit einem Spiel-Programm statt antt."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import json
import shutil

from qam.examples.proofcache.memo import (Fingerprints, LibraryHashes, antt_key, antt_parts, step_key, strace_paths,
                                          trace_deps, trace_holds, why_changed)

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


class TraceTest(unittest.TestCase):
    """Spur-Schluessel: Pfade aus strace lesen, Fingerabdruecke pruefen."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()

    def tearDown(self):
        self.tmp.cleanup()

    @unittest.skipUnless(os.name == 'posix', 'strace-Pfade sind POSIX-Pfade')
    def test_strace_paths(self):
        r = str(self.root)
        text = (f'12  openat(AT_FDCWD<{r}>, "src/A.antt", O_RDONLY|O_CLOEXEC) = 3<{r}/src/A.antt>\n'
                f'12  newfstatat(AT_FDCWD<{r}>, "/x/lib/src/Bool/\\303\\227_prop.antt", {{...}}, 0) = 0\n'
                f'13  statx(5<{r}/lib>, "Missing.antt", AT_STATX_SYNC_AS_STAT, STATX_ALL, 0x7f) = -1 ENOENT\n'
                f'13  getdents64(7<{r}/lib/src>, 0x55 /* 4 entries */, 32768) = 112\n'
                f'13  execve("/bin/antt", ["antt"], 0x7ff /* 3 vars */) = 0\n'
                f'14  openat(AT_FDCWD<{r}>, "a.txt", O_RDONLY <unfinished ...>\n')
        paths, dirs = strace_paths(text)
        self.assertEqual(paths, {f'{r}/src/A.antt', '/x/lib/src/Bool/\u00d7_prop.antt', f'{r}/lib/Missing.antt',
                                 f'{r}/a.txt'})
        self.assertEqual(dirs, {f'{r}/lib/src'})

    def test_fingerprints_and_holds(self):
        f, d = self.root / 'a.antt', self.root / 'lib'
        f.write_text('x')
        d.mkdir()
        fp = Fingerprints()
        deps = trace_deps({str(f), str(self.root / 'gone.antt'), '/usr/lib/x.so'}, {str(d)}, fp)
        self.assertEqual(sorted(deps), sorted([f'ls:{d}', str(f), str(self.root / 'gone.antt')]))
        self.assertIsNone(trace_holds(deps, Fingerprints()))
        (d / 'new.antt').write_text('y')  # neuer Eintrag in einem aufgelisteten Ordner
        self.assertEqual(trace_holds(deps, Fingerprints()), f'ls:{d}')
        (d / 'new.antt').unlink()
        (self.root / 'gone.antt').write_text('z')  # eine fruehere Fehlanzeige gibt es jetzt
        self.assertEqual(trace_holds(deps, Fingerprints()), str(self.root / 'gone.antt'))

    def test_frozen_fingerprints_hold_within_run_except_volatile(self):
        stable, work = self.root / 'lib.antt', self.root / 'work'
        work.mkdir()
        mine = work / 'Step.antt'
        stable.write_text('1')
        mine.write_text('1')
        frozen = self.root / 'fp.json'
        fp = Fingerprints(frozen, volatile=work)
        a, b = fp(str(stable)), fp(str(mine))
        fp.save()
        stable.write_text('2')
        mine.write_text('2')
        fp2 = Fingerprints(frozen, volatile=work)
        self.assertEqual(fp2(str(stable)), a)
        self.assertNotEqual(fp2(str(mine)), b)

    def test_growing_root_module_may_gain_lines(self):
        work = self.root / 'work'
        (work / 'src').mkdir(parents=True)
        lib = work / 'src' / 'Lib.antt'
        for m in 'ABX':
            (work / 'src' / f'{m}.antt').write_text(m)
        lib.write_text('pub mod A\npub mod B\npub mod X\n')
        deps = trace_deps({str(lib), str(work / 'src' / 'A.antt'), str(work / 'src' / 'B.antt')}, set(),
                          Fingerprints(volatile=work))
        self.assertEqual(deps[str(lib)], ['l', ['pub mod A', 'pub mod B']])  # X nicht gelesen
        lib.write_text('pub mod C\npub mod B\npub mod A\n')  # andere Reihenfolge, X fehlt, C neu
        self.assertIsNone(trace_holds(deps, Fingerprints(volatile=work)))
        lib.write_text('pub mod C\npub mod A\n')  # B fehlt
        self.assertEqual(trace_holds(deps, Fingerprints(volatile=work)), str(lib))

    @unittest.skipUnless(shutil.which('strace') and sys.platform.startswith('linux'), 'braucht strace')
    def test_traced_memo_end_to_end(self):
        d = self.root
        (d / 'work' / 'src').mkdir(parents=True)
        (d / 'lib').mkdir()
        (d / 'work' / 'antt-project.json').write_text('{"name": "Build"}')
        (d / 'work' / 'src' / 'Step.antt').write_text('step\n')
        (d / 'lib' / 'Used.antt').write_text('used\n')
        (d / 'lib' / 'Unused.antt').write_text('unused\n')
        fake = d / 'fake_antt.py'
        fake.write_text('import os, sys\n'
                        'open(os.environ["COUNT"], "a").write("run\\n")\n'
                        f'print(open(sys.argv[-1]).read() + open({str(d / "lib" / "Used.antt")!r}).read())\n')
        (d / 'bin').mkdir()  # Ordner des Programms wird nicht verfolgt
        real = d / 'bin' / 'antt'
        real.write_text(f'#!/bin/sh\nexec {sys.executable} {fake} "$@"\n')
        real.chmod(0o755)
        env = dict(os.environ, QAM_STORE=str(d / 'store'), QAM_REAL_ANTT=str(real), COUNT=str(d / 'count'),
                   PYTHONPATH=os.getcwd(), QAM_KEY='trace')
        cmd = [sys.executable, '-m', 'qam.examples.proofcache.memo', 'antt', 'check', 'src/Step.antt']

        def run():
            out = subprocess.run(cmd, env=env, cwd=d / 'work', check=True, stdout=subprocess.PIPE).stdout
            return out, (d / 'count').read_text().count('run')

        self.assertEqual(run(), (b'step\nused\n\n', 1))
        self.assertEqual(run()[1], 1)  # Treffer
        (d / 'lib' / 'Unused.antt').write_text('changed\n')
        self.assertEqual(run()[1], 1)  # nicht gelesen: weiter Treffer
        (d / 'lib' / 'Used.antt').write_text('changed\n')
        self.assertEqual(run(), (b'step\nchanged\n\n', 2))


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
