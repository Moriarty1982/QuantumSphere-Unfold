# Quantum Sphaera Companion v5.11.0

Status (5 December 2026): **published** with the author's approval (decision card "Reservieren und veröffentlichen"; DOIs reserved, uploaded and published the same day, preview of the published record checked). Companion v5.11.0 10.5281/zenodo.24867351, German preprint 0.10.0 10.5281/zenodo.24867366, "One Object, Three Frames" 1.7.0 10.5281/zenodo.24867378, QAM paper 1.4.0 10.5281/zenodo.24867382. Only `deposition_id` is used for these records. This note lives in the repository only; the Zenodo package carries its own `README.md` written by the packer.

- Target version: v5.11.0 (full Companion only, as from v5.7.0).
- Version DOI: https://doi.org/10.5281/zenodo.24867351 (deposition 24867351, reserved 5 December 2026 as new version of 24830837).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.10.0, DOI 10.5281/zenodo.24830837, record https://zenodo.org/records/24830837 (published 4 December 2026).
- Metadata draft: `release/zenodo/metadata_v5_11_0.json` (publication date provisional, 2026-12-05). `isSupplementedBy` the German preprint 0.10.0 (24867366), "One Object, Three Frames" 1.7.0 (24867378) and the QAM paper 1.4.0 (24867382) (standing rule of 28 November 2026).
- Prepared together with the German preprint 0.10.0 (`release/preprint-de-v0.10.0/README.md`), "One Object, Three Frames" 1.7.0
  (`release/papers/physics-standalone-1.7.0-prep.md`) and the QAM paper 1.4.0 (`release/papers/qam-standalone-1.4.0-prep.md`; tool side only).
- LLM files never go to Zenodo (file list checked before the publication).

## What is new

Research layers v5-r19 to v5-r28 (in `sources/research/parts/v5-research-layers.tex`):

- v5-r19 (H421–H440): fourth region, 45° bridge, clamping bit; bit B2; energy leak M↔T.
- v5-r20 (H441–H445): leak on the spinor level, chiral rotation, mass as jump amplitude, charge and dipole.
- v5-r21 (H446–H449): order of the Re phases, check equation in the Re sector, tension κ resolved; **B2 struck** (decision of the author, 5 December 2026).
- v5-r22 (H450, H451): plane of the θ₁₂ disturbance, offset reading; **B1 struck**.
- v5-r23 (H452–H454): reading C1, class j without Z5; **Z5 kept as bit B4** (assignment generation → copy, t ∈ ℤ₃).
- v5-r24 (H455–H459): readings behind B4 (sector transport, S8 in the Re sector, current or field, orbit against mirror).
- v5-r25 (H460–H467): relative orientation behind B4 (sense of rotation in ψ, hand of G, coupling W, energy branch, dictionary, overlap energy).
- v5-r26 (H468, H469): S9 after the strike of B2; one-field row H176; **S9 struck** (decision of the author); two corrections (label of H458; quadrant of the register).
- v5-r27 (H470–H477): S11 branch against B4; counting rule S2 as one conformal weight, Koide in the plane (1, J); "only the kernel counts"; time arrow and generations.
- v5-r28: dated register of the model state and its predictions for v5.11.0 (Stand 5 December 2026), successor of v5-r18.

Seed list after these layers: **6 numbers, 1 bit (B4), 8 structural settings** (v5.10.0: 7, 2, 9; `notes/research/Seed_Liste.md`).

## Predictions of this version (summary of v5-r28)

26 of the 27 prediction rows of v5.10.0 carry over **unchanged**, and so does every dependency row of the machine form; none is added or withdrawn.
**One row is corrected with its reason (error):** in the row of the sign of sin δ_CP (H125) the printed quadrant "about 282°" was the arcsine quadrant 360° − 77.7°; the model value of the one-field form of H176 is 257.71°, so the row now reads "about 258°". sin δ < 0, criterion and fixing date are unchanged (v5-r26.2, H469; correction C-v5r26-quadrant).
Normal ordering; Σm_ν = 59.30 ± 0.24 meV; m₁,₂,₃ = 0.379 / 8.808 / 50.11 meV; m_β = 8.87 meV; m_ββ 1.29–4.00 meV; R; sin²θ₁₂ readings H9 (0.30862), H176 (0.3019), minimal (0.3195) and full model (0.30405); full model sin²θ₁₃ 0.02180, sin²θ₂₃ 0.49449, |δ_CP| = 101.5° (sign: sin δ_CP = −0.97989, 258.49°, follows from S6, S8, B4, backward checked, not blind); Ω_m = 0.30185; m_W = 80.3615 GeV (counting postulate); m_τ.

Descriptive changes only, each with its reason (model progress); the decisions of the author on the seed list are recorded as such. Full table: `notes/research/v5_r28_vorhersage_register_v5_11_0/register_v5_11_0.md`.
Newly recorded, not registered: sign of δ_CP from S6, S8, B4; H176 as detached fit candidate; energy leak M↔T. Outside the register: conjecture of H333.
Machine form: `qam/recipes/data/register_v5_11_0.json` (frozen hash in `qam/recipes/prediction_register.py`; stamping the reserved DOIs changes it once, as for earlier versions).

## Validation done in the preparation

See the PR description.

## Scope

This minor version changes content, not the status of the open physical questions. OP1 to OP5, C5 and C6/T2 remain open. The counting rule and the equal standing of the frames are postulates; SÂ ⇔ position (N) and B4 are settings; φ is a measured input. The sign of δ_CP is a consequence of settings, not a blind prediction. No prediction is decided by data. No guard is closed by the release.

## Next steps needing the author's approval

1. Reservation of the version DOIs (Companion as new version of 24830837; preprint 0.10.0 as new version of 24830838; One Object, Three Frames 1.7.0 as new version of 24830839; QAM paper 1.4.0 as new version of 24830842).
2. DOI stamping (`qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in `tools/qs.py`, register `register_v5_11_0.json` with new frozen hash, `AGENTS.md`, preprint and papers), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Candidate build (check `python -m qam.tools.build_v5_documents` for overfull boxes first), upload with `replace_files=true` and `default_preview` set to the full PDF; check of the draft, its file list (no LLM files) and its preview.
4. Publication; afterwards tags and GitHub releases (remote control thread on the author's computer) and the preview check.

**Veröffentlicht am 5.12.2026 mit der Freigabe des Autors** (Entscheidungskarte „Reservieren und veröffentlichen“): Version-DOI Companion 10.5281/zenodo.24867351, Preprint 0.10.0 10.5281/zenodo.24867366, OOTF 1.7.0 10.5281/zenodo.24867378, QAM-Paper 1.4.0 10.5281/zenodo.24867382. Upload und Veröffentlichung mit den Workflows `zenodo-v5-candidate.yml` (Läufe 47542323353 Upload, 47542604320 Veröffentlichung, gepaarter Lauf 47542108000), `zenodo_release.yml` (47542390171, 47542606705) und `paper-release.yml` (Upload 47542461347/47542463672, Veröffentlichung 47542608774/47542611053); Vorschau des veröffentlichten Records geprüft (Standardvorschau korrekt). Paketquellstand Companion b8a4127599d11ddf142acd8b50b80b905213e3a3 (Merge von PR #754).
