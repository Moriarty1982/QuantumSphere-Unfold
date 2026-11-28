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
