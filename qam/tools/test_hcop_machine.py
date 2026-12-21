"""Tests of the MMA executor for the HC-routed OP-entry program (RUN_HCOP, MML 2 stage 4).

Run: ``python -m unittest qam.tools.test_hcop_machine``.
"""

import json
import tempfile
import unittest
from pathlib import Path

from qam.tools import hcop_machine as h
from scripts.qsc_audit import tensor_grammar_check as tensor

ROOT = Path(__file__).resolve().parents[2]
CONTEXT = ROOT / "scripts" / "qsc_audit" / "examples" / "framework_context.json"
HEAD = [{"op": "CAPTURE_HC"}, {"op": "HANDOFF_HC_OP"}, {"op": "NORMALIZE_OP"}]


def paired(compare, resolve, tail=({"op": "RETURN_OP"},)):
    steps = HEAD + [{"op": "ROUTE_OP", "paired": True}, dict({"op": "COMPARE_HC"}, **compare),
                    dict({"op": "RESOLVE"}, **resolve), *tail]
    return {"route_tag": "rho_CL+rho_TR", "steps": steps}


class DecisionRule(unittest.TestCase):
    """def:hc-origin-comparison-decision-rule with exact rationals."""

    def test_bind_split_frontier(self):
        cases = [({"d_joint": "21/200", "d_sep": "1/10"}, {"epsilon": "1/100"}, "bind", "BoundState"),
                 ({"d_joint": "1/10", "d_sep": "1/10"}, {"epsilon": "1/100"}, "bind", "BoundState"),
                 ({"d_joint": "1/10", "d_sep": "1/20"}, {"epsilon": "1/100", "ranking_stable": True}, "split",
                  "SplitState"),
                 ({"d_joint": "1/10", "d_sep": "1/20"}, {"epsilon": "1/100", "ranking_stable": False}, "frontier",
                  "FrontierState"),
                 ({"d_joint": "1/10", "d_sep": "1/20"}, {"epsilon": "1/20"}, "bind", "BoundState")]   # Delta = eps
        for compare, resolve, decision, final in cases:
            with self.subTest(compare=compare, resolve=resolve):
                result, obligations = h.run(paired(compare, resolve))
                self.assertEqual((result["decision"], result["final_object"], obligations), (decision, final, []))
                self.assertEqual(result["trace"][4]["register"]["delta_sep"],
                                 str(tensor_fraction(compare["d_joint"]) - tensor_fraction(compare["d_sep"])))

    def test_invariants_of_the_companion_lemma(self):
        result, _ = h.run(paired({"d_joint": "1/10", "d_sep": "1/20"}, {"epsilon": "1/100"}))
        self.assertEqual(result["invariants"], {"route_tag_preserved": True, "flag_preserved": True,
                                                "certificate_empty": True})
        self.assertEqual(result["flag"], "entry")                  # frontier decision does not change the flag
        self.assertIsNone(result["certificate"])

    def test_declared_decision(self):
        result, obligations = h.run(paired({}, {"decision": "split"}))
        self.assertEqual(result["final_object"], "SplitState")
        self.assertEqual(len(obligations), 1)                      # declared, not computed: guard
        with self.assertRaises(tensor.InputError):                 # declared contradicts the rule: reject
            h.run(paired({"d_joint": "1/10", "d_sep": "1/20"}, {"epsilon": "1/100", "decision": "bind"}))
        result, obligations = h.run(paired({"d_joint": "1/10", "d_sep": "1/20"},
                                           {"epsilon": "1/100", "ranking_stable": True, "decision": "split"}))
        self.assertEqual((result["decision"], obligations), ("split", []))


def tensor_fraction(text):
    from fractions import Fraction
    return Fraction(text)


class Rejects(unittest.TestCase):
    def test_malformed_words(self):
        bad = [
            {"route_tag": "t", "steps": [{"op": "HANDOFF_HC_OP"}]},                                   # order
            {"route_tag": "t", "steps": HEAD + [{"op": "ROUTE_OP", "paired": False}, {"op": "COMPARE_HC"}]},
            {"route_tag": "t", "steps": HEAD + [{"op": "ROUTE_OP", "paired": True}, {"op": "RETURN_OP"}]},
            paired({"d_joint": "1/20", "d_sep": "1/10"}, {"epsilon": "1/100"}),                        # Delta < 0
            paired({"d_joint": "1/10", "d_sep": "1/20"}, {"epsilon": "0"}),
            paired({"d_joint": "1/10"}, {"epsilon": "1/100"}),
            paired({}, {"epsilon": "1/100"}),                                                          # no data
            paired({}, {}),                                                                            # no decision
            paired({}, {"decision": "maybe"}),
            paired({"d_joint": 0.1, "d_sep": "1/20"}, {"epsilon": "1/100"}),                           # float
            {"route_tag": "t", "steps": HEAD + [{"op": "SKIP"}]},
            {"route_tag": "t", "steps": []},
            {"route_tag": "t", "steps": HEAD, "certificate": "x"},
        ]
        for args in bad:
            with self.subTest(args=args), self.assertRaises(tensor.InputError):
                h.run(args)


class Guards(unittest.TestCase):
    def test_single_branch_and_certify(self):
        steps = HEAD + [{"op": "ROUTE_OP", "paired": False}, {"op": "RETURN_OP"}]
        result, obligations = h.run({"route_tag": "rho_CL", "steps": steps})
        self.assertEqual((result["final_object"], obligations), ("SingleBranch", []))
        result, obligations = h.run({"route_tag": "rho_CL", "steps": steps + [{"op": "CERTIFY"}]})
        self.assertEqual(result["final_object"], "CertificateFinal")
        self.assertIsNone(result["certificate"])
        self.assertTrue(any("CERTIFY" in o for o in obligations))

    def test_unfinished_word(self):
        _, obligations = h.run({"route_tag": "t", "steps": HEAD})
        self.assertTrue(any("RETURN_OP" in o for o in obligations))


class ThroughMma(unittest.TestCase):
    def test_receipts_and_replay(self):
        from qam.tools import readout_db
        from scripts.qsc_audit.framework_interface import FrameworkInterface
        context = tensor.load_json(CONTEXT)
        with tempfile.TemporaryDirectory() as tmp:
            db = readout_db.connect(Path(tmp) / "q.sqlite3")
            try:
                ok = {"id": "hc1", "instruction": "RUN_HCOP", "guards": [],
                      "arguments": paired({"d_joint": "1/10", "d_sep": "1/20"}, {"epsilon": "1/100"})}
                receipt = readout_db.execute_mml(db, context, ok)
                self.assertEqual(receipt["mma_status"], "continue", receipt["errors"])
                self.assertEqual(receipt["result"]["decision"], "frontier")
                again = readout_db.hcop_mml(db, FrameworkInterface(context), json.loads(json.dumps(ok)))
                self.assertEqual(again["receipt_hash"], receipt["receipt_hash"])
                guard = dict(ok, arguments=paired({}, {"decision": "bind"}))
                self.assertEqual(readout_db.execute_mml(db, context, guard)["mma_status"], "guard")
                bad = dict(ok, arguments=paired({"d_joint": "1/20", "d_sep": "1/10"}, {"epsilon": "1/100"}))
                self.assertEqual(readout_db.execute_mml(db, context, bad)["mma_status"], "reject")
            finally:
                db.close()


if __name__ == "__main__":
    unittest.main()
