"""Schnelle exakte Rechnung modulo p (Spezialisierung).

Ein Wort ist ein Polynom in (c, s) mit Koeffizienten in Z[1/2, √2] (siehe ``exakt.py``). Für eine Primzahl p mit √2 ∈ F_p und
einen Punkt (c, s) auf dem Kreis c² + s² = 1 über F_p ist die Auswertung ein Ringhomomorphismus. Eine wahre Gleichung bleibt also
modulo p wahr: Die Suche modulo p verliert keine Treffer. Umgekehrt kann eine Gleichung modulo p zufällig gelten; deshalb wird
jeder Treffer mit ``exakt.py`` bestätigt. Zwei unabhängige Spezialisierungen machen zufällige Treffer praktisch unmöglich.

Gerechnet wird in float64 mit p < 2^24: Einträge < 2^24, Produkte < 2^48, Summen über 16 Terme < 2^52, also exakt (BLAS).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache

import numpy as np

from .algebra import DIM, erzeuger
from .exakt import teile


def _ist_prim(n: int) -> bool:
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _sqrt_mod(a: int, p: int) -> int:
    """Tonelli–Shanks."""
    a %= p
    if pow(a, (p - 1) // 2, p) != 1:
        raise ValueError("kein Quadrat")
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, tt = 0, t
        while tt != 1:
            tt = tt * tt % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r


def primzahlen(anzahl: int, unter: int = 1 << 24) -> list[int]:
    """Die größten Primzahlen p < unter mit p ≡ ±1 (mod 8) (dann ist 2 ein Quadrat)."""
    out = []
    n = unter - 1
    while len(out) < anzahl:
        if n % 8 in (1, 7) and _ist_prim(n):
            out.append(n)
        n -= 1
    return out


@dataclass
class Spezialisierung:
    """Auswertung modulo p am Kreispunkt t: c = (1 − t²)/(1 + t²), s = 2t/(1 + t²)."""

    p: int
    t: int
    G: np.ndarray = field(init=False, repr=False)       # (336, 16, 16) float64, Werte 0..p−1

    def __post_init__(self):
        p, t = self.p, self.t
        assert p < (1 << 24) and p % 8 in (1, 7)
        k = (1 + t * t) % p
        assert k != 0
        ki = pow(k, p - 2, p)
        c = (1 - t * t) * ki % p
        s = 2 * t * ki % p
        r2 = _sqrt_mod(2, p)
        i16 = pow(16, p - 2, p)
        mats = []
        for g in range(len(erzeuger())):
            (a, b), mc, ms = teile(g)
            m = (a % p + (r2 * (b % p)) % p + c * (mc % p) % p + s * (ms % p) % p) % p
            m = m * i16 % p
            mats.append(m)
        self.G = np.array(mats, dtype=np.float64)

    def mod(self, x):
        return np.fmod(x, self.p)

    def mal(self, a, b):
        return np.fmod(a @ b, self.p)

    def wort(self, wort) -> np.ndarray:
        m = np.eye(DIM)
        for g in wort:
            m = self.mal(m, self.G[g])
        return m

    def ganz(self, m: np.ndarray) -> np.ndarray:
        """Ganzzahlige Matrix (Einträge klein) nach F_p."""
        return np.mod(np.asarray(m, dtype=np.int64), self.p).astype(np.float64)

    def zurueck(self, m: np.ndarray) -> np.ndarray:
        """F_p -> symmetrische Reste (für Vorzeichen-Permutationen: Einträge −1, 0, 1)."""
        x = np.asarray(m, dtype=np.int64)
        return np.where(x > self.p // 2, x - self.p, x)


@lru_cache(maxsize=None)
def standard_paar() -> tuple[Spezialisierung, Spezialisierung]:
    """Zwei unabhängige Spezialisierungen (verschiedene p, verschiedene Kreispunkte)."""
    p1, p2 = primzahlen(2)
    return Spezialisierung(p1, 3), Spezialisierung(p2, 5)


@lru_cache(maxsize=None)
def ganzzahl_paar() -> tuple[Spezialisierung, Spezialisierung]:
    """Zwei Kreispunkte bei gleichem p: ein ganzzahliges Element hat an beiden denselben Wert."""
    p1 = primzahlen(1)[0]
    return Spezialisierung(p1, 3), Spezialisierung(p1, 7)
