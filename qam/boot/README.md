# Secure boot for the QAM project chains

A start layer modelled on secure boot: a small, fixed, hash-sealed **kernel** of the set premises, a **start check**
that verifies every chain from the kernel outward, and a **report** on which set premises each statement rests on.

```sh
python -m qam.boot.secure_boot            # start check; exit code 1 if anything is rejected
python -m qam.boot.secure_boot --report   # rewrite boot_report_v3.md
python -m qam.boot.secure_boot --kernel kernel-v1 --report   # the old kernel, still sealed
python -m qam.boot.secure_boot --json     # full result
```

## Kernel versions

Kernels are append-only, like the prediction register: a change makes a new file with a new seal, and older kernels stay
unchanged and still boot. `SEALS` in `secure_boot.py` holds one hash per version; the boot fails if any sealed kernel file
was changed.

- `kernel_v1.json` (28 Nov 2026): 38 set entries, 12 measured inputs.
- `kernel_v2.json` (29 Nov 2026, current, from the Bilanz der Setzungen after H251, PR #445): 45 set entries. New:
  `z3-charged-perturbation` (θ₁₂ correction only from G_anti, H246), `kernel-start-F0` (start value span{1, e₈}, H247),
  `brannen-normalization` (scalar and superposition weighted equally, H247 N4), `copy-index-labeling` (copy k ↔ charge
  index k), `dual-kernel-phase` (kernel-phase condition, H251), `anchor-hub-or-tree` (a = −27.7° or −30°, H249/H250) and
  `theta13-fixed-by-phi` (strength rule (iv): θ₁₃ stays at its H207 value; set, not post hoc). H252 (PR #447) rejected
  the post-hoc rule κ = tan x / cos a that the Bilanz had listed, so it is not in the kernel. The field `post_hoc`
  stays available for such settings. `dirac-principle` now names the left
  multiplication. `branch-sign-author`, `H176-fit` and `extra-term-Sd` are overtaken and carry
  `only_for: ["register v5.6.0"]`: any other statement that rests on them is rejected. The seven new entries are not yet
  used by a checked statement; a v5.7.0 register with θ₁₂ predictions must name them.
- `kernel_v3.json` (29 Nov 2026, current): 52 set entries and `covers: [registers, recipes, store, figures]`. It adds
  the settings of the figure catalogue of the graphics module (PR #438): `bands-rigid-circles`, `bands-weights-repulsion`,
  the tension laws `bands-S1-max-length` to `bands-S4-coupling-free` (k420) and the reading `frames-doublet-F`
  (frames as states of one field doublet of Convention F). The frame figures also rest on `r67.P` (β_sym inserted from
  the counting postulate). Kernels v1 and v2 do not cover figures and boot as before.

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
2. **Registers**: the frozen register hash, the QAM record hashes (`qamhash`). Every root claim must be a set-premise claim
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
