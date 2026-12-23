# Hints for Koerper.lean (1 statement) and Gesamt.lean (1 statement)

## Koerper.lean: `voraussetzungen_erfuellbar`
Build ℚ(√3) inside Lean core: `private structure Q3 where (x : Rat) (y : Rat)` (meaning `x + y√3`), with `@[ext]`.
Operations: add/sub/neg componentwise; `mul a b = ⟨a.x*b.x + 3*(a.y*b.y), a.x*b.y + a.y*b.x⟩`; `0 = ⟨0,0⟩`, `1 = ⟨1,0⟩`;
norm `n a = a.x*a.x - 3*(a.y*a.y)`; `inv a = ⟨a.x / n a, -(a.y / n a)⟩`; `natCast n = ⟨n, 0⟩`, `intCast i = ⟨i, 0⟩`,
`nsmul n a = ⟨n * a.x, n * a.y⟩`, `zsmul i a = ⟨i * a.x, i * a.y⟩`, `npow` by recursion (or via `a ^ n` defined
by `Nat.rec`), `zpow` from `npow` and `inv`, `div a b = a * inv b`.
Then give an instance of `Lean.Grind.Field Q3`. Read the class and its parents first:
`/opt/lean/lean-4.35.0-linux/src/lean/Init/Grind/Ring/Basic.lean` (`Semiring`, `Ring`, `CommSemiring`, `CommRing`),
`/opt/lean/lean-4.35.0-linux/src/lean/Init/Grind/Ring/Field.lean` (`Field`), and the template
`/opt/lean/lean-4.35.0-linux/src/lean/Init/GrindInstances/Ring/Rat.lean` (instance for `Rat`). Supply every field the
class asks for (the error message of an incomplete `where` structure lists the missing ones). Each ring axiom is
`Q3.ext` + two rational identities; prove them with `grind` (works over `Rat`), or `Rat.mul_comm`, `Rat.add_assoc`, ...
Keep the instance `private`/local if possible (`private instance` or `local instance` inside a `section`), or build
it as a term `let inst : Field Q3 := {...}` – the theorem only needs to exhibit it: `⟨Q3, inst, ⟨1/2, 0⟩, ⟨0, 1⟩, ...⟩`.
The crucial facts:
- irrationality: `private theorem kein_wurzel3 (x y : Rat) (h : x*x = 3*(y*y)) : x = 0 ∧ y = 0`. Reduce to integers:
  clear denominators (`x = a/d`, `y = b/d'` with `Rat.num`, `Rat.den`; `Rat.num_div_den`, or work with
  `x = p/q` via `Rat.mk'`...), obtaining integers with `A*A = 3*(B*B)`; then show `A = 0 ∧ B = 0` by strong
  induction on `A.natAbs + B.natAbs` (or on `B.natAbs`): `A*A ≡ 0 (mod 3)` forces `3 ∣ A` (case split `A % 3 = 0 ∨ 1 ∨ 2`
  with `Int.emod_emod_of_dvd`, `Int.mul_emod`, `omega` can do the case analysis on `A % 3` if you introduce
  `A = 3*k + r`), so `A = 3A'`, `3*A'*A' = B*B`, same argument for `B`, descent. Natural numbers may be easier:
  `private theorem absteig : ∀ n a b : Nat, a + b ≤ n → a*a = 3*(b*b) → a = 0 ∧ b = 0` by induction on n.
  For the mod-3 step on Nat: `a = 3*q + r` with `r < 3` (`Nat.div_add_mod`), `interval_cases`-style split by `omega`
  after expanding the square is not linear; instead prove `(a*a) % 3 = (a%3 * (a%3)) % 3` with `Nat.mul_mod` and then
  split `a % 3` into 0, 1, 2 (`have : a % 3 < 3 := Nat.mod_lt _ (by decide)`; `match`/`rcases` after `omega`-derived
  disjunction `a % 3 = 0 ∨ a % 3 = 1 ∨ a % 3 = 2`).
- from it: `n a = 0 → a = 0`, hence `a ≠ 0 → a * inv a = 1` (`Rat.div_def`, `Rat.mul_inv_cancel`), `inv 0 = 0`
  (`Rat.div_zero`/`Rat.inv_zero`; check what the class demands: `inv_zero`, `mul_inv_cancel`, `zero_ne_one`, `div_eq_mul_inv`,
  `zpow_*` ...).
- the four claims: `2 * h = 1` with `h = ⟨1/2, 0⟩` (numerals `(2 : Q3)` come from `OfNat` – define
  `instance : OfNat Q3 n := ⟨⟨n, 0⟩⟩` consistent with `natCast`, as the class requires `ofNat_eq_natCast`-style
  compatibility; check `Semiring`'s fields `ofNat`, `natCast`, `ofNat_succ`); `w * w = 3` with `w = ⟨0, 1⟩`;
  `(3 : Q3) ≠ 0` and `((n : Nat) : Q3) ≠ 0` for `n > 0`: first components `(3 : Rat) ≠ 0`, `((n : Nat) : Rat) ≠ 0`
  (`Rat.natCast_ne_zero`-style, or `by intro h; have := congrArg Q3.x h; ... omega`/`Rat.natCast_inj`).
  IMPORTANT: the statement's cast `((n : Nat) : F)` uses `Semiring.natCast` of YOUR instance (local instance
  attribute at the top of the file), so it unfolds to whatever you put in the `natCast` field.
This is a self-contained file (no imports). Budget your effort: get the structure of the instance right first with
`sorry`-free small lemmas; compile often.

## Gesamt.lean: `hauptsatz`
`obtain ⟨F, inst, h, w, h2, hw, h3, hchar⟩ := voraussetzungen_erfuellbar`, then
`refine ⟨F, inst, h, w, hchar, fun j => ?_⟩`, `obtain ⟨z1, z2, z3, z4⟩ := zaehlsatz h2 hw h3 j`,
`exact ⟨z1, z2, z3, z4, oktonionische_length j, fun t ht => alternativ_iff h2 hw hchar j t ht⟩` (adjust implicit
arguments; with `inst` as a local hypothesis use `letI := inst` or `@`-notation so that instance resolution finds
the `Field F`). Gesamt.lean imports Vorzeichen, Typ and Koerper; in your work directory the compiled skeleton
versions of those are available, so you can compile Gesamt.lean right away.
