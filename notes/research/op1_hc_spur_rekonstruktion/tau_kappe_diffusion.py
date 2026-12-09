"""Heat flow on the unit sphere from the antipodal cap into the positive octant."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.special import eval_legendre

OMEGA = 0.23753295796592066435
TARGET = 1 - 0.237447755370742792 / OMEGA


def octant_coefficients(degree, order):
    nodes, weights = leggauss(order)
    polar = ((nodes + 1) * np.pi / 4)[:, None]
    azimuth = ((nodes + 1) * np.pi / 4)[None, :]
    cos_angle = -(np.cos(polar) + np.sin(polar) *
                  (np.cos(azimuth) + np.sin(azimuth))) / np.sqrt(3)
    quadrature = weights[:, None] * weights[None, :] * (np.pi / 4)**2 * np.sin(polar)
    cap_edge = 1 - OMEGA / (2 * np.pi)
    modes = np.arange(degree + 1)
    terms = [1 / 8]
    for mode in modes[1:]:
        average = (eval_legendre(mode - 1, cap_edge) -
                   eval_legendre(mode + 1, cap_edge)) / (
                       (2 * mode + 1) * (1 - cap_edge))
        integral = np.sum(quadrature * eval_legendre(mode, cos_angle))
        terms.append((2 * mode + 1) * average * integral / (4 * np.pi))
    return modes * (modes + 1), np.array(terms)


def solve(degree, order):
    eigenvalues, terms = octant_coefficients(degree, order)

    def probability(time):
        return float(terms @ np.exp(-eigenvalues * time))

    root = brentq(lambda time: probability(time) - TARGET, 0.03, 0.4)
    print(f"{degree=:3d} {order=:3d} D*t={root:.12f} P={probability(root):.12g}")
    return root, probability


if __name__ == "__main__":
    print(f"Target={TARGET:.12g}")
    for degree, order in ((24, 48), (48, 96), (72, 160)):
        root, probability = solve(degree, order)
    for time in (0.05, 0.10, 0.15, 0.20, 0.30, 1, 10):
        print(f"D*t={time:g} P={probability(time):.12g}")
    sigma = 0.000037564 / OMEGA
    for bound in (TARGET - sigma, TARGET + sigma):
        time = brentq(lambda time: probability(time) - bound, 0.03, 0.4)
        print(f"Tau 1-sigma endpoint: D*t={time:.12f}")
