# Hints for Chi.lean (12 statements, over `{F : Type} [CommRing F]`)

`chi 0 v = ⟨v.1, v.2⟩`; `chi (j+1) v = (add j (chi j v.1) (komp Cx.malI j (chi j v.2)), sub j (chi j v.1) (komp Cx.malI j
(chi j v.2)))` where `v : CD F (j+2)` and `add j`, `sub j` act on tuples `CD (Cx F) j` of complex numbers.
- First build a small private toolbox for tuples of complex numbers: by induction on j, identities that hold in every
  component lift to tuples. E.g. `komp f j (add j z w) = add j (komp f j z) (komp f j w)` for additive f;
  `komp2 f j` in terms of components; and one general lifting lemma can save work:
  if `∀ z w : Cx F, f z w = g z w` then `komp2 f j = komp2 g j`; or prove each needed tuple identity by
  `induction j` + `Prod.ext` with the component identity proven by `Cx.ext` + `grind`.
  Complex identities needed (z, w, a, b, c, d : Cx F): `Cx.tw (a + malI b) (c + malI d) = tw a c - tw d b - malI (tw d a + tw b c)`
  in whatever exact form the recursion produces (`conj((a+ib)(c+id)) = conj(ac) - conj(bd) - i(conj(ad) + conj(bc))`),
  and the same with `-i`.
- `chi_add`, `chi_smul`: induction on j.
- `dirMul_eq_dagger`: induction on k: `mcMul (k+1) x y = (sub (mcMul x1 y1) (mcMul x2 y2), add (mcMul x1 y2) (mcMul x2 y1))`,
  `dagger (k+1) x = (dagger x1, neg (dagger x2))`, `dirMul (k+1) x y = (sub (M x1 y1) (M y2 x2), sub (neg (M y2 x1)) (M x2 y1))`.
  You need `mcMul` commutative (`mcMul k x y = mcMul k y x`, induction) and `dagger` additive/compatible with `neg`.
  (`dirMul_symm`, `dirMul_add` from Struktur.lean are available.)
- `chi_mcMul`: induction on j; base: `chi 0` of the bicomplex... careful, at j = 0 the vector is `v : CD F 1 = F × F`
  and `mcMul 1 v w = (v1 w1 - v2 w2, v1 w2 + v2 w1)`, i.e. complex multiplication. Step: with A = chi v.1, B = chi v.2,
  C = chi w.1, D = chi w.2: first half `(A + iB)(C + iD) = (AC - BD) + i(AD + BC)`, second half with `-i`.
- `chi_dagger`: induction; `chi (dagger x)`: first half `conj(A) + i·(-conj(B))`... check the exact recursion; note that
  `dagger` on the lowest level `CD F 1` is `(x1, -x2)`, i.e. complex conjugation.
- `chi_dirMul`: either directly by induction (like `chi_mcMul`), or from `dirMul_eq_dagger`, `chi_mcMul`, `chi_dagger`:
  `chi (dagger (mcMul v w)) = komp quer (komp2 (·*·) (chi v) (chi w)) = komp2 tw (chi v) (chi w)`.
- `chiInv_chi`, `chi_chiInv` (with `h2 : 2 * h = 1`): induction on j, using additivity of `chi`/`chiInv` and
  `komp (skal h)`; component identities like `skal h ((a + ib) + (a - ib)) = a` and
  `skal h (malNegI ((a + ib) - (a - ib))) = b` (grind with `h2`). For `chiInv_chi` you will want `chiInv` additive and
  homogeneous, or generalize the statement suitably (e.g. prove `chiInv h j (komp (skal c) j z) = smul (j+1) c (chiInv h j z)`).
- `chi_norm`: induction; `|a + ib|² + |a - ib|² = 2|a|² + 2|b|²` componentwise; needs `summe`/`komp betragQ` over
  `add`/`sub` of tuples - prove a combined lemma
  `summe j (komp betragQ j (add j A (komp malI j B))) + summe j (komp betragQ j (sub j A (komp malI j B)))
     = 2 * (summe j (komp betragQ j A) + summe j (komp betragQ j B))` by induction on j.
- `chi_stufe4/5/6`: fixed small levels: unfold (`chi`, `komp`, `add`, `sub`, `a4`, `b4`, `a5`, `b5`, `a6`, `b6`,
  `Cx.malI`), destructure v, `Cx.ext`/`Prod.ext`, `grind`. See section `Komponenten` of Kopienturm.lean (lines 887-911)
  for `a5 s v` etc.
