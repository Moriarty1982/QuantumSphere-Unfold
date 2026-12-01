# Quantum Sphaera Companion v5.7.0

**Published on 29 November 2026 with the author's approval** (decision card, 15:41 UTC): record https://zenodo.org/records/24648448, version DOI 10.5281/zenodo.24648448, concept DOI 10.5281/zenodo.19210728. Workflow `zenodo-v5-candidate.yml`, run 46279855470 (paired run 46278162774, package source commit `5ffa9429c734993414353fa45847d92496f46d53`, 1650 pages, full Companion only). Preview checked after publication (`zenodo-fix-preview.yml`, run 46280023961): `Quantum_Sphaera_Companion_v5_7_0_full.pdf`, nothing to fix. Published together and cross-linked: German preprint 0.6.0 (10.5281/zenodo.24648449), "One Object, Three Frames" 1.3.0 (10.5281/zenodo.24648450), QAM paper 1.0.0 (10.5281/zenodo.24655030). Tag `v5.7.0` on the package source commit. The register `qam/recipes/data/register_v5_7_0.json` stays as published in the package (its `package_source_commit` field keeps the placeholder; the commit is recorded here).

The preparation notes below are kept as they were.

**Reserved on 29 November 2026 with the author's approval:** Zenodo draft 24648448, version DOI 10.5281/zenodo.24648448 (workflow "Zenodo Release", run 46248613309, new version of 24632437). From now on use `deposition_id=24648448`, never `new_version_of`. Nothing uploaded yet. DOI stamped in `qam/editions/v5_release.json` (version 5.7.0, so the paired build now produces only the full Companion), the metadata description and `isSupplementedBy` entries (preprint 0.6.0 10.5281/zenodo.24648449, One Object, Three Frames 1.3.0 10.5281/zenodo.24648450), `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in `tools/qs.py`, the register `qam/recipes/data/register_v5_7_0.json` (frozen hash renewed) and `AGENTS.md`. `package_source_commit` of the register is set after publication.


Status (29 November 2026): release files prepared on branch and PR. **No Zenodo step has been taken.** Reservation, upload and
publication each need the author's explicit approval (`AGENTS.md`). The author approved the preparation of this version on
29 November 2026 ("ja, bereite es vor").

- Target version: v5.7.0 (full Companion only; the physics edition is discontinued from this version, author decision of 28 November 2026).
- Version DOI: to be reserved (use `new_version_of=24632437` only for the reservation, afterwards `deposition_id`).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.6.0, DOI 10.5281/zenodo.24632437, record https://zenodo.org/records/24632437 (published 28 November 2026).
- Metadata draft: `release/zenodo/metadata_v5_7_0.json` (publication date provisional, 2026-11-29). The `isSupplementedBy` entries for the
  German preprint 0.6.0 and "One Object, Three Frames" 1.3.0 are added once their DOIs are reserved (standing rule of 28 November 2026).
- Prepared together with the German preprint 0.6.0 (`release/preprint-de-v0.6.0/README.md`) and "One Object, Three Frames" 1.3.0
  (`release/papers/physics-standalone-1.3.0-prep.md`).

## What is new

- Research layers v4.10.0-r76 to r81 (in `sources/research/parts/v4100-post-release-layers.tex`):
  - r76 (written after the v5.6.0 package, first published here): walls and three G₂ copies in the sedenions, ℤ₃ rule, mixing charge, branch sign as a consequence (k452, H237–H245, k459).
  - r77: θ₁₂ strand I, H246–H257. Remark r77.1a corrects H208 (floor 0.3155 and θ₁₂–CP fork held only for single directions and pairs;
    reason: error of search scope, found through model progress). Minimal prediction with K₂ alone, sin²θ₁₂ = 0.3195, stays. H248 was
    reserved and never assigned.
  - r78: θ₁₂ strand II, H258–H269: strength from the share of the copies (H261, holds under the set share 2/3), assignment Z01 from the
    copy–edge dictionary (H263–H265), sign bit open (H266–H269); balances of settings H254–H262 and H263–H265.
  - r79: H270, OP2 without spectral input: Dirac operator compressed onto the J-antisymmetric sector (exploration, partly holds;
    uniqueness of J, compression vs Schur complement and offset ½ instead of β_sym open).
  - r80: dated prediction register of v5.7.0 (as of 29 November 2026), successor of r75 (which stays visible).
  - r81: addendum before publication, H271–H280. Sign bit as the named setting SÂ (copy product along the kernel; set and read off
    after the fact; H272: spectrum blind, no mirror, (X₀X₁)X₂ = −τκ); J = −G² − 5/4 the only involution built from G, compression
    = limit of the Schur complement, offset ½ (H274); drifting lepton sectors, minima π/12 and π/6 (H273); the self-adjusting HC loop neither binds the
    sectors nor yields φ (H279, refuted); rapidity reading
    β = ½ ln 3 (H271, H275, H276 partly hold; it rests on the settings u² = 0 at the wall to M and mirror reading ½; H277: u² = 0 means a wall
    without return path, and the stock gives no reason for it, refuted; H278: the copy-change generator G does not enforce it, partly holds; H280: a rippled
    wall gives u² = 0 only at the set rotation rate K = 2, partly holds).
- Package: only the full Companion; build, tests, workflows and guides switched (physics edition sources kept for v5.0.0–v5.6.0).

## Predictions of this version (summary of r80 with addendum r81)

Unchanged from r75: normal ordering; Σm_ν = 59.30 ± 0.24 meV; m₁,₂,₃ = 0.379 / 8.808 / 50.11 meV; m_β = 8.87 meV; m_ββ 1.29–4.00 meV;
R; sin²θ₁₂ readings H9 (0.30862) and H176 (0.3019); θ₂₃, θ₁₃, δ_CP readings of r75; Ω_m = 0.30185; m_W = 80.3615 GeV; m_τ.

| Row | v5.7.0 | Change | Reason |
|---|---|---|---|
| sin²θ₁₂, minimal structural (K₂) | 0.3195 (0.3198 with strength tan φ) | replaces "≈0.318–0.3195; 0.3155 with extra term" | error (H246) |
| θ₁₂–δ_CP correlation, floor 0.3155 | withdrawn | withdrawn | error (H246) |
| sin²θ₁₂, full model | 0.30405 | new | model progress (H254–H269) |
| sin²θ₁₃, full model | 0.02180 (prediction, no longer an input) | new | model progress (H261) |
| sin²θ₂₃, full model | 0.49449 | new | model progress |
| δ_CP, full model | \|δ_CP\| = 101.5°, sign not fixed (≈258.5° with H125) | new | model progress |

| sign bit of the copy currents (input) | setting SÂ (Â = +1), set and post hoc | was "open; chosen by today's data" | model progress (H272; author decision 29 Nov 2026; r81.8) |
| m_W | 80.3615 ± 0.0018 GeV (counting postulate), unchanged | alternative reading β = ½ ln 3, m_W = 80.3572 GeV recorded, not registered | — (H271, H275, H276 partly hold) |

Full-model rows are not blind and count only against data published after v5.7.0. The binding table is layer r80 with its addendum r81.8.

## Validation done in the preparation

See the PR description for the exact commands and outputs (cloud container without pdflatex; the LaTeX build runs as check
"paired-documents" on the PR).

## Scope

This minor version changes content, not the status of the open physical questions. OP1 to OP5, C5 and C6/T2 remain open. The
counting rule and the equal standing of the frames are postulates. φ is a measured input. No prediction is decided by data. No guard
is closed by the release.

## Next steps needing the author's approval

1. Reservation of the version DOIs (Companion as new version of 24632437; preprint 0.6.0 as new version of 24632440; One Object,
   Three Frames 1.3.0 as new version of 24632621).
2. DOI stamping (`qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in
   `tools/qs.py`, `AGENTS.md`, preprint and paper), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Candidate build, upload with `replace_files=true` and `default_preview` set to the full PDF; check of the draft and its preview.
4. Publication with the final date; preview check afterwards (`zenodo-fix-preview.yml`).
5. Tags and GitHub releases automatically via Remote Control on the author's machine; afterwards issues, wiki, DOI discipline.
