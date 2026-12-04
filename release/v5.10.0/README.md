# Quantum Sphaera Companion v5.10.0

**Published on 4 December 2026 with the author's approval** (decision card "Reservieren und veröffentlichen"): record https://zenodo.org/records/24830837, version DOI 10.5281/zenodo.24830837, concept DOI 10.5281/zenodo.19210728. Upload and publication with workflow `zenodo-v5-candidate.yml`, runs 47336440022 (upload) and 47337058948 (publish), paired run 47336163630, package source commit `511de97394c33e26d61955af517e5a56665b7050` (merge of PR #683). Files: full Companion PDF, English sources archive, `qam.sqlite3`, build and package manifests, README, `SHA256SUMS.txt` (no LLM files). Preview checked after publication (`zenodo-fix-preview.yml`, run 47339491997): `Quantum_Sphaera_Companion_v5_10_0_full.pdf`, nothing to correct.

Status (4 December 2026): **DOIs reserved** with the author's approval (decision card "Reservieren und veröffentlichen"); upload and
publication follow with the same approval. Companion v5.10.0 10.5281/zenodo.24830837, German preprint 0.9.0 10.5281/zenodo.24830838,
"One Object, Three Frames" 1.6.0 10.5281/zenodo.24830839, QAM paper 1.3.0 10.5281/zenodo.24830842. From now on `deposition_id` only.

- Target version: v5.10.0 (full Companion only, as from v5.7.0).
- Version DOI: https://doi.org/10.5281/zenodo.24830837 (deposition 24830837, reserved 4 December 2026 as new version of 24749833).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.9.0, DOI 10.5281/zenodo.24749833, record https://zenodo.org/records/24749833 (published 2 December 2026).
- Metadata draft: `release/zenodo/metadata_v5_10_0.json` (publication date provisional, 2026-12-04). `isSupplementedBy` the German
  preprint 0.9.0 (24830838), "One Object, Three Frames" 1.6.0 (24830839) and the QAM paper 1.3.0 (24830842) (standing rule of 28 November 2026).
- Prepared together with the German preprint 0.9.0 (`release/preprint-de-v0.9.0/README.md`), "One Object, Three Frames" 1.6.0
  (`release/papers/physics-standalone-1.6.0-prep.md`) and the QAM paper 1.3.0 (`release/papers/qam-standalone-1.3.0-prep.md`; tool side only).
- Before the release: Windows CI test (`tests (windows-latest)`, `qam-batch.yml`) already sped up in PR #621 (3 December 2026); runs on
  4 December 2026 took 4:01 and 4:40 minutes. No further preliminary work is open (`notes/anleitungen/zenodo-release.md`, step 0.05).

## What is new

Research layers v5-r06 to v5-r18 (in `sources/research/parts/v5-research-layers.tex`):

- v5-r06 (H347, H355–H367): seed list as yardstick; the order of the neutrino masses follows from K = ⅔, φ, the trees and N̂ real (H357, holds);
  compensator weights from current conservation (H359); parts of the counting postulate on the Hopf sphere S³.
- v5-r07 (H368–H376): depth as ln r, the wall to M and the kernel; a mass wall of G (rates 3/2, 1/2); β = η stays set.
- v5-r08 (H377, H378): flow along x₈ with transverse momentum; branch of N̂ against the position of the generations.
- v5-r09 (H379–H381): K = ⅔ as the fair half of the kernel; quarter phase W; probe coframe of OP5.
- v5-r10, v5-r11 (H382–H403): mediator of W, compensator family, sign of Z2; strands Z2 and W halted.
- v5-r12 (H404–H406): seed list from 11 to 9 structural settings (S7 follows from S6, S5 dropped).
- v5-r13 (H407–H411): charge axis from the clock; CT-003 reduced to one bit.
- v5-r14 (H412, H413): a graviton faster than light excluded; tree and edge b = 0 share a factor; N̂ real has two roles.
- v5-r15 (H414, H415): N̂ real is the choice of the carrier s; S10 against S2; balance of the seed tests.
- v5-r16 (H416, H417): self-stabilisation refuted; seed landscape (85 worlds, no measure).
- v5-r17 (H418–H420): fourth direction (label for S4); position and sign of δ separate bits; fourth region carries the triple products.
- v5-r18: dated register of the model state and its predictions for v5.10.0 (Stand 4 December 2026), successor of v5-r05.

Seed list after these layers: 7 numbers, 2 bits, 9 structural settings (`notes/research/Seed_Liste.md`).

## Predictions of this version (summary of v5-r18)

All 27 prediction rows of v5.9.0 carry over **unchanged**, and so does every dependency row of the machine form; none is added or withdrawn.
Normal ordering; Σm_ν = 59.30 ± 0.24 meV; m₁,₂,₃ = 0.379 / 8.808 / 50.11 meV; m_β = 8.87 meV; m_ββ 1.29–4.00 meV; R; sin²θ₁₂ readings H9 (0.30862),
H176 (0.3019), minimal (0.3195) and full model (0.30405); full model sin²θ₁₃ 0.02180, sin²θ₂₃ 0.49449, |δ_CP| = 101.5° (sign not fixed);
Ω_m = 0.30185; m_W = 80.3615 GeV (counting postulate); m_τ.

Descriptive changes only, each with its reason (model progress): mass ordering follows from K = ⅔, φ, S3 and N̂ real (H357), not from the branch alone;
seed list named as bookkeeping; counting rule S2, K = ⅔ (Z2), N̂ real (S11), position (N) (S4), sign of δ_CP (B2) and the charge axis e₈/CT-003 carry the
findings of v5-r06 to v5-r17. Full table: `notes/research/v5_r18_vorhersage_register_v5_10_0/register_v5_10_0.md`. Newly recorded, not registered:
H347, H358 (backward determined), H417 (landscape), H412 (graviton). Outside the register: conjecture of H333.
Machine form: `qam/recipes/data/register_v5_10_0.json`.

## Validation done in the preparation

See the PR description.

## Scope

This minor version changes content, not the status of the open physical questions. OP1 to OP5, C5 and C6/T2 remain open. The
counting rule and the equal standing of the frames are postulates; SÂ ⇔ position (N) is a setting. φ is a measured input. No prediction is
decided by data. No guard is closed by the release.

## Next steps needing the author's approval

1. Reservation of the version DOIs (Companion as new version of 24749833; preprint 0.9.0 as new version of 24749856; One Object, Three
   Frames 1.6.0 as new version of 24749857; QAM paper 1.3.0 as new version of 24749832).
2. DOI stamping (`qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in
   `tools/qs.py`, register `register_v5_10_0.json` with new frozen hash, `AGENTS.md`, preprint and papers), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Candidate build (check `python -m qam.tools.build_v5_documents` for overfull boxes first), upload with `replace_files=true` and `default_preview` set to the full PDF;
   check of the draft, its file list (no LLM files) and its preview.
4. Publication; afterwards tags and GitHub releases (standing rule) and the preview check.
