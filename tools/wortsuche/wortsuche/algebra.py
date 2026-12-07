"""Sedenionen (Cayley-Dickson, Konvention der Erkundung „Frames im flachen Vier-Sektoren-Bild“) und die Nullteiler-Erzeuger.

Alles hier ist ganzzahlig und exakt:
- ``VORZ[i, j]`` und ``i ^ j``: e_i e_j = VORZ[i, j] e_{i^j}.
- ``L[k]`` (Linksmultiplikation mit e_k) und ``R[k]`` (Rechtsmultiplikation) als ganzzahlige 16x16-Matrizen.
- ``nullteiler()``: die 84 Diagonalen (i, j, s) mit e_i + s e_j Nullteiler (i < j).
- ``Erzeuger``: Q_L(ẑ)^{±1}, Q_R(ẑ)^{±1} = exp(± π/2 · X(ẑ)), X = L oder R, ẑ = (e_i + s e_j)/√2; zusammen 336.

Die Multiplikationsregel ist dieselbe wie in ``k748_nullteiler_drehung_h517.py`` und in den Wolfram-Gegenproben
(``mult[a,c] - mult[conj[d], b], mult[d,a] + mult[b, conj[c]]``).
"""
from __future__ import annotations

import itertools
import re
from dataclasses import dataclass
from functools import lru_cache

import numpy as np

DIM = 16


def _cd_mult(x, y):
    n = len(x)
    if n == 1:
        return [x[0] * y[0]]
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]

    def conj(v):
        return [v[0]] + [-t for t in v[1:]] if len(v) > 1 else list(v)

    p1 = _cd_mult(a, c)
    p2 = _cd_mult(conj(d), b)
    p3 = _cd_mult(d, a)
    p4 = _cd_mult(b, conj(c))
    return [u - v for u, v in zip(p1, p2)] + [u + v for u, v in zip(p3, p4)]


@lru_cache(maxsize=None)
def tafel() -> np.ndarray:
    """VORZ[i, j] = ±1 mit e_i e_j = VORZ[i, j] e_{i^j}."""
    sg = np.zeros((DIM, DIM), dtype=np.int64)
    for i in range(DIM):
        for j in range(DIM):
            ei = [0] * DIM
            ej = [0] * DIM
            ei[i] = 1
            ej[j] = 1
            prod = _cd_mult(ei, ej)
            k = i ^ j
            assert all(prod[m] == 0 for m in range(DIM) if m != k)
            sg[i, j] = prod[k]
    return sg


def mult(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    sg = tafel()
    out = np.zeros(DIM, dtype=np.result_type(x, y))
    for i in range(DIM):
        if x[i] == 0:
            continue
        for j in range(DIM):
            if y[j] != 0:
                out[i ^ j] += sg[i, j] * x[i] * y[j]
    return out


@lru_cache(maxsize=None)
def links_rechts() -> tuple[np.ndarray, np.ndarray]:
    """L[k] @ x = e_k x, R[k] @ x = x e_k (ganzzahlig, Form (16, 16, 16))."""
    sg = tafel()
    L = np.zeros((DIM, DIM, DIM), dtype=np.int64)
    R = np.zeros((DIM, DIM, DIM), dtype=np.int64)
    for k in range(DIM):
        for j in range(DIM):
            L[k, k ^ j, j] = sg[k, j]
            R[k, j ^ k, j] = sg[j, k]
    return L, R


@lru_cache(maxsize=None)
def nullteiler() -> tuple[tuple[int, int, int], ...]:
    """Die 84 Nullteiler-Diagonalen (i, j, s), i < j, e_i + s e_j teilt Null (L singulär), sortiert."""
    L, _ = links_rechts()
    out = []
    for i, j in itertools.combinations(range(1, DIM), 2):
        for s in (1, -1):
            N = L[i] + s * L[j]
            # N ist ganzzahlig und N^T N hat ganzzahlige Eigenwerte; singulär <=> det = 0 (exakt über Rang in float ist hier sicher)
            if np.linalg.matrix_rank(N.astype(float)) < DIM:
                out.append((i, j, s))
    return tuple(sorted(out))


@dataclass(frozen=True)
class Erzeuger:
    index: int
    seite: str          # 'L' oder 'R'
    z: tuple            # (i, j, s)
    e: int              # +1 oder -1 (Q oder Q^-1)

    @property
    def name(self) -> str:
        i, j, s = self.z
        inv = "⁻¹" if self.e < 0 else ""
        return f"Q{inv}[{self.seite}(e{i}{'+' if s > 0 else '-'}e{j})]"

    def ganzzahlige_matrix(self) -> np.ndarray:
        """N = X(e_i) + s X(e_j) (ganzzahlig), Q = exp(e · π/2 · N/√2)."""
        L, R = links_rechts()
        X = L if self.seite == "L" else R
        i, j, s = self.z
        return X[i] + s * X[j]


@lru_cache(maxsize=None)
def erzeuger() -> tuple[Erzeuger, ...]:
    """Die 336 Erzeuger in fester Reihenfolge: für jedes ẑ (sortiert), Seite L, R, Exponent +1, −1."""
    out = []
    for z in nullteiler():
        for seite in ("L", "R"):
            for e in (1, -1):
                out.append(Erzeuger(len(out), seite, z, e))
    return tuple(out)


@lru_cache(maxsize=None)
def inverse_indizes() -> np.ndarray:
    gs = erzeuger()
    pos = {(g.seite, g.z, g.e): g.index for g in gs}
    return np.array([pos[(g.seite, g.z, -g.e)] for g in gs], dtype=np.int64)


_NAME = re.compile(r"Q(⁻¹|\^-1)?\[?([LR])\(e(\d+)([+-])e(\d+)\)\]?")


def parse_buchstabe(tok: str) -> int:
    """'Q[L(e1-e10)]', 'Q⁻¹[R(e2+e9)]' oder 'Q^-1[R(e2+e9)]' -> Index des Erzeugers."""
    m = _NAME.fullmatch(tok.strip())
    if not m:
        raise ValueError(f"unbekannter Buchstabe: {tok!r}")
    inv, seite, i, s, j = m.groups()
    z = (int(i), int(j), 1 if s == "+" else -1)
    e = -1 if inv else 1
    for g in erzeuger():
        if g.seite == seite and g.z == z and g.e == e:
            return g.index
    raise ValueError(f"kein Nullteiler: {tok!r}")


def parse_wort(text) -> tuple[int, ...]:
    if isinstance(text, (list, tuple)):
        return tuple(parse_buchstabe(t) if isinstance(t, str) else int(t) for t in text)
    toks = re.findall(r"Q(?:⁻¹|\^-1)?\[?[LR]\(e\d+[+-]e\d+\)\]?", text)
    return tuple(parse_buchstabe(t) for t in toks)


def wort_name(wort) -> str:
    gs = erzeuger()
    return " ".join(gs[a].name for a in wort)


def inverses_wort(wort) -> tuple[int, ...]:
    inv = inverse_indizes()
    return tuple(int(inv[a]) for a in reversed(wort))


def W(k: int, inverse: bool = False) -> np.ndarray:
    """Viertel-Drehung W_k: e_0 -> e_k, e_k -> -e_0, alle übrigen Richtungen fest (ganzzahlig)."""
    m = np.eye(DIM, dtype=np.int64)
    m[:, 0] = 0
    m[:, k] = 0
    m[k, 0] = 1
    m[0, k] = -1
    return m.T.copy() if inverse else m


def ziel_aus_text(text: str) -> np.ndarray:
    """'W8', 'W8^-1', 'W9' ... -> ganzzahlige Matrix."""
    m = re.fullmatch(r"W(\d+)(\^-1|⁻¹)?", text.strip())
    if not m:
        raise ValueError(f"Ziel nicht erkannt: {text!r} (erwartet W<k> oder W<k>^-1)")
    return W(int(m.group(1)), bool(m.group(2)))
