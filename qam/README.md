# QAM — frame interfaces and checks for research records

## QAM, MML and MMA in practice

**QAM** declares the mathematical objects, frames, premises, guards and
provenance. **MML** specifies a bounded request against that context.
**MMA** applies the available checks and runs the supported instruction,
returning `continue`, `guard` or `reject`. The local adapter stores the
request and its MMA receipt in SQLite with a SHA-512 receipt identifier.
[Framework interface](../scripts/qsc_audit/FRAMEWORK_INTERFACE.md) ·
[Run an MML request](#mml-requests-and-mma-receipts)

| Tool | Role | Entry point |
|---|---|---|
| LaTeX | Declares and checks document-level QAM records, exports `.qam` files and displays generated MMA receipt fragments. | [QAM package](tex/qam.sty) · [Receipt display](#latex-display-of-mma-readouts) |
| Lean | Checks exported records, including premise links, status, inputs and frame changes. The checker has record-level soundness theorems. | [Lean checker](#checking-the-exported-record-in-lean) |
| Qiskit | Simulates explicitly encoded circuits and readouts. Its statevector calculations also provide a numerical cross-check for the two-qubit processor. | [QAM simulator](#optional-qiskit-simulation) · [Processor checks](examples/coprocessor/check.py) |
| Wolfram Language | Computes reference tape traces and checks selected processor outputs independently using exact gate matrices. | [Tape example](examples/zuse_machine/machine.wls) · [Exact two-qubit check](examples/coprocessor/wolfram/qstep2_exakt.wl) |
| SystemVerilog | Implements the binary tape-machine comparison and the exact two-qubit processor. The processor runs a bounded instruction tape and can enforce a local phase guard. | [Tape-machine comparison](examples/zuse_machine/hdl/README.md) · [Quantum instruction tapes](#execute-a-two-qubit-instruction-tape) |

## Frame-local physics and ordinary notation

`qam/tex/qam-physics.sty` implements declared physics profiles and scoped default
contexts on top of the existing QAM record. A profile assigns an interpretation
to ordinary mathematical formulas in one declared frame. It does not derive
that physics from QAM or silently extend it to other frames.

```latex
\usepackage{amsmath}
\usepackage[export]{qam}
\usepackage{qam-physics}

\qamframe{ART}\qamframe{QM}
\qamprofile{gr}{ART}{L_{\rm ART}}{conditional}
  {Classical GR with Lorentz metric and Levi-Civita connection, SI units}
\qamprofile{qm}{QM}{L_{\rm QM}}{conditional}
  {Schrodinger QM with a specified Hilbert space and Hamiltonian}

\begin{qamcontext}{gr}
\[
\qamformula{einstein}{conditional}
  {G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G_{\rm N}}{c^4}T_{\mu\nu}}
\]
\begin{qamcontext}{qm}
\[
\qamformula{schrodinger}{conditional}
  {i\hbar\frac{\partial}{\partial t}|\psi(t)\rangle=\hat H|\psi(t)\rangle}
\]
\end{qamcontext} % the ART default is restored
\end{qamcontext}
```

The equations print in their ordinary notation inside their exact profile.
`\qamphys{einstein}` reuses a stored formula. Outside its profile it automatically
shows both left roles, `ART` and the declared language `L_ART`, around the ordinary
formula. `\qamphys*{einstein}` always shows them, including inside the default
context. Nesting restores the outer context; it never relabels old records.

| Command | Meaning |
|---|---|
| `\qamprofile{key}{frame}{language}{status}{interpretation}` | Declare one immutable interpretation profile; the frame must already exist and cannot be `*`. |
| `\begin{qamcontext}{profile} ... \end{qamcontext}` | Choose a scoped default profile for ordinary-looking formulas. |
| `\qamformula[premises]{key}{status}{ordinary TeX}` | Register and display a formula in that context, with the profile and any extra premises retained as dependencies. |
| `\qamphys{key}` / `\qamphys*{key}` | Display an existing formula with automatic / always explicit left roles. |
| `\qamphysconvert{key}{status}{map}{source}{target-profile}{target-formula}` | Explicitly transport through a declared map and provide the target interpretation. This always prints explicit roles. |

No GR-to-QM transition is supplied by the example. A transition must have the
declared source and target frames; its target formula must be explicitly supplied.
The new record depends on both the transported source and the target profile.
Profiles within the same named frame are still distinct: the formula API refuses
an implicit mixture of their premises. Use an explicit declared self-frame map
and target interpretation if such a comparison is intended.

Formula/profile identifiers start with an ASCII letter and use letters, digits,
hyphens or underscores. `qphys-profile-...` and `qphys-transfer-...` are internal
record keys and must not be redeclared. Interpretation text and formulas cannot
contain literal semicolons, which delimit the existing `.qam` record format.
Ordinary TeX math commands such as `\;` are not literal semicolon tokens.

**Export and status.** With `export`, the unchanged `.qam` format contains an
explicit frame, language/profile in the statement, and the original formula TeX.
The profile is a hashed premise, so changing the interpretation or formula changes
the record hash. Extra inputs remain tracked. `conditional` in the example marks
an imported model/profile assumption, not a claim that QAM has disproved established
physics. Authors assign the appropriate status to each statement; translation never
raises it. Formula registration records an interpretation and declared dependencies,
not a machine-verified mathematical derivation of its contents.

**Actual checking scope.** The new package checks context, profile identity, source/
target frames, duplicate declarations and inherited status/provenance. Its commands
do not commit invalid records even in `mode=warning`. The ordinary formula is an
unexpanded TeX payload, not an executable CAS expression: Einstein tensors, units,
operator domains, physical laws and the truth of a transition are not automatically
verified. Existing low-level `\qamclaim`/`\qamderive` remain available with their
original frame-level checking; they do not gain a profile checker by being loaded
alongside this package. The existing Lean checker validates the resulting record
dependencies and frame links; it does not interpret the physical formula/profile.

Complete example: [`examples/physics.tex`](examples/physics.tex). It exercises ART,
QM, nested defaults, explicit notation and standalone reuse. The test suite also
checks an explicit transition with a different target formula; this is an
illustrative declared map, not a GR/QM theory.

```sh
python3 qam/tex/tests/run_tests.py
# Retain compiler logs, PDFs and exported records for inspection:
python3 qam/tex/tests/run_tests.py --output-dir build/qam-tests
```

The runner is cross-platform and uses the installed `pdflatex`. If `pdftotext` is
available, it also checks the rendered implicit/explicit roles and nested context
restoration. CI installs it. These are software tests, not physical hypothesis tests.

## Existing record checks

The base QAM package implements typed bookkeeping checks for long research records, written with or without language models.
It is independent of the Quantum Sphaera project, which only serves as its first case study.

It catches three kinds of error:

| error | rule | TeX (`qam.sty`) | Lean (`QAM.Provenance`, `QAM.QamFile`) |
|---|---|---|---|
| **promotion**: a conditional or computed statement treated as proved | a conclusion has at most the status of its weakest premise | error on `\qamderive` / `\qamconvert` | `no_promotion`, `checked_no_promotion_record`, `checked_proved_record` |
| **input read as result**: a value put in by hand later cited as derived | every claim carries the inputs it rests on; none is lost or invented | error on `\qamindependent` | `independent_iff`, `checked_inputs_record`, `checked_independent_record`, `checked_inputs_sourced` |
| **frame mixing**: quantities of different frames compared or combined | combine and compare only within a frame; change frame only through a declared map | error on `\qamderive` / `\qamcompare` / `\qamconvert` | `frames_declared`, `no_maps_same_frame` |

In addition the TeX package refuses keys, frames and maps that are used before they are declared or declared twice (the record is
append-only). The frame `*` is convention-free (a number or theorem valid in every convention fits every frame), and
`\qamcompose{K}{G}{H}` declares the composite of two maps. Spaces in premise lists are ignored (`{a, b}` = `{a,b}`).

**Division of labour.** `qam.sty` applies the rules while compiling; `qamcheck` (Lean, verified checker, unverified parser) applies the
same rules again to the exported file and checks the hash links; `qamhash.py` recomputes the hashes. Lean does not compute the hash (MD5 or SHA-512).

**Limits.** Only what is declared is checked. A claim declared `proved` without premises is accepted as such. A fitted value declared
again under a new name is not recognised. Frames are names; several convention axes need frames of their own with maps between them.

Status order: `open < reading < conditional < computed < proved`.

## TeX package

```latex
\usepackage{qam}                 % errors stop the compiler
% \usepackage[mode=warning]{qam} % warnings only

\qamframe{M} \qamframe{T}
\qammap{G}{M}{T}                         % declared comparison map from M to T
\qaminput{gamma}{M}{computed}            % a value put in by hand
\qamclaim{thm}{M}{proved}                % a premise without inputs
\qamderive{beta}{computed}{gamma,thm}    % ok; \qamderive{beta}{proved}{...} would stop
\qamconvert{betaT}{conditional}{G}{beta} % into frame T
\qamcompare{betaT}{obs}                  % only within one frame
\qamindependent{lemma}                   % stops if lemma rests on an input
\qamshow{beta}                           % prints [computed | frame M | inputs: gamma]
```

Example error:

```
! Package qam Error: Promotion: `beta' is declared `proved', but its weakest
(qam)                premise `gamma' is only `conditional'.
```

## Generated QAM notation

The declarations contain everything the QAM notation needs, so the package writes it. The optional first argument is the symbol:

```latex
\qammap[G]{G}{M}{T}
\qaminput[\gamma]{gamma}{M}{computed}
\qamclaim[\kappa]{counting}{M}{proved}
\qamderive[\beta]{beta}{computed}{gamma,counting}
\qamconvert[\beta']{betaT}{conditional}{G}{beta}

\qam{gamma}   % ^M γ := R(w_γ), w_γ = ⟨6, γ⟩ [computed]
\qam{beta}    % ^M β ⇐ ^M γ, ^M κ, W = {w_γ} [computed]
\qam{betaT}   % ^T β' = ^T_M G ^M β, W = {w_γ} [conditional]
\qam*{beta}   % without status tag
\qamledger    % table of all claims in declaration order
```

With `\usepackage[export]{qam}` every claim is also written to `\jobname.qam`, one line per claim, e.g.
`beta := derive(gamma,counting); frame M; status computed; inputs {gamma}`.

## Checking the exported record in Lean

`qam/lean/QAM/QamFile.lean` reads a `.qam` file and checks every line against the record before it; Lean proves what a
successful check means (`derive_sound`, `convert_sound`, `indep_sound`, `compare_sound`, `checked_no_promotion`, `checked_indep`).
Run it with

```
cd qam/lean && lake build && lake exe qamcheck ../examples/example.qam
```

Examples in `qam/examples/`: `example.tex`/`.qam` must pass; `bad_*.qam` must be rejected. Four of them come from documents compiled
with `mode=warning`, one (`bad_inputs.qam`, an input deleted by hand) cannot be produced by TeX at all. Only the checker is verified,
not the parser that reads the text lines.

## Hash chain from the starting thesis

`\qamthesis[\tau]{thesis}{M}{conditional}{statement}` declares the thesis a paper starts from. Every claim gets a hash of
`kind;key;frame;status;inputs;sources;statement` (MD5 or SHA-512, see below), where *sources* are the hashes of its premises. A derived claim therefore names the exact
versions of what it was derived from; change one word of the thesis and every hash below it changes, while independent claims keep theirs
(example: `qam/examples/thesis.tex`). `\qamhash{k}` prints a short hash, `\qamledger` shows a hash column and the record hash.

Checked independently of TeX:
- `python3 qam/tools/qamhash.py verify FILE.qam` recomputes every hash and the record hash (and the hash of the source, if present);
- `qamcheck` (Lean) verifies the links: sources are exactly the recorded hashes of the premises, no hash twice
  (`link_derive_sound`, `link_convert_sound`, `link_leaf_sound`);
- `qamhash.py manifest FILE.qam OUT.json FILES...` writes SHA-256 sums of source, PDF and record for a release.

Equal hashes mean equal records, not true ones. MD5 guards against accidental change; the SHA-256 manifest is the check for a release.

**Hash algorithm (since 24 Dec 2026).** A record with the header line `% hash sha512` uses SHA-512 (128 hex digits) for every claim
hash and the record hash; a record without that line is MD5 (32 hex digits) and stays valid as it is. MD5 is broken for collisions,
so a record whose integrity should also hold against deliberate change uses SHA-512. New records are written with SHA-512 by
`htest_record` (H tests), `prediction_register` (registers after v5.16.0) and `qam.lang` (MML 2 export); `qam.sty` keeps MD5 by default
(pdfTeX has no SHA-512) and writes SHA-512 with `\usepackage[hash=sha512]{qam}` under LuaLaTeX (`qam/tex/qam-hash.lua`).
Published records (release folders, registers v5.6.0–v5.16.0, existing research records) keep their MD5 hashes. Transition:
`python3 qam/tools/qamhash.py migrate OLD.qam [NEW.qam]` rewrites a verified MD5 record with SHA-512 and keeps every old hash as a line
`% legacy md5 KEY HASH` (and `% legacy-record md5 HASH`); `verify` recomputes the MD5 chain from the same claims, so an old hash cited
elsewhere still resolves to exactly this content. The readout database and the MCP server accept claim hashes of both lengths.

The checks run in a single pass because every claim must be declared before it is used. Tests: `sh qam/tex/tests/run_tests.sh`
(workflow `qam-tex.yml`). Requires LaTeX 2022-06 or later.

## Lean

`qam/lean/` is a standalone Lake package that uses the Lean core only (no Mathlib, builds in seconds):
`QAM/Provenance.lean` states the rules for derivation trees; `QAM/QamFile.lean` is the checker for exported records. Its record-level
theorems hold for every record the checker accepts, at any distance along the premises: `checked_good` (an invariant of the whole
record), `checked_no_promotion_record`, `checked_proved_record`, `checked_inputs_record`, `checked_independent_record`,
`checked_inputs_sourced`. Workflow: `qam-lean.yml`.
The older modules `QSFormal.QAM`, `Store`, `StoreProgress`, `Route` and `Models` formalize the object kinds and the store machine;
see the methods paper in `paper/qam/`.

License: CC BY 4.0.

## Optional Qiskit simulation

From the repository root:

```sh
python -m pip install -r qam/simulation/requirements.txt
python -m qam.examples.area_qiskit
```

Use `qam.simulation.Basis(frame, labels)` to declare the QAM interpretation
of the computational basis. Labels must be unique and hashable. Use a
power-of-two basis size and model any padding states explicitly.
`basis.prepare(label)` prepares one basis state. Apply a Qiskit circuit with
`state.evolve(circuit)`. For a frame transition, declare the output basis
with `state.evolve(circuit, target=target_basis)` and supply the circuit
implementing the proposed map.

Use `state.readout(frame, observable)` to obtain probabilities grouped by the
output of a diagonal observable. For a mixed readout, the observable
function implements the model's selector and aggregation on each basis label.
A rotated measurement can be represented by applying its basis-change
circuit before readout. The simulator checks frame labels and dimensions.
The model author supplies the interpretation and justification of the circuit.

## Exact inverse search for spin readouts

From the repository root, run the OP1 example with Python's standard library:

```sh
python -m qam.tools.spin_readout_search --max-twice-spin 3
```

Supply custom counting weights to `sector_effects(weights)` and
`axis_effect(weights)` from `qam.tools.spin_readout_search`. Keys are
nonnegative integer labels `2j`, with one copy of each listed irrep.
Values are integers or fractions. The solver reports effects forced by
trace zero or full dimension and the unique rotation-invariant scalar
effect on each listed sector, assuming the effect preserves spin sectors.

The single-axis search assumes a shared function of `2m` alone. Within
each parity, the magnetic label sets are nested. The required trace
increment must lie between zero and the number of newly admitted labels.
This condition is also sufficient: the solver distributes the increment
evenly among those new labels. It returns an exact rational witness or
the first conflicting pair. Omitted sectors impose no constraints.
These checks establish representability in the selected access model.
A native QAM transition or measurement instrument requires its own
dynamical justification.

## Local QAM index and readout cache

From the repository root:

```sh
python -m qam.tools.readout_db index
python -m qam.tools.readout_db find einstein
python -m qam.tools.spin_readout_search --cache build/qam.sqlite3
```

The generated database is local to the workspace. The index reads existing
QAM exports in `qam/`, `notes/research/`, and `build/qam-records/`.
Pass explicit directories after `index` to replace that scope. Indexing
rebuilds the claim table and preserves the cache. The index verifies claim
and record hashes and checks available source files, allowing an exact LF
hash match for CRLF checkouts. This is a provenance check. Semantic checks
remain with the QAM checkers.

The spin example stores structured results with exact rational strings.
The key includes the readout ID, frame, counting inputs, method and solver
source digest. A repeated request reuses the stored result. Other callers
can use `cached_readout` and supply all dependencies in the request key,
including formula and premise hashes when their computation uses those
records. The spin example currently uses a Python recipe. Indexed TeX
statements are searchable provenance records and require an explicit
executable recipe to become callable readouts.

### MML requests and MMA receipts

The database CLI reuses the existing framework interpreter for supported
MML requests. From the repository root:

```powershell
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json scripts/qsc_audit/examples/framework_export_request.json
python -m qam.tools.readout_db mma-status
```

The interpreter evaluates the declared context and guards. SQLite stores
the request and the complete MMA receipt, including context hash and
source fingerprints. An insert trigger counts distinct receipts by
`continue`, `guard`, or `reject`. Repeating the same receipt does not
increase the count. Rebuilding the formula index preserves both the
receipts and the calculation cache.

SQLite has no stored procedure language. The Python adapter runs MML
explicitly, and the trigger only updates the receipt counters. The
supported MML instructions and their guard semantics are those of the
existing framework interface. The numerical spin readout continues to use
its separate cache recipe.

### Execute a declared tape machine

The MMA database adapter accepts the MML instruction `RUN_TAPE`.
Its `program` argument names a QAM `operator` carrying a deterministic
binary transition table. Its `initial` argument names a QAM `state`
carrying the tape, head position and control state. Context, request and
object guards, and any linked QAM premises, are checked before execution.

```powershell
python -m qam.tools.readout_db mma qam/examples/zuse_machine/mma_context.json qam/examples/zuse_machine/run_tape_mml.json --summary
python -m qam.tools.readout_db receipts --instruction RUN_TAPE
python -m qam.tools.readout_db receipt RECEIPT_HASH --replay --summary
```

`mode` is `fixed` or `grow`. Growth appends a blank at the right edge.
`max_steps` and `max_cells` bound the run to at most 1024 transitions
and cells. Setting `trace` to `true` saves each visited configuration in
the full receipt. The tape's stop reason is reported separately from
MMA's guard decision. See the [reference example](examples/zuse_machine/README.md)
for the input format and stop reasons.

### Two-qubit processor and its local guard

`qstep2_guarded` is the SystemVerilog entry point for the optional exact
phase check on one encoded spinor cell. With `phase_guard_en` set on a
command, the core requires the `q1 = 0` encoding and
`Im(conj(alpha) * beta) > 0` on the stored amplitudes of `00` and `01`.
If the check blocks a recognised command, status `guard` (1) latches until
load or reset. The coefficients, exponent and completed-gate count are
preserved. `qstep2` keeps the phase check disabled.
[Processor interface and simulation](examples/coprocessor/README.md#phasen-guard-für-eine-spinorzelle)

The phase predicate belongs to the finite spinor-cell model. Its derivation from
the Companion's spinor transport remains open.

### Execute a two-qubit instruction tape

The local MMA adapter accepts `RUN_QTAPE`. The request names a QAM operator
carrying up to 64 instructions and supplies `max_steps` and `trace`.
Set `arguments.backend` to `hdl` to execute the SystemVerilog controller in
Icarus Verilog. The default `software` executor uses exact Python arithmetic.
A run starts in the two-qubit state `00` with 16-bit coefficients.
The receipt records the tape head, completed steps, stop reason and exact
final state. `MEASURE` projects onto an explicitly selected outcome and
preserves the exact, unnormalised state. `JUMP_IF` uses the last outcome
to select the next tape cell. A null projection or jump without a published
outcome returns `guard`. [Measurement-and-jump example](examples/coprocessor/run_qtape_measure_1.json)

An enabled phase check or an arithmetic overflow can stop a command
with `guard`. An unsupported opcode stops it with `reject`.
The last committed state is returned in both cases.

```sh
python -m qam.tools.readout_db mma qam/examples/coprocessor/mma_context.json qam/examples/coprocessor/run_qtape_negative_phase.json --summary
python -m qam.tools.readout_db mma qam/examples/coprocessor/mma_context.json qam/examples/coprocessor/run_qtape_hdl.json --summary
python -m qam.tools.readout_db receipts --instruction RUN_QTAPE
python -m qam.tools.readout_db receipt RECEIPT_HASH --replay --summary
```

Both example requests stop at the phase guard and exit with code 1.
The summary identifies the requested backend. A full HDL receipt records
the source hashes of the HDL execution path. With `trace: true`, its
initial and committed states come from the simulator. Replay uses the
stored backend. Missing or failed simulator tools cause an execution error
with code 2. Receipt storage requires a completed execution or a QAM
decision. [Tape format and test](examples/coprocessor/README.md#quantenbefehlsband-und-mma-beleg)

### Run an MML 2 program and an HC/OP word

The adapter accepts `RUN_PROGRAM` (an MML 2 program as `arguments.source`) and `RUN_HCOP` (an HC/OP word as
`arguments.route_tag` and `arguments.steps`, Companion section 15). `RUN_PROGRAM` executes every request of the
compiled plan as a stored step and evaluates the program's checks and `match` dispatches against the real step
receipts; replay reproduces the program receipt bit for bit. `RUN_HCOP` applies the bind/split/frontier rule to exact
D values, keeps route tag and entry flag, and never fills the certificate register. Details:
[`lang/README.md`](lang/README.md#stage-4-run_program-and-the-hcop-executor-run_hcop).

```sh
python -m qam.lang run qam/lang/examples/run/ok_run.mml2
python -m qam.tools.readout_db receipts --instruction RUN_PROGRAM
```

### Bounded readout recipes

The database adapter also accepts the bounded MML instruction `READOUT`:

```powershell
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/examples/spin_readout_mml.json
```

The allowlisted recipe `op1.spin-counting-effects` takes frame M or T and
an integer maximum `2j` from 1 to 200. The existing interpreter checks
the request envelope and guards before the adapter uses the cache or
runs the solver. The receipt includes the structured result and cache
identity, including the context hash and implementation versions.
`continue` means the recipe executed successfully, including when it
returns a mathematical obstruction in the selected access model.
The standalone framework interpreter retains its original instruction set.

The database also supports `em.gram-boost-range` for the fixed Lab
preparation and boost declared in `examples/gram_range_mml.json`.

```sh
python -m qam.tools.readout_db index
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/examples/gram_range_mml.json
```

Edit `a` and `b` to supply a closed measurement interval, using integers
or fractions with up to seven digits per numerator and denominator.
Omit both to use the full admissible interval `[-1,1]`.
The recipe automatically links the hash of the conditional analytic rule
in `examples/gram-range-rule.qam`. This hand-authored record points to the
derivation in `gram-boost.tex` and can be indexed directly. A missing rule
or premise guards execution. SQLite follows transitive premise hashes
with a recursive query, checks the interval, and computes exact integer
numerators and denominators. The adapter reduces the fractions and
stores the result and premise trace in the MMA receipt.

The rule catalog and its requirements can be queried before execution.

```sh
python -m qam.tools.readout_db rules boosted-gram-range --have preparation:E2x-B-unit-yz --have boost:z:1/4
```

Add `--have measurement:B-dot-ey-interval` to mark the optional measurement
as available. SQLite matches these declarations against the required and
optional entries. `ready_for_validation` means all required declarations
are present and the rule itself is indexed. MMA checks the concrete values
and the full premise chain at execution.

SQLite materializes the claim-to-premise edges and indexes both directions.
Opening an older database in writable mode backfills the edges from its
existing claims. Reindexing refreshes the edges in the same transaction as
the claim index.

```sh
python -m qam.tools.readout_db --read-only premises 7C36EDC97D94E61FF80542EC521D2BC9
python -m qam.tools.readout_db --read-only impact BE014772A536438E3767BBAE3EBC7AE5
python -m qam.tools.readout_db --read-only chains boosted-gram-range
```

`impact` lists current downstream claims and receipts that recorded the
queried hash as a resolved or missing premise. Explicit corrections are
recorded with `register-replacement OLD_HASH NEW_HASH --reason "reason"`.
Reindexing preserves those links and the original receipts.

`chains` matches declared output quantities to downstream requirements
and suggests paths of two to five rules. These are catalog suggestions.
Execution still requires value, frame and premise checks. The Gram rule
currently has no downstream rule registered in the catalog.

## Marked ring transport

Use `op1.marked-ring-pair-search` for a freely chosen list of 1 to 28
unordered source and target pairs on labels 0 through 7. MMA checks all
eight-point permutations, reports the exact count and returns up to eight
examples. If the count is zero, the receipt identifies the first constraint
that eliminates all remaining candidates and shows a permutation that
satisfied the preceding constraints, together with its actual pair image.
Constraint indices start at zero. The receipt records the request hash and
any explicitly supplied QAM premise hashes. The result concerns finite
permutations. Transport in the two-ring model uses the separate synthesis recipe.

```sh
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/examples/marked_ring_pair_search_mml.json --summary
```

Run up to 64 independent pair requests with unique IDs against one context:

```sh
python -m qam.tools.readout_db mma-batch scripts/qsc_audit/examples/framework_context.json qam/examples/marked_ring_pair_batch_mml.json --workers 2
```

The batch accepts 1 to 4 worker processes. The parent reads the premise
traces before starting the workers and stores the ordinary MMA receipts
in one SQLite transaction after all workers return. Standard output
contains a hashed report with entries in request order. Each entry includes
the ordinary receipt hash and diagnostics. A guarded or rejected request
appears in the report and makes the command exit with code 1. A valid request
with zero matching permutations counts as a completed calculation. Existing
receipt tools, including MCP, can retrieve the individual receipts by hash.
MMA stores the report and its original batch input in the same transaction
as the individual receipts. Retrieve and verify both by report hash with
`python -m qam.tools.readout_db --read-only batch-report REPORT_HASH`.
Reports from before this change can be stored by running their batches again.
Use `python -m qam.tools.readout_db --read-only batch-reports` to find
recent report hashes. Repeating an identical run retains the existing report
and its original position in the list.
Filter by exact request ID with `--request-id` and by MMA status with
`--status`. If both are given, one entry must match both filters.
Use `python -m qam.tools.readout_db --read-only replay-batch REPORT_HASH`
to recompute the stored batch with its saved context and the current
indexed premises. Replay returns the new report hash and changed fields
per request, without writing new receipts or reports. A changed receipt
hash alone can reflect an adapter change even when the result agrees.
Use `python -m qam.tools.readout_db --read-only compare-batches OLD_HASH NEW_HASH`
to compare two stored reports. It verifies their hashes and matches entries
by request ID, including IDs added to or removed from the batch. It also
reports whether the batch input, context and request order match.
Use `python -m qam.tools.readout_db --read-only audit-batch REPORT_HASH`
to verify the saved context and individual receipt links and check blocked
entries against their declared predecessors. The audit exits with code 1
if it finds inconsistent or missing links. It performs no replay.

An optional top-level `depends_on` maps request IDs to lists of predecessor
IDs, for example `"depends_on": {"second": ["first"]}`. MMA validates the
graph before starting. A ready request can start as soon as its own
predecessors finish and a worker is free, even while another branch runs.
A predecessor with a guard, rejection or blocked status prevents
execution of its dependents. The report lists them as `blocked` with
`blocked_by`, and the command exits with code 1. Blocked entries have no
individual receipt. Dependencies control scheduling and do not supply new
arguments or mathematical premises.
Use `"requires_match": {"second": ["first"]}` alongside `depends_on`
when `second` should run only if `first` finds at least one candidate.
Every ID in a match requirement must also be a declared predecessor.
A zero-candidate result remains a completed calculation, and only
dependents requiring a match are blocked by that result.

Run the pair batch regression checks from the repository root:

```sh
python -m unittest discover -s scripts/qsc_audit/tests -p test_qam_pair_batch.py
```

To synthesize candidates from a prefix of shifted adjacent pair constraints:

```sh
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/examples/marked_ring_synthesis_mml.json --summary
```

Set `pair_count` from one to seven. MMA derives the fixed point images,
counts all completions and returns up to eight examples. A unique
candidate also gets the explicit composition of the declared two-ring
model layers in the full receipt. The model route is built in and its
native exchange requirements remain open, so the receipt stays guarded.
An optional `singlet_blocks` argument partitions the 16 endpoint labels
(left 0–7, right 8–15) into even blocks with independent singlet constraints.
The full receipt checks each layer and the composition separately and
gives an input pair whose images land in different blocks on failure.
Set `enumerate_singlet_blocks` to true to list all invariant partitions
once the rotation is unique. The full receipt marks the partitions that
admit every left singlet input with the fixed right alternating reference.
For the parallel-frame singlet model, `edge_holonomies` accepts eight
unit quaternions in traversal order as lists of four rational strings
`[scalar, i, j, k]`. The full receipt computes the ordered product,
checks whether it is central and gives the singlet witness probability.
It separately checks the case where all edge matrices are given in an
already fixed common spin frame. In that case all matrices must agree up
to sign, and the receipt gives a pair witness if they do not.
The parallel-frame recovery entry distinguishes direct transport, zero
singlet return and conditional amplification. If the singlet amplitude
has magnitude at least one half, it gives the exact ancilla amplitude and
the nine-forward-step model plan. These are conditional model resources.
For noncentral holonomy the receipt also lists the fixed-pair alternative:
two initial forward steps followed by seven swaps at `[0,1]`, with a
forward step between swaps. This plan works even at zero singlet return
and needs access to intermediate states outside the singlet.
With an assumed first parity axis `z`, the receipt also checks whether the
loop supplies a second axis. The triplet overlap is the squared axis
overlap. When reported, `one_test_weights` are probabilities for a coherent
test using identity and the indicated powers of the forward and inverse
products of the two parity reflections, following the first parity filter.
The rational recurrence searches through power 32 and reports when a
larger power is required.
These inputs are declared model transports.

Query `readout_db rules marked-ring-transport-certificate` for the
conditional OP1 model certificate. On eight spin-half points let (W)
be the global singlet, (R) the ring rotation and (P_i) the adjacent
pair singlet projector. If a unitary candidate (U) preserves both
pair outcomes at the next edge for each of the seven adjacent generators,
then (P_{i+1}U|_W=UP_i|_W). Thus (R^\dagger U|_W) intertwines the
permutation action generated by (I-2P_i). The Schur-Weyl decomposition
contains the singlet permutation representation exactly once, so this
intertwiner is a common phase times the inclusion of (W).

The MMA executor checks declared point permutations exactly. Distinct
pairs define distinct projectors on the singlet space: a product of
singlet pairs can contain the first pair while splitting the second
across two singlets. It then accepts the first pair with probability
one and the second with probability one quarter.

Run the indexed example with:

```sh
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/examples/marked_ring_mml.json
```

The optional `last_spin_pauli` field applies a declared Pauli after the
permutation to the image of input point 7. The receipt separates the
first six pair conditions from the seventh Yes test. For the ideal
permutation with a nonidentity Pauli, the first six pass and the seventh
fails. A native
marked-step operator still requires a separate derivation.

## LaTeX display of MMA readouts

Load `qam-readout` and use `\qamreadout{path/to/result.tex}` to include a
generated MMA receipt fragment. Generate the fragment before compilation
from the repository root:

```powershell
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/examples/spin_readout_mml.json --tex-output build/qam-records/spin-readout-result.tex
$env:TEXINPUTS = 'qam/tex;'
pdflatex -output-directory=build/qam-records qam/examples/spin_readout_mml.tex
```

The Python step checks guards and runs the allowlisted recipe or loads
its cached result. The fragment shows the outcome, the result or reasons
for blocking it, and the SHA-512 receipt identifier. A missing fragment
produces a LaTeX warning and a visible placeholder. Regenerate the fragment
after changing the context or request. LaTeX reads the generated fragment
without invoking Python or SQLite. Use fragments generated by the adapter
or from a trusted source.

To retrieve the original MML request and MMA receipt from the hash printed
in the document, use:

```powershell
python -m qam.tools.readout_db receipt <SHA-512> --tex-output build/qam-records/spin-readout-restored.tex
```

The command accepts the hash as one string or in the printed groups.
It checks the stored receipt and request hashes before returning them.
The optional fragment export is available for READOUT receipts and uses
the recorded result without rerunning the recipe. Hash verification
checks the stored records, while recomputation checks the current model.

New MMA runs also store a deduplicated context snapshot. To rerun a stored
request against that exact context with the current implementation, use
`python -m qam.tools.readout_db receipt HASH --replay`. Replay bypasses the
result cache and reports separately whether the receipt and its result
match. A changed implementation hash may change the receipt even when
the result is identical. Older receipts without a saved context can still
be retrieved. They need a context snapshot before they can be replayed.

### Trace an argument from an MMA receipt

A READOUT request may include a top-level `premises` array of QAM claim
hashes. Build the index before executing such a request. MMA follows
the recorded source hashes recursively and snapshots the claims in
dependency order in the receipt. Each entry keeps its statement, status,
frame and source location. A missing premise returns `guard` and prevents
recipe execution. The hashes also enter the calculation cache identity.

```powershell
python -m qam.tools.readout_db index
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/examples/spin_readout_mml.json
python -m qam.tools.readout_db receipt HASH --trace --replay
```

The trace is bound to the receipt hash and remains available after
reindexing. Replay uses the saved premise snapshot. The trace contains
declared dependencies and preserves their status. For example, the
OP1 request links the counting rule with status `reading`. The recorded
relationship does not turn that assumption into a proof.

### Bounded route search

```powershell
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/examples/spin_route_mml.json
```

`SEARCH_ROUTE` explores a fixed OP1 operation catalogue up to the requested
step and spin limits. It records excluded paths and their reasons alongside
candidate routes and their missing guards. Its receipt identifies the
operation catalogue and exact axis solver by their implementation hashes.
The example returns `guard` (exit code 1) because no route passes without an
open native assumption. The stored receipt can be retrieved and replayed
as above. The catalogue is a finite model; declared true guards do not
establish a physical operation.

`SEARCH_ROUTE` also accepts top-level `premises`. Run the index command
before using the OP1 example with its linked counting rule. A missing
premise blocks the search. The saved premise snapshot is available through
`receipt HASH --trace` and is reused for replay even if the index changes.

With `rotation_angles`, SEARCH_ROUTE can generate new routes from
declared spin rotations. Supported angles are 90, 180 and 360 degrees.
The construction takes the coherent axis mean, computes its normalized
SU(2) character exactly on each admitted spin and tests whether the target
character is unique. Successful candidates add a rotation, mean and
spectral-filter step. Failed candidates retain their colliding spins.
The OP1 example uses a three-step limit and tests all three angles.
Native access to the gravitational rotation, the coherent mean and the
spectral filter are three separate guards.

Generated rotation routes report a sufficient finite axis quadrature for
the spin cutoff: equally spaced azimuths and Gauss-Legendre heights.
The OP1 example needs 18 weighted rotations. This describes the exact
operator average on the declared carrier. Coherent execution remains a guard.

When both 90 and 360 degrees are declared, the OP1 example also generates
a four-step route through the half-integer sector. The preliminary
parity step has its own coherent-control guard. The route appears when
the reduced spectrum has no target collision and the prefilter removes
at least one distinct competing eigenvalue.

An optional `channel` object in SEARCH_ROUTE checks necessary multipoint
conditions using declared input, output and environment dimensions.
It reports the ceiling of the input/output dimension ratio and, in exact
area mode, checks for the obstruction from noninteger residuals below one
and a neutral environment with positive gap at least one. The test is
separate from the single-puncture route search. Passing both checks does
not certify a channel or compute the declared dimensions.

For exact area fibers, SEARCH_ROUTE can also derive the channel dimensions
from `"channel": {"exact_fiber_units": 8, "environment_dimension": 1}`.
It enumerates Pell spin species and counts ordered lists by area and
magnetic weight. Weight zero minus weight one gives the SU(2) singlet
dimension. The model accepts even area indices from 2 to 100 and uses
no point quotient. The example derives 15 input and 14 output singlets.

The exact fiber option accepts `"point_quotient": "cyclic"` or
`"point_quotient": "dihedral"` for up to 64 area units. The solver averages
singlet traces over permutations at each list length. It projects onto
the trivial point character, so it differs from a quotient twisted by
the phase of a separate right singlet. Empty carriers are reported
explicitly. At eight units both quotients give four input and three
minimal-spin singlets.

For a separate right singlet made of one auxiliary doublet per point,
add `"right_singlet_phase": true` alongside the point quotient. This
retains even list lengths, for which the right singlet of the two
alternating groups has character `(-1)^(points/2 * shift)` (and the
analogous reflection character). The left spin list may contain higher
spins. The character belongs to the declared auxiliary doublets, not
to a derived right carrier of the mixed list.

Use `"right_singlet_phase": "actual"` to put the actual point spins
on the right as well. This mode retains even lists with equal maximal
spin sums on alternating groups and computes the group-swap character
from that common spin. It remains an explicit model assumption.
With the dihedral quotient the dimensions are 4 to 3 at eight units
and 182 to 65 at sixteen units.

Channel checks also report an exact rational upper bound for selective
success on a uniform input. They use the declared environment dimension
as an upper bound on the number of Kraus operators in the Ja branch.
This dimension bound can overestimate success when some exact area
residuals have no allowed environment eigenvalue.

For a declared exact window, `channel.area_sectors` can map each
residual label to its `input_dimension` and `environment_dimension`.
Use `"0"` for the exact target area. Other labels denote distinct
nonzero residuals below one. The solver sums accepted dimensions
sector by sector and reports the sum of required environment dimensions.
The labels and multiplicities are declarations, not a computed spectrum.

For small exact window examples use
`"channel": {"window_units": 8, "window_width": "1/2", "environment_dimension": 2}`.
The solver counts ordered SU(2) singlets without a point quotient by default.
Full window enumeration supports even starts from 2 to 10 and rational
widths below one. It keeps exact radical labels and uses integer bounds to compare
areas with the rational endpoints. The environment is assumed initially
neutral with positive area gap at least one, so all its declared capacity
can serve the exact target sector, and no positive residual can succeed.
At eight units and width one half it finds 13 nonempty sectors and a
selective success ceiling of 15/652 with two environment states.

The window mode also accepts `"point_quotient": "cyclic"` or
`"point_quotient": "dihedral"`. Each exact area sector is projected
separately. The default is the trivial point character. The
right_singlet_phase options true and actual also apply in window mode.

When a window contains a positive residual, the receipt reports its
smallest one with its input dimension. The ordering uses integer
enclosures of signed radical sums. The result encodes three times the
residual as pairs of square-free radicand and integer coefficient.

Window mode accepts an optional `spin_species` list of distinct integer
`2j` labels in 1 to 24, including 1. The receipt reports the square-free
radicands, field degree and norm separation power. It reports the
critical rate-loss power only when the declared species span every
radical basis direction and the field degree exceeds one.

The finite-carrier receipt also reports a rational
`positive_residual_lower_bound` and `window_certified_exact_only`.
For field degree D greater than one it bounds the other conjugates
of the residual using their mean absolute bound, then uses the nonzero
integer norm of three times the residual. A false certificate flag is
inconclusive.
A true certificate flag selects the faster exact-fiber counter restricted
to the same declared spin species and point projection. Otherwise the
solver enumerates the window. The receipt records the chosen method.

An exact-only certificate extends the window request to even starts up to
100 without a point quotient, or 64 with cyclic or dihedral projection.
Larger windows without that certificate are rejected rather than
silently approximated.

SEARCH_ROUTE results also use the SQLite cache. Its identity includes
the search arguments, QAM context, premise hashes and the adapter
and solver versions. Guards are checked before accessing the cache.
Replay deliberately recomputes the search. Cache hits preserve the
same receipt hash.

Both `mma` and `receipt` support `--tex-output` for SEARCH_ROUTE as
well as READOUT. The route fragment renders candidates, open guards,
exclusions, the minimum environment dimension and the selective
success bound when available. A guarded search can still produce a
fragment and returns exit code 1. The full structured result remains
in the SQLite receipt.

To find stored receipts affected by a QAM claim, use:

```powershell
python -m qam.tools.readout_db receipts --instruction SEARCH_ROUTE --status guard --premise 17A320DEC3E5257505F1B02C6480E307
```

Filters are optional and combine. The premise filter includes indirect
dependencies and missing hashes recorded in the saved trace. Results
contain the receipt hash, instruction, status, request ID and context hash.
Use `receipt HASH --trace` for the full argument. This search reports
recorded dependencies and does not alter old receipts.

## Manuskriptinventar mit offenen Verbindungen

Mit python -m qam.tools.manuscript_inventory wird die aktive Einbindungskette ab sources/research/v480-companion.tex in der lokalen build/qam.sqlite3 erfasst. Die separate Tabelle manuscript_inventory enthält Datei-Elternknoten und benannte theorem-, lemma-, proposition-, corollary-, definition-, assumption-, axiom- und conjecture-Umgebungen mit Original-LaTeX, Zeilennummer und SHA256 der Quelldatei. Alle Einträge tragen imported-unreviewed, Frame unspecified und einen offenen Brückenhinweis. Die Elternkante bedeutet Dokumentzugehörigkeit. Logische Prämissenkanten werden nicht abgeleitet. Die vorhandenen claims- und Belegtabellen werden nicht verändert.

Das Inventar erfasst weder Aussagen in freiem Fließtext noch automatisch deren aktuelle mathematische Gültigkeit. Historische und archivierte Aussagen innerhalb der aktiven Einbindung sind mit enthalten und müssen vor Verwendung geprüft werden. Ein Wiederholungslauf ersetzt nur das generierte Inventar. Der Quellhash ermöglicht den späteren Abgleich bei Änderungen. Das ist die erste Buchhaltungsschicht für eine spätere fachliche Argumentkarte.
