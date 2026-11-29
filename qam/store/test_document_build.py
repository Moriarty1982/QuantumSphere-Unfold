import hashlib
import json
from pathlib import Path
import sqlite3
from contextlib import closing
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import zipfile

from qam.tools.build_v5_documents import finalize_package, git_metadata, log_findings, verify_export
from qam.tools.package_v5_documents import package
from qam.tools.v5_document_set import expected_documents, physics_edition_included

REPO = Path(__file__).resolve().parents[2]


def write_bundle(root, names):
    """Minimal authenticated build bundle with the given document keys."""
    release = json.loads((REPO / 'qam/editions/v5_release.json').read_text(encoding='utf-8'))
    tag = 'v' + release['version'].replace('.', '_')
    sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
    documents = {}
    with closing(sqlite3.connect(root / 'qam.sqlite3')) as db, db:
        db.execute('CREATE TABLE qstore_editions (edition_hash TEXT, snapshot_hash TEXT)')
        for name in names:
            entry = 'source/sources/research/v480-companion.tex' if name == 'full' else 'paper.tex'
            edition = root / 'editions' / name
            (edition / entry).parent.mkdir(parents=True, exist_ok=True)
            (edition / entry).write_text('% ' + name, encoding='utf-8')
            assembly = {'files': {entry: sha(edition / entry)}, 'entrypoint_export': entry,
                        'edition_hash': 'edition-' + name, 'snapshot_hash': 'snapshot'}
            (edition / 'assembly.json').write_text(json.dumps(assembly), encoding='utf-8')
            pdf = root / ('Quantum_Sphaera_Companion_' + tag + '_' + name + '.pdf')
            pdf.write_bytes(b'%PDF-' + name.encode())
            documents[name] = {'technical_check_passed': True, 'package_pdf': pdf.name, 'pdf_sha256': sha(pdf),
                               'findings': {'undefined_references': 0, 'multiply_defined_labels': 0,
                                            'rerun_requests': 0, 'overfull_boxes': 0},
                               'edition_hash': 'edition-' + name,
                               'assembly_sha256': sha(edition / 'assembly.json')}
            db.execute('INSERT INTO qstore_editions VALUES (?, ?)', ('edition-' + name, 'snapshot'))
    (root / 'provenance').mkdir()
    (root / 'provenance/build_v5_documents.py').write_text('# copy', encoding='utf-8')
    manifest = {'git_commit': 'abc', 'tracked_changes': False, 'build_complete': True, 'release': release,
                'snapshot_hash': 'snapshot', 'expected_documents': list(names), 'documents': documents}
    (root / 'build-manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
    files = sorted(p for p in root.rglob('*') if p.is_file())
    (root / 'SHA256SUMS.txt').write_text(''.join(sha(p) + '  ' + p.relative_to(root).as_posix() + '\n'
                                                 for p in files), encoding='utf-8')
    return tag


class DocumentBuildTests(unittest.TestCase):
    def test_container_git_trust_is_limited_to_one_checkout_and_command(self):
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            with patch('qam.tools.build_v5_documents.subprocess.check_output', return_value='abc\n') as run:
                self.assertEqual(git_metadata(root, 'rev-parse', 'HEAD'), 'abc')
            run.assert_called_once_with(['git', '-c', 'safe.directory=' + str(root), 'rev-parse', 'HEAD'],
                                        cwd=root, text=True)

    def test_missing_or_failed_document_never_completes_pair(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'physics.pdf').write_bytes(b'%PDF-physics')
            physics = {'technical_check_passed': True, 'package_pdf': 'physics.pdf'}
            self.assertFalse(finalize_package(root, {'documents': {'physics': physics}}))
            full = {'technical_check_passed': True, 'package_pdf': 'full.pdf'}
            self.assertFalse(finalize_package(root, {'documents': {'physics': physics, 'full': full}}))
            (root / 'full.pdf').write_bytes(b'%PDF-full')
            self.assertFalse(finalize_package(root, {'documents': {'physics': physics,
                'full': {**full, 'technical_check_passed': False}}}))
            self.assertTrue(finalize_package(root, {'documents': {'physics': physics, 'full': full}}))
            result = json.loads((root / 'build-manifest.json').read_text(encoding='utf-8'))
            self.assertFalse(result['publication_ready'])
            self.assertFalse(finalize_package(root, {'error': 'source changed',
                'documents': {'physics': physics, 'full': full}}))

    def test_physics_edition_ends_with_v5_6_0(self):
        for version in ('5.0.0', '5.5.0', '5.6.0', 'v5.6.0'):
            self.assertTrue(physics_edition_included(version))
            self.assertEqual(expected_documents(version), ('full', 'physics'))
        for version in ('5.7.0', '5.10.0', '6.0.0'):
            self.assertFalse(physics_edition_included(version))
            self.assertEqual(expected_documents(version), ('full',))
        self.assertEqual(expected_documents('5.7.0', 'include'), ('full', 'physics'))
        self.assertEqual(expected_documents('5.6.0', 'omit'), ('full',))
        with self.assertRaises(ValueError):
            physics_edition_included('5.7', 'auto')
        with self.assertRaises(ValueError):
            physics_edition_included('5.7.0', 'sometimes')

    def test_full_only_build_completes_without_physics(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'full.pdf').write_bytes(b'%PDF-full')
            full = {'technical_check_passed': True, 'package_pdf': 'full.pdf'}
            self.assertTrue(finalize_package(root, {'expected_documents': ['full'], 'documents': {'full': full}}))
            self.assertIn('full Companion candidate', (root / 'README.md').read_text(encoding='utf-8'))
            (root / 'physics.pdf').write_bytes(b'%PDF-physics')
            physics = {'technical_check_passed': True, 'package_pdf': 'physics.pdf'}
            # An unexpected extra document is as incomplete as a missing one.
            self.assertFalse(finalize_package(root, {'expected_documents': ['full'],
                                                     'documents': {'full': full, 'physics': physics}}))
            self.assertFalse(finalize_package(root, {'expected_documents': [], 'documents': {}}))

    def test_package_follows_the_version_rule(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'bundle').mkdir()
            tag = write_bundle(root / 'bundle', ('full',))
            with patch('qam.tools.package_v5_documents.expected_documents', return_value=('full', 'physics')):
                with self.assertRaisesRegex(ValueError, 'unexpected document set'):
                    package(root / 'bundle', root / 'paired', 'abc')
            with patch('qam.tools.package_v5_documents.expected_documents', return_value=('full',)):
                report = package(root / 'bundle', root / 'upload', 'abc')
            self.assertFalse(report['physics_edition_included'])
            files = sorted(p.name for p in (root / 'upload').iterdir())
            self.assertEqual(files, sorted(['Quantum_Sphaera_Companion_' + tag + '_full.pdf', 'qam.sqlite3',
                'build-manifest.json', 'Quantum_Sphaera_' + tag + '_english_sources.zip', 'package-manifest.json',
                'README.md', 'SHA256SUMS.txt']))
            with zipfile.ZipFile(root / 'upload' / ('Quantum_Sphaera_' + tag + '_english_sources.zip')) as z:
                self.assertFalse(any(n.startswith('editions/physics/') for n in z.namelist()))
                self.assertIn('editions/full/source/sources/research/v480-companion.tex', z.namelist())
                self.assertIn('One Object, Three Frames', z.read('README.md').decode())
            (root / 'pair').mkdir()
            write_bundle(root / 'pair', ('full', 'physics'))
            with patch('qam.tools.package_v5_documents.expected_documents', return_value=('full',)):
                with self.assertRaisesRegex(ValueError, 'unexpected document set'):
                    package(root / 'pair', root / 'stray', 'abc')
            with patch('qam.tools.package_v5_documents.expected_documents', return_value=('full', 'physics')):
                report = package(root / 'pair', root / 'paired-upload', 'abc')
            self.assertTrue(report['physics_edition_included'])
            self.assertTrue((root / 'paired-upload' / ('Quantum_Sphaera_Companion_' + tag + '_physics.pdf')).is_file())

    def test_export_hash_and_path_integrity(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'paper.tex').write_text('original', encoding='utf-8')
            manifest = {'files': {'paper.tex': hashlib.sha256(b'original').hexdigest()},
                        'entrypoint_export': 'paper.tex'}
            (root / 'assembly.json').write_text(json.dumps(manifest), encoding='utf-8')
            verify_export(root)
            (root / 'paper.tex').write_text('changed', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'changed'):
                verify_export(root)
            manifest['files'] = {'../outside.tex': 'anything'}
            (root / 'assembly.json').write_text(json.dumps(manifest), encoding='utf-8')
            with self.assertRaises(ValueError):
                verify_export(root)

    def test_log_diagnostics_preserve_layout_findings(self):
        findings = log_findings("LaTeX Warning: Reference `missing' on page 3 undefined.\n"
            "LaTeX Warning: There were multiply-defined labels.\n"
            "Label(s) may have changed. Rerun to get cross-references right.\n"
            "Overfull \\hbox (2pt too wide)")
        self.assertEqual(findings, {'undefined_references': 1, 'multiply_defined_labels': 1,
                                   'rerun_requests': 1, 'overfull_boxes': 1})
