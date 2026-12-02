"""H365 D. Spectral obstructions independent of a proposed lift of the frame swap."""
from fractions import Fraction


def squares(k):
    return k * (k + 2), (k + 1) ** 2


if __name__ == "__main__":
    for k in range(1, 9):
        laplace, cubic = squares(k)
        assert k**2 < laplace < cubic
        laplace_norm = Fraction(laplace, 3)
        cubic_norm = Fraction(cubic, 4)
        difference = laplace_norm - cubic_norm
        assert difference == Fraction((k - 1) * (k + 3), 12)
        print(f"k={k}: Laplace={laplace}, cubic^2={cubic}, normalized difference={difference}")
