# Quantum Sphaera Companion v5.17.0 — in preparation (not yet published)

Prepared on 26 December 2026. Status: **preparation PR only** — Zenodo reservation done on 26 December 2026 after the author's go ("veröffentlichen"): unpublished draft 25666594, reserved Version DOI 10.5281/zenodo.25666594 (reservation run 51997891642, dry run 51997673667, branched from v5.16.0 record 25453434); upload, publish and tag still pending.
Those steps require the author's explicit go (see `notes/anleitungen/zenodo-release.md`). Last published release: v5.16.0
(Companion DOI 10.5281/zenodo.25453434, Concept DOI 10.5281/zenodo.19210728).

## What changes

Research layers v5-r177 through v5-r181 (all merged to main via PRs #1083–#1087, CI 9/9 green, local LaTeX builds of
`sources/` and `sources/research` with 0 fatal errors, `release_check` 42 documents 0 errors):

- [Layer v5-r177](../../notes/research/v5_r177_satz7_h662/README.md) (H662): Satz 7 of H659 numerically belegt — the
  tangential exception family J = a·tau^{4/(q+2)} exists for all s (first in-repo evidence; mpmath 30 digits consistent).
- [Layer v5-r178](../../notes/research/v5_r178_dt_le0_h663/README.md) (H663): complement — at j_T=0, D_T<=0 no positive
  tangential family; D_T>0 is the existence threshold.
- [Layer v5-r179](../../notes/research/v5_r179_lokale_schliessung_h664/README.md) (H664): local closure — the exceptions
  are isolated (min J > 0 for every perturbation delta>0, 36/36 cases).
- [Layer v5-r180](../../notes/research/v5_r180_global_h665/README.md) (H665): global closure of OP5 — with Sätze 6/7 the
  level set {J=0} is locally codim 1, exception data have measure zero (Monte-Carlo 0/48); the barrier holds for almost
  all starts.
- [Layer v5-r181](../../notes/research/v5_r181_c5_h666/README.md) (H666): C5 answered — the detector threshold decides;
  exact vanishing of J only on the measure-zero families. Supplies OP1/C6 the closing condition "no exact vanishing
  almost everywhere".

## Caveats (carried into the Zenodo description)

No human has checked any proof. The codimension argument of v5-r180 was not counter-read by a second model instance.
Named residual gaps: D_T<=0 analytically, endings without power behavior, Satz 6' (h unbounded without
integral sigma^{-q/2} dt < infinity). Seed list unchanged (6 numbers, 1 bit, 8 settings); register v5.16.0 unchanged;
OP1's selective choices remain set, not derived. The published articles (preprint-de, physics-standalone, QAM paper)
stay at their v5.16.0 states — this release carries the Companion research layers only.

## Files in this preparation

- `release/v5.17.0/README.md` (this file; repo only, not part of the Zenodo package)
- `release/zenodo/metadata_v5_17_0.json` (version v5.17.0, predecessor = v5.16.0 DOI; description with the caveats)
- `qam/editions/v5_release.json` (version 5.17.0, date 26 December 2026; version DOI pending Zenodo reservation)
