import copy
import unittest

from qam.boot import secure_boot as sb


class SecureBoot(unittest.TestCase):
    def test_boot_passes_and_report_is_in_sync(self):
        kernel = sb.load_kernel()
        result = sb.boot(kernel)
        self.assertTrue(result["passed"], result["rejections"])
        self.assertEqual(result["kernel_hash"], sb.KERNEL_HASH)
        self.assertEqual(sb.REPORT_FILE.read_text(encoding="utf-8"), sb.report_markdown(result, kernel))
        statements = {item["statement"]: item for item in result["statements"]}
        self.assertEqual(statements["recipe hs.tower-break"]["kernel"],
                         ["dirac-principle", "field-value-in-level", "twist-every-wall"])
        self.assertIn("N-hat-real", statements["recipe z6.branch-reflection"]["kernel"])
        self.assertIn("r67.P", statements["register v5.6.0 H96-Omega-m"]["kernel"])
        self.assertEqual(statements["store postulate-frame-equality-r63-7"]["kernel"], ["J"])

    def test_edited_kernel_breaks_the_seal(self):
        kernel = copy.deepcopy(sb.load_kernel())
        kernel["set"][0]["statement"] += " (edited)"
        result = sb.boot(kernel)
        self.assertFalse(result["passed"])
        self.assertEqual(result["rejections"][0]["where"], "kernel")

    def test_premise_outside_the_kernel_is_rejected(self):
        kernel = copy.deepcopy(sb.load_kernel())
        kernel["set"] = [e for e in kernel["set"] if e["id"] != "dirac-principle"]
        result = sb.boot(kernel)
        reasons = [r["reason"] for r in result["rejections"] if r["where"].startswith("recipe hs.")]
        self.assertTrue(any("Dirac principle" in reason for reason in reasons))

    def test_measured_input_outside_the_kernel_is_rejected(self):
        kernel = copy.deepcopy(sb.load_kernel())
        del kernel["measured"]["phi"]
        result = sb.boot(kernel)
        self.assertTrue(any("phi" in r["reason"] for r in result["rejections"]))

    def test_resolution_is_explicit(self):
        kernel = sb.load_kernel()
        self.assertEqual(sb.resolve(kernel, "the two identifications of H9 and H96"),
                         ["H9-reading", "H96-identification"])
        self.assertEqual(sb.resolve(kernel, "relation"), ["H102-relation"])
        self.assertEqual(sb.resolve(kernel, "an unregistered assumption"), [])


if __name__ == "__main__":
    unittest.main()
