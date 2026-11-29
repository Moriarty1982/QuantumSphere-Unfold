import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError

from qam.store.editions import save_edition, read_edition, export_edition
from qam.store.orm import store_session
from qam.store.registry import register
from qam.store.snapshots import create_snapshot
from qam.tools.store_example import run
from qam.tools.configure_v5_editions import configure


class EditionTests(unittest.TestCase):
    def test_ordered_membership_revisions_guards_and_immutable_index(self):
        repo = Path(__file__).resolve().parents[2]
        source = 'qam/store/matrix_example.json'
        source_hash = hashlib.sha256((repo / source).read_bytes()).hexdigest()
        with TemporaryDirectory() as folder:
            root = Path(folder)
            db = root / 'store.sqlite3'
            example = run(db)
            candidate = register(db, repo, {'object_id': 'unreviewed-candidate', 'kind': 'definition',
                'frame': 'unspecified', 'status': 'imported-unreviewed',
                'source': {'path': source, 'sha256': source_hash, 'revision': 'test', 'locator': 'candidate'},
                'payload': {'title': 'Candidate only', 'body': 'RAW-CANDIDATE-BODY', 'scope': 'pending', 'assumptions': []}})['version_hash']
            snapshot = create_snapshot(db, 'edition-test')['snapshot_hash']
            request = {'edition_id': 'test-physics', 'title': 'Physics test', 'mode': 'selected-arguments',
                'snapshot_hash': snapshot, 'previous': None, 'entrypoint': None, 'source_files': {source: source_hash},
                'sections': [{'key': 'method', 'title': 'Method', 'members': [
                    {'version': example['seeds']['projector'], 'use': 'argument'},
                    {'version': example['seeds']['commuting-transport'], 'use': 'argument'}]},
                    {'key': 'future', 'title': 'Future', 'members': [{'version': candidate, 'use': 'candidate'}]}]}
            key = save_edition(db, repo, request)['edition_hash']
            self.assertEqual(save_edition(db, repo, request)['edition_hash'], key)
            self.assertEqual(create_snapshot(db, 'edition-test')['snapshot_hash'], snapshot)
            export_edition(db, repo, key, root / 'export')
            tex = (root / 'export/paper.tex').read_text(encoding='utf-8')
            self.assertIn('pending review', tex)
            self.assertNotIn('RAW-CANDIDATE-BODY', tex)
            self.assertLess(tex.index(r'\section{Method}'), tex.index(r'\section{Future}'))
            self.assertIn('passed', tex)
            revised = save_edition(db, repo, {**request, 'title': 'Revised', 'previous': key})['edition_hash']
            self.assertNotEqual(revised, key)
            self.assertEqual(read_edition(db, key)['title'], 'Physics test')
            with self.assertRaisesRegex(ValueError, 'stale'):
                save_edition(db, repo, {**request, 'title': 'Stale revision'})
            with self.assertRaises(IntegrityError):
                with store_session(db) as (session, models):
                    session.get(models.qstore_edition_sections, (key, 0)).title = 'Changed'
            bad = {**request, 'edition_id': 'unsafe', 'sections': [{'key': 'raw', 'title': 'Raw',
                'members': [{'version': candidate, 'use': 'argument'}]}]}
            with self.assertRaisesRegex(ValueError, 'candidates'):
                save_edition(db, repo, bad)

    def test_full_source_export_and_freshness_preflight(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            repo = root / 'repo'
            repo.mkdir()
            (repo / 'paper.tex').write_text(r'\documentclass{article}\begin{document}test\end{document}', encoding='utf-8')
            source_hash = hashlib.sha256((repo / 'paper.tex').read_bytes()).hexdigest()
            db = root / 'store.sqlite3'
            snapshot = create_snapshot(db, 'empty-source')['snapshot_hash']
            request = {'edition_id': 'full', 'title': 'Full', 'mode': 'manuscript-source', 'snapshot_hash': snapshot,
                'previous': None, 'entrypoint': 'paper.tex', 'source_files': {'paper.tex': source_hash},
                'sections': [{'key': 'all', 'title': 'Whole source', 'members': []}]}
            key = save_edition(db, repo, request)['edition_hash']
            export_edition(db, repo, key, root / 'export')
            self.assertEqual((root / 'export/source/paper.tex').read_bytes(), (repo / 'paper.tex').read_bytes())
            (repo / 'paper.tex').write_text('changed', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'source changed'):
                export_edition(db, repo, key, root / 'blocked')
            self.assertFalse((root / 'blocked').exists())

    def test_actual_two_editions_and_repeat_without_new_versions(self):
        # Historical paired assembly (packages v5.0.0 to v5.6.0), forced so the check survives the version bump.
        with TemporaryDirectory() as folder:
            root = Path(folder)
            db = root / 'store.sqlite3'
            first = configure(db, root / 'first', 'include')
            with store_session(db) as (session, models):
                count = session.scalar(select(func.count()).select_from(models.qstore_editions))
            second = configure(db, root / 'second', 'include')
            self.assertEqual(first['documents'], ['full', 'physics'])
            self.assertEqual((first['physics'], first['full']), (second['physics'], second['full']))
            self.assertEqual(first['physics_sections'], 7)
            self.assertEqual(first['full_statements'], 2468)
            full_sections = read_edition(db, first['full'])['sections']
            full_sources = first['document_index']['full']['source_files']
            self.assertCountEqual((section['title'] for section in full_sections), full_sources)
            self.assertIn('sources/research/parts/op5-illustrative-controls.tex', full_sources)
            figure = 'figures/op5_geometry_controls.pdf'
            self.assertEqual((root / 'first/physics' / figure).read_bytes(),
                             (root / 'first/full/source/sources/research' / figure).read_bytes())
            with store_session(db) as (session, models):
                self.assertEqual(count, session.scalar(select(func.count()).select_from(models.qstore_editions)))
            manifest = json.loads((root / 'first/physics/assembly.json').read_text(encoding='utf-8'))
            self.assertTrue(manifest['incomplete_argument_review'])
            self.assertTrue(all(s['technical_check']['result'] == 'passed' for s in manifest['sections_state']))
            self.assertEqual((root / 'first/physics/paper.tex').read_bytes(), (root / 'second/physics/paper.tex').read_bytes())
            article = (root / 'first/physics/paper.tex').read_text(encoding='utf-8')
            main = article.split(r'\appendix')[0]
            self.assertIn(r'\begin{abstract}', main)
            self.assertIn(r'\author{Marc Brendecke', main)
            self.assertIn('Version DOI: ' + json.loads((Path(__file__).resolve().parents[2] / 'qam/editions/v5_release.json').read_text(encoding='utf-8'))['version_doi'], main)
            self.assertIn('Concept DOI: 10.5281/zenodo.19210728', main)
            self.assertIn('Open research question: expansion and unequal string relaxation', main)
            self.assertNotIn('/ frame ', main)
            self.assertNotIn('pending review / version', main)
            self.assertNotIn('source statements are registered', main)
            self.assertIn('additional physical information', main)
            edition = read_edition(db, first['physics'])
            for key in ('core', 'method', 'particles', 'masses', 'geometry', 'limits'):
                path = 'qam/editions/v5_expanded_' + key + '.tex'
                self.assertIn(path, edition['source_files'])
                section = next(s for s in edition['sections'] if s['key'] == key)
                self.assertEqual(sum(m['use'] == 'prose' for m in section['members']), 2)
            self.assertIn('A complete physical example', main)
            self.assertIn('A regular balanced spectral packet', main)
            audit = (root / 'first/physics/audit.md').read_text(encoding='utf-8')
            self.assertIn('thm:SM', audit)
            self.assertIn('candidate', audit)

    def test_full_companion_only_from_v5_7_0(self):
        # Author decision of 28 November 2026: from v5.7.0 the package carries the full Companion only.
        with TemporaryDirectory() as folder:
            root = Path(folder)
            db = root / 'store.sqlite3'
            result = configure(db, root / 'only', 'omit')
            self.assertFalse(result['physics_edition'])
            self.assertEqual(result['documents'], ['full'])
            self.assertIsNone(result['physics'])
            self.assertEqual(result['physics_sections'], 0)
            self.assertEqual(result['full_statements'], 2468)
            self.assertFalse((root / 'only/physics').exists())
            self.assertFalse((root / 'only/physics-outline.md').exists())
            self.assertNotIn('physics', result['document_index'])
            edition = read_edition(db, result['full'])
            self.assertEqual(edition['entrypoint'], 'sources/research/v480-companion.tex')
            self.assertFalse(any(name.startswith('qam/editions/v5_physics') or name.startswith('qam/editions/v5_expanded_')
                                 for name in edition['source_files']))
            with store_session(db) as (session, models):
                ids = set(session.scalars(select(models.qstore_editions.edition_id)))
            self.assertEqual(ids, {'qsc-v5-full'})
