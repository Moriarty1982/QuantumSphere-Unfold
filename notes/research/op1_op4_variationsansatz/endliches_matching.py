from math import hypot, pi, sqrt

from seesaw_schwelle import coupling, find_high_overlap, run, run_above, run_below


def finite_matching(state):
    ae, am, n, x = state
    loop = 1 / (16 * pi**2)
    off_diagonal = 5 * n * (ae + am) * sqrt(x * (1 - x)) / 8
    shift = 2 * loop * off_diagonal * sqrt(x * (1 - x)) / (ae - am)
    return (
        ae * (1 + loop * n * (-0.5 + 1.25 * x)),
        am * (1 + loop * n * (-0.5 + 1.25 * (1 - x))),
        0,
        x + shift,
    )


def exact_overlap_of_truncated_matrix(state, multiplier):
    ae, am, n, x = state
    step = multiplier / (16 * pi**2)
    left = ae * (1 + step * n * (-0.5 + 1.25 * x))
    right = am * (1 + step * n * (-0.5 + 1.25 * (1 - x)))
    root = sqrt(x * (1 - x))
    off_diagonal = step * 5 * n * (ae + am) * root / 8
    return (1 - ((left - right) * (2 * x - 1) + 4 * off_diagonal * root) / hypot(left - right, 2 * off_diagonal)) / 2


def low_overlap(high):
    return run_below(finite_matching(run_above(high, 200)), 200)[3]


target = 0.5494056**2
upper, tree_low = run(target)
lower = finite_matching(upper)
delta = lower[3] - upper[3]
step = 0.01
numeric = (exact_overlap_of_truncated_matrix(upper, step) - exact_overlap_of_truncated_matrix(upper, -step)) / (2 * step)
assert abs(numeric - delta) < 1e-12
with_matching = low_overlap(target)
fitted_high = find_high_overlap(target, low_overlap)
print(f"x oberhalb der Schwelle = {upper[3]:.12f}")
print(f"Endlicher Sprung in x = {delta:.12e}, Projektor-Kontrolle = {numeric:.12e}")
print(f"x unterhalb der Schwelle = {lower[3]:.12f}")
print(f"x unten: Baum-Matching = {tree_low[3]:.12f}, Ein-Schleifen-Matching = {with_matching:.12f}")
print(f"Fuer x unten = Ziel: x oben = {fitted_high:.12f}, g = {coupling(fitted_high):.12f}")
