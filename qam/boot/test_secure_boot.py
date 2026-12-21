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
        for version in ("kernel-v1", "kernel-v2", "kernel-v3"):
            kernel = sb.load_kernel(sb.KERNEL_FILES[version])
            result = sb.boot(kernel)
            self.assertTrue(result["passed"], result["rejections"])
            self.assertEqual(result["kernel_hash"], sb.SEALS[version])
            self.assertEqual(sb.REPORT_FILES[version].read_text(encoding="utf-8"),
                             sb.report_markdown(result, kernel))
            self.assertEqual(any(item["kind"] == "figure" for item in result["statements"]), version == "kernel-v3")
            self.assertFalse(any("v5.7.0" in item["statement"] for item in result["statements"]))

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
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v2"])
        self.assertEqual(sb.resolve(kernel, "theta_13 stays at the H207 value"), ["theta13-fixed-by-phi"])
        self.assertEqual(sb.resolve(kernel, "strength rule kappa = tan x / cos a"), [])
        self.assertEqual(sb.resolve(kernel, "theta_12 correction only from G_anti"), ["z3-charged-perturbation"])

    def test_kernel_v4_carries_the_theta12_strand_and_register_v570(self):
        v3 = {e["id"] for e in sb.load_kernel(sb.KERNEL_FILES["kernel-v3"])["set"]}
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v4"])
        self.assertEqual(kernel["version"], "kernel-v4")
        self.assertEqual(sb.kernel_hash(kernel), sb.SEALS["kernel-v4"])
        self.assertEqual(kernel["registers"], ["v5.6.0", "v5.7.0"])
        new = {e["id"]: e for e in kernel["set"]}
        self.assertEqual(set(new) - v3, {"K2-alone", "share-two-thirds", "copy-edge-dictionary", "copy-generation",
                                         "node-copy-rule", "N-hat-placement", "delta-e-positive", "sign-bit-open",
                                         "J-grading-OP2", "compression-OP2", "kernel-symmetric-sector"})
        self.assertTrue(new["sign-bit-open"]["post_hoc"])
        self.assertIn("H261", new["theta13-fixed-by-phi"]["overtaken"])

    def test_kernel_v5_carries_setting_SAhat_and_register_v570(self):
        v4 = {e["id"] for e in sb.load_kernel(sb.KERNEL_FILES["kernel-v4"])["set"]}
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v5"])
        self.assertEqual(kernel["version"], "kernel-v5")
        self.assertEqual(kernel["registers"], ["v5.6.0", "v5.7.0"])
        new = {e["id"]: e for e in kernel["set"]}
        self.assertEqual(set(new) - v4, {"sign-bit-SAhat"})
        self.assertEqual(v4 - set(new), {"sign-bit-open"})
        self.assertTrue(new["sign-bit-SAhat"]["post_hoc"])
        self.assertIn("H274", new["J-grading-OP2"]["source"])
        result = sb.boot(kernel)
        statements = {item["statement"]: item["kernel"] for item in result["statements"]}
        full = statements["register v5.7.0 Full-s13"]
        for kid in ("share-two-thirds", "copy-edge-dictionary", "copy-generation", "z3-charged-perturbation",
                    "sign-bit-SAhat"):
            self.assertIn(kid, full)
        self.assertEqual(statements["register v5.7.0 K2-min-s12"], ["K2-alone", "N-hat-real", "one-field-form"])
        self.assertNotIn("branch-sign-author", statements["register v5.7.0 H227-sum-mnu"])
        self.assertIn("branch-sign-author", statements["register v5.6.0 H227-sum-mnu"])
        state = sb.Boot(kernel)
        state.rests_on("register v5.7.0 Full-s13", "prediction", ["strength rule (iv)"])
        self.assertIn("theta13-fixed-by-phi is overtaken", state.rejections[0]["reason"])

    def test_register_v580_needs_no_new_setting(self):
        """r85 (v5.8.0): kernel v5 stays sealed and does not list it (kernel v6 does, see below)."""
        from qam.recipes import prediction_register as pr
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v5"])
        self.assertNotIn("v5.8.0", kernel["registers"])
        result = sb.boot(kernel)
        self.assertTrue(result["passed"], result["rejections"])
        self.assertFalse(any("v5.8.0" in item["statement"] for item in result["statements"]))
        self.assertIn("v5.8.0", pr.REGISTERS)
        self.assertEqual(pr.verify(), [])
        # Every set premise of v5.8.0 resolves to an entry kernel v5 already has.
        register = pr.load_register("v5.8.0")
        for entry in register["entries"]:
            for premise in register["dependencies"][entry["depends_on"]]["set"]:
                self.assertTrue(sb.resolve(kernel, premise), premise)

    def test_register_v590_needs_no_new_setting(self):
        """v5-r05 (v5.9.0) is verified by hash and QAM record; its dependency rows equal those of v5.8.0."""
        from qam.recipes import prediction_register as pr
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v5"])
        self.assertNotIn("v5.9.0", kernel["registers"])
        result = sb.boot(kernel)
        self.assertTrue(result["passed"], result["rejections"])
        self.assertIn("v5.9.0", pr.REGISTERS)
        register = pr.load_register("v5.9.0")
        self.assertEqual(register["dependencies"], pr.load_register("v5.8.0")["dependencies"])
        for entry in register["entries"]:
            for premise in register["dependencies"][entry["depends_on"]]["set"]:
                self.assertTrue(sb.resolve(kernel, premise), premise)

    def test_register_v5100_needs_no_new_setting(self):
        """v5-r18 (v5.10.0) is verified by hash and QAM record; its dependency rows equal those of v5.9.0."""
        from qam.recipes import prediction_register as pr
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v5"])
        self.assertNotIn("v5.10.0", kernel["registers"])
        result = sb.boot(kernel)
        self.assertTrue(result["passed"], result["rejections"])
        self.assertIn("v5.10.0", pr.REGISTERS)
        register = pr.load_register("v5.10.0")
        self.assertEqual(register["dependencies"], pr.load_register("v5.9.0")["dependencies"])
        for entry in register["entries"]:
            for premise in register["dependencies"][entry["depends_on"]]["set"]:
                self.assertTrue(sb.resolve(kernel, premise), premise)

    def test_register_v5110_needs_no_new_setting(self):
        """v5-r28 (v5.11.0) is verified by hash and QAM record; its dependency rows equal those of v5.10.0."""
        from qam.recipes import prediction_register as pr
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v5"])
        self.assertNotIn("v5.11.0", kernel["registers"])
        result = sb.boot(kernel)
        self.assertTrue(result["passed"], result["rejections"])
        self.assertIn("v5.11.0", pr.REGISTERS)
        register = pr.load_register("v5.11.0")
        self.assertEqual(register["dependencies"], pr.load_register("v5.10.0")["dependencies"])
        for entry in register["entries"]:
            for premise in register["dependencies"][entry["depends_on"]]["set"]:
                self.assertTrue(sb.resolve(kernel, premise), premise)

    def test_register_v5120_needs_no_new_setting(self):
        """v5-r43 (v5.12.0) is verified by hash and QAM record; its dependency rows equal those of v5.11.0."""
        from qam.recipes import prediction_register as pr
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v5"])
        self.assertNotIn("v5.12.0", kernel["registers"])
        result = sb.boot(kernel)
        self.assertTrue(result["passed"], result["rejections"])
        self.assertIn("v5.12.0", pr.REGISTERS)
        register = pr.load_register("v5.12.0")
        self.assertEqual(register["dependencies"], pr.load_register("v5.11.0")["dependencies"])
        for entry in register["entries"]:
            for premise in register["dependencies"][entry["depends_on"]]["set"]:
                self.assertTrue(sb.resolve(kernel, premise), premise)

    def test_kernel_v5_stays_sealed_and_report_in_sync(self):
        kernel = sb.load_kernel(sb.KERNEL_FILES["kernel-v5"])
        result = sb.boot(kernel)
        self.assertTrue(result["passed"], result["rejections"])
        self.assertEqual(result["kernel_hash"], sb.SEALS["kernel-v5"])
        self.assertEqual(sb.REPORT_FILES["kernel-v5"].read_text(encoding="utf-8"), sb.report_markdown(result, kernel))

    def test_kernel_v6_boots_registers_v580_to_v5160_without_new_setting(self):
        """Kernel v6 = kernel v5 plus the register list v5.6.0 to v5.16.0 and the wider only_for of two overtaken entries."""
        from qam.recipes import prediction_register as pr
        v5 = sb.load_kernel(sb.KERNEL_FILES["kernel-v5"])
        kernel = sb.load_kernel()
        self.assertEqual(kernel["version"], "kernel-v6")
        self.assertEqual(sb.CURRENT, "kernel-v6")
        self.assertEqual(kernel["registers"], list(pr.REGISTERS))
        self.assertEqual(kernel["measured"], v5["measured"])
        old = {e["id"]: e for e in v5["set"]}
        new = {e["id"]: e for e in kernel["set"]}
        self.assertEqual(list(old), list(new))  # no entry added, removed or reordered
        changed = sorted(kid for kid in new if new[kid] != old[kid])
        self.assertEqual(changed, ["H176-fit", "extra-term-Sd"])
        for kid in changed:
            self.assertEqual({k: v for k, v in new[kid].items() if k != "only_for"},
                             {k: v for k, v in old[kid].items() if k != "only_for"})
            self.assertEqual(new[kid]["only_for"], [f"register {v}" for v in pr.REGISTERS])
        result = sb.boot(kernel)
        self.assertTrue(result["passed"], result["rejections"])
        statements = {item["statement"]: item["kernel"] for item in result["statements"]}
        for version in list(pr.REGISTERS)[2:]:
            register = pr.load_register(version)
            self.assertEqual(register["dependencies"], pr.load_register("v5.8.0")["dependencies"])
            for entry in register["entries"]:
                self.assertIn(f"register {version} {entry['id']}", statements)
            # Same premises as the rows of v5.7.0 (the restated inputs of r84/r85 map onto the same entries).
            for entry in register["entries"]:
                same = f"register v5.7.0 {entry['id']}"
                if same in statements:
                    self.assertEqual(statements[f"register {version} {entry['id']}"], statements[same])
        self.assertIn("sign-bit-SAhat", statements["register v5.16.0 Full-s13"])
        self.assertIn("H176-fit", statements["register v5.16.0 H176-s12"])
        self.assertIn("extra-term-Sd", statements["register v5.16.0 H207-s13"])
        state = sb.Boot(kernel)
        state.rests_on("register v5.17.0 X", "prediction", ["x=0.04478 fitted"])
        self.assertIn("H176-fit is overtaken", state.rejections[0]["reason"])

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
