# Hints for Typ.lean (7 statements; field F, `2h = 1`, `w*w = 3`; "characteristic 0" = `∀ n > 0, ((n : Nat) : F) ≠ 0`)

You may use everything from Zaehlsatz.lean (`loesung_norm`, `loesung_null_iff`, ...), Komponenten.lean
(`loesung_gleichung`: `dirMul u u = smul 1 u` for `u = loesung h w 1 j t`), Algebra.lean (`produkt_form`, `einb_mul`,
`einb_bild`, `einb_inj`, `alternativ_okt`, `alternator`, `el_inj`, `InO_*`), Struktur.lean (`eins_mul`, `re_mul_imag`,
`mul_add_links/rechts`, `struktur_allgemein`, `kern_diag`) and Tupel.lean (`anzahlNN_le`, `anzahlNN_null`).
The skeleton files with their statements are in `/tmp/leanwork/h639/QSFormal/Kopienturm/`.
Write `u := loesung h w 1 j t`, `N := dot (j+1) u u`, `R := 2^j`, `r := anzahlNN j t`. `loesung_norm` says
`(2 : F)^j * N = (r : F) * (1 * 1)`.

- Nat casts: you need `((2^j : Nat) : F) = (2 : F)^j` (induction on j with `Nat.pow_succ` and the cast lemmas for
  `*`/`+`; look in `/opt/lean/lean-4.35.0-linux/src/lean/Init/Grind/Ring/Basic.lean` for `natCast_mul`, `natCast_add`,
  `natCast_succ`, `natCast_zero`, `natCast_one`, `ofNat_eq_natCast`). `(2 : F)^j ≠ 0`: from `2 * h = 1`,
  `(2:F)^j * h^j = 1` by induction.
- `okt_kopie`: first part `loesung_gleichung` + `smul 1 u = u`. Second: `(2:F)^j * N = ((2^j : Nat) : F) = (2:F)^j`, cancel.
- `okt_kopie_iso`: `einb_mul`, `einb_inj` (`u ≠ null` since `dot u u = 1 ≠ 0`, or by `loesung_null_iff`:
  `anzahlNN t = 2^j ≠ 0` so `t ≠ nullT j`), `einb_bild`.
- `okt_kopie_alternativ`: `alternativ_okt` with `okt_kopie`.
- `nicht_alternativ`: witnesses `x = tensor (j+1) (basis 3 1) u`, `y = tensor (j+1) (basis 3 2) u` (in `O_u` with
  `a = 0`, `p = basis 3 1` resp. `basis 3 2`; their real parts are 0). If `(xx)y = x(xy)` then by `alternator`
  `smul (μ*μ - N) (tensor (basis 3 2) u) = null`. Here `(2:F)^j * (μ*μ - N) = ((2^j - r : Nat) : F) * (μ*μ) ≠ 0`
  (char 0, `r < 2^j`, `μ ≠ 0`; write `2^j = r + d` with `d > 0` to avoid Nat subtraction), so `μ*μ - N ≠ 0`, and
  `tensor (basis 3 2) u ≠ null` because `u ≠ null` (`loesung_null_iff`, `ht`): coordinate `8*b + 2` is `koord u b`.
  So some coordinate of the left side is non-zero: contradiction. (`sub x y = null → x = y` direction: you need
  `x = y → sub x y = null`.)
- `alternativ_iff`: (←) `okt_kopie_alternativ`. (→) by contradiction: `anzahlNN j t < 2^j` (`anzahlNN_le`), then
  `nicht_alternativ` with `μ := 1` gives x, y violating the first law.
- `iso_gleiches_r`: `produkt_form` for both `u` and `u'` with `μ = 1`; `c := a*b + reO (mul 3 p q) * N`,
  `s := add 3 (add 3 (smul 3 a q) (smul 3 b p)) (smul 3 1 (imO (mul 3 p q)))`; `N = N'` because
  `(2:F)^j * N = (r : F) = (r' : F) = (2:F)^j * N'` and `(2:F)^j` is a unit. `reO s = 0` (unfold at level 3).
- `iso_nur_gleiches_r` (the long one). Plan (write `1 := basis (j+1+3) 0`, `X := e₁⊗u`, `Y := e₂⊗u` with
  `e₁ = basis 3 1`, `e₂ = basis 3 2`, and `N`, `N'` as above; `N ≠ 0`, `N' ≠ 0` since `r, r' > 0` (`anzahlNN_null`,
  `ht`, `ht'`), char 0 and `(2:F)^j` a unit; `u ≠ null`, `u' ≠ null` by `loesung_null_iff`).
  The product in `O_u` (`produkt_form` with `μ = 1`, i.e. `hM : dirMul u u = smul 1 u` from `loesung_gleichung`):
  `(a + p⊗u)(b + q⊗u) = (a b + Re(p q)·N) + (a q + b p + Im(p q))⊗u` for imaginary p, q.
  1. `φ 1 = 1`: by `hsurj` there is `x₀ ∈ O_u` with `φ x₀ = 1` (`InO_eins`). Then
     `φ 1 = mul (φ 1) 1 = mul (φ 1) (φ x₀) = φ (mul 1 x₀) = φ x₀ = 1` (`eins_mul`, `hmul`).
  2. `φ null = null` (`hsm` with `c = 0` on `x = 1`), `φ (smul c 1) = smul c 1`, `φ (smul c x) = smul c (φ x)`.
  3. Relations in `O_u` (prove them for a general `u` with `dirMul u u = smul 1 u`, from `produkt_form` and closed
     octonion facts at level 3 over F such as `reO (mul 3 e₁ e₁) = -1`, `imO (mul 3 e₁ e₁) = null 3`,
     `reO (mul 3 e₁ e₂) = 0`, `mul 3 e₁ (imO (mul 3 e₁ e₂)) = neg 3 e₂` in whatever form you need):
     (R1) `mul X X = smul (-N) 1`;  (R2) `add (mul X Y) (mul Y X) = null`;  (R3) `mul X (mul X Y) = neg Y`
     (NO factor N in R3: `X Y = (e₁e₂)⊗u`, `X((e₁e₂)⊗u) = (e₁(e₁e₂))⊗u = -(e₂⊗u)`); same (R1) for `Y`.
  4. Write `φ X = el u' a p` (`hbild`, `reO p = 0`). Applying φ to (R1) and computing with `produkt_form` in `O_u'`,
     then `el_inj` (`u' ≠ null`): `a*a - dot 3 p p * N' = -N` and `smul 3 (a + a) p = null 3`
     (use `re_mul_imag`: `reO (mul 3 p p) = -(dot 3 p p)`, and `imO (mul 3 p p) = null 3` for imaginary p).
     If `p = null 3` then `φ X = smul a 1 = φ (smul a 1)`, so `hinj` gives `X = smul a 1`, impossible by `el_inj` for `u`
     (`basis 3 1 ≠ null 3`: coordinate 1 is `1 ≠ 0`). So `p ≠ null 3`, hence `a + a = 0`, `a = 0` (char 0: `(2 : F) ≠ 0`),
     and `dot 3 p p * N' = N`.
  5. Same for `Y`: `φ Y = el u' 0 q` with `q ≠ null 3` imaginary.
  6. Apply φ to (R2): the "a-part" gives `(reO (mul 3 p q) + reO (mul 3 q p)) * N' = 0`; for imaginary p, q
     `reO (mul 3 q p) = reO (mul 3 p q)`; so `reO (mul 3 p q) = 0` (`N' ≠ 0`, `2 ≠ 0`).
  7. Apply φ to (R3): `mul (φ X) (mul (φ X) (φ Y)) = neg (φ Y)`. Left side with `produkt_form`:
     `mul (φ X) (φ Y) = el u' 0 s` with `s = imO (mul 3 p q)` (step 6), and
     `mul (φ X) (el u' 0 s) = el u' (reO (mul 3 p s) * N') (imO (mul 3 p s))`.
     Octonion identity (level 3, destructure 8 + 8 coordinates, `grind`): for imaginary p, q with
     `reO (mul 3 p q) = 0`: `imO (mul 3 p (imO (mul 3 p q))) = smul 3 (-(dot 3 p p)) q`.
     `el_inj` on the octonion parts: `smul 3 (-(dot 3 p p)) q = neg 3 q`, and `q ≠ null 3`, so `dot 3 p p = 1`.
     With step 4: `N' = N`.
  8. From `N = N'`: `(r : F) = (2:F)^j * N = (2:F)^j * N' = (r' : F)`, and char 0 gives `r = r'`
     (if `r < r'` write `r' = r + d` with `d > 0`: `(d : F) = 0`, contradiction; symmetric).
  This proof is long: structure it into `private theorem`s (octonion facts at level 3; the relations R1-R3 in `O_u`
  for a general idempotent `u`; "an element of `O_u'` whose square is `-N·1` and which is not a multiple of 1 is
  `p⊗u'` with `|p|²N' = N`"; the final combination) and keep each one small.
