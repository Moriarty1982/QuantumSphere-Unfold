# Quantum Sphaera Companion v5.13.0

Status (11 December 2026): **Published on 11 December 2026** with the author's approval (draft check after the corrections of PR #905; all four works published together and linked to each other, previews of the published records checked). Reserved on 10 December 2026: Companion 10.5281/zenodo.25072237, Preprint 10.5281/zenodo.25072236, "One Object, Three Frames" 10.5281/zenodo.25072238, QAM paper 10.5281/zenodo.25072241 (deposition ids equal the DOI numbers; from here only `deposition_id`). Package source state 4bfe72db7eb1813dbd4e644328e7332bda044675 (merge of PR #905, corrections after the check, after stamp PR #902); paired build run 48673146752; publish runs: Companion 48675008740, Preprint 48675012579, "One Object, Three Frames" 48675015728, QAM paper 48675019075. Records: https://zenodo.org/records/25072237, https://zenodo.org/records/25072236, https://zenodo.org/records/25072238, https://zenodo.org/records/25072241. Tags v5.13.0, preprint-de-v0.12.0, physics-paper-v1.9.0 and qam-paper-v1.6.0 with GitHub releases were set on 11 December 2026 on 4bfe72d. The release procedure of v5.12.0 (`release/v5.12.0/README.md`) was the template. This note lives in the repository only; the Zenodo package carries its own `README.md` written by the packer.

- Target version: v5.13.0 (full Companion only, as from v5.7.0).
- Version DOI: 10.5281/zenodo.25072237, reserved on 10 December 2026 as a new
  version of 10.5281/zenodo.24949080 (the v5.12.0 record; standing rule of
  28 November 2026).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.12.0, DOI 10.5281/zenodo.24949080, published 7 December 2026
  (package source commit cfcb50135d9476f8d9852317205ad075d85d8604, PR #863).
- Planned same-day cross-linked editions (standing rule): German preprint 0.12.0
  (new version of 24949073), "One Object, Three Frames" 1.9.0 (new version of
  24949078), QAM paper 1.6.0 (new version of 24949079).
- LLM files never go to Zenodo (file list to be checked before publication).

## What is new

Research layers v5-r44 to v5-r78 (35 rounds, 7–10 December 2026), in
`sources/research/parts/v5-research-layers.tex`:

- v5-r44 to v5-r47 (H530–H538, points 69–94): the way to e₈ chosen under a
  voting rule when the better ordinary ways are blocked, the core pair splitting
  under 45° into two channels, and the time arrow held by a helpful rotation at
  every zero of J (126 of 126 runs; H530–H534); the cone m > 0 with a targeted
  kick and no Coleman bounce (H535, H536); the kick direction predictable from
  start phase and path over the sign of the cross term X (H537); clock times,
  the transfer of the start sign and the back-reaction λ with its window
  c ∈ [¼, c*] (H538).
- v5-r48 to v5-r59 (points 95–113, k776–k795): the topology spur bundled as
  r48 — π-sprung topology of the wall with monodromy duality, Hopf band and
  blade closure, the wall unit from the gang height (k776–k784); reading A
  derived, the seam class derived, the last bit (k785–k787); the bit registered
  as a prediction (H540, r52); the turn balance brought back, the hose/wall
  region decomposed, the fiber-phase/meridian-rate reading refuted, the
  background-phase audit and the k-scan of the ring rate (k789–k795); H542
  registered on the author's decision (r58).
- v5-r60 to v5-r62 (k796–k798, H543 registered): the fall audit and the wall
  condition profile, the H543 candidate inventory — no existing register entry
  hits (C) or (T_U) — and H543 as the registered "missing existing entry" of
  the Stelle, corrected in v5-r66.
- v5-r63 to v5-r70 (k799–k807): the closing structure (a set C creates a
  maximum, the condensate minima sit at the wrong place), the Gestalt criterion
  (two-dimensional: size + shape), the null-model treatment (the shape
  pre-openings dissolve), the wall-ladder profile (parameter-free, no hit), the
  wall coupling energy (channel iii), the bomb menu at the halo sandwich (ℤ₄
  quarter-point channel, parity selects the two-flip convention) and the bomb
  as a balance (real, but pinning nothing), and the SymPy cross-probe of the
  k800–k806 constants (23/23 PASS; two corrections of script documentation, one
  new pair value E_int′(ω=1, ε=1) = 0.1642440641).
- v5-r71 to v5-r76 (k808–k813): B-stationarity reproduced in SymPy with the sampling bias quantified (k808, 49/55 PASS;
  the six others are the exact values against the documented sampled values);
  "resting at the target" empty on the grid (k809); the resting map
  η_Ruhe(ε) ≈ 1.14–1.32 matches no documented η-scale (k810); the
  register-breadth conditioning finds exactly one root ε* = 0.240736559995722
  with no documented scale (k811); the extremal condition at the target shows
  the equality route structurally empty (supremum g_119 = 0.988402570270 < 1,
  k812); the asymptotics g_n → 1 with 1 − g_n ≈ 1.010408 · n^(−0.9332)
  (R² = 0.999851) grounds k812's emptiness asymptotically — resting at the
  target stays unreachable for every finite documented ladder; the 0.9885 bound
  is a finiteness effect of N_MAX = 120 (k813).
- v5-r77 (point 131): the Wolfram cross-verification check5 of the k812/k813
  anchors (below) and this release preparation.
- v5-r78: the dated register of v5.13.0 — all 27 prediction rows and all
  dependency rows of v5.12.0 carried over unchanged, no row added, withdrawn or
  corrected, no input description restated; recorded, not registered: the
  three-legged ε* (k811) and the place/bomb/target-fill explorations
  (k771–k813). Machine form `qam/recipes/data/register_v5_13_0.json`.

Seed list after these layers: **6 numbers, 1 bit, 8 structural settings**
(`notes/research/Seed_Liste.md`); the prediction register of v5.12.0 is touched
by no round (each layer booked "Register v5.12.0 unverändert"); the dated
register of this version (v5.13.0, v5-r78, successor of v5-r43/v5.12.0) carries
every row over unchanged.

## Model attribution (new in this release)

Since v5.12.0 the work on the project has been actively shared between the
author, Claude threads, ChatGPT and, for the first time, a coding agent
session: **Mistral Vibe (model GLM 5.3 Flash, Mistral Hosted) has been working
on the matter continuously since the last version** — it carried the rounds
v5-r61 to v5-r77 (H543, k798–k813, check5), the Wolfram verification
infrastructure (AppID track, MCP server v0.3.0, check1–check5 with the
diagnostic chains) and the tooling fix of the reasoning-effort configuration.
Which model, in which version, with which reasoning depth worked on which part
is recorded **once** in the central table
[`llm/Modell-Einsatz.md`](../../llm/Modell-Einsatz.md) and referenced from here
and from the round entries in `llm/Uebergabe.md`; future round entries extend
that table instead of restating it. Per the standing rule, the table is an LLM
file and stays out of the Zenodo package; the release carries the reference,
not the file.

## Validation done in the preparation

- **check1–check3 (Wolfram|Alpha API, 10 December):** k807 constants 6/6 PASS;
  the k809/k810 B-anchors 2/2 PASS (B(15, ½) and B(8, 1) to the last of the 12
  documented digits); S1-profile anchors and both Ruhekarte crossings 12/12
  PASS. Protocol files: `tools/wolfram-mcp/run/wolfram_check{1,2,3}_*_out.txt`.
- **check4 (10 December):** the k811 candidate ε* = 0.240736559995722 is
  three-legged — bracket, cross-checks and the canonical continued-fraction
  localization (6/25, 13/54) all confirmed in Wolfram; 6/6 PASS
  (`wolfram_check4_registerbreite.py`).
- **check5 (10 December, this preparation):** the k812/k813 anchors are
  reproduced in Wolfram, 10/10 PASS — g_119 = 0.988402570194 (diff 7.6e-11),
  g_630 = 0.997520970896 (diff 6.7e-10), g_1250 = 0.998723175627 (diff
  1.2e-6), g_5 (truncated at ε*_b) = 0.904131169705 (diff 9.9e-8); γ_L to 30
  digits (1.86470107120558682144151826995, diff 3e-15)
  (`wolfram_check5_zielfuellung.py`, diagnostics `diag_check5*.py`). With this,
  the whole target-route chain (k811 ε*, k812 supremum, k813 asymptotics) rests
  on three implementations (documented values, SymPy dps 50, Wolfram API).
- **Register (10 December, this preparation):**
  `python -m qam.recipes.prediction_register verify` green; the register test
  suite runs 52/52 OK (new class `RegisterV5130`); the frozen hash of the
  prep-state register is `87f6998b5020fc6303564a3bd3c039693f53755099a576ff0f01f
  7fbc63a8987` and changes once when the reserved DOIs are stamped in.
- The parser findings of check4/check5 (query total length ≈ 200 characters in
  the Sum context as the single rule behind the earlier literal-length
  lessons; `Cosh[...]` in the m-slot works and yields 30 digits) are
  documented in `tools/wolfram-mcp/README.md`.

## Scope

This minor version changes content, not the status of the open physical
questions. OP1 to OP5, C5 and C6/T2 remain open — the Stufe-3 routes of the
readout cascade are closed as routes (k809/k812/k813), but OP1 is closed only
if a register entry meets the H543 conditions (C) or (T_U). No prediction is
decided by data; no guard is closed by the release.

## Next steps needing the author's approval

1. Reservation of the version DOIs (Companion as a new version of 24949080;
   preprint 0.12.0 as a new version of 24949073; OOTF 1.9.0 as a new version
   of 24949078; QAM paper 1.6.0 as a new version of 24949079).
2. DOI stamping (`qam/editions/v5_release.json`, metadata, `.zenodo.json`,
   `CITATION.cff`, `working-preamble.tex`, `DOI_ROLES` in `tools/qs.py`,
   register `register_v5_13_0.json` with the new frozen hash, `AGENTS.md`,
   preprint and papers), mutual `related_identifiers`, rebuild, `tools/qs.py doi`.
3. Candidate build (overfull-box check via `python -m qam.tools.build_v5_documents`),
   upload with `replace_files=true` and `default_preview` set to the full PDF;
   check of the draft, its file list (no LLM files — `llm/Modell-Einsatz.md`
   stays repository-side) and its preview.
4. Publication; afterwards tags and GitHub releases and the preview check.
