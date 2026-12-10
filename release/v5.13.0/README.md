# Quantum Sphaera Companion v5.13.0

Status (10 December 2026): **DRAFT — prepared, not yet published.** The release
procedure of v5.12.0 (`release/v5.12.0/README.md`) is the template; the steps
needing the author's approval are listed at the end. This note lives in the
repository only; the Zenodo package will carry its own `README.md` written by
the packer.

- Target version: v5.13.0 (full Companion only, as from v5.7.0).
- Version DOI: to be reserved as a new version of 10.5281/zenodo.24867351 (the
  v5.12.0 record 10.5281/zenodo.24949080; standing rule of 28 November 2026).
- Concept DOI: https://doi.org/10.5281/zenodo.19210728
- Predecessor: v5.12.0, DOI 10.5281/zenodo.24949080, published 7 December 2026
  (package source commit cfcb50135d9476f8d9852317205ad075d85d8604, PR #863).
- Planned same-day cross-linked editions (standing rule): German preprint 0.12.0
  (new version of 24949073), "One Object, Three Frames" 1.9.0 (new version of
  24949078), QAM paper 1.6.0 (new version of 24949079).
- LLM files never go to Zenodo (file list to be checked before publication).

## What is new

Research layers v5-r44 to v5-r76 (33 rounds, 7–10 December 2026), in
`sources/research/parts/v5-research-layers.tex`:

- v5-r44 to v5-r48 (H530–H539, points 69–102): the e₈ way as a tunnel way and
  the Wahlregel as an arrow of time (H530–H534, H535–H537), thawing of the S2
  ladder (H528, held in part), μ = ¾ at the de Sitter instant (k754, H523,
  H525), the topology test for OP1 and the building of the Stelle (k771–k773,
  bundled as r48 with the k776–k781 topology spur).
- v5-r49 to v5-r59: the Stelle built against the profile A1–A5 — the
  oscillator class is refuted as a whole (k771–k775: coupling energy, free
  energy, resonance, running coupling, occupation — five computations, one
  verdict, with the Wolfram cross-probes of the Nachhol series), the inverse
  question answered (k774: the required ε(η)-slope profile), and the
  exploration registrations H540 (r52) and H542 (r58).
- v5-r60 to v5-r62 (k796–k798, H543 registered): the fall audit and the wall
  condition profile, the H543 candidate inventory — no existing register entry
  hits (C) and (T_U) — and H543 as the registered "missing existing entry" of
  the Stelle.
- v5-r63 to v5-r70 (k799–k808): the closing structure (set C creates a maximum,
  condensate minima at the wrong place), the Gestalt criterion
  (two-dimensional: size + shape), the null-model treatment (the shape
  pre-openings dissolve), the wall-ladder profile (parameter-free, no hit),
  the wall coupling energy (channel iii, step 2), the bomb menu at the halo
  sandwich (ℤ₄ quarter-point channel, parity selects the two-flip convention),
  the bomb as a balance (real, but pinning nothing), and the SymPy
  cross-probes of the k800–k806 constants (23/23 PASS) and B-stationarity.
- v5-r71 to v5-r76 (k809–k813): the Stufe-3 routes of the readout cascade —
  "resting at the target" is empty on the grid (k809), the resting map
  η_Ruhe(ε) ≈ 1.14–1.32 matches no documented η-scale (k810), the
  register-breadth conditioning finds exactly one root ε* = 0.240736559995722
  with no structural identification (k811), the extremal condition at the
  target shows the equality route is structurally empty
  (supremum g_119 = 0.988402570270 < 1, k812), and the asymptotics g_n → 1
  with 1 − g_n ≈ 1.010408 · n^(−0.9332) (R² = 0.999851) grounds k812's
  emptiness asymptotically — resting at the target stays unreachable for every
  finite documented ladder; the 0.9885 bound is a finiteness effect of
  N_MAX = 120 (k813).
- Tooling (repo-side, validation infrastructure): the Wolfram|Alpha API track
  with the author's AppID (first working Wolfram verification of the project),
  the Wolfram MCP server v0.3.0 (registered in Vibe and Codex), and the
  independent cross-computation chain check1–check5 (below).

Seed list after these layers: **6 numbers, 1 bit, 8 structural settings**
(`notes/research/Seed_Liste.md`); the register of v5.12.0 stays unchanged
except for the exploration-registrations H540, H542, H543 noted above, which
enter the dated register of this version (v5.13.0, successor of v5-r43/v5.12.0).

## Model attribution (new in this release)

Since v5.12.0 the work on the project has been actively shared between the
author, Claude threads, ChatGPT and, for the first time, a coding agent
session: **Mistral Vibe (model GLM 5.3 Flash, Mistral Hosted) has been working
on the matter continuously since the last version** — it carried the rounds
v5-r61 to v5-r76 (H543, k798–k813), the Wolfram verification infrastructure
(AppID track, MCP server v0.3.0, check1–check5 with the diagnostic chains) and
the tooling fix of the reasoning-effort configuration. Which model, in which
version, with which reasoning depth worked on which part is recorded **once**
in the central table [`llm/Modell-Einsatz.md`](../../llm/Modell-Einsatz.md)
and referenced from here and from the round entries in `llm/Uebergabe.md`;
future round entries extend that table instead of restating it. Per the
standing rule, the table is an LLM file and stays out of the Zenodo package;
the release carries the reference, not the file.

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
