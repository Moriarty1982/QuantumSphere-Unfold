# Quantum Sphaera Companion v5.12.0

Status (7 December 2026): **Published on 7 December 2026** with the author's approval (decision card "Reservieren und veröffentlichen"; DOIs reserved, uploaded and published the same day, preview of the published records checked). Reserved: Companion 10.5281/zenodo.24949080, German preprint 0.11.0 10.5281/zenodo.24949073, "One Object, Three Frames" 1.8.0 10.5281/zenodo.24949078, QAM paper 1.5.0 10.5281/zenodo.24949079 (deposition ids equal the DOI numbers; from here only `deposition_id`). This note lives in the repository only; the Zenodo package carries its own `README.md` written by the packer.

- Target version: v5.12.0 (full Companion only, as from v5.7.0).
- Version DOI: 10.5281/zenodo.24949080 (reserved 7 December 2026 as new version of 24867351).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.11.0, DOI 10.5281/zenodo.24867351, record https://zenodo.org/records/24867351 (published 5 December 2026; package source commit b8a4127599d11ddf142acd8b50b80b905213e3a3).
- Metadata draft: `release/zenodo/metadata_v5_12_0.json` (publication date provisional, 2026-12-07). `isSupplementedBy` the German preprint 0.11.0 (24949073), "One Object, Three Frames" 1.8.0 (24949078) and the QAM paper 1.5.0 (24949079) (standing rule of 28 November 2026).
- Prepared together with the German preprint 0.11.0 (`release/preprint-de-v0.11.0/README.md`), "One Object, Three Frames" 1.8.0 (`release/papers/physics-standalone-1.8.0-prep.md`) and the QAM paper 1.5.0 (`release/papers/qam-standalone-1.5.0-prep.md`; tool side only).
- LLM files never go to Zenodo (file list to be checked before the publication).

## What is new

Research layers v5-r29 to v5-r43 (in `sources/research/parts/v5-research-layers.tex`):

- v5-r29 (H478-H490): map of the settings, wall to M and its sides, fixed point P, S6 in the mirror reading, one-way wall, carried states.
- v5-r30 (H491-H496): two readings of beta (alternative reading 1/2 ln 3), tau relation without counting, distance to 2/9, rho in the full model.
- v5-r31 (H497-H502): full mass matrix of the charged leptons, current as a rotation, the choice "currents only".
- v5-r32 (H503-H511): frames, dictionary, field equation and product kernel for "currents only".
- v5-r33 to v5-r41 (exploration "frames in the flat four-sector picture", points 39-66; H512-H517, H524-H527, H529): kernel probe as third OP5 mode, clock of the flow, idea I3, coupling window, zero-divisor circles and words, rotation through time, the word W_k as a clock; second count behind gamma_L (H518-H522, all refuted); Schwarzschild-de Sitter and mu = 3/4 (k754, H523, H525).
- v5-r42 (H528, holds in part): thawing of the S2 ladder with a growing horizon; wording of Z1 (gamma_L = gamma_M/gamma_T, frozen state of the same ladder; renaming only).
  Also in v5-r42: exploration point 67 (search engine for zero-divisor words, `tools/wortsuche/`; W_8 has a word of length 16).
- v5-r43: dated register of the model state and its predictions for v5.12.0 (Stand 7 December 2026), successor of v5-r28.

Seed list after these layers: **6 numbers, 1 bit (B4), 8 structural settings** (unchanged from v5.11.0; `notes/research/Seed_Liste.md`).

## Predictions of this version (summary of v5-r43)

All 27 prediction rows and every dependency row of v5.11.0 carry over **unchanged**; none is added, withdrawn or corrected. Only descriptions of inputs are restated (model progress): wording of Z1 and the counting rule S2 (H518-H523, H528), the alternative reading 1/2 ln 3 (H491-H496), "currents only" (H497-H511), OP5 explorations (H512-H517, H524-H527, H529). No measurement after 5 December 2026 is used. The register of v5.11.0 stays the test for measurements before the publication of v5.12.0. Full table: `notes/research/v5_r43_vorhersage_register_v5_12_0/register_v5_12_0.md`.
Machine form: `qam/recipes/data/register_v5_12_0.json` (frozen hash in `qam/recipes/prediction_register.py`; stamping the reserved DOIs changes it once, as for earlier versions).

## Validation done in the preparation

See the PR description.

## Scope

This minor version changes content, not the status of the open physical questions. OP1 to OP5, C5 and C6/T2 remain open (OP5 is not closed, no value for Lambda). The counting rule and the equal standing of the frames are postulates; SA-hat <=> position (N) and B4 are settings; phi is a measured input. The sign of delta_CP is a consequence of settings, not a blind prediction. No prediction is decided by data. No guard is closed by the release.

## Next steps needing the author's approval

1. Reservation of the version DOIs (Companion as new version of 24867351; preprint 0.11.0 as new version of 24867366; One Object, Three Frames 1.8.0 as new version of 24867378; QAM paper 1.5.0 as new version of 24867382).
2. DOI stamping (`qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in `tools/qs.py`, register `register_v5_12_0.json` with new frozen hash, `AGENTS.md`, preprint and papers), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Candidate build (check `python -m qam.tools.build_v5_documents` for overfull boxes first), upload with `replace_files=true` and `default_preview` set to the full PDF; check of the draft, its file list (no LLM files) and its preview.
4. Publication; afterwards tags and GitHub releases (remote control thread on the author's computer) and the preview check.

**Veröffentlicht am 7.12.2026 mit der Freigabe des Autors:** Version-DOI Companion 10.5281/zenodo.24949080, Preprint 0.11.0 24949073, OOTF 1.8.0 24949078, QAM-Paper 1.5.0 24949079. Paketquellstand cfcb50135d9476f8d9852317205ad075d85d8604 (Merge von PR #863). Läufe: Reservierung 47897061259 (Companion), 47897067300 (Preprint), 47897071820 (OOTF), 47897076398 (QAM); Paired-Build 47905257183; Companion-Upload 47905672331, Veröffentlichung 47906057010; Preprint Upload 47905250728, Veröffentlichung 47906051759; OOTF Upload 47905240633, Veröffentlichung 47906046877; QAM Upload 47905038911, Veröffentlichung 47906041788. Vorschau je Record geprüft (default_preview = Haupt-PDF), keine LLM-Dateien auf Zenodo. Ablauf: GitHub Actions war zeitweise gestört (startup_failure, Läufe in der Warteschlange); neu gestartete Läufe liefen durch. Tags v5.12.0, preprint-de-v0.11.0, physics-paper-v1.8.0, qam-paper-v1.5.0 setzt der Koordinator.
