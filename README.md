# Quantum Sphaera Companion

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25817907.svg)](https://doi.org/10.5281/zenodo.25817907)

Structure-first mathematical companion material for the Quantum Sphaera / Sphere Framework project.

## Current public release

**[Quantum Sphaera Companion v5.18.0](https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/v5.18.0)** · 31 December 2026 · [Zenodo record](https://zenodo.org/records/25817907) · [Version DOI 10.5281/zenodo.25817907](https://doi.org/10.5281/zenodo.25817907) · [All versions](https://doi.org/10.5281/zenodo.19210728)

Layers v5-r182 to v5-r234 (53 layers, tests H667 to H720) force the counting/mass channel split (H700, robust under rule families H701/H702), confirm Koide K = 2/3 externally through PDG 2026 (H708) with the model mass m_τ(6φ) on the Koide-exact PDG anchor (H709, H710), reproduce γ_W as a frame wall (H697/H698) and refute the OP1 Koide path (H695); OP1 stays locally closed but globally open, and OP2 to OP5, C5 and C6/T2 remain open. The [register](qam/recipes/data/register_v5_16_0.json) stays at v5.16.0: all 27 predictions and their dependencies unchanged.

The [seven release files](release/v5.18.0/README.md) include the full English Companion PDF, source archive, database, manifests, README and checksums. The [package source](https://github.com/Moriarty1982/QuantumSphere-Unfold/tree/17fceb51e94b76bb8556d9440dda3edb7ddf46b0) is the merge of PR #1171.

| Related publication | Release | Zenodo |
|---|---|---|
| German preprint 0.17.0 | [GitHub](https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/preprint-de-v0.17.0) | [10.5281/zenodo.25823299](https://doi.org/10.5281/zenodo.25823299) |
| One Object, Three Frames 1.14.0 | [GitHub](https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/physics-paper-v1.14.0) | [10.5281/zenodo.25823243](https://doi.org/10.5281/zenodo.25823243) |
| What a Conclusion Rests On 1.11.0 | [GitHub](https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/qam-paper-v1.11.0) | [10.5281/zenodo.25823242](https://doi.org/10.5281/zenodo.25823242) |
| Copies of the octonions in the Cayley–Dickson algebras 1.0.0 (25 December 2026; pure algebra, proofs written with AI models and not yet checked by a human mathematician) | [GitHub](https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/tower-theorems-v1.0.0) | [10.5281/zenodo.25621143](https://doi.org/10.5281/zenodo.25621143) |

## Development history

Version 5 introduces the database-backed document architecture: registered
statements, immutable content versions, dependencies, open guards and ordered
LaTeX editions. Both documents retain the open question of unequal string
relaxation under expansion and a fixed outer length (full section 46;
physics section 7.6). This is a conditional comparison, not a derivation of
lepton masses, the cosmological constant or a selected Koide ratio.

Version 5.1.0 adds the research layers v4.10.0-r12 to r14 and the counterterm
registry to the full Companion. The physics paper gains a short section on a
bent octant: for three states with overlap one half the Koide value holds for
every Bargmann phase, and the Gram determinant separates the flat octant, with
one vanishing mass, from three positive masses. A geometric reading as a
flux-free core is given with its status; nothing in it is derived.

Version 5.4.0 adds the research layers v4.10.0-r31 to r59, most of them
explorations rather than blind tests. The physics paper gains a worked OP5
case (an elastic preparation with a compact ordinary response and a directed
contrast that rests on an assumed source identification), additions to the
limits section (Holst term and frame map, counting rules as a dimension
formula, readout gaps, the cosmological constant as an input within the
record, a cascade compared with DESI DR2), and a short account of the
handedness series. No open problem is closed.

Version 5.3.0 added the research layers v4.10.0-r29 and r30. The physics paper
gains two subsections: the sign of the octant step is not fixed by magnitudes
and endpoints, so a selection of the ordered return is needed in addition; and
the conditional values rest on one number entering through separately chosen
identifications, while a frame-dependent area quantum would need a non-unitary
frame map.

Version 5.2.0 added the research layers v4.10.0-r15 to r28. The physics paper
gains a subsection on where the missing number of the bent-octant reading
comes from: symmetric carrier constructions fix the phase, a flux-free core
escapes this, but its size enters only through the horizon counting rule,
whose weight two is chosen. The conditional tau-mass value is therefore a
joint test of core reading, counting rule and area spectrum.

The v5.4.0 package was published by the author and its eight files, checksums,
version relations and full-document preview were verified against the
uploaded candidate. The complete argument graph remains under review;
publication does not close the scientific guards. See
[the release record](release/v5.4.0/README.md),
[the development history](notes/research/v5_0_0_development.md) and
[the statement store](qam/store/README.md).

## Scope guard

This repository records a structure-first mathematical companion with guarded local/effective readout claims. It is not a peer-reviewed proof of global physical closure, global all-readout terminality, the Riemann Hypothesis, or a global QFT/GR unification theorem.

Allowed public-facing language should remain local, bounded, effective, or readout-dependent unless a later release supplies a separately audited proof.

## Release-line discipline

### `v4.10.x` stabilization line

Use this line only for public-facing hygiene:

- README and repository metadata;
- citation metadata;
- DOI and Zenodo text consistency;
- broken links or obvious public-facing wording defects;
- release-note cleanup.

Do not silently mutate the published `v4.10.0`, `v4.9.0`, `v4.8.0` or `v4.7.0` TeX/PDF payloads.

### `v4.8.0` research line: Planck-Readout Metric Layer

> Planck-Readout Metric Layer and MM/HC Field-Equation Refactor

The first part is published as v4.8.0-r01. It defines the readout-calibrated Planck scale

```math
\ell_{\mathrm{eff}}(R)=\ell_P\lambda_R
```

with an orientation code $o_R=\mathrm{sgn}\,\lambda_R$, recovers the matter-frame Planck scale up to a declared calibration error, and identifies the photon-frame Planck length of the main corpus as the instance $\lambda_\gamma=\gamma_L^{-3/2}$.

A negative sign is an orientation code. It is kept separate from the interval signature of the r82 tachyon-frame scale and must not be presented as a directly observable negative physical distance.

Still open on this line: the MM/HC field-equation refactor.

The [full-source research working copy](sources/research/README.md) now has a separate entry point, `sources/research/v480-companion.tex`, derived from the complete 1,014-page v4.7.0 monolith. It retains the entire baseline source with a byte-level map, separates the human reading route from complete technical support, and proposes the guarded v4.8 integration interface. This is not a published v4.8 release, a complete correction of all inherited arguments, or a replacement of the frozen v4.7.0 payload. The older modular `sources/active-core.tex` is a different source/version scope.

## Full-source research line

The **v4.9.0 release** comes from the full-source research line in `sources/research/`. It integrates the
conditional neutral Cartan comparison and finite normal-source compatibility into the main reading route, with
proofs of the finite inverse/source laws, explicit assumptions and numerical negative controls; it does not claim
full regional existence or native physical identification. See the
[change record](analysis/V490_Research_Candidate.md). The historical entry filename remains
`sources/research/v480-companion.tex`; the modular sources stay the working form for later layers.

## Citation

Use the `CITATION.cff` file in this repository, or cite the public Zenodo record through the version DOI above.

The Zenodo upload helper (`tools/zenodo_publish.py`) always includes this GitHub
repository in the related-work metadata, including when a future metadata file
omits the link. Existing DOI relations are preserved. The manual Zenodo Release
workflow defaults to the v4.8.0 metadata and files; select the new release's paths
when preparing a later version. A dry run validates locally without uploading.

## Status

Post-`v4.8.0` work is tracked through GitHub issues and separated into metadata-only stabilization work versus research-only follow-up branches.

The [analysis notes](analysis/README.md), [historical working states](working_state/README.md), and [project savepoints](project_state/README.md) document research and development history. Their presence in the repository does not make them part of a published release or promote their stated mathematical status. Two findings of the OP5/QAM analysis notes, the provenance of the C5 factor 3/4 and the interval to which the detector stage fixes it, were taken into v4.8.0 as layer r94.

## Research audit tools

The [QAM/MML/MMA framework interface](scripts/qsc_audit/FRAMEWORK_INTERFACE.md) provides a shared conceptual object, relation, guard and residual context, with fixed `EXPORT` and `SCRUB` requests. The tensor role checker is its first audit adapter; mathematical equivalence remains a separate declared relation.

The standalone interface package is available at [Moriarty1982/qam-framework-interface](https://github.com/Moriarty1982/qam-framework-interface), including a rule catalog for use without this repository's TeX sources.

The [QAM tensor role checker](scripts/qsc_audit/TENSOR_GRAMMAR.md) checks explicit role data, index pairings, declared comparisons, finite readout masks, and recorded guard assumptions. It produces reproducible audit reports; it does not establish mathematical admissibility or closure. This is post-release research infrastructure.
