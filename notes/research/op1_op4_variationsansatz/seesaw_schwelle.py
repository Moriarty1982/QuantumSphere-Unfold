from math import log, pi, sqrt


def above(state):
    ae, am, n, x = state
    trace = ae + am + n
    gap = ae - am
    return (
        3 * ae**2 - 3 * ae * n * x + 2 * trace * ae,
        3 * am**2 - 3 * am * n * (1 - x) + 2 * trace * am,
        3 * n**2 - 3 * n * (ae * x + am * (1 - x)) + 2 * trace * n,
        -3 * x * (1 - x) * (gap + n * (ae + am) / gap),
    )


def below(state):
    ae, am, _, x = state
    trace = ae + am
    return (3 * ae**2 + 2 * trace * ae, 3 * am**2 + 2 * trace * am, 0, -3 * (ae - am) * x * (1 - x))


def rk4(flow, state, interval, count):
    step = interval / count

    def offset(base, slope, factor):
        return tuple(value + factor * derivative for value, derivative in zip(base, slope))

    for _ in range(count):
        first = flow(state)
        second = flow(offset(state, first, step / 2))
        third = flow(offset(state, second, step / 2))
        fourth = flow(offset(state, third, step))
        slope = tuple((a + 2 * b + 2 * c + d) / 6 for a, b, c, d in zip(first, second, third, fourth))
        state = offset(state, slope, step)
    return state


def run_above(high_overlap, count):
    return rk4(above, (0.0004, 0.0025, 0.01, high_overlap), -log(100) / (16 * pi**2), count)


def run_below(boundary, count):
    return rk4(below, (boundary[0], boundary[1], 0, boundary[3]), -log(1e6) / (16 * pi**2), count)


def run(high_overlap, count=200):
    boundary = run_above(high_overlap, count)
    low = run_below(boundary, count)
    return boundary, low


def coupling(x):
    split = 2 * (1 - 2 * x)
    return 2 * split / (1 + sqrt(1 + split**2))


def find_high_overlap(target, low_overlap):
    lower, upper = target, target + 0.005
    assert low_overlap(lower) < target < low_overlap(upper)
    for _ in range(40):
        midpoint = (lower + upper) / 2
        if low_overlap(midpoint) < target:
            lower = midpoint
        else:
            upper = midpoint
    fitted_high = (lower + upper) / 2
    assert abs(low_overlap(fitted_high) - target) < 1e-13
    return fitted_high


if __name__ == "__main__":
    target = 0.5494056**2
    boundary, low = run(target)
    refined_boundary, refined_low = run(target, 400)
    odds = boundary[3] / (1 - boundary[3]) * (boundary[0] / boundary[1]) / (low[0] / low[1])
    assert abs(odds / (1 + odds) - low[3]) < 1e-14
    assert max(abs(refined_boundary[3] - boundary[3]), abs(refined_low[3] - low[3])) < 1e-13
    print(f"x oben = {target:.12f}, x an Schwelle = {boundary[3]:.12f}, x unten = {low[3]:.12f}")
    print(f"Delta x oberhalb = {boundary[3] - target:.12e}, unterhalb = {low[3] - boundary[3]:.12e}")
    print(f"x unten aus RG-Invariante = {odds / (1 + odds):.12f}")
    fitted_high = find_high_overlap(target, lambda x: run(x)[1][3])
    print(f"Fuer x unten = Ziel: x oben = {fitted_high:.12f}")
    print(f"g fuer alten Hochskalenfit = {coupling(target):.12f}, g fuer neuen Tiefskalenfit = {coupling(fitted_high):.12f}")
