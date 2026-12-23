# Independent reading S: `Sorten.lean`, `Erfuellbar.lean` against Theoremlet v5-r157.2

Reader: model instance (Claude Opus 5.6), 23 December 2026. No Lean was run and nothing was proved. The statements were read
against the LaTeX text. The definitions were also transcribed by hand into Python and tested with exact arithmetic modulo 13
(√3 = 4), 11 (√3 = 5) and 3 (√3 = 0); see "Numerical check". That check supports the reading and is not a proof.

**Result:** no statement is wrong and none was found to be possibly false. All conventions agree with the theorem. The findings
concern missing links and coverage, mainly that nothing says `sortenZahl` counts the kinds *of copies*.

## Table

| Lean theorem | renders | verdict |
|---|---|---|
| `auf_aut` | (1): the lifts are automorphisms of A_n, 1 ≤ t ≤ n | ok (without conjugation, F3) |
| `auf_relationen` | (1): ε² = 1, ψ³ = 1, εψε = ψ² (= ψ⁻¹) for the lifts | ok (without orders, F3) |
| `auf_vertauschen` | proof of (1)/(2), Lemma 157.5(a): lifts of different levels commute, here on all of A_n and from t = 1 | ok (stronger than the text) |
| `sorte_eps` | (2), formulas for ε₄ and ε_{b+3}, pointwise on the copy | ok; it renders (2), not the tensor formula of (1) (F4) |
| `sorte_psi` | (2), formulas for ψ₄ and ψ_{b+3}, pointwise on the copy | ok; same remark (F4) |
| `sorte_wirkung` | (2): every element of Σ_n maps copies to copies, with the action on tuples | ok |
| `tWirk_produkt` | (2): the action on tuples is an action of S₃^{j+1} | ok |
| `tWirk_treu` | (2): faithful | ok on tuples; the step to copies is not stated (F2) |
| `alleSig_zahl` | (2): 6^k elements | ok for the lists; the docstring claims more (F2) |
| `tWirk_r` | (3), last sentence | ok (also true for lists of any length) |
| `sorten_zahlen` | (4): N(4), N(5), N(6) = 1, 2, 7 | ok as numbers; too weak as a statement about kinds of copies (F1) |
| `inBahn_iff` | definition of the orbit relation on tuples | ok; does not reach `sortenZahl` (F1) |
| `turmsaetze_erfuellbar` | the hypotheses of the three theorems hold together in one field | ok |

## Conventions checked

- **Level and coordinate.** Lean index `i` is t = i+4, b = t−3 = i+1. The root split of `CD T4 (j+1)` comes from the last
  doubling, i_k with k = j+2, so b = j+2 and i = j+1. This is the test `i = j + 1` in `tEps` and `tPsi`. For i = 0 no split is
  selected (b = 1, σ₁ = 1), as it should be.
- **Half of a split.** `chi` has χ(v) + iχ(v′) in the first half, so the first half is σ_b = +1. `tPsi` multiplies it by
  ω̄ = ω^{−1} and the second half by ω = ω^{+1}, which is ω^{−σ_b}.
- **i = 0.** `tPsi` multiplies every leaf by ω̄. `tEps` swaps at every split and conjugates at the leaf: conj(z_{−σ}).
- **i ≥ 1, `tEps`.** Swap at one split only, no conjugation: z_{τ_bσ}.
- **Order.** `sigAb` and `tAb` have the same recursion: per entry first ψ^c, then ε^e; the first list entry acts last. The
  order between entries does not matter, as different levels commute.
- **Group law.** ε^e ψ^c ε^{e′} ψ^{c′} = ε^{e+e′} ψ^{±c+c′}, with minus exactly if e′ = 1. In `Fin 3` the literal `3` is 0, so
  `3 - s.2 + t.2` is −c + c′. With l acting after l′, `List.zipWith s3Mul l l'` is right.

## Degenerate cases

- **j = 0:** Σ₄ = S₃ acts on {0, 1, ω, ω̄}; faithful, one nonzero orbit. All statements hold.
- **t the zero tuple:** `loesung` = 0, `einb` gives Re(x)·1, which both generators fix. `sorte_*` hold.
- **i > j:** `tEps j i` ends in a conjugation at the leaves, although `epsAuf (i+4)` is then the identity. So `sorte_eps` and
  `sorte_psi` would be false without `hi : i ≤ j`; the hypothesis is present. In `sorte_wirkung` the length hypothesis does it.
- **Longer lists:** `tWirk_treu` and `sorte_wirkung` would be false without the length hypotheses
  (j = 0: `[(false,0),(true,0)]` acts on tuples like `[(true,0)]`). They are present. `tWirk_r` needs none.
- **t > n in `epsAuf`, `psiAuf`:** the definitions give the identity; `htn` excludes the case. `ht : 1 ≤ t` is needed only to
  match the text. For t = 1, ψ₁ = 1, consistent with all statements.
- **Characteristic 3:** `h2`, `hw` allow it (w = 0, ω = 1 in F). All pointwise statements still hold. Only statements that
  recover the tuple from the copy, or that say ψ ≠ 1, need `(3 : F) ≠ 0`.

## Do `inBahn`, `vertreter`, `sortenZahl` compute the number of orbits?

Yes.

- `inBahn j y z` runs through `alleSig (j+1)`, that is all 6^{j+1} elements.
- The relation is reflexive (list of `(false,0)`), and symmetric and transitive by `tWirk_produkt` and the inverses in
  `s3_gruppe`. So filtering by `inBahn j y ·` removes exactly the orbit of `y`; without symmetry the result could depend on the
  order of the list.
- **Fuel:** each step uses one unit and removes at least one element. The start list has 4^(2^j) − 1 elements, so 4^(2^j) is
  enough.
- The zero tuple is its own orbit and is filtered out at the start.
- The transcription gives 1, 2, 7 for j = 0, 1, 2.

None of this is stated in Lean, see F1.

## Findings, by severity

**F1. `sorten_zahlen` / `sortenZahl`: no statement says what the number counts (coverage, medium).**
`inBahn_iff` covers only the orbit test. Two links are missing: (a) `vertreter` with its fuel yields exactly one tuple per
orbit; (b) an orbit on tuples is a kind of *copies* (orbit of the sets O_u under Σ_n). Without them "1, 2 and 7 kinds" rests on
reading the definitions. Suggested:

```lean
theorem inBahn_aequivalenz (j : Nat) :
    (∀ y : CD T4 j, inBahn j y y = true)
      ∧ (∀ y z : CD T4 j, inBahn j y z = true → inBahn j z y = true)
      ∧ (∀ x y z : CD T4 j, inBahn j x y = true → inBahn j y z = true → inBahn j x z = true)

theorem sortenZahl_korrekt (j : Nat) :
    ∃ L : List (CD T4 j), L.length = sortenZahl j
      ∧ (∀ y ∈ L, y ≠ nullT j)
      ∧ L.Pairwise (fun y z => inBahn j y z = false)
      ∧ ∀ z : CD T4 j, z ≠ nullT j → ∃ y ∈ L, inBahn j y z = true

theorem sorte_iff {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (t t' : CD T4 j) (ht : t ≠ nullT j) (ht' : t' ≠ nullT j) :
    inBahn j t t' = true ↔ ∃ l : SigD, l.length = j + 1 ∧ ∀ z : CD F (j+1+3),
      InO (j+1) (loesung h w 1 j t') z
        ↔ ∃ x : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l x
```

`sorte_iff` follows on paper from `sorte_wirkung`, `inBahn_iff`, `einb_bild` and the uniqueness in `kopien_bijektion`.

**F2. `tWirk_treu`, `alleSig_zahl`: faithfulness and order are stated for lists, not for Σ_n acting on the copies (coverage,
medium).** The theorem says that Σ_n acts faithfully *on the copies* and has order 6^k. `tWirk_treu` is about tuples;
`alleSig_zahl` counts lists, while its docstring says "`Σ_{j+4}` hat `6^{j+1}` Elemente". That different lists give different
maps of A_n follows from `aut_turm_eindeutig` (g = g′ = id), but only under `hc` and `hr`; with `(3 : F) ≠ 0` it already follows
from `sorte_wirkung`, `loesung_inj` and `tWirk_treu`. Suggested, setwise and hence the strongest form:

```lean
theorem sorte_treu {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (l l' : SigD) (hl : l.length = j + 1) (hl' : l'.length = j + 1)
    (hgl : ∀ t : CD T4 j, t ≠ nullT j → ∀ z : CD F (j+1+3),
      (∃ x, InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l x)
        ↔ (∃ x, InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l' x)) : l = l'
```

At least change the docstring of `alleSig_zahl` to "the data of Σ".

**F3. `auf_aut`, `auf_relationen`: conjugation and orders of the lifts are missing (coverage, low).** Part (1) also says that
the lifts commute with the conjugation and have orders 2 and 3 (t ≥ 2). `eps_psi_relationen` and `eps_psi_ordnung` in
`Automorphismen.lean` cover only the unlifted maps (t = n). For the lifts, conjugation follows from `aut_isometrie` only under
`hc`, `hr`. Suggested (`h3` is needed: in characteristic 3, ψ = 1):

```lean
theorem auf_konj {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) (x : CD F n) :
    epsAuf t n (conj n x) = conj n (epsAuf t n x)
      ∧ psiAuf h w t n (conj n x) = conj n (psiAuf h w t n x)

theorem auf_ordnung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) :
    (∃ x : CD F n, epsAuf t n x ≠ x) ∧ (2 ≤ t → ∃ x : CD F n, psiAuf h w t n x ≠ x)
```

**F4. `sorte_eps`, `sorte_psi`: docstring "Teile (1) und (2)" is too broad (coverage, low).** Part (1) gives the formula for
p ⊗ v with *every* v ∈ ℂ_k, with κ_b and ζ̄_b. The Lean statements cover only v = an idempotent. The general case follows by
linearity, since the idempotents span, but that is not stated. Suggested, with i_b ↔ `basis k (2^i)`, b = i+1:

```lean
def kappa [Neg F] : (k : Nat) → Nat → CD F k → CD F k
  | 0, _, v => v
  | k+1, i, v => if i = k then (v.1, neg k v.2) else (kappa k i v.1, kappa k i v.2)

theorem auf_tensor {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (k i : Nat) (hi : i < k) (p : CD F 3) (hp : reO p = 0) (v : CD F k) :
    epsAuf (i+4) (k+3) (tensor k p v) = tensor k p (kappa k i v)
      ∧ psiAuf h w (i+4) (k+3) (tensor k p v)
        = tensor k p (mcMul k (sub k (smul k (-h) (basis k 0)) (smul k (h*w) (basis k (2^i)))) v)
```

Otherwise change the docstrings to "Teil (2)".

**F5. `tWirk_r`: the docstring also claims that the zero tuple is preserved (cosmetic).** It is not in the statement, but it
follows at once from `anzahlNN_null`. No change needed.

**F6. `turmsaetze_erfuellbar` (remark).** Correct and not vacuous; ℚ(√3) is a witness. The theorems of `Sorten.lean` use only
`h2` and `hw`. That ℝ itself satisfies the hypotheses is not stated (Lean core has no ℝ) and should be said in words.

## Gaps in parts (1) and (2), beyond the declared omissions

1. Lifts commute with the conjugation (F3).
2. Orders 2 and 3 of the lifts, and ψ₁ = 1 (F3).
3. The formulas p ⊗ κ_b(v) and p ⊗ ζ̄_b v for general v (F4).
4. Commuting with g ⊗ 1 for g ∈ G₂: not in `Sorten.lean`, but covered by `aut_turm_umkehr` for every automorphism g of the
   octonions, under `hc` and `hr`.
5. The group Γ_k of the maps γ(s, τ, A), its order 6^k and Σ_n ≅ Γ_k: not formalised. It belongs to part (2) and is not in the
   list of declared omissions, so it should be added there (or formalised).
6. Faithfulness on the copies and |Σ_n| = 6^k as a group of maps (F2).
7. Σ_n is defined as the group *generated* by the lifts. In Lean it is the family `sigWirk l`. Closure under products
   (`sig_produkt`) and inverses (`s3_gruppe`) is covered; that every generator is some `sigWirk l`, so that both groups agree,
   is not stated. It holds by unfolding: the list with one entry `(true,0)` or `(false,1)` at place i. With `sig_produkt` and
   `aut_turm_eindeutig` this gives Σ_n ≅ S₃^k.

## Numerical check

Python transcription of the definitions, exact arithmetic modulo 13, 11 and 3, random elements:

- `auf_aut` (multiplicativity), conjugation, `auf_relationen`, `auf_vertauschen` for all 1 ≤ t, t′ ≤ n ≤ 5: no deviation.
- `sorte_eps`, `sorte_psi` for all i ≤ j and all tuples for j ≤ 2, and 200 random tuples for j = 3: no deviation.
- `tWirk_produkt`: 3000 random triples for each j ≤ 2; `tWirk_treu`: 6^{j+1} different maps for j ≤ 2; orbits 1, 2, 7.
- The suggested `auf_tensor` for k ≤ 4 and all i < k: no deviation.

Not checked by machine: that the suggested Lean statements elaborate, `sorte_iff`, `sorte_treu`, and anything for general j or n.
