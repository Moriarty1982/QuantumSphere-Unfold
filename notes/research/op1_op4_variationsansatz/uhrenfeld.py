from math import sqrt


beta = 0.5494056
x = beta**2
y = 1.0
kinetic = 1.0  # lambda*Y = 1 in the chosen units.
stiffness = 0.1  # K/Y = 0.1.
k0_squared = y / (1 - x)
k0 = sqrt(k0_squared)
kx = beta * k0
py = (1 + kinetic * y) / 2
pyy = kinetic / 2
vxx = 4 * stiffness * (1 + 2 * x) / (1 - x) ** 4
gradient = vxx * (2 * beta * (1 - x)) ** 2 / y
print(f"G: zusaetzliche raeumliche Steifigkeit = {gradient:.12f}")
print(f"Maximales v^2 am Potentialminimum, kanonisches P = {1+gradient:.12f}")
print(f"Maximales v^2 am Potentialminimum, lambda*Y=1 = {(2+gradient)/4:.12f}")
print(f"dH/dk_x bei festem Ladungswert am Potentialminimum = {2*py*kx:.12f}")

vprime = -py * k0_squared
g_over_k = 4 * x / (1 - x)**3 - vprime / stiffness
charge = 2 * py * k0 + 2 * vprime * x / k0
print(f"Erforderliches g/K fuer stationaere Energie bei fester Ladung = {g_over_k:.12f}")
print(f"Ladungsdichte an diesem Punkt = {charge:.12f}")

dx0 = -2 * x / k0
dxx = 2 * kx / k0_squared
l00 = 2 * py + 4 * k0_squared * pyy - vxx * dx0**2 - vprime * 6 * x / k0_squared
l0x = -4 * k0 * kx * pyy - vxx * dx0 * dxx + vprime * 4 * kx / k0**3
lxx = -2 * py + 4 * kx**2 * pyy - vxx * dxx**2 - vprime * 2 / k0_squared
lyy = -2 * py - vprime * 2 / k0_squared
lzz = -2 * py - vprime * 2 * x / k0_squared
print(f"Retunierter Punkt: L00={l00:.12f}, L0x={l0x:.12f}, Lxx={lxx:.12f}, Lyy={lyy:.12f}, Lzz={lzz:.12f}")
print(f"Feste Ladung: Hxx = {l0x**2/l00-lxx:.12f}")
assert l00 > 0 and lxx < 0 and abs(lyy) < 1e-14 and lzz < 0
