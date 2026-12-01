"""Exact charge enumeration for the four conditional chirality choices."""

from fractions import Fraction as F
from itertools import product


SECTORS = ((1, 1, 1), (-1, 1, 3), (1, -1, 3), (-1, -1, 1))


def anomalies(selected, offset):
    trace = cubic = weak = colour = F(0)
    for left, right, dimension in SECTORS:
        charge = F(3 - left - 2 * right, 6)
        u = charge + offset
        doublet = (left, right) in selected
        components = (u, u) if doublet else (u + F(1, 2), u - F(1, 2))
        trace += dimension * sum(components)
        cubic += dimension * sum(y**3 for y in components)
        if doublet:
            weak += F(dimension, 2) * u
        if dimension == 3:
            colour += F(1, 2) * sum(components)
    return trace, cubic, weak, colour


if __name__ == "__main__":
    singlets = {(left, right) for left, right, dim in SECTORS if dim == 1}
    triplets = {(left, right) for left, right, dim in SECTORS if dim == 3}
    all_projectors = {frozenset(pair) for pair in product(singlets, triplets)}
    selections = {}
    for axis, side in enumerate(("L", "R")):
        for sign in (1, -1):
            name = ("+" if sign == 1 else "-") + side
            selections[name] = frozenset((l, r) for l, r, _ in SECTORS if (l, r)[axis] == sign)
    assert all_projectors == set(selections.values())
    print("Four rank-four projectors: exact coverage")
    for name, selected in selections.items():
        trace0 = anomalies(selected, F(0))[0]
        slope = anomalies(selected, F(1))[0] - trace0
        offset = -trace0 / slope
        values = anomalies(selected, offset)
        assert slope == 16 and offset == F(-1, 2)
        assert values == {"+L": (0, 0, 0, 0), "-L": (0, 0, 0, 0),
                          "+R": (0, F(3, 2), F(-1, 2), 0),
                          "-R": (0, F(-3, 2), F(1, 2), 0)}[name]
        print(f"{name}: offset {offset}, y coefficients {', '.join(map(str, values))}, "
              f"Tr(Y^3) {8 * values[1]}")
