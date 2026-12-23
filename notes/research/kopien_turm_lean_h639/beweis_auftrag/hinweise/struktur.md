# Hints for Struktur.lean (10 statements, over `{F : Type} [CommRing F]`)

Notation: level k, vectors as pairs `(x1, x2)`.
- Useful private lemmas (all by induction on the level, or by `cd_linear`):
  `ofFn n (fun _ => (0:F)) = null n`; `basis (n+1) 0 = (basis n 0, null n)` (unfold `basis`, `ofFn`; the function for the
  second half is `fun c => if 2^n + c = 0 then 1 else 0`, rewrite it with `funext` to the zero function: `2^n + c ≠ 0`
  since `2^n > 0`, e.g. `Nat.two_pow_pos`, `omega`); `conj n (basis n 0) = basis n 0`; `conj n (null n) = null n`;
  `neg n (null n) = null n`; `mul n x (null n) = null n` and `mul n (null n) x = null n`; `conj n (add n x y) =
  add n (conj n x) (conj n y)`; `conj n (conj n x) = x`; dirMul/kern with a `null` argument.
- `eins_mul`: induction on n. `mul (n+1) (1,0) (y1,y2) = (sub (mul 1 y1) (mul (conj y2) 0), add (mul y2 1) (mul 0 (conj y1)))`.
- `mul_add_links` and `mul_add_rechts`: prove the conjunction of both by ONE induction on n (the step of each uses the
  other), then split. Step: unfold `mul`, rewrite with the induction hypotheses and `conj` additivity, close with
  `cd_linear` (products are atoms for it) or with `Prod.ext` + rearrangement lemmas.
- `dirMul_symm`: induction; `dirMul (k+1) x y = (sub (M x1 y1) (M y2 x2), sub (neg (M y2 x1)) (M x2 y1))`.
- `dirMul_add`, `dirMul_smul`: induction; the first argument also occurs in the second slot of the inner products, so
  either use `dirMul_symm` first or prove additivity in both slots together.
- `kern_diag`: induction; `kern (k+1) v v = (add (K v1 v1) (K v2 v2), sub (K v2 v1) (K v2 v1))`; `dot (k+1) v v = dot k v1 v1
  + dot k v2 v2`; needs `basis (k+1) 0 = (basis k 0, null k)` and `smul`-additivity in the scalar (`add_smul3`).
- `kern_polar`: induction, same pattern (the second component cancels).
- `re_mul_imag`: fixed level 3: destructure p and q into 8 coordinates each, unfold, `grind` (see rules: section with
  reducible `CD`). The hypotheses `reO p = 0` become `p0 = 0`.
- `struktur_allgemein`: induction on k for all p q v w (keep p q general in the hypothesis: you need it for the pair
  (q, p) too). Base k = 0: `tensor 0 p v = smul 3 v p`, `dirMul 0 v w = v * w = kern 0 v w`;
  `mul 3 (smul 3 v p) (smul 3 w q) = smul 3 (v*w) (mul 3 p q)` (`smul_mul` and its right-hand analogue; see
  `smul_smul_mul` in Kopienturm.lean) and `add 3 (imO x) (reellO (reO x)) = x` for every octonion x (by coordinates),
  `tensor 0 y c = smul 3 c y`. Step: with a = p⊗v1, b = p⊗v2, c = q⊗w1, d = q⊗w2:
  `mul (k+4) (a,b) (c,d) = (sub (mul a c) (mul (conj d) b), add (mul d a) (mul b (conj c)))`,
  `conj (q⊗w) = neg (q⊗w)` (`conj_tensor` with `conj_imag`), then the induction hypothesis four times (for (p,q) and
  for (q,p)), and the octonion facts for imaginary p, q: `imO (mul 3 q p) = neg 3 (imO (mul 3 p q))` and
  `reO (mul 3 q p) = reO (mul 3 p q)` (fixed level 3, destructure + grind). Then a linear rearrangement
  (`tensor_add`, `tensor_sub`, `tensor_neg`, `neg_tensor`, or `cd_linear` after turning tensors of `reellO`/`neg` into
  atoms). The existing proof of `struktur` (Kopienturm.lean, lines 329-377) is the template for this step.
