from math import asin, degrees, sqrt

import numpy as np


beta = 0.5494056
gamma = 1 / sqrt(1 - beta**2)
potential_curvature = 1.0
f_u = f_v = 1.0
relative_gradient = np.array([-1/f_u, 0, 0, 1/f_v, 0, 0]) * gamma * beta
mass_matrix = potential_curvature * np.outer(relative_gradient, relative_gradient)
masses_squared = np.linalg.eigvalsh(mass_matrix)
assert np.count_nonzero(masses_squared > 1e-12) == 1
print(f'Relativfaktor gamma = {gamma:.12f}, Rapiditaet = {np.arctanh(beta):.12f}')
print('Kanonische Massquadrate: ' + ', '.join(f'{mass:.12f}' for mass in masses_squared))
print(f'Massive Dispersionsmode bei |q|=1: omega = {sqrt(1+masses_squared[-1]):.12f}')

for sine_squared in (0, 0.5, 1):
    probe_ratio = beta*sqrt(sine_squared/(1-beta**2*(1-sine_squared)))
    angle = degrees(asin(sqrt(sine_squared)))
    print(f'Rein elektrischer Probe-Winkel {angle:g} Grad: B/E = {probe_ratio:.12f}')
