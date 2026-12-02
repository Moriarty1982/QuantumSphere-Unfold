# Quantum Sphaera Companion v5.9.0

**Published on 2 December 2026 with the author's approval** (decision card 12:38 UTC, "Reservieren und veröffentlichen"): record https://zenodo.org/records/24749833, version DOI 10.5281/zenodo.24749833, concept DOI 10.5281/zenodo.19210728. Upload and publication with workflow `zenodo-v5-candidate.yml`, runs 46890845260 (upload) and 46892114880 (publish), paired run 46890465850, package source commit `997c32edbddd6d345a533dc868b412100bd6e0c9` (merge of PR #592; PR #592 set the v5-r04 status table as a longtable after the first upload run 46889318952 stopped on an overfull vbox, no content change), full Companion only. Draft files checked before publication (7 files: full PDF, English sources zip, qam.sqlite3, manifests, README, checksums; no LLM training files). Preview checked after publication (`zenodo-fix-preview.yml`, run 46894701699): `Quantum_Sphaera_Companion_v5_9_0_full.pdf`, nothing to fix. Published together and cross-linked: German preprint 0.8.0 (10.5281/zenodo.24749856), "One Object, Three Frames" 1.5.0 (10.5281/zenodo.24749857), QAM paper 1.2.0 (10.5281/zenodo.24749832). The notes below are kept as they were.

Status (2 December 2026): release files prepared; the author approved reservation and publication of all four works on 2 December 2026
("Reservieren und veröffentlichen"). DOIs reserved on 2 December 2026: Companion v5.9.0 10.5281/zenodo.24749833 (deposition 24749833),
German preprint 0.8.0 10.5281/zenodo.24749856, "One Object, Three Frames" 1.5.0 10.5281/zenodo.24749857, QAM paper 1.2.0 10.5281/zenodo.24749832.
Upload and publication follow after the merge of the stamping PR.

- Target version: v5.9.0 (full Companion only, as from v5.7.0).
- Version DOI: 10.5281/zenodo.24749833 (reserved 2 December 2026; from now on `deposition_id=24749833` only).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.8.0, DOI 10.5281/zenodo.24685167, record https://zenodo.org/records/24685167 (published 30 November 2026).
- Metadata draft: `release/zenodo/metadata_v5_9_0.json` (publication date provisional, 2026-12-02). The `isSupplementedBy` entries for the
  German preprint 0.8.0, "One Object, Three Frames" 1.5.0 and the QAM paper 1.2.0 are added once their DOIs are reserved (standing rule of 28 November 2026).
- Prepared together with the German preprint 0.8.0 (`release/preprint-de-v0.8.0/README.md`), "One Object, Three Frames" 1.5.0
  (`release/papers/physics-standalone-1.5.0-prep.md`) and the QAM paper 1.2.0 (`release/papers/qam-standalone-1.2.0-prep.md`; tool side only,
  author decision of 2 December 2026).

## What is new

Research layers v5-r01 to v5-r05, the first rounds of the series v5-rNN (in `sources/research/parts/v5-research-layers.tex`):

- v5-r01 (AIPR revision, with addendum A of 1 December 2026): corrected proof of the conditional chirality selection (rank 4 on ℂ⊗𝕆, the
  signed-permutation argument belongs to r60), Tr Y³ = 8 Tr y³, γ_L as the mutual Lorentz factor of M and M̄, outer conjugation ϑ; units of the
  action, the depth scale and the OP5 read-outs; Lean `QSFormal.Ladungen` docstring.
- v5-r02 (H335–H338): the frame swap on the coloured block; a copy-invariant quantity of the quarks, K_q = ⅓ + tan²χ/6 with free charge phase;
  correction of the reasoning of H178; strand halted.
- v5-r03 (H341–H346, H348–H354): copy and Dixon dictionaries exclude each other; the flow of time; the HC as a step in depth; the two-probe picture
  of gravitation; the line in Einstein–Cartan; the light line as a spinor band, on the ring and its Hopf layer; Casimir bridge at the seam (I8).
- v5-r04 (H311–H334, H339, H340): the two of K = 2 from the HC; the counting postulate and ½ ln 3; t = it as a swap; limits and running of
  β_sym (way-out (a)); the first kick ½ : ½ and the sign of δ_CP relative to the time direction (H325); mirror between leptons and quarks; Koide
  values of the quarks (H333 conjecture, outside the register); fourth generation and sterile particle refuted.
- v5-r05: dated register of the model state and its predictions for v5.9.0 (Stand 2 December 2026), successor of r85 with r86.14.

## Predictions of this version (summary of v5-r05)

All 27 prediction rows of v5.8.0 carry over **unchanged**, and so does every dependency row of the machine form; none is added or withdrawn.
Normal ordering; Σm_ν = 59.30 ± 0.24 meV; m₁,₂,₃ = 0.379 / 8.808 / 50.11 meV; m_β = 8.87 meV; m_ββ 1.29–4.00 meV; R; sin²θ₁₂ readings H9 (0.30862),
H176 (0.3019), minimal (0.3195) and full model (0.30405); full model sin²θ₁₃ 0.02180, sin²θ₂₃ 0.49449, |δ_CP| = 101.5° (sign not fixed);
Ω_m = 0.30185; m_W = 80.3615 GeV (counting postulate); m_τ.

| Row | v5.8.0 | v5.9.0 | Reason |
|---|---|---|---|
| γ_L (H15, H96, H112) | reading not named; article 1.4.0: M against T | mutual Lorentz factor of M and M̄ | error of naming (v5-r01) |
| sign of sin δ_CP | not fixed; S1 (H125) only | not fixed; H325 relative to the time direction under three settings; H125 in the Dixon dictionary | model progress (H324–H326, v5-r03) |
| Ω_M = β² | identification, today | today only (way-out (a)) | model progress (H319, H323) |
| K = ⅔ | postulate J | postulate J; fixed under the swap as a reading | model progress (H311, H317, H322) |
| number of generations | three, implicit | three; fourth refuted, no sterile singlet | model progress (H339, H340) |

No value moves. Recorded, not registered: sin δ_CP < 0 (258.49°) relative to the time direction of the own branch (H325); the alternative m_W
reading 80.3572 GeV. Outside the register: the conjecture of H333 (K_Down = ¾, K_Up = 8/9). The binding table is layer v5-r05.
Machine form: `qam/recipes/data/register_v5_9_0.json` (frozen hash 807dc206… with the reserved DOI).

## Validation done in the preparation

See the PR description.

## Scope

This minor version changes content, not the status of the open physical questions. OP1 to OP5, C5 and C6/T2 remain open. The
counting rule and the equal standing of the frames are postulates; SÂ ⇔ position (N) is a setting. φ is a measured input. No prediction is
decided by data. No guard is closed by the release.

## Next steps needing the author's approval

1. Reservation of the version DOIs (Companion as new version of 24685167; preprint 0.8.0 as new version of 24685192; One Object, Three
   Frames 1.5.0 as new version of 24685199; QAM paper 1.2.0 as new version of 24685175).
2. DOI stamping (`qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in
   `tools/qs.py`, register `register_v5_9_0.json` with new frozen hash, `AGENTS.md`, preprint and papers), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Candidate build, upload with `replace_files=true` and `default_preview` set to the full PDF; check of the draft and its preview.
4. Publication; afterwards tags and GitHub releases (standing rule) and the preview check.
