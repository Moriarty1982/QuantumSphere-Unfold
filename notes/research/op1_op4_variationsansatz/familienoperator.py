from math import sqrt


beta = 0.5494056
electric = 1.0 / sqrt(1.0 - beta**2)  # E²−B² = 1
magnetic = beta * electric
target = beta**2

for ratio in (0.5, 1.0, 2.0):
    weight = (ratio * magnetic) ** 2 / (1 + (ratio * magnetic) ** 2)
    print(f"y_B/y_S = {ratio:.1f}, |U_e2|² = {weight:.9f}")
    if ratio == 1:
        assert abs(weight - target) < 1e-14

print(f"E² = {electric**2:.9f}, H9 = {target:.9f}")
