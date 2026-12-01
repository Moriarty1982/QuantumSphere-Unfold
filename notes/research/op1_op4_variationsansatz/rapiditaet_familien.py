from math import hypot, sqrt


beta = 0.5494056
xi = 1 / sqrt(1 - beta**2)
x = 1 - 1 / xi**2
# Illustrative units: f_U=f_V=f_e=f_nu=1 and M^4=kappa/Lambda^4=1.
a = 2 * (xi**2 - 1)
b = 8 * x * (1 - x)
diagonal_relative = a + 4 * a / xi**2
diagonal_family = xi**4 * b
mixed = -2 * xi * sqrt(a * b)
split = hypot(diagonal_relative - diagonal_family, 2 * mixed)
mass_squares = ((diagonal_relative + diagonal_family - split) / 2,
                (diagonal_relative + diagonal_family + split) / 2)
assert mass_squares[0] > 0 and abs(diagonal_relative * diagonal_family - mixed**2 - a * xi**4 * b) < 1e-14
print(f'xi = {xi:.12f}, Familienueberlapp = {x:.12f}')
print(f'Massquadrate im gemischten Winkelblock: {mass_squares[0]:.12f}, {mass_squares[1]:.12f}')
print(f'Erlaubter Zusatz epsilon*(chi.Phi)^2: d(y-X)/d epsilon = {-1/xi**4:.12f}')
