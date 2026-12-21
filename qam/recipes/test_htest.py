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
