"""Build data/register_v5_14_0.json from register_v5_13_0.json (v5-r113).

Every prediction row and every dependency row of v5.13.0 is copied unchanged. The setting swap Z4 announced in
v5-r83.3 (lambda = 1/sqrt2 instead of 2/3, author's decision of 11 Dec 2026, k843) is not applied: by the decision
of the author of 15 Dec 2026 the strength stays lambda = 2/3, since there is no compelling reason for the swap
(H569: neither value follows from a normalisation rule of the stock; 1/sqrt2 would be chosen after looking at theta_13).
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
new["source"] = ("sources/research/parts/v5-research-layers.tex, section v5-r113 (v5-r113.2-v5-r113.4); every prediction "
                 "row and every dependency row copied unchanged from the register v5.13.0 (v5-r78, "
                 "data/register_v5_13_0.json); the setting swap Z4 of v5-r83.3 is not applied (author's decision of "
                 "15 Dec 2026, strength lambda = 2/3 kept); compact table "
                 "notes/research/v5_r113_vorhersage_register_v5_14_0/register_v5_14_0.md; no input restated after the "
                 "layers v5-r79 to v5-r112 (H545-H603 with explorations)")
new["rule"] = old["rule"].replace("v5-r78.1 (= v5-r43.1", "v5-r113.1 (= v5-r78.1 = v5-r43.1")
new["predecessor"] = {"version": "v5.13.0", "round": "v5-r78", "doi": "10.5281/zenodo.25072237",
                      "status": "stays visible and fixed; the test for measurements published between 11 Dec 2026 and "
                                "the publication of v5.14.0 (r75.1(d))"}
for entry in new["entries"]:
    entry["change"] = "unchanged"

new["changes"] = [
    {"row": "v5-r79 to v5-r112: wall chain, band, compensator, dictionaries, time reversal on the wall, the site and the T mode, "
            "sedenion comparison and Lean, corrections",
     "in_v5_13_0": "not encoded",
     "in_v5_14_0": "tests and explorations H545-H603 (wall chain residual assumptions, field equation, band and Weil-Deligne pair, "
                   "compensator redesign, core-word marks, core-axis dictionaries, HC measurement and time reversal on the wall, "
                   "states dictionary, closing number of the wall chain, sedenion subalgebras, Lean formalisation H591, the site "
                   "and its T mode H592-H603), corrections of H219, H194, H466 (v5-r112); no value, no row",
     "reason": "model progress",
     "reason_text": "tests and explorations only; no row moves; OP1-OP5 open",
     "values_change": False,
     "source": "H545-H603 (v5-r79 to v5-r112); v5-r113.4"},
    {"row": "setting Z4 (strength lambda of the full mixing model)",
     "in_v5_13_0": "set: share 2/3 (H261)",
     "in_v5_14_0": ("unchanged: share 2/3; the swap to lambda = 1/sqrt2 announced in v5-r83.3 (k843) is not applied"),
     "reason": "author decision",
     "reason_text": ("the author kept 2/3 on 15 Dec 2026 because there is no compelling reason to swap: H569 showed that "
                     "neither 2/3 nor 1/sqrt2 follows from a normalisation rule of the stock, and 1/sqrt2 would have been "
                     "chosen after looking at theta_13 (not blind); the four full-model rows keep the values fixed before "
                     "that look; seed list unchanged"),
     "values_change": False,
     "source": "H569 (k839), v5-r83.2, v5-r83.3 (k843); v5-r113.4"},
    {"row": "seed list",
     "in_v5_13_0": "6 numbers, 1 bit (B4), 8 structural settings",
     "in_v5_14_0": "unchanged",
     "reason": "model progress", "reason_text": "no change", "values_change": False, "source": "v5-r113.4"},
    {"row": "all prediction rows, all dependency rows",
     "in_v5_13_0": "as printed",
     "in_v5_14_0": "unchanged",
     "reason": "model progress", "reason_text": "no change", "values_change": False, "source": "v5-r113.4"},
]
new["not_registered"] = list(old.get("not_registered", [])) + [
    {"what": "full mixing model with the strength lambda = 1/sqrt2 (setting swap Z4 of v5-r83.3, not applied)",
     "value": "sin^2 theta_12 0.30288, sin^2 theta_13 0.02236, sin^2 theta_23 0.49410, |delta_CP| 102.0 deg (258.0 deg with H125)",
     "status": "recorded, not registered; chosen after looking at theta_13, not blind; the author kept 2/3 (15 Dec 2026, v5-r113.4)",
     "rests_on": "k843 (v5-r83.3), H569 (k839)"}]
new["withdrawn"] = []

out = DATA / "register_v5_14_0.json"
out.write_text(json.dumps(new, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("written", out)
