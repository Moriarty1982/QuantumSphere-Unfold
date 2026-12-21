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
        plan = check_source(HEAD + 'let r = tape "x" { max_steps: 2 };\n')
        self.assertEqual(plan["requests"][0]["instruction"], "RUN_TAPE")
        self.assertEqual(plan["requests"][0]["arguments"], {"program": "x", "max_steps": 2})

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


QAM_DIR = HERE / "examples" / "qam"


class Stage2(unittest.TestCase):
    """QAM export for qamcheck, the other effects, records and blindness from result notes."""

    def test_effects_equal_the_hand_written_json(self):
        plan = check_file(QAM_DIR / "ok_effects.mml2")
        self.assertTrue(plan["ok"], plan["diagnostics"])
        hand = ["qam/examples/zuse_machine/run_tape_mml.json", "qam/examples/coprocessor/run_qtape_measure_0.json",
                "qam/examples/spin_route_mml.json"]
        for request, path in zip(plan["requests"], hand):
            h = json.loads((ROOT / path).read_text(encoding="utf-8"))
            self.assertEqual((request["instruction"], request["arguments"]), (h["instruction"], h["arguments"]))

    def test_records_have_an_intact_hash_chain(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("qamhash", ROOT / "qam/tools/qamhash.py")
        qamhash = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(qamhash)
        files = sorted(QAM_DIR.glob("*.mml2")) + sorted((HERE / "examples").glob("*.mml2"))
        with tempfile.TemporaryDirectory() as tmp:
            for f in files:
                out = Path(tmp) / (f.stem + ".qam")
                out.write_text(check_file(f)["qam"], encoding="utf-8")
                errors = qamhash.verify(str(out))[3]
                self.assertEqual(errors, [], f.name)

    def test_good_and_bad_programs(self):
        for f in sorted(QAM_DIR.glob("ok_*.mml2")):
            self.assertTrue(check_file(f)["ok"], f.name)
        expected = {"bad_promotion": "S4", "bad_frame": "F1", "bad_independent": "I8", "bad_duplicate": "N1",
                    "bad_map_source": "F2", "bad_same_class": "C1"}
        for name, code in expected.items():
            self.assertEqual(codes(check_file(QAM_DIR / f"{name}.mml2"), "error"), [code], name)

    def test_record_lines(self):
        record = check_file(QAM_DIR / "ok_frames.mml2")["qam"]
        self.assertIn("map J : M -> T", record)
        self.assertRegex(record, r"\np := <6,p>; frame M; status computed; inputs \{p\}")
        self.assertRegex(record, r"\nx := derive\(p,counting\); frame M; status conditional; inputs \{p\}")
        self.assertRegex(record, r"\ny := convert\(J,x\); frame T; status conditional")
        self.assertRegex(record, r"\nz := derive\(x__J\); frame T")
        self.assertIn("\nindependent counting\n", record)
        bad = check_file(QAM_DIR / "bad_promotion.mml2")["qam"]
        self.assertRegex(bad, r"\nx := derive\(p,counting\); frame M; status computed")   # declared, not lowered

    def test_blindness_from_result_notes(self):
        from qam.lang import check as C
        with tempfile.TemporaryDirectory() as tmp:
            old = C.NOTES_DIR
            C.NOTES_DIR = Path(tmp)
            try:
                (Path(tmp) / "a").mkdir()
                (Path(tmp) / "a" / "Ergebnis_H9001_Test.md").write_text(
                    "---\ntest: H9001\nblind: partial\nnot_blind: [anchor interpolation, threshold seen]\n---\n# x\n",
                    encoding="utf-8")
                (Path(tmp) / "a" / "Ergebnis_H9002_Test.md").write_text("# no front matter\n", encoding="utf-8")
                plan = check_source(HEAD + 'let a = 1 source "H9001";\nlet b = 1 source "H9002";\n'
                                           'let c = 1 source "H9003";\n')
            finally:
                C.NOTES_DIR = old
        self.assertEqual(codes(plan), ["H12", "H13", "W2"])
        a = next(s for s in plan["statements"] if s["name"] == "a")
        self.assertEqual(a["not_blind"], ["result note H9001: anchor interpolation", "result note H9001: threshold seen"])


class Stage2b(unittest.TestCase):
    """match, branch with CLONE / MERGE_CAND / ROLLBACK, HC/OP chain, recipe declarations."""

    def plan(self, body):
        return check_source(HEAD + body)

    def test_example_program(self):
        plan = check_file(QAM_DIR / "ok_branch_hcop.mml2")
        self.assertTrue(plan["ok"], plan["diagnostics"])
        names = [s["name"] for s in plan["statements"] if not s.get("rolled_back")]
        self.assertIn("c", names)                                      # merged branch stays visible
        self.assertEqual(len(plan["dispatches"]), 1)                   # match on a receipt
        self.assertEqual(plan["dispatches"][0]["arms"], ["continue", "guard", "reject"])

    def test_match_static_and_codes(self):
        plan = self.plan("let a = match 3 { 1 => 10; 3 => 30; _ => 0 };\ncheck a == 30 else reject \"m\";\n")
        self.assertTrue(plan["ok"], plan["diagnostics"])
        self.assertEqual(codes(self.plan("let x = match 2 { 1 => 1; 1 => 2; _ => 0 };\n"), "error"), ["A2"])
        self.assertEqual(codes(self.plan("let x = match 2 { _ => 1; 2 => 2 };\n"), "error"), ["A2"])
        unknown = ('fn f(g: Q) -> Receipt { return readout "z3.copy-rule" { assignment: list[g, 0, 0] }; }\n'
                   'let q = f(0);\nlet x = match q.status { continue => 1; guard => 0 };\n')
        self.assertEqual(codes(self.plan(unknown), "error"), ["A1"])

    def test_branch_ledger(self):
        plan = self.plan("let a = 1;\nbranch t { let b = a + 1; } rollback;\nlet b = 7;\n"
                         "branch u { let c = 2; } merge;\n")
        self.assertTrue(plan["ok"], plan["diagnostics"])
        ledger = plan["ledger"]
        clone = next(e for e in ledger if e["instruction"] == "CLONE")
        rollback = next(e for e in ledger if e["instruction"] == "ROLLBACK")
        self.assertEqual(rollback["output_state"], clone["source_state"])   # back to the snapshot
        self.assertIn("MERGE_CAND", [e["instruction"] for e in ledger])
        for a, b in zip(ledger, ledger[1:]):
            self.assertEqual(a["output_state"], b["source_state"])         # lineage unbroken
        self.assertIn("rolled back (ROLLBACK), not exported: b", plan["qam"])
        bad = self.plan("branch t { predict p of m_Z = 1 criterion refuted_if 1 > 0 at 3 sigma; } rollback;\n")
        self.assertIn("B1", codes(bad, "error"))

    def test_hcop_chain(self):
        ok = self.plan('let r = route(normalize(handoff(capture(1, "rho"))), true);\n'
                       'let back = return_op(resolve(compare(r), "split"));\n')
        self.assertTrue(ok["ok"], ok["diagnostics"])
        self.assertEqual(codes(self.plan("let h = normalize(capture(1));\n"), "error"), ["O1"])
        self.assertEqual(codes(self.plan("let x = compare(route(normalize(handoff(capture(1))), false));\n"),
                               "error"), ["O2"])
        self.assertEqual(codes(self.plan('let x = resolve(compare(route(normalize(handoff(capture(1))), true)), '
                                         '"maybe");\n'), "error"), ["O3"])
        self.assertEqual(codes(self.plan("let x = certify(return_op(route(normalize(handoff(capture(1))), "
                                         "false)));\n")), ["O4"])

    def test_recipe_declarations(self):
        self.assertEqual(codes(self.plan('recipe "r.x" (a: Frame) { return record{ v: 1 }; }\n'), "error"), ["T5"])
        self.assertEqual(codes(self.plan('recipe "z6.branch-reflection" (a: Q) { return record{ v: a }; }\n'),
                               "error"), ["N1"])
        plan = check_file(HERE / "examples" / "z6_branch.mml2")
        self.assertTrue(plan["ok"], plan["diagnostics"])
        self.assertEqual(list(plan["recipes"]), ["mml2.z6.branch-reflection"])
        self.assertIn("% recipe mml2.z6.branch-reflection: code (qam.lang codegen)", plan["qam"])


class Stage4(unittest.TestCase):
    """RUN_PROGRAM: requests run through MMA, checks and matches decided on the receipts, replay bit for bit."""

    RUN = HERE / "examples" / "run"

    def setUp(self):
        from qam.tools import readout_db
        from scripts.qsc_audit import tensor_grammar_check as tensor
        self.readout_db = readout_db
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = readout_db.connect(Path(tmp.name) / "q.sqlite3")
        self.addCleanup(self.db.close)
        self.context = tensor.load_json(ROOT / "scripts/qsc_audit/examples/framework_context.json")

    def run_file(self, path):
        from qam.lang.__main__ import run_request
        request = run_request(path)
        return request, self.readout_db.execute_mml(self.db, self.context, request)

    def replay(self, request, receipt):
        from scripts.qsc_audit.framework_interface import FrameworkInterface
        return self.readout_db.program_mml(self.db, FrameworkInterface(self.context), json.loads(json.dumps(request)),
                                           trace=receipt.get("premise_trace"), store=False)

    def test_program_decided_on_receipts_and_replayed(self):
        request, receipt = self.run_file(self.RUN / "ok_run.mml2")
        self.assertEqual(receipt["mma_status"], "continue", receipt["errors"] + receipt["obligations"])
        result = receipt["result"]
        self.assertEqual([s["mma_status"] for s in result["steps"]], ["continue", "guard", "continue"])
        self.assertEqual([s["instruction"] for s in result["steps"]], ["READOUT", "READOUT", "RUN_HCOP"])
        self.assertTrue(all(c["holds"] is True for c in result["checks"]))
        self.assertEqual(result["matches"], [{"line": 6, "subject": "opens.status", "value": "guard", "arm": "guard"}])
        stored = {row[0] for row in self.db.execute("SELECT receipt_hash FROM mma_receipts")}
        self.assertTrue({s["receipt_hash"] for s in result["steps"]} <= stored)     # step receipts are stored
        self.assertEqual(self.replay(request, receipt)["receipt_hash"], receipt["receipt_hash"])

    def test_computed_requests_feed_back_and_replay(self):
        plan = check_file(self.RUN / "feedback.mml2")
        self.assertTrue(plan["ok"], plan["diagnostics"])
        self.assertEqual([r["id"] for r in plan["requests"]], ["feedback_001"])
        self.assertEqual([(c["id"], c["from"]) for c in plan["computed"]],
                         [("feedback_c001", ["feedback_001"]), ("feedback_c002", ["feedback_001"])])
        self.assertEqual(plan["computed"][0]["arguments"]["assignment"],
                         {"computed": "pick", "from": ["feedback_001"]})
        self.assertEqual(codes(plan, "hint"), ["E2", "E2"])
        request, receipt = self.run_file(self.RUN / "feedback.mml2")
        self.assertEqual(receipt["mma_status"], "continue", receipt["errors"] + receipt["obligations"])
        steps = receipt["result"]["steps"]
        self.assertEqual([(s["id"], s["mma_status"]) for s in steps],
                         [("feedback_001", "continue"), ("feedback_c001", "continue"), ("feedback_c002", "guard")])
        self.assertEqual(steps[1]["arguments"]["assignment"], [1, 1, 1])     # 5th closing assignment of 27
        self.assertEqual(steps[2]["arguments"]["assignment"], [1, 1, 2])
        self.assertEqual(steps[1]["computed_from"], ["feedback_001"])
        self.assertTrue(all(c["holds"] is True for c in receipt["result"]["checks"]))
        self.assertEqual(self.replay(request, receipt)["receipt_hash"], receipt["receipt_hash"])

    def test_receipt_value_typed_at_run_time(self):
        _, receipt = self.run_file(self.RUN / "feedback_type.mml2")
        self.assertEqual(receipt["mma_status"], "reject")
        self.assertIn("at run time: `label` is declared Str but is Q", receipt["errors"][0])
        self.assertEqual([s["id"] for s in receipt["result"]["steps"]], ["feedback_type_001"])   # c001 not built

    def test_computed_request_without_result_guards(self):
        request, receipt = self.run_file(self.RUN / "feedback_missing.mml2")
        self.assertEqual(receipt["mma_status"], "guard")
        self.assertIn("computed request feedback_missing_c001 not built", receipt["obligations"][0])
        self.assertEqual(receipt["result"]["skipped"], [{"id": "feedback_missing_c001", "instruction": "READOUT"}])
        self.assertEqual(self.replay(request, receipt)["receipt_hash"], receipt["receipt_hash"])

    def test_guard_stays_guard(self):
        request, receipt = self.run_file(self.RUN / "guard_unread.mml2")
        self.assertEqual(receipt["mma_status"], "guard")
        self.assertIn("never reads its status", receipt["obligations"][0])
        again = self.replay(request, receipt)
        self.assertEqual((again["mma_status"], again["receipt_hash"]), ("guard", receipt["receipt_hash"]))

    def test_failed_check_rejects(self):
        _, receipt = self.run_file(self.RUN / "reject_check.mml2")
        self.assertEqual(receipt["mma_status"], "reject")
        self.assertIn("check failed (reject)", receipt["errors"][0])

    def test_example_1_post_conditions_hold_after_the_run(self):
        _, receipt = self.run_file(HERE / "examples" / "z3_copies.mml2")
        self.assertEqual(receipt["mma_status"], "continue", receipt["obligations"])
        self.assertEqual(len(receipt["result"]["steps"]), 27)
        self.assertEqual([c["holds"] for c in receipt["result"]["checks"]], [True, True])

    def test_hcop_words(self):
        _, receipt = self.run_file(self.RUN / "hcop_words.mml2")
        self.assertEqual(receipt["mma_status"], "continue", receipt["errors"] + receipt["obligations"])
        decisions = []
        for step in receipt["result"]["steps"]:
            row = self.db.execute("SELECT receipt FROM mma_receipts WHERE receipt_hash = ?",
                                  (step["receipt_hash"],)).fetchone()
            sub = json.loads(row[0])
            decisions.append((sub["result"]["decision"], sub["result"]["final_object"], sub["mma_status"]))
            self.assertIsNone(sub["result"]["certificate"])
        self.assertEqual(decisions, [("bind", "BoundState", "continue"), ("frontier", "FrontierState", "continue"),
                                     (None, "CertificateFinal", "guard")])

    def test_compile_errors_reject(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.mml2"
            bad.write_text(HEAD + "let x = y;\n", encoding="utf-8")
            _, receipt = self.run_file(bad)
        self.assertEqual(receipt["mma_status"], "reject")
        self.assertEqual(receipt["result"]["steps"], [])

    def test_match_and_if_steer_which_requests_run(self):
        request, receipt = self.run_file(self.RUN / "steer.mml2")
        self.assertEqual(receipt["mma_status"], "continue", receipt["errors"] + receipt["obligations"])
        result = receipt["result"]
        self.assertEqual([(s["id"], s["mma_status"]) for s in result["steps"]],
                         [("steer_001", "guard"), ("steer_003", "continue"), ("steer_004", "continue")])
        self.assertEqual(result["skipped"], [{"id": "steer_002", "instruction": "READOUT"},
                                             {"id": "steer_005", "instruction": "RUN_HCOP"}])
        self.assertEqual([m["arm"] for m in result["matches"]], ["_"])
        self.assertEqual([i["arm"] for i in result["ifs"]], ["then"])
        stored = {row[0] for row in self.db.execute("SELECT receipt_hash FROM mma_receipts")}
        self.assertEqual(len(stored), 4)                     # three steps and the program, nothing from skipped arms
        self.assertEqual(self.replay(request, receipt)["receipt_hash"], receipt["receipt_hash"])

    def test_plan_lists_requests_per_arm(self):
        plan = check_file(self.RUN / "steer.mml2")
        self.assertEqual([d["requests"] for d in plan["dispatches"]],
                         [{"continue": ["steer_002"], "_": ["steer_003"]}, {"then": ["steer_004"], "else": ["steer_005"]}])

    def test_rolled_back_branch_still_runs_and_keeps_its_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trial.mml2"
            path.write_text(HEAD + 'branch trial { let t = readout "z3.copy-rule" { assignment: list[0, 0, 1] }; } '
                                   'rollback;\n', encoding="utf-8")
            _, receipt = self.run_file(path)
        step, = receipt["result"]["steps"]
        self.assertEqual((step["branch"], step.get("rolled_back"), step["mma_status"]), (["trial"], True, "guard"))
        self.assertEqual(receipt["mma_status"], "guard")

    def test_hcop_static_rule(self):
        r = 'let r = route(normalize(handoff(capture(1, "t"))), true);\n'
        ok = check_source(HEAD + r + 'let x = return_op(resolve(compare(r, 1/10, 1/20), 1/100, true));\n'
                          'let run = execute(x);\n')
        self.assertTrue(ok["ok"], ok["diagnostics"])
        steps = ok["requests"][0]["arguments"]["steps"]
        self.assertEqual(ok["requests"][0]["instruction"], "RUN_HCOP")
        self.assertEqual(steps[4], {"op": "COMPARE_HC", "d_joint": "1/10", "d_sep": "1/20"})
        self.assertEqual(steps[5], {"op": "RESOLVE", "epsilon": "1/100", "ranking_stable": True})
        contradiction = HEAD + r + 'let x = resolve(compare(r, 1/10, 1/20), 1/100, true, "bind");\n'
        self.assertEqual(codes(check_source(contradiction), "error"), ["O3"])
        self.assertEqual(codes(check_source(HEAD + r + 'let x = compare(r, 1/20, 1/10);\n'), "error"), ["O3"])


class ZFLayer(unittest.TestCase):
    """QAM over ZF (Companion 07): coded states, layers, operator graphs and closure classes in the record."""

    MAPS = ('frame M, T;\nmap J : M -> T from store:frame-map-exchange-J;\n'
            'measured p : Q@M = mess:phi +- 1/1000;\nlet x : Q@M = 2 * p;\n')

    def test_same_class_follows_transports_only(self):
        ok = check_source(HEAD + self.MAPS + 'let y = via J(x);\nlet x2 : Q@M = x + 1;\n'
                          'check same_class(x, y) else reject "t";\ncheck same_class(y, x) else reject "s";\n'
                          'check not same_class(x, x2) else reject "d";\n')
        self.assertTrue(ok["ok"], ok["diagnostics"])
        bad = check_source(HEAD + self.MAPS + 'let x2 : Q@M = x + 1;\ncheck same_class(x, x2) else reject "d";\n')
        self.assertEqual(codes(bad, "error"), ["C1"])
        self.assertEqual(codes(check_source(HEAD + self.MAPS + 'let b = same_class(x, 1);\n'), "error"), ["T3"])

    def test_rolled_back_transport_does_not_link(self):
        src = (HEAD + self.MAPS + 'branch t { let y = via J(x); } rollback;\nlet y : Q@M = x;\n'
               'check not same_class(x, y) else reject "r";\n')
        plan = check_source(src)
        self.assertTrue(plan["ok"], plan["diagnostics"])

    def test_zf_block_of_the_record(self):
        record = check_file(QAM_DIR / "ok_zf.mml2")["qam"]
        zf = record.split("% ZF layer", 1)[1]
        self.assertIn("\nzf x := <0,x>\n", zf)
        self.assertIn("\nzf L.M := <1,M,{p,x,u,x2}>\n", zf)
        self.assertIn("\nzf w.p := <6,p>\n", zf)
        self.assertIn("\nzf J := <2,L.M,L.T,{(x,y)}>\n", zf)
        self.assertIn("\ntransport K y u\n", zf)
        self.assertIn("\nsame x u\n", zf)
        self.assertNotIn("same x x2", zf)          # a negated check is not exported


if __name__ == "__main__":
    unittest.main()
