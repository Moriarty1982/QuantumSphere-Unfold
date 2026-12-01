# Prediction registers (v4.10.0-r75 for v5.6.0, v4.10.0-r80 for v5.7.0, v4.10.0-r85 for v5.8.0) in QAM and MMA

`data/register_v5_6_0.json` is the machine form of the Companion register r75.2–r75.4 (DOI
10.5281/zenodo.24632437). Each of the 23 entries is one prediction with version, DOI, fixing date, deciding data,
the refutation criterion as printed and a machine form of it (`rules`). Its inputs are classified as
`derived`, `set`, `measured` and `post_hoc`, copied from the r75.4 row it `depends_on`.

**Register v5.7.0 (r80).** `data/register_v5_7_0.json` copies r80.2–r80.5 (Stand 29 Nov 2026), the successor of r75;
r75 stays frozen and is the test for measurements published before v5.7.0 (r75.1(d)). It has 27 entries: 22 rows copied
unchanged from v5.6.0 (`"change": "unchanged"`; the H227 values are the same, only the dependency row now lists the branch
sign as a consequence of √m ≥ 0 and N̂ real, r76.9), and 5 new rows with criteria fixed in r80.3 on 29 Nov 2026:
`K2-min-s12` (sin²θ₁₂ = 0.3195 with κ pinned at θ₁₃, 0.3198 with strength tan φ), `Full-s12` 0.30405, `Full-s13` 0.02180,
`Full-s23` 0.49449 and `Full-delta` (|δ_CP| = 101.5°, sign open; candidates 101.5° and 258.5°, refuted only if both are
excluded at ≥ 3σ; `partly refuted` means one sign is excluded). The full-model rows rest on the settings G_anti (H246),
the copy–edge dictionary (H263), copy = generation (H264/H265) and the share 2/3 (H261); they are not blind and count only
against data published after v5.7.0. `withdrawn` lists `H206-H208-s12` (reason `error`: "error of scope in H208
(incomplete search), found through progress of the model (H246)", r77.1a, r80.5), and `changes` is the table r80.5 with
its reason per row. The DOI field reads "to be reserved"; filling in the reserved DOI and the package commit before
publication changes the frozen hash once (a release step). (Done for v5.7.0: DOI 10.5281/zenodo.24648448.)

**Register v5.8.0 (r85).** `data/register_v5_8_0.json` copies r85.2–r85.4 (Stand 30 Nov 2026), the successor of r80 with
addendum r81.8; v5.7.0 stays frozen and is the test for measurements published between 29 Nov 2026 and the publication of
v5.8.0. All 27 rows of v5.7.0 are carried over with identical content (`"change": "unchanged"`); none is added, none is
withdrawn (`withdrawn` is empty). Only the description of inputs moves (r82–r84, H281–H300): in `model_state` φ stays a
measured input with four origins excluded (r82.9–r82.12), the setting SÂ is equivalent to position (N) of the generations
(r82.15; r84 found no reason), the orthonormality of the generation directions follows numerically (r84.1, no proof), the
generations may be read as one orbit (r84.6/7), and the axis of Convention F is a convention of the author (r83.3). Of the
dependency rows only `full-model` changes (the SÂ premise names position (N); the numerical orthonormality is listed as
derived); measured keys and post-hoc marks are unchanged. `changes` is the table r85.4: each row has `values_change: false`;
the reason is `model progress` or, for the axis convention, `author decision` (allowed only when no value moves).
`not_registered` lists what r85.3 records without registering it: the alternative m_W reading β = ½ ln 3 (80.3572 GeV),
the read-outs of r82.2 (β = 0.548959 from P with m_W = 80.3421 GeV; β = 0.537511 from one side), the one-sided bound of
r82.3 and the measurable form of SÂ (|U_e1|² = 0.68078). No correction is entered in v5.8.0, since no value moves. DOI and
companion records read "to be reserved" and the package commit is open; filling them in before publication changes the
frozen hash once (a release step). `compare_prediction_registers("v5.7.0", "v5.8.0")` reports 27 unchanged.

**Hashes.** Every entry has a SHA-256 over its content, its dependency row and the version identity. The register
hash covers all entry hashes and is a constant in `prediction_register.py` (`FROZEN`). Any change to a published
value, criterion, date or input class changes the hash, and the module then refuses the register. This enforces
r75.1(c): a correction needs a new version.

**Corrections.** `data/register_corrections.json` is append-only. It names the frozen entries a correction concerns and
says when it takes effect (the next version). Currently recorded:
- `C-r76-branch-sign`: r76.9 moves the branch sign from "set" to "derived as consequence of the validity conditions".
  No number moves.
- `C-H246-theta12-fork` (entered in v5.7.0): H246 (PR #434) shows that the θ₁₂↔δ fork of H208 holds only for single
  directions and pairs. Only the minimal prediction sin²θ₁₂ = 0.3195 (K₂ alone, not blind) remains (`K2-min-s12`). The
  reason is now `error` (error of scope in H208, found through progress of the model), uniform with r77.1a and r80.5; the
  earlier classification "model progress" is kept in `status_history`. The frozen v5.6.0 entry `H206-H208-s12` is
  unchanged and stays the test for measurements before v5.7.0.
- `C-r78-full-model` (entered in v5.7.0, model progress): the new full-model rows; no frozen entry is changed.

`C-r76-branch-sign` is also marked as entered in v5.7.0. Entries carry `entered_in` and `new_entries`; `verify` checks
that they exist in that register, and the recipe lists them as `introduced_by` for a new row.

**QAM record.** `data/register_v5_6_0.qam`, `data/register_v5_7_0.qam` and `data/register_v5_8_0.qam` are generated from the JSON (`python -m qam.recipes.prediction_register qam`).
Measured inputs are QAM inputs (`<6,key>`), the set premises of each row are a `conditional` claim, and each prediction
is `derive(...)` of them with status `conditional`; its statement carries the entry hash. `qamhash.py` and the Lean
`qamcheck` verify it, so a prediction can never be presented with fewer inputs or a higher status than it has.

**MMA recipe `register.compare-measurement`.** Compares one new measurement with a frozen entry:

```sh
python -m qam.recipes.prediction_register verify
python -m qam.recipes.prediction_register show Full-s12 --version v5.7.0
python -m qam.recipes.prediction_register show Full-s12 --version v5.8.0
python -m qam.tools.readout_db index qam/recipes/data
python -m qam.tools.readout_db mma scripts/qsc_audit/examples/framework_context.json qam/recipes/examples/register_compare_mml.json --summary
```

The request names the version, the entry and its `entry_hash`. A wrong hash, an unknown entry or a malformed
measurement is `reject`. The adapter links the QAM claim of the prediction as premise, so the receipt carries its
premise trace. Measurement types: `value`, `upper_limit`, `interval` (with `sigma_level`), `detection`, `category`
and `exclusion`. Thresholds are compared exactly (rational arithmetic on z²). `guard` means one of the following:
- the measurement is not after the fixing date (r75.1(d));
- the entry is void after its deadline;
- the exact data release was known at fixing time (blindness via `qam.store.blindness`, the test shared with the
  counterterm registry);
- the deciding-data requirements are not met (source, σ, confidence level);
- r75 fixes no numerical criterion (`manual`, `none`).

Then the verdict stays `undecided`. Otherwise the verdict is `refuted`, `partly refuted` (H100 candidates),
`tension` or `compatible`, and the receipt lists corrections pending for the next version.

**Limits.** The register is copied from r75 and the cited notes. Experiment sensitivities are literature values. The
recipe only applies the stated criterion; it does not judge the quality of a data set and does not combine
correlated rows (r75.5(d)). OP1–OP5 stay open.
