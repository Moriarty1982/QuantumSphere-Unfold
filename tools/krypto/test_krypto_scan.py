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


class TestSpektrum(unittest.TestCase):
    """Spektral-Methode: exakte Identitäten, Fisher-Verteilung, Grenzen (METHODEN.md, Abschnitt spektrum)."""

    @classmethod
    def setUpClass(cls):
        cls.sp = ks.load_methods()["spektrum"]

    def test_wiener_chintschin_exakt(self):
        import cmath
        import math
        s = k419_stream()[:84]
        S = self.sp.periodogram(s)
        C = self.sp.cyclic_coincidences(s)
        n = len(s)
        for k in range(n):
            wk = sum(C[d] * cmath.exp(-2j * math.pi * k * d / n) for d in range(n))
            self.assertAlmostEqual(S[k], wk.real, delta=1e-9)
            self.assertAlmostEqual(0.0, wk.imag, delta=1e-9)
        # k = 0: S(0) = sum n_a^2 (nur Häufigkeiten); Parseval: sum_k S(k) = N * C(0) = N^2
        from collections import Counter
        self.assertAlmostEqual(S[0], sum(v * v for v in Counter(s).values()), delta=1e-9)
        self.assertAlmostEqual(sum(S), n * n, delta=1e-6)

    def test_fisher_formel(self):
        # Referenz Wolfram (krypto_gegenprobe_out.txt): m = 2: P(G > x) = 2(1-x) für x >= 1/2 ... allgemein siehe Formel
        self.assertAlmostEqual(self.sp.fisher_g_pvalue(0.6, 2), 0.8, places=12)
        self.assertAlmostEqual(self.sp.fisher_g_pvalue(0.4, 3), 3 * 0.6 ** 2 - 3 * 0.2 ** 2, places=12)
        self.assertAlmostEqual(self.sp.fisher_g_pvalue(1 / 3, 3), 1.0, places=12)

    def test_fisher_monte_carlo(self):
        import random
        r = random.Random(7)
        n, x = 41, 0.2
        m = (n - 1) // 2
        hits = 0
        trials = 600
        for _ in range(trials):
            g, _ = self.sp.fisher_g(self.sp.periodogram_numeric([r.gauss(0, 1) for _ in range(n)]))
            hits += g > x
        p = self.sp.fisher_g_pvalue(x, m)
        self.assertLess(abs(hits / trials - p), 4 * (p * (1 - p) / trials) ** 0.5 + 0.01)

    def test_feldsignal(self):
        x = self.sp.feldsignal(n=420, perioden=(7.0,), amplituden=(1.0,), rauschen=1.0, seed=2)
        g, k = self.sp.fisher_g(self.sp.periodogram_numeric(x))
        self.assertEqual(k, 60)  # 420 / 7
        self.assertLess(self.sp.fisher_g_pvalue(g, 209), 1e-6)
        noise = self.sp.feldsignal(n=420, perioden=(), amplituden=(), rauschen=1.0, seed=2)
        g0, _ = self.sp.fisher_g(self.sp.periodogram_numeric(noise))
        self.assertGreater(self.sp.fisher_g_pvalue(g0, 209), 0.01)

    def test_grenze_nyquist(self):
        # Periode 2 liegt im Nyquist-Bin k = N/2 und ist ausgeschlossen; Friedman sieht sie.
        s = list("01" * 60)
        self.assertEqual(ks.friedman_scan(s, lmax=10)["fundamental"], 2)
        self.assertAlmostEqual(self.sp.statistik(s), 0.0, places=9)


if __name__ == "__main__":
    unittest.main()


class TestPersistenz(unittest.TestCase):
    """Persistenz-Kette (persistenz.py); Referenzwerte aus der Wolfram-Gegenprobe vom 05.12.2026."""

    @classmethod
    def setUpClass(cls):
        import persistenz
        cls.pz = persistenz

    def test_k419_kette(self):
        out = self.pz.pipeline(k419_stream(), n_perm=99)
        self.assertEqual(out["bombe_sieb"]["ueberlebende"], [7])
        status = {r["L"]: r["status"] for r in out["bombe_sieb"]["protokoll"]}
        self.assertEqual(status[14], "Bombe")
        self.assertEqual(status[21], "Bombe")
        self.assertEqual(out["auslese"]["rangfolge"][0]["L"], 7)
        self.assertAlmostEqual(out["newton"]["periode"], 7.0, delta=0.05)

    def test_zufall_keine_periode(self):
        r = random.Random(8)
        out = self.pz.pipeline([r.choice("0123") for _ in range(400)], n_perm=99)
        self.assertEqual(out["bombe_sieb"]["ueberlebende"], [])
        self.assertNotIn("newton", out)

    def test_rotes_rauschen_markov_null(self):
        r = random.Random(9)
        s = ["0"]
        for _ in range(399):
            s.append(s[-1] if r.random() < 0.6 else r.choice([a for a in "0123" if a != s[-1]]))
        out = self.pz.pipeline(s, n_perm=99, null="markov")
        self.assertEqual(out["bombe_sieb"]["ueberlebende"], [])

    def test_wolfram_werte(self):
        s = k419_stream()[:300]
        chi, dof, p = self.pz.vielfaches_test(s, 7, 14)
        self.assertAlmostEqual(chi, 22.2530372677, places=8)
        self.assertEqual(dof, 18)
        self.assertAlmostEqual(p, 0.220944613723, places=9)
        sc = self.pz.kasiski_scores(s)
        self.assertAlmostEqual(sc[7], 5.25605966439, places=9)
        self.assertAlmostEqual(sc[14], 4.25543816035, places=9)

    def test_newton_frequenz(self):
        import math
        x = [math.cos(2 * math.pi * n / 7.3 + 0.4) for n in range(200)]
        nf = self.pz.newton_frequenz(x, 200 / 27)
        self.assertTrue(nf["konvergiert"])
        self.assertAlmostEqual(nf["omega"], 0.860831451698534442, places=10)  # Wolfram FindMaximum

    def test_newton_gedaempft(self):
        import math
        y = [0.3 + 1.5 * math.exp(-0.01 * n) * math.cos(0.8 * n + 0.2) for n in range(150)]
        g = self.pz.newton_gedaempft(y, 0.79)
        for k, v in (("gamma", 0.01), ("omega", 0.8), ("amplitude", 1.5), ("mu", 0.3)):
            self.assertAlmostEqual(g[k], v, places=8)
        self.assertAlmostEqual(g["guete_Q"], 40.00312487793922, places=6)

    def test_teilerregel(self):
        self.assertEqual(self.pz.teilerregel({2: 0.1, 3: 0.2, 4: 0.1, 6: 0.5, 12: 1.0}), 12)
        self.assertEqual(self.pz.teilerregel({2: 0.0, 3: 0.95, 6: 0.97, 9: 1.0}), 3)
        self.assertIsNone(self.pz.teilerregel({2: -0.1, 3: -0.2}))
