# The horizon counting equation is a Moran equation — Immirzi-type parameters read as Hausdorff dimensions

**Draft — not for submission without author approval. Literature search status: [date of search]; to be re-checked before any submission.**

## Abstract

The counting equation of a quantum-horizon sector, Σ_j g(j)·exp(−2πγ·a(j)) = 1, can be rewritten **exactly** as a Moran equation Σ_j g(j)·r_j^D = 1 of a self-similar set. We propose reading the sector parameters as Hausdorff dimensions and derive a selection rule from it: on a two-dimensional horizon, only certain state countings fit as self-similar sets. The rewriting is exact mathematics; the dimensional reading is a proposed interpretation. We state explicitly what is checked, what is post hoc, and what would falsify the reading.

## 1. The exact rewriting

- Measure puncture areas in units of the smallest one, a(½), with the unit fixed by 2πγ_T·a(½) = ln 2. With r_j = 2^(−a(j)/a(½)) and D = γ/γ_T, the counting equation becomes Σ_j g(j)·r_j^D = 1 — the **Moran equation** for a self-similar set with g(j) copies at scales r_j. For such a set satisfying the open set condition, D is its Hausdorff dimension (the Moran–Hutchinson formula: Moran 1946; Hutchinson 1981; Mauldin–Urbański for countably many similarities).
- For the SU(2) area spectrum a(j) ∝ √(j(j+1)) this gives a **dimension ladder**:
  - D = 1 — only the largest scale, weight 2: the two halves fill the interval exactly (line sector);
  - D = 1.8647 — all spins, weight g = 2 per puncture (surface sector);
  - D = 2.1515 — all spins, full degeneracy g = 2j+1 (volume sector).

## 2. A selection rule with a clear mathematical test

- A self-similar set in ℝ^d requires Σ g·r^d ≤ 1 (volume argument). On a **surface** (d = 2):
  - weight 2 per spin: Σ 2·r² = **0.869** — fits; an explicit non-overlapping layout in the unit square has been constructed;
  - full SU(2) degeneracy 2j+1: Σ (2j+1)·r² = **1.199 > 1** — cannot lie on any surface as such a self-similar set;
  - among integer copy numbers per scale, **w = 2 is the largest that fits on a surface** (w = 3 gives 1.304 > 1; w = 2 exactly would require the non-integer w = 2.30 for D = 2).
- **The test:** these inequalities are computable from the area spectrum alone, and the selection rule predicts which state countings a two-dimensional horizon can carry as a self-similar set. This is a sharp, reproducible mathematical check connected to the U(1)-vs-SU(2) counting debate — but it is **not an empirical measurement** (see §4).

## 3. Relation to prior art

- The counting equation in exponential form and its solutions are standard: γ ≈ 0.274 for the full SU(2) counting, γ ≈ 0.2375 for the detailed weight-2 counting (Domagała–Lewandowski 2004, gr-qc/0407051; Meissner 2004, gr-qc/0407052). The **Moran rewriting and the dimensional reading were not found** in the literature we searched ([date]; re-check before submission).
- **Deliberate difference from Barrow-type fractal entropy** (e.g. EPL 2022; arXiv:2206.00458; arXiv:2412.14156): those approaches deform the entropy–area law, S ∝ A^(1+Δ/2), and make γ depend on the fractal exponent Δ. The present reading leaves the area law untouched and reinterprets the *counting equation itself*. These are different statements and should not be conflated.

## 4. What is not claimed (limits, stated openly)

- **Post hoc:** the selection principle ("integer copy number per scale, maximal, two-dimensional") was formulated after the values were known. The rewriting is exact; the principle is a proposed reading, not a derivation.
- **Spectrum-dependent:** with a linear (a ∝ j) or shifted (a ∝ j+½) area spectrum the selection changes; the ladder is unique only for √(j(j+1)).
- **No blind empirical consequence is claimed.** An empirical test would require a new sector with its own counting (e.g. a color readout) — that would be a new assumption, not a consequence of this note. The explicit surface layout demonstrates consistency, not necessity.
- Why a horizon should carry such a self-similar structure at all is an open question.

## References (to be completed and verified before submission)

- P. A. P. Moran, *Additive functions of intervals and Hausdorff measure*, Math. Proc. Cambridge Philos. Soc. 42 (1946) — open set condition (page numbers to be verified before submission).
- J. E. Hutchinson, *Fractals and self-similarity*, Indiana Univ. Math. J. 30 (1981) 713–747 — IFS attractors, Moran–Hutchinson formula.
- R. D. Mauldin & M. Urbański — infinite iterated function systems, countably many similarities (full citation to be verified before submission).
- M. Domagała & J. Lewandowski, gr-qc/0407051; K. A. Meissner, gr-qc/0407052 — horizon state counting.
- J. D. Barrow et al., EPL (2022); arXiv:2206.00458; arXiv:2412.14156 — fractal entropy (delimitation).
