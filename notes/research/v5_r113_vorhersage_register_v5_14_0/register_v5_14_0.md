# Prediction register v5.14.0 (Stand 15 December 2026), compact form of v5-r113

Successor of the register of v5.13.0 (v5-r78, 10/11 Dec 2026, DOI 10.5281/zenodo.25072237). r75 (v5.6.0), r80/r81.8 (v5.7.0), r85/r86.14 (v5.8.0), v5-r05 (v5.9.0),
v5-r18 (v5.10.0), v5-r28 (v5.11.0), v5-r43 (v5.12.0) and v5-r78 (v5.13.0) stay visible and are not changed; for measurements published before v5.14.0 the register of v5.13.0 remains the test.
The binding version is the round text `rounds/v5_r113_round.tex` (v5-r113.2–v5-r113.4).

**Rule (author, 28 Nov 2026).** As in r80.1: dated register per public version; derived, set, measured and post hoc marked; corrections only in a new
version with a stated reason, never a readjustment after a measurement; the version fixed before the measurement is the test.

**What changed since v5.13.0.** Four rows of the full mixing model move through the setting swap Z4 (author, 11 Dec 2026, v5-r83.3, k843): strength lambda = 1/sqrt2 instead of 2/3. Not derived, not blind (chosen after looking at theta_13). The other 23 rows and every other dependency row are unchanged.

| Row or input | v5.13.0 (v5-r78) | v5.14.0 (v5-r113) | Reason |
|---|---|---|---|
| Full-s12 (sin^2 theta_12, full model) | 0.30405 | 0.30288 | setting swap Z4 (author decision, new reason from v5-r113 on; not blind) |
| Full-s13 (sin^2 theta_13, full model) | 0.02180 | 0.02236 | same |
| Full-s23 (sin^2 theta_23, full model) | 0.49449 | 0.49410 | same |
| Full-delta (|delta_CP|, with H125) | 101.5 deg (258.5 deg) | 102.0 deg (258.0 deg) | same |
| dependency row full-model | set: share 2/3 (H261); kappa = 0.064625 | set: lambda = 1/sqrt2, Lie-normalised currents with the overlap; kappa = 0.068545 | author decision (Z4) |
| rounds v5-r79 to v5-r112 | not encoded | tests and explorations H545-H603, corrections v5-r112; no value, no row | model progress |
| seed list | 6 numbers, 1 bit (B4), 8 structural settings | unchanged (Z4 swapped, not removed) | --- |
| the other 23 prediction rows | as printed | unchanged | --- |

Machine form: `qam/recipes/data/register_v5_14_0.json` (built by `make_register_v5_14_0.py` in this folder from `register_v5_13_0.json`; register hash 89ba5362…, before stamping).

**Recorded, not registered.** As in v5.13.0, plus: the full model with the share 2/3 (registered and frozen in v5.7.0 to v5.13.0); |U_e1|^2 = 0.68153 (before 0.68078), no separate row.
**Outside the register by rule of the author:** conjecture of H333.

**Honest limits.** The new values are a choice of the author, not a derivation (H258 open). Today's data separate 2/3 from 1/sqrt2 only weakly (theta_13 1.0 sigma, theta_12 with JUNO 0.18 sigma). No measurement after 11 Dec 2026 is used. OP1-OP5, C5, C6/T2 open.
