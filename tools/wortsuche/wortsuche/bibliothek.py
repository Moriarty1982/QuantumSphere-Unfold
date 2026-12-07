"""Eröffnungsbibliothek: exakte ganzzahlige Bausteine (vorzeichenbehaftete Permutationen) mit ihrem kürzesten bekannten Wort.

Ein Baustein ist ein Wort, dessen Wert für jeden Winkel θ dieselbe ganzzahlige Matrix ist. Gesucht wird modulo p an zwei
Kreispunkten (gleicher Wert ⇒ Kandidat), jeder neue Wert wird mit ``exakt.ganzzahliger_wert`` bestätigt.

Vorlagen:
- ``spiegel6``: gespiegelte Sechser-Wörter Q_L(a)Q_L(b)Q_L(c)·Q_R(c)Q_R(b)Q_R(a) (Punkt 60: 240 verschiedene Werte).
- ``kurz``: alle Wörter der Länge ≤ 4 (Mitte-Treffen A(θ₂)ᵀA(θ₁) = B(θ₂)B(θ₁)ᵀ).
Weitere Vorlagen lassen sich mit ``Bibliothek.hinzu`` einspeisen (z. B. Treffer anderer Suchen).
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field

import numpy as np

from .algebra import DIM, erzeuger, parse_wort, wort_name
from .exakt import ganzzahliger_wert, ist_vorzeichen_permutation
from .modp import ganzzahl_paar


@dataclass
class Baustein:
    wort: tuple
    matrix: np.ndarray
    herkunft: str = ""

    @property
    def laenge(self):
        return len(self.wort)

    def bild(self) -> list[tuple[int, int]]:
        """[(π(j), σ_j)] mit Baustein e_j = σ_j e_{π(j)}."""
        out = []
        for j in range(DIM):
            i = int(np.nonzero(self.matrix[:, j])[0][0])
            out.append((i, int(self.matrix[i, j])))
        return out


@dataclass
class Bibliothek:
    bausteine: dict = field(default_factory=dict)   # Matrix-Bytes -> Baustein (kürzestes Wort)

    def __len__(self):
        return len(self.bausteine)

    def hinzu(self, wort, matrix=None, herkunft="", pruefen=True) -> bool:
        """Fügt ein Wort hinzu, wenn sein Wert ganzzahlig ist und neu oder kürzer. Rückgabe: aufgenommen?"""
        wort = tuple(int(g) for g in wort)
        if pruefen or matrix is None:
            m = ganzzahliger_wert(wort)
            if m is None:
                return False
            if matrix is not None and not np.array_equal(m, matrix):
                raise ValueError("Wert passt nicht zur angegebenen Matrix")
            matrix = m
        key = np.asarray(matrix, dtype=np.int64).tobytes()
        alt = self.bausteine.get(key)
        if alt is not None and alt.laenge <= len(wort):
            return False
        self.bausteine[key] = Baustein(wort, np.asarray(matrix, dtype=np.int64), herkunft)
        return True

    def liste(self):
        return sorted(self.bausteine.values(), key=lambda b: (b.laenge, b.wort))

    # --- Speichern -------------------------------------------------------------------------------------------------
    def speichern(self, pfad):
        daten = [{"wort": wort_name(b.wort).split(" ") if b.wort else [], "laenge": b.laenge, "herkunft": b.herkunft,
                  "bild": b.bild()} for b in self.liste()]
        with open(pfad, "w", encoding="utf-8") as f:
            json.dump({"format": "wortsuche-bibliothek-1", "anzahl": len(daten), "bausteine": daten}, f,
                      ensure_ascii=False, indent=0)

    @classmethod
    def laden(cls, pfad, pruefen=False):
        with open(pfad, encoding="utf-8") as f:
            daten = json.load(f)
        bib = cls()
        for d in daten["bausteine"]:
            m = np.zeros((DIM, DIM), dtype=np.int64)
            for j, (i, s) in enumerate(d["bild"]):
                m[i, j] = s
            bib.hinzu(parse_wort(d["wort"]), m, d.get("herkunft", ""), pruefen=pruefen)
        return bib


def _ganzzahl_kandidat(m1, m2, p) -> bool:
    if not np.array_equal(m1, m2):
        return False
    x = np.where(m1 > p // 2, m1 - p, m1)
    return ist_vorzeichen_permutation(x)


def _modp_matrix(m, p):
    x = np.asarray(m, dtype=np.int64)
    return np.where(x > p // 2, x - p, x)


def spiegel6(bib: Bibliothek | None = None, bericht=None) -> Bibliothek:
    """Alle ganzzahligen Werte gespiegelter Sechser-Wörter (je Wert das erste gefundene Wort, exakt bestätigt)."""
    bib = bib if bib is not None else Bibliothek()
    s1, s2 = ganzzahl_paar()
    p = s1.p
    gs = erzeuger()
    L_ = [g.index for g in gs if g.seite == "L"]
    pos = {(g.seite, g.z, g.e): g.index for g in gs}
    R_ = [pos[("R", gs[a].z, gs[a].e)] for a in L_]       # gleiche Reihenfolge wie L_
    neu = 0
    for s in (s1, s2):
        s.Mid = np.fmod(np.einsum("cij,cjk->cik", s.G[L_], s.G[R_]), p)
    gesehen = set()
    for ia, a in enumerate(L_):
        for ib, b in enumerate(L_):
            ws = []
            for s in (s1, s2):
                X = s.mal(s.G[a], s.G[b])
                Y = s.mal(s.G[R_[ib]], s.G[R_[ia]])
                ws.append(np.fmod(np.fmod(np.einsum("ij,cjk->cik", X, s.Mid), p) @ Y, p))
            gleich = np.all(ws[0] == ws[1], axis=(1, 2))
            for ic in np.nonzero(gleich)[0]:
                m = _modp_matrix(ws[0][ic], p)
                if not ist_vorzeichen_permutation(m):
                    continue
                key = m.tobytes()
                if key in gesehen:
                    continue
                gesehen.add(key)
                c = L_[ic]
                wort = (a, b, c, R_[ic], R_[ib], R_[ia])
                if bib.hinzu(wort, herkunft="spiegel6"):
                    neu += 1
    if bericht:
        bericht(f"spiegel6: {len(gesehen)} verschiedene ganzzahlige Werte, {neu} neu in der Bibliothek")
    return bib


def kurz(maxlaenge: int = 4, bib: Bibliothek | None = None, bericht=None) -> Bibliothek:
    """Alle ganzzahligen Werte von Wörtern der Länge 1 … maxlaenge (≤ 4), vollständig."""
    assert maxlaenge <= 4
    bib = bib if bib is not None else Bibliothek()
    s1, s2 = ganzzahl_paar()
    p = s1.p
    n = len(erzeuger())
    rng = np.random.default_rng(5)
    uv = [(rng.integers(0, p, DIM).astype(float), rng.integers(0, p, DIM).astype(float)) for _ in range(2)]

    def alle(laenge, s):
        if laenge == 0:
            return np.eye(DIM)[None]
        M = s.G
        for _ in range(laenge - 1):
            M = np.fmod(np.einsum("aij,bjk->abik", M, s.G), p).reshape(-1, DIM, DIM)
        return M

    def idx(i, laenge):
        out = []
        for _ in range(laenge):
            out.append(i % n)
            i //= n
        return tuple(reversed(out))

    neu = 0
    gesamt = set()
    for L in range(1, maxlaenge + 1):
        a = L // 2
        b = L - a
        A1, A2 = alle(a, s1), alle(a, s2)
        B1, B2 = alle(b, s1), alle(b, s2)
        # Schlüssel von A(θ₂)ᵀA(θ₁) und B(θ₂)B(θ₁)ᵀ
        def schl(X):
            k = [np.fmod(np.fmod(X @ v, p) @ u, p) for u, v in uv]      # uᵀ X v je Paar
            return k[0].astype(np.int64) * p + k[1].astype(np.int64)
        KA = schl(np.fmod(np.einsum("aji,ajk->aik", A2, A1), p))
        KB = schl(np.fmod(np.einsum("aij,akj->aik", B2, B1), p))
        ordnung = np.argsort(KB)
        sk = KB[ordnung]
        lo = np.searchsorted(sk, KA, "left")
        hi = np.searchsorted(sk, KA, "right")
        for ia in np.nonzero(hi > lo)[0]:
            for ib in ordnung[lo[ia]:hi[ia]]:
                m = _modp_matrix(np.fmod(A1[ia] @ B1[ib], p), p)
                if not ist_vorzeichen_permutation(m):
                    continue
                key = m.tobytes()
                if key in gesamt:
                    continue
                gesamt.add(key)
                if bib.hinzu(idx(int(ia), a) + idx(int(ib), b), herkunft=f"kurz{L}"):
                    neu += 1
        if bericht:
            bericht(f"kurz: Länge {L}: bisher {len(gesamt)} verschiedene ganzzahlige Werte, {neu} neu in der Bibliothek")
    return bib
