# Hints for Zaehlsatz.lean (13 statements, over a field F with `2 * h = 1`, `w * w = 3`, `3 ≠ 0`)

You may use everything from Komponenten.lean (`abschluss_komponenten`, `zulaessig_iff`, `wert_inj`, `chi_loesung`,
`loesung_gleichung`, `dirMul_selbst_null`), Chi.lean (`chi_add`, `chi_smul`, `chi_dirMul`, `chiInv_chi`, `chi_chiInv`,
`chi_norm`), Tupel.lean (`alle_length`, `alle_vollstaendig`, `alle_nodup`, `alleNN_*`, `mem_alleNN`, `anzahlNN_*`),
Algebra.lean (`abschluss_wirklich`, `InO_skal`, ...) and Struktur.lean (`dirMul_symm`, `dirMul_smul`, ...).
NOTE: your directory only has your
own file; the other skeleton files (statements only) are in `/tmp/leanwork/h639/QSFormal/Kopienturm/`.

`loesung h w μ j t = chiInv h j (komp (wert h w μ) j t)`;
`loesungen h w μ j = ((alle j).erase (nullT j)).map (loesung h w μ j)`;
`oktonionische h w μ j = (alleNN j).map (loesung h w μ j)`.

- Tuple toolbox (private, by induction on j): for injective `f`, `komp f j s = komp f j t → s = t`;
  `komp f j t = komp (fun _ => c) ...` is not needed; `chi j (null (j+1))` is the tuple of zeros (`komp (wert h w μ) j
  (nullT j)`, since `wert _ _ _ .null = ⟨0, 0⟩`); `Alle (fun z => ∃ t, z = f t) j z → ∃ t : CD T4 j, z = komp f j t`;
  `Alle P j z → (∀ z, P z → Q z) → Alle Q j z`.
- `loesung_null_iff`: (←) `loesung (nullT j) = chiInv (zero tuple) = null` (prove `chiInv h j (zero tuple) = null (j+1)`
  by induction, or get it from `chiInv_chi` applied to `null` once `chi j (null (j+1))` is known). (→) apply `chi j`:
  `komp (wert h w μ) j t = komp (wert h w μ) j (nullT j)`, then componentwise `wert h w μ c = ⟨0,0⟩ → c = .null`:
  for `.eins`: `μ = 0`, contradiction; for `.om`/`.omq`: `-(h * μ) = 0`, but `h ≠ 0` (from `2 * h = 1` in a field,
  `grind`) and `μ ≠ 0`.
- `loesung_inj`: apply `chi j` (`chi_loesung`), then the tuple lemma with `wert_inj`.
- `loesungen_length`: `List.length_map`, `List.length_erase_of_mem (alle_vollstaendig j (nullT j))`, `alle_length`.
- `loesungen_nodup`: `List.Nodup` is `List.Pairwise (· ≠ ·)`; `(alle_nodup j).sublist (List.erase_sublist ..)` (or
  `List.Nodup.erase`), then `List.Pairwise.map` with `loesung_inj` (contrapositive).
- `mem_loesungen`: `List.mem_map`, and membership in `erase`: `(alle_nodup j).mem_erase_iff` (`a ∈ l.erase b ↔ a ≠ b ∧ a ∈
  l`), or `List.mem_erase_of_ne`. (→) `loesung_null_iff` and `loesung_gleichung`. (←) `abschluss_komponenten` gives
  `Alle Zulaessig (chi u)`; `zulaessig_iff` turns each component into `wert h w μ t_c`; the toolbox gives a tuple `t`
  with `chi j u = komp (wert h w μ) j t`; then `u = chiInv h j (chi j u) = loesung h w μ j t` (`chiInv_chi`), and
  `t ≠ nullT j` because `u ≠ null`.
- `gerade_hat_idempotent`: from `hM` get μ. `μ ≠ 0`: otherwise `dirMul v v = smul 0 v = null` and
  `dirMul_selbst_null` gives `v = null`. Take `u := smul (j+1) μ⁻¹ v`, `c := μ`. `dirMul u u = smul (μ⁻¹ * μ⁻¹ * μ) v
  = smul μ⁻¹ v = smul 1 u` (`dirMul_smul` + `dirMul_symm` for the second slot; `smul_smul`-type lemmas by
  `cd_linear` or `koord_ext`), `u ≠ null` (else `v = smul μ u = null`), then `mem_loesungen` with `μ := 1`
  (`(1 : F) ≠ 0` in a field: `grind`). Field inverse: `μ * μ⁻¹ = 1` from `Field.mul_inv_cancel` (see `Lean.Grind.Field`).
- `idempotent_eindeutig`: from `mem_loesungen` (μ = 1): `dirMul u u = smul 1 u`, same for `u'`, `u ≠ null`.
  With `u' = smul c u`: `smul (c*c) u = smul c u`, so `smul (c*c - c) u = null`; as `u ≠ null` some coordinate is
  non-zero (classical: otherwise `koord_ext`, `koord_null` give `u = null`), so `c*c - c = 0`, `c = 0 ∨ c = 1`;
  `c = 0` contradicts `u' ≠ null`. Then `u' = smul 1 u = u`.
- `kopien_genau`: (→) `abschluss_wirklich` gives μ; `gerade_hat_idempotent`. (←) `v = smul c u`, `dirMul u u = smul 1 u`,
  so `dirMul v v = smul (c * c) u = smul c v`: `abschluss_wirklich` backwards.
- `loesung_norm`: `chi_norm` for `v := loesung t`, `chi_loesung`, then by induction on j:
  `summe j (komp Cx.betragQ j (komp (wert h w μ) j t)) = (anzahlNN j t : F) * (μ * μ)`; componentwise
  `betragQ (wert h w μ c) = (gewicht c : F) * (μ * μ)`: for `.om`/`.omq`: `h²μ² + h²w²μ² = 4h²μ² = μ²` (`w*w = 3`,
  `2h = 1`). Nat casts: `((a + b : Nat) : F) = (a : F) + (b : F)` (`Semiring.natCast_add` or similar in
  `Lean.Grind.Semiring`; search `Init/Grind/Ring/Basic.lean` for `natCast`), `((0 : Nat) : F) = 0`, `((1 : Nat) : F) = 1`.
- `oktonionische_length`: `List.length_map`, `alleNN_length`. `oktonionische_nodup`: like `loesungen_nodup` with
  `alleNN_nodup`. `mem_oktonionische`: `List.mem_map`, `mem_alleNN`.
- `zaehlsatz`: conjunction of `loesungen_length`, `loesungen_nodup` (with `μ := 1`, `(1 : F) ≠ 0`), `kopien_genau`,
  `idempotent_eindeutig`.
