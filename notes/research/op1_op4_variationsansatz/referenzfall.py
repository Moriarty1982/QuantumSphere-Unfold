from math import sqrt


def required_ratio(x):
    return 4 * x / (1 - x) ** 3


def equilibrium(ratio):
    lower, upper = 0.0, 1.0
    for _ in range(60):
        mid = (lower + upper) / 2
        if required_ratio(mid) < ratio:
            lower = mid
        else:
            upper = mid
    return (lower + upper) / 2


beta = 0.5494056
x = beta**2
ratio = required_ratio(x)
curvature = 4 * (1 + 2 * x) / (1 - x) ** 4
print(f"x (Register) = {x:.12f}")
print(f"g/K = {ratio:.12f}")
print(f"V''(x)/K = {curvature:.9f}")
print(f"d log(beta)/d log(g/K) = {(1-x)/(2*(1+2*x)):.9f}")
for factor in (0.99, 1.0, 1.01):
    fitted_x = equilibrium(factor * ratio)
    print(f"Faktor {factor:.2f}: beta = {sqrt(fitted_x):.9f}, x = {fitted_x:.9f}")
assert abs(equilibrium(ratio) - x) < 1e-14
