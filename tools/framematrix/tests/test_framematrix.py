import itertools
import json
import math
import pathlib
import unittest

from framematrix import (ARTEN, ERZEUGER, ETA, FRAMES, GAMMA_L, PFADPAARE, REGISTER, Singulaer, Typfehler, Wert,
                         holonomie, pruefe_erzeuger, transport, transportiere, umrechnung, werkzeug)
from framematrix.gruppoid import STATUS_ORDNUNG, b_C, schwaechster

REPO = pathlib.Path(__file__).resolve().parents[3]
JSON = REPO / "notes" / "anleitungen" / "frame_werkzeug_matrix.json"
OHNE_P = ("R", "M", "T")


class Erzeuger(unittest.TestCase):
    def test_lage_der_frames(self):
        self.assertEqual(pruefe_erzeuger(), [])

    def test_p_fest_unter_schub_und_jb(self):
        for name in ("S", "J_B"):
            m = ERZEUGER[name].matrix
            self.assertAlmostEqual((m[0][0] + m[0][1]) / (m[1][0] + m[1][1]), 1.0, places=12)

    def test_inverse(self):
        for a, b, name in (("R", "M", "S"), ("M", "T", "D_MT"), ("R", "T", "D_RT")):
            t = transport([(a, b, name), (b, a, name + "⁻¹")])
            self.assertEqual(t.faktoren["zeit"], 1.0)
        t = transport([("M", "T"), ("T", "M")])  # J_B² = 1
        self.assertTrue(all(t.status[a] == "hergeleitet" for a in ARTEN))


class Zahlen(unittest.TestCase):
    def test_zeit_r_nach_m_ist_cosh_eta_nicht_gamma_l(self):
        self.assertAlmostEqual(umrechnung("R", "M", "zeit").faktor, 1.1968082, places=6)
        self.assertAlmostEqual(umrechnung("R", "M", "zeit_z1").faktor, GAMMA_L, places=6)
        self.assertEqual(umrechnung("R", "M", "zeit_z1").status, "Lesart")

    def test_feldenergie_r_m(self):
        self.assertAlmostEqual(umrechnung("R", "M", "feldenergie").faktor, GAMMA_L, places=12)
        self.assertAlmostEqual(1 / b_C(math.tanh(ETA)), GAMMA_L, places=12)

    def test_jb_macht_kinematik_offen(self):
        u = umrechnung("M", "T", "zeit")
        self.assertIsNone(u.faktor)
        self.assertEqual(u.status, "offen")

    def test_status_erbt_schwaechsten(self):
        self.assertEqual(schwaechster("hergeleitet", "Lesart", "gesetzt"), "Lesart")
        self.assertEqual(umrechnung("R", "M", "zeit").status, "gesetzt")  # β_sym über Z1
        self.assertIn("β_sym über Zählpostulat (Z1)", umrechnung("R", "M", "zeit").praemissen)
        self.assertEqual(umrechnung("R", "T", "feldenergie").status, "Lesart")
        t = transport([("R", "M"), ("M", "T", "D_MT")])
        self.assertTrue(any("H285 B2" in p for p in t.praemissen))  # gemischter Pfad: Frame = Höhe gesetzt


class Struktur(unittest.TestCase):
    def test_diagonale_identitaet(self):
        for art in ARTEN:
            for f in FRAMES:
                self.assertEqual(umrechnung(f, f, art).abbildung, "Identität")

    def test_skalar_ueberall_eins(self):
        for a, b in itertools.product(FRAMES, FRAMES):
            self.assertEqual(umrechnung(a, b, "skalar").faktor, 1.0)

    def test_lichtpunkt_singulaer(self):
        for art in ("zeit", "rate", "doppler", "feldenergie", "maske_mischung"):
            for f in OHNE_P:
                with self.assertRaises(Singulaer):
                    umrechnung(f, "P", art)

    def test_pfad_typfehler(self):
        with self.assertRaises(Typfehler):
            transport([("R", "M"), ("T", "M")])  # bricht ab
        with self.assertRaises(Typfehler):
            transport([("R", "M", "J_B")])  # J_B hat R nicht in der Domäne
        with self.assertRaises(Singulaer):
            transport([("R", "P")])

    def test_doppler_multiplikativ_auf_schubpfaden(self):
        rm = umrechnung("R", "M", "doppler").faktor
        mr = umrechnung("M", "R", "doppler").faktor
        self.assertAlmostEqual(rm * mr, 1.0, places=12)
        self.assertAlmostEqual(rm, math.exp(-ETA), places=12)


class Holonomie_(unittest.TestCase):
    def test_bekannte_befunde(self):
        # Befunde, keine Fehler: J_B und D_MT sind verschiedene Transporte M → T
        h = holonomie([("M", "T")], [("M", "T", "D_MT")])
        self.assertFalse(h.abbildung_gleich)
        self.assertAlmostEqual(h.multiplikator, -1.0, places=12)
        (a, b), (c, d) = h.schleife
        self.assertAlmostEqual(abs(a), 1 / GAMMA_L, places=12)
        self.assertAlmostEqual(abs(b), 2 * math.tanh(ETA) / (1 + math.tanh(ETA) ** 2), places=12)
        # R → T: direkte Dualitätsdrehung gegen Schub + D_MT: Schleife an R mit Multiplikator +γ_L, Feldenergie 1 gegen γ_L
        h = holonomie([("R", "T")], [("R", "M"), ("M", "T", "D_MT")])
        self.assertAlmostEqual(h.multiplikator, GAMMA_L, places=12)
        self.assertAlmostEqual(h.abweichungen["feldenergie"][1], GAMMA_L, places=12)
        h = holonomie([("R", "T")], [("R", "M"), ("M", "T")])
        self.assertAlmostEqual(h.multiplikator, -GAMMA_L, places=12)

    def test_triviale_schleifen(self):
        self.assertTrue(holonomie([("M", "T"), ("T", "M")], [("M", "R"), ("R", "M")]).trivial)

    def test_bericht_laeuft(self):
        for p1, p2 in PFADPAARE:
            holonomie(p1, p2)

    def test_endpunkte_muessen_gleich_sein(self):
        with self.assertRaises(Typfehler):
            holonomie([("R", "M")], [("R", "T")])


class Typen(unittest.TestCase):
    def test_wert_transport_und_status(self):
        w = Wert("R", "rate", 2.0)
        v = transportiere(w, [("R", "M")])
        self.assertEqual(v.frame, "M")
        self.assertAlmostEqual(v.zahl, 2.0 / math.cosh(ETA), places=12)
        self.assertEqual(v.status, "gesetzt")
        with self.assertRaises(Typfehler):
            transportiere(w, [("M", "T")])

    def test_werkzeug_typpruefung(self):
        wkb = werkzeug("wkb_gamow")
        with self.assertRaises(Typfehler):
            wkb.nimm(**{"Rate Γ": Wert("M", "rate", 1.0)})  # falscher Frame
        with self.assertRaises(Typfehler):
            wkb.nimm(**{"Rate Γ": Wert("R", "zeit", 1.0)})  # falsche Art
        aus = wkb.gib("M", **{"S_E": Wert("R", "skalar", 3.0), "Rate Γ": Wert("R", "rate", 1.0)})
        self.assertEqual(aus["S_E"].zahl, 3.0)
        self.assertAlmostEqual(aus["Rate Γ"].zahl, 1 / math.cosh(ETA), places=12)

    def test_toolchain_als_pfad(self):
        aus = werkzeug("feldenergie_eb").gib("T", pfad=[("R", "M"), ("M", "T", "D_MT")], **{"u": Wert("R", "feldenergie", 1.0)})
        self.assertAlmostEqual(aus["u"].zahl, GAMMA_L, places=12)
        self.assertEqual(aus["u"].frame, "T")


class Register(unittest.TestCase):
    def test_json_und_register_gleich(self):
        daten = json.loads(JSON.read_text(encoding="utf-8"))
        self.assertEqual({w["id"] for w in daten["werkzeuge"]}, set(REGISTER))

    def test_werkzeuge_bauen_sich_selbst(self):
        for w in REGISTER.values():
            for ziel in FRAMES:
                aus = w.uebersetze(ziel, "landsberg")
                self.assertEqual(set(aus), set(w.groessen))
            self.assertIn("## Frame und Versatz", w.vorab_abschnitt("M", "landsberg"))

    def test_statusordnung(self):
        self.assertEqual(STATUS_ORDNUNG[0], "hergeleitet")


if __name__ == "__main__":
    unittest.main()
