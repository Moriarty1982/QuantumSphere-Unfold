# Hints for Komponenten.lean (8 statements)

Available from Chi.lean: `chi_add`, `chi_smul`, `chi_dirMul`, `chiInv_chi`, `chi_chiInv` (use them; `chi` is a bijection
with inverse `chiInv h` when `2 * h = 1`). From Kopienturm.lean: `Zulaessig`, `L4`, `L4_umkehr`, `zulaessig_von`
(lines 930-1030). `loesung h w μ j t = chiInv h j (komp (wert h w μ) j t)`.
- `abschluss_komponenten`: apply `chi` to both sides (injective by `chiInv_chi`: `congrArg (chiInv h j)`),
  `chi_dirMul`, `chi_smul`: the equation becomes `komp2 Cx.tw j z z = komp (Cx.skal μ) j z` for `z = chi j v`;
  then a tuple lemma by induction on j: `komp2 tw j z z = komp (skal μ) j z ↔ Alle (fun c => tw c c = skal μ c) j z`,
  and the component lemma `Cx.tw c c = Cx.skal μ c ↔ Zulaessig c.re c.im μ`: `tw c c = ⟨re² - im², -(2 re im)⟩`, so the
  equation is `a² - b² = μ a ∧ -(2ab) = μ b`; this is the content of `L4`/`L4_umkehr`/`zulaessig_von` in
  Kopienturm.lean - read their exact statements and reuse them (careful with the extra hypothesis `(4 : F) ≠ 0` in
  `L4_umkehr`: `2 * h = 1` gives `4 * (h * h) = 1`, hence `4 ≠ 0`; if the direction "Zulaessig → equation" needs no
  such hypothesis prove it directly with `grind`).
- `zulaessig_iff`: (→) case split of `Zulaessig`: `b = 0 ∧ a = 0` → `.null`; `b = 0 ∧ a = μ` → `.eins`;
  `2a = -μ ∧ 4b² = 3μ²`: then `a = -(h μ)` and `(b - h w μ)(b + h w μ) = 0` (uses `w*w = 3`, `2h = 1`), so `.om` or
  `.omq` (field: no zero divisors; give `grind` the factored equation). (←) four cases, `grind`.
- `wert_inj`: 16 cases (`cases s <;> cases t`), each either `rfl` or a contradiction from the `re`/`im` components using
  `μ ≠ 0`, `3 ≠ 0`, `2h = 1`, `w*w = 3` (e.g. `μ = -(h μ)` gives `3 h μ = 0`...; `h w μ = -(h w μ)` gives `w = 0`,
  contradiction with `w*w = 3 ≠ 0`). Get the component equations with `congrArg Cx.re`/`congrArg Cx.im` and `simp only [wert]`.
- `chi_loesung`: `chi_chiInv`. `loesung_gleichung`: apply `chiInv h j` to the tuple identity
  `komp2 tw j (komp (wert h w μ) j t) (komp (wert h w μ) j t) = komp (skal μ) j (komp (wert h w μ) j t)`
  (component fact: `tw (wert t) (wert t) = skal μ (wert t)` for the four values; uses `w*w = 3`, `2h = 1`), via
  `chi` injective: show `chi` of both sides agree (`chi_dirMul`, `chi_smul`, `chi_loesung`) then `chiInv_chi`.
- `dirMul_selbst_null`: `chi`: `tw c c = 0` in every component implies `c = 0` (from `a² - b² = 0`, `2ab = 0` in a
  field with `2h = 1`: then `a = 0 = b`; careful: `a² = b²` and `ab = 0` → `a = 0 ∨ b = 0` → both 0), then
  `v = chiInv (chi v) = chiInv 0 = null` (need `chi j (null (j+1))` = zero tuple and injectivity).
- `produktregel` (over `CommRing F`, with `h2`): with `z = chi u`, `z' = chi u'`: hypotheses say `tw z z = z`,
  `tw z' z' = z'` componentwise; claim `tw (tw z z') (tw z z') = tw z z'` componentwise: `conj(conj(zz')²) = (zz')² =
  z² z'² = conj(z) conj(z') = conj(z z')`. Component lemma over a commutative ring by `Cx.ext` + `grind`; lift to tuples
  by induction; transfer with `chi_dirMul` and injectivity (`chiInv_chi`).
- `produkt_tupel`: `chi` of both sides: `komp2 tw j (komp (wert h w 1) j s) (komp (wert h w 1) j t) =
  komp (wert h w 1) j (komp2 stern j s t)`; component fact `tw (wert h w 1 a) (wert h w 1 b) = wert h w 1 (stern a b)`
  for the 16 cases (`cases a <;> cases b`, `Cx.ext`, `grind` with `2h = 1`, `w*w = 3`); lift by induction on j.
