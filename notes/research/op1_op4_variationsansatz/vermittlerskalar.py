from math import sqrt


beta = 0.5494056
required = 2 * (1 - 2 * beta**2)
g = 2 * required / (1 + sqrt(1 + required**2))
charged_radius_squared = 1 / (1 - g**2 / 4)
dn = 2 * beta**2 - 1
de = charged_radius_squared

for mass in (2.0, 10.0):
    alpha = mass
    delta = -g * mass
    source = alpha * dn + delta * de
    heavy_vev = -source / mass**2
    fitted_g = -alpha * delta / mass**2
    bare_shift = (alpha**2 * dn**2 + delta**2 * de**2) / (2 * mass**2)
    effective_term = bare_shift + 0.5 * mass**2 * heavy_vev**2 + source * heavy_vev
    assert abs(effective_term - g * dn * de) < 1e-14
    print(f"M = {mass:g}, alpha = {alpha:.6f}, delta = {delta:.9f}, Z* = {heavy_vev:.9f}")
    print(f"g_eff = {fitted_g:.12f}, isolierter Vermittlerbeitrag mit Gegenquartiken = {effective_term:.12f}")
