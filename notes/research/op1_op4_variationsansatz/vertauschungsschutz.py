from math import sqrt

import numpy as np


beta = 0.5494056
x = beta**2
swap = np.array([[0,1],[1,0]])
heavy_mass = 5 * np.eye(2) + swap


def dirac(s1, s2, ratio):
    return np.array([[ratio*sqrt(x)*s1,ratio*sqrt(x)*s2],
                     [sqrt(1-x)*s2,sqrt(1-x)*s1]])


assert np.array_equal(dirac(2,1,1.1),dirac(1,2,1.1) @ swap)
parity_basis = np.array([[1,1],[1,-1]])/sqrt(2)
print('Schwere Paritaetsmassen: ' + ', '.join(f'{v:.0f}' for v in np.diag(parity_basis.T @ heavy_mass @ parity_basis)))
for ratio in (0.99,1.0,1.01):
    matrix = dirac(1,1,ratio)
    assert np.linalg.norm((matrix @ parity_basis)[:,1]) < 1e-14
    seesaw = matrix @ np.linalg.solve(heavy_mass,matrix.T)
    eig,vec = np.linalg.eigh(seesaw)
    overlap = vec[0,-1]**2
    formula = ratio**2*x / (ratio**2*x + 1-x)
    assert abs(eig[0]) < 1e-14 and abs(overlap-formula) < 1e-14
    print(f'y_parallel/y_perp = {ratio:.2f}: Ue2^2 = {overlap:.12f}, Delta = {overlap-x:+.12f}')
print(f'Ableitung nach ln(y_parallel/y_perp) bei 1 = {2*x*(1-x):.12f}')
