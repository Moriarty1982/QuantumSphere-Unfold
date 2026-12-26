# Quantum Sphaera Companion v5.17.0 — published

**Published on 26 December 2026** with the author's go ("veröffentlichen"): Version DOI [10.5281/zenodo.25666594](https://doi.org/10.5281/zenodo.25666594), [Zenodo record 25666594](https://zenodo.org/records/25666594), [GitHub release v5.17.0](https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/v5.17.0). Concept DOI 10.5281/zenodo.19210728; predecessor v5.16.0 (10.5281/zenodo.25453434, record 25453434). The companion articles were published the same day as new versions: German preprint 0.16.0 (10.5281/zenodo.25668576, record 25668576), One Object, Three Frames 1.13.0 (10.5281/zenodo.25668577, record 25668577), QAM paper 1.10.0 (10.5281/zenodo.25668582, record 25668582); prep PRs #1094/#1095/#1096, stamp PR #1097, payload PR #1098.

Reservation: dry run 51997673667, reservation run 51997891642 (draft 25666594, branched from v5.16.0 record 25453434); metadata fix PR #1089 (isNewVersionOf -> v5.16.0); DOI stamp PR #1090; LF restore PR #1091 (PR #1083 had switched v5-research-layers.tex to CRLF); overfull fixes PR #1092 (7 boxes -> 0). Package source state 63c6b2ba81db55abb7e5511a6ee11ef30f23e539 (merge of PR #1092); paired build run 52003725194 (364 input checksums, 0 findings); upload run 52004138315 (7 files, checksums verified, default preview Quantum_Sphaera_Companion_v5_17_0_full.pdf); publish run 52004643390; preview check run 52005228732 (correct). MD5 of the published files: see upload log run 52004138315.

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
