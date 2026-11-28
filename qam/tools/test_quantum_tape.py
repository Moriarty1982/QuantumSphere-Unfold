from pathlib import Path
import tempfile
import unittest

from qam.tools import quantum_tape, readout_db
from scripts.qsc_audit import tensor_grammar_check as tensor
from scripts.qsc_audit.framework_interface import FrameworkInterface


CONTEXT = Path(__file__).parents[1] / "examples" / "zuse_machine" / "mma_context.json"


def cell(opcode, target=0, phase_guard=False):
    return {"opcode": opcode, "target": target, "phase_guard": phase_guard}


class QuantumTapeMmlTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = readout_db.connect(Path(tmp.name) / "qam.sqlite3")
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
