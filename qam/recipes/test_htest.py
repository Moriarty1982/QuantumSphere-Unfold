"""Tests for the MMA recipe htest.check and the tool qam.tools.htest_record.

Run from the repository root:
    python -m unittest qam.recipes.test_htest
"""

import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from qam import recipes  # noqa: E402
from qam.recipes import htest  # noqa: E402
from qam.tools import htest_record, qamhash  # noqa: E402

PROBE = json.loads((REPO / "qam/boot/probes_v1.json").read_text(encoding="utf-8"))["htest.check"]
FOLDER = REPO / "notes/research/grund_d2_zaehlflaeche_h618"


def run(**change):
    arguments = dict(copy.deepcopy(PROBE), recipe="htest.check")
    arguments.update(change)
    return htest.evaluate(arguments)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class Recipe(unittest.TestCase):
    def test_registered(self):
        self.assertIs(recipes.registry()["htest.check"][1], htest.evaluate)

    def test_probe_continues(self):
        out = run()
        self.assertEqual(out["obligations"], [])
        self.assertEqual(out["set_premises"], [])
        self.assertEqual(out["result"]["verdict"]["class"], "nur umbenannt")
        self.assertEqual(out["result"]["cross_check"], "values compared")
        self.assertTrue(all(c["agree"] for c in out["result"]["comparisons"]))
        json.dumps(out, allow_nan=False)

    def test_changed_hash_guards(self):
        files = copy.deepcopy(PROBE["files"])
        files[0]["sha256"] = "0" * 64
        self.assertTrue(any("changed" in o for o in run(files=files)["obligations"]))

    def test_disagreement_guards(self):
        compare = copy.deepcopy(PROBE["compare"])
        compare[0]["cross"]["pattern"] = r"\{4, ([0-9.]+)\}"
        self.assertTrue(any("differ" in o for o in run(compare=compare)["obligations"]))

    def test_missing_cross_check_guards(self):
        files = [f for f in PROBE["files"] if not f["role"].startswith("gegenprobe")]
        out = run(files=files, compare=[])
        self.assertTrue(any("no cross-check" in o for o in out["obligations"]))
        self.assertEqual(run(files=files, compare=[], no_cross_check="exact identity, one tool")["obligations"], [])

    def test_blindness_required_by_default(self):
        self.assertTrue(any("blindness header" in o for o in run(require_blindness=True)["obligations"]))

    def test_bad_requests_reject(self):
        for change in ({"test": "x"}, {"files": []},
                       {"files": [dict(PROBE["files"][0], path="../outside.md")]},
                       {"files": [dict(PROBE["files"][0], role="other")]},
                       {"compare": [dict(PROBE["compare"][0], main={"path": "nowhere.txt", "pattern": "(1)"})]}):
            with self.assertRaises(ValueError):
                run(**change)

    def test_crlf_checkout_compares_like_lf(self):
        # A Windows checkout turns LF into CRLF.  The hashes already read CRLF as LF; a pattern that ends with $
        # must find its number there as well (H638: five pairs were not found on windows-latest).
        main, cross = "wert = 3\nbruch = 4/3\n", "During evaluation of In[1]:= wert = 3\n"
        compare = [{"name": "wert", "main": {"pattern": r"^wert = ([0-9]+)$"},
                    "cross": {"pattern": r"^During evaluation of In\[1\]:= wert = ([0-9]+)$"}, "rel": "1e-12"}]
        build = REPO / "build"
        build.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=build) as tmp:
            files = copy.deepcopy(PROBE["files"])
            for name, role, text, side in (("k9001_out.txt", "output", main, "main"),
                                           ("k9001b_out.txt", "gegenprobe_output", cross, "cross")):
                path = Path(tmp) / name
                path.write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
                declared = path.relative_to(REPO).as_posix()
                files.append({"path": declared, "role": role, "sha256": sha(text)})
                compare[0][side]["path"] = declared
            out = run(files=files, compare=compare)
        self.assertEqual(out["obligations"], [])
        self.assertTrue(out["result"]["comparisons"][0]["agree"])

    def test_front_matter_and_verdict(self):
        note = "---\ntest: H9001\nblind: partial\nnot_blind: [anchor seen]\n---\n# x\n**Urteil: trägt teilweise.**\n"
        self.assertEqual(htest.front_matter(note), {"test": "H9001", "blind": "partial", "not_blind": ["anchor seen"]})
        self.assertEqual(htest.verdict(note)["class"], "trägt teilweise")
        build = REPO / "build"
        build.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=build) as tmp:
            path = Path(tmp) / "Ergebnis_H9001.md"
            path.write_text(note, encoding="utf-8")
            files = [dict(f) for f in PROBE["files"] if f["role"] != "ergebnis"]
            files.append({"path": path.relative_to(REPO).as_posix(), "role": "ergebnis", "sha256": sha(note)})
            out = run(test="H9001", files=files, require_blindness=True)
        self.assertEqual(out["obligations"], [])
        self.assertEqual(out["result"]["blindness"]["not_blind"], ["anchor seen"])


class Tool(unittest.TestCase):
    def test_roles(self):
        names = {"Vorab_H1.md": "vorab", "Ergebnis_H1.md": "ergebnis", "README.md": None, "k1_test.py": "script",
                 "k1_out.txt": "output", "k1b_gegenprobe.wl": "gegenprobe", "k1b_out.txt": "gegenprobe_output",
                 "k1b_gegenprobe.py": "gegenprobe", "k1c_nachtrag.py": "nachtrag", "k1c_out.txt": "nachtrag",
                 "bild.png": None}
        for name, role in names.items():
            self.assertEqual(htest_record.role_of(Path(name)), role, name)

    def test_verdict_places(self):
        read = lambda text: (htest.verdict(text) or {}).get("class", "no line")
        self.assertEqual(read("# H1\n\n## Urteil\n**Trägt teilweise nach Wortlaut**, in der Sache nur umbenannt.\n"), "trägt teilweise")
        self.assertEqual(read("# H1\nVorab: x (Commit 1). Urteil nach Vorab: trägt (T1 erfüllt).\n"), "trägt")
        self.assertEqual(read("# H1\n\n## Ergebnis: bestätigt\nText.\n"), "bestätigt")
        self.assertEqual(read("# H1\n## Urteil: trägt nicht (Schub bleibt gesetzt)\n"), "trägt nicht")
        self.assertIsNone(read("# H1\n| Teil | Befund | Urteil |\n|---|---|---|\n| a | x | widerlegt |\nKein Urteil hier.\n"))
        self.assertIsNone(read("# H1\nTeil C ist Erkundung und geht nicht ins Urteil ein.\n"))
        self.assertIsNone(read("# H1\n## Urteil nach Kriterium\n- Auch der blinde Teil trägt etwas bei.\n"))
        self.assertEqual(read("# Ergebnis H1: bestätigt ist nichts\nText ohne das Wort.\n"), "no line")

    def test_hashed_only_cross_check_guards(self):
        out = run(compare=[])
        self.assertEqual(out["result"]["cross_check"], "hashed only, no values compared")
        self.assertTrue(any("no values" in o for o in out["obligations"]))

    def test_wolfram_as_main_computation(self):
        roles = htest_record.settle({"k1_kugel.wl": "gegenprobe", "k1b_gegenprobe.py": "gegenprobe", "k1_out.txt": "output"})
        self.assertEqual(roles["k1_kugel.wl"], "script")
        self.assertEqual(roles["k1b_gegenprobe.py"], "gegenprobe")
        kept = htest_record.settle({"k1_test.py": "script", "k1_check.wl": "gegenprobe"})
        self.assertEqual(kept["k1_check.wl"], "gegenprobe")

    def test_backfill_plan(self):
        plans = {(htest_record.rel(folder), test): files
                 for (folder, test), files in htest_record.plan(REPO / "notes/research").items()}
        shared = plans[("notes/research/v4_10_0_r34_r47/llm", "H22")]
        self.assertEqual(sorted(Path(f["path"]).name for f in shared if f["role"] in ("script", "output")),
                         ["k78_out.txt", "k78_test_h22.py"])
        self.assertIn(("notes/research/schliesszahl_intervall_h584_h585", "H585"), plans)
        own = plans[("notes/research/predictions", "H125")]
        self.assertTrue(any("h125_relatives_cp" in f["path"] and f["role"] == "script" for f in own))
        whole = plans[("notes/research/marken_kopien_h576", "H576")]
        self.assertTrue(all(f["path"].startswith("notes/research/marken_kopien_h576/") for f in whole))

    def test_backfilled_records_keep_open_points(self):
        stored = json.loads((REPO / "notes/research/kompensator_neu_h570/qam/H570_quittung.json").read_text(encoding="utf-8"))
        self.assertEqual(stored["mma_status"], "guard")
        self.assertTrue(any("blindness header" in o for o in stored["obligations"]))
        self.assertTrue(any("no values" in o for o in stored["obligations"]))
        self.assertEqual(stored["result"]["verdict"]["class"], "trägt teilweise")

    def test_stored_example_verifies(self):
        self.assertEqual(htest_record.main(["verify", str(FOLDER)]), 0)
        _, claims, _, errors = qamhash.verify(str(FOLDER / "qam" / "H618.qam"))
        self.assertEqual(errors, [])
        self.assertEqual(claims[-1]["prem"][-1], "h618_cross_check")

    def test_receipt_through_mma(self):
        request = json.loads((FOLDER / "qam" / "H618_mml.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            receipt = htest_record.run_mma(request, Path(tmp) / "db.sqlite3")
        self.assertEqual(receipt["mma_status"], "continue", receipt.get("obligations"))
        self.assertIn("recipe_hash", receipt)
        stored = json.loads((FOLDER / "qam" / "H618_quittung.json").read_text(encoding="utf-8"))
        self.assertEqual(receipt["result"], stored["result"])


if __name__ == "__main__":
    unittest.main()
