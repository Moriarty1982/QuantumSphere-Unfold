import copy
import json
from pathlib import Path
import tempfile
import unittest

from qam.recipes import prediction_register as pr
from qam.tools import readout_db
from qam.tools.qamhash import verify

ROOT = Path(__file__).resolve().parents[2]
CONTEXT = ROOT / "scripts/qsc_audit/examples/framework_context.json"
FROZEN_V560 = "7cb062c087c30c65f81c22647d068b1b337445af4bffac3140a34b3685a2669d"
FROZEN_V570 = "6ac9a4be6c4755c3a93f926dc188e50e8e05bd35188e0b8939949fc7338f0d2e"
FROZEN_V580 = "f5d493568f4612adca5dac0b2ff3ed819bd77fcc0f7616d70aa4754f709e31ca"
FROZEN_V590 = "807dc206cf24237f6d9f42b432667fbf1d11fb0bbbcd21d99c4f9e7fb027d8d1"
FROZEN_V5100 = "79bcd464dfd44a1caa3c7da5282615111b4c1cc3416648d9ec1f3e85ef5f2eb5"
FROZEN_V5110 = "d4ae836f2775c371d87f809183d6114eb3103a4dc1fe1ac83778bf49473cadf3"
FROZEN_V5120 = "f62cc4d633aa5ea051d5691bed459b4e3ba99f6b0d25368aa303710681126205"
FROZEN_V5130 = "dd252fa3a5df708428c6672381c45a03afdaaa3275f27796a4dc237960816fa9"
FROZEN_V5140 = "89ba53627401776720c61ee3bddc6746c9a1de08ae8c53d59c0c544d2f1c397a"


def request(entry, measurement, version="v5.6.0"):
    register = pr.load_register(version)
    return {"recipe": "register.compare-measurement", "version": version, "entry": entry,
            "entry_hash": pr.entry_hashes(register)[entry], "measurement": measurement}


def value(quantity, v, sigma, source="Test", version="2027", day="2027-06-01", label=None):
    return {"type": "value", "quantity": quantity, "source": source, "label": label or quantity,
            "version": version, "date": day, "value": v, "sigma": sigma}


class RegisterIntegrity(unittest.TestCase):
    def test_frozen_hash_is_stable(self):
        self.assertEqual(pr.FROZEN["v5.6.0"], FROZEN_V560)
        self.assertEqual(pr.verify(), [])
        register = pr.load_register("v5.6.0")
        self.assertEqual(len(register["entries"]), 23)
        self.assertEqual(register["doi"], "10.5281/zenodo.24632437")

    def test_any_readjustment_changes_the_hash(self):
        register = pr.load_register("v5.6.0")
        tuned = copy.deepcopy(register)
        next(e for e in tuned["entries"] if e["id"] == "H227-sum-mnu")["prediction"]["value"] = "59.31"
        with self.assertRaises(ValueError):
            pr.check_frozen(tuned)
        moved = copy.deepcopy(register)
        moved["dependencies"]["H227"]["set"].remove("branch sign (author)")
        self.assertNotEqual(pr.entry_hashes(moved)["H227-sum-mnu"], pr.entry_hashes(register)["H227-sum-mnu"])

    def test_qam_record_verifies_and_binds_entry_hashes(self):
        path = pr.DATA / "register_v5_6_0.qam"
        _, claims, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        register = pr.load_register("v5.6.0")
        text, claim_hashes = pr.qam_record(register)
        self.assertEqual(path.read_text(encoding="utf-8"), text)
        by_key = {claim["key"]: claim for claim in claims}
        sum_claim = by_key["pred_H227_sum_mnu"]
        self.assertEqual(sum_claim["status"], "conditional")
        self.assertEqual(set(sum_claim["inputs"]), {"phi", "dm2_31", "mixing_data"})
        self.assertIn(pr.entry_hashes(register)["H227-sum-mnu"], sum_claim["statement"])
        self.assertEqual(claim_hashes["H227-sum-mnu"], sum_claim["hash"])

    def test_corrections_never_edit_the_frozen_entry(self):
        corrections = {item["id"]: item for item in pr.load_corrections()}
        fork = corrections["C-H246-theta12-fork"]
        self.assertEqual(fork["frozen_version"], "v5.6.0")
        self.assertEqual(fork["proposed_entry"]["prediction"]["value"], "0.3195")
        entry = next(e for e in pr.load_register("v5.6.0")["entries"] if e["id"] == "H206-H208-s12")
        self.assertIn("0.3036", entry["refuted_if"])
        self.assertFalse(corrections["C-r76-branch-sign"]["values_change"])


class RegisterV570(unittest.TestCase):
    """Register r80 (v5.7.0): successor of r75; v5.6.0 stays frozen and unchanged."""

    def setUp(self):
        self.old = pr.load_register("v5.6.0")
        self.new = pr.load_register("v5.7.0")
        self.entries = {e["id"]: e for e in self.new["entries"]}

    def test_frozen_and_successor(self):
        self.assertEqual(pr.FROZEN["v5.7.0"], FROZEN_V570)
        self.assertEqual(pr.check_frozen(self.new), FROZEN_V570)
        self.assertEqual(pr.check_frozen(self.old), FROZEN_V560)
        self.assertEqual((self.new["round"], self.new["published"]), ("v4.10.0-r80 with addendum v4.10.0-r81", "2026-11-29"))
        self.assertEqual(self.new["predecessor"]["doi"], self.old["doi"])
        self.assertEqual(len(self.new["entries"]), 27)

    def test_unchanged_rows_are_copies_of_r75(self):
        old = {e["id"]: e for e in self.old["entries"]}
        unchanged = [e for e in self.new["entries"] if e["change"] == "unchanged"]
        self.assertEqual(len(unchanged), 22)
        for entry in unchanged:
            self.assertEqual({k: v for k, v in entry.items() if k != "change"}, old[entry["id"]])
        # H227 values are unchanged; only the class of the branch sign moves (r76.9, r80.5).
        self.assertEqual(self.entries["H227-sum-mnu"]["prediction"], {"kind": "value", "value": "59.30", "sigma": "0.24"})
        row = self.new["dependencies"]["H227"]
        self.assertNotIn("branch sign (author)", row["set"])
        self.assertIn("N-hat real (H173)", row["set"])
        self.assertTrue(any("branch sign as consequence" in item for item in row["derived"]))

    def test_withdrawn_and_new_rows_with_reasons(self):
        self.assertNotIn("H206-H208-s12", self.entries)
        (withdrawn,) = self.new["withdrawn"]
        self.assertEqual((withdrawn["id"], withdrawn["reason"]), ("H206-H208-s12", "error"))
        self.assertEqual(withdrawn["reason_text"],
                         "error of scope in H208 (incomplete search), found through progress of the model (H246)")
        values = {i: self.entries[i]["prediction"].get("value") or self.entries[i]["prediction"]["values"]
                  for i in ("K2-min-s12", "Full-s12", "Full-s13", "Full-s23", "Full-delta")}
        self.assertEqual(values, {"K2-min-s12": {"kappa_pinned_theta13": "0.3195", "strength_tan_phi": "0.3198"},
                                  "Full-s12": "0.30405", "Full-s13": "0.02180", "Full-s23": "0.49449",
                                  "Full-delta": {"plus": "101.5", "with_H125": "258.5"}})
        for ident in values:
            self.assertEqual((self.entries[ident]["change"], self.entries[ident]["fixed"]), ("new", "2026-11-29"))
        reasons = {c["row"]: c["reason"] for c in self.new["changes"]}
        self.assertEqual(reasons["r75.3: sin^2 theta_12, structural reading H206-H208"], "error")
        self.assertEqual(reasons["sin^2 theta_12, full model"], "model progress")
        self.assertIn("share 2/3 (H261)", self.new["dependencies"]["full-model"]["set"])

    def test_corrections_entered_in_v570(self):
        corrections = {item["id"]: item for item in pr.load_corrections()}
        self.assertEqual(corrections["C-r76-branch-sign"]["entered_in"], "v5.7.0")
        fork = corrections["C-H246-theta12-fork"]
        self.assertEqual((fork["reason"], fork["entered_in"], fork["new_entries"]), ("error", "v5.7.0", ["K2-min-s12"]))
        self.assertEqual(fork["status_history"][0]["reason"], "model progress")
        full = corrections["C-r78-full-model"]
        self.assertEqual((full["reason"], full["entries"]), ("model progress", []))

    def test_qam_record_v570(self):
        path = pr.DATA / "register_v5_7_0.qam"
        _, claims, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        text, claim_hashes = pr.qam_record(self.new)
        self.assertEqual(path.read_text(encoding="utf-8"), text)
        claim = {c["key"]: c for c in claims}["pred_Full_s13"]
        self.assertEqual(set(claim["inputs"]), {"phi", "pole_masses", "dm2_21", "dm2_31"})
        self.assertEqual(claim["status"], "conditional")
        self.assertEqual(claim_hashes["Full-s13"], claim["hash"])

    def test_compare_new_rows(self):
        def run(entry, measurement):
            return pr.compare_measurement(request(entry, measurement, version="v5.7.0"))
        ok = run("Full-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO"))
        self.assertEqual(ok["result"]["verdict"], "compatible")
        self.assertEqual(ok["result"]["entry"]["introduced_by"][0]["id"], "C-r78-full-model")
        minimal = run("K2-min-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO"))
        self.assertEqual(minimal["result"]["verdict"], "refuted")
        delta = run("Full-delta", value("delta_CP_deg", "250", "10"))
        self.assertEqual(delta["result"]["verdict"], "partly refuted")
        before = run("Full-s13", value("sin2_theta13", "0.0220", "0.0005", day="2026-11-01"))
        self.assertFalse(before["result"]["counts_as_test"])
        # The same measurement still runs against the frozen v5.6.0 row of H206-H208 (r75.1(d)).
        frozen = pr.compare_measurement(request("H206-H208-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO")))
        self.assertEqual(frozen["result"]["verdict"], "undecided")


class RegisterV580(unittest.TestCase):
    """Register r85 (v5.8.0): every row of v5.7.0 unchanged; v5.6.0 and v5.7.0 stay frozen and unchanged."""

    def setUp(self):
        self.old = pr.load_register("v5.7.0")
        self.new = pr.load_register("v5.8.0")

    def test_frozen_and_successor(self):
        self.assertEqual(pr.FROZEN["v5.8.0"], FROZEN_V580)
        self.assertEqual(pr.check_frozen(self.new), FROZEN_V580)
        self.assertEqual(pr.check_frozen(self.old), FROZEN_V570)
        self.assertEqual(pr.check_frozen(pr.load_register("v5.6.0")), FROZEN_V560)
        self.assertEqual(list(pr.REGISTERS)[-1], pr.LATEST)
        self.assertEqual((self.new["round"], self.new["published"], self.new["doi"]),
                         ("v4.10.0-r85", "2026-11-30", "10.5281/zenodo.24685167"))
        self.assertEqual((self.new["predecessor"]["version"], self.new["predecessor"]["doi"]),
                         ("v5.7.0", self.old["doi"]))
        self.assertEqual(set(self.new["companion_records"].values()), {"10.5281/zenodo.24685199", "10.5281/zenodo.24685192", "10.5281/zenodo.24685175"})

    def test_every_row_of_v570_unchanged(self):
        old = {e["id"]: e for e in self.old["entries"]}
        self.assertEqual([e["id"] for e in self.new["entries"]], [e["id"] for e in self.old["entries"]])
        for entry in self.new["entries"]:
            self.assertEqual(entry["change"], "unchanged")
            self.assertEqual({k: v for k, v in entry.items() if k != "change"},
                             {k: v for k, v in old[entry["id"]].items() if k != "change"})
        self.assertEqual(self.new["withdrawn"], [])
        # Only the full-model row is restated (S-A-hat <=> position (N), orthonormality numerical); measured keys stay.
        changed = sorted(n for n in self.old["dependencies"]
                         if self.old["dependencies"][n] != self.new["dependencies"][n])
        self.assertEqual(changed, ["full-model"])
        row, before = self.new["dependencies"]["full-model"], self.old["dependencies"]["full-model"]
        self.assertEqual((row["measured_keys"], row["post_hoc"], row["frame"]),
                         (before["measured_keys"], before["post_hoc"], before["frame"]))
        self.assertTrue(any("position (N)" in item and "S-A-hat" in item for item in row["set"]))

    def test_descriptive_changes_move_no_value(self):
        changes = {c["row"]: c for c in self.new["changes"]}
        self.assertEqual(len(changes), 5)
        self.assertTrue(all(c["values_change"] is False for c in changes.values()))
        self.assertEqual(changes["r80.2: axis of Convention F"]["reason"], "author decision")
        self.assertEqual(changes["r81.8: sign bit S-A-hat"]["reason"], "model progress")
        broken = copy.deepcopy(self.new)
        broken["changes"][2]["values_change"] = True
        with self.assertRaises(ValueError):
            pr.validate(broken)
        # No correction is entered in v5.8.0: no value moved.
        self.assertFalse(any(item.get("entered_in") == "v5.8.0" for item in pr.load_corrections()))
        mw = [item for item in self.new["not_registered"] if item["what"].startswith("alternative m_W reading")]
        self.assertEqual([item["value"] for item in mw], ["80.3572 GeV"])
        self.assertNotIn("80.3572", json.dumps(self.new["entries"]))

    def test_qam_record_v580(self):
        path = pr.DATA / "register_v5_8_0.qam"
        _, claims, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        text, claim_hashes = pr.qam_record(self.new)
        self.assertEqual(path.read_text(encoding="utf-8"), text)
        claim = {c["key"]: c for c in claims}["pred_Full_s13"]
        self.assertEqual(set(claim["inputs"]), {"phi", "pole_masses", "dm2_21", "dm2_31"})
        self.assertNotEqual(claim_hashes["Full-s13"], pr.qam_record(self.old)[1]["Full-s13"])

    def test_compare_against_v580(self):
        ok = pr.compare_measurement(request("Full-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO"),
                                            version="v5.8.0"))
        self.assertEqual((ok["result"]["verdict"], ok["result"]["register"]["version"]), ("compatible", "v5.8.0"))
        self.assertEqual(ok["result"]["entry"]["introduced_by"], [])
        mw = pr.compare_measurement(request("H15-mW", value("m_W", "80.3800", "0.0050"), version="v5.8.0"))
        self.assertEqual(mw["result"]["verdict"], "refuted")


class RegisterV590(unittest.TestCase):
    """Register v5-r05 (v5.9.0): every row of v5.8.0 unchanged, no dependency row moves; earlier registers stay frozen."""

    def setUp(self):
        self.old = pr.load_register("v5.8.0")
        self.new = pr.load_register("v5.9.0")

    def test_frozen_and_successor(self):
        self.assertEqual(pr.FROZEN["v5.9.0"], FROZEN_V590)
        self.assertEqual(pr.check_frozen(self.new), FROZEN_V590)
        self.assertEqual(pr.check_frozen(self.old), FROZEN_V580)
        self.assertEqual(list(pr.REGISTERS)[-1], pr.LATEST)
        self.assertEqual((self.new["round"], self.new["published"]), ("v5-r05", "2026-12-02"))
        self.assertEqual((self.new["predecessor"]["version"], self.new["predecessor"]["doi"]),
                         ("v5.8.0", self.old["doi"]))

    def test_every_row_of_v580_unchanged(self):
        old = {e["id"]: e for e in self.old["entries"]}
        self.assertEqual([e["id"] for e in self.new["entries"]], [e["id"] for e in self.old["entries"]])
        for entry in self.new["entries"]:
            self.assertEqual(entry["change"], "unchanged")
            self.assertEqual(entry, old[entry["id"]])
        self.assertEqual(self.new["dependencies"], self.old["dependencies"])
        self.assertEqual(self.new["withdrawn"], [])

    def test_descriptive_changes_move_no_value(self):
        changes = self.new["changes"]
        self.assertEqual(len(changes), 5)
        self.assertTrue(all(c["values_change"] is False for c in changes))
        self.assertEqual([c["reason"] for c in changes if c["reason"] == "error"], ["error"])
        self.assertFalse(any(item.get("entered_in") == "v5.9.0" for item in pr.load_corrections()))
        # H333 and the H325 sign stay outside the register.
        text = json.dumps(self.new["entries"])
        self.assertNotIn("3/4", text)
        self.assertNotIn("258.49", text)
        whats = [item["what"] for item in self.new["not_registered"]]
        self.assertTrue(any("H333" in w for w in whats))
        self.assertTrue(any("H325" in w for w in whats))

    def test_qam_record_v590(self):
        path = pr.DATA / "register_v5_9_0.qam"
        _, _, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        self.assertEqual(path.read_text(encoding="utf-8"), pr.qam_record(self.new)[0])

    def test_compare_against_v590(self):
        ok = pr.compare_measurement(request("Full-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO"),
                                            version="v5.9.0"))
        self.assertEqual((ok["result"]["verdict"], ok["result"]["register"]["version"]), ("compatible", "v5.9.0"))


class RegisterV5100(unittest.TestCase):
    """Register v5-r18 (v5.10.0): every row and dependency row of v5.9.0 unchanged in value; earlier registers stay frozen."""

    def setUp(self):
        self.old = pr.load_register("v5.9.0")
        self.new = pr.load_register("v5.10.0")

    def test_frozen_and_successor(self):
        self.assertEqual(pr.FROZEN["v5.10.0"], FROZEN_V5100)
        self.assertEqual(pr.check_frozen(self.new), FROZEN_V5100)
        self.assertEqual(pr.check_frozen(self.old), FROZEN_V590)
        self.assertEqual(pr.check_frozen(pr.load_register("v5.8.0")), FROZEN_V580)
        self.assertEqual(pr.check_frozen(pr.load_register("v5.7.0")), FROZEN_V570)
        self.assertEqual(pr.check_frozen(pr.load_register("v5.6.0")), FROZEN_V560)
        self.assertIn("v5.10.0", pr.REGISTERS)
        self.assertEqual((self.new["round"], self.new["published"]), ("v5-r18", "2026-12-04"))
        self.assertEqual((self.new["predecessor"]["version"], self.new["predecessor"]["doi"]),
                         ("v5.9.0", self.old["doi"]))

    def test_versions_sort_numerically(self):
        order = list(pr.REGISTERS)
        key = lambda version: tuple(int(part) for part in version.lstrip("v").split("."))
        self.assertEqual(order, sorted(order, key=key))
        self.assertGreater(key("v5.10.0"), key("v5.9.0"))
        self.assertLess("v5.10.0", "v5.9.0")  # plain string order is wrong, so no code may use it

    def test_every_row_of_v590_unchanged(self):
        old = {e["id"]: e for e in self.old["entries"]}
        self.assertEqual([e["id"] for e in self.new["entries"]], [e["id"] for e in self.old["entries"]])
        self.assertEqual(len(self.new["entries"]), 27)
        for entry in self.new["entries"]:
            self.assertEqual(entry["change"], "unchanged")
            self.assertEqual(entry, old[entry["id"]])
        self.assertEqual(self.new["dependencies"], self.old["dependencies"])
        self.assertEqual(self.new["withdrawn"], [])

    def test_descriptive_changes_move_no_value(self):
        changes = self.new["changes"]
        self.assertEqual(len(changes), 8)
        self.assertTrue(all(c["values_change"] is False and c["reason"] == "model progress" for c in changes))
        ordering = next(c for c in changes if "H227-ordering" in c["row"])
        self.assertIn("N-hat real (H357)", ordering["in_v5_10_0"])
        whats = [item["what"] for item in self.new["not_registered"]]
        for tag in ("H333", "H325", "H347", "H358", "H417", "H412"):
            self.assertTrue(any(tag in w for w in whats), tag)
        self.assertEqual(self.new["model_state"][-1]["input"], "seed list (7 numbers, 2 bits, 9 structural settings)")
        self.assertEqual(len(self.new["model_state"]), len(self.old["model_state"]) + 1)

    def test_qam_record_v5100(self):
        path = pr.DATA / "register_v5_10_0.qam"
        _, _, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        self.assertEqual(path.read_text(encoding="utf-8"), pr.qam_record(self.new)[0])

    def test_compare_against_v5100(self):
        ok = pr.compare_measurement(request("Full-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO"),
                                            version="v5.10.0"))
        self.assertEqual((ok["result"]["verdict"], ok["result"]["register"]["version"]), ("compatible", "v5.10.0"))


class RegisterV5110(unittest.TestCase):
    """Register v5-r28 (v5.11.0): 26 rows and every dependency row of v5.10.0 unchanged; one row corrected in wording (error, v5-r26)."""

    def setUp(self):
        self.old = pr.load_register("v5.10.0")
        self.new = pr.load_register("v5.11.0")

    def test_frozen_and_successor(self):
        self.assertEqual(pr.FROZEN["v5.11.0"], FROZEN_V5110)
        self.assertEqual(pr.check_frozen(self.new), FROZEN_V5110)
        self.assertEqual(pr.check_frozen(self.old), FROZEN_V5100)
        self.assertIn("v5.11.0", pr.REGISTERS)
        self.assertEqual((self.new["round"], self.new["published"]), ("v5-r28", "2026-12-05"))
        self.assertEqual((self.new["predecessor"]["version"], self.new["predecessor"]["doi"]),
                         ("v5.10.0", self.old["doi"]))

    def test_rows_of_v5100_unchanged_except_the_quadrant(self):
        old = {e["id"]: e for e in self.old["entries"]}
        self.assertEqual([e["id"] for e in self.new["entries"]], [e["id"] for e in self.old["entries"]])
        self.assertEqual(len(self.new["entries"]), 27)
        changed = [e["id"] for e in self.new["entries"] if e["change"] == "changed"]
        self.assertEqual(changed, ["H125-sign-delta"])
        for entry in self.new["entries"]:
            if entry["id"] in changed:
                self.assertIn("257.71", entry["prediction"]["text"])
                self.assertEqual(entry["rules"], old[entry["id"]]["rules"])
                self.assertEqual(entry["prediction"]["high"], old[entry["id"]]["prediction"]["high"])
            else:
                self.assertEqual(entry["change"], "unchanged")
                self.assertEqual(entry, old[entry["id"]])
        self.assertEqual(self.new["dependencies"], self.old["dependencies"])
        self.assertEqual(self.new["withdrawn"], [])

    def test_changes_and_seed_list(self):
        changes = self.new["changes"]
        self.assertEqual(sum(c["values_change"] for c in changes), 1)
        errors = [c for c in changes if c["reason"] == "error"]
        self.assertEqual(len(errors), 1)
        self.assertIn("H125-sign-delta", errors[0]["row"])
        self.assertTrue(all(c["reason"] == "model progress" for c in changes if c is not errors[0]))
        self.assertEqual(self.new["model_state"][-1]["input"], "seed list (6 numbers, 1 bit, 8 structural settings)")
        whats = [item["what"] for item in self.new["not_registered"]]
        for tag in ("H333", "H325", "H347", "H358", "H417", "H412", "H468", "H469"):
            self.assertTrue(any(tag in w or tag in item["rests_on"] for w, item in zip(whats, self.new["not_registered"])), tag)

    def test_correction_recorded(self):
        item = next(c for c in pr.load_corrections() if c["id"] == "C-v5r26-quadrant")
        self.assertEqual((item["frozen_version"], item["entered_in"], item["reason"]), ("v5.10.0", "v5.11.0", "error"))
        self.assertEqual(item["entries"], ["H125-sign-delta"])

    def test_qam_record_v5110(self):
        path = pr.DATA / "register_v5_11_0.qam"
        _, _, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        self.assertEqual(path.read_text(encoding="utf-8"), pr.qam_record(self.new)[0])

    def test_compare_against_v5110(self):
        ok = pr.compare_measurement(request("Full-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO"),
                                            version="v5.11.0"))
        self.assertEqual((ok["result"]["verdict"], ok["result"]["register"]["version"]), ("compatible", "v5.11.0"))


class RegisterV5120(unittest.TestCase):
    """Register v5-r43 (v5.12.0): all 27 rows and every dependency row of v5.11.0 unchanged; no correction."""

    def setUp(self):
        self.old = pr.load_register("v5.11.0")
        self.new = pr.load_register("v5.12.0")

    def test_frozen_and_successor(self):
        self.assertEqual(pr.FROZEN["v5.12.0"], FROZEN_V5120)
        self.assertEqual(pr.check_frozen(self.new), FROZEN_V5120)
        self.assertEqual(pr.check_frozen(self.old), FROZEN_V5110)
        self.assertIn("v5.12.0", pr.REGISTERS)
        self.assertEqual((self.new["round"], self.new["published"]), ("v5-r43", "2026-12-07"))
        self.assertEqual((self.new["predecessor"]["version"], self.new["predecessor"]["doi"]),
                         ("v5.11.0", self.old["doi"]))

    def test_all_rows_unchanged(self):
        old = {e["id"]: e for e in self.old["entries"]}
        self.assertEqual([e["id"] for e in self.new["entries"]], [e["id"] for e in self.old["entries"]])
        self.assertEqual(len(self.new["entries"]), 27)
        for entry in self.new["entries"]:
            self.assertEqual(entry["change"], "unchanged")
            self.assertEqual({k: v for k, v in entry.items() if k != "change"},
                             {k: v for k, v in old[entry["id"]].items() if k != "change"})
        self.assertEqual(self.new["dependencies"], self.old["dependencies"])
        self.assertEqual(self.new["withdrawn"], [])

    def test_changes_are_descriptions_only(self):
        changes = self.new["changes"]
        self.assertFalse(any(c["values_change"] for c in changes))
        self.assertTrue(all(c["reason"] == "model progress" for c in changes))
        self.assertEqual(self.new["model_state"][-1]["input"], "seed list (6 numbers, 1 bit, 8 structural settings)")
        text = " ".join(item["rests_on"] for item in self.new["not_registered"])
        for tag in ("H528", "H529", "H468", "H469"):
            self.assertIn(tag, text)

    def test_qam_record_v5120(self):
        path = pr.DATA / "register_v5_12_0.qam"
        _, _, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        self.assertEqual(path.read_text(encoding="utf-8"), pr.qam_record(self.new)[0])

    def test_compare_against_v5120(self):
        ok = pr.compare_measurement(request("Full-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO"),
                                            version="v5.12.0"))
        self.assertEqual((ok["result"]["verdict"], ok["result"]["register"]["version"]), ("compatible", "v5.12.0"))


class RegisterV5130(unittest.TestCase):
    """Register v5-r78 (v5.13.0): every row and every dependency row of v5.12.0 unchanged; no correction."""

    def setUp(self):
        self.old = pr.load_register("v5.12.0")
        self.new = pr.load_register("v5.13.0")

    def test_frozen_and_successor(self):
        self.assertEqual(pr.FROZEN["v5.13.0"], FROZEN_V5130)
        self.assertEqual(pr.check_frozen(self.new), FROZEN_V5130)
        self.assertEqual(pr.check_frozen(self.old), FROZEN_V5120)
        self.assertEqual((self.new["round"], self.new["published"]), ("v5-r78", "2026-12-11"))
        self.assertEqual((self.new["predecessor"]["version"], self.new["predecessor"]["doi"]),
                         ("v5.12.0", self.old["doi"]))

    def test_all_rows_unchanged(self):
        old = {e["id"]: e for e in self.old["entries"]}
        self.assertEqual([e["id"] for e in self.new["entries"]], [e["id"] for e in self.old["entries"]])
        self.assertEqual(len(self.new["entries"]), 27)
        for entry in self.new["entries"]:
            self.assertEqual(entry["change"], "unchanged")
            self.assertEqual({k: v for k, v in entry.items() if k != "change"},
                             {k: v for k, v in old[entry["id"]].items() if k != "change"})
        self.assertEqual(self.new["model_state"], self.old["model_state"])
        self.assertEqual(self.new["dependencies"], self.old["dependencies"])
        self.assertEqual(self.new["withdrawn"], [])

    def test_changes_are_descriptions_only(self):
        changes = self.new["changes"]
        self.assertFalse(any(c["values_change"] for c in changes))
        self.assertTrue(all(c["reason"] == "model progress" for c in changes))
        self.assertEqual(self.new["model_state"][-1]["input"], "seed list (6 numbers, 1 bit, 8 structural settings)")
        text = " ".join(item["rests_on"] for item in self.new["not_registered"])
        for tag in ("k811", "k813", "H528", "H529"):
            self.assertIn(tag, text)

    def test_qam_record_v5130(self):
        path = pr.DATA / "register_v5_13_0.qam"
        _, _, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        self.assertEqual(path.read_text(encoding="utf-8"), pr.qam_record(self.new)[0])

    def test_compare_against_v5130(self):
        ok = pr.compare_measurement(request("Full-s12", value("sin2_theta12", "0.3040", "0.003", source="JUNO"),
                                            version="v5.13.0"))
        self.assertEqual((ok["result"]["verdict"], ok["result"]["register"]["version"]), ("compatible", "v5.13.0"))


class RegisterV5140(unittest.TestCase):
    """Register v5-r113 (v5.14.0): 23 rows unchanged; the four full-model rows moved by the setting swap Z4."""

    FULL = {"Full-s12": "0.30288", "Full-s13": "0.02236", "Full-s23": "0.49410"}

    def setUp(self):
        self.old = pr.load_register("v5.13.0")
        self.new = pr.load_register("v5.14.0")

    def test_frozen_and_successor(self):
        self.assertEqual(pr.FROZEN["v5.14.0"], FROZEN_V5140)
        self.assertEqual(pr.check_frozen(self.new), FROZEN_V5140)
        self.assertEqual(pr.check_frozen(self.old), FROZEN_V5130)
        self.assertEqual(pr.LATEST, "v5.14.0")
        self.assertEqual(list(pr.REGISTERS)[-1], pr.LATEST)
        self.assertEqual(self.new["round"], "v5-r113")
        self.assertEqual((self.new["predecessor"]["version"], self.new["predecessor"]["doi"]),
                         ("v5.13.0", self.old["doi"]))

    def test_rows(self):
        old = {e["id"]: e for e in self.old["entries"]}
        self.assertEqual([e["id"] for e in self.new["entries"]], [e["id"] for e in self.old["entries"]])
        changed = [e["id"] for e in self.new["entries"] if e["change"] == "changed"]
        self.assertEqual(changed, ["Full-s12", "Full-s23", "Full-s13", "Full-delta"])
        for entry in self.new["entries"]:
            if entry["id"] in changed:
                self.assertEqual(entry["depends_on"], "full-model")
                self.assertEqual(entry["rules"], old[entry["id"]]["rules"])
                self.assertEqual(entry["refuted_if"], old[entry["id"]]["refuted_if"])
                continue
            self.assertEqual({k: v for k, v in entry.items() if k != "change"},
                             {k: v for k, v in old[entry["id"]].items() if k != "change"})
        values = {e["id"]: e["prediction"] for e in self.new["entries"]}
        for ident, number in self.FULL.items():
            self.assertEqual(values[ident]["value"], number)
        self.assertEqual(values["Full-delta"]["values"], {"plus": "102.0", "with_H125": "258.0"})

    def test_dependencies_and_reasons(self):
        for name, row in self.new["dependencies"].items():
            if name != "full-model":
                self.assertEqual(row, self.old["dependencies"][name])
        self.assertNotIn("share 2/3 (H261)", self.new["dependencies"]["full-model"]["set"])
        moved = [c for c in self.new["changes"] if c["values_change"]]
        self.assertEqual(len(moved), 1)
        self.assertIn("not blind", moved[0]["reason_text"])
        self.assertEqual(moved[0]["reason"], "author decision")
        self.assertIn("author decision", self.new["rule"])
        self.assertEqual(self.new["model_state"], self.old["model_state"])
        self.assertEqual(self.new["withdrawn"], [])

    def test_qam_record_v5140(self):
        path = pr.DATA / "register_v5_14_0.qam"
        _, _, _, errors = verify(str(path))
        self.assertEqual(errors, [])
        self.assertEqual(path.read_text(encoding="utf-8"), pr.qam_record(self.new)[0])

    def test_old_register_still_the_test_of_v5130(self):
        old = pr.compare_measurement(request("Full-s13", value("sin2_theta13", "0.02180", "0.0005"), version="v5.13.0"))
        new = pr.compare_measurement(request("Full-s13", value("sin2_theta13", "0.02236", "0.0005"), version="v5.14.0"))
        self.assertEqual(old["result"]["register"]["version"], "v5.13.0")
        self.assertEqual(new["result"]["register"]["version"], "v5.14.0")
        self.assertEqual((old["result"]["verdict"], new["result"]["verdict"]), ("compatible", "compatible"))


class Comparison(unittest.TestCase):
    def run_recipe(self, entry, measurement):
        return pr.compare_measurement(request(entry, measurement))

    def test_z_criterion_with_tension(self):
        ok = self.run_recipe("H15-mW", value("m_W", "80.3640", "0.0050"))
        self.assertEqual((ok["result"]["verdict"], ok["obligations"]), ("compatible", []))
        tension = self.run_recipe("H15-mW", value("m_W", "80.3735", "0.0050"))
        self.assertEqual(tension["result"]["verdict"], "tension")
        refuted = self.run_recipe("H15-mW", value("m_W", "80.3800", "0.0050"))
        self.assertEqual(refuted["result"]["verdict"], "refuted")
        self.assertEqual(refuted["result"]["decisions"][0]["z"], 3.481)

    def test_exact_threshold_respects_strictness(self):
        # |z| = 3 exactly: H9 refutes (>=), H176-s23 does not (>).
        # sqrt(0.00024^2 + 0.00018^2) = 0.0003, so 0.30952 sits at z = 3 exactly.
        h9 = self.run_recipe("H9-s12", value("sin2_theta12", "0.30952", "0.00024", source="JUNO"))
        self.assertEqual((h9["result"]["verdict"], h9["result"]["decisions"][0]["z"]), ("refuted", 3.0))
        edge = self.run_recipe("H176-s23", value("sin2_theta23", "0.5254", "0.01"))
        self.assertEqual(edge["result"]["verdict"], "compatible")
        h9_edge = self.run_recipe("H9-s12", value("sin2_theta12", "0.31262", "0.0004", source="JUNO"))
        self.assertEqual(h9_edge["result"]["decisions"][0]["z"], 9.119)

    def test_deciding_data_requirements_guard(self):
        wide = self.run_recipe("H9-s12", value("sin2_theta12", "0.307", "0.01", source="JUNO"))
        self.assertEqual(wide["result"]["verdict"], "undecided")
        self.assertIn("sigma exceeds", wide["obligations"][0])
        other = self.run_recipe("H9-s12", value("sin2_theta12", "0.307", "0.003", source="NuFIT"))
        self.assertIn("JUNO", other["obligations"][0])

    def test_candidates_and_known_releases(self):
        known = self.run_recipe("H100-R", value("R_dm2", "0.0302", "0.0004", source="NuFIT", version="6.1",
                                                day="2027-03-01"))
        self.assertFalse(known["result"]["counts_as_test"])
        self.assertTrue(any("Not blind" in item for item in known["obligations"]))
        new = self.run_recipe("H100-R", value("R_dm2", "0.0300", "0.0002", source="NuFIT", version="6.2",
                                              day="2027-03-01"))
        detail = new["result"]["decisions"][0]["candidates"]
        self.assertEqual(detail["A"]["verdict"], "refuted")
        self.assertEqual(detail["B"]["verdict"], "compatible")
        self.assertEqual(new["result"]["verdict"], "partly refuted")
        self.assertEqual(new["result"]["blindness"]["findings"][0]["same_version"], False)
        late = self.run_recipe("H100-R", value("R_dm2", "0.0300", "0.0002", source="NuFIT", version="7.0",
                                               day="2028-02-01"))
        self.assertTrue(any("void" in item for item in late["obligations"]))

    def test_measurement_before_fixing_is_not_a_test(self):
        early = self.run_recipe("H227-sum-mnu", {"type": "upper_limit", "quantity": "sum_mnu", "source": "DESI",
                                                 "label": "sum_mnu", "version": "DR2", "date": "2026-03-19",
                                                 "limit": "64", "cl": "0.95"})
        self.assertFalse(early["result"]["counts_as_test"])
        self.assertEqual(len(early["obligations"]), 2)

    def test_limits_detections_intervals_categories(self):
        limit = {"type": "upper_limit", "quantity": "sum_mnu", "source": "DESI", "label": "sum_mnu",
                 "version": "DR3", "date": "2027-04-01", "limit": "55", "cl": "0.95"}
        self.assertEqual(self.run_recipe("H227-sum-mnu", limit)["result"]["verdict"], "refuted")
        signal = {"type": "detection", "quantity": "m_betabeta", "source": "LEGEND", "label": "m_betabeta",
                  "version": "1", "date": "2030-01-01", "value": "15", "sigma": "4"}
        self.assertEqual(self.run_recipe("H227-m-betabeta", signal)["result"]["verdict"], "refuted")
        interval = {"type": "interval", "quantity": "sin2_theta23", "source": "DUNE", "label": "s23",
                    "version": "1", "date": "2031-01-01", "low": "0.51", "high": "0.56", "sigma_level": "2"}
        self.assertEqual(self.run_recipe("H46-s23", interval)["result"]["verdict"], "refuted")
        self.assertEqual(self.run_recipe("H42-s23", interval)["result"]["verdict"], "compatible")
        one_sigma = dict(interval, sigma_level="1")
        self.assertEqual(self.run_recipe("H46-s23", one_sigma)["result"]["verdict"], "undecided")
        ordering = {"type": "category", "quantity": "mass_ordering", "source": "JUNO", "label": "ordering",
                    "version": "1", "date": "2030-01-01", "value": "inverted", "sigma_level": "3"}
        self.assertEqual(self.run_recipe("H227-ordering", ordering)["result"]["verdict"], "refuted")
        sign = {"type": "interval", "quantity": "sin_delta", "source": "DUNE", "label": "sin_delta",
                "version": "1", "date": "2034-01-01", "low": "0.1", "high": "0.9", "sigma_level": "3"}
        self.assertEqual(self.run_recipe("H125-sign-delta", sign)["result"]["verdict"], "refuted")
        echo = {"type": "exclusion", "quantity": "horizon_lines", "source": "LVK", "label": "GW-event",
                "version": "O5", "date": "2028-01-01", "bayes_factor": "1/20"}
        self.assertEqual(self.run_recipe("H105-area-steps", echo)["result"]["verdict"], "refuted")

    def test_manual_and_missing_criteria_stay_guards(self):
        fork = self.run_recipe("H206-H208-s12", value("sin2_theta12", "0.3036", "0.003", source="JUNO"))
        self.assertEqual(fork["result"]["verdict"], "undecided")
        self.assertIn("not machine-checkable", fork["obligations"][0])
        self.assertEqual(fork["result"]["corrections_for_next_version"][0]["id"], "C-H246-theta12-fork")
        koide = self.run_recipe("H227-mtau-koide", value("m_tau", "1776.93", "0.09"))
        self.assertIn("no refutation criterion", koide["obligations"][0])

    def test_band_criterion(self):
        inside = self.run_recipe("H176-s12", value("sin2_theta12", "0.3020", "0.003"))
        self.assertEqual(inside["result"]["decisions"][0]["distance_outside_band"], "0")
        outside = self.run_recipe("H176-s12", value("sin2_theta12", "0.3160", "0.003"))
        self.assertEqual(outside["result"]["verdict"], "refuted")

    def test_rejects(self):
        good = request("H15-mW", value("m_W", "80.36", "0.01"))
        for broken in (
            dict(good, entry_hash="0" * 64),
            dict(good, entry="H999"),
            dict(good, version="v5.5.0"),
            dict(good, measurement=dict(good["measurement"], quantity="m_Z")),
            dict(good, measurement=dict(good["measurement"], sigma="0")),
            dict(good, measurement=dict(good["measurement"], value="80;36")),
            {k: v for k, v in good.items() if k != "measurement"},
        ):
            with self.assertRaises(ValueError):
                pr.compare_measurement(broken)


class ThroughMMA(unittest.TestCase):
    def test_receipt_links_the_qam_claim(self):
        context = json.loads(CONTEXT.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            db = readout_db.connect(Path(tmp) / "qam.sqlite3")
            readout_db.rebuild_index(db, [pr.DATA])
            mml = {"id": "mw", "instruction": "READOUT", "guards": [],
                   "arguments": request("H15-mW", value("m_W", "80.3640", "0.0050"))}
            receipt = readout_db.execute_mml(db, context, mml)
            self.assertEqual(receipt["mma_status"], "continue", receipt["obligations"])
            trace = receipt["premise_trace"]
            self.assertEqual(trace["missing"], [])
            self.assertEqual({c["key"] for c in trace["claims"]}, {"m_Z", "set_H15", "pred_H15_mW"})
            self.assertEqual(receipt["set_premises"][0], "relation cot(theta_W)=gamma_L")
            self.assertEqual(len(receipt["recipe_hash"]), 128)
            guarded = readout_db.execute_mml(db, context, dict(mml, arguments=request(
                "H206-H208-s12", value("sin2_theta12", "0.3036", "0.003"))))
            self.assertEqual(guarded["mma_status"], "guard")
            rejected = readout_db.execute_mml(db, context, dict(mml, arguments=dict(
                mml["arguments"], entry_hash="f" * 64)))
            self.assertEqual(rejected["mma_status"], "reject")
            db.close()


if __name__ == "__main__":
    unittest.main()
