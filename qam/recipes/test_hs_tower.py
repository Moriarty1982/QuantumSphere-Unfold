"""Tests for the exact HS-tower recipes (qam/recipes/hs_tower.py).

Run from the repository root:
    python -m unittest discover -s qam/recipes -p "test_hs*.py"
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from qam.recipes import hs_tower, registry  # noqa: E402

CONTEXT = ROOT / "scripts" / "qsc_audit" / "examples" / "framework_context.json"
EXAMPLE = ROOT / "qam" / "recipes" / "examples" / "hs_tower_mml.json"


def tower(level, **extra):
    return hs_tower.tower_break(dict({"recipe": "hs.tower-break", "level": level}, **extra))


class TowerBreakTest(unittest.TestCase):
    def test_condition_holds_up_to_octonions(self):
        for level in range(4):
            with self.subTest(level=level):
                result = tower(level)["result"]
                self.assertTrue(result["clifford_condition_holds"])
                self.assertEqual(result["violated_pairs"], 0)
                self.assertIsNone(result["first_violated_pair"])
                self.assertEqual(result["max_deviation"], 0)

    def test_condition_breaks_at_sedenions(self):
        result = tower(4)["result"]
        self.assertFalse(result["clifford_condition_holds"])
        self.assertEqual(result["pairs_checked"], 120)
        self.assertEqual(result["violated_pairs"], 42)
        self.assertEqual(result["first_violated_pair"], [1, 10])
        self.assertEqual(result["max_deviation"], 2)  # k452: deviation 2 for HS(4)
        self.assertTrue(result["all_left_squares_minus_one"])
        self.assertEqual(result["first_failing_level"], 4)
        self.assertEqual([entry["holds"] for entry in result["tower_profile"]],
                         [True, True, True, True, False, False])

    def test_level_five_also_breaks(self):
        result = tower(5)["result"]
        self.assertFalse(result["clifford_condition_holds"])
        self.assertEqual(result["pairs_checked"], 496)

    def test_set_premises_always_present(self):
        premises = tower(2)["set_premises"]
        self.assertIn(hs_tower.FIELD_VALUE_IN_LEVEL, premises)
        self.assertIn(hs_tower.DIRAC_PRINCIPLE, premises)

    def test_guard_for_wave_root_above_octonions(self):
        self.assertEqual(tower(3, require_wave_root=True)["obligations"], [])
        for level in (4, 5):
            with self.subTest(level=level):
                obligations = tower(level, require_wave_root=True)["obligations"]
                self.assertEqual(len(obligations), 1)
                self.assertIn("above O", obligations[0])
        self.assertEqual(tower(4, require_wave_root=False)["obligations"], [])

    def test_reject_malformed(self):
        bad = [
            {"recipe": "hs.tower-break"},
            {"recipe": "hs.tower-break", "level": 6},
            {"recipe": "hs.tower-break", "level": -1},
            {"recipe": "hs.tower-break", "level": "4"},
            {"recipe": "hs.tower-break", "level": True},
            {"recipe": "hs.tower-break", "level": 4.0},
            {"recipe": "hs.tower-break", "level": 4, "require_wave_root": "yes"},
            {"recipe": "hs.tower-break", "level": 4, "extra": 1},
            ["hs.tower-break", 4],
        ]
        for arguments in bad:
            with self.subTest(arguments=arguments):
                with self.assertRaises(ValueError):
                    hs_tower.tower_break(arguments)


class RadonHurwitzTest(unittest.TestCase):
    def fields(self, size):
        return hs_tower.radon_hurwitz({"recipe": "hs.radon-hurwitz", "dimension": size})

    def test_values(self):
        expected = {1: 0, 2: 1, 4: 3, 8: 7, 16: 8, 32: 9, 64: 11, 3: 0, 12: 3, 24: 7, 48: 8}
        for size, fields in expected.items():
            with self.subTest(size=size):
                self.assertEqual(self.fields(size)["result"]["independent_vector_fields"], fields)

    def test_full_frame_only_1_2_4_8(self):
        result = self.fields(16)["result"]
        self.assertEqual(result["full_frame_dimensions_up_to_64"], [1, 2, 4, 8])
        self.assertFalse(result["full_frame"])
        self.assertEqual(result["missing_fields"], 7)
        self.assertIn("cited theorem", result["status"])
        self.assertTrue(self.fields(8)["result"]["full_frame"])

    def test_reject(self):
        for value in (0, 65, "16", 16.0, None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    self.fields(value)
        with self.assertRaises(ValueError):
            hs_tower.radon_hurwitz({"recipe": "hs.radon-hurwitz", "dimension": 16, "level": 4})


class SedenionMapTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outcome = hs_tower.sedenion_map({"recipe": "hs.sedenion-map"})
        cls.result = cls.outcome["result"]

    def test_counts(self):
        self.assertEqual(self.result["basis_subalgebra_counts_by_dimension"],
                         {"1": 1, "2": 15, "4": 35, "8": 15, "16": 1})
        self.assertEqual(self.result["octonion_count"], 8)
        self.assertEqual(self.result["quasi_octonion_count"], 7)
        for dim in ("2", "4"):
            entry = self.result["dimension_2_and_4"][dim]
            self.assertEqual(entry["alternative"], entry["count"])
            self.assertEqual(entry["norm_multiplicative"], entry["count"])
            self.assertEqual(entry["with_zero_divisor_pair"], 0)

    def test_stable_regions(self):
        self.assertEqual(self.result["octonions_wave_capable_on_all_of_S"], [list(range(8))])
        self.assertEqual(self.result["octonions_stable_only_inside_themselves"], 7)
        self.assertEqual(self.result["quasi_octonion_stable_regions"], [["e0", "e8"]])
        self.assertEqual(self.result["all_15_directions"]["kernel_basis"], ["e0", "e8"])
        self.assertEqual(self.result["all_15_directions"]["wave_defect"], 2)

    def test_clifford_sets_and_copies(self):
        sets = self.result["maximal_clifford_sets_of_basis_units"]
        self.assertEqual(sets["largest_size"], 8)
        self.assertEqual(sets["largest_sets"], [list(range(1, 9)), list(range(8, 16))])
        self.assertEqual(sets["sizes_of_all_maximal_sets"], [3, 8])
        for copy in self.result["g2_copies"]:
            self.assertTrue(copy["wave_defect_zero_on_all_of_S"])
            self.assertTrue(copy["with_e8_full_clifford_set_of_8"])
        self.assertTrue(self.result["circle_U_theta_wave_capable_for_all_theta"]["value"])
        self.assertIn(hs_tower.H138_COPIES, self.outcome["set_premises"])
        self.assertEqual(self.outcome["obligations"], [])

    def test_reject(self):
        for arguments in ({"recipe": "hs.sedenion-map", "level": 4},
                          {"recipe": "hs.sedenion-map", "include_copies": 1}):
            with self.subTest(arguments=arguments):
                with self.assertRaises(ValueError):
                    hs_tower.sedenion_map(arguments)


class ExecuteMmlTest(unittest.TestCase):
    """One pass through qam.tools.readout_db.execute_mml with a temporary SQLite file."""

    def run_request(self, request):
        from qam.tools import readout_db

        context = json.loads(CONTEXT.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            db = readout_db.connect(Path(folder) / "mma.sqlite")
            try:
                return readout_db.execute_mml(db, context, request)
            finally:
                db.close()

    def test_registered(self):
        table = registry()
        for name in hs_tower.RECIPES:
            self.assertIs(table[name][0], hs_tower)

    def test_continue_guard_reject(self):
        request = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        receipt = self.run_request(request)
        self.assertEqual(receipt["mma_status"], "continue")
        self.assertFalse(receipt["result"]["clifford_condition_holds"])
        self.assertIn(hs_tower.DIRAC_PRINCIPLE, receipt["set_premises"])
        self.assertIn("recipe_hash", receipt)

        guarded = dict(request, arguments=dict(request["arguments"], require_wave_root=True))
        receipt = self.run_request(guarded)
        self.assertEqual(receipt["mma_status"], "guard")
        self.assertTrue(any("above O" in item for item in receipt["obligations"]))

        rejected = dict(request, arguments=dict(request["arguments"], level=9))
        receipt = self.run_request(rejected)
        self.assertEqual(receipt["mma_status"], "reject")
        self.assertTrue(receipt["errors"])


if __name__ == "__main__":
    unittest.main()
