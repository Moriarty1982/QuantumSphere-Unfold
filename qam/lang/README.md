# MML 2, stage 1: parser and type checker

A small, total language on top of QAM/MML/MMA. Concept and rules:
[`notes/qam_sprache/Entwurf_MML2_Programmiersprache.md`](../../notes/qam_sprache/Entwurf_MML2_Programmiersprache.md).

Stage 1 parses a program, checks it and compiles it to **static JSON-MML requests in the existing format**. It reads the
sealed boot kernel (`qam/boot/kernel_v*.json`, seal checked), the prediction registers (`qam/recipes/data/`) and the typed
frame maps (`qam/tools/research_mcp.DOMAINS`) read-only. It executes nothing and writes no store; the requests run through
MMA as before.

```sh
python -m qam.lang check qam/lang/examples/z3_copies.mml2
python -m qam.lang compile qam/lang/examples/z3_copies.mml2 --out build/mml2/z3
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json build/mml2/z3/z3_copies_001.json --summary
python -m unittest qam.lang.test_lang
```

Exit codes: 0 no error, 1 type errors, 2 syntax or file error. `compile` writes one file per request and `plan.json`
(statements with frame, status, inputs, kernel entries, seed numbers and blindness; requests; post-conditions; predictions).

## Language in brief

English keywords, German aliases (`modul`, `kern`, `setze`, `gemessen`, `sei`, `pruefe`, `sonst`, `wenn`, `dann`,
`fuer`, `sammle`, `alle`, `eines`, `zaehle`, `vorhersage`, …).

```text
module NAME version "1" kernel v5 [register v5.17.0];
frame M, T;
map J : M -> T from store:frame-map-exchange-J;      -- only maps the store registers, with their domains
assume c = kernel:r67.P;                             -- entry of the sealed kernel
measured p : Q@M = mess:phi +- 1/1000;               -- measured key of the kernel
fn twice(x: Q@F) -> Q@F { return 2 * x; }            -- pure, not recursive; F is a frame variable
let x : Q@M!conditional = given(twice(p), c) source "H15";
let r = readout "z3.copy-rule" { assignment: list[0, 1, 2], with: list[c] };
check r.status == continue else guard "message";
let n = for g in triples(0..2) count (g.0 + g.1 + g.2) mod 3 == 0;
independent y;
predict v of m_W = x criterion refuted_if |x - 80| > 0 at 3 sigma;
```

- Types `Q`, `Bool`, `Angle`, `Interval`, `approx`, `List`, `Receipt`, written `Base@Frame!status`.
- `given(value, premise, …)` lets a value rest on named premises; `with:` does the same for a readout and is not sent
  to MMA. `.status`, `.result`, `.args` read a receipt.
- `source "H15"` links a dependency row of the register; its `post_hoc` list marks the value as not blind.
- Builtins: `triples`, `pairs`, `tuples(list, n)`, `abs` (also `|x|`), `sqrt` (exact for rational squares), `len`.

## Checks (codes)

| Code | Rule |
|---|---|
| F1 | combine or compare values of different frames without `via`; the note says when the store has no typed map |
| F2 | a map that is not in the store, outside its registered domain, or applied to the wrong frame |
| S4 | a status annotation above the weakest part (no promotion) |
| I8 | `independent` on a value with inputs |
| K9 | `assume` of an entry missing from the sealed kernel or limited by `only_for`; kernel seal broken |
| M1 | `measured` with a key the kernel does not list |
| R12 | a prediction containing the measured value of its own quantity (backward determined) |
| R13 | a prediction against a published (frozen) register, or without a register |
| H12 | hint: a value or prediction is not blind (kernel `post_hoc` or register `post_hoc`) |
| L1, L2 | loop bounds not known at compile time; recursion (the language is total) |
| E1, E2 | readout arguments not static; effects other than `readout` (stage 1) |
| C1 | a `check` that is false at compile time |
| N1, N2, T1–T3 | names twice or undeclared, type and arity errors |
| W2, W3 | warnings: unknown register row; recipe unknown to the MMA adapter |

Status of kernel classes: postulate, setting, convention → `conditional`; reading, identification, fitted, placeholder
→ `reading`; cited theorem → `proved`. Measured → `computed` with input. A readout gives at most `computed`. A typed
frame map is `conditional`. Seed numbers come from `seed_map.json` (working state, to be confirmed by the author).

## Limits

- Bookkeeping only: no physics, units or truth of a map is checked. A passing program closes no open problem
  (OP1–OP5, C5, C6/T2 stay open).
- Stage 1 compiles static requests only (partial evaluation). Conditions on MMA results become post-conditions in the
  plan; evaluating them against the receipts is stage 4 (`RUN_PROGRAM`).
- The set premises a recipe reports at run time are not yet matched against the kernel by the compiler; name them
  with `with:`.
- `match`, `tape`, `qtape`, `search`, `.qam` export (stage 2) and code generation (stage 3) are not implemented.
- The parser is not verified.
