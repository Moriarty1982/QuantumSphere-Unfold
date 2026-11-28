"""Tests for the exact Z3/Z6 copy recipes (H241, H242, H245; round v4.10.0-r76).

Run from the repository root:
    python -m unittest discover -s qam/recipes -p "test_z3*.py"
"""

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from qam import recipes  # noqa: E402
from qam.recipes import z3_copies as z  # noqa: E402

EXAMPLE = Path(__file__).resolve().parent / "examples" / "z3_copy_rule_mml.json"
CONTEXT = ROOT / "scripts" / "qsc_audit" / "examples" / "framework_context.json"


class ExactArithmeticTests(unittest.TestCase):
    def test_basis_table_matches_k458_convention(self):
        self.assertEqual(z.TABLE[1, 2], (1, 3))  # e1 e2 = e3 (k458 assertion)
        self.assertTrue(all(k == i ^ j for (i, j), (_, k) in z.TABLE.items()))  # H241 B1

    def test_q3_sign(self):
        self.assertEqual(z.Q3(2, -1).sign(), 1)    # 2 - sqrt3 > 0
        self.assertEqual(z.Q3(1, -1).sign(), -1)   # 1 - sqrt3 < 0
        self.assertEqual(z.Q3(-3, 1).sign(), -1)
        self.assertEqual(z.Q3(0, 0).sign(), 0)

    def test_parity_of_copies(self):
        # H241 B3: u1(q) + u2(q) + u3(q) = 0 exactly
        q = [z.ZERO] + [z.Q3(k) for k in range(1, 8)]
        total = [a + b + c for a, b, c in zip(z.u(0, q), z.u(4, q), z.u(8, q))]
        self.assertTrue(all(t == z.ZERO for t in total))


class CopyRuleTests(unittest.TestCase):
    def test_enumerate_gives_nine(self):
        out = z.copy_rule({"recipe": "z3.copy-rule", "enumerate": True})
        self.assertEqual(out["obligations"], [])
        res = out["result"]
        self.assertEqual(res["closing_count"], 9)
        self.assertEqual((res["all_in_one_copy"], res["one_in_each_copy"]), (3, 6))
        self.assertTrue(res["matches_rule_g1_g2_g3_sum_zero_mod_3"])
        self.assertIn([0, 1, 2], res["closing_assignments"])

    def test_closing_assignment_continues(self):
        out = z.copy_rule({"recipe": "z3.copy-rule", "assignment": [2, 0, 1]})
        self.assertEqual(out["obligations"], [])
        self.assertTrue(out["result"]["closes"])

    def test_open_assignment_is_guard(self):
        out = z.copy_rule({"recipe": "z3.copy-rule", "assignment": [0, 0, 1]})
        self.assertEqual(len(out["obligations"]), 1)
        self.assertEqual(out["result"]["max_squared_residue"], "3/4")  # sin^2(2pi/3)

    def test_phase_residue_is_sin_squared(self):
        # H242 N2 on the pi/6 grid: residue^2 = sin^2(sum) = 1/4 for sum pi/6
        out = z.copy_rule({"recipe": "z3.copy-rule", "phases": ["1/6", "0", "0"]})
        self.assertEqual(out["result"]["max_squared_residue"], "1/4")
        self.assertTrue(out["result"]["residue_equals_sin_squared"])
        # common phase pi/3 is a copy (H242 N3)
        self.assertTrue(z.copy_rule({"recipe": "z3.copy-rule", "phases": ["1/3"] * 3})["result"]["closes"])

    def test_rejects(self):
        for bad in ({"recipe": "z3.copy-rule"},
                    {"recipe": "z3.copy-rule", "assignment": [0, 1, 3]},
                    {"recipe": "z3.copy-rule", "assignment": [0, 1]},
                    {"recipe": "z3.copy-rule", "assignment": [0, True, 2]},
                    {"recipe": "z3.copy-rule", "enumerate": 1},
                    {"recipe": "z3.copy-rule", "enumerate": True, "assignment": [0, 0, 0]},
                    {"recipe": "z3.copy-rule", "phases": ["1/5", "0", "0"]}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                z.copy_rule(bad)


class ProductRuleTests(unittest.TestCase):
    def test_all_copy_pairs(self):
        out = z.product_rule({"recipe": "z3.product-rule", "copies": "all"})
        self.assertEqual(out["obligations"], [])
        tables = {row["table"] for row in out["result"]["rows"]}
        self.assertTrue({"V1*V2 -> V3", "V2*V3 -> V1", "V1*V3 -> V2", "V2*V2 -> V2"} <= tables)
        self.assertTrue(all(row["charge_conserved_mod_3"] for row in out["result"]["rows"]))

    def test_general_angles_and_vectors(self):
        out = z.product_rule({"recipe": "z3.product-rule", "alpha": "1/6", "beta": "-1/2",
                              "p": [1, "1/2", 0, 0, -2, 0, 3], "q": ["2/3", 0, 1, 0, 0, 1, 0]})
        self.assertEqual(out["obligations"], [])
        self.assertTrue(out["result"]["rows"][0]["identity_holds_exactly"])
        self.assertNotIn("copy_alpha", out["result"]["rows"][0])  # pi/6 is not a copy

    def test_wrong_identity_is_detected(self):
        p, q = z.unit(1), z.unit(2)
        self.assertTrue(z._product_check(0, 4, p, q))
        lhs = z.smul(z.u(0, p), z.u(4, q))
        wrong = z.smul(z.u(0, p), z.u(8, q))
        self.assertNotEqual([c.text() for c in lhs], [c.text() for c in wrong])

    def test_rejects(self):
        for bad in ({"recipe": "z3.product-rule", "alpha": "1/7", "beta": "0"},
                    {"recipe": "z3.product-rule", "alpha": "0"},
                    {"recipe": "z3.product-rule", "copies": [0, 3]},
                    {"recipe": "z3.product-rule", "copies": "some"},
                    {"recipe": "z3.product-rule", "copies": [0, 1], "p": 1},
                    {"recipe": "z3.product-rule", "copies": [0, 1], "p": 8, "q": 1},
                    {"recipe": "z3.product-rule", "copies": [0, 1], "p": [0] * 7, "q": 1},
                    {"recipe": "z3.product-rule", "copies": [0, 1], "p": [0.5] + [0] * 6, "q": 1}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                z.product_rule(bad)


class BranchReflectionTests(unittest.TestCase):
    def run_branch(self, delta, sector):
        return z.branch_reflection({"recipe": "z6.branch-reflection", "delta": delta, "sector": sector})

    def test_im_tree_edge(self):
        out = self.run_branch("1/12", "Im")
        res = out["result"]
        self.assertEqual(out["obligations"], [])
        self.assertEqual((res["mirror"], res["cos3delta_sign"], res["mirror_cos3delta_sign"]), ("1/4*pi", 1, -1))
        self.assertTrue(res["given"]["a_root_vanishes"])  # lightest charged lepton massless at the tree
        self.assertEqual(res["admissible_in_sector"], ["given"])

    def test_re_tree_is_fixed_point(self):
        res = self.run_branch("1/6", "Re")["result"]
        self.assertEqual(res["admissible_in_sector"], ["given", "mirror"])
        self.assertEqual(res["cos3delta_sign"], 0)

    def test_violations_are_guards(self):
        im = self.run_branch("1/6", "Im")
        self.assertEqual(len(im["obligations"]), 1)
        self.assertIn("sqrt(m) >= 0", im["obligations"][0])
        re_ = self.run_branch("1/4", "Re")
        self.assertIn("H173", re_["obligations"][0])
        self.assertEqual(re_["result"]["admissible_in_sector"], ["mirror"])
        self.assertTrue(any("H173" in p for p in re_["set_premises"]))

    def test_spectral_class(self):
        # delta -> -delta and delta -> delta + 2pi/3 give the same fundamental point
        for d in ("-1/12", "3/4", "17/12"):
            self.assertEqual(self.run_branch(d, "Im")["result"]["delta_fundamental"], "1/12*pi")

    def test_rejects(self):
        for bad in ({"recipe": "z6.branch-reflection", "delta": "1/12", "sector": "im"},
                    {"recipe": "z6.branch-reflection", "delta": 0.26, "sector": "Im"},
                    {"recipe": "z6.branch-reflection", "delta": "1/12"},
                    {"recipe": "z6.branch-reflection", "delta": "1/12", "sector": "Im", "phi": "0"}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                z.branch_reflection(bad)


class MmaPathTests(unittest.TestCase):
    def setUp(self):
        from qam.tools import readout_db
        from scripts.qsc_audit import tensor_grammar_check as tensor

        self.readout_db = readout_db
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = readout_db.connect(Path(tmp.name) / "qam.sqlite3")
        self.addCleanup(self.db.close)
        self.context = tensor.load_json(CONTEXT)
        self.request = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def execute(self, arguments=None):
        request = copy.deepcopy(self.request)
        if arguments is not None:
            request["arguments"] = arguments
        return self.readout_db.execute_mml(self.db, self.context, request)

    def test_registry(self):
        table = recipes.registry()
        for name in z.RECIPES:
            self.assertIs(table[name][0], z)

    def test_continue_guard_reject(self):
        ok = self.execute()
        self.assertEqual(ok["mma_status"], "continue", ok["errors"])
        self.assertEqual(ok["result"]["closing_count"], 9)
        self.assertIn("recipe_hash", ok)
        self.assertTrue(ok["set_premises"])
        guard = self.execute({"recipe": "z6.branch-reflection", "delta": "1/6", "sector": "Im"})
        self.assertEqual(guard["mma_status"], "guard")
        self.assertTrue(any("sqrt(m)" in o for o in guard["obligations"]))
        reject = self.execute({"recipe": "z3.copy-rule", "assignment": [0, 1, 5]})
        self.assertEqual(reject["mma_status"], "reject")
        self.assertTrue(reject["errors"])
        self.assertEqual(self.db.execute("SELECT count(*) FROM mma_receipts").fetchone(), (3,))


if __name__ == "__main__":
    unittest.main()
