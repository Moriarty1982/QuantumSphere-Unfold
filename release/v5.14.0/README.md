# Quantum Sphaera Companion v5.14.0

Status (15 December 2026): **Published on 15 December 2026** with the author's approval ("veröffentlichen", 03:35 UTC; all four works published together and linked to each other, previews of the published records checked). Reserved on 15 December 2026: Companion 10.5281/zenodo.25220578, Preprint 0.13.0 10.5281/zenodo.25220579, "One Object, Three Frames" 1.10.0 10.5281/zenodo.25220585, QAM paper 1.7.0 10.5281/zenodo.25220584 (deposition ids equal the DOI numbers; from here only `deposition_id`). Preparation merged as PR #984 (6645805e), DOI stamp as PR #985 (32e12dd2). Package source state eaa00b849ba360ee4ea95705b4edd5fd792a1974 (merge of PR #986, typesetting fix: line break in a table of v5-r80, because the package check reported 3 overfull boxes); paired build run 49460077327, upload run 49460351355; publish runs: Companion 49461528982, Preprint 49458999059, "One Object, Three Frames" 49459010907, QAM paper 49459001648. Records: https://zenodo.org/records/25220578, https://zenodo.org/records/25220579, https://zenodo.org/records/25220585, https://zenodo.org/records/25220584. Previews of all four published records checked (zenodo-fix-preview, apply=false, runs 49462421868, 49462430311, 49462438741, 49462447202): correct. Tags v5.14.0, preprint-de-v0.13.0, physics-paper-v1.10.0 and qam-paper-v1.7.0 with GitHub releases are set on 15 December 2026 on eaa00b84 (Remote Control). The release procedure of v5.13.0 (`release/v5.13.0/README.md`) was the template. This note lives in the repository only; the Zenodo package carries its own `README.md` written by the packer.

- Target version: v5.14.0 (full Companion only, as from v5.7.0).
- Version DOI: https://doi.org/10.5281/zenodo.25220578 (deposition 25220578, a new version of 10.5281/zenodo.25072237).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.13.0, DOI 10.5281/zenodo.25072237, published 11 December 2026 (package source commit 4bfe72db7eb1813dbd4e644328e7332bda044675, PR #905).
- Same-day cross-linked editions, published together (standing rule): German preprint 0.13.0 (new version of 25072236), "One Object, Three Frames" 1.10.0 (new version of 25072238), QAM paper 1.7.0 (new version of 25072241).
- Metadata: `release/zenodo/metadata_v5_14_0.json`, `metadata_preprint_de_0_13_0.json`, `metadata_physics_standalone_1_10_0.json`, `metadata_qam_standalone_1_7_0.json` (guard linter: 0 hits each).
- LLM files never go to Zenodo (file list to be checked before publication).

## What is new

Research layers v5-r79 to v5-r113 (35 layers, 11–15 December 2026), in `sources/research/parts/v5-research-layers.tex`:

- v5-r79 to v5-r82 (H545–H566): the residual assumptions of the wall chain behind β and its links to OP2–OP4; the wall chain against the field equation D_θ (only the sum of squares of the transverse rates, the light line no light-like direction of the wall, the wall algebra six times inside D_θ); the site (the H74 lid is exactly u² = 0, one number ε missing); wall profile, sum field, band with one head, the HC as a Weil–Deligne pair with q = 3, backward search on the band (a fit, rückwärts bestimmt). Residual assumptions unchanged.
- v5-r83: seed list ordered by kind (k838); H569 (λ = ⅔ follows from no normalisation rule, refuted); setting swap Z4 announced (author's decision of 11 December 2026, k843: λ = 1/√2 from the next version on); **not applied** — on 15 December 2026 the author kept λ = ⅔, since there is no compelling reason to swap (neither value derived, 1/√2 chosen after looking at θ₁₃).
- v5-r84, v5-r86 (H567, H568, H572, H573): the quarter cell (only renamed), two free numbers on the band (a fit), several heads and a growing automaton (the machine lives on the spiral but does not see the chain).
- v5-r85, v5-r87 to v5-r90 (H570, H571, H574–H581): the redesigned Heisenberg compensator (Z2 rewritten as a closing condition, not derived), its legs and copy step, the marks of the core words (no orbit of the copy ℤ₃), the core-axis dictionaries (the choice "J_B on the wall" against "G on the wall"), the HC measurement and time reversal on the wall, the preimage of the crimp.
- v5-r91, v5-r92, v5-r101, v5-r103 (H582, H583, H593, H595): the states dictionary carries the frames except the boost; the meridian reading cannot read the boost as a rotation; the direction of the crimp (only renamed); the phase formula of the core words in degree 8 (never at 45°, confirmed independently over 2 814 669 words).
- v5-r93, v5-r97, v5-r98 (H584, H585, H589, H590): closing number β_S of the wall chain 0.19σ from the combined measurement, interval seed, depth ½ ln 3 = artanh(½), k_eff = 4.0000786.
- v5-r94 to v5-r96, v5-r99 (H586–H588, H591): comparison with external sedenion papers (copies per doubling, primitive idempotent, associator in the subalgebras); the findings formalised in Lean (`formal/QSFormal/Sedenion.lean`, kernel `decide`, no `sorry`/`native_decide`).
- v5-r100, v5-r102, v5-r104 to v5-r111 (H592, H594, H596–H603): the site and its T mode — HC potential (rank 1, no lid), co-rotating frame, dual rotation J_B, T as negative branch, T under S6, the time of the site (field time Z2), the antilinear pair coupling (the penalty on the field gives the lid; "compensator as a penalty on the field" newly set), mean field, rotated penalty, the angle of the site. T-mode sign and u² = 0 stay set.
- v5-r112: corrections to H219, H194, H466 from the batch check of 566 result notes; verdicts unchanged.
- **v5-r113: the dated register of v5.14.0** — every row and every dependency row of v5.13.0 unchanged, no correction. The setting swap Z4 of v5-r83.3 is not applied (author decision of 15 Dec 2026, booked as a change that moves no value); Z4 stays ⅔. The values with λ = 1/√2 (sin²θ₁₂ 0.30288, sin²θ₁₃ 0.02236, sin²θ₂₃ 0.49410, |δ_CP| 102.0°) are recorded, not registered. Machine form `qam/recipes/data/register_v5_14_0.json` (generator in `notes/research/v5_r113_vorhersage_register_v5_14_0/`).

Seed list after these layers: **6 numbers, 1 bit, 8 structural settings** (unchanged; Z4 stays ⅔).

## Validation done in the preparation

- Register: `python -m qam.recipes.prediction_register verify` green; `qam/recipes/test_prediction_register.py` and `qam/boot` passed (new class `RegisterV5140`); frozen hash of the prep-state register `9c11b997a2c6f502739798dcf91a3d87cd3de0ccd55303c482235f6641a9e949`, after stamping the reserved DOIs `7109c5483160f383bae5f92432d61a910f56c0ae7c27b42de315501c9dc0cb38`; research MCP check: v5.13.0 → v5.14.0 consistent, 27 unchanged, no dependency row moved; kernel-v5 boot passed.
- Articles built locally (TeX Live, 3× pdflatex): see the PR for page counts and warnings.
- `python tools/release_check.py`: see the PR.

## Scope

This minor version changes content, not the register values or the status of the open physical questions. OP1 to OP5, C5 and C6/T2 remain open. The strength λ = ⅔ (Z4) stays a setting, not a derivation (a derivation of the normalisation from an action, H258, stays open). No prediction is decided by data; no guard is closed by the release.

## Next steps needing the author's approval

1. Reservation of the version DOIs (Companion as a new version of 25072237; preprint 0.13.0 of 25072236; OOTF 1.10.0 of 25072238; QAM paper 1.7.0 of 25072241).
2. DOI stamping (`qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in `tools/qs.py`, `register_v5_14_0.json` with the new frozen hash, `AGENTS.md`, preprint macros and pinned links, `paper_release.py stamp` for both papers), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Candidate build, upload with `replace_files=true` and `default_preview` set to the full PDF; check of the draft and its file list (no LLM files); publication; preview check (`zenodo-fix-preview.yml`, `apply=false`).
4. Notes PR (AGENTS baseline, status of the four release notes), tags v5.14.0, preprint-de-v0.13.0, physics-paper-v1.10.0, qam-paper-v1.7.0 on the package source state (Remote Control on the author's computer), pull of the local clone.
