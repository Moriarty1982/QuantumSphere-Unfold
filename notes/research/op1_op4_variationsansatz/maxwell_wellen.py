import mpmath as mp
import numpy as np

from maxwell_rueckwirkung import beta, stationary_state, stiffness


def hessian(displacement):
    state, coupling = stationary_state(displacement)
    return hessian_at(state, coupling)


def hessian_at(state, coupling, susceptibilities=(0, 0, 0), centers=(1, 0, 0)):
    clock, electric, kx, magnetic = state
    y_x, s_x, xx = map(mp.mpf, susceptibilities)
    center_y, center_s, center_x = map(mp.mpf, centers)

    def dot(left, right):
        return sum(a * b for a, b in zip(left, right))

    def lagrangian(k0, kx, ky, kz, ex, ey, ez, bx, by, bz):
        k = (kx, ky, kz)
        electric = (ex, ey, ez)
        magnetic = (bx, by, bz)
        cross = (ky * bz - kz * by, kz * bx - kx * bz, kx * by - ky * bx)
        projected = tuple(k0 * field + rotation for field, rotation in zip(electric, cross))
        y = k0**2 - dot(k, k)
        invariant = dot(electric, electric) - dot(magnetic, magnetic)
        electric_norm = dot(projected, projected) - dot(k, electric)**2
        x = 1 - invariant * y / electric_norm
        dx = x - center_x
        return (invariant / 2 + y / 2 + y**2 / 4 - 2 * stiffness * x**2 / (1 - x)**2 + coupling * x
                + y_x * (y - center_y) * dx + s_x * (invariant - center_s) * dx + xx * dx**2 / 2)

    background = tuple(map(mp.mpf, (clock, kx, 0, 0, 0, 0, electric, 0, magnetic, 0)))
    return np.array([[float(mp.diff(lagrangian, background, tuple((index == i) + (index == j)
                      for index in range(10)))) for j in range(10)] for i in range(10)])


def principal_matrices(hess, direction, transverse):
    def reduced(speed):
        clock = np.concatenate(([speed], direction, np.zeros(6)))
        vector = [np.concatenate((np.zeros(4), speed * polarization, np.cross(direction, polarization)))
                  for polarization in transverse]
        electric_gauss = np.concatenate((np.zeros(4), direction, np.zeros(3)))
        columns = np.column_stack((clock, *vector, electric_gauss))
        unreduced = columns.T @ hess @ columns
        return unreduced[:3, :3] - np.outer(unreduced[:3, 3], unreduced[3, :3]) / unreduced[3, 3]

    m0 = reduced(0)
    plus, minus = reduced(1), reduced(-1)
    return m0, (plus - minus) / 2, (plus + minus) / 2 - m0


def modes(m0, m1, m2):
    first_order = np.block([[np.zeros((3, 3)), np.eye(3)], [-np.linalg.solve(m2, m0), -np.linalg.solve(m2, m1)]])
    return np.linalg.eigvalsh(m2), sorted(np.linalg.eigvals(first_order), key=lambda root: (root.real, root.imag))


if __name__ == "__main__":
    mp.mp.dps = 35
    for displacement in (0.5, 1.0, 2.0):
        hess = hessian(displacement)
        basis = np.eye(3)
        print(f"D = {displacement:g}")
        for axis, name in enumerate("xyz"):
            matrices = principal_matrices(hess, basis[axis], [basis[j] for j in range(3) if j != axis])
            kinetic, speeds = modes(*matrices)
            print(f"  {name}: kinetic min = {kinetic[0]:.9f}; c = "
                  + ", ".join(f"{root.real:+.7f}{root.imag:+.7f}i" for root in speeds))
        (clock, electric, kx, magnetic), _ = stationary_state(displacement)
        z, b = magnetic / electric, kx / clock
        predicted = (1-z/beta) / (1-z/beta + (z/beta) * (1-z**2)/(1+b*z)**2)
        m0, m1, m2 = principal_matrices(hess, np.eye(3)[2], [np.eye(3)[0], np.eye(3)[1]])
        assert abs(-m0[2, 2] / m2[2, 2] - predicted) < 1e-12 and abs(m1[2, 2]) < 1e-12
        print(f"  z, A_y: analytic c^2 = {predicted:.9f}")
        y_matrices = principal_matrices(hess, basis[1], [basis[0], basis[2]])
        rotation = np.array([kx, 0, -magnetic])
        assert np.linalg.norm(y_matrices[0] @ rotation) < 1e-12
        singular = np.linalg.svd(y_matrices[0], compute_uv=False)
        assert singular[1] > 1e-5 and singular[2] < 1e-12
        print(f"  y: Statik-Rang 2, nichtverschwindende Singulaerwerte = {singular[0]:.9f}, {singular[1]:.9f}")

        max_imaginary = 0.0
        for theta in np.linspace(0.05, np.pi - 0.05, 11):
            for phi in np.linspace(0, 2 * np.pi, 16, endpoint=False):
                direction = np.array([np.sin(theta)*np.cos(phi), np.sin(theta)*np.sin(phi), np.cos(theta)])
                first = np.array([-np.sin(phi), np.cos(phi), 0])
                _, roots = modes(*principal_matrices(hess, direction, [first, np.cross(direction, first)]))
                max_imaginary = max(max_imaginary, max(abs(root.imag) for root in roots))
        print(f"  176 Stichprobenrichtungen: max |Im c| = {max_imaginary:.3e}")
