# Hints for Vorzeichen.lean (5 statements, over `Int`)

`e k a : CD Int k := basis k a`, `ef k i a := tensor k (e 3 i) (e k a)`, `bits k a := (List.range k).countP (a.testBit ·)`.
- `dirMul_basis_alle`: induction on k, for all a b < 2^k. Base k = 0: a = b = 0, `dirMul 0 1 1 = 1`.
  Step: split a and b into low (`a < 2^k`) and high (`a = 2^k + a'`, `a' < 2^k`) halves. Private lemmas:
  `e (k+1) a = (e k a, null k)` for `a < 2^k` and `e (k+1) (2^k + a') = (null k, e k a')` for `a' < 2^k`
  (unfold `basis`, `ofFn`; use `funext` and `omega` on the `if` conditions; `ofFn k (fun _ => 0) = null k`);
  `dirMul k (null k) y = null k`, `dirMul k x (null k) = null k` (induction, or from `dirMul_add`/`dirMul_smul` of
  Struktur.lean which you may use);
  `bits (k+1) a = bits k a + (if a.testBit k then 1 else 0)` (`List.range_succ`, `List.countP_append`);
  for `a < 2^k`: `a.testBit k = false` (`Nat.testBit_lt_two_pow`), and `bits k (2^k + a') = bits k a'`,
  `(2^k + a').testBit k = true` (`Nat.testBit_two_pow_add_eq`, `Nat.testBit_two_pow_add_gt`);
  for `a', b' < 2^k`: `(2^k + a') ||| b' = 2^k + (a' ||| b')`, `a' ||| (2^k + b') = 2^k + (a' ||| b')`,
  `(2^k + a') ||| (2^k + b') = 2^k + (a' ||| b')`, `(2^k + a') ^^^ b' = 2^k + (a' ^^^ b')`,
  `a' ^^^ (2^k + b') = 2^k + (a' ^^^ b')`, `(2^k + a') ^^^ (2^k + b') = a' ^^^ b'`, and `a' ||| b' < 2^k`,
  `a' ^^^ b' < 2^k` (`Nat.or_lt_two_pow`, `Nat.xor_lt_two_pow`; the equalities via `Nat.eq_of_testBit_eq` and the
  testBit lemmas, or via `Nat.two_pow_add_eq_or_of_lt`).
  The four cases of `dirMul (k+1) x y = (sub (M x1 y1) (M y2 x2), sub (neg (M y2 x1)) (M x2 y1))`:
  low/low: `(M(e_a,e_b), 0)`; low/high: `(0, -M(e_b', e_a))`; high/low: `(0, -M(e_a', e_b))`; high/high:
  `(-M(e_b', e_a'), 0)`. In the last three cases the sign exponent grows by exactly 1 (`Int.pow_succ`), and the
  induction hypothesis is used with swapped arguments in two cases (`Nat.or_comm`, `Nat.xor_comm`).
- `bits_eq_popcount`: finite; reduce to a closed statement and use `decide +kernel`, e.g. first prove
  `∀ k < 9, ∀ a < 256, a < 2^k → bits k a = popcount a` by `decide +kernel` (check with `#eval` that it is fast), or
  prove it structurally (`popcount a = bits 8 a` by `rfl`, and bits above k vanish for `a < 2^k`).
- `ef_basis_alle`: `koord_ext_block` + `koord_tensor_block` + `koord_basis (α := Int)` + `block_lt`; the condition
  `8*b + c = 8*a + i ↔ b = a ∧ c = i` for `c, i < 8` by `omega`.
- `p1a_alle`: exactly like `strukturA_von` in Kopienturm.lean (lines 448-456) with `dirMul_basis_alle` instead of the
  hypothesis `hM` (`StrukturAk` is `StrukturA` with `bits k` in place of `popcount`).
- `p1c_alle`: use `strukturC_von` (Kopienturm.lean line 492). Its hypotheses: for `a = b`,
  `kern k (e k a) (e k a) = smul k (dot k (e k a) (e k a)) (basis k 0)` by `kern_diag` (Struktur.lean, over `Int` as a
  `CommRing`), `dot k (e k a) (e k a) = 1` for `a < 2^k` (induction, low/high split as above), then
  `tensor k (neg 3 (e 3 0)) (e k 0) = neg (k+3) (e (k+3) 0)` (coordinates, or `neg_tensor` + `ef_basis_alle`).
  For `a ≠ b`: `kern_polar` gives `K(e_a,e_b) + K(e_b,e_a) = 2·dot(e_a,e_b)·f0` and `dot k (e k a) (e k b) = 0`.
