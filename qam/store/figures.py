"""Figures as store objects: version hash, source hashes, premise trail and a recomputation check at build.

A figure version (object type ``figure``, schema v8) records

* ``generator`` (``module:function``), ``params``, ``lang`` and ``style``: how the figure is drawn;
* ``inputs``: every source file whose bytes define the drawing, each with its SHA256;
* ``data``: the numbers the figure shows (angles, heights, weights ...) and a comparison ``tolerance``;
* ``assumptions``: the settings the figure rests on, as explicit text;
* ``dependencies``: exact version hashes of the statements it depicts, linked as declared ``requires``.

Like a statement it carries a version hash over its identity, a source record (the generator file with
revision and locator) and open guards. ``check_figure`` recomputes the figure and compares the numbers,
verifies the input hashes against the current files and collects the premise trail: the dependency closure
over declared/reviewed edges with all open guards on it. ``build_figures`` checks every current figure
version and writes the files plus a manifest.

A passing check shows that the drawing still follows from its registered generator and inputs. It is no
review of the depicted statements, closes no guard and certifies no physics; OP1-OP5, C5 and C6/T2 stay open.
"""

import hashlib
import json
from pathlib import Path

from sqlalchemy import select

from qam.store.counterterms import (edges, open_guards, resolve, store_receipt, store_version,
                                    version_identity)
from qam.store.orm import store_session
from qam.store.registry import canonical, digest, link, require_text, source_record

FIGURE = 'figure'
CHECKER = 'qam-figure-check-v1'
MANIFEST = 'qam-figure-build-v1'
FIELDS = {'title', 'figure_id', 'lang', 'style', 'generator', 'params', 'data', 'tolerance', 'inputs',
          'assumptions', 'dependencies'}
SCOPE = ('Recomputation of a drawing from its registered generator and input files; no review of the depicted '
         'statements, no guard closure, no physical certification.')


def checker_hash():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def file_record(repo, path):
    root = Path(repo).resolve()
    relative = Path(path)
    if relative.is_absolute():
        raise ValueError('Input path must be repository-relative')
    target = (root / relative).resolve()
    target.relative_to(root)
    return {'path': target.relative_to(root).as_posix(), 'sha256': hashlib.sha256(target.read_bytes()).hexdigest()}


def validate_payload(payload):
    if not isinstance(payload, dict) or set(payload) != FIELDS:
        raise ValueError(f'figure payload requires exactly {sorted(FIELDS)}')
    for name in ('title', 'figure_id', 'lang', 'style', 'generator'):
        require_text(payload[name], name)
    if payload['generator'].count(':') != 1:
        raise ValueError('generator must be module:function')
    if not isinstance(payload['params'], dict) or not isinstance(payload['data'], dict) or not payload['data']:
        raise ValueError('params must be a mapping and data a nonempty mapping of shown numbers')
    tolerance = payload['tolerance']
    if isinstance(tolerance, bool) or not isinstance(tolerance, (int, float)) or tolerance < 0:
        raise ValueError('tolerance must be a nonnegative number')
    if not isinstance(payload['inputs'], list) or not payload['inputs']:
        raise ValueError('inputs must list the source files of the drawing')
    for item in payload['inputs']:
        if not isinstance(item, dict) or set(item) != {'path', 'sha256'}:
            raise ValueError('each input requires path and sha256')
        require_text(item['path'], 'input path')
        require_text(item['sha256'], 'input sha256')
    for name in ('assumptions', 'dependencies'):
        if not isinstance(payload[name], list):
            raise ValueError(f'{name} must be a list')
        for item in payload[name]:
            require_text(item, name)
    canonical(payload)  # rejects NaN and non-JSON values
    return payload


def register_figure(path, repo, request):
    """Register one figure version with its source, inputs, prerequisites and open guards."""
    fields = {'object_id', 'frame', 'status', 'payload', 'source', 'guards'}
    if not isinstance(request, dict) or set(request) != fields:
        raise ValueError(f'Figure registration requires exactly {sorted(fields)}')
    for name in ('object_id', 'frame', 'status'):
        require_text(request[name], name)
    if request['status'] not in {'imported-unreviewed', 'declared', 'conditional'}:
        raise ValueError('Registration does not grant review or withdrawal status')
    payload = validate_payload(request['payload'])
    for item in payload['inputs']:
        if file_record(repo, item['path']) != item:
            raise ValueError(f'Input SHA256 does not match current file bytes: {item["path"]}')
    source = source_record(repo, request['source'])
    if source['path'] not in {item['path'] for item in payload['inputs']}:
        raise ValueError('The generator source file must be one of the inputs')
    guards = request['guards']
    if not isinstance(guards, list):
        raise ValueError('guards must be a list')
    for guard in guards:
        if not isinstance(guard, dict) or set(guard) != {'title', 'obligation'}:
            raise ValueError('each guard requires title and obligation')
        require_text(guard['title'], 'guard title')
        require_text(guard['obligation'], 'guard obligation')
    with store_session(path) as (session, models):
        for dependency in payload['dependencies']:
            target = session.get(models.qstore_versions, dependency)
            if target is None or target.frame != request['frame']:
                raise ValueError('Figure dependencies require registered versions in the same frame')
        version, _ = store_version(session, models, request['object_id'], FIGURE, request['frame'],
                                   request['status'], payload, source)
        for dependency in dict.fromkeys(payload['dependencies']):
            link(session, models, version, dependency, 'requires', 'declared',
                 'Statement depicted by a registered figure')
        stored = []
        for guard in guards:
            guard_payload = {'title': guard['title'], 'obligation': guard['obligation'], 'source': source}
            key = digest({'format': 'qstore-guard-v1', 'subject': version, 'target': None, 'status': 'open',
                          'payload': guard_payload})
            if session.get(models.qstore_guards, key) is None:
                session.add(models.qstore_guards(guard_hash=key, subject_version=version, target_version=None,
                                                 status='open', payload_json=canonical(guard_payload)))
                session.add(models.qstore_ledger(event_type='GUARD', payload_json=canonical({'guard_hash': key})))
            stored.append(key)
    return {'version_hash': version, 'status': request['status'], 'guards': stored}


def compare(stored, fresh, tolerance, where=''):
    """Paths at which recomputed numbers differ from the stored ones (numbers within tolerance agree)."""
    if isinstance(stored, dict) and isinstance(fresh, dict):
        issues = [f'{where}/{key}: missing' for key in sorted(set(stored) ^ set(fresh))]
        for key in sorted(set(stored) & set(fresh)):
            issues += compare(stored[key], fresh[key], tolerance, f'{where}/{key}')
        return issues
    if isinstance(stored, list) and isinstance(fresh, list):
        if len(stored) != len(fresh):
            return [f'{where}: length {len(stored)} != {len(fresh)}']
        return [issue for index, (a, b) in enumerate(zip(stored, fresh))
                for issue in compare(a, b, tolerance, f'{where}[{index}]')]
    numbers = (int, float)
    if isinstance(stored, numbers) and isinstance(fresh, numbers) and not isinstance(stored, bool) \
            and not isinstance(fresh, bool):
        return [] if abs(stored - fresh) <= tolerance else [f'{where}: {stored} != {fresh}']
    return [] if stored == fresh else [f'{where}: {stored!r} != {fresh!r}']


def premise_trail(session, models, version):
    """Dependency closure over declared/reviewed edges with kind, title, status and open guards per version."""
    resolved = resolve(session, models, version)
    forward, _ = edges(session, models)
    nodes = []
    for key in resolved['closure']:
        identity = version_identity(session, models, key)
        nodes.append({'version': key, 'object_id': identity['object_id'], 'kind': identity['kind'],
                      'status': identity['status'], 'frame': identity['frame'],
                      'title': identity['payload'].get('title', ''),
                      'requires': sorted(target for target, _ in forward.get(key, set())),
                      'open_guards': open_guards(session, models, key)})
    return {'figure': version, 'nodes': nodes,
            'open_guards': sorted({guard['guard_hash'] for node in nodes for guard in node['open_guards']}),
            'counterterms': resolved['counterterms']}


def default_render(payload):
    from qam.tools.plot_figures import resolve as resolve_generator
    from qam.tools import plot_style

    with plot_style.style(payload['style'], screen_rc_for(payload)):
        return resolve_generator(payload['generator'])(lang=payload['lang'], **payload['params'])


def screen_rc_for(payload):
    from qam.tools.plot_figures import FIGURES

    return FIGURES.get(payload['figure_id'], {}).get('screen_rc')


def check_version(session, models, repo, version, render):
    identity = version_identity(session, models, version)
    if identity['kind'] != FIGURE:
        raise ValueError(f'Version {version} is not a figure')
    payload = identity['payload']
    stale = []
    for item in payload['inputs']:
        try:
            current = file_record(repo, item['path'])['sha256']
        except (OSError, ValueError):
            current = None
        if current != item['sha256']:
            stale.append({'path': item['path'], 'stored': item['sha256'], 'current': current})
    trail = premise_trail(session, models, version)
    rendered, mismatches, error = None, [], None
    if not stale:
        try:
            rendered = render(payload)
            mismatches = compare(payload['data'], json.loads(canonical(rendered.data)), payload['tolerance'])
        except Exception as exc:  # the receipt records why the figure could not be rebuilt
            error = f'{type(exc).__name__}: {exc}'
    result = 'blocked' if stale or error else ('failed' if mismatches else 'passed')
    inputs = {key: version_identity(session, models, key) for key in [version] + payload['dependencies']}
    receipt = {'format': 'qstore-receipt-v1', 'checker': CHECKER, 'checker_hash': checker_hash(), 'result': result,
               'inputs': inputs, 'figure': version, 'stale_inputs': stale, 'mismatches': mismatches,
               'error': error, 'open_guards': trail['open_guards'], 'scope': SCOPE}
    receipt_hash = store_receipt(session, models, CHECKER, result, receipt, inputs, 'FIGURE-CHECK')
    return {'figure': version, 'figure_id': payload['figure_id'], 'lang': payload['lang'], 'result': result,
            'receipt_hash': receipt_hash, 'stale_inputs': stale, 'mismatches': mismatches, 'error': error,
            'premise_trail': trail}, rendered


def current_figures(session, models):
    """Latest stored version of every figure object (order of the STORE ledger events)."""
    order = {}
    for event in session.scalars(select(models.qstore_ledger).where(models.qstore_ledger.event_type == 'STORE')
                                 .order_by(models.qstore_ledger.event_id)):
        order[json.loads(event.payload_json)['version_hash']] = event.event_id
    latest = {}
    figure_ids = set(session.scalars(select(models.qstore_objects.object_id)
                                     .where(models.qstore_objects.object_type == FIGURE)))
    for row in session.scalars(select(models.qstore_versions).where(models.qstore_versions.object_id.in_(figure_ids))):
        if row.object_id not in latest or order.get(row.version_hash, 0) > order.get(latest[row.object_id], 0):
            latest[row.object_id] = row.version_hash
    return [latest[key] for key in sorted(latest)]


def check_figures(path, repo, versions=None, render=default_render):
    with store_session(path) as (session, models):
        selected = versions or current_figures(session, models)
        results = [check_version(session, models, repo, key, render)[0] for key in selected]
    return summary(results)


def summary(results):
    overall = 'passed' if results and all(item['result'] == 'passed' for item in results) else \
        ('blocked' if not results else 'failed')
    return {'format': 'qam-figure-check-report-v1', 'result': overall, 'figures': results, 'scope': SCOPE}


def build_figures(path, repo, out, formats=None, render=default_render, versions=None):
    """Check every current figure, write the files of each and a manifest with hashes and premise trails."""
    from qam.tools import plot_export, plot_figures, plot_style

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    entries = []
    with store_session(path) as (session, models):
        for key in versions or current_figures(session, models):
            checked, rendered = check_version(session, models, repo, key, render)
            payload = version_identity(session, models, key)['payload']
            files = {}
            if rendered is not None:
                spec = plot_figures.FIGURES.get(payload['figure_id'], {})
                chosen = tuple(formats or spec.get('order', ('png', 'pdf')))
                with plot_style.style(payload['style'], screen_rc_for(payload)):
                    files = plot_export.save(rendered, out, f'{payload["figure_id"]}_{payload["lang"]}', chosen)
                plot_export.close(rendered)
            entries.append({**checked, 'object_id': version_identity(session, models, key)['object_id'],
                            'title': payload['title'], 'assumptions': payload['assumptions'],
                            'dependencies': payload['dependencies'], 'inputs': payload['inputs'], 'files': files})
    report = summary(entries)
    manifest = {'format': MANIFEST, 'result': report['result'], 'figures': entries, 'scope': SCOPE,
                'publication_ready': False}
    manifest_hash = digest(manifest)
    (out / 'figures-manifest.json').write_text(json.dumps({'manifest_hash': manifest_hash, **manifest},
                                                          ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return {'manifest_hash': manifest_hash, **manifest}


def catalogue_request(repo, figure_id, lang='de', frame='unspecified', dependencies=(), style='screen',
                      render=default_render, revision='working-tree'):
    """Build the registration request of a catalogue figure; renders it once to record the shown numbers."""
    from qam.tools import plot_figures

    spec = plot_figures.entry(figure_id)
    paths = list(dict.fromkeys(spec['sources'] + plot_figures.COMMON))
    payload = {'title': spec['title'], 'figure_id': figure_id, 'lang': lang, 'style': style,
               'generator': spec['generator'], 'params': spec['params'], 'data': {}, 'tolerance': 0.0,
               'inputs': [file_record(repo, item) for item in paths], 'assumptions': spec['assumptions'],
               'dependencies': list(dependencies)}
    rendered = render(payload)
    from qam.tools import plot_export

    plot_export.close(rendered)
    payload['data'] = json.loads(canonical(rendered.data))
    payload['tolerance'] = rendered.tolerance
    generator = spec['sources'][0]
    source = {**file_record(repo, generator), 'revision': revision, 'locator': spec['generator'].split(':')[1]}
    return {'object_id': f'figure:{figure_id}:{lang}', 'frame': frame, 'status': 'declared', 'payload': payload,
            'source': source,
            'guards': [{'title': 'Depicted content unreviewed',
                        'obligation': 'The statements and settings this figure depicts are reviewed separately; '
                                      'a passing figure check does not review them.'}]}


def register_catalogue_figure(path, repo, figure_id, lang='de', frame='unspecified', depicts=(), style='screen',
                              render=default_render):
    """Register a catalogue figure; ``depicts`` are object ids whose latest versions become dependencies."""
    dependencies, missing = [], []
    with store_session(path) as (session, models):
        order = {json.loads(event.payload_json)['version_hash']: event.event_id for event in session.scalars(
            select(models.qstore_ledger).where(models.qstore_ledger.event_type == 'STORE'))}
        for object_id in depicts:
            rows = list(session.scalars(select(models.qstore_versions)
                                        .where(models.qstore_versions.object_id == object_id)))
            if not rows:
                missing.append(object_id)
                continue
            dependencies.append(max(rows, key=lambda row: order.get(row.version_hash, 0)).version_hash)
    request = catalogue_request(repo, figure_id, lang, frame, dependencies, style, render)
    for object_id in missing:
        request['guards'].append({'title': 'Depicted statement not in store',
                                  'obligation': f'{object_id} is named as depicted but is not registered in this store.'})
    return register_figure(path, repo, request)
