"""Tests of MML 2 stage 1: parser, type rules and the static compiler.

Run: ``python -m unittest qam.lang.test_lang``.
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from qam.lang import MMLSyntaxError, check_file, check_source

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
HEAD = 'module t version "1" kernel v5;\n'


def codes(plan, level=None):
    return sorted(d["code"] for d in plan["diagnostics"] if level is None or d["level"] == level)


class Examples(unittest.TestCase):
    def test_example_1_compiles_27_static_requests(self):
        plan = check_file(HERE / "examples" / "z3_copies.mml2")
        self.assertTrue(plan["ok"], plan["diagnostics"])
        self.assertEqual(len(plan["requests"]), 27)
        assignments = [r["arguments"]["assignment"] for r in plan["requests"]]
        self.assertEqual(assignments[0], [0, 0, 0])
        self.assertEqual(assignments[-1], [2, 2, 2])
        self.assertTrue(all(r["instruction"] == "READOUT" and r["arguments"]["recipe"] == "z3.copy-rule"
                            for r in plan["requests"]))
        # the premises given with `with:` are type information, not request arguments
        self.assertTrue(all(set(r["arguments"]) == {"recipe", "assignment"} for r in plan["requests"]))
        # status: the weakest kernel entry is the reading 'XOR'
        self.assertEqual(plan["summary"]["status"], "reading")
        self.assertEqual(len(plan["postconditions"]), 2)        # `expected == 9` is decided at compile time

    def test_example_2_gives_the_documented_messages(self):
        plan = check_file(HERE / "examples" / "mw_counting_errors.mml2")
        self.assertFalse(plan["ok"])
        self.assertEqual(codes(plan, "error"), ["F1", "R13", "S4"])
        self.assertEqual(codes(plan, "hint"), ["H12", "H12"])
        self.assertEqual(codes(plan, "warning"), ["W3"])
        self.assertIn("S2", plan["summary"]["seed"])

    def test_same_request_as_the_hand_written_json(self):
        plan = check_source('module z3_copy_rule_enumerate version "1" kernel v5;\n'
                            'let run = readout "z3.copy-rule" { enumerate: true };\n')
        generated = dict(plan["requests"][0])
        hand = json.loads((ROOT / "qam/recipes/examples/z3_copy_rule_mml.json").read_text(encoding="utf-8"))
        generated.pop("id")
        hand.pop("id")
        self.assertEqual(generated, hand)

    def test_same_mma_result_as_the_hand_written_json(self):
        plan = check_source('module gen version "1" kernel v5;\nlet run = readout "z3.copy-rule" { enumerate: true };\n')
        context = ROOT / "scripts/qsc_audit/examples/framework_context.json"
        with tempfile.TemporaryDirectory() as tmp:
            request = Path(tmp) / "gen.json"
            request.write_text(json.dumps(plan["requests"][0]), encoding="utf-8")
            outputs = []
            for path in (ROOT / "qam/recipes/examples/z3_copy_rule_mml.json", request):
                run = subprocess.run([sys.executable, "-m", "qam.tools.readout_db", "--db", str(Path(tmp) / "t.sqlite3"),
                                      "mma", str(context), str(path)], cwd=ROOT, capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)
                outputs.append(json.loads(run.stdout))
        self.assertEqual(outputs[0]["mma_status"], outputs[1]["mma_status"])
        self.assertEqual(outputs[0]["result"], outputs[1]["result"])


class Rules(unittest.TestCase):
    def errors(self, body, head=HEAD):
        return codes(check_source(head + body), "error")

    def test_frame_mixing(self):                                     # rule 1
        self.assertEqual(self.errors("frame M, T;\nlet a : Q@M = 1;\nlet b : Q@T = 2;\nlet c = a + b;\n"), ["F1"])

    def test_star_frame_fits_every_frame(self):
        self.assertEqual(self.errors("frame M;\nlet a : Q@M = 1;\nlet c = a + 2;\n"), [])

    def test_declared_map_moves_frame(self):                         # rule 2
        body = ("frame M, T;\nmap J : M -> T from store:frame-map-exchange-J;\n"
                "let a : Q@M = 1;\nlet b : Q@T = 2;\nlet c = via J(a) + b;\n")
        plan = check_source(HEAD + body)
        self.assertEqual(codes(plan, "error"), [])
        self.assertEqual(plan["statements"][-1]["frame"], "T")
        self.assertEqual(plan["statements"][-1]["status"], "conditional")   # rule 3: min(s(e), s(map))

    def test_quarter_turn_has_no_inverse_and_r_has_no_map(self):
        self.assertEqual(self.errors("frame M, T;\nmap Q : T -> M from store:frame-map-tachyon-quarter-turn;\n"), ["F2"])
        self.assertEqual(self.errors("frame M, R;\nmap B : R -> M from store:frame-map-boost;\n"), ["F2"])

    def test_map_applied_to_wrong_frame(self):
        body = ("frame M, T;\nmap J : M -> T from store:frame-map-exchange-J;\n"
                "let b : Q@T = 2;\nlet c = via J(b);\n")
        self.assertEqual(self.errors(body), ["F2"])

    def test_no_promotion(self):                                     # rule 4
        self.assertEqual(self.errors("assume c = kernel:r67.P;\nlet x : Bool!proved = c;\n"), ["S4"])
        self.assertEqual(self.errors("assume c = kernel:r67.P;\nlet x : Bool!reading = c;\n"), [])

    def test_status_of_kernel_classes(self):                         # rule 5
        plan = check_source(HEAD + "assume a = kernel:radon-hurwitz-adams;\nassume b = kernel:xor-reading;\n"
                                   "measured p = mess:phi;\n")
        status = {s["name"]: s["status"] for s in plan["statements"]}
        self.assertEqual(status, {"a": "proved", "b": "reading", "p": "computed"})

    def test_inputs_and_independence(self):                          # rules 7, 8
        self.assertEqual(self.errors("measured p = mess:phi;\nlet x = 2 * p;\nindependent x;\n"), ["I8"])
        self.assertEqual(self.errors("let x = 2;\nindependent x;\n"), [])

    def test_kernel_entry_must_exist(self):                          # rule 9
        self.assertEqual(self.errors("assume s = kernel:share-one-over-sqrt2;\n"), ["K9"])

    def test_only_for_limits_entry(self):
        self.assertEqual(self.errors("assume f = kernel:H176-fit;\n"), ["K9"])

    def test_measured_key(self):
        self.assertEqual(self.errors("measured x = mess:m_W;\n"), ["M1"])

    def test_seed_report(self):                                      # rule 10
        plan = check_source(HEAD + "assume j = kernel:J;\nmeasured p = mess:phi;\nlet x = given(p, j);\n")
        self.assertEqual(plan["summary"]["seed"], ["S1", "Z2", "Z3"])

    def test_post_hoc_spreads(self):                                 # rule 11
        plan = check_source(HEAD + "assume s = kernel:sign-bit-SAhat;\nlet x = given(1, s);\n")
        self.assertTrue(plan["statements"][-1]["not_blind"])

    def test_promotion_criterion(self):                                # Companion, physical promotion
        draft = 'module t version "1" kernel v5 register v5.99.0;\nframe M;\n'
        plan = check_source(draft + "let x : Int@M = 1;\npredict p = x criterion refuted_if x > 2 at 3 sigma;\n")
        self.assertIn("P1", codes(plan, "warning"))
        promo = plan["predictions"][0]["promotion"]
        self.assertEqual([k for k, v in promo.items() if not v], ["target", "back_translation", "non_overclaim"])
        plan = check_source(draft + "let x : Int@M = 1;\npredict p of q = x criterion refuted_if x > 2 at 3 sigma "
                                    'source "H15" leaves_open [OP1, "C6/T2"];\n')
        self.assertNotIn("P1", codes(plan))
        self.assertTrue(plan["predictions"][0]["promotable"])
        self.assertEqual(plan["predictions"][0]["leaves_open"], ["OP1", "C6/T2"])

    def test_ledger_is_guard_and_lineage_faithful(self):               # Companion, MMA store transition
        plan = check_file(HERE / "examples" / "mw_counting_errors.mml2")
        ledger = plan["ledger"]
        self.assertEqual(ledger[-1]["instruction"], "SNAPSHOT")
        self.assertEqual(ledger[-1]["status"], "guard")                 # errors -> store not admissible
        self.assertEqual(ledger[-1]["defects"], 3)
        for a, b in zip(ledger, ledger[1:]):
            self.assertEqual(a["output_state"], b["source_state"])     # lineage chain
        by = {(e["instruction"], e["address"]): e["status"] for e in ledger}
        self.assertEqual(by[("STORE", "mW_R")], "reject")              # F1
        self.assertEqual(by[("MERGE_CAND", "mW_new")], "reject")       # R13
        self.assertEqual(by[("STORE", "mZ")], "continue")
        ok = check_file(HERE / "examples" / "z3_copies.mml2")["ledger"]
        self.assertEqual(ok[-1]["status"], "halt")
        self.assertEqual(sum(e["instruction"] == "EXPORT" for e in ok), 27)
        self.assertTrue({e["instruction"] for e in ok} <= {"STORE", "LINK", "SNAPSHOT", "CLONE", "ROLLBACK",
                                                           "SCRUB", "MERGE_CAND", "EXPORT"})

    def test_backward_determined_prediction(self):                   # rule 12
        head = 'module t version "1" kernel v5 register v9.0.0;\n'
        errors = self.errors("measured z = mess:m_Z;\npredict p of m_Z = z criterion refuted_if z > 0 at 3 sigma;\n", head)
        self.assertEqual(errors, ["R12"])

    def test_frozen_register(self):                                  # rule 13
        head = 'module t version "1" kernel v5 register v5.16.0;\n'
        self.assertEqual(self.errors("predict p = 1 criterion refuted_if 1 > 2 at 3 sigma;\n", head), ["R13"])
        draft = 'module t version "1" kernel v5 register v9.0.0;\n'
        self.assertEqual(self.errors("predict p = 1 criterion refuted_if 1 > 2 at 3 sigma;\n", draft), [])

    def test_total_language(self):
        body = "fn f(x: Q) -> Q { return f(x); }\nlet y = f(1);\n"
        self.assertEqual(self.errors(body), ["L2"])
        self.assertEqual(self.errors("measured p = mess:phi;\nlet y = for i in 0..p collect i;\n"), ["L1"])

    def test_static_effects_only(self):
        self.assertEqual(self.errors('measured p = mess:phi;\nlet r = readout "z6.branch-reflection" { delta: p };\n'),
                         ["E1"])
        self.assertEqual(self.errors('let r = tape "x" { };\n'), ["E2"])

    def test_append_only_names(self):
        self.assertEqual(self.errors("let x = 1;\nlet x = 2;\n"), ["N1"])

    def test_check_decided_at_compile_time(self):
        self.assertEqual(self.errors('check 1 + 1 == 3 else guard "arithmetic";\n'), ["C1"])

    def test_frame_variable_in_function(self):
        body = ("frame M, T;\nfn twice(x: Q@F) -> Q@F { return 2 * x; }\n"
                "let a : Q@M = 1;\nlet b = twice(a);\n")
        plan = check_source(HEAD + body)
        self.assertEqual(codes(plan, "error"), [])
        self.assertEqual(plan["statements"][-1]["frame"], "M")

    def test_exact_arithmetic_and_pi(self):
        plan = check_source(HEAD + "let a = 1/3 + 1/6;\nlet b = 2/3 * pi;\ncheck a == 1/2;\n")
        values = {s["name"]: s["value"] for s in plan["statements"]}
        self.assertEqual(values, {"a": "1/2", "b": "2/3 pi"})

    def test_german_aliases(self):
        plan = check_source('modul t version "1" kern v5;\nsetze c = kern:r67.P;\nsei x = wenn wahr dann 1 sonst 2;\n'
                            'pruefe x == 1 sonst guard "alias";\n')
        self.assertTrue(plan["ok"], plan["diagnostics"])

    def test_syntax_error(self):
        with self.assertRaises(MMLSyntaxError):
            check_source(HEAD + "let = 1;\n")


if __name__ == "__main__":
    unittest.main()
