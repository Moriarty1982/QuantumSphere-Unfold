"""Tests for the MMA recipe lep.h227-masses (H227, r73.10, r75.3, r76.9).

Run from the repository root:
    python -m unittest discover -s qam/recipes -p "test_h227*.py"
"""

import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from qam import recipes  # noqa: E402
from qam.recipes import h227_masses as h227  # noqa: E402

BASE = {"recipe": "lep.h227-masses"}


def run(**extra):
    return h227.evaluate(dict(BASE, **extra))


class RecipeContract(unittest.TestCase):
    def test_registered(self):
        table = recipes.registry()
        self.assertIn("lep.h227-masses", table)
        self.assertIs(table["lep.h227-masses"][1], h227.evaluate)

    def test_outcome_shape_and_json(self):
        out = run()
        self.assertEqual(set(out), {"result", "obligations", "set_premises"})
        json.dumps(out, allow_nan=False)


class ContinueAtDefaults(unittest.TestCase):
    def setUp(self):
        self.out = run()
        self.res = self.out["result"]

    def test_no_obligations(self):
        self.assertEqual(self.out["obligations"], [])
        self.assertTrue(self.res["validity"]["admissible"])

    def test_branch_is_derived_data_branch(self):
        self.assertEqual(self.res["branch"]["Im"]["branch"], "pi/12-phi")
        self.assertEqual(self.res["branch"]["Re"]["branch"], "pi/6-phi")
        self.assertEqual(self.res["branch"]["class"], "derived")

    def test_values_match_k441(self):
        # k441_out.txt: m = 0.3789 / 8.8079 / 50.1113 meV, Sigma 59.298, m_beta 8.868, m_bb [1.285, 4.004], 3.490
        nu = self.res["neutrino_masses"]
        self.assertAlmostEqual(float(nu["nu1"]["value"]), 0.378922, places=5)
        self.assertAlmostEqual(float(nu["nu2"]["value"]), 8.80794, places=4)
        self.assertAlmostEqual(float(nu["nu3"]["value"]), 50.1113, places=3)
        self.assertAlmostEqual(float(self.res["sum_mnu"]["value"]), 59.2982, places=3)
        self.assertAlmostEqual(float(self.res["m_beta"]["value"]), 8.86767, places=4)
        lo, hi = map(float, self.res["m_betabeta"]["interval"])
        self.assertAlmostEqual(lo, 1.28528, places=4)
        self.assertAlmostEqual(hi, 4.00381, places=4)
        self.assertAlmostEqual(float(self.res["m_betabeta"]["brannen_sign_reading"]["value"]), 3.49018, places=4)
        self.assertAlmostEqual(float(self.res["charged_masses"]["tau"]["value"]), 1776.969, places=3)
        self.assertAlmostEqual(float(self.res["charged_masses"]["mu"]["value"]), 105.6583755, places=4)
        self.assertAlmostEqual(float(self.res["scales"]["M_e"]["value"]), 313.8564, places=4)
        self.assertAlmostEqual(float(self.res["scales"]["M_nu"]["value"]), 9.8830, places=4)
        self.assertEqual(self.res["oscillation"]["R"]["value"], "0.030839")
        self.assertEqual(self.res["ordering"]["value"], "normal")

    def test_roots_h99(self):
        roots = [float(r) for r in self.res["roots"]["Re"]]
        self.assertAlmostEqual(roots[0], -0.1958077, places=6)
        self.assertTrue(self.res["validity"]["h99_lightest_neutrino_root_negative"])

    def test_koide(self):
        k = self.res["koide"]
        for sector in ("Im", "Re"):
            self.assertAlmostEqual(float(k[sector]["K_signed_roots"]), 2 / 3, places=11)
        self.assertAlmostEqual(float(k["Im"]["K_principal_roots"]), 2 / 3, places=11)
        self.assertLess(float(k["Re"]["K_principal_roots"]), 2 / 3)

    def test_validity_numbers_match_k462(self):
        # k462: b^2 = +0.0350 (pi/6 - x) against -0.0335 (pi/6 + x); rejected Im branch root -0.379
        re = {c["branch"]: c for c in self.res["validity"]["Re"]["candidates"]}
        self.assertAlmostEqual(float(re["pi/6-phi"]["b_squared"]), 0.0350, places=4)
        self.assertAlmostEqual(float(re["pi/6+phi"]["b_squared"]), -0.0335, places=4)
        im = {c["branch"]: c for c in self.res["validity"]["Im"]["candidates"]}
        self.assertAlmostEqual(float(im["pi/4+phi"]["min_root"]), -0.379, places=3)

    def test_b_squared_closed_form(self):
        # H173/k462: b^2 = cos d (cos d - sqrt3 sin d) / 2 on the fundamental range [0, pi/3]
        for i in range(61):
            d = i * (math.pi / 3) / 60
            closed = math.cos(d) * (math.cos(d) - math.sqrt(3) * math.sin(d)) / 2
            self.assertAlmostEqual(h227.b_squared(d), closed, places=12)

    def test_register_reproduced(self):
        self.assertTrue(self.res["reproduces_register_v5_6_0"])
        self.assertTrue(self.res["inputs_are_register_defaults"])
        self.assertEqual(self.res["register_entry"], ["H227-ordering", "H227-sum-mnu", "H227-masses",
                                                      "H227-m-beta", "H227-m-betabeta"])
        for row in self.res["register_check_at_defaults"].values():
            self.assertTrue(row["match"], row)
        self.assertEqual(f"{float(self.res['sum_mnu']['value']):.2f}", "59.30")
        self.assertEqual(f"{float(self.res['sum_mnu']['sigma']):.2f}", "0.24")

    def test_classification(self):
        self.assertEqual(self.res["inputs"]["phi"]["class"], "measured")
        self.assertEqual(self.res["m_betabeta"]["brannen_sign_reading"]["class"], "set")
        self.assertEqual(self.res["sum_mnu"]["class"], "derived")
        self.assertTrue(self.res["post_hoc"])
        joined = " ".join(self.out["set_premises"])
        for needle in ("K = 2/3", "H99", "q -> 0^-", "fitted"):
            self.assertIn(needle, joined)
        self.assertNotIn("branch sign (author)", joined)


class Guards(unittest.TestCase):
    def test_negative_phi_has_no_im_branch(self):
        out = run(phi="-0.02")
        self.assertTrue(out["obligations"])
        self.assertEqual(out["result"]["validity"]["Im"]["admissible"], [])
        # Re sector keeps pi/6 - |phi| (r76.9)
        self.assertEqual(out["result"]["validity"]["Re"]["admissible"], ["pi/6+phi"])

    def test_large_phi_breaks_h99(self):
        out = run(phi="0.4")
        self.assertTrue(any("H99" in o for o in out["obligations"]))

    def test_other_positive_phi_continues_but_not_register(self):
        out = run(phi="0.03")
        self.assertEqual(out["obligations"], [])
        self.assertFalse(out["result"]["inputs_are_register_defaults"])
        self.assertTrue(out["result"]["reproduces_register_v5_6_0"])

    def test_direct_scales(self):
        fit = run()["result"]
        mu_e = math.sqrt(float(fit["scales"]["M_e"]["value"]))
        mu_nu = math.sqrt(float(fit["scales"]["M_nu"]["value"]) * 1e-3)
        out = run(scales={"mode": "direct", "mu_e_sqrtMeV": f"{mu_e:.12f}", "mu_nu_sqrteV": f"{mu_nu:.12f}"})
        self.assertEqual(out["obligations"], [])
        self.assertAlmostEqual(float(out["result"]["sum_mnu"]["value"]), 59.298, places=3)
        self.assertNotIn("sigma", out["result"]["sum_mnu"])
        self.assertIn("given directly", " ".join(out["set_premises"]))


class Rejects(unittest.TestCase):
    def check(self, **extra):
        with self.assertRaises(ValueError):
            run(**extra)

    def test_bad_requests(self):
        self.check(phi=0.04)                        # not a string
        self.check(phi="abc")
        self.check(phi="0.6")                       # out of bounds
        self.check(extra="1")                       # unknown key
        self.check(scales={"mode": "guess"})
        self.check(scales={"mode": "fit", "m_tau_MeV": "1776.93"})
        self.check(scales={"mode": "fit", "dm31_eV2": "0"})
        self.check(scales={"mode": "direct", "mu_e_sqrtMeV": "17"})
        self.check(scales={"mode": "direct", "mu_e_sqrtMeV": "17", "mu_nu_sqrteV": "0.1"}, uncertainties={})
        self.check(mixing={"sin2_theta12": "1.2"})
        self.check(uncertainties={"phi_sigma": "-1e-7"})
        with self.assertRaises(ValueError):
            h227.evaluate({"recipe": "other"})

    def test_rational_accepted(self):
        out = run(phi="1/25")
        self.assertEqual(out["result"]["inputs"]["phi"]["value"], "0.040000000000")


class ThroughMMA(unittest.TestCase):
    def test_execute_mml(self):
        from qam.tools import readout_db

        context = json.loads((REPO / "scripts/qsc_audit/examples/framework_context.json").read_text(encoding="utf-8"))
        request = json.loads((REPO / "qam/recipes/examples/h227_masses_mml.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            db = readout_db.connect(Path(tmp) / "readout.sqlite")
            try:
                receipt = readout_db.execute_mml(db, context, request)
                self.assertEqual(receipt["mma_status"], "continue", receipt.get("errors"))
                self.assertTrue(receipt["result"]["reproduces_register_v5_6_0"])
                self.assertIn("recipe_hash", receipt)
                self.assertTrue(receipt["set_premises"])

                guarded = dict(request, arguments=dict(request["arguments"], phi="-0.02"))
                self.assertEqual(readout_db.execute_mml(db, context, guarded)["mma_status"], "guard")

                bad = dict(request, arguments=dict(request["arguments"], phi="x"))
                self.assertEqual(readout_db.execute_mml(db, context, bad)["mma_status"], "reject")
            finally:
                db.close()



class FrozenRegisterBinding(unittest.TestCase):
    def test_constants_match_frozen_register(self):
        from qam.recipes import prediction_register as pr
        entries = {e["id"]: e for e in pr.load_register("v5.6.0")["entries"]}
        c = h227.REGISTER_V5_6_0
        self.assertEqual(entries["H227-ordering"]["prediction"]["value"], c["H227-ordering"]["ordering"])
        for rid in ("H227-sum-mnu", "H227-m-beta"):
            self.assertEqual(entries[rid]["prediction"]["value"], c[rid]["value"])
            self.assertEqual(entries[rid]["prediction"]["sigma"], c[rid]["sigma"])
        values = entries["H227-masses"]["prediction"]["values"]
        for k in ("1", "2", "3"):
            self.assertEqual(values[f"m_{k}"], f"{c['H227-masses']['m' + k]} +- {c['H227-masses']['m' + k + '_sigma']}")
        bb = entries["H227-m-betabeta"]["prediction"]
        self.assertEqual((bb["low"], bb["high"]), (c["H227-m-betabeta"]["min"], c["H227-m-betabeta"]["max"]))
        self.assertEqual(set(h227._frozen_entry_hashes()), set(c))

    def test_h227_rows_unchanged_in_v570(self):
        # r80.3/r80.5: the H227 rows of the v5.7.0 register are the v5.6.0 rows (only the branch-sign class moves).
        from qam.recipes import prediction_register as pr
        old = {e["id"]: e for e in pr.load_register("v5.6.0")["entries"]}
        new = {e["id"]: e for e in pr.load_register("v5.7.0")["entries"]}
        for rid in h227.REGISTER_V5_6_0:
            self.assertEqual(new[rid]["change"], "unchanged")
            self.assertEqual({k: v for k, v in new[rid].items() if k != "change"}, old[rid])
        self.assertTrue(all(row["match"] for row in h227.register_check(h227.default_inputs()).values()))


if __name__ == "__main__":
    unittest.main()
