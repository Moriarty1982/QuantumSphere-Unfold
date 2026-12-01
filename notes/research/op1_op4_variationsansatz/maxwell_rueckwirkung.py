from math import hypot, sqrt


beta = 0.5494056
target = beta**2
stiffness = 0.1


def stationary_state(displacement):
    lower, upper = 0.0, beta
    for _ in range(60):
        z = (lower + upper) / 2
        speed = (beta - z) / (1 - beta * z)
        if displacement**2 * z / (1 - z**2) < 2 * speed:
            lower = z
        else:
            upper = z
    z = (lower + upper) / 2
    speed = (beta - z) / (1 - beta * z)
    k0 = 1 / sqrt(1 - speed**2)
    electric = displacement / (1 - z**2)
    magnetic = z * electric
    required_vx = -k0**2 * speed * (1 + speed * z)**2 / (beta * (1 - z**2))
    coupling = stiffness * 4 * target / (1 - target)**3 - required_vx
    return (k0, electric, speed * k0, magnetic), coupling


def lagrangian_gradient(state, coupling):
    k0, electric, kx, magnetic = state
    speed, z = kx / k0, magnetic / electric
    w = (speed + z) / (1 + speed * z)
    x = w**2
    vx = stiffness * 4 * x / (1 - x)**3 - coupling
    dx_db = 2 * w * (1 - z**2) / (1 + speed * z)**2
    dx_dz = 2 * w * (1 - speed**2) / (1 + speed * z)**2
    py = (1 + k0**2 - kx**2) / 2
    return (2 * py * k0 + vx * dx_db * speed / k0, electric + vx * dx_dz * z / electric,
            -2 * py * kx - vx * dx_db / k0, -magnetic - vx * dx_dz / electric)


def curvature(state, coupling):
    step = 1e-5
    columns = []
    for index in range(len(state)):
        plus, minus = list(state), list(state)
        plus[index] += step
        minus[index] -= step
        columns.append(tuple((a - b) / (2 * step) for a, b in zip(
            lagrangian_gradient(plus, coupling), lagrangian_gradient(minus, coupling))))
    hess = [[(columns[i][j] + columns[j][i]) / 2 for j in range(4)] for i in range(4)]
    a, b, d = hess[0][0], hess[0][1], hess[1][1]
    det = a * d - b**2
    inverse = ((d / det, -b / det), (-b / det, a / det))
    schur = [[-hess[i][j] + sum(hess[i][k] * inverse[k][l] * hess[l][j]
                              for k in range(2) for l in range(2)) for j in (2, 3)] for i in (2, 3)]
    low, high = schur[0][0], schur[1][1]
    gap = hypot(low - high, 2 * schur[0][1])
    return a, det, (low + high - gap) / 2, (low + high + gap) / 2


if __name__ == "__main__":
    for displacement in (0.5, 1.0, 2.0):
        state, coupling = stationary_state(displacement)
        k0, electric, kx, magnetic = state
        charge, computed_displacement, scalar_residual, magnetic_residual = lagrangian_gradient(state, coupling)
        assert max(abs(computed_displacement - displacement), abs(scalar_residual), abs(magnetic_residual)) < 1e-12
        a, determinant, lower_hessian, upper_hessian = curvature(state, coupling)
        assert min(a, determinant, lower_hessian, upper_hessian) > 0
        print(f"D = {displacement:.1f}, N = {charge:.9f}, E = {electric:.9f}, B = {magnetic:.9f}")
        print(f"B/E = {magnetic/electric:.9f}, kx/k0 = {kx/k0:.9f}, g/K = {coupling/stiffness:.9f}")
        print(f"Zeitblock L00 = {a:.9f}, det = {determinant:.9f}, Hesse-Eigenwerte = {lower_hessian:.9f}, {upper_hessian:.9f}")
