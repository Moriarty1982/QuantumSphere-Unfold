"""Build the pinned v5 document editions as one auditable draft package.

Up to v5.6.0 the package pairs the full Companion with the physics edition; from v5.7.0 on it
contains the full Companion only (qam.tools.v5_document_set, author decision of 28 November 2026).
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

from qam.tools.configure_v5_editions import configure
from qam.tools.v5_document_set import CHOICES, expected_documents


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git_metadata(repo, *arguments):
    """Trust only this checkout for one read-only Git invocation in containers."""
    repo = Path(repo).resolve()
    return subprocess.check_output(['git', '-c', 'safe.directory=' + str(repo), *arguments],
                                   cwd=repo, text=True).strip()


def verify_export(root):
    root = Path(root).resolve()
    manifest = json.loads((root / 'assembly.json').read_text(encoding='utf-8'))
    for name, expected in manifest['files'].items():
        path = (root / name).resolve()
        if not path.is_relative_to(root) or not path.is_file() or digest(path) != expected:
            raise ValueError('Export file missing or changed: ' + name)
    entry = (root / manifest['entrypoint_export']).resolve()
    if not entry.is_relative_to(root) or not entry.is_file():
        raise ValueError('Invalid exported entrypoint')
    return manifest, entry


def log_findings(text):
    return {
        'undefined_references': len(re.findall(r'(?:Reference|Citation)\s+[^\n]*?undefined|There were undefined (?:references|citations)', text)),
        'multiply_defined_labels': len(re.findall(r'multiply[- ]defined|multiply defined', text)),
        'rerun_requests': len(re.findall(r'Rerun to get|Please rerun|Rerun to get /PageLabels', text)),
        'overfull_boxes': len(re.findall(r'Overfull \\[hv]box', text)),
    }


def compile_document(entry, output):
    output.mkdir(parents=True, exist_ok=False)
    command = ['pdflatex', '-no-shell-escape', '-interaction=nonstopmode',
               '-halt-on-error', '-file-line-error', '-output-directory=' + str(output), entry.name]
    previous = None
    with (output / 'compiler-output.txt').open('wb') as stream:
        for passes in range(1, 7):
            result = subprocess.run(command, cwd=entry.parent, stdout=stream,
                                    stderr=subprocess.STDOUT, timeout=7200, check=False)
            if result.returncode:
                break
            state = {p.name: digest(p) for p in output.iterdir() if p.suffix in {'.aux', '.toc', '.out'}}
            if passes >= 2 and state == previous:
                break
            previous = state
    pdf = output / (entry.stem + '.pdf')
    log = output / (entry.stem + '.log')
    findings = log_findings(log.read_text(encoding='utf-8', errors='replace')) if log.exists() else None
    valid_pdf = pdf.is_file() and pdf.stat().st_size > 5 and pdf.read_bytes().startswith(b'%PDF-')
    passed = result.returncode == 0 and valid_pdf and findings is not None and not any(
        findings[k] for k in ('undefined_references', 'multiply_defined_labels', 'rerun_requests'))
    return {'returncode': result.returncode, 'passes': passes, 'pdf_present': valid_pdf,
            'technical_check_passed': passed, 'findings': findings}, pdf


def finalize_package(output, result):
    """Complete only if every expected document (default: the historical pair) built and passed."""
    output = Path(output)
    documents = result.get('documents', {})
    expected = set(result.get('expected_documents', ('full', 'physics')))
    result['build_complete'] = (not result.get('error') and bool(expected) and set(documents) == expected and
        all(d.get('technical_check_passed') and (output / d.get('package_pdf', '')).is_file()
            for d in documents.values()))
    result['publication_ready'] = False
    result['status'] = 'candidate-built' if result['build_complete'] else 'candidate-build-failed'
    result['scope'] = 'Technical document build only; unresolved scientific guards and argument reviews remain open.'
    (output / 'build-manifest.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    paired = 'physics' in expected
    lines = ['# Quantum Sphaera: ' + ('paired document' if paired else 'full Companion') + ' candidate', '',
             'This package is a release candidate, not a publication confirmation or proof certificate.', '',
             'Build status: ' + result['status'],
             ('Both PDFs' if paired else 'Full Companion PDF') + ' technically complete: ' + str(result['build_complete']),
             'Publication ready: False', '',
             'The full Companion preserves its complete source tree. ' + (
                 'The physics paper is a selected narrative edition.' if paired else
                 'From v5.7.0 the physics edition is no longer part of this package; the English physics paper '
                 'is the separate record "One Object, Three Frames".'),
             'See build-manifest.json and editions/*/assembly.json for exact snapshots, source hashes, findings and open review state.',
             'Overfull boxes are counted as layout findings; they still require editorial assessment.',
             'No DOI reservation, upload or publication is performed by this builder.', '']
    (output / 'README.md').write_text('\n'.join(lines), encoding='utf-8')
    paths = sorted(p for p in output.rglob('*') if p.is_file() and p.name != 'SHA256SUMS.txt')
    (output / 'SHA256SUMS.txt').write_text(''.join(digest(p) + '  ' + p.relative_to(output).as_posix() + '\n' for p in paths), encoding='utf-8')
    return result['build_complete']


def build(output, physics_edition='auto'):
    repo = Path(__file__).resolve().parents[2]
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    release = json.loads((repo / 'qam/editions/v5_release.json').read_text(encoding='utf-8'))
    names = expected_documents(release['version'], physics_edition)
    result = {'format': 'qsc-dual-document-build-v1', 'version': release['version'], 'release': release,
              'expected_documents': list(names), 'physics_edition': 'physics' in names,
              'physics_edition_choice': physics_edition, 'documents': {}}
    try:
        result['git_commit'] = git_metadata(repo, 'rev-parse', 'HEAD')
        result['tracked_changes'] = bool(git_metadata(repo, 'status', '--porcelain', '--untracked-files=no'))
        result['builder_sha256'] = digest(Path(__file__))
        result['editions_builder_sha256'] = digest(repo / 'qam/tools/configure_v5_editions.py')
        research_importer = repo / 'qam/tools/register_v5_research_notes.py'
        result['research_importer_sha256'] = digest(research_importer)
        index_tools = ('qam/tools/document_index.py', 'qam/tools/manuscript_inventory.py',
                       'qam/tools/v5_document_set.py')
        result['document_index_tools'] = {name: digest(repo / name) for name in index_tools}
        provenance = output / 'provenance'
        provenance.mkdir()
        for relative in ('qam/tools/build_v5_documents.py', 'qam/tools/configure_v5_editions.py',
                         'qam/tools/register_v5_research_notes.py',
                         *(('qam/store/physics_paper.py',) if 'physics' in names else ()),
                         'qam/store/requirements.txt', *index_tools):
            shutil.copyfile(repo / relative, provenance / Path(relative).name)
        editions = configure(output / 'qam.sqlite3', output / 'editions', 'include' if 'physics' in names else 'omit')
        if tuple(editions['documents']) != names:
            raise ValueError('Configured editions differ from the expected document set')
        result['snapshot_hash'] = editions['snapshot_hash']
        result['research_notes'] = editions['research_notes']
        result['document_index'] = editions['document_index']
        manifests = {name: verify_export(output / 'editions' / name) for name in names}
        full = manifests['full'][0]
        for name in names:
            other = manifests[name][0]
            if full['snapshot_hash'] != other['snapshot_hash'] or full['source_files'] != other['source_files']:
                raise ValueError('The editions do not share one source state')
        result['source_files'] = full['source_files']
        for name in names:
            manifest, entry = manifests[name]
            print('Compiling ' + name + ' edition', flush=True)
            report, pdf = compile_document(entry, output / 'compile' / name)
            verify_export(output / 'editions' / name)
            report.update({'edition_hash': manifest['edition_hash'],
                           'incomplete_argument_review': manifest['incomplete_argument_review'],
                           'assembly_sha256': digest(output / 'editions' / name / 'assembly.json')})
            if report['pdf_present']:
                filename = 'Quantum_Sphaera_Companion_v' + release['version'].replace('.', '_') + '_' + name + '.pdf'
                shutil.copyfile(pdf, output / filename)
                report.update({'package_pdf': filename, 'pdf_sha256': digest(output / filename)})
            result['documents'][name] = report
        # Detect source changes during a long compilation, not only before it.
        for name, expected in result['source_files'].items():
            if digest(repo / name) != expected:
                raise ValueError('Repository source changed during compilation: ' + name)
        for edition in ('full', 'historical'):
            for name, expected in result['document_index'][edition]['source_files'].items():
                if digest(repo / name) != expected:
                    raise ValueError('Indexed source changed during compilation: ' + name)
        for name, expected in result['document_index_tools'].items():
            if digest(repo / name) != expected:
                raise ValueError('Document index implementation changed during compilation: ' + name)
        if (digest(Path(__file__)) != result['builder_sha256']
                or digest(repo / 'qam/tools/configure_v5_editions.py') != result['editions_builder_sha256']
                or digest(research_importer) != result['research_importer_sha256']):
            raise ValueError('Build implementation changed during compilation')
    except Exception as error:
        result['error'] = type(error).__name__ + ': ' + str(error)
        # Even existing PDFs cannot override a failed source or provenance check.
        for report in result['documents'].values():
            report['technical_check_passed'] = False
    complete = finalize_package(output, result)
    print(json.dumps({'status': result['status'], 'build_complete': complete, 'output': str(output)}), flush=True)
    return 0 if complete else 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True, help='New directory for the complete draft package')
    parser.add_argument('--physics-edition', choices=CHOICES, default='auto',
                        help='auto (default): physics edition only for releases up to v5.6.0; include/omit override '
                             'it for inspection builds, which the Zenodo packager rejects if they break the rule')
    args = parser.parse_args()
    sys.exit(build(args.out, args.physics_edition))
