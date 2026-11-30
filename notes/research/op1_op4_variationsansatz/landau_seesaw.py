from math import sqrt


beta = 0.5494056
target = beta**2
radial_scale_squared = 1.0
radial_coupling = 2.0
angular_coupling = 1.0
mass_split = 2 * angular_coupling * radial_scale_squared * (1 - 2 * target)
u = (radial_scale_squared - mass_split / (2 * angular_coupling)) / 2
v = (radial_scale_squared + mass_split / (2 * angular_coupling)) / 2
diagonal = 8 * (radial_coupling + angular_coupling)
off_diagonal = 8 * (radial_coupling - angular_coupling) * sqrt(u * v)
trace = diagonal * (u + v)
gap = sqrt((diagonal * (u - v)) ** 2 + 4 * off_diagonal**2)
mass_squares = ((trace - gap) / 2, (trace + gap) / 2)
mixing = u / (u + v)

assert abs(mixing - target) < 1e-14 and min(mass_squares) > 0
print(f"h/(kappa*f^2) = {mass_split / (angular_coupling * radial_scale_squared):.12f}")
print(f"p/f = {sqrt(u):.12f}, q/f = {sqrt(v):.12f}")
print(f"x = {mixing:.12f}")
print(f"Hesse-Eigenwerte fuer lambda=2 und kappa=f=1: {mass_squares[0]:.9f}, {mass_squares[1]:.9f}")
