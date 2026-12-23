# Independent reading: `Moreno.lean` and `Automorphismen.lean` (test H644)

Compared with Theoremlet v5-r158.3 (A), (B), Lemmas v5-r158.4, 158.5; Theoremlet v5-r159.3 (A), (B), (C), Lemmas v5-r159.4, 159.6;
Lemma v5-r157.4 (Brown's maps). Reader: a model instance (Claude Opus 5.6), not a person. Nothing was proved in Lean.

**Result: 24 statements, none found false or wrong. 21 ok, 3 correct but too weak (`eps_psi_ordnung`, `aut_isometrie`, `aut_bahnen`).
Three gaps in the coverage of 159.3, all easy to close (G1–G3).**

## Table

| Lean theorem | renders | verdict |
|---|---|---|
| `adjungierte` | 158.4 (a) | ok (integer polynomial identity, so true over every commutative ring) |
| `flexibel` | 158.5 (a) | ok (same reason) |
| `assoz_antisymm` | 158.5 (b) | ok (same reason) |
| `moreno_hin` | 158.3 (A) ⇒ | ok; `3 ≤ n` is really needed (n = 2: `(e₁, e₂)` is alternative, but independent) |
| `moreno_rueck` | 158.3 (A) ⇐ | ok; `hn` not needed, harmless |
| `moreno_A` | 158.3 (A) | ok |
| `moreno_B` | 158.3 (B) | ok |
| `eps_aut` | 157.4 (b), ε | ok, all n ≥ 0, every characteristic |
| `psi_aut` | 157.4 (b), ψ | ok, all n ≥ 0 (n = 0: ψ = id; characteristic 3: w = 0 and ψ = id) |
| `eps_psi_relationen` | 157.4 (b), relations and conjugation | ok |
| `eps_psi_ordnung` | 157.4 (b), orders | too weak (minor): ε ≠ 1 also holds for n = 0, and ψ₁ = 1 is missing; `h3` is needed |
| `aut_isometrie` | 159.4 | too weak: inverse and "x alternative iff φ(x) alternative" are missing |
| `hebe_aut` | 157.4 (c) with 159.4 | ok |
| `hebe_vertauscht` | 159.3 (A), sentence 2 | ok, also without `h2`, `hw` |
| `aut_u` | 159.6, sentence 1 | ok; the rest of 159.6 is an intermediate step |
| `aut_zerlegung` | 159.3 (A), existence | ok, composition order ε^e ∘ ψ^c ∘ (g ⊕ g) as in the paper |
| `aut_eindeutig` | 159.3 (A), uniqueness | ok |
| `aut_produkt` | 159.3 (A), converse and product | ok, all n ≥ 0 |
| `s3_gruppe` | S₃ as data | ok (a non-commutative group on the 6 elements of `Bool × Fin 3` is S₃) |
| `aut_turm` | 159.3 (B), existence | ok; k = 0 is trivially true (φ = g, l = []), the paper has k ≥ 1 |
| `aut_turm_eindeutig` | 159.3 (B), uniqueness | ok, both length hypotheses are present and needed |
| `aut_turm_umkehr` | 159.3 (B), converse and commuting | ok |
| `sig_produkt` | 159.3 (B), Σ ≅ S₃^k (product) | ok, over every field with `h2`, `hw` |
| `aut_bahnen` | 159.3 (C) | true, but only one direction of (C): too weak (G1) |

## Is each statement true over F and not only over ℝ?

Yes. `Formalreell F` gives an ordering of F (Artin–Schreier), so F lies in a real closed field R′, and for fixed n the statements over ℝ
hold over R′ (Tarski). They descend to F:

- `AltEl` is linear in `y`, so it can be tested on the basis. `LinAbh` is a rank condition. Both are the same over F and R′.
- An automorphism over F extends to R′. In `φ = ε^e ψ^c (g ⊕ g)` the maps ε and ψ are defined over F (h, w ∈ F), hence so is g.
- If w is the negative root in the chosen ordering, ψ is replaced by ψ⁻¹. This only renames c.

`hc` follows from `hr`: in characteristic p a vector with p ones has `dot = 0`. It is redundant, not wrong.

The paper proofs do **not** carry over word for word. These steps need another argument over F:

1. 158.3 (B): |a| = |b| = 1 needs square roots. Keep N(a), N(b) as nonzero scalars and take `b − (⟨a,b⟩/N(a)) a`.
2. 158.6 and the end of (B): an orthonormal basis of H^⊥ need not exist over F. Instead use Σ_i N(a e_i) = 2ⁿ N(a), and, since L_a
   vanishes on H^⊥, Σ_i N(a e_i) = Σ_{h ∈ {1, a, ã, u}} N(ah)/N(h) = 4 N(a). Then (2ⁿ − 4) N(a) = 0, a contradiction in characteristic 0.
3. 159.4: "negative real multiple" uses the order. Replace it by: x ≠ 0 is pure iff x² ∈ F·1 and x ∉ F·1.
4. 159.7/159.8: z₀ = z/|z| needs a square root. Without normalising, z₀³ ∈ F·1 with z₀ = x + yu gives y(3x² − y²) = 0, so y = 0 or
   y = ±w x, and z₀ is a multiple of 1, ζ or ζ̄. The factor goes into g₀.
5. 159.6: φ(u) = βu with β² = 1 gives β = ±1 in every field.

Lemma 159.10 (spectral theorem) is not needed.

## Definitions in `Basis.lean`

All asked definitions mean what their comments say: `Rein`, `AltEl` (left alternative only, as in the paper), `LinAbh`, `IstAut`, `eps`,
`psi`, `hebe`, `s3Wirk`, `epsAuf`, `psiAuf`, `hebeAuf`, `sigAb`, `sigWirk`.

- `Rein` is "real part 0" only if 2 ≠ 0. That holds wherever it is used.
- `s3Mul`: ψ^c ε = ε ψ^(−c), so the sign of c flips iff e′ = 1. The code does this (`3 − s.2` is `−s.2` in `Fin 3`).
- `epsAuf t n`, `psiAuf t n` are the identity for t > n or t = 0. So list entries beyond length k act as the identity in `sigWirk`
  (`tEps`, `tPsi` do **not** behave like that for i > j). All statements here fix the length, so this has no effect.
- `sigAb` is applied with entry i at level i + 4, so length k covers exactly 4 ≤ t ≤ k + 3.

**Check by evaluation.** The three files compile (Lean 4.35.0, only `sorry` warnings). The actual definitions were evaluated over `Fin 13`
(h = 7, w = 4) at fixed test vectors, all without deviation:

- ε, ψ: relations, multiplicativity and conjugation for n = 0…5; ψ = id exactly at n = 0
- `s3Mul`: group laws, all cases; product rule of `aut_produkt` for n = 3, all 36 pairs, with two non-commuting octonion automorphisms
- `sig_produkt`: k = 2, all 1296 pairs; k = 3, 216 pairs; the 216 lists of length 3 give 216 different images
- `hebeAuf`: commutes with Σ and maps O_u by `g(p) ⊗ u`, one case each at k = 2
- index convention i ↔ i + 4; `adjungierte`, `flexibel`, `assoz_antisymm` for n = 0…5

This checks the conventions, not the theorems. `Fin 13` is not formally real.

## Findings, by severity

1. **`aut_bahnen`: only one inclusion of (C).** It says that every φ acts on the copies like some l ∈ Σ. "Kinds = orbits of the full group"
   also needs that every l is realised by an automorphism. That follows from `aut_turm_umkehr` with g = id, but needs `IstAut 3 id` and
   `hebeAuf id = id`, which are not stated. The word "also" in the comment therefore claims more than the statement. Suggested addition:

   ```lean
   theorem aut_sorten {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
       (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
       (k : Nat) (u v : CD F k) :
       (∃ φ : CD F (k+3) → CD F (k+3), IstAut (k+3) φ
           ∧ ∀ z, InO k v z ↔ ∃ x, InO k u x ∧ z = φ x)
         ↔ (∃ l : SigD, l.length = k
           ∧ ∀ z, InO k v z ↔ ∃ x, InO k u x ∧ z = sigWirk h w (k+3) l x)
   ```

2. **No product rule for the pairs (l, g) in (B).** `sig_produkt` treats Σ alone and `aut_turm_umkehr` the commuting. The rule
   `hebeAuf g ∘ hebeAuf g' = hebeAuf (g ∘ g')` is missing, so Aut(A_m) ≅ Aut(𝕆) × S₃^(m−3) is not stated. Suggested addition:

   ```lean
   theorem aut_turm_produkt {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
       (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
       (k : Nat) (l l' : SigD) (g g' : CD F 3 → CD F 3) (hl : l.length = k) (hl' : l'.length = k)
       (hg : IstAut 3 g) (hg' : IstAut 3 g') (x : CD F (k+3)) :
       sigWirk h w (k+3) l (hebeAuf g k (sigWirk h w (k+3) l' (hebeAuf g' k x)))
         = sigWirk h w (k+3) (List.zipWith s3Mul l l') (hebeAuf (fun y => g (g' y)) k x)
   ```

3. **`aut_isometrie` / `aut_produkt`: Aut(A_n) is nowhere shown to be a group.** Identity, composition and inverse are missing; the inverse
   is part of Lemma 159.4. `aut_produkt` uses `g ∘ g'` without saying that it is an automorphism. Suggested addition:

   ```lean
   theorem istAut_gruppe {F : Type} [Field F] (n : Nat) :
       IstAut n (fun x : CD F n => x)
         ∧ (∀ g g' : CD F n → CD F n, IstAut n g → IstAut n g' → IstAut n (fun x => g (g' x)))
         ∧ (∀ g : CD F n → CD F n, IstAut n g → ∃ g' : CD F n → CD F n, IstAut n g'
             ∧ (∀ x, g (g' x) = x) ∧ ∀ x, g' (g x) = x)
   ```

4. **`aut_isometrie`: "x is alternative iff φ(x) is" is missing** (last part of 159.4, used for 159.6). Suggested:
   `IstAut n φ → ∀ x, AltEl n x ↔ AltEl n (φ x)`. "Imaginary to imaginary" follows from the conjugation part.
5. **`eps_psi_ordnung`:** state `∃ x, eps n x ≠ x` without `hn`, and add `psi h w 0 x = x` (ψ₁ = 1).
6. **Cosmetic:** `hc` is redundant next to `hr`; `hn` is redundant in `moreno_rueck`.

The three suggested statements elaborate against the present files (with `sorry`).

## Gaps (not covered by the union of the 24 statements)

- **G1.** (C), direction "every element of Σ_n comes from an automorphism", and the statement on orbits itself (finding 1).
- **G2.** (B), the isomorphism Aut(A_m) ≅ Aut(𝕆) × S₃^(m−3): the joint product rule is missing (finding 2).
- **G3.** (A) and (B): the group structure of Aut (identity, composition, inverse; finding 3). With it, existence, uniqueness and
  `aut_produkt` together give Aut(A_{n+1}) ≅ Aut(A_n) × S₃.
- **G4 (wording).** Σ_n is defined in the paper as the group *generated* by the lifts, in Lean as the set of the products `sigWirk l`.
  Equality follows from `sig_produkt` and `s3_gruppe`, because each generator is the list with one non-trivial entry; it is not stated.
- **G5 (scope).** No instance for ℝ is given. The theorems over ℝ follow because ℝ meets the hypotheses, but this step is not in Lean.

Fully covered: 158.3 (A) and (B); in 159.3 "in exactly one way" (A and B) and "the lifts commute with ε and ψ" (A) and with Σ (B).
Not stated, but only intermediate steps: 158.4 (b), (c), 158.5 (c), 158.6–158.8, 159.5, the second half of 159.6, 159.7–159.10.
