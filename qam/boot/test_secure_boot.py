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

    def test_old_kernels_stay_sealed_and_boot(self):
        for version in ("kernel-v1", "kernel-v2"):
            kernel = sb.load_kernel(sb.KERNEL_FILES[version])
            result = sb.boot(kernel)
            self.assertTrue(result["passed"], result["rejections"])
            self.assertEqual(result["kernel_hash"], sb.SEALS[version])
            self.assertEqual(sb.REPORT_FILES[version].read_text(encoding="utf-8"),
                             sb.report_markdown(result, kernel))
            self.assertFalse(any(item["kind"] == "figure" for item in result["statements"]))

    def test_figures_rest_on_the_kernel(self):
        result = sb.boot()
        figures = {item["statement"]: item["kernel"] for item in result["statements"] if item["kind"] == "figure"}
        from qam.tools import plot_figures
        self.assertEqual(set(figures), {f"figure {name}" for name in plot_figures.FIGURES})
        self.assertEqual(figures["figure frames_gesamt"], ["frames-doublet-F", "r67.P"])
        self.assertIn("bands-S4-coupling-free", figures["figure baender_verformung"])
        kernel = copy.deepcopy(sb.load_kernel())
        kernel["set"] = [e for e in kernel["set"] if e["id"] != "frames-doublet-F"]
        result = sb.boot(kernel)
        self.assertTrue(any(r["where"] == "figure frames_A_kugel" and "Convention F" in r["reason"]
                            for r in result["rejections"]))

    def test_kernel_v2_adds_the_bilanz_settings(self):
        old = {e["id"] for e in sb.load_kernel(sb.KERNEL_FILES["kernel-v1"])["set"]}
        new = {e["id"]: e for e in sb.load_kernel(sb.KERNEL_FILES["kernel-v2"])["set"]}
        self.assertEqual(set(new) - old, {"z3-charged-perturbation", "kernel-start-F0", "brannen-normalization",
                                          "copy-index-labeling", "dual-kernel-phase", "anchor-hub-or-tree",
                                          "theta13-fixed-by-phi"})
        self.assertFalse(any(entry.get("post_hoc") for entry in new.values()))
        self.assertIn("left multiplication", new["dirac-principle"]["statement"])
        for kid in ("branch-sign-author", "H176-fit", "extra-term-Sd"):
            self.assertEqual(new[kid]["only_for"], ["register v5.6.0"])
        kernel = sb.load_kernel()
        self.assertEqual(sb.resolve(kernel, "theta_13 stays at the H207 value"), ["theta13-fixed-by-phi"])
        self.assertEqual(sb.resolve(kernel, "strength rule kappa = tan x / cos a"), [])
        self.assertEqual(sb.resolve(kernel, "theta_12 correction only from G_anti"), ["z3-charged-perturbation"])

    def test_overtaken_entry_is_rejected_outside_its_register(self):
        state = sb.Boot(sb.load_kernel())
        state.rests_on("register v5.7.0 H227-masses", "prediction", ["branch sign (author)"])
        state.rests_on("register v5.6.0 H227-masses", "prediction", ["branch sign (author)"])
        self.assertEqual([r["where"] for r in state.rejections], ["register v5.7.0 H227-masses"])

    def test_changed_old_kernel_fails_the_boot(self):
        original = sb.SEALS["kernel-v1"]
        try:
            sb.SEALS["kernel-v1"] = "0" * 64
            result = sb.boot()
        finally:
            sb.SEALS["kernel-v1"] = original
        self.assertTrue(any("kernel-v1" in r["reason"] for r in result["rejections"]))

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
