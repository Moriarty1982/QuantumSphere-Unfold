# Prediction register v5.14.0 (Stand 15 December 2026), compact form of v5-r113

Successor of the register of v5.13.0 (v5-r78, 10/11 Dec 2026, DOI 10.5281/zenodo.25072237). r75 (v5.6.0), r80/r81.8 (v5.7.0), r85/r86.14 (v5.8.0), v5-r05 (v5.9.0),
v5-r18 (v5.10.0), v5-r28 (v5.11.0), v5-r43 (v5.12.0) and v5-r78 (v5.13.0) stay visible and are not changed; for measurements published before v5.14.0 the register of v5.13.0 remains the test.
The binding version is the round text `rounds/v5_r113_round.tex` (v5-r113.2–v5-r113.4).

**Rule (author, 28 Nov 2026).** As in r80.1: dated register per public version; derived, set, measured and post hoc marked; corrections only in a new
version with a stated reason, never a readjustment after a measurement; the version fixed before the measurement is the test.

**What changed since v5.13.0.** Nothing in the rows. The setting swap Z4 announced in v5-r83.3 (strength lambda = 1/sqrt2 instead of 2/3, k843) is not applied: on 15 Dec 2026 the author kept 2/3, since there is no compelling reason to swap (H569: neither value is derived; 1/sqrt2 would be chosen after looking at theta_13).

| Row or input | v5.13.0 (v5-r78) | v5.14.0 (v5-r113) | Reason |
|---|---|---|---|
| setting Z4 (strength lambda) | share 2/3 (H261) | unchanged; swap of v5-r83.3 not applied | author decision (no value moves) |
| rounds v5-r79 to v5-r112 | not encoded | tests and explorations H545-H603, corrections v5-r112; no value, no row | model progress |
| seed list | 6 numbers, 1 bit (B4), 8 structural settings | unchanged | --- |
| all 27 prediction rows, all dependency rows | as printed | unchanged | --- |

Machine form: `qam/recipes/data/register_v5_14_0.json` (built by `make_register_v5_14_0.py` in this folder from `register_v5_13_0.json`; register hash 9c11b997…, before stamping).

**Recorded, not registered.** As in v5.13.0, plus: the full model with lambda = 1/sqrt2 from k843 (sin^2 theta_12 0.30288, sin^2 theta_13 0.02236, sin^2 theta_23 0.49410, |delta_CP| 102.0 deg, 258.0 deg with H125; not blind).
**Outside the register by rule of the author:** conjecture of H333.

**Honest limits.** lambda = 2/3 stays a setting, not a derivation (H258 open). Today's data separate 2/3 from 1/sqrt2 only weakly (theta_13 1.0 sigma, theta_12 with JUNO 0.18 sigma). No measurement after 11 Dec 2026 is used. OP1-OP5, C5, C6/T2 open.
