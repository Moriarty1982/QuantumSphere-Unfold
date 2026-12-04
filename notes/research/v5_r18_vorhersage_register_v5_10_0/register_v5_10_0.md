# Prediction register v5.10.0 (Stand 4 December 2026), compact form of v5-r18

Successor of the register of v5.9.0 (v5-r05, 2 Dec 2026, DOI 10.5281/zenodo.24749833). r75 (v5.6.0), r80/r81.8 (v5.7.0), r85/r86.14 (v5.8.0) and
v5-r05 (v5.9.0) stay visible and are not changed; for measurements published before v5.10.0 the register of v5.9.0 remains the test. The binding version
is the round text `rounds/v5_r18_round.tex` (v5-r18.2–v5-r18.4), which takes the wording of every row from r80.3 and r81.8 via v5-r05.3.

**Rule (author, 28 Nov 2026).** As in r80.1: dated register per public version; derived, set, measured and post hoc marked; corrections only in a new
version with a stated reason, never a readjustment after a measurement; the version fixed before the measurement is the test.

**What changed since v5.9.0.** No value, no row and no dependency row. Layers v5-r06 to v5-r17 (H347, H355–H420) sharpen the description of inputs:

| Input or row | v5.9.0 (v5-r05) | v5.10.0 (v5-r18) | Reason |
|---|---|---|---|
| mass ordering (row H227-ordering) | normal; described in the articles as following from the branch (H245) | normal; not a separate choice: follows from K = 2/3, the size of φ, the trees with common offset (S3) and N̂ real (H357); holds on both sides of the offset and after a sector swap | model progress (H357, v5-r06) |
| seed list (new input line) | not kept | yardstick since H347: 7 numbers, 2 bits, 9 structural settings (`notes/research/Seed_Liste.md`); order bit B3 removed (H357), S7 follows from S6 (H404), S5 dropped (H405, H406) | model progress (v5-r06, v5-r12) |
| counting rule (postulate, S2) | weight 2 per spin, Casimir area | unchanged as postulate; Casimir area = modulus of ½ + (j+½)J (H360); ladder of all spins and area = Laplace modes on S³ (H362–H364, H367); tower carries spins only up to 3 (H361); with current conservation S10 compatible only at m = 0 (H415) | model progress (v5-r06, v5-r07, v5-r15) |
| K = 2/3 (postulate J, Z2) | postulate J; fixed under X as a reading; the two in K = 2 from the HC | as before; K = λ ⇔ θ = 45° (H379); K = 2/3 follows exactly from S1 and one sign (β > 0 of the C-square in the kernel potential, set), the value is no longer fitted (H386); the compensator fork is not decided by the stock (H388–H392), strand halted 3 Dec 2026 | model progress (v5-r09, v5-r10) |
| N̂ real (S11) | setting H173, carries the branch sign | setting; two roles: branch (⇔ σ_Re = σ_Im) and real form (⇔ CP condition G = 1) (H413); equivalent to the choice of the carrier s; no antilinear symmetry of the stock gives G = ±1 under S6 (H414); not the same as S4 (H378) | model progress (v5-r08, v5-r14, v5-r15) |
| SÂ ⇔ position (N) (S4) | one setting under two names | unchanged setting; the fourth complement direction exists exactly in position (N), a label for S4 (H418); no damping with stock sign selects it (H416) | model progress (v5-r16, v5-r17) |
| sign of sin δ_CP (B2; rows Full-delta, H125) | not fixed; H325 relative to the time direction under three settings | not fixed; bit B2 of the seed list, independent of S4 (only the joint change (δ, s) ↦ (−δ, −s), the complex conjugation, is equivalent; H419); no damping selects it (H416) | model progress (v5-r16, v5-r17) |
| charge axis e₈, CT-003 | placeholder CT-003, not used by a row | axis e₈ derived from charge conservation under S6 (H409, H410); CT-003 reduced to the bit "charged lepton in the kernel" (H411); still used by no row | model progress (v5-r13) |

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
| δ_CP | ±77.7°, \|sin δ\| = 0.977 (H176); sin δ < 0 (H125); together ≈ 282° | as in r75 | as in r75 | unchanged |
| δ_CP, full model | \|δ_CP\| = 101.5°, sign not fixed by the model; with H125: ≈ 258.5° | H261, H263, H265, H268; k478/k480/k485_out.txt | as full model; sign from setting S1 only (H125) | unchanged |
| Ω_m (flat ΛCDM) | β_sym² = 0.30185 | H96 (6 Nov 2026) | identification Ω_M = β², epoch today, CT-004 | unchanged |
| sin²θ₁₂ cos²θ₁₃ = Ω_m | equality of the two places | H112 (17 Nov 2026) | identifications of H9 and H96 | unchanged |
| m_W | 80.3615 ± 0.0018 GeV | H15 (21 Oct 2026) | cot θ_W = γ_L; counting postulate; CT-004; m_Z | unchanged |
| m_τ | 1777.134 MeV (H102) against Koide 1776.969 MeV (H227) | H102 (13 Nov), H227 (28 Nov 2026) | relation Φ_e = π/4 − γ_M/2, CT-001/002; Koide under J | unchanged |
| area steps, echoes (under V1) | ΔA = 4 ln2 ℓ_P², ω_n = n (ln2/2π) κ + mΩ_H | H105 (16 Nov 2026) | setting V1 | unchanged |
**Withdrawn in v5.7.0, stays withdrawn:** θ₁₂ ↔ δ_CP correlation and floor 0.3155 (H208; error, H246).

**Recorded, not registered.** As in v5-r05: alternative m_W reading 80.3572 GeV (β = ½ ln 3); read-outs of r82.2; sin δ_CP < 0, δ_CP = 258.49°
relative to the time direction of the own branch (H325). New in v5-r18: the backward-determined values of H347 (all settings within 1σ of the data;
backward determined, not derived) and the backward-tuned parameters of H358; the seed landscape of H417 (85 worlds from 8 discrete choices, 72 able to
carry matter, no measure over the landscape, hence no prediction); the massless graviton is fixed under all frame maps and a superluminal graviton is
excluded by GW170817 (H412; no new prediction beyond general relativity). **Outside the register by rule of the author:** conjecture of H333,
K_Down = 3/4, K_Up = 8/9 at M_Z (decided anew when an uncertainty is halved, at the latest 31 Dec 2030).

**Honest limits.** v5.10.0 brings no new prediction. Full-model rows are not blind and count only against data published after v5.7.0. No measurement
after 2 Dec 2026 is used; no value is moved. The seed list is a bookkeeping device, not a register. OP1–OP5, C5, C6/T2 open.
