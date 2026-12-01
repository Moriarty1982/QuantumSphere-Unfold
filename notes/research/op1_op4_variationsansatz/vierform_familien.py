from math import log, pi, sqrt


beta = 0.5494056
x = beta**2
xi = 1 / sqrt(1 - x)
angular_stiffness = 0.01
relative_decay_squared = 0.5


def scalar_mass_squared(y):
    return angular_stiffness/relative_decay_squared * (-8*y**2+(6+4*x)*y-2*x)


mass_squared = scalar_mass_squared(x)
mass_derivative = angular_stiffness/relative_decay_squared * (6 - 12*x)
one_loop_slope = -mass_squared*mass_derivative/(32*pi**2)
one_loop_shift = -one_loop_slope/angular_stiffness


def loop_potential(y):
    mass = scalar_mass_squared(y)
    return mass**2/(64*pi**2) * (log(mass/mass_squared)-1.5)


step = 1e-5
finite_slope = (loop_potential(x+step)-loop_potential(x-step))/(2*step)
assert abs(finite_slope-one_loop_slope) < 1e-11
print(f'X = {x:.12f}, xi = {xi:.12f}')
print(f'Beispiel mit q/(lambda*R*xi^2)=0.001: y = {x+0.001:.12f}')
print(f'm_theta^2 am Baumminimum = {mass_squared:.12f}')
print(f'Ein-Schleifen-Winkelkraft bei mu=m_theta = {one_loop_slope:+.12e}')
print(f'Differenzenkontrolle derselben Kraft = {finite_slope:+.12e}')
print(f'Illustrative lineare Verschiebung in y = {one_loop_shift:+.12e}')
