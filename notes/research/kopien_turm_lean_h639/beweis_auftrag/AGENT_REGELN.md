# Rules for the Lean proof agents (test H639)

## Goal
Each agent owns ONE Lean file in its own work directory `/tmp/leanwork/ag_<name>/QSFormal/Kopienturm/<File>.lean`.
The file contains target statements whose proofs are `sorry`. Replace every `sorry` by a real proof.
The statements are pre-registered (committed before any proof work): they are the experiment. Whether they can be
proven with unchanged wording is the result of the test.

## Hard rules
1. Do NOT change any target statement: everything from the word `theorem` up to `:= by` must stay exactly as it is
   (name, binders, hypotheses, conclusion, order). Doc comments stay too. If you are convinced a statement is false or
   unprovable as worded, do not "fix" it: leave its `sorry`, and report exactly why (with a counterexample or the
   missing hypothesis). That report is valuable.
2. You may add helper lemmas and helper definitions, but only as `private theorem` / `private def` (or `local`
   notation/macros) in your own file, placed before their use. Do not edit any other file. Do not edit `Grund.lean`.
   Do not add imports. Do not change `namespace`, `open`, or the existing `attribute`/`set_option` lines (you may add
   `set_option maxHeartbeats N in` / `set_option maxRecDepth N in` in front of single declarations, moderate values).
3. Forbidden everywhere: `sorry`, `admit`, `native_decide`, new `axiom`s, `unsafe`, `implemented_by`, `Lean.ofReduceBool`.
   Allowed: `decide`, `decide +kernel`, `grind`, `omega`, `simp`, `simp only`, `rfl`, `Classical.*`, `induction`, `cases`,
   `obtain`, `rcases`, `exact`, `calc`, `funext`, `congr`, `ext` etc. Final axioms may only be `propext`,
   `Classical.choice`, `Quot.sound`.
4. Lean core only (Lean 4.35.0, no Mathlib, no Std/Batteries import). Everything you need must come from `Init` or
   from the project files.
5. Never touch the git repository `/home/user/QuantumSphere-Unfold` except for READING
   `formal/QSFormal/Kopienturm.lean`. No commits, no pushes, no files written there.
6. Work only inside your own directory `/tmp/leanwork/ag_<name>/`. Scratch files there are fine.
7. Run at most ONE `lean` process at a time, always with `timeout` (see below). The machine has 4 cores and is shared
   with other agents. Keep the compile time of your final file moderate (aim: under 3 minutes; hard limit 8 minutes).
   If a proof makes compilation slow, restructure it (smaller lemmas, less `simp`, more targeted `grind`).
8. The word `sorry` must not occur anywhere in your final file, not even in a comment.

## How to compile
```
export PATH="/opt/lean/lean-4.35.0-linux/bin:$PATH"
cd /tmp/leanwork/ag_<name>
LEAN_PATH=/tmp/leanwork/ag_<name>/build timeout 900 \
  lean -o build/QSFormal/Kopienturm/<File>.olean QSFormal/Kopienturm/<File>.lean 2>&1 | head -80
```
Your own `build/` directory already holds a private copy of the compiled project: `QSFormal/Kopienturm.olean` (the existing file
`formal/QSFormal/Kopienturm.lean`) and the skeleton modules `QSFormal/Kopienturm/{Grund,Struktur,Vorzeichen,Algebra,Chi,
Komponenten,Tupel,Zaehlsatz,Typ,Koerper,Gesamt}.olean`. So every target statement of every OTHER file is available to you
as a theorem (its proof is someone else's job) as far as your file imports it. Use them freely; do not re-prove them.
Never recompile other modules and never write into `/tmp/leanwork/build` or `/tmp/leanwork/h639`.
The sources of all skeleton files are in `/tmp/leanwork/h639/QSFormal/Kopienturm/` (read-only; read `Grund.lean` first).
For fast iteration develop lemmas in a scratch file (e.g. `/tmp/leanwork/ag_<name>/S1.lean`, starting with the same
imports/`namespace`/`open` lines as your file) and run `LEAN_PATH=/tmp/leanwork/ag_<name>/build timeout 600 lean S1.lean`. Use `#check`, `#print`,
`#eval` to explore. Lean core sources for looking up lemma names: `/opt/lean/lean-4.35.0-linux/src/lean/Init/` (use grep).

## Background you need
- Read `/home/user/QuantumSphere-Unfold/formal/QSFormal/Kopienturm.lean` lines 1–570 (definitions `CD`, `add`, `sub`,
  `neg`, `conj`, `mul`, `smul`, `ofFn`, `basis`, `tensor`, `dirMul`, `kern`; classes `Gesetze`/`GesetzeR`; lemmas such as
  `smul_add'`, `smul_mul`, `neg_mul`, `tensor_add`, `conj_tensor`; the induction proofs `struktur` and `quadrat` are the
  best templates for inductions over the level) and lines 930–1050 (the `grind` idioms, section `Symbolisch`).
  NEVER print lines 726–855 of that file (a huge literal list).
- `CD α 0 = α`, `CD α (n+1) = CD α n × CD α n` (definitional, by structural recursion; `CD` is NOT reducible by default).
  All operations take the level as first explicit argument: `add n x y`, `mul n x y`, `smul n c x`, `null n`, ...
- Mathematical content (level n = k+3 = j+4, R = 2^j): elements of level k+3 are `tensor k p v` ("p ⊗ v", p an octonion
  = `CD F 3`, v a direction = `CD F k`); `dirMul` is the direction algebra M, `kern` is K;
  (p⊗v)(q⊗w) = im(pq)⊗M(v,w) + re(pq)·1⊗K(v,w) for imaginary octonions p, q. `chi` maps a direction of level j+1 to its
  2^j complex components, with chi(M(v,w)) = conj(chi v · chi w) componentwise.

## Proof hints that cost me time to find out
- `open Lean Grind` gives the classes `CommRing`, `Field` (= `Lean.Grind.CommRing/Field`) that `grind` understands.
  `grind` proves commutative-ring identities, also using hypotheses (equalities, disequalities `≠`, field inverses when
  the hypothesis `a ≠ 0` is in the context).
- Base cases and identities at a FIXED small level: destructure all coordinates
  (`obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p`), then `simp only [mul, add, sub, neg, conj, smul, ...,
  Prod.mk.injEq]` and finish with `grind` (often `refine ⟨?_, ...⟩ <;> grind` or `and_intros <;> grind`). This only works
  inside a section that makes `CD` reducible:
  ```
  section Fest
  set_option allowUnsafeReducibility true in
  attribute [local reducible] CD
  ...
  end Fest
  ```
  Without it `Prod.mk.injEq` does not fire on `CD F 3`. Do NOT put `HAdd.hAdd`, `HSub.hSub`, `Add.add`, `Sub.sub`,
  `HMul.hMul` into `simp only` (that destroys the ring structure for `grind`).
- Never write a literal `0`, `1`, `*`, `+` at type `CD F 0` (instance search fails on `CD F 0`). Write `(0 : F)`,
  `@Eq F p0 0`, `reO p = 0`, `(α := F)`; in proofs use `show` with the unfolded type or `exact foo (α := F) ..`.
- Inductions over the level: `induction k with | zero => ... | succ k ih => ...`, with the vectors universally
  quantified AFTER `k` so the hypothesis is general; in the step `obtain ⟨x1, x2⟩ := x`, then `show` the unfolded
  goal or `simp only [mul, dirMul, ...]`, rewrite with `ih`, and close the remaining linear rearrangement.
  To prove an equality of pairs without reducible `CD`: `show ((_, _) : CD F k × CD F k) = (_, _)` then
  `congr 1` / `Prod.ext` / `apply Prod.ext <;> ...`, or state helper lemmas componentwise.
- Linear identities between vectors of `CD F n` (rearranging `add`, `sub`, `neg`, `smul`, `null`, `tensor`, `basis`,
  with other terms as atoms): the tactic `cd_linear` from `Grund.lean` proves them over a `CommRing F`
  (it applies `koord_ext`, rewrites with the `koord_*` lemmas and calls `grind`). If hypotheses about vectors are needed,
  first turn them into coordinate facts (`have := congrArg (fun x => koord n x i) h`) or use `koord_ext` by hand.
- Coordinates: `koord n x i` (Grund.lean) with `koord_ext`, `koord_ext_block`, `koord_add/sub/neg/smul/null`,
  `koord_ofFn`, `koord_basis (α := F) n j i hi` (give `α` explicitly when used as a term, otherwise it defaults to Nat),
  `koord_tensor`, `koord_tensor_block`, `koord_mod`, `block_lt`. `koord 3 p 1 = p.1.1.2` etc. hold by `rfl`.
- `attribute [local instance] gesetzeR_von_ring` (Grund.lean) makes all lemmas of `Kopienturm.lean` that need
  `[GesetzeR α]`/`[Gesetze α]` (`smul_add'`, `smul_mul`, `tensor_add`, `conj_tensor`, `struktur`, ...) usable over any
  `CommRing F`. For `Int` the instance already exists.
- `conj_imag (p : CD F 3) (hp : reO p = 0) : conj 3 p = neg 3 p` (Grund.lean) gives the hypothesis of `conj_tensor`.
- The complex numbers `Cx F` (Grund.lean): `Cx.ext` (from `@[ext]`), the `@[simp]` rfl-lemmas `Cx.add_re`, `Cx.mul_im`
  ..., `Cx.quer`, `Cx.malI`, `Cx.malNegI`, `Cx.skal`, `Cx.betragQ`, `Cx.tw`. An identity in `Cx F`: `apply Cx.ext <;>
  simp only [Cx.add_re, ..., Cx.quer, Cx.tw, ...] <;> grind` (or `show` the components).
- To write `((n : Nat) : F)` a file needs `attribute [local instance] Semiring.natCast` (already present where needed).
  Cast lemmas live in `Lean.Grind.Semiring` (`natCast_add`, `natCast_mul`, `natCast_succ`, `natCast_zero`, `natCast_one`,
  `ofNat_eq_natCast`, `natCast_pow`? - grep `Init/Grind/Ring/Basic.lean`); `grind` can often do cast arithmetic itself.
- Deprecated in 4.35, do not use: `if_pos`, `if_neg`, `if_true`, `if_false`. Use `simp only [h, ↓reduceIte]`,
  `ite_true`, `ite_false`, or `split`.
- Nat bit lemmas in core (`Init/Data/Nat/Bitwise/Lemmas.lean`): `Nat.testBit_lt_two_pow`, `Nat.testBit_two_pow_add_eq`,
  `Nat.testBit_two_pow_add_gt`, `Nat.testBit_div_two_pow`, `Nat.testBit_mod_two_pow`, `Nat.eq_of_testBit_eq`,
  `Nat.testBit_or`, `Nat.testBit_xor`, `Nat.testBit_and`, `Nat.two_pow_add_eq_or_of_lt`, `Nat.ge_two_pow_of_testBit`.
- Lists: `List.Pairwise`, `List.Nodup` (= `Pairwise (· ≠ ·)`), `List.pairwise_map`, `List.pairwise_flatMap`,
  `List.length_flatMap`, `List.length_map`, `List.mem_flatMap`, `List.mem_map`, `List.length_erase_of_mem`,
  `List.map_flatMap`, `List.flatMap_map`, `List.filter_map`, `List.countP_append`, `List.range_succ` - grep the sources.
- `decide +kernel` is fine for closed finite statements; `#eval` is much faster for exploring.
- If `grind` fails on a big goal, split it: prove the needed algebraic identity as a separate small lemma about field
  elements (variables instead of big terms), then `rw`/`exact`.

## Deliverable
- Final file at `/tmp/leanwork/ag_<name>/QSFormal/Kopienturm/<File>.lean`, compiled with the command above with NO
  errors and NO `declaration uses sorry` warning (other linter warnings are tolerable but avoid them if cheap).
- Before finishing run this check and include its output in your report:
  `python3 /tmp/leanwork/pruefe_aussagen.py <File> /tmp/leanwork/ag_<name>/QSFormal/Kopienturm/<File>.lean`
  (compares every target statement with the pre-registered skeleton and scans for forbidden words).
- Report (short): for each target statement "proven" or "open" (with the precise obstacle), the compile time of the
  final file (`time`), helper lemmas you would recommend sharing, and anything suspicious you noticed in a statement.
  If you run out of ideas on one statement, finish all the others first, keep the file compiling (leave `sorry` only at
  the open statement) and report. Partial results are useful; a broken file is not.
