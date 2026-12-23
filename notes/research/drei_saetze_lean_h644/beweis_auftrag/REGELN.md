# Rules for the Lean proof agents (test H644)

## Goal
You own the target statements named in your task. They are Lean 4 theorems whose proofs are `sorry`. Replace each `sorry`
by a real proof. The statements are pre-registered (committed before any proof work): they are the experiment. Whether
they can be proven with unchanged wording is the result of the test. An honest "open, because ..." is a valid result;
a changed statement or a hidden `sorry` is not.

## Hard rules
1. Do NOT change any target statement: everything from the word `theorem` up to `:= by` stays exactly as it is (name,
   binders, hypotheses, conclusion, order), doc comments too. If you are convinced a statement is false or unprovable as
   worded, leave its `sorry` and report exactly why (counterexample or missing hypothesis).
2. You may add helper lemmas/definitions only as `private theorem` / `private def` / `private instance` (or `local`
   notation/macros) in your own file, placed before their use. Do not edit `Basis.lean` or any file of
   `QSFormal/Kopienturm/`. Do not add imports. Keep the `namespace`, `open` and `attribute` lines. You may add
   `set_option maxHeartbeats N in` / `set_option maxRecDepth N in` before single declarations (moderate values).
3. Forbidden: `sorry` (in the final proofs you claim), `admit`, `native_decide`, new `axiom`s, `unsafe`,
   `implemented_by`, `Lean.ofReduceBool`. Allowed: `decide`, `decide +kernel`, `grind`, `omega`, `simp`, `simp only`,
   `rfl`, `Classical.*`, `induction`, `cases`, `obtain`, `rcases`, `exact`, `calc`, `funext`, `congr`, etc. Final axioms
   may only be `propext`, `Classical.choice`, `Quot.sound`.
4. Lean core only (Lean 4.35.0, no Mathlib, no Std/Batteries). Everything comes from `Init` or the project files.
5. Never write into the git repository `/home/user/QuantumSphere-Unfold` (reading is fine). No commits, no pushes.
6. Work only inside your own directory `/tmp/h644/work/ag_<name>/`. Scratch files there are fine.
7. Run at most ONE `lean` process at a time, always with `timeout`. The machine has 4 cores and 15 GB RAM and is shared
   with four other agents. Keep the compile time of your final file moderate (aim under 4 minutes, hard limit 10).
8. Every statement of the OTHER agents (and every other statement of the skeleton, also those later in your own file
   that belong to someone else) is available to you as a theorem through the precompiled skeleton `.olean` files as far
   as your file imports it; inside your own file a statement can use the ones stated BEFORE it. Do not use a statement
   that comes later in the import/file order than the one you are proving (no circular arguments). Do not re-prove
   other agents' statements; if you need one that is not yet proven, just use it.

## How to compile
```
export PATH="/opt/lean/lean-4.35.0-linux/bin:$PATH"
cd /tmp/h644/work/ag_<name>
LEAN_PATH=/tmp/h644/work/ag_<name>/build timeout 900 \
  lean -o build/QSFormal/Turmsaetze/<File>.olean QSFormal/Turmsaetze/<File>.lean 2>&1 | head -80
```
`build/` is your private copy of the compiled project: `QSFormal/Kopienturm.olean`, `QSFormal/Kopienturm/*.olean`
(the existing, fully proven files Grund, Struktur, Vorzeichen, Algebra, Chi, Komponenten, Tupel, Zaehlsatz, Typ, Koerper,
Gesamt, Ergaenzung) and the skeleton modules `QSFormal/Turmsaetze/{Basis,Moreno,Automorphismen,Sorten,Erfuellbar}.olean`.
Import chain: Kopienturm → Grund → Struktur → {Vorzeichen, Algebra, Chi → Komponenten}, Tupel → Zaehlsatz → Typ → Basis →
Moreno → Automorphismen → Sorten → Erfuellbar. Sources: `/home/user/QuantumSphere-Unfold/formal/QSFormal/` (read
`Kopienturm/Grund.lean` and `Kopienturm/Struktur.lean` first; NEVER print lines 726-855 of `Kopienturm.lean`, a huge
literal list) and your own `QSFormal/Turmsaetze/`. For fast iteration develop lemmas in a scratch file (same import,
`namespace`, `open`, `attribute` lines) and run `LEAN_PATH=... timeout 600 lean S1.lean`. Use `#check`, `#print`,
`#eval`. Lean core sources for lemma names: `/opt/lean/lean-4.35.0-linux/src/lean/Init/` (grep).

## Background
- `CD α 0 = α`, `CD α (n+1) = CD α n × CD α n` (by structural recursion; `CD` is NOT reducible by default). All
  operations take the level first: `add n x y`, `sub`, `neg`, `conj`, `mul`, `smul n c x`, `null n`, `dot n x y`,
  `basis n i`, `koord n x i`. Product: `(a,b)(c,d) = (ac − conj(d) b, d a + b conj(c))`, `conj (a,b) = (conj a, −b)`.
- Existing proven lemmas you will want (grep the files): `eins_mul`, `mul_add_links`, `mul_add_rechts`, `smul_mul`,
  `neg_mul`, `mul_neg`, `conj_add`-like private ones in Struktur.lean (private: re-prove what you need), `struktur`,
  `quadrat`, `okt_alternativ` (Algebra.lean: the octonions over any commutative ring are alternative), `einb_mul`,
  `einb_bild`, `einb_inj`, `chi_loesung`, `chi_chiInv`, `loesung_gleichung`, `kopien_bijektion` (Ergaenzung.lean),
  coordinates `koord_ext`, `koord_add/sub/neg/smul/null/basis/tensor`, tactic `cd_linear` (proves linear identities
  between vectors of `CD F n` over a `CommRing F`, other terms as atoms).
- The mathematics is written out in the repository (LaTeX, English):
  Moreno: `notes/research/moreno_satz_h641/beweis_v5_r158.tex`;
  automorphisms: `notes/research/automorphismen_turm_h642/beweis_v5_r159.tex`;
  kinds: `notes/research/v5_r157_kopien_turm_sorten/rounds/v5_r157_round.tex` (Lemmas v5-r157.3 to 157.6, proof of part 2).
  The paper proofs are over the reals and sometimes use square roots, unit vectors, an orthonormal basis or "negative
  real multiple". Over `F` you only have: characteristic 0 (`hc`), `Formalreell F` (`dot n x x = 0 → x = null n`), `h`
  (= 1/2) and `w` (= √3). Replacements without square roots are sketched in
  `notes/research/drei_saetze_lean_h644/gegenlesen/leser_M_A.md` (section "For the later proofs" / end of the report):
  carry norms as scalars instead of normalising; "z₀³ real and z₀ ≠ 0 ⇒ z₀ is a real multiple of 1, ζ or ζ̄" via
  b(3a² − b²) = 0 with w² = 3; φ(u) = c·u with c² = 1; pure = {x : x² real, x not real} ∪ {0}; trace arguments via sums
  over the basis `basis n i` (a recursive sum over coordinates) instead of an orthonormal basis of a subspace.

## Proof hints that cost time to find out (Lean 4.35 core)
- `open Lean Grind` gives `CommRing`, `Field` (`Lean.Grind.*`) that `grind` understands. `grind` proves commutative-ring
  identities, also using hypotheses (equalities, `≠`, field inverses when `a ≠ 0` is in context).
- Identities at a FIXED small level: destructure all coordinates, `simp only [mul, add, sub, neg, conj, smul, ...,
  Prod.mk.injEq]`, finish with `grind` (`and_intros <;> grind`). This needs
  ```
  section Fest
  set_option allowUnsafeReducibility true in
  attribute [local reducible] CD
  ...
  end Fest
  ```
  Do NOT put `HAdd.hAdd`, `HSub.hSub`, `HMul.hMul` into `simp only`.
- Never write a literal `0`, `1`, `*`, `+` at type `CD F 0`; write `(0 : F)`, `@Eq F p0 0`, `(α := F)`.
- Inductions over the level: `induction n with | zero => ... | succ n ih => ...` with the vectors quantified AFTER `n`;
  in the step `obtain ⟨x1, x2⟩ := x`, then `show` the unfolded goal or `simp only [mul, dot, ...]`, rewrite with `ih`.
  To prove an equality of pairs without reducible `CD`: `show ((_, _) : CD F n × CD F n) = (_, _)`, then `congr 1` /
  `Prod.ext`. Scalars: at level 0, `dot 0 x y` is `x * y` etc. (use `show` to expose it, then `grind`).
- A very effective pattern: prove scalar identities (`dot`, `re0`) by induction with `grind` after exposing the
  recursion; prove vector identities by `cd_linear` when linear, by induction on the level when they involve `mul`.
- `attribute [local instance] gesetzeR_von_ring` makes lemmas of `Kopienturm.lean` needing `[GesetzeR α]`/`[Gesetze α]`
  usable over any `CommRing F`. `attribute [local instance] Semiring.natCast` allows `((n : Nat) : F)`; cast lemmas in
  `Lean.Grind.Semiring` (`natCast_add`, `natCast_mul`, `natCast_succ`, `natCast_zero`, `natCast_one`, ...).
- Deprecated in 4.35: `if_pos`, `if_neg`. Use `simp only [h, ↓reduceIte]` or `split`.
- `decide +kernel` for closed finite statements; `#eval` for exploring.
- If `grind` fails on a big goal: isolate the needed algebraic identity as a small lemma about field elements.
- Functions: equality of maps is always stated pointwise in the targets; `funext` is available if you need it.

## Deliverable
- Final file at `/tmp/h644/work/ag_<name>/QSFormal/Turmsaetze/<File>.lean`, compiling with the command above with no
  errors. Statements you could not prove keep `sorry` (the file must still compile); everything you claim as proven must
  not depend on a `sorry` of your own.
- Before finishing run and include the output in your report:
  `python3 /tmp/h644/work/pruefe.py /tmp/h644/work/geruest/<File>.lean /tmp/h644/work/ag_<name>/QSFormal/Turmsaetze/<File>.lean <your statement names>`
- Report (short): per target statement "proven" or "open" (precise obstacle); compile time (`time`); which statements of
  other agents you used; any place where the paper proof needed repair over `F` or had a gap or error (this is a main
  result of the test, be precise); anything suspicious in a statement.
- Work in stages and keep the file compiling at all times: finish easy statements first, save progress in the file after
  each proven statement. Partial results are valuable; a broken file is not.
