"""Wörter kürzen: freie Kürzung, Vertauschungen und Gucklochkürzung (exakt bestätigt).

Relationen der Länge 2 (gefunden modulo p, exakt bestätigt in den Tests): außer g g⁻¹ = 1 vertauschen genau die Paare
Q_L(ẑ)^{±1} und Q_R(ẑ)^{±1} mit gleichem ẑ (L(x) und R(x) vertauschen, weil die Sedenionen flexibel sind: (xy)x = x(yx)).
Weitere Relationen werden nicht angenommen; die Gucklochkürzung sucht kürzere gleichwertige Teilwörter in einer Tabelle
und bestätigt jede Ersetzung exakt.
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np

from .algebra import erzeuger, inverse_indizes
from .exakt import gleiche_woerter
from .modp import standard_paar


@lru_cache(maxsize=None)
def vertauschen() -> np.ndarray:
    """(336, 336) bool: g h = h g (für g ≠ h, h ≠ g⁻¹), modulo p bestimmt; Struktur siehe Modultext."""
    s = standard_paar()[0]
    G = s.G
    AB = np.fmod(np.einsum("aij,bjk->abik", G, G), s.p)
    C = np.all(AB == AB.transpose(1, 0, 2, 3), axis=(2, 3))
    np.fill_diagonal(C, False)
    inv = inverse_indizes()
    C[np.arange(len(inv)), inv] = False
    return C


def frei_kuerzen(wort) -> tuple[int, ...]:
    """Streicht g … g⁻¹, wenn alle Buchstaben dazwischen mit g vertauschen (wiederholt bis nichts mehr geht)."""
    inv = inverse_indizes()
    C = vertauschen()
    w = list(wort)
    geaendert = True
    while geaendert:
        geaendert = False
        for i in range(len(w)):
            for j in range(i + 1, len(w)):
                if w[j] == inv[w[i]]:
                    del w[j]
                    del w[i]
                    geaendert = True
                    break
                if not C[w[i], w[j]]:
                    break
            if geaendert:
                break
    return tuple(w)


def normalform(wort) -> tuple[int, ...]:
    """Freie Kürzung, danach vertauschbare Nachbarn sortiert (kleinerer Index zuerst)."""
    C = vertauschen()
    w = list(frei_kuerzen(wort))
    geaendert = True
    while geaendert:
        geaendert = False
        for i in range(len(w) - 1):
            if C[w[i], w[i + 1]] and w[i] > w[i + 1]:
                w[i], w[i + 1] = w[i + 1], w[i]
                geaendert = True
    return tuple(w)


class Guckloch:
    """Tabelle aller Wörter der Länge ≤ 2 (nach Wert modulo p, zwei Spezialisierungen) für die Gucklochkürzung."""

    def __init__(self):
        self.specs = standard_paar()
        rng = np.random.default_rng(11)
        self.u = [rng.integers(0, s.p, 16).astype(float) for s in self.specs]
        self.v = [rng.integers(0, s.p, 16).astype(float) for s in self.specs]
        n = len(erzeuger())
        self.tab = {}
        self._ein(())
        for a in range(n):
            self._ein((a,))
        ks = []
        for s, u, v in zip(self.specs, self.u, self.v):
            uG = np.fmod(np.einsum("i,aij->aj", u, s.G), s.p)   # uᵀ G[a]
            Gv = np.fmod(np.einsum("bjk,k->bj", s.G, v), s.p)   # G[b] v
            ks.append(np.fmod(uG @ Gv.T, s.p))
        k0, k1 = ks
        for a in range(n):
            for b in range(n):
                key = (int(k0[a, b]), int(k1[a, b]))
                self.tab.setdefault(key, (a, b))

    def _schluessel_matrix(self, ms):
        return tuple(int(np.fmod(np.fmod(u @ m, s.p) @ v, s.p)) for s, u, v, m in zip(self.specs, self.u, self.v, ms))

    def _ein(self, w):
        key = self._schluessel_matrix([s.wort(w) for s in self.specs])
        self.tab.setdefault(key, w)

    def kuerzer(self, teilwort):
        """Kürzeres Wort (Länge ≤ 2) mit gleichem Wert, exakt bestätigt, sonst None."""
        key = self._schluessel_matrix([s.wort(teilwort) for s in self.specs])
        w = self.tab.get(key)
        if w is None or len(w) >= len(teilwort):
            return None
        if gleiche_woerter(w, teilwort):
            return tuple(w)
        return None

    def kuerzen(self, wort, fenster=(4, 3)) -> tuple[int, ...]:
        w = tuple(normalform(wort))
        geaendert = True
        while geaendert:
            geaendert = False
            for f in fenster:
                for i in range(0, len(w) - f + 1):
                    r = self.kuerzer(w[i:i + f])
                    if r is not None:
                        w = tuple(normalform(w[:i] + r + w[i + f:]))
                        geaendert = True
                        break
                if geaendert:
                    break
        return w


def kuerzen(wort, guckloch: Guckloch | None = None) -> tuple[int, ...]:
    """Freie Kürzung mit Vertauschungen, optional Gucklochkürzung."""
    if guckloch is None:
        return normalform(wort)
    return guckloch.kuerzen(wort)
