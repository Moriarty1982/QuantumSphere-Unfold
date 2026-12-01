"""Ideal optical taps, coherent recombination and a three-way HC readout."""

import argparse
from math import cos, isfinite, radians, sin, sqrt


PORTS = ("+", "0", "-")


def power(field):
    return sum(component**2 for component in field)


def duality(e, b, angle):
    c, s = cos(angle), sin(angle)
    return (
        tuple(c * x - s * y for x, y in zip(e, b)),
        tuple(s * x + c * y for x, y in zip(e, b)),
    )


def coupler(e, b):
    return (
        tuple((x + y) / sqrt(2) for x, y in zip(e, b)),
        tuple((x - y) / sqrt(2) for x, y in zip(e, b)),
    )


def measure(e, b):
    plus, minus = coupler(e, b)
    tapped = tuple(tuple(x / sqrt(2) for x in field) for field in (plus, minus))
    electric, magnetic = coupler(*tapped)
    return power(tapped[0]), power(tapped[1]), power(electric), power(magnetic)


def readout(e, b, phase, tolerance, minimum_power):
    p_plus, p_minus, p_e, _ = measure(*duality(e, b, phase))
    normalizer = 2 * (p_plus + p_minus)
    s = complex(4 * p_e - normalizer, 2 * (p_plus - p_minus))

    if normalizer <= minimum_power:
        decision = "empty"
    else:
        normalized = s / normalizer
        if abs(normalized) <= tolerance:
            decision = "0"
        elif abs(normalized.imag) > tolerance:
            decision = "complex"
        elif abs(normalized.real) <= tolerance:
            decision = "unresolved"
        else:
            decision = "+" if normalized.real > 0 else "-"
    return s, decision, tuple(int(decision == port) for port in PORTS)


def demonstrate():
    cases = (
        ("positive", (2, 0, 0), (0, 1, 0), "+"),
        ("null", (1, 0, 0), (0, 1, 0), "0"),
        ("negative", (1, 0, 0), (0, 2, 0), "-"),
        ("imaginary", (1, 0, 0), (1, 0, 0), "complex"),
        ("dark", (0, 0, 0), (0, 0, 0), "empty"),
    )
    offset = radians(15)
    for label, e, b, expected in cases:
        e, b = duality(e, b, offset)
        p_plus, p_minus, p_e, p_b = measure(e, b)
        assert abs(sum((p_plus, p_minus, p_e, p_b)) - power(e) - power(b)) < 1e-12
        before, _, _ = readout(e, b, 0, 0.02, 1e-12)
        after, decision, outputs = readout(e, b, radians(-14.4), 0.02, 1e-12)
        assert decision == expected
        print(f"{label:9s} s_raw={before.real:+.6f}{before.imag:+.6f}i "
              f"s_cal={after.real:+.6f}{after.imag:+.6f}i "
              f"decision={decision:7s} ports={outputs}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--electric", nargs=3, type=float, metavar=("X", "Y", "Z"))
    parser.add_argument("--magnetic", nargs=3, type=float, metavar=("X", "Y", "Z"))
    parser.add_argument("--phase-deg", type=float, default=0.0)
    parser.add_argument("--tolerance", type=float, default=0.02)
    parser.add_argument("--min-power", type=float, default=1e-12)
    args = parser.parse_args()
    if args.electric is None and args.magnetic is None:
        demonstrate()
        return
    if args.electric is None or args.magnetic is None:
        parser.error("--electric and --magnetic must be supplied together")
    if not all(map(isfinite, (*args.electric, *args.magnetic, args.phase_deg,
                              args.tolerance, args.min_power))):
        parser.error("field components and thresholds must be finite")
    if not 0 <= args.tolerance < 1 or args.min_power < 0:
        parser.error("require 0 <= tolerance < 1 and min-power >= 0")
    s, decision, outputs = readout(args.electric, args.magnetic, radians(args.phase_deg),
                                   args.tolerance, args.min_power)
    print(f"s={s.real:+.9g}{s.imag:+.9g}i decision={decision} ports={outputs}")


if __name__ == "__main__":
    main()
