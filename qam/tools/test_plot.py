"""QAM graphics module: shared style, reproduction of a research figure, SVG and TikZ/PGF export."""

import hashlib
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

PLOTTING = all(importlib.util.find_spec(name) for name in ('matplotlib', 'scipy', 'sympy'))
REPO = Path(__file__).resolve().parents[2]


@unittest.skipUnless(PLOTTING, 'matplotlib, scipy and sympy are needed for the graphics module')
class PlotModuleTests(unittest.TestCase):
    def test_palette_names_and_text_helpers(self):
        from qam.tools import plot_style as ps

        # One palette: frame and band colours are the same five hues (drawing convention only).
        self.assertEqual(set(ps.FRAME_COLOURS.values()), set(ps.BAND_COLOURS))
        self.assertEqual(ps.frame_label('de', 'T'), 'T  Dual-Frame')
        self.assertEqual(ps.frame_label('en', 'P'), 'P  light point')
        self.assertEqual(ps.decimal('de', '89.5°'), '89,5°')
        self.assertEqual(ps.decimal('en', '89.5°'), '89.5°')
        with self.assertRaises(ValueError):
            ps.check_language('fr')
        self.assertIn(r'\DeclareUnicodeCharacter{1D546}', ps.latex_preamble())

    def test_latex_text_keeps_math(self):
        from qam.tools.plot_export import latex_text

        self.assertEqual(latex_text('a ~ b $x~y$'), r'a \textasciitilde{} b $x~y$')
        self.assertEqual(latex_text('R  Ruheframe'), r'R\enspace{}Ruheframe')

    def test_module_reproduces_research_figures(self):
        """All five frame figures: module output equals the pre-module script, pixel for pixel, same machine.

        The comparison runs against a verbatim copy of the old script (testdata/) rather than the stored PNGs,
        because glyph rasterisation depends on the FreeType build (pip wheels vs. system FreeType).
        """
        from qam.tools.plot_figures import write
        import matplotlib.image as image
        import numpy as np

        legacy = Path(__file__).resolve().parent / 'testdata' / 'frames_kugelbild_legacy.py'
        with TemporaryDirectory() as old, TemporaryDirectory() as new:
            run = subprocess.run([sys.executable, str(legacy), '--lang', 'en', '--out', old],
                                 capture_output=True, text=True, timeout=300)
            self.assertEqual(run.returncode, 0, run.stderr[-2000:])
            for name in ('frames_A_kugel', 'frames_B_schnitt', 'frames_C_je_frame', 'frames_D_hc', 'frames_gesamt'):
                write(name, new, 'en', formats=('png',))
                a = image.imread(Path(old) / f'{name}_en.png')
                b = image.imread(Path(new) / f'{name}_en.png')
                self.assertEqual(a.shape, b.shape, name)
                self.assertEqual(float(np.abs(a - b).max()), 0.0, name)

    def test_svg_and_paper_style(self):
        from qam.tools.plot_figures import render, write
        from qam.tools.plot_export import close
        from matplotlib.text import Text

        with TemporaryDirectory() as folder:
            _, hashes = write('frames_B_schnitt', folder, 'en', 'paper', ('svg', 'pdf'))
            svg = (Path(folder) / 'frames_B_schnitt_en.svg').read_text(encoding='utf-8')
            self.assertIn('<svg', svg)
            self.assertNotIn('<dc:date>', svg)
            self.assertEqual(hashes['svg'], hashlib.sha256(svg.encode('utf-8')).hexdigest())
            _, again = write('frames_B_schnitt', folder, 'en', 'paper', ('svg',))
            self.assertEqual(again['svg'], hashes['svg'])
        rendered = render('frames_B_schnitt', 'en', 'paper')
        families = {text.get_fontfamily()[0] for text in rendered.figure.findobj(Text) if text.get_text()}
        close(rendered)
        self.assertEqual(families, {'LM Roman 10'})
        with self.assertRaises(ValueError):
            write('frames_B_schnitt', '.', 'en', formats=('eps',))

    @unittest.skipUnless(shutil.which('pdflatex'), 'pdflatex is needed for the PGF/TikZ export')
    def test_tikz_export_compiles_with_paper_preamble(self):
        from qam.tools.plot_figures import write

        with TemporaryDirectory() as folder:
            _, hashes = write('frames_B_schnitt', folder, 'de', 'paper', ('pgf',))
            pgf = (Path(folder) / 'frames_B_schnitt_de.pgf').read_text(encoding='utf-8')
            self.assertIn(r'\begin{pgfpicture}', pgf)
            self.assertIn(r'\enspace{}', pgf)
            self.assertIn('pgf', hashes)
            run = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error',
                                  'frames_B_schnitt_de.tikz.tex'], cwd=folder, capture_output=True, timeout=180)
            self.assertEqual(run.returncode, 0, run.stdout.decode('utf-8', 'replace')[-2000:])
            pdf = Path(folder) / 'frames_B_schnitt_de.tikz.pdf'
            self.assertTrue(pdf.read_bytes().startswith(b'%PDF'))
            if shutil.which('pdfinfo'):
                info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
                self.assertIn('Pages:           1', info)


if __name__ == '__main__':
    unittest.main()
