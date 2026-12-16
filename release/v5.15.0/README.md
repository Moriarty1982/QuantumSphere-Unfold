# Quantum Sphaera Companion v5.15.0

Status (16 December 2026): **In preparation, not published. DOIs reserved on 16 December 2026** with the author's approval (decision card, 19:00 UTC): Companion 10.5281/zenodo.25303952, Preprint 0.14.0 10.5281/zenodo.25303951, "One Object, Three Frames" 1.11.0 10.5281/zenodo.25303954, QAM paper 1.8.0 10.5281/zenodo.25303953 (deposition ids equal the DOI numbers; from here only `deposition_id`; reservation runs 49879225476, 49879241354, 49879256193, 49879261584). Preparation merged as PR #1003 (c8e03f5f). The public baseline stays v5.14.0 (10.5281/zenodo.25220578) until publication. The draft was started by Codex on the author's computer (branch `codex/v5.15.0-draft`, commit b39a8e54 on top of main b920ed41, PR #1002) and completed in the cloud thread "Veröffentlichung vorbereiten" (Claude Opus 5.5). The release procedure of v5.14.0 (`release/v5.14.0/README.md`) is the template. This note lives in the repository only; the Zenodo package carries its own `README.md` written by the packer.

- Target version: v5.15.0 (full Companion only, as from v5.7.0).
- Version DOI: https://doi.org/10.5281/zenodo.25303952 (deposition 25303952, a new version of 10.5281/zenodo.25220578).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.14.0, DOI 10.5281/zenodo.25220578, published 15 December 2026 (package source commit eaa00b849ba360ee4ea95705b4edd5fd792a1974, PR #986).
- Same-day cross-linked editions (standing rule): German preprint 0.14.0 (new version of 25220579), "One Object, Three Frames" 1.11.0 (new version of 25220585), QAM paper 1.8.0 (new version of 25220584).
- Metadata: `release/zenodo/metadata_v5_15_0.json`, `metadata_preprint_de_0_14_0.json`, `metadata_physics_standalone_1_11_0.json`, `metadata_qam_standalone_1_8_0.json`.
- LLM files never go to Zenodo (file list to be checked before publication).

## What is new

Research layers v5-r114 to v5-r135 (22 layers, 15–16 December 2026), in `sources/research/parts/v5-research-layers.tex`:

- v5-r114 to v5-r118 (H604–H608): the penalty on the field and its band edges. Time reversal C as a penalty is the J_B penalty rotated by π/2; the edge of the stable band follows sin θ* = 1/(4λ) exactly; "detuning = frequency" (λ = ½) and the full-stability point λ = ¼ (rapidity ½ ln 3) have no reason in the stock; "T branch at rest" is the light point P. Verdicts: only renamed or partly carrying by the wording of the advance rule; nothing derived.
- v5-r119 to v5-r123 (H609–H613): Koch and Julia readings of the penalty and of the counting. λ = ¼ is the Koch scale ratio 1/3 renamed; the Koch surface reproduces the M rule; the Julia dimension δ = 1.2962 at γ = 0 gives no β in the window; the γ_T hit of the Julia rate (|μ|^{1/3} = 0.25036) is not an identity (p_global = 0.0108). Correction of the scope of H609 c and H610 c (self-similar structures exist in the stock as boundary readouts).
- v5-r124 to v5-r128 (H614–H618): counting at the light point and counting ladders. γ_P gives no penalty rate; three copies per scale need a surface in the band [2.2688, 2.5769); the nearness γ_P ≈ β_sym/2 is no finding (p₂ = 0.076); one weight ladder does not explain both nearnesses; no reason for dimension d = 2 of the counting surface.
- v5-r129 (H619): the seam crossings of the light line form a quasicrystal of time and light (three-gap theorem, low discrepancy); carries kinematically, set by the seam angle cos τ₀ = −7/11, no dynamics forced.
- v5-r130 to v5-r134: five retrospective explorations of the Heisenberg compensator (disc coordinate and hyperbolic defect, transport around the seven Fano lines, complementarity and Maslov indices of the return path, first-passage steps 7 and 25, wall matrices). No blind test, no new prediction; the measurement depth only shifts the earliest change of the preferred output side, and both computations assume the offset of the site.
- **v5-r135: the dated register of v5.15.0** — every row and every dependency row of v5.14.0 unchanged, no correction; Z4 stays ⅔. Machine form `qam/recipes/data/register_v5_15_0.json` (generator in `notes/research/v5_r135_prediction_register/`).

Seed list after these layers: **6 numbers, 1 bit, 8 structural settings** (unchanged). OP1 to OP5 stay open.

Articles: preprint 0.14.0 (199 pages), "One Object, Three Frames" 1.11.0 (131 pages) and QAM paper 1.8.0 (70 pages) carry the findings in their chapters (current state in the main text, appendix "changes per version" extended). The QAM paper also works through the five points of the AIPR triage roadmap (frame preservation along paths with holonomy, unfolding proposition for accepted records, proved-versus-tested table for Lean, secure-boot guarantees narrowed to the limits of pattern matching, corrected Exercise 2.1). Moving the main progress (OP1 wall chain, OP5 time arrow) to the front of preprint and OOTF is planned after the CI and folder rebuild (author's plan of 11 December 2026), pending the author's decision.

## Validation done in the preparation

- `python tools/release_check.py`: v5.15.0, 33 documents, 0 errors.
- Register: `qam/recipes/test_prediction_register.py` 56 tests passed; research MCP `compare-registers` v5.14.0 → v5.15.0: consistent, 27 unchanged, no dependency row moved. Frozen hash of the prep-state register `159461b096846ae8508103ade4196c45d44024ee6c8586409fe8a6edda21d75a`, after stamping the reserved DOIs `d16d39f01bd7e6af9ed9bf827d2e5fe907f071424091fe9eb74d971980e5f8de`.
- Companion candidate built locally with `python3 -m qam.tools.build_v5_documents` (TeX Live): `Quantum_Sphaera_Companion_v5_15_0_full.pdf`, 0 overfull boxes.
- Articles built locally (3× pdflatex): preprint 0 overfull, OOTF 0 overfull, QAM paper 0 overfull.

## Scope

This minor version changes content, not the register values or the status of the open physical questions. OP1 to OP5, C5 and C6/T2 remain open. No prediction is decided by data; no guard is closed by the release.

## Next steps needing the author's approval

1. ~~Reservation of the version DOIs~~ (done 16 December 2026).
2. ~~DOI stamping~~ (done: stamp PR #1004, merge a9806bcf6f58176be7c13ce7ff8f8add826ff549 = package source state). DOI stamping (stamp PR) (`qam/editions/v5_release.json`, metadata, `.zenodo.json`, `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in `tools/qs.py`, `register_v5_15_0.json` with the new frozen hash, `AGENTS.md`, preprint macros and pinned links of the v5-r114 to v5-r135 citations, `paper_release.py stamp` for both papers), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Drafts uploaded 16 December 2026 (unpublished): companion 25303952 from paired run 49883122601 (dry run 49884179966, upload 49884566484, 7 files verified, preview = full PDF); preprint 0.14.0 25303951 (run 49884147758); OOTF 1.11.0 25303954 (run 49883248998); QAM paper 1.8.0 25303953 (run 49883253454). Published 16 December 2026 after the author's approval (decision card 19:52 UTC): preprint run 49889769290, OOTF 49889773985, QAM paper 49889778742, companion 49890280172. Preview check (`zenodo-fix-preview.yml`, `apply=false`): all four correct (runs 49891767808, 49891772754, 49891778544, 49891783516). Candidate build, upload with `replace_files=true` and `default_preview` set to the full PDF; check of the draft and its file list (no LLM files); publication; preview check (`zenodo-fix-preview.yml`, `apply=false`).
4. Notes PR (AGENTS baseline, status of the four release notes), tags v5.15.0, preprint-de-v0.14.0, physics-paper-v1.11.0, qam-paper-v1.8.0 on the package source state (Remote Control on the author's computer), pull of the local clone.
