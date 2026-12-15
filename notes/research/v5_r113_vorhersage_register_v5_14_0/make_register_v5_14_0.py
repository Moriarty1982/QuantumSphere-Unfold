"""Build data/register_v5_14_0.json from register_v5_13_0.json (v5-r113).

Every row and every dependency row of v5.13.0 is copied; only the four rows of the full
mixing model and the dependency row full-model change through the setting swap Z4
(lambda = 1/sqrt2 instead of 2/3; author's decision of 11 Dec 2026, v5-r83.3, k843).
Run from the repository root: python notes/research/v5_r113_vorhersage_register_v5_14_0/make_register_v5_14_0.py
"""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "qam" / "recipes" / "data"
old = json.loads((DATA / "register_v5_13_0.json").read_text(encoding="utf-8"))
new = copy.deepcopy(old)

new["version"] = "v5.14.0"
new["doi"] = "to be reserved"
new["round"] = "v5-r113"
new["published"] = "2026-12-15"
new["package_source_commit"] = "to be set at release (tag v5.14.0)"
new["companion_records"] = {"physics_article_1.10.0": "to be reserved", "german_preprint_0.13.0": "to be reserved",
                            "qam_paper_1.7.0": "to be reserved"}
new["source"] = ("sources/research/parts/v5-research-layers.tex, section v5-r113 (v5-r113.2-v5-r113.4); 23 prediction rows "
                 "and every dependency row except full-model copied unchanged from the register v5.13.0 (v5-r78, "
                 "data/register_v5_13_0.json); the four rows of the full mixing model and the row full-model follow the "
                 "setting swap Z4 (v5-r83.3, k843, notes/research/z4_setzungstausch_2026_12_11/); compact table "
                 "notes/research/v5_r113_vorhersage_register_v5_14_0/register_v5_14_0.md; no other input restated after the "
                 "layers v5-r79 to v5-r112 (H545-H603 with explorations)")
new["rule"] = old["rule"].replace("v5-r78.1 (= v5-r43.1", "v5-r113.1 (= v5-r78.1 = v5-r43.1").replace(
    "with a stated reason (model progress or error)",
    "with a stated reason (model progress or error; from v5-r113 on also an author decision that exchanges a set input, "
    "marked as such and as not blind)")
new["predecessor"] = {"version": "v5.13.0", "round": "v5-r78", "doi": "10.5281/zenodo.25072237",
                      "status": "stays visible and fixed; the test for measurements published between 11 Dec 2026 and "
                                "the publication of v5.14.0 (r75.1(d)); its full-model values (lambda = 2/3) stay the test "
                                "of that version against every future measurement"}

NEW_VALUES = {
    "Full-s12": ("0.30288", "0.30288 (-0.11 sigma today, not a test: lambda = 1/sqrt2 chosen after looking at theta_13)", "0.30405"),
    "Full-s13": ("0.02236", "0.02236 (-0.21 sigma today, not a test: lambda = 1/sqrt2 chosen after looking at theta_13); "
                            "a prediction, no longer an input of the strand", "0.02180"),
    "Full-s23": ("0.49410", "0.49410 (+1.42 sigma today, not a test)", "0.49449"),
}
NOTE = ("value moved by the setting swap Z4 (strength lambda = 1/sqrt2 instead of 2/3; author's decision of 11 Dec 2026, "
        "v5-r83.3, k843); not derived, not blind; v5.13.0 value {old} stays the test of v5.13.0; criterion and fixing "
        "rule unchanged, the new value is fixed on {date}")
for entry in new["entries"]:
    ident = entry["id"]
    if ident in NEW_VALUES:
        value, text, oldv = NEW_VALUES[ident]
        entry["prediction"]["value"] = value
        entry["prediction"]["text"] = text
        entry["fixed"] = "2026-12-11"
        entry["fixed_text"] = ("setting swap Z4 (v5-r83.3, k843_out.txt), 11 Dec 2026; full model H261, H263; "
                               "criterion fixed in r80.3 on 29 Nov 2026")
        entry["change"] = "changed"
        entry["change_note"] = NOTE.format(old=oldv, date="11 Dec 2026 (k843)")
    elif ident == "Full-delta":
        entry["prediction"]["values"] = {"plus": "102.0", "with_H125": "258.0"}
        entry["prediction"]["text"] = ("|delta_CP|=102.0 deg (102.04 deg, k843), sign not fixed by the model; with H125 "
                                       "(setting S1) about 258.0 deg (257.96 deg); lambda = 1/sqrt2 (setting swap Z4)")
        entry["fixed"] = "2026-12-11"
        entry["fixed_text"] = ("setting swap Z4 (v5-r83.3, k843_out.txt), 11 Dec 2026; full model H261, H263, H265, "
                               "H268; criterion fixed in r80.3 on 29 Nov 2026")
        entry["change"] = "changed"
        entry["change_note"] = NOTE.format(old="101.5 deg / 258.5 deg", date="11 Dec 2026 (k843)")
    else:
        entry["change"] = "unchanged"

dep = new["dependencies"]["full-model"]
dep["derived"] = [("kappa=2 sqrt(3) sin(x/2) = 0.068545 with lambda=1/sqrt2 (k843); in v5.13.0 kappa=2 sqrt(2/3) x + O(x^3) "
                   "= 0.064625 (H261)") if item.startswith("kappa=") else item for item in dep["derived"]]
dep["derived"] = [item for item in dep["derived"] if item != "equal factor in offset and force readings"]
dep["set"] = [("strength lambda=1/sqrt2: Lie-normalised edge currents with the overlap, P = sum_k Delta o_k L_k "
               "(Z4 swapped, v5-r83.3, k843; replaces share 2/3, H261)") if item == "share 2/3 (H261)" else item
              for item in dep["set"]]
dep["post_hoc"] = [item.replace("|U_e1|^2=0.68078", "|U_e1|^2=0.68153") for item in dep["post_hoc"]]
dep["post_hoc"] = [("factor 2/3 known since H254; its replacement 1/sqrt2 chosen after looking at theta_13 "
                    "(H569 rule R2, v5-r83.3), not blind") if item == "factor 2/3 known since H254" else item
                   for item in dep["post_hoc"]]

new["changes"] = [
    {"row": "Full-s12, Full-s13, Full-s23, Full-delta (prediction rows of the full mixing model)",
     "in_v5_13_0": "sin^2 theta_12 0.30405, sin^2 theta_13 0.02180, sin^2 theta_23 0.49449, |delta_CP| 101.5 deg "
                   "(258.5 deg with H125); strength lambda = 2/3 (share 2/3, H261)",
     "in_v5_14_0": "sin^2 theta_12 0.30288, sin^2 theta_13 0.02236, sin^2 theta_23 0.49410, |delta_CP| 102.0 deg "
                   "(258.0 deg with H125); strength lambda = 1/sqrt2 (Lie-normalised currents with the overlap)",
     "reason": "author decision",
     "reason_text": ("setting swap Z4 by the author (11 Dec 2026, v5-r83.3, k843) after H569 showed that 2/3 follows from "
                     "no normalisation rule of the stock; the new setting is again a normalisation, not derived and not blind; it was "
                     "chosen after looking at theta_13 (-0.21 sigma instead of -1.22 sigma), so the new values are no test "
                     "against today's theta_13 and theta_12; not an error of the old rows and not a readjustment after a "
                     "new measurement; the v5.13.0 rows stay the test of v5.13.0; seed list unchanged"),
     "values_change": True,
     "source": "H569 (k839), v5-r83.2, v5-r83.3 (k843); v5-r113.4"},
    {"row": "dependency row full-model",
     "in_v5_13_0": "set: share 2/3 (H261); derived: kappa=2 sqrt(2/3) x + O(x^3)",
     "in_v5_14_0": "set: strength lambda=1/sqrt2, Lie-normalised currents with the overlap; derived: kappa=2 sqrt(3) sin(x/2)",
     "reason": "author decision", "reason_text": "the setting Z4 swapped (v5-r83.3); the number of seed entries is unchanged",
     "values_change": False, "source": "v5-r83.3; v5-r113.2"},
    {"row": "v5-r79 to v5-r112: wall chain, band, compensator, dictionaries, time reversal on the wall, the site and the T mode, "
            "sedenion comparison and Lean, corrections",
     "in_v5_13_0": "not encoded",
     "in_v5_14_0": "tests and explorations H545-H603 (wall chain residual assumptions, field equation, band and Weil-Deligne pair, "
                   "compensator redesign, core-word marks, core-axis dictionaries, HC measurement and time reversal on the wall, "
                   "states dictionary, closing number of the wall chain, sedenion subalgebras, Lean formalisation H591, the site "
                   "and its T mode H592-H603), corrections of H219, H194, H466 (v5-r112); no value, no row",
     "reason": "model progress",
     "reason_text": "no value moves except through Z4 (row above); the seed list stays 6 numbers, 1 bit, 8 settings; OP1-OP5 open",
     "values_change": False,
     "source": "H545-H603 (v5-r79 to v5-r112); v5-r113.4"},
]
# not_registered: keep, and record the old full-model reading
new["not_registered"] = list(old.get("not_registered", [])) + [
    {"what": "full mixing model with the share 2/3 (Z4 before the swap)",
     "value": "sin^2 theta_12 0.30405, sin^2 theta_13 0.02180, sin^2 theta_23 0.49449, |delta_CP| 101.5 deg",
     "status": "registered in v5.7.0 to v5.13.0 and frozen there; not a row of v5.14.0; a future measurement in its favour "
               "counts for those versions (v5-r83.3)"}]
new.pop("withdrawn", None)
new["withdrawn"] = []

out = DATA / "register_v5_14_0.json"
out.write_text(json.dumps(new, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("written", out)
