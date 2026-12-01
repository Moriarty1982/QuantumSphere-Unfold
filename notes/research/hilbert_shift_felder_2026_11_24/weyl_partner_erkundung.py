"""Numerische Erkundung des Weyl-Partners auf dem H300-Richtungsträger."""

import numpy as np


def conjugate(x):
    return np.concatenate((x[:1], -x[1:]))


def multiply(x, y):
    if len(x) == 1:
        return x * y
    a, b = np.split(x, 2)
    c, d = np.split(y, 2)
    return np.concatenate((
        multiply(a, c) - multiply(conjugate(d), b),
        multiply(d, a) + multiply(b, conjugate(c)),
    ))


def cross(x, y):
    return ((multiply(np.r_[0, x], np.r_[0, y])
             - multiply(np.r_[0, y], np.r_[0, x])) / 2)[1:]


def check(label, directions, g, expected_grade_dimensions, expected_rank):
    identity = np.eye(7)
    omega = np.exp(2j * np.pi / 3)
    theta = omega * g
    currents = np.array([cross(directions[(k + 1) % 3], directions[(k + 2) % 3])
                         for k in range(3)])
    projectors = []
    for direction, current in zip(directions, currents):
        basis, singular_values, _ = np.linalg.svd(np.column_stack((direction, current)))
        rank = np.count_nonzero(singular_values > 1e-10)
        basis = basis[:, :rank]
        projectors.append(basis @ basis.T)
        cross_matrix = np.column_stack([cross(direction, axis) for axis in identity])
        assert np.allclose(identity + cross_matrix @ cross_matrix,
                           np.outer(direction, direction))
    support = sum(projectors)
    partner = sum(omega**k * projector for k, projector in enumerate(projectors))
    residuals = (
        np.max(np.abs(partner @ theta - omega * theta @ partner)),
        np.max(np.abs(np.linalg.matrix_power(partner, 3) - support)),
        np.max(np.abs(partner.conj().T @ partner - support)),
    )
    eigenvalues = np.linalg.eigvals(theta)
    dimensions = tuple(int(np.count_nonzero(np.isclose(eigenvalues, omega**k)))
                       for k in range(3))
    rank = np.linalg.matrix_rank(support)
    assert dimensions == expected_grade_dimensions and rank == expected_rank
    assert max(residuals) < 1e-12
    print(f"{label}: phi={directions[0] @ currents[0]:.0f}, eigenspaces={dimensions}, "
          f"current support={rank}, maximum={3 * min(dimensions)}")
    print("  absolute residuals (Weyl, cube, norm):", " ".join(f"{r:.2e}" for r in residuals))


if __name__ == "__main__":
    e1, e2, e3, e4, e5, e6, e7 = np.eye(7)
    n = [e1, e2, e4]
    m = [cross(n[(k + 1) % 3], n[(k + 2) % 3]) for k in range(3)]
    g_n = sum(np.outer(cycle[(k + 1) % 3], cycle[k])
              for cycle in (n, m) for k in range(3)) + np.outer(e7, e7)
    check("N", n, g_n, (2, 3, 2), 6)

    # G: the action on the four-dimensional complement is represented
    # by its real orthogonal normal form for each H300 spectrum.
    n = [e1, e2, e3]
    g_on_triplet = sum(np.outer(n[(k + 1) % 3], n[k]) for k in range(3))
    cos = -0.5
    sin = np.sqrt(3) / 2
    rotation = np.array([[cos, -sin], [sin, cos]])
    for label, dimensions, first_block in (
        ("G, fixed dimension 1", (3, 1, 3), rotation),
        ("G, fixed dimension 3", (2, 3, 2), np.eye(2)),
    ):
        g = g_on_triplet.copy()
        g[3:5, 3:5] = first_block
        g[5:7, 5:7] = rotation
        check(label, n, g, dimensions, 3)
