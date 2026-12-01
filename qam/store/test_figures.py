"""Figures as store objects: registration, premise trail, recomputation check and build manifest."""

import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

from qam.store.figures import (build_figures, check_figures, compare, current_figures, register_catalogue_figure,
                               register_figure)
from qam.store.integrity import inspect_snapshot
from qam.store.orm import store_session
from qam.store.registry import register, register_guard
from qam.store.snapshots import create_snapshot, read_snapshot

REPO = Path(__file__).resolve().parents[2]
PLOTTING = all(importlib.util.find_spec(name) for name in ('matplotlib', 'scipy', 'sympy'))
CLAIM = r'\begin{claim}The two bands are perpendicular.\end{claim}'


def provenance(root, name, locator='whole file'):
    data = (root / name).read_bytes()
    return {'path': name, 'sha256': hashlib.sha256(data).hexdigest(), 'revision': 'fixture', 'locator': locator}


class FigureStoreTests(unittest.TestCase):
    def setUp(self):
        self.folder = TemporaryDirectory()
        self.root = Path(self.folder.name)
        self.db = self.root / 'store.sqlite3'
        (self.root / 'paper.tex').write_text(CLAIM + '\n', encoding='utf-8')
        (self.root / 'gen.py').write_text('def draw(lang):\n    return 90.0\n', encoding='utf-8')
        self.claim = register(self.db, self.root, {
            'object_id': 'claim-perpendicular', 'kind': 'claim', 'frame': 'M', 'status': 'imported-unreviewed',
            'source': provenance(self.root, 'paper.tex'),
            'payload': {'title': 'Perpendicular bands', 'latex': CLAIM, 'assumptions': [], 'dependencies': []}})['version_hash']
        self.claim_guard = register_guard(self.db, self.root, {
            'subject': self.claim, 'target': None, 'title': 'Review pending',
            'obligation': 'Check the derivation of the right angle.', 'source': provenance(self.root, 'paper.tex')})['guard_hash']
        self.data = {'angle_deg': 89.54, 'pairs': {'OS': 89.54, 'CH': 49.4}, 'labels': ['O', 'S']}

    def tearDown(self):
        self.folder.cleanup()

    def payload(self, **changes):
        payload = {'title': 'Bands', 'figure_id': 'fixture_bands', 'lang': 'de', 'style': 'screen',
                   'generator': 'gen:draw', 'params': {}, 'data': self.data, 'tolerance': 0.01,
                   'inputs': [{'path': 'gen.py', 'sha256': provenance(self.root, 'gen.py')['sha256']}],
                   'assumptions': ['Rigid great circles (set).'], 'dependencies': [self.claim]}
        payload.update(changes)
        return payload

    def request(self, **changes):
        return {'object_id': 'figure:fixture_bands:de', 'frame': 'M', 'status': 'declared',
                'payload': self.payload(**changes), 'source': provenance(self.root, 'gen.py', 'draw'),
                'guards': [{'title': 'Depicted content unreviewed', 'obligation': 'Review the depicted claim.'}]}

    @staticmethod
    def render_with(data):
        return lambda payload: SimpleNamespace(data=data, tolerance=0.01)

    def test_registration_trail_and_check(self):
        stored = register_figure(self.db, self.root, self.request())
        version = stored['version_hash']
        self.assertEqual(register_figure(self.db, self.root, self.request())['version_hash'], version)
        report = check_figures(self.db, self.root, render=self.render_with(
            {**self.data, 'pairs': {'OS': 89.545, 'CH': 49.4}}))
        self.assertEqual(report['result'], 'passed')
        figure = report['figures'][0]
        self.assertEqual(figure['figure'], version)
        trail = figure['premise_trail']
        self.assertEqual({node['version'] for node in trail['nodes']}, {version, self.claim})
        self.assertIn(self.claim_guard, trail['open_guards'])
        self.assertIn(stored['guards'][0], trail['open_guards'])
        figure_node = next(node for node in trail['nodes'] if node['version'] == version)
        self.assertEqual(figure_node['kind'], 'figure')
        self.assertEqual(figure_node['requires'], [self.claim])
        snapshot = read_snapshot(self.db, create_snapshot(self.db, 'figures')['snapshot_hash'])
        self.assertEqual(inspect_snapshot(snapshot)['result'], 'passed')
        with store_session(self.db) as (session, models):
            receipt = session.get(models.qstore_checks, figure['receipt_hash'])
            self.assertEqual(receipt.result, 'passed')
            self.assertIn(self.claim, json.loads(receipt.receipt_json)['inputs'])

    def test_mismatch_stale_input_and_generator_error(self):
        register_figure(self.db, self.root, self.request())
        failed = check_figures(self.db, self.root, render=self.render_with({**self.data, 'angle_deg': 88.0}))
        self.assertEqual(failed['result'], 'failed')
        self.assertEqual(failed['figures'][0]['mismatches'], ['/angle_deg: 89.54 != 88.0'])

        def broken(payload):
            raise RuntimeError('generator missing')

        blocked = check_figures(self.db, self.root, render=broken)
        self.assertEqual(blocked['figures'][0]['result'], 'blocked')
        self.assertIn('generator missing', blocked['figures'][0]['error'])
        (self.root / 'gen.py').write_text('def draw(lang):\n    return 91.0\n', encoding='utf-8')
        stale = check_figures(self.db, self.root, render=self.render_with(self.data))
        self.assertEqual(stale['result'], 'failed')
        self.assertEqual(stale['figures'][0]['result'], 'blocked')
        self.assertEqual(stale['figures'][0]['stale_inputs'][0]['path'], 'gen.py')

    def test_latest_version_and_validation(self):
        first = register_figure(self.db, self.root, self.request())['version_hash']
        second = register_figure(self.db, self.root, self.request(data={**self.data, 'angle_deg': 89.0}))['version_hash']
        with store_session(self.db) as (session, models):
            self.assertEqual(current_figures(session, models), [second])
        self.assertNotEqual(first, second)
        for bad in (self.request(tolerance=-1), self.request(generator='gen.draw'), self.request(data={}),
                    self.request(inputs=[{'path': 'gen.py', 'sha256': '0' * 64}]),
                    self.request(dependencies=['missing-version'])):
            with self.assertRaises(ValueError):
                register_figure(self.db, self.root, bad)
        foreign = self.request()
        foreign['frame'] = 'T'
        with self.assertRaisesRegex(ValueError, 'same frame'):
            register_figure(self.db, self.root, foreign)
        (self.root / 'other.py').write_text('x = 1\n', encoding='utf-8')
        detached = self.request()
        detached['source'] = provenance(self.root, 'other.py')
        with self.assertRaisesRegex(ValueError, 'generator source'):
            register_figure(self.db, self.root, detached)

    def test_compare_tolerance(self):
        self.assertEqual(compare({'a': [1.0, 2.0]}, {'a': [1.0004, 2.0]}, 1e-3), [])
        self.assertEqual(compare({'a': 1}, {'b': 1}, 0), ['/a: missing', '/b: missing'])
        self.assertEqual(compare({'a': 'x'}, {'a': 'y'}, 1), ["/a: 'x' != 'y'"])
        self.assertEqual(compare([1, 2], [1], 0), [': length 2 != 1'])


@unittest.skipUnless(PLOTTING, 'matplotlib, scipy and sympy are needed to draw catalogue figures')
class CatalogueFigureTests(unittest.TestCase):
    def test_register_check_and_build_frame_figure(self):
        with TemporaryDirectory() as folder:
            db = Path(folder) / 'store.sqlite3'
            stored = register_catalogue_figure(db, REPO, 'frames_B_schnitt', 'en', depicts=['manuscript:missing'])
            self.assertEqual(len(stored['guards']), 2)
            report = build_figures(db, REPO, Path(folder) / 'out', formats=('png', 'svg'))
            self.assertEqual(report['result'], 'passed')
            entry = report['figures'][0]
            self.assertEqual(entry['object_id'], 'figure:frames_B_schnitt:en')
            self.assertEqual(set(entry['files']), {'png', 'svg'})
            self.assertTrue((Path(folder) / 'out/frames_B_schnitt_en.svg').exists())
            manifest = json.loads((Path(folder) / 'out/figures-manifest.json').read_text(encoding='utf-8'))
            self.assertEqual(manifest['manifest_hash'], report['manifest_hash'])
            self.assertFalse(manifest['publication_ready'])
            self.assertEqual(len(manifest['figures'][0]['premise_trail']['open_guards']), 2)
            shutil.rmtree(Path(folder) / 'out')


if __name__ == '__main__':
    unittest.main()
