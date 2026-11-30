from math import sqrt


def trace_product(first, second):
    return sum(first[i][j] * second[j][i] for i in range(2) for j in range(2))


charged = ((5.0, 0.0), (0.0, 2.0))
print("Illustrative Eigenwerte: geladen (5, 2), neutral (7, 3)")
for x in (0.0, 0.25, 0.5, 0.75, 1.0):
    off_diagonal = 4 * sqrt(x * (1 - x))
    neutral = ((3 + 4 * x, off_diagonal), (off_diagonal, 7 - 4 * x))
    mixed = trace_product(charged, neutral)
    mixed_matrix = tuple(tuple(charged[i][i] * neutral[i][j] for j in range(2)) for i in range(2))
    repeated = trace_product(mixed_matrix, mixed_matrix)
    assert abs(mixed - (29 + 12 * x)) < 1e-12
    assert abs(repeated - ((29 + 12 * x) ** 2 - 420)) < 1e-12
    print(f"x = {x:.2f}, gemischte Spur = {mixed:.3f}, wiederholte Spur = {repeated:.3f}")
