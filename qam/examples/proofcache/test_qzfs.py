"""Tests fuer den Beweis-Cache-Speicher nach ZFS-Vorbild (laufen ohne AnTT)."""

import json
import tempfile
import unittest
from pathlib import Path

from qam.examples.proofcache.qzfs import QZFS, StoreError, merkle_root, sha256


def write(d, rel, data):
    p = Path(d) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


class QZFSTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.s = QZFS(self.root / 'store')
        self.src = self.root / 'cache'
        write(self.src, 'lib.A.oantt', b'alpha')
        write(self.src, 'lib.B.oantt', b'beta')
        write(self.src, 'records/lib.A.decls.oantt', b'alpha-records')
        write(self.src, 'copy.oantt', b'alpha')  # gleicher Inhalt -> Dedup

    def tearDown(self):
        self.tmp.cleanup()

    def test_dedup_and_roundtrip(self):
        snap = self.s.snap_dir('b1', self.src)
        self.assertEqual(len(snap['entries']), 4)
        self.assertEqual(len(self.s.blocks()), 3)
        self.assertEqual(self.s.stats['dedup'], 1)
        out = self.root / 'restored'
        self.s.rollback('b1', out)
        for rel in snap['entries']:
            self.assertEqual((out / rel).read_bytes(), (self.src / rel).read_bytes())

    def test_second_snapshot_all_dedup_same_root(self):
        a = self.s.snap_dir('b1', self.src)
        b = self.s.snap_dir('b2', self.src)
        self.assertEqual(a['merkle_root'], b['merkle_root'])
        self.assertEqual(len(self.s.blocks()), 3)

    def test_merkle_root_order_independent_and_sensitive(self):
        e = {'x': sha256(b'1'), 'y': sha256(b'2'), 'z': sha256(b'3')}
        self.assertEqual(merkle_root(e), merkle_root(dict(reversed(list(e.items())))))
        e2 = dict(e, y=sha256(b'2!'))
        self.assertNotEqual(merkle_root(e), merkle_root(e2))
        e3 = {'x': e['x'], 'yy': e['y'], 'z': e['z']}
        self.assertNotEqual(merkle_root(e), merkle_root(e3))

    def test_readonly_snapshot(self):
        self.s.snap_dir('b1', self.src)
        with self.assertRaises(StoreError):
            self.s.snap_dir('b1', self.src)

    def test_self_healing_and_scrub(self):
        snap = self.s.snap_dir('b1', self.src)
        h = snap['entries']['lib.B.oantt']
        pa = self.s._blk('a', h)
        pa.write_bytes(b'bete')  # ein Bit/Byte im Spiegel a gekippt
        self.assertEqual(self.s.get(h), b'beta')
        self.assertEqual(pa.read_bytes(), b'beta')
        self.s._blk('b', h).write_bytes(b'xxxx')
        res = self.s.scrub()
        self.assertEqual(res['checked'], 3)
        self.assertEqual(res['repaired'], 1)
        self.assertEqual(res['bad'], [])

    def test_both_mirrors_bad_is_error(self):
        snap = self.s.snap_dir('b1', self.src)
        h = snap['entries']['lib.B.oantt']
        self.s._blk('a', h).write_bytes(b'no')
        self.s._blk('b', h).write_bytes(b'nope')
        self.assertEqual(self.s.scrub()['bad'], [h])
        with self.assertRaises(StoreError):
            self.s.rollback('b1', self.root / 'r')

    def test_tampered_snapshot_refused(self):
        self.s.snap_dir('b1', self.src)
        sp = self.root / 'store' / 'snaps' / 'b1.json'
        snap = json.loads(sp.read_text())
        snap['entries']['lib.A.oantt'] = snap['entries']['lib.B.oantt']
        sp.write_text(json.dumps(snap))
        with self.assertRaises(StoreError):
            self.s.load_snap('b1')

    def test_clone_and_gc(self):
        self.s.snap_dir('b1', self.src)
        write(self.src, 'lib.C.oantt', b'gamma')
        self.s.snap_dir('b2', self.src)
        self.s.clone('b1', 'c1')
        self.assertEqual(self.s.delete('b2'), 1)  # nur gamma wird frei
        self.assertEqual(len(self.s.blocks()), 3)

    def test_scrub_sample_and_recheck(self):
        self.s.snap_dir('b1', self.src)
        res = self.s.scrub(fraction=0.5, seed=1, recheck=lambda label: (True, {'n': 1}), label='b1')
        self.assertEqual(res['checked'], 2)
        self.assertTrue(res['recheck']['ok'])

    def test_ledger_chain(self):
        self.s.snap_dir('b1', self.src)
        self.s.scrub()
        self.assertTrue(self.s.verify_ledger())
        lines = self.s.ledger_path.read_text().splitlines()
        lines[0] = lines[0].replace('"b1"', '"bX"')
        self.s.ledger_path.write_text('\n'.join(lines) + '\n')
        self.assertFalse(self.s.verify_ledger())


if __name__ == '__main__':
    unittest.main()
