from itertools import combinations_with_replacement

import mpmath as mp
import numpy as np
from scipy.optimize import linprog

from maxwell_rueckwirkung import beta, stationary_state
from maxwell_wellen import hessian, modes, principal_matrices


mp.mp.dps = 35
base = hessian(1.0)
(clock, electric, kx, magnetic), _ = stationary_state(1.0)
z, b = magnetic / electric, kx / clock
dx_db = 2 * beta * (1 - z**2) / (1 + b*z)**2
dx_dz = 2 * beta * (1 - b**2) / (1 + b*z)**2
gradients = np.array([
    [2*clock, -2*kx, 0, 0, 0, 0, 0, 0, 0, 0],  # Y
    [0, 0, 0, 0, 0, 0, 2*electric, 0, -2*magnetic, 0],  # S
    [-dx_db*b/clock, dx_db/clock, 0, 0, 0, 0, -dx_dz*z/electric, 0, dx_dz/electric, 0],  # x
    [0, 0, 0, 0, 0, magnetic, 0, 0, 0, electric],  # P
])
pairs = list(combinations_with_replacement(range(3), 2)) + [(3, 3)]
updates = []
for i, j in pairs:
    matrix = np.outer(gradients[i], gradients[j])
    updates.append(matrix if i == j else matrix + matrix.T)
updates = np.array(updates)


def wave_map(direction, transverse, speed):
    clock_vector = np.r_[speed, direction, np.zeros(6)]
    photon = [np.r_[np.zeros(4), speed * p, np.cross(direction, p)] for p in transverse]
    gauss = np.r_[np.zeros(4), direction, np.zeros(3)]
    return np.column_stack((clock_vector, *photon, gauss))


def directions(count):
    axes = np.eye(3)
    yield from ((axes[i], [axes[j] for j in range(3) if j != i]) for i in range(3))
    golden_angle = np.pi * (3 - np.sqrt(5))
    for i in range(count):
        z_direction = 1 - 2 * (i + 0.5) / count
        azimuth = golden_angle * i
        radius = np.sqrt(1 - z_direction**2)
        normal = np.array([radius*np.cos(azimuth), radius*np.sin(azimuth), z_direction])
        first = np.array([-np.sin(azimuth), np.cos(azimuth), 0])
        yield normal, (first, np.cross(normal, first))


def make_constraints():
    # A variable shift of the longitudinal electric amplitude only lowers the static Lagrangian form.
    # For a sufficient static condition use the minimizer of the unmodified form as a trial.
    for direction, transverse in directions(92):
        for speed in (-1, 1):
            transform = wave_map(direction, transverse, speed)
            yield transform.T @ base @ transform, transform.T @ updates @ transform, 0.015
        transform = wave_map(direction, transverse, 0)
        static = transform.T @ base @ transform
        trial = transform[:, :3] - np.outer(transform[:, 3], static[3, :3]) / static[3, 3]
        yield -trial.T @ base @ trial, -trial.T @ updates @ trial, 0.0
    times = np.eye(10)[:, [0, 4, 5, 6]]
    yield times.T @ base @ times, times.T @ updates @ times, 0.015


def solve_constraints():
    constraints = list(make_constraints())
    count = len(pairs)
    rows = np.vstack((np.c_[np.eye(count), -np.eye(count)], np.c_[-np.eye(count), -np.eye(count)])).tolist()
    bounds = [0.0] * len(rows)
    coefficients = np.zeros(count)
    for _ in range(80):
        new_cuts = 0
        for constant, derivatives, margin in constraints:
            eigenvalues, eigenvectors = np.linalg.eigh(constant + np.einsum('i,ijk->jk', coefficients, derivatives))
            for value, vector in zip(eigenvalues, eigenvectors.T):
                if value < margin - 1e-8:
                    rows.append(list(-(vector @ derivatives @ vector)) + [0.0] * count)
                    bounds.append(float(vector @ constant @ vector) - margin)
                    new_cuts += 1
        if not new_cuts:
            return coefficients
        result = linprog(np.r_[np.zeros(count), np.ones(count)], A_ub=rows, b_ub=bounds,
                         bounds=[(None, None)]*count + [(0, None)]*count, method='highs',
                         options={'primal_feasibility_tolerance': 1e-9, 'dual_feasibility_tolerance': 1e-9})
        if not result.success:
            raise RuntimeError(result.message)
        coefficients = result.x[:count]
    raise RuntimeError('No verified solution after the iteration limit')


if __name__ == '__main__':
    searched = solve_constraints()
    print('Suche (YY, YS, Yx, SS, Sx, xx, PP): ' + ', '.join(f'{value:.8f}' for value in searched))
    values = [0, 0, 0.045, 0, 0.25, 3.14, 0]
    print(f'Validierung mit gerundeten Koeffizienten: {values}')
    matrix = base + np.einsum('i,ijk->jk', values, updates)
    worst_speed = worst_imaginary = worst_static = 0.0
    min_cone = float('inf')
    min_kinetic = float('inf')
    for direction, transverse in directions(4096):
        m0, m1, m2 = principal_matrices(matrix, direction, transverse)
        kinetic, roots = modes(m0, m1, m2)
        min_kinetic = min(min_kinetic, kinetic.min())
        worst_speed = max(worst_speed, max(abs(root.real) for root in roots))
        worst_imaginary = max(worst_imaginary, max(abs(root.imag) for root in roots))
        worst_static = max(worst_static, np.linalg.eigvalsh(m0).max())
        min_cone = min(min_cone, np.linalg.eigvalsh(m0 + m1 + m2).min(), np.linalg.eigvalsh(m0 - m1 + m2).min())
    assert worst_speed < 1 and worst_imaginary < 1e-8 and worst_static < 1e-8 and min_cone > 0 and min_kinetic > 0
    print(f'4096 Richtungen plus die drei Achsen: max |Re c| = {worst_speed:.10f}, max |Im c| = {worst_imaginary:.3e}')
    print(f'max M(0) = {worst_static:.3e}, min M(+/-1) = {min_cone:.10f}, min M2 = {min_kinetic:.10f}')
    axes = np.eye(3)
    for i, name in enumerate('xyz'):
        matrices = principal_matrices(matrix, axes[i], [axes[j] for j in range(3) if i != j])
        _, roots = modes(*matrices)
        print(f'{name}: ' + ', '.join(f'{root.real:+.9f}' for root in roots))
    without_mixed = base + values[5] * updates[5]
    _, roots = modes(*principal_matrices(without_mixed, axes[0], [axes[1], axes[2]]))
    print(f'x ohne die zwei gemischten Terme: min Re c = {min(root.real for root in roots):.9f}')
    m0, m1, m2 = principal_matrices(matrix, axes[1], [axes[0], axes[2]])
    rotation = np.array([1.0, 0.0, -magnetic/kx])
    assert np.linalg.norm(m0 @ rotation) < 1e-12
    inertia = rotation @ (m2-m1 @ np.linalg.pinv(m0, rcond=1e-12) @ m1) @ rotation
    print(f'y-Rotation: M_eff = {inertia:.12f}, omega^2/(ell^2 q^4) = {1/inertia:.12f}')
    block = matrix[np.ix_([0, 6, 1, 8], [0, 6, 1, 8])]
    homogeneous = -block[2:, 2:] + block[2:, :2] @ np.linalg.solve(block[:2, :2], block[:2, 2:])
    assert np.linalg.eigvalsh(homogeneous).min() > 0 and inertia > 0
    print('Homogene Hesse-Eigenwerte: ' + ', '.join(f'{value:.12f}' for value in np.linalg.eigvalsh(homogeneous)))
