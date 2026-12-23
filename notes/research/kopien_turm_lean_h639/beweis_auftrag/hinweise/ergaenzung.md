# Hints for `Ergaenzung.lean` (13 open statements; 4 are already proven and must stay as they are)

All 84 statements of the other files are PROVEN and available (compiled in your `build/`). Their sources (with proofs,
good templates) are next to your file: `/tmp/leanwork/ag_ergaenzung/QSFormal/Kopienturm/*.lean` (read-only for you).
Private lemmas of those files are NOT accessible from your file: copy the pattern into a `private theorem` of your own
if you need one.

## Statement by statement

1. `kern_add_links`, `kern_add_rechts`, `kern_smul_links`, `kern_smul_rechts`:
   `kern (k+1) x y = (add k (kern k x.1 y.1) (kern k y.2 x.2), sub k (kern k y.2 x.1) (kern k x.2 y.1))`, level 0 is the
   product of `F`. Mirror `dirMul_add_beide` and `dirMul_smul_beide` in `Struktur.lean` (lines ~149-225): one private
   lemma proving left AND right additivity together by structural recursion (the step needs both, because the arguments
   swap sides), same for homogeneity. Finish each component with `cd_linear` after rewriting with the hypotheses.

2. `kreuz_im`: fixed level 3. Use the pattern "section with reducible `CD`, destructure both octonions into 8
   coordinates, `simp only [mul, sub, smul, add, neg, conj, imO, reO, ..., Prod.mk.injEq]`, then `grind`"
   (see `re_mul_imag` in `Struktur.lean` and `okt_alternativ` in `Algebra.lean` for working examples of exactly this).
   Turn `hp`, `hq` into facts about the first coordinates first. Alternative: `koord_ext` with the 8 coordinates.

3. `el_add`, `el_smul`: `el k v a p = add (k+3) (smul (k+3) a (basis (k+3) 0)) (tensor k p v)`. Try `unfold el` and
   `cd_linear` (as in `InO_skal`, `InO_add`, `InO_smul` in `Algebra.lean`, which prove the same kind of identity). If
   `cd_linear` does not see through `tensor k (add 3 p q) v`, use `koord_ext_block` with `koord_tensor_block`.

4. `einb_add`, `einb_smul`: `einb k u x = el k u (reO x) (imO x)`. Need `reO (add 3 x y) = reO x + reO y`,
   `imO (add 3 x y) = add 3 (imO x) (imO y)`, `reO (smul 3 c x) = c * reO x`, `imO (smul 3 c x) = smul 3 c (imO x)`
   (look for `reO_add`, `reO_smul`, `imO_add`, `imO_smul` in `Grund.lean` / `Algebra.lean`; if a lemma is private or
   missing, prove it privately: `rfl`, or destructure coordinates), then `el_add` / `el_smul`.

5. `kopien_nach_r`: with `L := (alle j).filter (fun t => anzahlNN j t = r)`.
   - length: `List.length_map` and `zaehlung_nach_r j r`.
   - `Nodup`: `alle_nodup j`, filter keeps `Nodup` (sublist), `loesung_inj h2 hw h3 h10 j` gives injectivity
     (`h10 : (1:F) ≠ 0` by `grind`). Copy the pattern of `loesungen_nodup` / `oktonionische_nodup` in `Zaehlsatz.lean`.
   - membership: first a private lemma by induction on `j`
     `summe (α := Nat) j (komp (fun z : Cx F => if z = ⟨0, 0⟩ then 0 else 1) j (komp (wert h w 1) j t)) = anzahlNN j t`
     (level 0: `cases t`, the values `wert h w 1 T4.eins = ⟨1, 0⟩`, `T4.om = ⟨-h, h*w⟩`-like are ≠ 0 because `1 ≠ 0` and
     `h ≠ 0` from `2 * h = 1`; look at the definition of `wert`, `gewicht`, `anzahlNN`, `summe`, `komp` in `Grund.lean`).
     Then `chi_loesung h2 j t : chi j (loesung h w μ j t) = komp (wert h w μ) j t`.
     (→) `u = loesung t`, `anzahlNN j t = r`: `loesung_gleichung h2 hw j t` with `μ = 1` and `smul (j+1) 1 x = x`
     (`cd_linear`, see the private `smul_eins` already in your file), and the private lemma.
     (←) case `u = null (j+1)`: `t := nullT j`; `loesung_null_iff h2 h10 j t`, `anzahlNN_null j t`; the count for
     `u = null` is `anzahlNN j (nullT j) = 0` by the private lemma, so `r = 0`.
     case `u ≠ null`: `(mem_loesungen h2 hw h3 h10 j u).2 ⟨hu, _⟩` gives `u ∈ loesungen h w 1 j`
     `= ((alle j).erase (nullT j)).map (loesung h w 1 j)`; so `u = loesung t` with `t ∈ alle j`
     (`List.mem_of_mem_erase`); the private lemma gives `anzahlNN j t = r`.
   The statement has an instance argument `[DecidableEq F]`; the `if z = ⟨0, 0⟩` uses the derived `DecidableEq (Cx F)`.
   If instance mismatch appears (`instDecidableEq...` vs. a classical instance), state private lemmas with the same
   `[DecidableEq F]` binder so the instances agree syntactically.

6. `iso_iff_gleiches_r`:
   (→) is exactly `iso_nur_gleiches_r h2 hw hchar j t t' ht ht' φ hadd hsm hmul hbild hinj hsurj`.
   (←) Let `u := loesung h w 1 j t`, `u' := loesung h w 1 j t'`; both `≠ null (j+1)` (`loesung_null_iff`).
   Define `φ` with classical choice, e.g.
   `φ x := if hx : InO (j+1) u x then el (j+1) u' (Classical.choose hx) (Classical.choose (Classical.choose_spec hx)) else x`
   (use `open Classical in` or `Classical.propDecidable` for the `if`; `InO k v x = ∃ a p, reO p = 0 ∧ x = el k v a p`).
   Key private lemma: for `reO p = 0`, `φ (el (j+1) u a p) = el (j+1) u' a p` (by `el_inj (j+1) u hu ...` applied to the
   chosen representation). Then: additivity by `el_add` (and `reO (add 3 p q) = 0`), homogeneity by `el_smul`,
   multiplicativity by `iso_gleiches_r h2 hw j t t' hr a b p q hp hq` (it gives ONE pair `(c, s)` with both products
   equal to `el … c s`), image by definition of `InO`, injectivity by `el_inj (j+1) u' hu' ...`, surjectivity directly.

7. `stern_z3`: `decide`.

8. `hauptsatz_voll`: `obtain ⟨F, inst, h, w, h2, hw, h3, hchar⟩ := voraussetzungen_erfuellbar`, then
   `refine ⟨F, inst, h, w, h2, hw, hchar, fun j => ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩⟩` and fill in:
   (1) `loesungen_length`/`loesungen_nodup` (or the first two parts of `zaehlsatz h2 hw h3 j`),
   (2) `kopien_bijektion h2 hw h3 j`, `eintrag_kopie h2 hw h3 j`,
   (3) `kopien_nach_r h2 hw h3 j r` (mind the binder `∀ [DecidableEq F] (r : Nat)`: `intro _ r` or `fun {_} r => …`),
   (4) `alternativ_iff h2 hw hchar j t ht`,
   (5) `einb_add`, `einb_smul`, and the three parts of `okt_kopie_iso h2 hw j t ht`,
   (6) `iso_iff_gleiches_r h2 hw hchar j t t' ht ht'`,
   (7) `produkt_tupel h2 hw j s t`.
   Look at the proof of `hauptsatz` in `Gesamt.lean` for the same pattern.
