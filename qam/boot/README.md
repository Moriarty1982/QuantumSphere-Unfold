# Secure boot for the QAM project chains

A start layer modelled on secure boot: a small, fixed, hash-sealed **kernel** of the set premises, a **start check**
that verifies every chain from the kernel outward, and a **report** on which set premises each statement rests on.

```sh
python -m qam.boot.secure_boot            # start check; exit code 1 if anything is rejected
python -m qam.boot.secure_boot --report   # rewrite boot_report_v6.md
python -m qam.boot.secure_boot --kernel kernel-v1 --report   # the old kernel, still sealed
python -m qam.boot.secure_boot --json     # full result
```

## Kernel versions

Kernels are append-only, like the prediction register: a change makes a new file with a new seal, and older kernels stay
unchanged and still boot. `SEALS` in `secure_boot.py` holds one hash per version; the boot fails if any sealed kernel file
was changed.

- `kernel_v1.json` (28 Nov 2026): 38 set entries, 12 measured inputs.
- `kernel_v2.json` (29 Nov 2026, from the Bilanz der Setzungen after H251, PR #445): 45 set entries. New:
  `z3-charged-perturbation` (θ₁₂ correction only from G_anti, H246), `kernel-start-F0` (start value span{1, e₈}, H247),
  `brannen-normalization` (scalar and superposition weighted equally, H247 N4), `copy-index-labeling` (copy k ↔ charge
  index k), `dual-kernel-phase` (kernel-phase condition, H251), `anchor-hub-or-tree` (a = −27.7° or −30°, H249/H250) and
  `theta13-fixed-by-phi` (strength rule (iv): θ₁₃ stays at its H207 value; set, not post hoc). H252 (PR #447) rejected
  the post-hoc rule κ = tan x / cos a that the Bilanz had listed, so it is not in the kernel. The field `post_hoc`
  stays available for such settings. `dirac-principle` now names the left
  multiplication. `branch-sign-author`, `H176-fit` and `extra-term-Sd` are overtaken and carry
  `only_for: ["register v5.6.0"]`: any other statement that rests on them is rejected. The seven new entries are not yet
  used by a checked statement; a v5.7.0 register with θ₁₂ predictions must name them.
- `kernel_v3.json` (29 Nov 2026): 52 set entries and `covers: [registers, recipes, store, figures]`. It adds
  the settings of the figure catalogue of the graphics module (PR #438): `bands-rigid-circles`, `bands-weights-repulsion`,
  the tension laws `bands-S1-max-length` to `bands-S4-coupling-free` (k420) and the reading `frames-doublet-F`
  (frames as states of one field doublet of Convention F). The frame figures also rest on `r67.P` (β_sym inserted from
  the counting postulate). Kernels v1 and v2 do not cover figures and boot as before.
- `kernel_v5.json` (29 Nov 2026, sealed, superseded by v6; for v5.7.0 with the register addendum r81): as v4, but `sign-bit-open` is replaced by
  the setting `sign-bit-SAhat` (Â = +1, copy product along the kernel; H272, author decision; `post_hoc: true`), and `J-grading-OP2`
  names H274 (J = −G² − 5/4, the only involution built from G). The full-model rows of the register v5.7.0 now rest on `sign-bit-SAhat`.
  Kernel v4 stays sealed as history.
  **Register v5.8.0 (r85, 30 Nov 2026)** brings no new setting: every row of v5.7.0 is carried over unchanged, and its
  restated inputs (SÂ ⇔ position (N), numerical orthonormality, axis of Convention F as convention) map onto entries kernel v5
  already has (`sign-bit-SAhat`, `copy-generation`, …). Kernel v5 stays sealed with `registers: [v5.6.0, v5.7.0]`; the boot
  still checks the frozen hash and the QAM record of v5.8.0 through `prediction_register.verify()`, but does not trace its
  rows to the kernel. Tracing them needs a new sealed kernel (v6) that differs from v5 only in `registers` (adding v5.8.0)
  and in `only_for` of the overtaken entries `H176-fit` and `extra-term-Sd` (adding "register v5.8.0", since r85 takes the
  H176 and H207 rows over unchanged); a dry run with these two changes boots with no rejection besides the seal.
  **Register v5.9.0 (v5-r05, 2 Dec 2026)** likewise brings no new setting: rows and dependency rows equal those of v5.8.0,
  only descriptive changes (reading of γ_L as M–M̄, sign of δ_CP under H325, Ω_M today only, K = 2/3 under the swap, three
  generations). Kernel v5 stays sealed; the boot checks v5.9.0 by hash and QAM record.
  **Register v5.10.0 (v5-r18, 4 Dec 2026)** likewise brings no new setting: all 27 rows and all dependency rows equal those of
  v5.9.0, only descriptive changes (mass ordering follows from K = 2/3, phi, S3 and N-hat real; seed list; counting rule, K = 2/3,
  N-hat real, S-A-hat, sign of sin delta_CP, charge axis). Kernel v5 stays sealed; the boot checks v5.10.0 by hash and QAM record.
  **Register v5.11.0 (v5-r28, 5 Dec 2026)** likewise brings no new setting: all dependency rows equal those of v5.10.0; one row (H125-sign-delta) is corrected in wording (quadrant 282 deg -> 257.71 deg, error, v5-r26), the other 26 rows are unchanged; descriptive changes (seed list 6 numbers, 1 bit, 8 settings; sign of delta_CP from S6, S8, B4; counting rule, K = 2/3, N-hat real). Kernel v5 stays sealed; the boot checks v5.11.0 by hash and QAM record.
  **Register v5.12.0 (v5-r43, 7 Dec 2026)** brings no new setting and no correction: all 27 rows and all dependency rows equal those of v5.11.0; only descriptions of inputs are restated (Z1 wording, counting rule, OP5 explorations). Kernel v5 stays sealed; the boot checks v5.12.0 by hash and QAM record.
- `kernel_v6.json` (21 Dec 2026, current): boots all eleven registers v5.6.0 to v5.16.0 (316 statements, 243 of them
  the rows of v5.8.0 to v5.16.0). It is kernel v5 with exactly two kinds of change and no new, removed or restated entry:
  `registers` lists every frozen register, and `only_for` of the overtaken entries `H176-fit` and `extra-term-Sd` names
  every register version, since r85 and all later register rounds (v5-r05, v5-r18, v5-r28, v5-r43, v5-r78, v5-r113,
  v5-r135, v5-r137) take the H176 and H207 rows over unchanged. The dependency rows of v5.8.0 to v5.16.0 are identical;
  against v5.7.0 they restate two inputs (S-A-hat equivalent to position (N), r82.15/r84; orthonormality of the
  generation directions numerically from H293, listed as derived) that map onto the same kernel entries, so every row
  rests on the same kernel entries as in v5.7.0. A register v5.17.0 or later is checked by hash and QAM record only
  until a new kernel lists it; the overtaken entries are rejected for it.
- `kernel_v4.json` (29 Nov 2026, sealed, superseded by v5): 63 set entries and the new field `registers: [v5.6.0, v5.7.0]`
  (kernels v1–v3 boot the register v5.6.0 only, as sealed). New from the θ₁₂ strand (rounds r77, r78) and the register
  r80: `share-two-thirds` (currents see c_k = (2/3) o_k, H261), `copy-edge-dictionary` (copy k ↔ edge opposite site k,
  H263/H264), `copy-generation` (H264/H265), `node-copy-rule` (H255), `N-hat-placement` (s_b = +1, H173), `delta-e-positive`
  (δ_e > 0 as model choice, H245), `K2-alone` (minimal reading of θ₁₂) and `sign-bit-open` (s·sign δ_e = +1, chosen by
  today's θ₁₃, H268/H269; `post_hoc: true`, open). From the OP2 exploration H270 (round r79): `J-grading-OP2`
  (J = −L(e₈)R(e₈)), `compression-OP2` (D₋ = A L₀ A) and the reading `kernel-symmetric-sector`. Changed against v3:
  `theta13-fixed-by-phi` (strength rule (iv)) is overtaken by H261 and limited to the intermediate state H249–H258, so
  any checked statement resting on it is rejected; `z3-charged-perturbation` now matches "plane G_anti" (not every
  mention of G_anti), so the minimal reading "K_2 alone (no G_anti part)" does not rest on it; `H176-fit` and
  `extra-term-Sd` hold for the registers v5.6.0 and v5.7.0, since r80 takes the H176 and H207 rows over unchanged.
  Not used by any checked statement yet: `sign-bit-open` (r80.4 lists it under post hoc, not as a set premise of a row)
  and the three H270 entries (no recipe for H270).

## Kernel (content)

The kernel lists what the project chains may assume, each entry with class, statement, source and the patterns
used to recognise it in free-text premises:
- postulates: the exchange J / equal standing of the frames (r63.7) and the counting rule r67.P;
- settings: field value in the level, Dirac principle, twist g = −1 at every wall (k452), N̂ real (H173), Brannen
  form with H99, q → 0⁻ (H236), S1, V1, …;
- identifications, readings, fitted choices, counter-term placeholders, conventions and one cited theorem;
- the measured inputs (φ, Δm², pole masses, …).

The SHA-256 of each kernel is sealed in `SEALS`. Editing the kernel fails the boot until a new kernel version is
sealed on purpose. The store postulates of the frame profiles (#436) are tied in through `store_ids`. `branch-sign-author`
stays in the kernel because the frozen register v5.6.0 lists it as set; since r76.9 it is a consequence of `N-hat-real`
and `sqrt-m-nonneg` (kernel v2 limits it to that register).

## Start check

1. **Seal**: the kernel hash, unique ids, known classes.
2. **Registers** (the versions the kernel lists in `registers`): the frozen register hash, the QAM record hashes (`qamhash`). Every root claim must be a set-premise claim
   whose items all map to kernel entries, and every QAM input must be a kernel measured input. A register entry that
   derives "from the postulate" also rests on that postulate.
3. **Recipes**: every recipe in `qam.recipes` must have a probe in `probes_v1.json`. Each probe must end in `continue`,
   and every declared `set_premises` item must map to at least one kernel entry.
4. **Store**: every `postulate-*` object that `register_frame_premises.py` registers must be a kernel entry.
5. **Figures** (from kernel v3): every entry of `qam.tools.plot_figures.FIGURES` must have its source files (their
   SHA-256 is recorded), and each of its `assumptions` must map to a kernel entry. A line that says it "is display only"
   describes the drawing and is no premise. The boot reads the catalogue and does not render; recomputing a drawing is
   the job of `qam.store.figures.check_figure`.

Anything that does not lead back to the kernel is rejected.

## Limits

Recognition of free-text premises uses explicit patterns, not understanding. A premise phrased in a new way is
rejected and then needs either a clearer wording at its source or a pattern in a new kernel version. The boot checks
bookkeeping: what rests on the kernel is only as good as the kernel, and the kernel is set. OP1–OP5 stay open.
