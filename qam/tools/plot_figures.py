"""Catalogue and command line of the QAM figures.

    python -m qam.tools.plot_figures list
    python -m qam.tools.plot_figures render baender_sphaere --lang en --out build/fig --formats png pdf svg pgf
    python -m qam.tools.plot_figures register baender_sphaere --db build/qam.sqlite3 [--depicts OBJECT_ID ...]
    python -m qam.tools.plot_figures check --db build/qam.sqlite3 [--version HASH ...]
    python -m qam.tools.plot_figures build --db build/qam.sqlite3 --out build/figures --formats png pdf svg

Each catalogue entry names a generator ``module:function`` that returns ``Rendered`` (figure plus the numbers
it shows), the source files whose bytes define the figure, and the settings (assumptions) the figure rests on.
``register`` stores a figure in the statement database like a statement (version hash, source hash, declared
``requires`` links to the depicted statements, open guards); ``check`` recomputes it and compares; ``build``
checks every registered figure and writes the files with a manifest. See qam/store/figures.py.
"""

import argparse
import importlib
import json
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[2]
COMMON = ['qam/tools/plot_style.py', 'qam/tools/plot_sphere.py', 'qam/tools/plot_export.py']

BANDS_ASSUMPTIONS = [
    'Rigid great circles on one common S^2, one per HS level R, C, H, O, S (model of H192/k400, set by hand).',
    'Weights 1, 2, 4, 8, 16 (dimension) and repulsion 1/sin; three further settings are drawn for comparison.',
    'Band width proportional to log2 dimension is display only.',
]
DEFORM_ASSUMPTIONS = BANDS_ASSUMPTIONS[:2] + [
    'S1 each band wants maximal length, outward pull proportional to weight = dimension (set, not derived).',
    'S2 elastic skin with fixed volume, stiffness m^2 (set).',
    'S3 the bands stay at their H192 positions, no back-reaction (set).',
    'S4 coupling strength free; drawn with largest displacement amp (set).',
]
FRAMES_ASSUMPTIONS = [
    'beta_sym = 0.5494056410 inserted from the counting postulate (r67); OP1 stays open.',
    'Frames R, M, P, T as states of one field doublet (E, B) of Convention F; names and ellipse are readings.',
]

FIGURES = {
    'baender_sphaere': dict(
        title='Five bands on the sphere (H192, k400; figure 1 of k420)',
        generator='qam.tools.plot_bands:baender_sphaere', params={},
        sources=['qam/tools/plot_bands.py'], assumptions=BANDS_ASSUMPTIONS, order=('png', 'pdf')),
    'baender_verformung': dict(
        title='Sphere under the five bands, tension law set by hand (figure 2 of k420)',
        generator='qam.tools.plot_bands:baender_verformung', params={'amp': 0.28, 'm2': 6.0},
        sources=['qam/tools/plot_bands.py'], assumptions=DEFORM_ASSUMPTIONS, order=('png', 'pdf')),
}
for _name, _title in (('frames_A_kugel', 'A: frames on the state sphere'),
                      ('frames_B_schnitt', 'B: section along the boost meridian'),
                      ('frames_C_je_frame', 'C: what is present in each frame'),
                      ('frames_D_hc', 'D: what the HC does'),
                      ('frames_gesamt', 'frames of Convention F and the HC, combined')):
    FIGURES[_name] = dict(title='Frame picture ' + _title + ' (26.11.2026)',
                          generator='qam.tools.plot_frames:' + _name, params={},
                          sources=['qam/tools/plot_frames.py'], assumptions=FRAMES_ASSUMPTIONS, order=('pdf', 'png'),
                          screen_rc={'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans'})


def entry(figure_id):
    if figure_id not in FIGURES:
        raise ValueError(f'Unknown figure {figure_id}; known: {sorted(FIGURES)}')
    return FIGURES[figure_id]


def resolve(generator):
    module, function = generator.split(':')
    return getattr(importlib.import_module(module), function)


def render(figure_id, lang='de', style='screen', **params):
    """Build one catalogue figure; returns Rendered."""
    from qam.tools import plot_style

    spec = entry(figure_id)
    with plot_style.style(style, spec.get('screen_rc')):
        return resolve(spec['generator'])(lang=lang, **{**spec['params'], **params})


def write(figure_id, out, lang='de', style='screen', formats=None, **params):
    """Render and save one figure under its historical name ``<id>_<lang>.<ext>``."""
    from qam.tools import plot_export, plot_style

    spec = entry(figure_id)
    with plot_style.style(style, spec.get('screen_rc')):
        rendered = resolve(spec['generator'])(lang=lang, **{**spec['params'], **params})
        hashes = plot_export.save(rendered, out, f'{figure_id}_{lang}', formats or spec['order'],
                                  order=None if formats else spec['order'])
    plot_export.close(rendered)
    return rendered, hashes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=['list', 'render', 'register', 'check', 'build'])
    parser.add_argument('figure', nargs='*')
    parser.add_argument('--lang', choices=['de', 'en'], default='de')
    parser.add_argument('--style', choices=['screen', 'paper'], default='screen')
    parser.add_argument('--formats', nargs='+')
    parser.add_argument('--out', type=Path, default=Path('build/figures'))
    parser.add_argument('--db', type=Path, default=Path('build/qam.sqlite3'))
    parser.add_argument('--repo', type=Path, default=REPO)
    parser.add_argument('--frame', default='unspecified')
    parser.add_argument('--depicts', nargs='*', default=[], help='object ids of depicted statements')
    parser.add_argument('--version', nargs='*', default=None, help='figure version hashes to check')
    args = parser.parse_args(argv)
    if args.command == 'list':
        for key, spec in FIGURES.items():
            print(f'{key:20s} {spec["title"]}')
        return 0
    if args.command == 'render':
        for figure_id in args.figure or list(FIGURES):
            rendered, hashes = write(figure_id, args.out, args.lang, args.style, args.formats)
            print('\n'.join(rendered.log + [json.dumps({'figure': figure_id, 'files': hashes})]))
        return 0
    from qam.store import figures

    if args.command == 'register':
        for figure_id in args.figure:
            result = figures.register_catalogue_figure(args.db, args.repo, figure_id, args.lang, args.frame,
                                                       args.depicts, args.style)
            print(json.dumps(result, indent=2))
        return 0
    if args.command == 'check':
        report = figures.check_figures(args.db, args.repo, args.version)
        print(json.dumps(report, indent=2))
        return 0 if report['result'] == 'passed' else 1
    report = figures.build_figures(args.db, args.repo, args.out, args.formats)
    print(json.dumps({k: report[k] for k in ('result', 'manifest_hash', 'figures')}, indent=2))
    return 0 if report['result'] == 'passed' else 1


if __name__ == '__main__':
    sys.exit(main())
