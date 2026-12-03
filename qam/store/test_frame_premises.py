import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from sqlalchemy import select

from qam.store.orm import store_session
from qam.store.registry import register
from qam.store.snapshots import create_snapshot, read_snapshot
from qam.store.integrity import inspect_snapshot
from qam.store.source_impact import impact_report
from qam.store.selection import select_versions
from qam.tools.register_frame_premises import (MAP_FRAME, MAPS, check_frame_maps, counting_root, parse_rule,
                                               properties, register_frame_premises, file_source)
from qam.tools.register_v5_research_notes import register_research_notes

REPO = Path(__file__).resolve().parents[2]


class FramePremiseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Registering all research notes is the slow part; do it once and give every test its own copy of the store.
        cls.template = TemporaryDirectory()
        cls.template_db = Path(cls.template.name) / 'store.sqlite3'
        notes, _ = register_research_notes(cls.template_db, REPO)
        cls.template_records, _ = register_frame_premises(cls.template_db, REPO, notes)

    @classmethod
    def tearDownClass(cls):
        cls.template.cleanup()

    def setUp(self):
        self.folder = TemporaryDirectory()
        self.db = Path(self.folder.name) / 'store.sqlite3'
        shutil.copyfile(self.template_db, self.db)
        self.records = json.loads(json.dumps(self.template_records))

    def tearDown(self):
        self.folder.cleanup()

    def test_map_algebra_separates_the_three_maps(self):
        tau, theta, exchange = (parse_rule(MAPS[k][1]) for k in MAPS)
        self.assertTrue(properties(tau)['linear'] and properties(tau)['square_is_minus_one'])
        self.assertFalse(properties(tau)['involution'])
        for matrix in (theta, exchange):
            self.assertTrue(properties(matrix)['antilinear'] and properties(matrix)['involution'])
        self.assertEqual(len({tau, theta, exchange}), 3)
        for key in ('frame_maps', 'counting_root'):
            self.assertEqual(self.records['receipts'][key]['result'], 'passed')

    def test_mislabelled_map_fails_the_receipt(self):
        wrong = register(self.db, REPO, {
            'object_id': 'frame-map-exchange-J', 'kind': 'definition', 'frame': MAP_FRAME, 'status': 'declared',
            'source': file_source(REPO, 'sources/research/parts/v490-post-release-layers.tex', 'test'),
            'payload': {'title': 'J mixed up with the quarter turn', 'body': 'Rule: z -> i*z. Mislabelled on purpose.',
                        'scope': 'test', 'assumptions': []}})['version_hash']
        maps = dict(self.records['maps'], **{'frame-map-exchange-J': wrong})
        receipt = check_frame_maps(self.db, maps)
        self.assertEqual(receipt['result'], 'failed')

    def test_counting_root_and_hopf_variant(self):
        from decimal import Decimal
        gamma, beta, residue = counting_root(lambda k: (Decimal(k * (k + 2)) / 3).sqrt())
        self.assertEqual(format(gamma, '.10f'), '1.8646997646')
        self.assertEqual(format(beta, '.10f'), '0.5494056410')
        self.assertLess(abs(residue), Decimal(10) ** -40)

    def test_impact_of_counting_postulate_lists_dependents_and_open_guards(self):
        snapshot = create_snapshot(self.db, 'frame-premises-test')['snapshot_hash']
        result = impact_report(self.db, snapshot, [self.records['counting_premise']])
        affected = set(result['affected_versions'])
        self.assertIn(self.records['seeds']['beta_sym'], affected)
        self.assertIn(self.records['seeds']['gamma_l'], affected)
        for version in self.records['dependents'].values():
            self.assertIn(version, affected)
        self.assertIn(self.records['guards'][1], result['affected_guards'])
        self.assertIn(self.records['receipts']['counting_root']['receipt_hash'], result['affected_receipts'])
        self.assertNotIn(self.records['receipts']['frame_maps']['receipt_hash'], result['affected_receipts'])
        none = impact_report(self.db, snapshot, [self.records['frame_equality']])
        self.assertEqual(none['dependent_versions'], [])

    def test_snapshot_integrity_with_new_receipts(self):
        snapshot = create_snapshot(self.db, 'frame-premises-test')['snapshot_hash']
        self.assertEqual(inspect_snapshot(read_snapshot(self.db, snapshot))['result'], 'passed')

    def test_cross_frame_dependency_is_flagged_until_a_bridge_is_declared(self):
        snapshot = create_snapshot(self.db, 'frame-premises-test')['snapshot_hash']
        selection = select_versions(self.db, snapshot, [self.records['seeds']['beta_sym']])
        kinds = [f['kind'] for f in selection['findings']]
        self.assertIn('declared-dependency', kinds)


if __name__ == '__main__':
    unittest.main()
