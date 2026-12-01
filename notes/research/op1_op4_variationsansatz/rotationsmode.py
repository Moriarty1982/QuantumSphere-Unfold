from math import sqrt

import mpmath as mp
import numpy as np

from maxwell_rueckwirkung import stationary_state
from maxwell_wellen import hessian, principal_matrices


def bisect(function, lower, upper):
    assert function(lower) * function(upper) < 0
    lower_sign = np.sign(function(lower))
    for _ in range(60):
        middle = (lower + upper) / 2
        if np.sign(function(middle)) == lower_sign:
            lower = middle
        else:
            upper = middle
    return (lower + upper) / 2


mp.mp.dps = 35
hess = hessian(1.0)
(clock, _, kx, magnetic), _ = stationary_state(1.0)
axes = np.eye(3)
y_matrices = principal_matrices(hess, axes[1], [axes[0], axes[2]])
z_matrices = principal_matrices(hess, axes[2], [axes[0], axes[1]])
m0, m1, m2 = y_matrices
rotation = np.array([1.0, 0.0, -magnetic / kx])
effective_inertia = rotation @ (m2 - m1 @ np.linalg.pinv(m0, rcond=1e-12) @ m1) @ rotation
assert effective_inertia > 0 and np.linalg.norm(m0 @ rotation) < 1e-12
assert abs(rotation @ m1 @ rotation) < 1e-12
print(f"M_eff der Rotationsmode = {effective_inertia:.12f}")
print(f"Grenzwert omega^2/(ell^2 q^4) = {1/effective_inertia:.12f}")


def corrected_symbol(matrices, phase_speed, ell_q):
    static, cross, kinetic = matrices
    correction = static + phase_speed * cross + phase_speed**2 * kinetic
    # The wave normal is perpendicular to the background clock gradient and Y=1.
    correction[0, 0] -= ell_q**2 * (1 + kx**2 * phase_speed**2) ** 2
    return correction


def rotation_branch(phase_speed, ell_q):
    matrix = corrected_symbol(y_matrices, phase_speed, ell_q)
    return matrix[0, 0] - matrix[0, 1:] @ np.linalg.solve(matrix[1:, 1:], matrix[1:, 0])


for ell_q in (0.01, 0.03, 0.1):
    soft = bisect(lambda c: rotation_branch(c, ell_q), 0.0, 0.3)
    fast = bisect(lambda c: np.linalg.det(corrected_symbol(z_matrices, c, ell_q)), 1.3, 1.9)
    print(f"ell*q = {ell_q:.2f}: c_soft = {soft:.10f}, c_soft^2/(ell*q)^2 = {(soft/ell_q)**2:.10f}, c_fast_z = {fast:.10f}")
