# MMA recipe `lep.h227-masses`

Exact research recipe for the MMA `READOUT` instruction: the H227 lepton mass formula. Three inputs (the
common rotation angle φ and the sector scales μ_e, μ_ν) give the six lepton masses, Σm_ν, m_β, the m_ββ
interval, the m_ββ value in the Brannen sign reading, and the Koide value of both sectors.

Module `qam/recipes/h227_masses.py`, tests `qam/recipes/test_h227_masses.py`, example request
`qam/recipes/examples/h227_masses_mml.json`, Wolfram cross-check `qam/recipes/checks/h227_masses_gegenprobe.wl`
with its output `h227_masses_gegenprobe_out.txt`.

## Call

```
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/recipes/examples/h227_masses_mml.json --summary
```

Add `--db <file>` to write the receipt to a scratch database instead of the default one. Tests:

```
python -m unittest discover -s qam/recipes -p "test_h227*.py"
```

Wolfram: `wolframscript -file qam/recipes/checks/h227_masses_gegenprobe.wl`.

## Request

All keys are optional except `recipe`; unknown keys are rejected. Numbers are decimal or rational strings.

| key | meaning | default | bounds |
|---|---|---|---|
| `phi` | common rotation angle (rad) | `0.0395773407` (H227) | [−1/2, 1/2] |
| `scales.mode` | `fit` or `direct` | `fit` | |
| `scales.m_e_MeV` (fit) | electron pole mass, fixes μ_e | `0.51099895` | (0, 10000] |
| `scales.dm31_eV2` (fit) | Δm²₃₁, fixes μ_ν | `0.002511` | (0, 1] |
| `scales.mu_e_sqrtMeV`, `scales.mu_nu_sqrteV` (direct) | scales given directly; both required | | (0, 1000], (0, 10] |
| `mixing.sin2_theta12`, `mixing.sin2_theta13` | only for m_β and m_ββ | `0.307`, `0.0220` | [0, 1] |
| `uncertainties.phi_sigma`, `uncertainties.dm31_sigma_eV2` | errors for linear propagation (fit mode only) | `7.8e-7`, `2.05e-5` | |

A malformed request raises `ValueError`, so the MMA status is `reject`.

## What is computed

Brannen form in each sector, `√m_k = μ_s (1 + √2 cos(δ_s + 2πk/3))`. Candidate branches (r73.5): Im sector
(charged leptons) π/12 − φ or π/4 + φ; Re sector (neutrinos) π/6 − φ or π/6 + φ. The branch is chosen by the validity
conditions of r76.9 (H245, k462): Im sector all roots ≥ 0 (√m ≥ 0); Re sector N̂ real, `b² ≥ 0` with b² as in k370/k462
(equal to cos δ (cos δ − √3 sin δ)/2 on [0, π/3]). For φ > 0 (small) this gives π/12 − φ and π/6 − φ, the formula of H227.

- Scales as in H227: μ_e² = m_e / r₁² (Im roots ordered by r²), μ_ν² = √(Δm²₃₁ / (r₃⁴ − r₁⁴)).
- Outputs: m_e, m_μ, m_τ (MeV); m₁, m₂, m₃ and Σm_ν (meV); ordering; m_β = (Σ|U_ei|² m_i²)^½;
  m_ββ interval over free Majorana phases; m_ββ with the sign pattern of the Brannen roots (reading);
  R = Δm²₂₁/Δm²₃₁ and Δm²₂₁; M_e, M_ν and their ratio; Koide K on the signed roots and on the principal roots |r|.
- Uncertainties (fit mode): linear propagation of σ(φ) and σ(Δm²₃₁). H227 used a Monte Carlo (20000 samples);
  both give the register values to the printed rounding.
- All numbers are decimal strings with a fixed number of digits (masses 6 decimals, K 12 decimals).
- Every input and output carries `class` (derived / set / measured; post-hoc items listed under `post_hoc`), as in
  register r75.4 with the r76 update: the branch is **derived** as a consequence of the validity conditions (it was
  "set (author)" in the published v5.6.0 register; no number moves).

## Guards

Validity conditions are obligations, not rejects. The status is `guard` if

- a sector has no unique admissible branch (e.g. φ < 0: the Im sector has none, r76.9); the numbers are then given on the
  nominal H227 branch and marked not admissible;
- the lightest neutrino root is not negative (H99 assignment broken, e.g. φ = 0.4);
- the spectrum is not normal ordered, or μ_e cannot be fitted (vanishing charged root);
- the recipe fails to reproduce the register at its default inputs.

## Register v5.6.0

`register_entry` lists `H227-ordering`, `H227-sum-mnu`, `H227-masses`, `H227-m-beta`, `H227-m-betabeta`. The printed
values of r75.3 are constants in the module (Σm_ν = 59.30 ± 0.24 meV; m = 0.379 ± 0.002 / 8.808 ± 0.036 / 50.11 ± 0.20 meV;
m_β = 8.87 ± 0.04 meV; m_ββ 1.29–4.00 meV, 3.49 meV in the sign reading; normal ordering). Every call evaluates the
default inputs and compares with the printed rounding: `reproduces_register_v5_6_0` (true) and
`register_check_at_defaults`; `inputs_are_register_defaults` says whether the request itself used the defaults.

The register v5.7.0 (r80) takes these five rows over unchanged (same values, criteria and dates); only its H227
dependency row lists the branch sign as a consequence (r76.9) instead of "set (author)". The recipe therefore matches
both registers; `test_h227_rows_unchanged_in_v570` checks this. The entry hashes the recipe returns stay those of v5.6.0.

## Set, measured, derived

- **Set premises** (returned as `set_premises`): K = 2/3 (postulate J); Brannen form with the H99 sector assignment;
  q → 0⁻ (H236); N̂ real as a setting (H173), with √m ≥ 0 fixing the branch; circulant sector, tree level, pole masses
  (H214); Brannen sign reading for the 3.49 meV value; scales fitted (fit mode) or given (direct mode).
- **Measured inputs:** φ, m_e, Δm²₃₁, mixing data, their errors.
- **Derived:** branch (as consequence), spectrum, Σm_ν, m_β, m_ββ interval, m_τ (Koide), R, ordering.

## Limits

- φ is a measured input; its value is not derived (r74.D, OP3 open). Only its sign follows (r76.9).
- The masses are not blind (H168, H213; the Koide m_τ +0.43σ, R +1.80σ were known). m_β and m_ββ were new in H227.
- Tree level, no running; Majorana phases free; the Dirac phase in U_e3 is ignored for m_ββ, so the sign reading is
  an approximation. The scale ratio M_ν/M_e is free (r73.10).
- The branch is a consequence only *given* the validity conditions; N̂ real is itself a setting.
- Passing the recipe closes no open problem (OP1–OP5, C5, C6/T2 stay open).

## Relation to the Koide store modules

`qam/store/koide_review.py` and `qam/store/hc_koide_bridge.py` hold no reusable Koide function: they register
source-pinned reviews and import sqlalchemy (not available in a plain Python environment). The recipe therefore
computes K itself (`K = Σr² / (Σr)²`, one line) and reuses their convention: the Koide comparison domain there is a
triple of real nonnegative principal roots. `K_principal_roots` is evaluated on that domain; in the Re sector it is
0.5216, not 2/3, because K = 2/3 holds there only on the signed Brannen roots (H99).
