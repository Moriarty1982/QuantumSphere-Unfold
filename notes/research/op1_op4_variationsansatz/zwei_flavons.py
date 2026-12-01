from math import sqrt


beta = 0.5494056
target = beta**2
# Illustrativer Punkt: lambda_e = kappa = f^2 = c^2 = eta = 1.
required_split = 2 * (1 - 2 * target)
coupling = 2 * required_split / (1 + sqrt(1 + required_split**2))
charged_radius_squared = 1 / (1 - coupling**2 / 4)
induced_split = coupling * charged_radius_squared
p_squared = (1 - induced_split / 2) / 2
q_squared = 1 - p_squared
transverse_curvature = 2 * (1 + coupling**2) * charged_radius_squared
relative_tilt_response = -2 * sqrt(charged_radius_squared * p_squared * q_squared) / transverse_curvature

assert abs(p_squared - target) < 1e-14
print(f"g = {coupling:.12f}")
print(f"A = {1 - coupling**2 / 4:.12f}")
print(f"s_charged = {charged_radius_squared:.12f}")
print(f"h_eff = {induced_split:.12f}")
print(f"|U_e2|^2 = {p_squared:.12f}")
print(f"Hessian in transverse charged direction = {transverse_curvature:.12f}")
print(f"d chi_2/d epsilon for allowed added term = {relative_tilt_response:.12f}")
