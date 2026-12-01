# Quantum Sphaera Companion v5.8.0

**Published on 30 November 2026 with the author's approval** (decision card 13:13 UTC): record https://zenodo.org/records/24685167, version DOI 10.5281/zenodo.24685167, concept DOI 10.5281/zenodo.19210728. Upload and publication with workflow `zenodo-v5-candidate.yml`, runs 46429975663 (upload) and 46430747993 (publish), paired run 46429640443, package source commit `501ea11260e3298c33e73156bbbc6ac095b32552` (merge of PR #528), full Companion only. Preview checked after publication (`zenodo-fix-preview.yml`, run 46431819276): `Quantum_Sphaera_Companion_v5_8_0_full.pdf`, nothing to fix. Published together and cross-linked: German preprint 0.7.0 (10.5281/zenodo.24685192), "One Object, Three Frames" 1.4.0 (10.5281/zenodo.24685199), QAM paper 1.1.0 (10.5281/zenodo.24685175). The notes below are kept as they were.


**Reserved on 30 November 2026 with the author's approval** (decision card, 13:13 UTC, "Reservieren und veröffentlichen"): Zenodo draft 24685167, version DOI 10.5281/zenodo.24685167 (workflow "Zenodo Release", run 46426402012, new version of 24648448). From now on `deposition_id=24685167`. Companion articles reserved in the same step: German preprint 0.7.0 10.5281/zenodo.24685192 (run 46426554320), "One Object, Three Frames" 1.4.0 10.5281/zenodo.24685199 (run 46426559042), QAM paper 1.1.0 10.5281/zenodo.24685175 (run 46426405602; concept DOI of the QAM record 10.5281/zenodo.24655029). DOIs stamped in `qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES`, the register (new frozen hash f5d49356…) and the articles. The text below is the preparation note.


Status (30 November 2026): release files prepared on branch and PR. **No Zenodo step has been taken.** Reservation, upload and
publication each need the author's explicit approval (`AGENTS.md`). The preparation follows the author's "weiter" of
30 November 2026 (next step after the research strands were halted: prepare v5.8.0).

- Target version: v5.8.0 (full Companion only, as from v5.7.0).
- Version DOI: to be reserved (use `new_version_of=24648448` only for the reservation, afterwards `deposition_id`).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.7.0, DOI 10.5281/zenodo.24648448, record https://zenodo.org/records/24648448 (published 29 November 2026).
- Metadata draft: `release/zenodo/metadata_v5_8_0.json` (publication date provisional, 2026-11-30). The `isSupplementedBy` entries for the
  German preprint 0.7.0, "One Object, Three Frames" 1.4.0 and the QAM paper 1.1.0 are added once their DOIs are reserved (standing rule of 28 November 2026).
- Prepared together with the German preprint 0.7.0 (`release/preprint-de-v0.7.0/README.md`), "One Object, Three Frames" 1.4.0
  (`release/papers/physics-standalone-1.4.0-prep.md`) and the QAM paper 1.1.0 (`release/papers/qam-standalone-1.1.0-prep.md`).

## What is new

Research layers v4.10.0-r82 to r86 (in `sources/research/parts/v4100-post-release-layers.tex`):

- r82 (H281–H295, with addendum r82.16 for H283): reasons sought for the null wall u² = 0 of the rapidity reading (H284–H287: four
  restatements, no reason; balance in the notes); the input ½ as the weight of the spin lift in G = −L(e₈)(½ + J), rapidity exactly ½ ln 3
  (H288); sector exchange as a wall operation (H281 partly holds) and the read-out question (H282 refuted); leak shear as an exact sl(2) triple
  (H289); the complex language ℂ ⊕ ℂ⁷ of the sedenions with one product formula (H290) and the visibility theorem for kernel phase sums (H291);
  φ is not a spread (H292, H294 refuted); the sign bit SÂ is equivalent to position (N) of the generations, set (H293, H295); the pitch of the
  rippled wall gives no scale (H283 refuted).
- r83 (H296, H297): the frames as electrically and magnetically dominated field states; the axis of Convention F fixed by convention of the
  author, port V1; role of the compensator; no number changes. r83.7: unit of the rapidity reading under V1.
- r84 (H298–H300): the position of the generations is not founded (three tests, partly hold); orthonormality numerical; correction of the
  reading of H298 (r84.3); both pictures of the generations one orbit Θ = ψ∘g; strand halted by the author.
- r85: dated register of the model state and its predictions for v5.8.0 (Stand 30 November 2026), successor of r80 with r81.8.
- r86 (added on 30 November 2026 at the author's request, "pack das mit rein"): tests and explorations after r85 —
  H301–H303 (Higgs vacuum as a read-out of a fundamental field, refuted as a source of the numbers; the m_H = √γ_L·m_Z hit has no reason in
  the stock; the Hopf gap as a rotation in the depth, partly holds), the dependency map of the register rows k525 and its differentiable
  network k526, β_sym solved back from the measurements k527 (exploration, no readjustment), H304 (the counting gives the exponent ½ for the
  frame Planck length, not 3/2), H305 (geometry of the map, Teichmüller test refuted), H306–H308 (hypothesis against measurement with a
  check qubit, χ² read-out, whole register in χ²; explorations), H309–H310 (rotating three-head machine on the spinor band); r86.14 addendum
  to the register of v5.8.0.

## Predictions of this version (summary of r85)

All prediction rows of v5.7.0 (r80 with r81.8) carry over **unchanged**; none is added or withdrawn. Normal ordering; Σm_ν = 59.30 ± 0.24 meV;
m₁,₂,₃ = 0.379 / 8.808 / 50.11 meV; m_β = 8.87 meV; m_ββ 1.29–4.00 meV; R; sin²θ₁₂ readings H9 (0.30862), H176 (0.3019), minimal (0.3195) and
full model (0.30405); full model sin²θ₁₃ 0.02180, sin²θ₂₃ 0.49449, |δ_CP| = 101.5° (sign not fixed); Ω_m = 0.30185; m_W = 80.3615 GeV (counting
postulate); m_τ.

| Row | v5.7.0 | v5.8.0 | Reason |
|---|---|---|---|
| sign bit SÂ | setting, read off after the fact | setting; equivalent to position (N) of the generations; no reason found | model progress, restatement (r82.15, r84) |
| generation directions | orthonormality implicit | follows numerically (600/600), no proof | model progress (r84.1) |
| axis of Convention F | open (r70.2) | convention b_S, port V1 | author decision (r83.3) |
| φ | measured input | measured input; four origins excluded | model progress (r82.9–r82.12) |
| m_W alternative reading | ½ ln 3, 80.3572 GeV, not registered | unchanged, not registered; read-outs of r82.2 (0.548959 → 80.3421 GeV; 0.537511) recorded | model progress (r82.2–r82.7, r83.2(c)) |

No value moves. The full-model rows are not blind and count only against data published after v5.7.0. The binding table is layer r85.
Machine form: `qam/recipes/data/register_v5_8_0.json`.

## Validation done in the preparation

See the PR description (cloud container without pdflatex; the LaTeX build runs as check "paired-documents" on the PR).

## Scope

This minor version changes content, not the status of the open physical questions. OP1 to OP5, C5 and C6/T2 remain open. The
counting rule and the equal standing of the frames are postulates; SÂ ⇔ position (N) is a setting. φ is a measured input. No prediction is
decided by data. No guard is closed by the release.

## Next steps needing the author's approval

1. Reservation of the version DOIs (Companion as new version of 24648448; preprint 0.7.0 as new version of 24648449; One Object, Three
   Frames 1.4.0 as new version of 24648450; QAM paper 1.1.0 as new version of 24655030).
2. DOI stamping (`qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in
   `tools/qs.py`, register `register_v5_8_0.json`, `AGENTS.md`, preprint and papers), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Candidate build, upload with `replace_files=true` and `default_preview` set to the full PDF; check of the draft and its preview.
4. Publication; afterwards tags and GitHub releases (standing rule) and the preview check.
