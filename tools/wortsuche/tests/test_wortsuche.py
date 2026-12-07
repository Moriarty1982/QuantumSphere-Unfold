"""Tests der Such-Engine. Schnell (Standard) und lang (WORTSUCHE_LANG=1: kein W8 bis Länge 8, ca. 10–20 min).

Bekannte Ergebnisse der Erkundung „Frames im flachen Vier-Sektoren-Bild“:
- Punkt 60 / H527: W9 als gespiegeltes Sechser-Wort, 240 ganzzahlige Werte gespiegelter Sechser-Wörter.
- Punkt 62: kein Wort der Länge ≤ 8 ergibt W8 oder W8⁻¹ (2688 Automorphismen, 120 Bahnen der Anfangspaare).
- Punkt 63: W8 = c · W9 · c⁻¹, Länge 18.
"""
import json
import os
import sys
import unittest

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HIER))

from wortsuche.algebra import W, erzeuger, inverse_indizes, links_rechts, nullteiler, parse_wort, wort_name  # noqa: E402
from wortsuche.exakt import ganzzahliger_wert, gleich_ziel, gleiche_woerter, wort_numerisch  # noqa: E402
from wortsuche.modp import standard_paar  # noqa: E402
from wortsuche.suche import MatrixSuche  # noqa: E402
from wortsuche.symmetrie import automorphismen, bahn_vertreter, erzeuger_wirkung, stabilisator  # noqa: E402
from wortsuche.woerter import Guckloch, frei_kuerzen, normalform, vertauschen  # noqa: E402

W9_H527 = "Q[L(e1-e10)] Q[L(e1+e10)] Q[L(e2+e11)] Q[R(e2+e11)] Q[R(e1+e10)] Q[R(e1-e10)]"
C_P63 = "Q[L(e1-e10)] Q[L(e1-e11)] Q[L(e2-e9)] Q[R(e2-e9)] Q[R(e1-e11)] Q[R(e1-e10)]"
LANG = os.environ.get("WORTSUCHE_LANG") == "1"


def _expm(A):
    w, V = np.linalg.eig(A)
    return (V @ np.diag(np.exp(w)) @ np.linalg.inv(V)).real


class Grundlagen(unittest.TestCase):
    def test_zahlen(self):
        self.assertEqual(len(nullteiler()), 84)
        self.assertEqual(len(erzeuger()), 336)
        L, R = links_rechts()
        I = np.eye(16)
        for k in range(1, 16):
            self.assertTrue(np.array_equal(L[k] @ L[k], -I))
            self.assertTrue(np.array_equal(R[k] @ R[k], -I))

    def test_erzeuger_wie_expm(self):
        for g in (0, 1, 2, 3, 117, 335):
            A = erzeuger()[g].e * np.pi / 2 * erzeuger()[g].ganzzahlige_matrix() / np.sqrt(2)
            self.assertLess(np.abs(_expm(A) - wort_numerisch((g,))).max(), 1e-8)

    def test_inverse(self):
        inv = inverse_indizes()
        s = standard_paar()[0]
        for g in range(0, 336, 11):
            self.assertTrue(np.array_equal(s.mal(s.G[g], s.G[inv[g]]), np.eye(16)))
            self.assertTrue(gleiche_woerter((g, int(inv[g])), ()))

    def test_automorphismen(self):
        A = automorphismen()
        self.assertEqual(len(A), 2688)
        self.assertTrue(np.all(A.perm[:, 0] == 0) and np.all(A.perm[:, 8] == 8))
        P = erzeuger_wirkung()
        self.assertEqual(len(set(P[:, 0])), 168)
        self.assertEqual(len(stabilisator([W(8), W(8, True)])), 2688)
        self.assertEqual(len(bahn_vertreter(2)), 120)

    def test_vertauschen(self):
        C = vertauschen()
        self.assertEqual(int(C.sum()) // 2, 336)
        gs = erzeuger()
        for a, b in zip(*np.nonzero(C)):
            self.assertEqual(gs[a].z, gs[b].z)
            self.assertNotEqual(gs[a].seite, gs[b].seite)
        # exakt für ein Paar und die Relation Q_L(z)² = Q_R(z)⁻²
        a, b = (int(x) for x in np.argwhere(C)[0])
        self.assertTrue(gleiche_woerter((a, b), (b, a)))
        self.assertTrue(gleiche_woerter(parse_wort("Q[L(e1-e10)] Q[L(e1-e10)]"),
                                        parse_wort("Q⁻¹[R(e1-e10)] Q⁻¹[R(e1-e10)]")))


class BekannteErgebnisse(unittest.TestCase):
    def test_w9_h527_exakt(self):
        w = parse_wort(W9_H527)
        self.assertTrue(gleich_ziel(w, W(9)))
        self.assertFalse(gleich_ziel(w, W(9, True)))

    def test_baustein_c_punkt63(self):
        c = parse_wort(C_P63)
        m = ganzzahliger_wert(c)
        self.assertIsNotNone(m)
        self.assertEqual(m[0, 0], -1)
        self.assertEqual(abs(m[8, 9]), 1)
        self.assertIsNone(ganzzahliger_wert(c[:5]))

    def test_w8_laenge_18_und_kuerzung(self):
        w9 = parse_wort(W9_H527)
        c = parse_wort(C_P63)
        from wortsuche.algebra import inverses_wort
        w18 = c + w9 + inverses_wort(c)
        self.assertEqual(len(w18), 18)
        self.assertTrue(gleich_ziel(w18, W(8)))
        k = normalform(w18)
        self.assertEqual(len(k), 16)                 # Q_R(a) Q_R(a)⁻¹ an der rechten Naht
        self.assertTrue(gleich_ziel(k, W(8)))
        self.assertEqual(frei_kuerzen((0, int(inverse_indizes()[0]))), ())

    def test_falsches_ziel_wird_abgelehnt(self):
        w9 = parse_wort(W9_H527)
        self.assertFalse(gleich_ziel(w9, W(8)))
        self.assertFalse(gleich_ziel(w9[:5], W(9)))

    def test_suche_findet_w9_bei_laenge_6(self):
        S = MatrixSuche({"W9": W(9), "W9^-1": W(9, True)})
        for n in (3, 4, 5):
            self.assertEqual(S.suche(n).treffer, [])
        erg = S.suche(6)
        self.assertGreater(len(erg.treffer), 0)
        for w, name in erg.treffer[:5]:
            self.assertTrue(gleich_ziel(w, W(9, name.endswith("^-1"))))

    def test_kein_w8_bis_laenge_6(self):
        S = MatrixSuche({"W8": W(8), "W8^-1": W(8, True)})
        for n in range(1, 7):
            self.assertEqual(S.suche(n).treffer, [], f"Länge {n}")

    @unittest.skipUnless(LANG, "lang: WORTSUCHE_LANG=1")
    def test_kein_w8_bis_laenge_8(self):
        S = MatrixSuche({"W8": W(8), "W8^-1": W(8, True)})
        for n in (7, 8):
            erg = S.suche(n)
            self.assertEqual(erg.treffer, [], f"Länge {n}")
            self.assertEqual(erg.anfaenge, 120)

    def test_guckloch(self):
        g = Guckloch()
        w = parse_wort("Q[L(e1-e10)] Q[L(e1-e10)] Q[R(e1-e10)] Q[R(e1-e10)]")   # = 1
        self.assertEqual(g.kuerzen(w), ())


class Bibliothek_(unittest.TestCase):
    @unittest.skipUnless(LANG, "lang: WORTSUCHE_LANG=1")
    def test_spiegel6_240(self):
        from wortsuche.bibliothek import spiegel6
        b = spiegel6()
        self.assertEqual(len(b), 240)
        bild8 = [int(np.nonzero(x.matrix[:, 8])[0][0]) for x in b.liste()]
        self.assertEqual(sum(1 for i in bild8 if i != 8), 28)

    def test_speichern_laden(self):
        import tempfile
        from wortsuche.bibliothek import Bibliothek
        b = Bibliothek()
        self.assertTrue(b.hinzu(parse_wort(C_P63), herkunft="test"))
        self.assertFalse(b.hinzu(parse_wort("Q[L(e1+e10)]")))       # nicht ganzzahlig
        with tempfile.TemporaryDirectory() as d:
            pfad = os.path.join(d, "b.json")
            b.speichern(pfad)
            b2 = Bibliothek.laden(pfad, pruefen=True)
        self.assertEqual(len(b2), 1)
        self.assertEqual(wort_name(b2.liste()[0].wort), C_P63)


class Wolfram(unittest.TestCase):
    def test_skript(self):
        from wortsuche.wolfram import skript
        txt = skript({"W9": parse_wort(W9_H527)}, {"W9": W(9)})
        self.assertIn('{"L", {1, 10, -1}, 1}', txt)
        self.assertIn("Print[", txt)


if __name__ == "__main__":
    unittest.main()
