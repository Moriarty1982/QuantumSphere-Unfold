"""Writing QAM figures: PNG/PDF as before, plus SVG and TikZ/PGF with the fonts of the papers.

TikZ route: matplotlib's PGF backend writes ``<name>.pgf`` (PGF/TikZ picture code that a paper
includes with ``\\input{<name>.pgf}``) and a small ``<name>.tikz.tex`` standalone wrapper that compiles it
with the same preamble as the papers (T1, Latin Modern / Computer Modern, amssymb). Text in the PGF file
is set by LaTeX, so the figure inherits the paper's fonts exactly. Writing PGF needs a LaTeX installation
(pdflatex) because the backend measures text through LaTeX; SVG, PDF and PNG do not.

tikzplotlib is not used: it is unmaintained and fails with current matplotlib versions.
"""

from dataclasses import dataclass, field
import hashlib
from pathlib import Path
import shutil

from qam.tools import plot_style

FORMATS = ('png', 'pdf', 'svg', 'pgf')


@dataclass
class Rendered:
    """A built figure with the numbers it shows (``data``), its save options and the generator's text log."""
    figure: object
    data: dict
    save_kwargs: dict = field(default_factory=dict)
    log: list = field(default_factory=list)
    tolerance: float = 1e-9


def latex_available():
    return shutil.which('pdflatex') is not None


def tikz_wrapper(name):
    """Standalone LaTeX file that sets the PGF picture on a page of exactly its size (base LaTeX only)."""
    return '\n'.join([
        r'\documentclass{article}', plot_style.latex_preamble(), r'\usepackage{pgf}',
        r'\newsavebox\qamfigure', r'\pagestyle{empty}',
        r'\begin{document}',
        r'\sbox\qamfigure{\input{' + name + '.pgf}}',
        r'\pdfpagewidth=\wd\qamfigure \pdfpageheight=\dimexpr\ht\qamfigure+\dp\qamfigure\relax',
        r'\pdfhorigin=0pt \pdfvorigin=0pt',
        r'\shipout\box\qamfigure',
        r'\end{document}', ''])


def latex_text(text):
    """Adapt plain-text parts of a figure string for LaTeX: '~' is a tilde, a double space an en space."""
    parts = text.split('$')
    for index in range(0, len(parts), 2):  # even parts are outside math mode
        parts[index] = parts[index].replace('~', r'\textasciitilde{}').replace('  ', r'\enspace{}')
    return '$'.join(parts)


def save_pgf(fig, path, kwargs):
    import matplotlib.pyplot as plt
    from matplotlib.text import Text

    texts = [(artist, artist.get_text()) for artist in fig.findobj(Text) if artist.get_text()]
    try:
        for artist, text in texts:
            if text.count('$') % 2 == 0:
                artist.set_text(latex_text(text))
        with plt.rc_context({'pgf.texsystem': 'pdflatex', 'pgf.rcfonts': False,
                             'pgf.preamble': plot_style.latex_preamble()}):
            fig.savefig(path, backend='pgf', **kwargs)
    finally:
        for artist, text in texts:
            artist.set_text(text)


def save(rendered, out, name, formats=('png', 'pdf'), order=None):
    """Save one figure in the requested formats; returns {format: sha256 of the written file}."""
    import matplotlib.pyplot as plt

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    unknown = set(formats) - set(FORMATS)
    if unknown:
        raise ValueError(f'Unknown formats {sorted(unknown)}; supported: {FORMATS}')
    fig = rendered.figure
    written = {}
    for ext in (order or formats):
        if ext not in formats:
            continue
        path = out / f'{name}.{ext}'
        kwargs = dict(rendered.save_kwargs)
        if ext == 'svg':
            kwargs.setdefault('metadata', {'Date': None})
        if ext == 'pdf':
            kwargs.setdefault('metadata', {'CreationDate': None, 'ModDate': None})
        if ext == 'pgf':
            if not latex_available():
                raise RuntimeError('PGF/TikZ export needs pdflatex on PATH')
            save_pgf(fig, path, kwargs)
            # Raster parts (rasterized bands) are written next to the .pgf and referenced relative to it.
            (out / f'{name}.tikz.tex').write_text(tikz_wrapper(name), encoding='utf-8')
        elif ext == 'svg':
            with plt.rc_context({'svg.hashsalt': 'qam-figure'}):  # stable element ids, reproducible bytes
                fig.savefig(path, **kwargs)
        else:
            fig.savefig(path, **kwargs)
        written[ext] = hashlib.sha256(path.read_bytes()).hexdigest()
    return written


def close(rendered):
    import matplotlib.pyplot as plt

    plt.close(rendered.figure)
