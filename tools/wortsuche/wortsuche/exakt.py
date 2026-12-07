"""Exakte Arithmetik für Wörter aus Nullteiler-Vierteldrehungen.

Für einen Erzeuger mit N = X(e_i) + s X(e_j) (ganzzahlig) und A = N/√2 gilt A² = N²/2 mit Eigenwerten 0, −1, −2. Daher

    Q = exp(e·π/2·A) = M0 + c·Mc + s·Ms,   c = cos θ, s = sin θ, θ = π/√2,

    16·M0 = 2(N²+2)(N²+4) − 2√2·eN³(N²+4),   16·Mc = 2N²(N²+2),   16·Ms = eN³(N²+2)

(Projektoren auf die Eigenräume als Polynome in N²). Die Einträge liegen in Z[√2]/16. Ein Wort der Länge n ist also ein
trigonometrisches Polynom vom Grad ≤ n in θ mit Koeffizienten in Q(√2).

Exaktheit. Weil e^{iθ} = (−1)^{1/√2} transzendent ist (Gelfond–Schneider), gilt eine Gleichung Wort = Ziel genau dann, wenn sie als
Polynom-Identität in (c, s) modulo c² + s² = 1 gilt, also für **jeden** Winkel θ. Eine Differenz vom Grad ≤ n, die an 2n + 1
verschiedenen Winkeln verschwindet, ist null. Geprüft wird an den rationalen Kreispunkten
c = (1 − t²)/(1 + t²), s = 2t/(1 + t²), t = 0, 1, …, 2n, in Z[√2] mit Python-Ganzzahlen (keine Rundung).
Dieselbe Überlegung trägt die Rechnung modulo p (``modp.py``): eine wahre Gleichung bleibt bei jeder Spezialisierung wahr.
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np

from .algebra import DIM, erzeuger

I16 = np.eye(DIM, dtype=np.int64)


@lru_cache(maxsize=None)
def teile(index: int) -> tuple[tuple[np.ndarray, np.ndarray], np.ndarray, np.ndarray]:
    """(16·M0 als (a, b) mit a + b√2, 16·Mc, 16·Ms) ganzzahlig (int64)."""
    g = erzeuger()[index]
    N = g.e * g.ganzzahlige_matrix()
    N2 = N @ N
    N3 = N2 @ N
    m0a = 2 * (N2 + 2 * I16) @ (N2 + 4 * I16)
    m0b = -2 * N3 @ (N2 + 4 * I16)
    mc = 2 * N2 @ (N2 + 2 * I16)
    ms = N3 @ (N2 + 2 * I16)
    return (m0a, m0b), mc, ms


def numerisch(index: int, theta: float = np.pi / np.sqrt(2)) -> np.ndarray:
    """Q als float-Matrix (für Kontrollen)."""
    (a, b), mc, ms = teile(index)
    return (a + np.sqrt(2) * b + np.cos(theta) * mc + np.sin(theta) * ms) / 16.0


def wort_numerisch(wort, theta: float = np.pi / np.sqrt(2)) -> np.ndarray:
    m = np.eye(DIM)
    for a in wort:
        m = m @ numerisch(a, theta)
    return m


def _obj(m):
    return np.array(m, dtype=object)


def _z2_mul(x, y):
    a1, b1 = x
    a2, b2 = y
    return (a1.dot(a2) + 2 * b1.dot(b2), a1.dot(b2) + b1.dot(a2))


@lru_cache(maxsize=None)
def _punkt_erzeuger(index: int, t: int):
    """16(1+t²)·Q am Kreispunkt t als (a, b) in Z[√2], Python-Ganzzahlen."""
    (m0a, m0b), mc, ms = teile(index)
    k = 1 + t * t
    a = _obj(k * m0a + (1 - t * t) * mc + 2 * t * ms)
    b = _obj(k * m0b)
    return a, b


def wort_am_punkt(wort, t: int):
    """(16(1+t²))^n · Wort am Kreispunkt t, exakt als (a, b) mit a + b√2."""
    a = _obj(I16)
    b = _obj(np.zeros((DIM, DIM), dtype=np.int64))
    x = (a, b)
    for g in wort:
        x = _z2_mul(x, _punkt_erzeuger(int(g), t))
    return x


def gleich_ziel(wort, ziel: np.ndarray) -> bool:
    """Exakt: Wort == ziel (ziel ganzzahlige 16x16-Matrix) für jeden Winkel θ, also auch für θ = π/√2."""
    n = len(wort)
    z = _obj(np.asarray(ziel, dtype=np.int64))
    for t in range(2 * n + 1):
        a, b = wort_am_punkt(wort, t)
        fak = (16 * (1 + t * t)) ** n
        if any(v != 0 for v in b.flat):
            return False
        if not np.array_equal(a, fak * z):
            return False
    return True


def gleiche_woerter(w1, w2) -> bool:
    """Exakt: zwei Wörter ergeben dieselbe Matrix."""
    n1, n2 = len(w1), len(w2)
    for t in range(2 * max(n1, n2) + 1):
        k = 16 * (1 + t * t)
        a1, b1 = wort_am_punkt(w1, t)
        a2, b2 = wort_am_punkt(w2, t)
        if not (np.array_equal(a1 * k ** n2, a2 * k ** n1) and np.array_equal(b1 * k ** n2, b2 * k ** n1)):
            return False
    return True


def ganzzahliger_wert(wort):
    """Exakt: ist das Wort für alle θ dieselbe ganzzahlige Matrix? Dann diese Matrix (int64), sonst None."""
    n = len(wort)
    wert = None
    for t in range(2 * n + 1):
        a, b = wort_am_punkt(wort, t)
        if any(v != 0 for v in b.flat):
            return None
        fak = (16 * (1 + t * t)) ** n
        if any(v % fak != 0 for v in a.flat):
            return None
        m = np.array([[v // fak for v in row] for row in a], dtype=np.int64)
        if wert is None:
            wert = m
        elif not np.array_equal(m, wert):
            return None
    return wert


def ist_vorzeichen_permutation(m: np.ndarray) -> bool:
    m = np.asarray(m)
    return bool(np.all(np.isin(m, (-1, 0, 1))) and np.all(np.abs(m).sum(0) == 1) and np.all(np.abs(m).sum(1) == 1))
