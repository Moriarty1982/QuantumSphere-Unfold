# HS tower recipes (`qam/recipes/hs_tower.py`)

Exact MMA `READOUT` recipes for the HS tower (Cayley–Dickson levels) and its stop at the octonions.
Source: Companion round v4.10.0-r76.1/r76.2, notes
`notes/research/hilbert_shift_felder_2026_11_24/innen_aussen_turm_k452/` (k452, exploration, not blind) and
`notes/research/hilbert_shift_felder_2026_11_24/sedenion_bereiche_h237/` (H237/k453, holds).
Convention as in k253/k452/k453: `(a, b)(c, d) = (a c - conj(d) b, d a + b conj(c))`, twist g = -1 at every wall.

## Call

```
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/recipes/examples/hs_tower_mml.json --summary
```

Leave out `--summary` to see the full receipt with `result` and `set_premises`; use `--db PATH` for a separate database.
Tests (under 10 s):

```
python -m unittest discover -s qam/recipes -p "test_hs*.py"
```

## Recipes

| `arguments.recipe` | arguments | what it computes |
|---|---|---|
| `hs.tower-break` | `level` (integer 0..5), optional `require_wave_root` (bool) | For every unordered pair i <= j of imaginary units: does `L_i L_j + L_j L_i = -2 delta_ij * 1` hold as an operator on the whole algebra (integer matrices)? Returns whether it holds, the number of violated pairs, the first violated pair, the largest deviation entry, and the profile for levels 0..5. |
| `hs.radon-hurwitz` | `dimension` N (integer 1..64) | `rho(N)` for `N = 2^(4a+b) * odd`, `rho = 8a + 2^b`; `rho(N) - 1` independent vector fields on `S^(N-1)`; full frame only for N = 1, 2, 4, 8. Marked as a **cited theorem**: the formula is evaluated exactly, the theorem is not re-proved. |
| `hs.sedenion-map` | optional `include_copies` (bool, default true) | H237 map of S: basis subalgebras, octonion vs. quasi-octonion, wave defect and stable region W per 8-dimensional basis subalgebra, kernel of all 15 directions, maximal Clifford sets of basis units, and (with copies) the three G2 copies of H138 and the circle U_θ. |

Key sets are exact; unknown keys, wrong types (`true` is not an integer, `4.0` is not an integer) and out-of-range values give
MMA status `reject`.

### Results (both tools agree)

- Clifford condition: holds for n = 0 (vacuously), 1, 2, 3; fails for n = 4 (42 of 120 pairs, first pair (e1, e10), deviation 2,
  as in k452) and n = 5 (294 of 496 pairs). `L_i^2 = -1` holds for every basis unit up to n = 5.
- Radon–Hurwitz: 0, 1, 3, 7, 8, 9, 11 fields for N = 1, 2, 4, 8, 16, 32, 64; S^15 carries 8 of 15.
- Sedenion map: basis subalgebras of dimension 1/2/4/8/16: 1/15/35/15/1. The "15/35/15" of H237 are the subalgebras of
  dimension 2, 4 and 8 spanned by basis elements (subgroups of (Z2)^4). Of the fifteen 8-dimensional ones, 8 are octonion
  algebras (alternative, norm multiplicative, no zero-divisor pair e_i ± e_j) and 7 quasi-octonion algebras (not alternative,
  not norm multiplicative, zero divisors). Only {e0..e7} is wave-capable on all of S (W = 16); for the other seven octonions
  W is the algebra itself; for the quasi-octonions and for all 15 directions W = span{e0, e8}. Maximal Clifford sets of
  basis units have 3 or 8 elements; the largest are {e1..e8} and {e8..e15} (bound rho(16) - 1 = 8).
- Copies V1, V2, V3 (v = (1, 0), (-1/2, ±√3/2)): wave defect zero on all of S, exactly in Q(√3); with e8 each gives a full
  Clifford set of 8. The whole circle U_θ = {cos θ e_i + sin θ e_(8+i)} is wave-capable (after the fact, k453c, not scored):
  the wave condition does not select the copies.

## Status

- **Derived (mathematics):** all of the above, by exact integer arithmetic (and Q(√3) for V2, V3). The product of two
  basis elements is checked to be a signed basis element; the deviation operators are checked to be scaled partial
  permutations, which makes the kernel W a coordinate subspace. Alternativity is checked by polarisation on the basis,
  norm multiplicativity as an exact polynomial identity.
- **Set (in `set_premises` of every receipt where it applies):**
  - The field value lives in the level itself (field rule from k253). With general Clifford algebras there are Dirac
    operators in every dimension and nothing stops (Bott period eight, k407).
  - Dirac principle: a first-order field equation whose square is the wave equation (local, causal propagation).
  - Twist g = -1 at every wall (tower-break; open assumption of k449).
  - The three copies are taken from H138 (sedenion map; G2 stability not rechecked).
  - Radon–Hurwitz/Adams as a cited theorem (radon-hurwitz).
- **Guard:** `hs.tower-break` with `"require_wave_root": true` at n >= 4 does not reject; it returns an obligation
  (MMA status `guard`): the physical reading "first-order field equation as root of the wave equation" is not available on
  the whole algebra above O; it would need fewer directions (at most rho(N) - 1, H237) or a field value outside the level.

## Limits

- k452 is an exploration and not blind; the results were known before the computation.
- Only basis subalgebras are counted, not all subalgebras of S. Zero divisors are searched among e_i ± e_j only.
- The Radon–Hurwitz/Adams theorem is cited, not proved. HS(5) goes beyond the levels computed in k452.
- The physical reading (wave capability, the stop of the tower as a physical statement, copies as generations) is set, not
  derived. Passing these recipes never closes OP1–OP5, C5 or C6/T2.

## Independent cross-check

`qam/recipes/checks/hs_tower_gegenprobe.wl` (Wolfram Language, dense matrices, `NullSpace`, symbolic generic elements,
symbolic `Sqrt[3]` and θ), actual output in `qam/recipes/checks/hs_tower_gegenprobe_out.txt`. Run with
`wolframscript -file qam/recipes/checks/hs_tower_gegenprobe.wl`.
