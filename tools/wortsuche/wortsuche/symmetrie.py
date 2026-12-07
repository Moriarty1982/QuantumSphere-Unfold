"""Automorphismen der Sedenionen als vorzeichenbehaftete Permutationen und ihre Wirkung auf Erzeuger, Elemente und Wörter.

Ein Automorphismus S (S(xy) = S(x)S(y)) erfüllt S L(x) S⁻¹ = L(Sx), S R(x) S⁻¹ = R(Sx). Für S als vorzeichenbehaftete Permutation
e_i -> σ_i e_{π(i)} schickt er Nullteiler auf Nullteiler, also Erzeuger auf Erzeuger. Ein Wort w ergibt T genau dann, wenn das
konjugierte Wort S w S⁻¹ (buchstabenweise) S T S⁻¹ ergibt. Gesucht wird daher nur über Bahnen.

Gefunden werden die Permutationen π linear über F_2 (auf den Index-Bits) mit lösbaren Vorzeichen; geprüft wird jede gegen die Tafel.
"""
from __future__ import annotations

import itertools
from dataclasses import dataclass
from functools import lru_cache

import numpy as np

from .algebra import DIM, erzeuger, tafel


def _loese_f2(zeilen):
    """Zeilen (maske, rechte_seite) über F_2; eine Lösung als Bitliste oder None."""
    piv = {}
    for r, c in zeilen:
        for bb in sorted(piv, reverse=True):
            if r >> bb & 1:
                r ^= piv[bb][0]
                c ^= piv[bb][1]
        if r:
            piv[r.bit_length() - 1] = (r, c)
        elif c:
            return None
    x = [0] * DIM
    for bb in sorted(piv):
        r, c = piv[bb]
        v = c
        for k in range(bb):
            if r >> k & 1:
                v ^= x[k]
        x[bb] = v
    return x


@dataclass(frozen=True)
class Automorphismen:
    perm: np.ndarray    # (n, 16): S e_i = sign[i] e_{perm[i]}
    sign: np.ndarray    # (n, 16)

    def __len__(self):
        return len(self.perm)

    def matrix(self, k: int) -> np.ndarray:
        S = np.zeros((DIM, DIM), dtype=np.int64)
        S[self.perm[k], np.arange(DIM)] = self.sign[k]
        return S


@lru_cache(maxsize=None)
def automorphismen() -> Automorphismen:
    """Alle Automorphismen, die als vorzeichenbehaftete Permutation mit F_2-linearer Index-Permutation wirken."""
    sg = tafel()
    # Lösungen des homogenen Systems: x_i = lineares Funktional der Index-Bits (16 Stück)
    homogen = [[bin(i & m).count("1") & 1 for i in range(DIM)] for m in range(DIM)]
    perms, signs = [], []
    for bilder in itertools.product(range(1, DIM), repeat=4):
        # π(i) = XOR der Bilder der gesetzten Bits; π muss bijektiv sein
        pm = []
        for i in range(DIM):
            v = 0
            for b in range(4):
                if i >> b & 1:
                    v ^= bilder[b]
            pm.append(v)
        if len(set(pm)) != DIM:
            continue
        zeilen = []
        for i in range(1, DIM):
            for j in range(1, DIM):
                if i != j:
                    r = (1 << i) ^ (1 << j) ^ (1 << (i ^ j))
                    zeilen.append((r, 0 if sg[pm[i], pm[j]] == sg[i, j] else 1))
        # i = j: e_i e_i = −1 -> S e_i S e_i = −1 automatisch; x_0 = 0 (e_0 fest)
        zeilen.append((1, 0))
        x = _loese_f2(zeilen)
        if x is None:
            continue
        for h in homogen:
            y = [(x[i] ^ h[i]) for i in range(DIM)]
            perms.append(pm)
            signs.append([(-1) ** y[i] for i in range(DIM)])
    perm = np.array(perms, dtype=np.int64)
    sign = np.array(signs, dtype=np.int64)
    # Probe gegen die Tafel: S(e_i e_j) = S(e_i) S(e_j)
    for k in range(len(perm)):
        p, s = perm[k], sign[k]
        for i in range(DIM):
            for j in range(DIM):
                assert s[i ^ j] * sg[i, j] == s[i] * s[j] * sg[p[i], p[j]]
    return Automorphismen(perm, sign)


@lru_cache(maxsize=None)
def erzeuger_wirkung() -> np.ndarray:
    """(n_aut, 336): Index des Bildes jedes Erzeugers (exakt über die Diagonalen)."""
    A = automorphismen()
    gs = erzeuger()
    pos = {(g.seite, g.z, g.e): g.index for g in gs}
    out = np.zeros((len(A), len(gs)), dtype=np.int64)
    for k in range(len(A)):
        p, s = A.perm[k], A.sign[k]
        for g in gs:
            i, j, sz = g.z
            # S(e_i + sz e_j) = s_i e_{p_i} + sz s_j e_{p_j}
            a, b = (p[i], s[i]), (p[j], sz * s[j])
            if a[0] > b[0]:
                a, b = b, a
            sigma = a[1]                 # Vorfaktor, damit der erste Koeffizient +1 ist
            z2 = (int(a[0]), int(b[0]), int(b[1] * sigma))
            out[k, g.index] = pos[(g.seite, z2, g.e * sigma)]
    return out


def konjugiere_element(k: int, m: np.ndarray) -> np.ndarray:
    """S_k m S_k⁻¹ für eine ganzzahlige Matrix m."""
    A = automorphismen()
    S = A.matrix(k)
    return S @ m @ S.T


def stabilisator(ziele) -> list[int]:
    """Automorphismen, die die Zielmenge (Liste ganzzahliger Matrizen) auf sich abbilden."""
    keys = {np.asarray(z, dtype=np.int64).tobytes() for z in ziele}
    A = automorphismen()
    out = []
    for k in range(len(A)):
        if all(konjugiere_element(k, np.asarray(z, dtype=np.int64)).tobytes() in keys for z in ziele):
            out.append(k)
    return out


def bahn_vertreter(laenge: int, gruppe=None) -> list[tuple[int, ...]]:
    """Vertreter der Bahnen der Wort-Anfänge (Länge 1 oder 2) unter der Untergruppe ``gruppe`` (Indizes der Automorphismen)."""
    P = erzeuger_wirkung()
    if gruppe is not None:
        P = P[list(gruppe)]
    n = P.shape[1]
    if laenge == 1:
        gesehen = np.zeros(n, bool)
        reps = []
        for a in range(n):
            if not gesehen[a]:
                reps.append((a,))
                gesehen[P[:, a]] = True
        return reps
    if laenge == 2:
        gesehen = np.zeros((n, n), bool)
        reps = []
        for a in range(n):
            for b in range(n):
                if not gesehen[a, b]:
                    reps.append((a, b))
                    gesehen[P[:, a], P[:, b]] = True
        return reps
    raise ValueError("nur Länge 1 oder 2")


def kanonisch(m: np.ndarray, gruppe=None) -> bytes:
    """Kanonischer Vertreter einer ganzzahligen Matrix unter Konjugation (kleinste Bytefolge der Bahn)."""
    A = automorphismen()
    ks = range(len(A)) if gruppe is None else gruppe
    return min(konjugiere_element(k, m).tobytes() for k in ks)
