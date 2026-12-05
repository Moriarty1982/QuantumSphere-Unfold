# Prediction register v5.11.0 (Stand 5 December 2026), compact form of v5-r28

Successor of the register of v5.10.0 (v5-r18, 4 Dec 2026, DOI 10.5281/zenodo.24830837). r75 (v5.6.0), r80/r81.8 (v5.7.0), r85/r86.14 (v5.8.0), v5-r05 (v5.9.0) and
v5-r18 (v5.10.0) stay visible and are not changed; for measurements published before v5.11.0 the register of v5.10.0 remains the test. The binding version
is the round text `rounds/v5_r28_round.tex` (v5-r28.2–v5-r28.4).

**Rule (author, 28 Nov 2026).** As in r80.1: dated register per public version; derived, set, measured and post hoc marked; corrections only in a new
version with a stated reason, never a readjustment after a measurement; the version fixed before the measurement is the test.

**What changed since v5.10.0.** One printed number is corrected (reason: error); no other value, row or dependency row moves.

| Input or row | v5.10.0 (v5-r18) | v5.11.0 (v5-r28) | Reason |
|---|---|---|---|
| H125-sign-delta (quadrant) | sin δ < 0; together with H176 about 282° | sin δ < 0; about 258° (257.71° for the one-field form of H176, k373); criterion and fixing date unchanged | **error** (v5-r26.2, H469): 282° printed 360° − 77.7°, the arcsine quadrant with cos δ > 0 |
| sign of sin δ_CP (B2) | not fixed; bit B2 | follows in the full model from S6, S8, B4 (−0.97989, 258.49°, H468); backward checked, not blind; B2 struck | model progress (v5-r21, v5-r26) |
| seed list | 7 numbers, 2 bits, 9 structural settings | 6 numbers, 1 bit (B4), 8 structural settings | decisions of the author, 5 Dec 2026 (B2, B1 struck; Z5 → B4; S9 struck) |
| counting rule (S2) | postulate; Laplace modes of S³ | postulate; one conformal weight w of the kernel modes (H471); number 2 derived (H474); "M counts only the kernel" and side (1+J)/2 set (H475, H476); time does not force d = 4 (H473) | model progress (v5-r27) |
| K = 2/3 (Z2) | postulate J | unchanged; K = 2/3 − N/(3a²), light-like in the plane (1, J) (rewriting, H471, H472) | model progress (v5-r27) |
| N̂ real (S11) | setting, two roles | unchanged; branch role distinct from the relative orientation of B4 (H470) | model progress (v5-r27) |
| SÂ ⇔ position (N) (S4), B4 | one setting; Z5 a number | S4 unchanged; assignment generation → copy and relative orientation = bit B4, no natural bijection with time steps (H477) | model progress (v5-r23 to v5-r25, v5-r27) |

| Quantity | Prediction | Source | Rests on | Change vs v5.9.0 |
|---|---|---|---|---|
| mass ordering | normal (inverted branch −16σ from x, H213) | H227, H176 (28/26 Nov 2026) | K = 2/3 (J), Brannen/H99, N̂ real, φ, μ_ν fitted | unchanged (value); see changes |
| Σm_ν | 59.30 ± 0.24 meV | H227 (28 Nov 2026) | as above; Δm²₃₁ | unchanged |
| m₁, m₂, m₃ | 0.379 ± 0.002, 8.808 ± 0.036, 50.11 ± 0.20 meV | H227 | as above | unchanged |
| m_β | 8.87 ± 0.04 meV | H227 | as above; mixing data | unchanged |
| m_ββ | 1.29–4.00 meV (Majorana phases free); 3.49 meV in the Brannen sign reading | H227 | as above; sign reading | unchanged |
| R = Δm²₂₁/Δm²₃₁ | A 0.030839; B 0.030087; C 0.030375 | H100 (13 Nov 2026) | H99 (A); one scale (B); Sumino c = 1 (C) | unchanged |
| sin²θ₁₂, reading H9 | 0.30862 ± 0.00018 | H9 (20 Oct 2026) | identification \|U_e2\|² = β_sym²; θ₁₃ | unchanged |
| sin²θ₁₂, reading H176 | 0.3019 (band 0.3012–0.3025) | H176 (26 Nov 2026) | one-field form; direction and x fitted | unchanged |
| sin²θ₁₂, minimal structural (K₂ alone) | 0.3195 (κ pinned at θ₁₃, k463_out.txt); 0.3198 with strength tan φ (k417_out.txt) | H206/H207 (27 Nov), H246 (28 Nov 2026) | one-field form; K₂ unique mass-preserving direction; φ or θ₁₃; not blind | unchanged |
| sin²θ₁₂, full model | 0.30405 | H261 V1, H263 (29 Nov 2026); k478_out.txt, k480_out.txt | G_anti, dictionary (Z01), copy = generation, share 2/3, N̂ placement, node-copy rule, setting SÂ ⇔ position (N); φ | unchanged |
| sin²θ₂₃ | ≤ 0.54 (H42); [0.49, 0.50] (H46); 0.4954 (H176); 0.49445 (H207) | as in r75 | as in r75 | unchanged |
| sin²θ₂₃, full model | 0.49449 | H261, H263; k478_out.txt | as full model | unchanged |
| sin²θ₁₃ | 0.0223 (H176); 0.02164 (H207, no parameter) | as in r75 | as in r75 | unchanged |
| sin²θ₁₃, full model | 0.02180; a prediction, no longer an input of the strand | H261, H263; k478_out.txt | as full model; strength κ = 2√(2/3)·x + O(x³) | unchanged |
| δ_CP | ±77.7°, \|sin δ\| = 0.977 (H176); sin δ < 0 (H125); together ≈ 258° (257.71° for the one-field form; the 282° printed in v5.10.0 was an error, v5-r26.2) | as in r75 | as in r75 | **corrected** (wording, error) |
| δ_CP, full model | \|δ_CP\| = 101.5°, sign not fixed by the model; with H125: ≈ 258.5° | H261, H263, H265, H268; k478/k480/k485_out.txt | as full model; sign from setting S1 only (H125) | unchanged |
| Ω_m (flat ΛCDM) | β_sym² = 0.30185 | H96 (6 Nov 2026) | identification Ω_M = β², epoch today, CT-004 | unchanged |
| sin²θ₁₂ cos²θ₁₃ = Ω_m | equality of the two places | H112 (17 Nov 2026) | identifications of H9 and H96 | unchanged |
| m_W | 80.3615 ± 0.0018 GeV | H15 (21 Oct 2026) | cot θ_W = γ_L; counting postulate; CT-004; m_Z | unchanged |
| m_τ | 1777.134 MeV (H102) against Koide 1776.969 MeV (H227) | H102 (13 Nov), H227 (28 Nov 2026) | relation Φ_e = π/4 − γ_M/2, CT-001/002; Koide under J | unchanged |
| area steps, echoes (under V1) | ΔA = 4 ln2 ℓ_P², ω_n = n (ln2/2π) κ + mΩ_H | H105 (16 Nov 2026) | setting V1 | unchanged |
**Withdrawn in v5.7.0, stays withdrawn:** θ₁₂ ↔ δ_CP correlation and floor 0.3155 (H208; error, H246).

**Recorded, not registered.** As in v5-r18, plus: the sign of δ_CP in the full model from S6, S8, B4 without S9 (−0.97989, H468; consequence, backward checked,
not blind); the one-field row H176 as detached fit candidate (quadrant 257.71°, H469); the energy leak between M and T (H436–H445: no scale, no value).
**Outside the register by rule of the author:** conjecture of H333.

**Honest limits.** v5.11.0 brings no new prediction. Full-model rows are not blind and count only against data published after v5.7.0. No measurement
after 4 Dec 2026 is used; no value is moved except the corrected quadrant. The seed list is a bookkeeping device, not a register. OP1–OP5, C5, C6/T2 open.
