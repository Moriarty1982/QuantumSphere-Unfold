"""H366. Field splitting (H288), depth instrument (H359) and H270 control.

Run with Python and SymPy. Use the repository's exact HS(4) product.
"""
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from qam.recipes.hs_tower import basis_table


size = 16
one, zero = sp.eye(size), sp.zeros(size)
half = sp.Rational(1, 2)
index, sign = basis_table(4)


def action(unit, left=True):
    matrix = sp.zeros(size)
    for column in range(size):
        i, j = (unit, column) if left else (column, unit)
        matrix[index[i][j], column] = sign[i][j]
    return matrix


left, right = action(8), action(8, left=False)
g = -half * left - right
core = (one - left * right) / 2
directions = one - core
rotation_plus = (one - sp.I * right) / 2
depth = left * g
abs_g = half * one + core
assert core == sp.diag(*(int(i in {0, 8}) for i in range(size)))
assert abs_g**2 == -g**2 and abs_g.is_positive_definite
assert depth == 2 * core - half * one
print("H288 field: |G|=I/2+C verified by positive square root.")
print("ranks C,A:", core.rank(), directions.rank())
print("depth generator L8 G = 2 C - I/2; eigenvalues core=3/2, directions=-1/2.")

# H359 acts diagonally on the commuting projectors (sector, rotation).
assert rotation_plus.H == rotation_plus and rotation_plus**2 == rotation_plus
joint = []
for sector in (core, directions):
    for sense in (rotation_plus, one - rotation_plus):
        projector = sector * sense
        assert projector.H == projector and projector**2 == projector
        assert core * projector * directions == zero
        assert rotation_plus * projector * (one - rotation_plus) == zero
        joint.append(projector)
assert sum(joint, zero) == one
print("H359 joint ranks (C+, C-, A+, A-):", [projector.rank() for projector in joint])
# On each joint space h=(3/2,-1/2) times the rotation sign. With y=exp(2 c sigma h)
# the two signed-depth measurement effects have eigenvalues y^2/(1+y^2), 1/(1+y^2).
y = sp.symbols("y", positive=True)
effects = [y**2 / (1 + y**2), 1 / (1 + y**2)]
assert sp.simplify(sum(effects)) == 1
print("Both H359 outcomes preserve both decompositions; summed instrument fixes C and rotation_plus.")
print("Signed-depth effects are strictly between 0 and 1 at finite step; completeness residual 0.")

# Post-registration comparison with the full symbol in H270. theta=0 is enough:
# the H270 change of copy is a conjugation by exp(theta G), which commutes with C.
assert g * core == core * g
b = [core * (sp.I * action(i)) * directions for i in range(1, 9)]
assert b[7] == zero
for i in range(7):
    assert b[i] * b[i].H == core
    for j in range(i):
        assert b[i] * b[j].H + b[j] * b[i].H == zero
print("H270 full symbol: C H A = B; B8=0, 7 diagonal and 21 mixed coefficient checks yield BB*=|p_perp|^2 C.")
for transverse in (0, 1, 2):
    probe = transverse * b[0] + 3 * b[7]
    other = probe.H * probe
    exchange = probe + probe.H
    assert probe**2 == zero
    assert exchange**2 == probe * probe.H + other
    assert other**2 == transverse**2 * other
    print(f"|p_perp|={transverse}, p8=3: rank(B)={probe.rank()}, rank(B*B)={other.rank()}, "
          f"rank((B+B*)^2)={(exchange**2).rank()}, trace(B*B)={other.trace()}")
print("At nonzero transverse momentum B*B acts on rank 2 of the 14 directions; 12 directions are in its kernel.")
