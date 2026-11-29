# Prediction register v5.7.0 (Stand 29 November 2026), compact form of v4.10.0-r80

Successor of the register v4.10.0-r75 (v5.6.0, 28 Nov 2026, DOI 10.5281/zenodo.24632437). r75 stays visible and is not changed; for measurements
published before v5.7.0 it remains the test (r75.1(d)). The binding version is the round text `rounds/v4100_r80_round.tex` (r80.2–r80.5).

**Rule (author, 28 Nov 2026).** Every public version contains a dated register of its model state and predictions (date, DOI; older versions stay
visible). Derived, set (postulate/setting), measured and post hoc are marked. Corrections only in a new version with a stated reason (model progress
or error), never a readjustment after a new measurement. The version fixed before the measurement is the test.

**Inputs.** φ = 0.0395773 measured (its sign φ > 0 follows, r76.9); β_sym = 0.5494056410 computed from the counting postulate (r67); K = 2/3 under the
postulate J (r63.7); Brannen form and H99 sector assignment set; N̂ real set (H173); branch sign a consequence of √m ≥ 0 and N̂ real (r76.9, no longer
a setting); μ_e, μ_ν fitted; one-field form, circulant tree set. New for the full mixing model: plane G_anti (set, H246); dictionary copy k ↔ edge
opposite site k (set, H263; relative signs derived, H264); "copy = generation" (set, H264; from N̂ placement H173 + node-copy rule H255 in H265);
share 2/3, currents see c_k = (2/3)o_k (set, H261, replaces rules (iii)/(iv)); sign bit s·sign(δ_e) = +1 (open, chosen by today's θ₁₃, H268/H269);
sign of sin δ_CP not fixed by the model (H265/H268). Placeholders CT-001/002/004, settings S1 (H125), V1 (H105) unchanged.

| Quantity | Prediction | Source | Rests on | Change vs v5.6.0 |
|---|---|---|---|---|
| mass ordering | normal (inverted branch −16σ from x, H213) | H227, H176 (28/26 Nov 2026) | K = 2/3 (J), Brannen/H99, N̂ real, φ, μ_ν fitted | unchanged (branch sign now a consequence, r76) |
| Σm_ν | 59.30 ± 0.24 meV | H227 (28 Nov 2026) | as above; Δm²₃₁ | unchanged |
| m₁, m₂, m₃ | 0.379 ± 0.002, 8.808 ± 0.036, 50.11 ± 0.20 meV | H227 | as above | unchanged |
| m_β | 8.87 ± 0.04 meV | H227 | as above; mixing data | unchanged |
| m_ββ | 1.29–4.00 meV (Majorana phases free); 3.49 meV in the Brannen sign reading | H227 | as above; sign reading | unchanged |
| R = Δm²₂₁/Δm²₃₁ | A 0.030839; B 0.030087; C 0.030375 | H100 (13 Nov 2026) | H99 (A); one scale (B); Sumino c = 1 (C) | unchanged |
| sin²θ₁₂, reading H9 | 0.30862 ± 0.00018 | H9 (20 Oct 2026) | identification \|U_e2\|² = β_sym²; θ₁₃ | unchanged |
| sin²θ₁₂, reading H176 | 0.3019 (band 0.3012–0.3025) | H176 (26 Nov 2026) | one-field form; direction and x fitted | unchanged |
| sin²θ₁₂, minimal structural (K₂ alone) | 0.3195 (κ pinned at θ₁₃, k463_out.txt); 0.3198 with strength tan φ (k417_out.txt) | H206/H207 (27 Nov), H246 (28 Nov 2026) | one-field form; K₂ unique mass-preserving direction; φ or θ₁₃; not blind | **changed**: replaces r75 "≈0.318–0.3195; 0.3155 with extra term and \|sin δ\|≈1"; reason: **error** (H208 searched only single directions and pairs, H246); new criterion >3σ fixed in r80 |
| θ₁₂ ↔ δ_CP correlation, floor 0.3155 | **withdrawn** | H208 (27 Nov), withdrawn by H246 | — | **withdrawn**; reason: **error** in the search space (H246); stays fixed in r75 |
| sin²θ₁₂, full model | 0.30405 (+0.07σ today) | H261 V1, H263 (29 Nov 2026); k478_out.txt, k480_out.txt | G_anti, dictionary (Z01), copy = generation, share 2/3, N̂ placement, node-copy rule, sign bit chosen by data; φ | **new**; reason: **model progress** (θ₁₂ strand H254–H269); criterion >3σ fixed in r80; not blind |
| sin²θ₂₃ | ≤ 0.54 (H42); [0.49, 0.50] (H46); 0.4954 (H176); 0.49445 (H207) | as in r75 | as in r75 | unchanged |
| sin²θ₂₃, full model | 0.49449 (+1.44σ today) | H261, H263; k478_out.txt | as full model | **new**; model progress; criterion >3σ |
| sin²θ₁₃ | 0.0223 (H176); 0.02164 (H207, no parameter) | as in r75 | as in r75 | unchanged |
| sin²θ₁₃, full model | 0.02180 (−1.22σ today); a prediction, no longer an input of the strand | H261, H263; k478_out.txt | as full model; strength κ = 2√(2/3)·x + O(x³) | **new**; model progress (H261 replaces rule (iv), under which θ₁₃ was an input); criterion >3σ |
| δ_CP | ±77.7°, \|sin δ\| = 0.977 (H176); sin δ < 0 (H125); together ≈ 282° | as in r75 | as in r75 | unchanged |
| δ_CP, full model | \|δ_CP\| = 101.5°, sign not fixed by the model; with H125: ≈ 258.5° | H261, H263, H265, H268; k478/k480/k485_out.txt | as full model; sign from setting S1 only (H125) | **new**; model progress; refuted if both 101.5° and 258.5° excluded at ≥ 3σ |
| Ω_m (flat ΛCDM) | β_sym² = 0.30185 | H96 (6 Nov 2026) | identification Ω_M = β², epoch today, CT-004 | unchanged |
| sin²θ₁₂ cos²θ₁₃ = Ω_m | equality of the two places | H112 (17 Nov 2026) | identifications of H9 and H96 | unchanged |
| m_W | 80.3615 ± 0.0018 GeV | H15 (21 Oct 2026) | cot θ_W = γ_L; counting postulate; CT-004; m_Z | unchanged |
| m_τ | 1777.134 MeV (H102) against Koide 1776.969 MeV (H227) | H102 (13 Nov), H227 (28 Nov 2026) | relation Φ_e = π/4 − γ_M/2, CT-001/002; Koide under J | unchanged |
| area steps, echoes (under V1) | ΔA = 4 ln2 ℓ_P², ω_n = n (ln2/2π) κ + mΩ_H | H105 (16 Nov 2026) | setting V1 | unchanged |

**Readings exclude one another.** sin²θ₁₂: H9 0.30862, H176 0.3019, minimal K₂ 0.3195–0.3198, full model 0.30405; minimal and full model are two points of
one family (H246, angle a = 0 and a = −31.13°). θ₂₃: H207 0.49445 and full model 0.49449 differ by 4·10⁻⁵ (not separable). δ_CP: H176 |δ| = 77.7°
(cos δ > 0) vs full model 101.5° (cos δ < 0); 282° and 258.5° are combinations with H125, not model outputs.

**Honest limits.** Full-model rows are not blind (Z01 and the factor 2/3 known as fitting since H254; V1 not blind; sign bit chosen by today's θ₁₃, the
other orientation misses it by ≈ 22σ). They count only against data published after v5.7.0. No measurement after 28 Nov 2026 is used; no r75 value
is moved. OP1–OP5, C5, C6/T2 open.
