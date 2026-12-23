# Hints for Algebra.lean (14 statements)

`el k v a p = add (k+3) (smul (k+3) a (basis (k+3) 0)) (tensor k p v)` ("a·1 + p⊗v"); `InO k v x := ∃ a p, reO p = 0 ∧
x = el k v a p`; `einb k u x = el k u (reO x) (imO x)`. You may use everything from Struktur.lean
(`eins_mul`, `mul_add_links`, `mul_add_rechts`, `dirMul_*`, `kern_diag`, `re_mul_imag`, `struktur_allgemein`).
- `InO_eins`: a = 1, p = `null 3`. `InO_add`, `InO_smul`: add/scale a and p; linear identities by `cd_linear`
  (tensor is linear in the octonion argument: `koord_tensor`).
- `InO_gerade`: take x = `tensor k (basis 3 1) v` (in O_v with a = 0, p = `basis 3 1`). From `hsub` get a', p' with
  `tensor k (basis 3 1) v = el k v' a' p'`. Compare coordinates `8*b + 1` for all b < 2^k (`koord_tensor_block`,
  `koord_basis (α := F)`, `koord_smul`, `koord_add`): `koord k v b = koord 3 p' 1 * koord k v' b`, hence
  `v = smul k c v'` with `c = koord 3 p' 1` (`koord_ext`). `c ≠ 0` because otherwise `v = null k`.
- `InO_skal`: (→) `p ⊗ (c v) = (c p) ⊗ v`; (←) `p ⊗ v = (c⁻¹ p) ⊗ (c v)` with `c * c⁻¹ = 1`. `reO (smul 3 c p) = c * reO p`.
- `produkt_form`: expand `(a·1 + p⊗u)(b·1 + q⊗u)` with `mul_add_links/rechts`, `smul_mul` and its right analogue,
  `eins_mul`, then `struktur_allgemein` for `(p⊗u)(q⊗u)`, `hM`, `kern_diag`, and
  `tensor k (reellO c) (smul k d (basis k 0)) = smul (k+3) (c*d) (basis (k+3) 0)` (coordinates: `koord_ext_block`).
  Final rearrangement by `cd_linear` (tensors are linear in the octonion slot: `koord_tensor`), using
  `reO (imO x) = 0` etc.
- `abschluss_wirklich`: (⇒) apply the closure hypothesis to x = `tensor k (basis 3 1) v`, y = `tensor k (basis 3 2) v`;
  by `struktur_allgemein`, x·y = `tensor k (basis 3 3) (dirMul k v v)` (octonions: e1·e2 = e3, real part 0; prove these
  two closed facts over F by coordinates/grind, not by `decide`); the result is `el k v a p`; coordinates `8*b + 3` give
  `dirMul k v v = smul k (koord 3 p 3) v`. (⇐) `produkt_form`; the new octonion part has real part 0.
- `okt_alternativ`: fixed level 3, destructure x and y (16 variables), unfold `mul`, `add`, `sub`, `neg`, `conj`, and
  `grind` each of the 8 coordinate equations (takes a few seconds each; fine).
- `einb_mul`: `produkt_form` with μ = 1 (rewrite `hM` as `dirMul k u u = smul k 1 u`), `hN`, and the octonion
  identities `reO (mul 3 x y) = reO x * reO y + reO (mul 3 (imO x) (imO y))`,
  `imO (mul 3 x y) = add 3 (add 3 (smul 3 (reO x) (imO y)) (smul 3 (reO y) (imO x))) (smul 3 1 (imO (mul 3 (imO x) (imO y))))`
  (fixed level 3, grind).
- `alternativ_okt`: write x = einb x', y = einb y' (`einb_bild`), push through `einb_mul`, use `okt_alternativ`.
- `alternator`: `struktur_allgemein` three times with the closed octonion facts for e1, e2, e3 and `kern_diag`, `hM`.
- `el_inj`: coordinates. `8*0 + 0`: `a + reO p * koord k u 0 = a' + ...` with `reO p = reO p' = 0` gives `a = a'`.
  Since `u ≠ null k` there is b < 2^k with `koord k u b ≠ 0` (classical: otherwise `koord_ext` gives `u = null k`);
  for c = 1..7: `koord 3 p c * koord k u b = koord 3 p' c * koord k u b`, so the coordinates agree (field).
  Then `p = p'` by `koord_ext` at level 3 (or by destructuring).
- Look at the exact statements in your file before starting; some are over `CommRing F`, some over `Field F`.
