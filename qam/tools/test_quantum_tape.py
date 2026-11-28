from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from qam.tools import quantum_tape, quantum_tape_hdl, readout_db
from scripts.qsc_audit import tensor_grammar_check as tensor
from scripts.qsc_audit.framework_interface import FrameworkInterface


CONTEXT = Path(__file__).parents[1] / "examples" / "zuse_machine" / "mma_context.json"


def cell(opcode, target=0, phase_guard=False, **control):
    return {"opcode": opcode, "target": target, "phase_guard": phase_guard, **control}


class QuantumTapeHdlOutputTests(unittest.TestCase):
    def test_trace_requires_initial_record_and_must_agree_with_final_state(self):
        coeffs = " ".join(["1"] + ["0"] * 15)
        initial = f"trace 0 head 0 steps 0 k 0 c {coeffs}"
        final = f"case 0 stop 1 head 0 steps 0 k 0 c {coeffs}"
        output = "\n".join([initial, final])
        result, = quantum_tape_hdl.parse_output(output, 1, trace=True)
        self.assertEqual(result["trace"][0]["coefficients"], [1] + [0] * 15)

        with self.assertRaisesRegex(quantum_tape_hdl.ExecutionError, "Incomplete trace"):
            quantum_tape_hdl.parse_output(final, 1, trace=True)
        changed_final = final.replace("k 0", "k 1")
        with self.assertRaisesRegex(quantum_tape_hdl.ExecutionError, "final state mismatch"):
            quantum_tape_hdl.parse_output("\n".join([initial, changed_final]), 1, trace=True)


class QuantumTapeMmlTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db_path = Path(tmp.name) / "qam.sqlite3"
        self.db = readout_db.connect(self.db_path)
        self.addCleanup(self.db.close)
        self.context = tensor.load_json(CONTEXT)
        self.program = self.context["qam"]["objects"]["unary_increment"]
        self.request = {
            "id": "quantum_tape", "instruction": "RUN_QTAPE", "guards": [],
            "arguments": {"program": "unary_increment", "max_steps": 64, "trace": True},
        }

    def execute(self, cells, **args):
        self.program["payload"] = {"cells": cells}
        self.request["arguments"].update(args)
        return readout_db.execute_mml(self.db, self.context, self.request)

    def test_positive_phase_commits_gate_and_persists_replayable_receipt(self):
        cells = [cell(7), cell(5), cell(1, phase_guard=True), cell(15)]
        receipt = self.execute(cells)
        result = receipt["result"]
        status, k, count, coeffs = quantum_tape.reference([(7, 0), (5, 0), (1, 0)], 16)
        self.assertEqual(status, 0)
        self.assertEqual(receipt["backend"], "software")
        self.assertEqual(receipt["mma_status"], "continue")
        self.assertEqual((result["stop"], result["head"], result["steps"]), ("halted", count, count))
        self.assertEqual(result["final"], {"coefficients": coeffs, "k": k})
        self.assertEqual([row["head"] for row in result["trace"]], [0, 1, 2, 3])
        self.assertEqual(readout_db.quantum_tape_mml(
            self.db, FrameworkInterface(self.context), self.request), receipt)
        self.assertEqual(self.execute(cells)["receipt_hash"], receipt["receipt_hash"])
        self.assertEqual(self.db.execute("SELECT count(*) FROM mma_receipts").fetchone(), (1,))

    def test_runtime_guard_and_reject_keep_state_and_head(self):
        cells = [cell(7), cell(6)]
        for opcode, expected in [(1, "guard"), (9, "reject")]:
            with self.subTest(expected=expected):
                receipt = self.execute(cells + [cell(opcode, phase_guard=True), cell(15)])
                result = receipt["result"]
                status, k, count, coeffs = quantum_tape.reference([(7, 0), (6, 0)], 16)
                self.assertEqual(status, 0)
                self.assertEqual(receipt["mma_status"], expected)
                self.assertEqual((result["stop"], result["head"], result["steps"]),
                                 (expected, count, count))
                self.assertEqual(result["final"], {"coefficients": coeffs, "k": k})
                summary = readout_db.receipt_summary(receipt, "RUN_QTAPE", self.request)
                self.assertEqual(summary["stop"], expected)
                self.assertEqual(summary["final"], result["final"])

    def test_stop_priority_capacity_and_optional_trace(self):
        for cells, budget, expected, head in [
            ([], 0, "boundary", 0),
            ([cell(15)], 0, "halted", 0),
            ([cell(9, phase_guard=True)], 0, "step_limit", 0),
            ([cell(0), cell(15)], 1, "halted", 1),
            ([cell(0)] * 64, 64, "boundary", 64),
        ]:
            with self.subTest(expected=expected, head=head):
                receipt = self.execute(cells, max_steps=budget, trace=False)
                self.assertEqual(receipt["mma_status"], "continue")
                self.assertEqual(receipt["result"]["stop"], expected)
                self.assertEqual(receipt["result"]["head"], head)
                self.assertNotIn("trace", receipt["result"])

    def test_context_guards_and_missing_premise_stop_before_execution(self):
        guards = self.context["qam"]["guards"]
        guards["unresolved"] = {"status": None, "evidence": "Pending"}
        self.program["guards"] = ["unresolved"]
        receipt = self.execute([cell(15)])
        self.assertEqual(receipt["mma_status"], "guard")
        self.assertIn("unresolved", receipt["declared_guards"])
        self.assertEqual(receipt["result"], {})

        guards["unresolved"] = {"status": True, "evidence": "Satisfied fixture"}
        self.request["premises"] = ["A" * 32]
        receipt = self.execute([cell(15)])
        self.assertEqual(receipt["mma_status"], "guard")
        self.assertEqual(receipt["premise_trace"]["missing"], ["A" * 32])
        self.assertEqual(receipt["result"], {})

    def test_invalid_fields_are_rejected_before_run(self):
        for cells, args in [
            ([cell(0)] * 65, {}),
            ([cell(True)], {}),
            ([cell(16)], {}),
            ([cell(16, outcome=True)], {}),
            ([cell(16, phase_guard=True, outcome=0)], {}),
            ([cell(17, destination=65)], {}),
            ([cell(17, target=1, destination=2)], {}),
            ([cell(17, destination=2, outcome=1)], {}),
            ([cell(15, destination=0)], {}),
            ([cell(32)], {}),
            ([cell(0, target=False)], {}),
            ([cell(0, phase_guard=1)], {}),
            ([cell(15), cell(-1)], {}),
            ([cell(0)], {"max_steps": False}),
            ([cell(0)], {"max_steps": 65}),
            ([cell(0)], {"trace": 1}),
        ]:
            with self.subTest(args=args, cells=cells[:2]):
                self.request["arguments"].update(max_steps=64, trace=False)
                receipt = self.execute(cells, **args)
                self.assertEqual(receipt["mma_status"], "reject")
                self.assertEqual(receipt["result"], {})

    def test_measure_selects_exact_unnormalized_branch_and_controls_jump(self):
        for outcome, basis, path in [(0, 2, [0, 1, 2, 3, 4]), (1, 1, [0, 1, 2, 5])]:
            with self.subTest(outcome=outcome):
                cells = [cell(7), cell(16, outcome=outcome), cell(17, destination=5),
                         cell(1, target=1), cell(15), cell(15)]
                receipt = self.execute(cells)
                result = receipt["result"]
                self.assertEqual(receipt["mma_status"], "continue")
                self.assertEqual((result["stop"], result["head"], result["steps"]),
                                 ("halted", path[-1], len(path) - 1))
                coeffs = [0] * 16
                coeffs[4 * basis] = 1
                self.assertEqual(result["final"], {"coefficients": coeffs, "k": 1,
                                                   "measurement": outcome})
                self.assertEqual([row["head"] for row in result["trace"]], path)
                self.assertEqual([row["measurement"] for row in result["trace"]],
                                 [None, None] + [outcome] * (len(path) - 2))

    def test_zero_probability_measurement_keeps_state_and_previous_measurement(self):
        receipt = self.execute([cell(16, outcome=0), cell(16, outcome=1), cell(15)])
        result = receipt["result"]
        self.assertEqual(receipt["mma_status"], "guard")
        self.assertEqual((result["head"], result["steps"]), (1, 1))
        self.assertEqual(result["final"], {"coefficients": [1] + [0] * 15, "k": 0, "measurement": 0})
        self.assertEqual(len(result["trace"]), 2)
        self.assertEqual(receipt["obligations"], ["Quantum tape blocked at cell 1"])

    def test_jump_without_measurement_guards_before_advancing(self):
        receipt = self.execute([cell(17, destination=0)])
        result = receipt["result"]
        self.assertEqual((receipt["mma_status"], result["head"], result["steps"]), ("guard", 0, 0))
        self.assertIsNone(result["final"]["measurement"])
        self.assertEqual(len(result["trace"]), 1)

    def test_backward_jump_runs_until_budget_and_boundary_takes_priority(self):
        prefix = [cell(1), cell(16, outcome=1)]
        result = self.execute(prefix + [cell(17, destination=2)], max_steps=5)["result"]
        self.assertEqual((result["stop"], result["head"], result["steps"]), ("step_limit", 2, 5))
        self.assertEqual([row["head"] for row in result["trace"]], [0, 1, 2, 2, 2, 2])
        result = self.execute(prefix + [cell(17, destination=64)], max_steps=3)["result"]
        self.assertEqual((result["stop"], result["head"], result["steps"]), ("boundary", 64, 3))

    def test_reserved_opcode_reports_actual_head_after_jump(self):
        for opcode in (9, 14, 18, 31):
            with self.subTest(opcode=opcode):
                cells = [cell(1), cell(16, outcome=1), cell(17, destination=4), cell(15), cell(opcode)]
                receipt = self.execute(cells)
                result = receipt["result"]
                self.assertEqual((receipt["mma_status"], result["head"], result["steps"]), ("reject", 4, 3))
                self.assertEqual(receipt["errors"], ["Unknown quantum tape opcode at cell 4"])

    def test_hdl_selection_persists_provenance_and_replays_with_same_backend(self):
        cells = [cell(7), cell(5), cell(1, phase_guard=True), cell(15)]
        expected = quantum_tape.run({"cells": cells}, {"max_steps": 64, "trace": True})
        source_hashes = {"driver.py": "a" * 128, "core.sv": "b" * 128}
        with (
            patch.object(quantum_tape_hdl, "run", return_value=expected) as execute_hdl,
            patch.object(quantum_tape_hdl, "source_hashes", return_value=source_hashes),
            patch.object(quantum_tape, "run", side_effect=AssertionError("software fallback")),
        ):
            receipt = self.execute(cells, backend="hdl")
            self.assertEqual(receipt["backend"], "hdl")
            self.assertEqual(receipt["hdl_source_hashes"], source_hashes)
            self.assertEqual(receipt["result"], expected)
            self.assertEqual(execute_hdl.call_count, 1)

            argv = ["readout_db", "--db", str(self.db_path), "receipt",
                    receipt["receipt_hash"], "--replay", "--summary"]
            stdout = io.StringIO()
            with patch("sys.argv", argv), redirect_stdout(stdout):
                self.assertEqual(readout_db.main(), 0)
            replay = json.loads(stdout.getvalue())
            self.assertEqual(replay["backend"], "hdl")
            self.assertTrue(replay["replay"]["receipt_matches"])
            self.assertTrue(replay["replay"]["result_matches"])
            self.assertEqual(execute_hdl.call_count, 2)

    def test_invalid_backend_or_open_guard_does_not_dispatch_to_hdl(self):
        with patch.object(quantum_tape_hdl, "run") as execute_hdl:
            for backend in ("auto", True, None, []):
                with self.subTest(backend=backend):
                    receipt = self.execute([cell(15)], backend=backend)
                    self.assertEqual(receipt["mma_status"], "reject")
                    self.assertEqual(receipt["result"], {})
            self.context["qam"]["guards"]["pending"] = {"status": None, "evidence": "Pending"}
            self.program["guards"] = ["pending"]
            receipt = self.execute([cell(15)], backend="hdl")
            self.assertEqual(receipt["mma_status"], "guard")
            self.assertEqual(receipt["result"], {})
            execute_hdl.assert_not_called()

    def test_hdl_execution_failure_does_not_fall_back_or_save_a_receipt(self):
        with (
            patch.object(quantum_tape_hdl, "run",
                         side_effect=quantum_tape_hdl.ExecutionError("Icarus unavailable")),
            patch.object(quantum_tape, "run", side_effect=AssertionError("software fallback")),
        ):
            with self.assertRaisesRegex(quantum_tape_hdl.ExecutionError, "Icarus unavailable"):
                self.execute([cell(15)], backend="hdl")
        self.assertEqual(self.db.execute("SELECT count(*) FROM mma_receipts").fetchone(), (0,))

    def test_changed_hdl_sources_prevent_receipt_persistence(self):
        cells = [cell(15)]
        result = quantum_tape.run({"cells": cells}, {"max_steps": 64, "trace": True})
        with (
            patch.object(quantum_tape_hdl, "run", return_value=result),
            patch.object(quantum_tape_hdl, "source_hashes",
                         side_effect=[{"core.sv": "a" * 128}, {"core.sv": "b" * 128}]),
        ):
            with self.assertRaisesRegex(quantum_tape_hdl.ExecutionError, "sources changed"):
                self.execute(cells, backend="hdl")
        self.assertEqual(self.db.execute("SELECT count(*) FROM mma_receipts").fetchone(), (0,))

    @unittest.skipUnless(shutil.which("iverilog") and shutil.which("vvp"),
                         "native Icarus Verilog executables unavailable")
    def test_hardware_simulator_matches_result_and_full_trace(self):
        gates_only = [
            ([cell(7), cell(phase), cell(opcode, phase_guard=True), cell(15)], budget, want_trace)
            for phase, opcode, budget, want_trace in [
                (5, 1, 3, True), (6, 1, 3, True), (5, 9, 3, True), (5, 1, 2, False),
            ]
        ]
        controlled = [
            ([cell(7), cell(8, target=1), cell(16, target=1, outcome=outcome),
              cell(17, destination=6), cell(1), cell(15), cell(15)], 6, True)
            for outcome in (0, 1)
        ] + [
            ([cell(16, outcome=1)], 1, True),
            ([cell(17, destination=0)], 1, False),
            ([cell(1), cell(16, outcome=1), cell(17, destination=2)], 64, True),
            ([cell(1), cell(16, outcome=1), cell(17, destination=64)], 3, False),
        ]
        for cells, budget, want_trace in gates_only + controlled:
            with self.subTest(cells=cells, budget=budget, trace=want_trace):
                software = self.execute(cells, max_steps=budget, trace=want_trace, backend="software")
                hardware = self.execute(cells, backend="hdl")
                self.assertEqual(hardware["backend"], "hdl")
                self.assertGreaterEqual(len(hardware["hdl_source_hashes"]), 4)
                for digest in hardware["hdl_source_hashes"].values():
                    self.assertRegex(digest, r"^[0-9a-f]{128}$")
                self.assertNotEqual(hardware["receipt_hash"], software["receipt_hash"])
                self.assertEqual(hardware["mma_status"], software["mma_status"])
                self.assertEqual(hardware["result"], software["result"])
