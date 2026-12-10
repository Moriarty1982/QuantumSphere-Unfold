# Prediction register v5.13.0 (Stand 10 December 2026), compact form of v5-r78

Successor of the register of v5.12.0 (v5-r43, 7 Dec 2026, DOI 10.5281/zenodo.24949080). r75 (v5.6.0), r80/r81.8 (v5.7.0), r85/r86.14 (v5.8.0), v5-r05 (v5.9.0),
v5-r18 (v5.10.0), v5-r28 (v5.11.0) and v5-r43 (v5.12.0) stay visible and are not changed; for measurements published before v5.13.0 the register of v5.12.0 remains the test.
The binding version is the round text `rounds/v5_r78_round.tex` (v5-r78.2–v5-r78.4).

**Rule (author, 28 Nov 2026).** As in r80.1: dated register per public version; derived, set, measured and post hoc marked; corrections only in a new
version with a stated reason, never a readjustment after a measurement; the version fixed before the measurement is the test.

**What changed since v5.12.0.** No value, no row, no dependency row moves; no printed number is corrected; no row is added or withdrawn. Only explorations are recorded, and the machine constants are independently verified.

| Input or row | v5.12.0 (v5-r43) | v5.13.0 (v5-r78) | Reason |
|---|---|---|---|
| rounds v5-r44 to v5-r61: tunnel way, time arrow, topological closure, bit and registration rounds | not encoded | explorations (e8 as tunnel way H530-H534, voting rule and time arrow H535-H538, pi-sprung topologie k776-k784, the bit H540, H542, H543 corrected in v5-r66); no value, no row | model progress (v5-r44 to v5-r61) |
| rounds v5-r60 to v5-r77: the place, bomb menu and balance, target fill | not encoded | explorations k771-k813 (no equilibrium from the minimal construction k771-k775, bomb menu k805 and balance k806 with no pinning, eps* = 0.240736559995722 with no documented scale k811, asymptotic rate 1 - g_n ~ 1.010408 n^-0.9332 with the rate ill-defined under the alpha bias k813); no value, OP1 open | model progress (v5-r60 to v5-r76) |
| independent verification of the machine constants (SymPy, Wolfram) | not encoded | SymPy 23/23 PASS (k807) and 49/55 (k808; the six others are the exact values against the documented sampled values, v5-r71) and Wolfram 36/36 PASS (check1-check5) confirm the documented constants; two corrections of script documentation (gate reading, P5 assignment) touch no register row | verification, no model change (v5-r70, v5-r71, v5-r77) |
| seed list | 6 numbers, 1 bit (B4), 8 structural settings | unchanged | --- |
| all 27 prediction rows, all dependency rows | as printed | unchanged | --- |

The prediction table is that of v5.12.0 (see `register_v5_12_0.md`) without change; the machine form is `qam/recipes/data/register_v5_13_0.json`.

**Recorded, not registered.** As in v5.12.0, plus: the three-legged eps* = 0.240736559995722 at the target, no documented scale attaches to it (k811, v5-r74); the place built from the minimal construction (no equilibrium, k771-k775), the bomb menu and balance (no pinning, k805/k806) and the asymptotics of the target fill (k813), OP1 open.
**Outside the register by rule of the author:** conjecture of H333.

**Honest limits.** v5.13.0 brings no new prediction and no correction. Full-model rows are not blind and count only against data published after v5.7.0. No measurement
after 7 Dec 2026 is used. The seed list is a bookkeeping device, not a register. OP1-OP5, C5, C6/T2 open.
