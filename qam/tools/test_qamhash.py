"""Tests of the QAM hash chain: SHA-512 records, legacy MD5 records and the migration between them."""
import shutil
import tempfile
import unittest
from pathlib import Path

from qam.tools import qamhash

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class HashAlgorithmTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def copy(self, name):
        target = self.tmp / name
        shutil.copyfile(EXAMPLES / name, target)
        source = qamhash.parse(str(target))[0].get("source")
        if source and (EXAMPLES / source).exists():
            # a Windows checkout may turn LF into CRLF; the record hashes the LF file
            (self.tmp / source).write_bytes((EXAMPLES / source).read_bytes().replace(b"\r\n", b"\n"))
        return target

    def test_legacy_md5_record_still_verifies(self):
        header, claims, record, errors = qamhash.verify(str(self.copy("thesis.qam")))
        self.assertEqual(errors, [])
        self.assertNotIn("hash", header)
        self.assertTrue(all(len(c["hash"]) == 32 for c in claims))
        self.assertEqual(len(record), 32)

    def test_migrate_keeps_checked_legacy_hashes(self):
        path = self.copy("thesis.qam")
        _, claims, old_record, _ = qamhash.verify(str(path))
        old = {c["key"]: c["hash"] for c in claims}
        new_record, kept = qamhash.migrate(str(path))
        self.assertEqual(kept, old_record)
        header, claims, record, errors = qamhash.verify(str(path))
        self.assertEqual(errors, [])
        self.assertEqual(header["hash"], "sha512")
        self.assertEqual(record, new_record)
        self.assertTrue(all(len(c["hash"]) == 128 for c in claims))
        legacy = {key: h for _, alg, key, h in header["legacy"] if alg == "md5"}
        self.assertEqual(legacy.pop(None), old_record)
        self.assertEqual(legacy, old)
        with self.assertRaises(ValueError):
            qamhash.migrate(str(path))  # already SHA-512

    def test_tampered_legacy_line_is_rejected(self):
        path = self.copy("thesis.qam")
        _, old_record = qamhash.migrate(str(path))
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace(f"legacy-record md5 {old_record}", "legacy-record md5 " + "0" * 32), encoding="utf-8")
        self.assertTrue(qamhash.verify(str(path))[3])

    def test_tampered_statement_breaks_both_chains(self):
        path = self.copy("thesis.qam")
        qamhash.migrate(str(path))
        text = path.read_text(encoding="utf-8")
        claims = qamhash.parse(str(path))[1]
        target = next(c for c in claims if c.get("statement"))
        changed = text.replace(target["statement"], target["statement"] + " (changed)", 1)
        self.assertNotEqual(changed, text)
        path.write_text(changed, encoding="utf-8")
        errors = qamhash.verify(str(path))[3]
        self.assertTrue(any("does not match its content" in e and "legacy" not in e for e in errors))
        self.assertTrue(any("legacy md5" in e for e in errors))

    def test_legacy_lines_in_a_legacy_record_are_rejected(self):
        path = self.copy("thesis.qam")
        text = path.read_text(encoding="utf-8")
        path.write_text("% legacy-record md5 " + "0" * 32 + "\n" + text, encoding="utf-8")
        self.assertTrue(qamhash.verify(str(path))[3])

    def test_unknown_algorithm(self):
        with self.assertRaises(ValueError):
            qamhash.digest("x", "sha1")
        self.assertEqual(len(qamhash.sha512("x")), 128)
        self.assertEqual(qamhash.md5(""), "D41D8CD98F00B204E9800998ECF8427E")


if __name__ == "__main__":
    unittest.main()
