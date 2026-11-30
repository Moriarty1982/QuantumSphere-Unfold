from math import hypot, log, pi, sqrt


def shifted_overlap(step, ae, am, n, x):
    root = sqrt(x * (1 - x))
    neutral = (n * x, n * root, n * (1 - x))
    mixed = (-3 * ae * neutral[0], -1.5 * (ae + am) * neutral[1], -3 * am * neutral[2])
    aa, ab, ad = (value + step * change for value, change in zip((ae, 0, am), mixed))
    na, nb, nd = (value + step * change for value, change in zip(neutral, mixed))
    # Bloch directions of the lower charged and upper neutral projectors.
    amin_length = hypot(aa - ad, 2 * ab)
    nmax_length = hypot(na - nd, 2 * nb)
    dot = ((aa - ad) * (na - nd) + 4 * ab * nb) / (amin_length * nmax_length)
    return (1 - dot) / 2


x = 0.5494056**2
ae, am, n = 0.0004, 0.0025, 0.01  # Illustrative squared Yukawa eigenvalues.
analytic = -3 * x * (1 - x) * ((ae - am) + n * (ae + am) / (ae - am))
step = 1e-5
numeric = (shifted_overlap(step, ae, am, n, x) - shifted_overlap(-step, ae, am, n, x)) / (2 * step)
tau = log(10) / (16 * pi**2)
angular_quartic = 6 * tau**2 * n * (ae - am) * (ae + am + n)
assert abs(numeric - analytic) < 1e-9
print(f"dx/dtau analytisch = {analytic:.12e}")
print(f"dx/dtau Projektoren-Differenz = {numeric:.12e}")
print(f"Delta x fuer Skalenverhaeltnis 10, linearisiert = {tau * analytic:.12e}")
print(f"Koeffizient von x in der doppelten logarithmischen Higgs-Quartikkorrektur = {angular_quartic:.12e}")
