"""Tests for the read-only research checks behind the MCP tools (registers, secure boot, typed frame maps)."""
import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest import mock

from qam.tools import research_mcp as rm

REPO = Path(__file__).resolve().parents[2]
EXAMPLE = json.loads((REPO / "qam/recipes/examples/register_compare_mml.json").read_text(encoding="utf-8"))


class RegisterTools(unittest.TestCase):
    def test_registers_are_frozen_and_verified(self):
        result = rm.list_registers()
        self.assertTrue(result["verified"], result["problems"])
        versions = {item["version"]: item for item in result["registers"]}
        self.assertEqual(versions["v5.6.0"]["entries"], 23)
        self.assertEqual(versions["v5.7.0"]["entries"], 27)
        self.assertTrue(all(item["frozen_ok"] for item in result["registers"]))

    def test_compare_v560_v570(self):
        result = rm.compare_registers("v5.6.0", "v5.7.0")
        self.assertTrue(result["consistent"], result["findings"])
        self.assertEqual(result["counts"], {"unchanged": 22, "new": 5, "withdrawn": 1})
        self.assertEqual(result["dependency_rows_changed"], ["H227"])
        withdrawn = [row for row in result["entries"] if row["found"] == "withdrawn"]
        self.assertEqual([(row["id"], row["reason"]) for row in withdrawn], [("H206-H208-s12", "error")])

    def test_compare_detects_a_wrong_change_label(self):
        from qam.recipes import prediction_register as pr
        original = pr.load_register

        def tampered(version, data=pr.DATA):
            register = copy.deepcopy(original(version, data))
            if version == "v5.7.0":
                register["entries"][0]["prediction"]["text"] += " (edited)"
            return register

        with mock.patch.object(pr, "load_register", tampered):
            result = rm.compare_registers("v5.6.0", "v5.7.0")
        self.assertFalse(result["consistent"])
        self.assertIn("labelled 'unchanged'", result["findings"][0])

    def test_entry_and_withdrawn_entry(self):
        entry = rm.read_register_entry("v5.6.0", "H15-mW")
        self.assertEqual(entry["entry_hash"], EXAMPLE["arguments"]["entry_hash"])
        self.assertIn("set", entry["dependency"])
        gone = rm.read_register_entry("v5.7.0", "H206-H208-s12")
        self.assertEqual(gone["withdrawn"]["reason"], "error")
        with self.assertRaises(rm.ToolError):
            rm.read_register_entry("v5.7.0", "no-such-entry")
        with self.assertRaises(rm.ToolError):
            rm.list_register_entries("../v5.7.0")

    def test_measurement_dry_run(self):
        measurement = EXAMPLE["arguments"]["measurement"]
        result = rm.compare_measurement("v5.6.0", "H15-mW", measurement)
        self.assertEqual(result["mma_status_expected"], "continue")
        self.assertEqual(result["request"]["arguments"], EXAMPLE["arguments"])
        early = rm.compare_measurement("v5.6.0", "H15-mW", dict(measurement, date="2026-01-01"))
        self.assertEqual(early["mma_status_expected"], "guard")
        self.assertEqual(early["result"]["verdict"], "compatible")
        self.assertFalse(early["result"]["counts_as_test"])
        wrong = rm.compare_measurement("v5.6.0", "H15-mW", dict(measurement, quantity="m_Z"))
        self.assertEqual(wrong["mma_status_expected"], "reject")


class BootTools(unittest.TestCase):
    def test_kernels_sealed(self):
        result = rm.list_kernels()
        self.assertEqual(result["current"], "kernel-v6")
        self.assertTrue(all(item["seal_ok"] for item in result["kernels"]))
        self.assertEqual([item["kernel"] for item in result["kernels"]][:6],
                         ["kernel-v1", "kernel-v2", "kernel-v3", "kernel-v4", "kernel-v5", "kernel-v6"])

    def test_current_kernel_boots_and_report_in_sync(self):
        result = rm.run_boot("kernel-v6", statement="Full-s12")
        self.assertTrue(result["passed"], result["rejections"])
        self.assertTrue(result["report_in_sync"])
        self.assertIn("sign-bit-SAhat", result["statements"][0]["kernel"])
        self.assertEqual(result["statements_matching"], 10)  # v5.7.0 to v5.16.0 under kernel-v6

    def test_kernel_v4_rejects_the_four_full_model_rows(self):
        result = rm.run_boot("kernel-v4")
        self.assertFalse(result["passed"])
        self.assertEqual(sorted(r["where"] for r in result["rejections"]),
                         sorted(f"register v5.7.0 {name}" for name in ("Full-s12", "Full-s13", "Full-s23", "Full-delta")))
        self.assertTrue(all("S-A-hat" in r["reason"] for r in result["rejections"]))

    def test_kernel_entries_and_bad_names(self):
        result = rm.read_kernel_entries("kernel-v5", query="sahat")
        self.assertEqual([entry["id"] for entry in result["set"]], ["sign-bit-SAhat"])
        for name in ("kernel-v9", "../kernel_v5.json"):
            with self.assertRaises(rm.ToolError):
                rm.run_boot(name)


class FrameTools(unittest.TestCase):
    def test_check_receipt_matches_the_project_store(self):
        from qam.tools.register_frame_premises import register_frame_premises
        from qam.tools.register_v5_research_notes import register_research_notes
        result = rm.check_frame_maps()
        self.assertEqual(result["result"], "passed")
        with TemporaryDirectory() as folder:
            db = Path(folder) / "store.sqlite3"
            notes, _ = register_research_notes(db, REPO)
            records, _ = register_frame_premises(db, REPO, notes)
        self.assertEqual(result["receipt_hash"], records["receipts"]["frame_maps"]["receipt_hash"])
        self.assertEqual(result["map_versions"], records["maps"])

    def test_typed_application(self):
        exchange = rm.apply_frame_maps(["frame-map-exchange-J"], "M", "1/2", "3")
        composed = rm.apply_frame_maps(["frame-map-time-reversal", "frame-map-tachyon-quarter-turn"], "M", "1/2", "3")
        self.assertEqual(exchange["result"], {"re": "3", "im": "1/2"})
        self.assertEqual((composed["result"], composed["result_frame"]), (exchange["result"], "T"))
        back = rm.apply_frame_maps(["frame-map-exchange-J", "frame-map-exchange-J"], "M", "2", "-5")
        self.assertEqual((back["result"], back["result_frame"]), ({"re": "2", "im": "-5"}, "M"))
        twice = rm.apply_frame_maps(["frame-map-tachyon-quarter-turn"] * 2, "M")
        self.assertFalse(twice["ok"])
        self.assertEqual(twice["frame"], "T")
        for frame in ("R", "P"):
            self.assertFalse(rm.apply_frame_maps(["frame-map-time-reversal"], frame)["ok"])
        with self.assertRaises(rm.ToolError):
            rm.apply_frame_maps(["frame-map-exchange-J"], "M", "0.5")

    def test_frames_listed(self):
        result = rm.list_frames()
        self.assertEqual(set(result["frames"]), {"R", "M", "T", "P"})
        props = {item["id"]: item["properties"] for item in result["maps"]}
        self.assertTrue(props["frame-map-tachyon-quarter-turn"]["square_is_minus_one"])
        self.assertTrue(props["frame-map-exchange-J"]["involution"])


class CommandLine(unittest.TestCase):
    def test_cli_refuses_bad_arguments(self):
        self.assertEqual(rm.main(["boot", '{"kernel": "kernel-v9"}']), 2)
        self.assertEqual(rm.main(["list-kernels", '{"unexpected": 1}']), 2)


if __name__ == "__main__":
    unittest.main()
