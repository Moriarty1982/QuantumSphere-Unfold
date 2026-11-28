# Prediction register (v4.10.0-r75, version v5.6.0) in QAM and MMA

`data/register_v5_6_0.json` is the machine form of the Companion register r75.2–r75.4 (DOI
10.5281/zenodo.24632437). Each of the 23 entries is one prediction with version, DOI, fixing date, deciding data,
the refutation criterion as printed and a machine form of it (`rules`). Its inputs are classified as
`derived`, `set`, `measured` and `post_hoc`, copied from the r75.4 row it `depends_on`.

**Hashes.** Every entry has a SHA-256 over its content, its dependency row and the version identity. The register
hash covers all entry hashes and is a constant in `prediction_register.py` (`FROZEN`). Any change to a published
value, criterion, date or input class changes the hash, and the module then refuses the register. This enforces
r75.1(c): a correction needs a new version.

**Corrections.** `data/register_corrections.json` is append-only. It names the frozen entries a correction concerns and
says when it takes effect (the next version). Currently recorded:
- `C-r76-branch-sign`: r76.9 moves the branch sign from "set" to "derived as consequence of the validity conditions".
  No number moves.
- `C-H246-theta12-fork` (pending): H246 (PR #434) shows that the θ₁₂↔δ fork of H208 holds only for single directions
  and pairs. Only the minimal prediction sin²θ₁₂ = 0.3195 (K₂ alone, not blind) remains. The frozen v5.6.0 entry
  `H206-H208-s12` is unchanged and stays the test for measurements before the next version.

**QAM record.** `data/register_v5_6_0.qam` is generated from the JSON (`python -m qam.recipes.prediction_register qam`).
Measured inputs are QAM inputs (`<6,key>`), the set premises of each row are a `conditional` claim, and each prediction
is `derive(...)` of them with status `conditional`; its statement carries the entry hash. `qamhash.py` and the Lean
`qamcheck` verify it, so a prediction can never be presented with fewer inputs or a higher status than it has.

**MMA recipe `register.compare-measurement`.** Compares one new measurement with a frozen entry:

```sh
python -m qam.recipes.prediction_register verify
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
