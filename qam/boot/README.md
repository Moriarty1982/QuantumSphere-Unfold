# Secure boot for the QAM project chains

A start layer modelled on secure boot: a small, fixed, hash-sealed **kernel** of the set premises, a **start check**
that verifies every chain from the kernel outward, and a **report** on which set premises each statement rests on.

```sh
python -m qam.boot.secure_boot            # start check; exit code 1 if anything is rejected
python -m qam.boot.secure_boot --report   # rewrite boot_report_v1.md
python -m qam.boot.secure_boot --json     # full result
```

## Kernel (`kernel_v1.json`)

The kernel lists what the project chains may assume, each entry with class, statement, source and the patterns
used to recognise it in free-text premises:
- postulates: the exchange J / equal standing of the frames (r63.7) and the counting rule r67.P;
- settings: field value in the level, Dirac principle, twist g = −1 at every wall (k452), N̂ real (H173), Brannen
  form with H99, q → 0⁻ (H236), S1, V1, …;
- identifications, readings, fitted choices, counter-term placeholders, conventions and one cited theorem;
- the measured inputs (φ, Δm², pole masses, …).

The SHA-256 of the kernel is sealed in `KERNEL_HASH`. Editing the kernel fails the boot until a new kernel version is
sealed on purpose. The store postulates of the frame profiles (#436) are tied in through `store_ids`. `branch-sign-author`
stays in the kernel because the frozen register v5.6.0 lists it as set; since r76.9 it is a consequence of `N-hat-real`
and `sqrt-m-nonneg`.

## Start check

1. **Seal**: the kernel hash, unique ids, known classes.
2. **Registers**: the frozen register hash, the QAM record hashes (`qamhash`). Every root claim must be a set-premise claim
   whose items all map to kernel entries, and every QAM input must be a kernel measured input. A register entry that
   derives "from the postulate" also rests on that postulate.
3. **Recipes**: every recipe in `qam.recipes` must have a probe in `probes_v1.json`. Each probe must end in `continue`,
   and every declared `set_premises` item must map to at least one kernel entry.
4. **Store**: every `postulate-*` object that `register_frame_premises.py` registers must be a kernel entry.

Anything that does not lead back to the kernel is rejected. Figure entries (#438) join once they are on main and
declare set premises.

## Limits

Recognition of free-text premises uses explicit patterns, not understanding. A premise phrased in a new way is
rejected and then needs either a clearer wording at its source or a pattern in a new kernel version. The boot checks
bookkeeping: what rests on the kernel is only as good as the kernel, and the kernel is set. OP1–OP5 stay open.
