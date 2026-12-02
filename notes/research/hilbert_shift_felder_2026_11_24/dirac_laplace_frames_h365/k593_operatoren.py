"""H365 A/B. Unit radius. Positive Dirac sign on aligned states.

In the left-invariant trivialization, right translation rotates the fibre
by its spin-1/2 representation. Orient weights as in H363: core mL=mR=±j.
Sources: Lai and Teh, https://arxiv.org/abs/1207.5038 (S3 family);
Borokhov, https://thesis.caltech.edu/1275/1/thesis.pdf (S2 monopole).
The geometric spin lift is a comparison, not an identification with H288.
"""
import sympy as sp

half = sp.Rational(1, 2)
shifts = {"flat": 0, "Levi-Civita": 3 * half, "cubic": 1}


def angular_momentum(k):
    """Polynomial model of Sym^k(C²), basis ordered from m=-j to +j."""
    n = k + 1
    jz = sp.diag(*(i - k * half for i in range(n)))
    up, down = sp.zeros(n), sp.zeros(n)
    for i in range(k):
        up[i + 1, i] = k - i
        down[i, i + 1] = i + 1
    return jz, up, down


def check_s3(k):
    weights, up, down = angular_momentum(k)
    eye = sp.eye(2 * (k + 1))
    # Order fibre up, then down. A=2 sigma.J on one right Peter-Weyl factor.
    a = 2 * weights.row_join(down).col_join(up.row_join(-weights))
    laplace = k * (k + 2) * eye
    eigen_counts = {}
    for name, shift in shifts.items():
        d = a + shift * eye
        assert d**2 == laplace + shift**2 * eye + 2 * (shift - 1) * a
        observed = {v: n * (k + 1) for v, n in d.eigenvals().items()}
        expected = {k + shift: (k + 1) * (k + 2)}
        if k:
            expected[-k - 2 + shift] = k * (k + 1)
        assert observed == expected
        eigen_counts[name] = observed

    # Spin lift of right translations; left translations fix the chosen frame.
    half_id = half * sp.eye(k + 1)
    right_total = sp.diag(weights + half_id, weights - half_id)
    assert a * right_total == right_total * a
    states = []
    for ml in weights.diagonal():
        for index, total in enumerate(right_total.diagonal()):
            states.append((ml + 2 * total, ml, index))
    peak = max(abs(charge) for charge, _, _ in states)
    extremal = [(ml, i) for q, ml, i in states if abs(q) == peak]
    assert peak == 3 * k * half + 1
    assert set(extremal) == {(k * half, k), (-k * half, k + 1)}
    for _, i in extremal:
        assert a[:, i] == k * eye[:, i]
    print(f"k={k}: S3 {eigen_counts}; peak |G|={peak}, {len(extremal)} upper states")


def check_s2(q, twice_j):
    """Unit round S²: chiral spin weights q-1/2, q+1/2.

    Off-diagonal Dirac intertwiner is the SU(2) ladder between the two
    right weights. The left spectator gives 2j+1 copies of each block.
    """
    j = twice_j * half
    u, v = q - half, q + half
    _, plus, minus = angular_momentum(twice_j)
    if abs(u) > j or abs(v) > j:
        assert abs(u) <= j or abs(v) <= j
        assert (j + half)**2 - q**2 == 0
        return {0: twice_j + 1}
    i, h = int(j + u), int(j + v)
    block = sp.Matrix([[0, minus[i, h]], [plus[h, i], 0]])
    assert block**2 == ((j + half)**2 - q**2) * sp.eye(2)
    return {value: n * (twice_j + 1) for value, n in block.eigenvals().items()}


if __name__ == "__main__":
    print("S3: each dictionary maps signed eigenvalues to multiplicities")
    for degree in range(9):
        check_s3(degree)
    for charge, start in [(0, 1), (half, 0)]:
        print(f"S2 charge q={charge}, Chern number {2 * charge}")
        for twice_spin in range(start, start + 10, 2):
            print(f"j={twice_spin * half}: {check_s2(charge, twice_spin)}")
