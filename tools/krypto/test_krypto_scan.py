"""Tests der Krypto-Werkzeuge. Aufruf aus dem Repo: python3 -m unittest discover -s tools/krypto -p 'test_*.py'"""
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import krypto_scan as ks  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def k419_stream():
    return ks.read_stream(os.path.join(HERE, "beispiel_k419_strom.txt"))


class TestK419(unittest.TestCase):
    """Werte aus Runde v4.10.0-r71 (k419_out.txt, Wolfram k419b_out.txt)."""

    def test_ic_values(self):
        s = k419_stream()
        self.assertEqual(len(s), 420)
        self.assertAlmostEqual(ks.ic(s), 0.31357, places=5)
        self.assertAlmostEqual(ks.friedman_column_ic(s, 7), 0.73374, places=5)

    def test_period_found(self):
        s = k419_stream()
        fr = ks.friedman_scan(s, lmax=21)
        self.assertEqual(fr["fundamental"], 7)
        self.assertEqual(fr["peaks"], [7, 14, 21])
        cand = ks.kasiski_period_candidates(ks.kasiski_distances(s), kmax=21)
        self.assertEqual(cand[0][0], 7)
        self.assertLessEqual(ks.best_period_pvalue(s, 21, n_perm=99)["p_global"], 0.01)

    def test_vernam_template(self):
        rec = ks.vernam_reconstruct(k419_stream(), 7)
        self.assertEqual("".join(rec["template"]), "2021120")
        self.assertGreater(rec["coverage"], 0.8)


class TestNull(unittest.TestCase):
    def test_random_stream_not_flagged(self):
        r = random.Random(5)
        s = [r.choice("0123") for _ in range(420)]
        rep = ks.full_report(s, n_perm=99)
        self.assertGreater(rep["period_null"]["p_global"], 0.01)
        self.assertGreater(rep["markov"]["perm_p_information_gain"], 0.01)
        self.assertIn("keine Periode", rep["verdict"])


class TestPieces(unittest.TestCase):
    def test_chi2_sf(self):
        # Referenzwerte (Wolfram: SurvivalFunction[ChiSquareDistribution[k], x])
        self.assertAlmostEqual(ks.chi2_sf(3.0, 1), 0.0832645166635504, places=10)
        self.assertAlmostEqual(ks.chi2_sf(10.0, 9), 0.3504852123233613, places=10)
        self.assertAlmostEqual(ks.chi2_sf(50.0, 3), 7.989179244951471e-11, delta=1e-22)

    def test_markov_detects_alternation(self):
        s = list("01" * 100)
        mk = ks.markov_surface(s, 1)
        self.assertAlmostEqual(mk["conditional_entropy_bits"], 0.0, places=12)
        self.assertAlmostEqual(mk["information_gain_bits"], 1.0, places=2)

    def test_berlekamp_massey(self):
        # LFSR x^4 + x + 1, Periode 15 -> lineare Komplexität 4
        st = [1, 0, 0, 0]
        while len(st) < 60:
            st.append(st[-4] ^ st[-3])
        self.assertEqual(ks.berlekamp_massey_gf2(st), 4)

    def test_chance_k235(self):
        out = ks.chance_estimate([0.7302, 0.1204, 0.17, 0.2882], 4, 0.0226, 36)
        self.assertAlmostEqual(out["A"]["expected_hits"], 1.3088, places=3)
        self.assertAlmostEqual(out["A"]["P_at_least_observed"], 0.0043, places=4)
        self.assertAlmostEqual(out["B"]["bonferroni"], 0.8136, places=4)

    def test_symbolize(self):
        self.assertEqual(ks.symbolize([1.0, -2.0, 0.0], "sign"), ["+", "-", "0"])
        self.assertEqual(ks.symbolize([1, 3, 3, 2], "diff"), ["u", "=", "d"])
        self.assertEqual(ks.window_hash(("a", "b")), ks.window_hash(["a", "b"]))


class TestErweiterungen(unittest.TestCase):
    """Vertrag jeder Methode in methoden/ (selbstadaptive Erweiterung): Felder, Nullmodell, Katalogeintrag."""

    def test_contract(self):
        methods = ks.load_methods()
        self.assertGreaterEqual(len(methods), 1)
        katalog = open(os.path.join(HERE, "METHODEN.md"), encoding="utf-8").read()
        for name, mod in methods.items():
            with self.subTest(methode=name):
                for feld in ("NAME", "BESCHREIBUNG", "ANLASS", "statistik", "selbsttest"):
                    self.assertTrue(hasattr(mod, feld), f"{name}: {feld} fehlt")
                self.assertIn(f"`{name}`", katalog, f"{name} fehlt in METHODEN.md")
                struktur, zufall = mod.selbsttest()
                _, p1 = ks.permutation_pvalue(struktur, mod.statistik, n_perm=199, seed=1)
                _, p2 = ks.permutation_pvalue(zufall, mod.statistik, n_perm=199, seed=1)
                self.assertLessEqual(p1, 0.01, f"{name} erkennt die eigene Struktur nicht")
                self.assertGreater(p2, 0.01, f"{name} schlägt bei Zufall an")

    def test_in_report(self):
        rep = ks.full_report(k419_stream(), n_perm=49)
        self.assertIn("laeufe", rep["erweiterungen"])


if __name__ == "__main__":
    unittest.main()
