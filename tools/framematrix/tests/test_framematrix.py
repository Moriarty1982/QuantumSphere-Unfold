import itertools
import json
import math
import pathlib
import unittest

from framematrix import (ARTEN, ETA, FRAMES, GAMMA_L, REGISTER, Singulaer, matrix, relative_rapiditaet,
                         umrechnung, werkzeug)

REPO = pathlib.Path(__file__).resolve().parents[3]
JSON = REPO / "notes" / "anleitungen" / "frame_werkzeug_matrix.json"
OHNE_P = ("R", "M", "T")


class Zahlen(unittest.TestCase):
    def test_bekannte_werte(self):
        self.assertAlmostEqual(math.cosh(ETA), 1.1968082, places=6)
        self.assertAlmostEqual(GAMMA_L, 1.8646996, places=6)
        # Relativgeschwindigkeit M gegen T (H319)
        self.assertAlmostEqual(math.tanh(abs(relative_rapiditaet("M", "T"))), 0.8440405, places=6)

    def test_zeit_r_nach_m_ist_cosh_eta_nicht_gamma_l(self):
        self.assertAlmostEqual(umrechnung("R", "M", "zeit").faktor, 1.1968082, places=6)
        self.assertAlmostEqual(umrechnung("M", "T", "zeit").faktor, GAMMA_L, places=6)
        self.assertAlmostEqual(umrechnung("R", "M", "zeit_z1").faktor, GAMMA_L, places=6)
        self.assertEqual(umrechnung("R", "M", "zeit_z1").status, "Lesart")

    def test_feldenergie_r_m(self):
        u = umrechnung("R", "M", "feldenergie")
        self.assertAlmostEqual(u.faktor, GAMMA_L, places=6)
        self.assertEqual(u.status, "belegt")
        self.assertEqual(umrechnung("M", "T", "feldenergie").status, "Lesart")


class Struktur(unittest.TestCase):
    def test_diagonale_identitaet(self):
        for art in ARTEN:
            kon = "ott" if art == "temperatur" else None
            for f in FRAMES:
                u = umrechnung(f, f, art, kon)
                self.assertEqual(u.abbildung, "Identität")
                if u.faktor is not None:
                    self.assertEqual(u.faktor, 1.0)

    def test_skalar_ueberall_eins(self):
        for a, b in itertools.product(FRAMES, FRAMES):
            self.assertEqual(umrechnung(a, b, "skalar").faktor, 1.0)

    def test_lichtpunkt_singulaer(self):
        for art in ("zeit", "rate", "doppler", "feldenergie", "maske_mischung"):
            for f in OHNE_P:
                with self.assertRaises(Singulaer):
                    umrechnung(f, "P", art)
                with self.assertRaises(Singulaer):
                    umrechnung("P", f, art)

    def test_rapiditaet_komposition_und_inverse(self):
        for a, b, c in itertools.product(OHNE_P, repeat=3):
            self.assertAlmostEqual(relative_rapiditaet(a, c),
                                   relative_rapiditaet(a, b) + relative_rapiditaet(b, c), places=12)
            self.assertAlmostEqual(relative_rapiditaet(a, b), -relative_rapiditaet(b, a), places=12)

    def test_doppler_multiplikativ_und_invers(self):
        for a, b, c in itertools.product(OHNE_P, repeat=3):
            ab = umrechnung(a, b, "doppler").faktor
            bc = umrechnung(b, c, "doppler").faktor
            self.assertAlmostEqual(umrechnung(a, c, "doppler").faktor, ab * bc, places=12)
            self.assertAlmostEqual(ab * umrechnung(b, a, "doppler").faktor, 1.0, places=12)

    def test_zeitfaktoren_nicht_multiplikativ_h520(self):
        # Auf einer Linie: cosh(a+b) − cosh a cosh b = sinh a sinh b ≠ 0 (H520) – nicht über Faktoren komponieren
        rm = umrechnung("R", "M", "zeit").faktor
        mt = umrechnung("M", "T", "zeit").faktor
        rt = umrechnung("R", "T", "zeit").faktor
        self.assertNotAlmostEqual(rt, rm * mt, places=3)

    def test_zeit_reziprok_symmetrisch(self):
        for a, b in itertools.product(OHNE_P, repeat=2):
            self.assertAlmostEqual(umrechnung(a, b, "zeit").faktor, umrechnung(b, a, "zeit").faktor, places=12)
            self.assertAlmostEqual(umrechnung(a, b, "zeit").faktor * umrechnung(a, b, "rate").faktor, 1.0, places=12)

    def test_dualitaet_jb(self):
        self.assertIn("J_B", umrechnung("M", "T", "dualitaet_jb").abbildung)
        self.assertIn("J_B", umrechnung("T", "M", "dualitaet_jb").abbildung)
        umrechnung("P", "P", "dualitaet_jb")
        with self.assertRaises(Singulaer):
            umrechnung("R", "M", "dualitaet_jb")

    def test_temperatur_braucht_konvention(self):
        with self.assertRaises(ValueError):
            umrechnung("R", "M", "temperatur")
        self.assertEqual(umrechnung("R", "M", "temperatur", "landsberg").faktor, 1.0)
        self.assertEqual(umrechnung("R", "M", "temperatur", "ott").status, "offen")

    def test_paarstatus(self):
        self.assertEqual(umrechnung("R", "M", "zeit").status, "belegt")
        self.assertEqual(umrechnung("M", "T", "zeit").status, "belegt")
        self.assertEqual(umrechnung("R", "T", "zeit").status, "Lesart")

    def test_maske_nur_r_nach_m_belegt(self):
        self.assertEqual(umrechnung("R", "M", "maske_mischung").status, "belegt")
        self.assertIn("+0.6175", umrechnung("R", "M", "maske_mischung").abbildung)
        self.assertEqual(umrechnung("M", "R", "maske_mischung").status, "Lesart")

    def test_matrix_vollstaendig(self):
        self.assertEqual(len(matrix("zeit")), 16)


class Register(unittest.TestCase):
    def test_json_und_register_gleich(self):
        daten = json.loads(JSON.read_text(encoding="utf-8"))
        self.assertEqual({w["id"] for w in daten["werkzeuge"]}, set(REGISTER))

    def test_werkzeuge_bauen_sich_selbst(self):
        for w in REGISTER.values():
            kon = "landsberg"
            for ziel in FRAMES:
                aus = w.uebersetze(ziel, kon)
                self.assertEqual(set(aus), set(w.groessen))
            self.assertIn("## Frame und Versatz", w.vorab_abschnitt("M", kon))

    def test_wkb_beispiel(self):
        aus = werkzeug("wkb_gamow").uebersetze("M")
        self.assertEqual(aus["S_E"].faktor, 1.0)
        self.assertAlmostEqual(aus["Rate Γ"].faktor, 1 / 1.1968082, places=6)


if __name__ == "__main__":
    unittest.main()
