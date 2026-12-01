import mpmath as mp
import numpy as np

from maxwell_rueckwirkung import beta, stationary_state, stiffness
from maxwell_wellen import hessian, modes, principal_matrices


mp.mp.dps = 35
base = hessian(1.0)
(clock, electric, kx, magnetic), _ = stationary_state(1.0)
z, b = magnetic / electric, kx / clock
x = beta**2
vx_x = 4 * stiffness * (1 + 2 * x) / (1 - x)**4
dx_db = 2 * beta * (1 - z**2) / (1 + b*z)**2
dx_dz = 2 * beta * (1 - b**2) / (1 + b*z)**2
gradient_x = np.array([-dx_db*b/clock, dx_db/clock, 0, 0, 0, 0, -dx_dz*z/electric, 0, dx_dz/electric, 0])
gradient_y = np.array([2*clock, -2*kx, 0, 0, 0, 0, 0, 0, 0, 0])
gradient_s = np.array([0, 0, 0, 0, 0, 0, 2*electric, 0, -2*magnetic, 0])
gradient_p = np.array([0, 0, 0, 0, 0, magnetic, 0, 0, 0, electric])
trial = np.array([0, 0, 0, 0, 1, 0, z, 0, 1, 0])
assert max(abs(gradient @ trial) for gradient in (gradient_y, gradient_s, gradient_p)) < 1e-14
print(f"z-Lichtkegel, Testwert bei delta(Y,S,P)=0: {trial @ base @ trial:.12f}")
print(f"delta x entlang dieses Tests: {gradient_x @ trial:.12f}")


axes = np.eye(3)


def symbols(factor, axis):
    updated = base + factor * vx_x * np.outer(gradient_x, gradient_x)
    return principal_matrices(updated, axes[axis], [axes[i] for i in range(3) if i != axis])


def det_at(factor, speed):
    m0, m1, m2 = symbols(factor, 0)
    return np.linalg.det(m0 + speed*m1 + speed**2*m2)


for speed in (0, -1):
    start, modified = det_at(0, speed), det_at(1, speed)
    crossing = -start / (modified - start)
    assert abs(det_at(crossing, speed)) < 1e-10
    print(f"x-Ausbreitung: Determinante bei c={speed} wechselt bei a={crossing:.12f}")

factor = 1.3
statics, linear, kinetic = symbols(factor, 0)
static_max = np.linalg.eigvalsh(statics).max()
cone_min = np.linalg.eigvalsh(statics - linear + kinetic).min()
assert static_max > 0 and cone_min < 0
print(f"x bei a=1.3: max Eigenwert M(0) = {static_max:.12f}, min Eigenwert M(-1) = {cone_min:.12f}")
for factor in (1.0, 1.25, 1.3, 2.0):
    _, speed_roots = modes(*symbols(factor, 0))
    print(f"x bei a={factor:g}: c = " + ", ".join(f"{root.real:+.7f}{root.imag:+.7f}i" for root in speed_roots))
