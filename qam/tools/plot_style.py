"""Shared look of all QAM figures: colours, frame and band names in DE/EN, font styles.

One palette serves both figure families, so a frame and the HS level drawn in the same colour
are recognisably the same hue in every figure:

    blue  #1f4e9c  frame R (rest frame)      band S (sedenions)
    red   #b3261e  frame M (matter frame)    band O (octonions)
    amber #c98a00  frame P (light point)     band H (quaternions)
    green #2e7d32  frame T (dual frame)      band C (complex numbers)
    grey  #6b6b6b  D(R) (opposite pole)      band R (real numbers)

The frame/band coincidence of colours is a drawing convention only, not a claimed identification.
Frame names follow the decision of round v4.10.0-r69 (rest frame, matter frame, dual frame, light point).

Two styles:
  ``screen``  matplotlib defaults (DejaVu Sans/mathtext; the look of the research-note figures, reproduces them);
  ``paper``   Latin Modern Roman / Computer Modern mathtext, matching the T1/Computer Modern papers.
"""

from contextlib import contextmanager

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

BLUE, RED, AMBER, GREEN, GREY = '#1f4e9c', '#b3261e', '#c98a00', '#2e7d32', '#6b6b6b'
INK, SOFT, SPHERE_FILL = '#222222', '#9aa0a6', '#eef1f5'
PURPLE, TEAL, LAVENDER = '#6a1b9a', '#00838f', '#b39ddb'

FRAME_COLOURS = {'R': BLUE, 'M': RED, 'P': AMBER, 'T': GREEN, 'Rd': GREY}
BAND_NAMES = ['R', 'C', 'H', 'O', 'S']
BAND_COLOURS = [GREY, GREEN, AMBER, RED, BLUE]
BAND_SYMBOLS = [r'$\mathbb{R}$', r'$\mathbb{C}$', r'$\mathbb{H}$', r'$\mathbb{O}$', r'$\mathbb{S}$']
BAND_DIMENSIONS = [1, 2, 4, 8, 16]

LANGUAGES = ('de', 'en')
FRAME_NAMES = {
    'de': {'R': 'Ruheframe', 'M': 'Materie-Frame', 'P': 'Lichtpunkt', 'T': 'Dual-Frame', 'Rd': 'D(R)'},
    'en': {'R': 'rest frame', 'M': 'matter frame', 'P': 'light point', 'T': 'dual frame', 'Rd': 'D(R)'},
}


def frame_label(lang, key):
    """'R  Ruheframe' etc.; the opposite pole keeps its bare symbol."""
    name = FRAME_NAMES[lang][key]
    return name if key == 'Rd' else f'{key}  {name}'


def decimal(lang, text):
    """German decimal comma; English text is returned unchanged."""
    return text.replace('.', ',') if lang == 'de' else text


def check_language(lang):
    if lang not in LANGUAGES:
        raise ValueError(f'Language must be one of {LANGUAGES}')
    return lang


STYLES = {
    'screen': {},
    'paper': {
        # Listing the families directly lets matplotlib fall back glyph by glyph (e.g. double-struck letters).
        'font.family': ['LM Roman 10', 'DejaVu Serif'],
        'font.serif': ['LM Roman 10', 'DejaVu Serif'],
        'mathtext.fontset': 'cm',
        'axes.unicode_minus': True,
        'svg.fonttype': 'path',
    },
}

# Characters used in figure texts that pdflatex cannot set from UTF-8 without a declaration.
LATEX_UNICODE = {
    0x1D538: r'\ensuremath{\mathbb{A}}', 0x2102: r'\ensuremath{\mathbb{C}}', 0x210D: r'\ensuremath{\mathbb{H}}',
    0x1D546: r'\ensuremath{\mathbb{O}}', 0x211D: r'\ensuremath{\mathbb{R}}', 0x1D54A: r'\ensuremath{\mathbb{S}}',
    0x25C4: r'\ensuremath{\blacktriangleleft}', 0x221A: r'\ensuremath{\surd}', 0x2082: r'\ensuremath{_2}',
    0x2248: r'\ensuremath{\approx}', 0x2192: r'\ensuremath{\to}', 0x2194: r'\ensuremath{\leftrightarrow}',
    0x2212: r'\ensuremath{-}', 0x00B7: r'\ensuremath{\cdot}', 0x2264: r'\ensuremath{\le}', 0x2265: r'\ensuremath{\ge}',
}


def latex_preamble():
    """Preamble shared by the PGF backend and the standalone TikZ wrapper (papers: T1 + Computer Modern)."""
    lines = [r'\usepackage[utf8]{inputenc}', r'\usepackage[T1]{fontenc}', r'\usepackage{lmodern}',
             r'\usepackage{amsmath,amssymb}']
    lines += [r'\DeclareUnicodeCharacter{%04X}{%s}' % (code, tex) for code, tex in sorted(LATEX_UNICODE.items())]
    return '\n'.join(lines)


@contextmanager
def style(name='screen', screen_rc=None):
    """Apply one named style for the duration of a figure build.

    ``screen_rc`` holds the exact settings a historical figure was drawn with; it applies to ``screen`` only,
    so ``paper`` always gets the paper fonts.
    """
    if name not in STYLES:
        raise ValueError(f'Style must be one of {sorted(STYLES)}')
    with plt.rc_context({**STYLES[name], **(screen_rc or {})} if name == 'screen' else STYLES[name]):
        yield
