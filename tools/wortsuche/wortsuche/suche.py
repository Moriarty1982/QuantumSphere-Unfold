"""Vollständige Suche per Mitte-Treffen (modulo p, jeder Treffer exakt bestätigt).

Zielmatrix T, Wortlänge n = a + b. Gesucht sind Wörter A·B = T mit |A| = a, |B| = b ⇔ B = Aᵀ T (Erzeuger orthogonal).

Tabelle (B-Seite): Schlüssel uᵀ B v für alle 336^b Wörter B, je Spezialisierung ein Wert, zusammen ein 48-Bit-Schlüssel.
Anfrage (A-Seite): uᵀ Aᵀ T v = (A u)·(T v). Mit A = Anfang · Mitte · Ende gilt (A u)·w = (Ende u)·(Mitteᵀ Anfangᵀ w):
für jedes (Anfang, Mitte) ein Matrix-Vektor-Produkt über alle Enden (336² Stück) und ein Nachschlagen (Bitfeld, dann binäre Suche).

Symmetrie: Bleibt die Zielmenge unter einer Gruppe H von Automorphismen fest, genügt je Bahn der Anfänge (Länge 2) ein Vertreter.
Treffer sind dann Vertreter ihrer H-Bahn.

Ebenen: ``ebenen_suche`` findet Wörter h mit h(x ∧ y) = X ∧ Y (orientierte Ebenen), Schlüssel (h x)ᵀ Ω (h y) mit Ω antisymmetrisch.
"""
from __future__ import annotations

import itertools
import time
from dataclasses import dataclass, field

import numpy as np

from .algebra import DIM, erzeuger
from .exakt import gleich_ziel
from .modp import Spezialisierung, standard_paar
from .symmetrie import bahn_vertreter, stabilisator

NG = 336


def _zufall(spec: Spezialisierung, rng, *form):
    return rng.integers(0, spec.p, size=form).astype(np.float64)


def vektoren_links(spec: Spezialisierung, x: np.ndarray, laenge: int) -> np.ndarray:
    """(g1 ⋯ gL) x für alle Wörter (lexikographisch), Form (336^L, 16)."""
    V = x.reshape(1, DIM)
    for _ in range(laenge):
        # neues Wort g + r: G[g] @ V[r]; Index g * len(V) + r
        V = np.fmod(np.einsum("gij,rj->gri", spec.G, V), spec.p).reshape(-1, DIM)
    return V


def vektoren_transponiert(spec: Spezialisierung, y: np.ndarray, laenge: int) -> np.ndarray:
    """(g1 ⋯ gL)ᵀ y = gLᵀ ⋯ g1ᵀ y für alle Wörter (lexikographisch), Form (336^L, 16)."""
    V = y.reshape(1, DIM)
    for _ in range(laenge):
        # neues Wort r + g: G[g]ᵀ @ V[r]; Index r * 336 + g
        V = np.fmod(np.einsum("gji,rj->rgi", spec.G, V), spec.p).reshape(-1, DIM)
    return V


def ziffern(index: int, laenge: int) -> tuple[int, ...]:
    out = []
    for _ in range(laenge):
        out.append(index % NG)
        index //= NG
    return tuple(reversed(out))


@dataclass
class Tabelle:
    """Sortierte Schlüssel der B-Seite mit Bitfeld für den schnellen Ausschluss."""
    schluessel: np.ndarray
    ordnung: np.ndarray
    bits: np.ndarray
    maske: int

    @classmethod
    def aus(cls, keys: np.ndarray, bitbreite: int = 30):
        order = np.argsort(keys, kind="stable")
        sk = keys[order]
        maske = (1 << bitbreite) - 1
        bits = np.zeros(1 << (bitbreite - 3), dtype=np.uint8)
        idx = (sk & maske)
        np.bitwise_or.at(bits, idx >> 3, (1 << (idx & 7)).astype(np.uint8))
        return cls(sk, order, bits, maske)

    def treffer(self, q: np.ndarray):
        """Für Schlüssel q: Liste (i, Positionen in der Tabelle) der Anfragen mit Treffer."""
        idx = q & self.maske
        kandidat = np.nonzero((self.bits[idx >> 3] >> (idx & 7)) & 1)[0]
        if len(kandidat) == 0:
            return []
        qq = q[kandidat]
        lo = np.searchsorted(self.schluessel, qq, "left")
        hi = np.searchsorted(self.schluessel, qq, "right")
        out = []
        for i, l, h in zip(kandidat, lo, hi):
            if h > l:
                out.append((int(i), self.ordnung[l:h]))
        return out


@dataclass
class Ergebnis:
    treffer: list = field(default_factory=list)      # (Wort, Zielname)
    kandidaten: int = 0
    modp_bestaetigt: int = 0
    sekunden: float = 0.0
    anfaenge: int = 0

    def zeile(self, n):
        return (f"Länge {n}: {len(self.treffer)} exakte Treffer, Kandidaten {self.kandidaten}, mod p bestätigt "
                f"{self.modp_bestaetigt}, Anfänge {self.anfaenge}, {self.sekunden:.0f} s")


class MatrixSuche:
    """Mitte-Treffen für ganzzahlige Zielmatrizen (z. B. W8, W8⁻¹)."""

    def __init__(self, ziele: dict, b: int = 3, specs=None, saat: int = 1):
        self.ziele = {k: np.asarray(v, dtype=np.int64) for k, v in ziele.items()}
        self.b = b
        self.specs = specs or standard_paar()
        rng = np.random.default_rng(saat)
        self.u = [_zufall(s, rng, DIM) for s in self.specs]
        self.v = [_zufall(s, rng, DIM) for s in self.specs]
        self._tabelle = None
        self._enden = {}

    def _schluessel(self, k1, k2):
        return k1.astype(np.int64) * self.specs[1].p + k2.astype(np.int64)

    def tabelle(self) -> Tabelle:
        if self._tabelle is None:
            ks = []
            for s, u, v in zip(self.specs, self.u, self.v):
                if self.b == 0:
                    ks.append(np.array([np.fmod(u @ v, s.p)]))
                    continue
                rest = vektoren_links(s, v, self.b - 1)          # (336^(b-1), 16)
                U1 = np.fmod(np.einsum("i,gij->gj", u, s.G), s.p)  # uᵀ G[g1]
                ks.append(np.fmod(U1 @ rest.T, s.p).ravel())      # Index g1 * 336^(b-1) + r
            self._tabelle = Tabelle.aus(self._schluessel(*ks))
        return self._tabelle

    def _enden_vektoren(self, laenge):
        if laenge not in self._enden:
            self._enden[laenge] = [vektoren_links(s, u, laenge) for s, u in zip(self.specs, self.u)]
        return self._enden[laenge]

    def _pruefe(self, wort, erg: Ergebnis):
        for name, T in self.ziele.items():
            if all(np.array_equal(s.wort(wort), s.ganz(T)) for s in self.specs):
                erg.modp_bestaetigt += 1
                if gleich_ziel(wort, T):
                    erg.treffer.append((tuple(int(g) for g in wort), name))

    def _treffer(self, liste, anf, mitte, s2, b, erg):
        for i, pos in liste:
            for bi in pos:
                erg.kandidaten += 1
                wort = anf + mitte + ziffern(i, s2) + ziffern(int(bi), b)
                self._pruefe(wort, erg)

    def suche(self, n: int, symmetrie: bool = True, anfang_bereich=None, bericht=None, max_treffer=None) -> Ergebnis:
        t0 = time.time()
        b = min(self.b, n)
        if b != self.b:
            sub = MatrixSuche(self.ziele, b, self.specs)
            sub.u, sub.v = self.u, self.v
            return sub.suche(n, symmetrie, anfang_bereich, bericht, max_treffer)
        a = n - b
        tab = self.tabelle()
        gruppe = stabilisator(list(self.ziele.values())) if symmetrie else None
        lp = min(2, a) if symmetrie else 0
        if lp:
            anfaenge = bahn_vertreter(lp, gruppe)
        else:
            anfaenge = [()]
        if anfang_bereich is not None:
            anfaenge = anfaenge[anfang_bereich[0]:anfang_bereich[1]]
        s2 = min(2, a - lp)
        m = a - lp - s2
        enden = self._enden_vektoren(s2)
        erg = Ergebnis(anfaenge=len(anfaenge))
        Ts = {name: [s.ganz(T) for s in self.specs] for name, T in self.ziele.items()}
        _ = Ts
        Tv = {name: [np.fmod(T @ v, s.p) for s, T, v in zip(self.specs, Tl, self.v)] for name, Tl in Ts.items()}
        for nr, anf in enumerate(anfaenge):
            Panf = [s.wort(anf) for s in self.specs]
            # je (Anfang, Mitte) ein Block über alle Enden (336^s2 Schlüssel, passt in den Cache)
            for mitte in itertools.product(range(NG), repeat=m):
                Pm = [s.mal(Pa, s.wort(mitte)) for s, Pa in zip(self.specs, Panf)] if m else Panf
                for name in self.ziele:
                    ks = []
                    for s, P, w, E in zip(self.specs, Pm, Tv[name], enden):
                        ks.append(np.fmod(E @ np.fmod(P.T @ w, s.p), s.p))
                    self._treffer(tab.treffer(self._schluessel(*ks)), tuple(anf), tuple(mitte), s2, b, erg)
                if max_treffer and len(erg.treffer) >= max_treffer:
                    break
            if bericht and (nr + 1) % max(1, len(anfaenge) // 10) == 0:
                bericht(f"  Anfang {nr + 1}/{len(anfaenge)}: {len(erg.treffer)} Treffer, {time.time() - t0:.0f} s")
            if max_treffer and len(erg.treffer) >= max_treffer:
                break
        # gleiche Treffer nur einmal (bei b > n-Fall nicht nötig)
        erg.treffer = list(dict.fromkeys(erg.treffer))
        erg.sekunden = time.time() - t0
        return erg


def antisymmetrisch(spec: Spezialisierung, rng) -> np.ndarray:
    A = _zufall(spec, rng, DIM, DIM)
    return np.fmod(A - A.T + spec.p, spec.p)


def ebenen_suche(x: int, y: int, X: int, Y: int, n: int, specs=None, saat: int = 2, bericht=None,
                 vorzeichen: tuple = (1, -1), exakt: bool = True, max_treffer: int | None = None,
                 normalisieren: bool = True):
    """Alle Wörter h der Länge n ≤ 6 mit h(e_x ∧ e_y) = σ e_X ∧ e_Y, σ ∈ vorzeichen. Treffer exakt bestätigt (σ, Wort).

    Zerlegung h = A·B mit |B| = min(3, n), |A| = n − |B|: B(e_x ∧ e_y) = σ Aᵀ(e_X ∧ e_Y). Schlüssel (B e_x)ᵀ Ω (B e_y) gegen
    σ (Aᵀ e_X)ᵀ Ω (Aᵀ e_Y).
    """
    from .exakt import wort_am_punkt  # noqa: F401  (exakte Prüfung unten)

    specs = specs or standard_paar()
    rng = np.random.default_rng(saat)
    Om = [antisymmetrisch(s, rng) for s in specs]
    I = np.eye(DIM)
    b = min(3, n)
    a = n - b
    t0 = time.time()

    def keys_links(s, O, laenge):
        # (g1 · Rest) e_x in Blöcken je g1
        if laenge == 0:
            return np.array([np.fmod(np.fmod(I[x] @ O, s.p) @ I[y], s.p)])
        Rx = vektoren_links(s, I[x], laenge - 1)
        Ry = vektoren_links(s, I[y], laenge - 1)
        out = []
        for g in range(NG):
            Bx = np.fmod(Rx @ s.G[g].T, s.p)
            By = np.fmod(Ry @ s.G[g].T, s.p)
            out.append(np.fmod(np.einsum("ri,ri->r", np.fmod(Bx @ O, s.p), By), s.p))
        return np.concatenate(out)

    def keys_transp(s, O, laenge):
        # (g1 · Rest)ᵀ e_X = Restᵀ (g1ᵀ e_X) in Blöcken je g1
        if laenge == 0:
            return np.array([np.fmod(np.fmod(I[X] @ O, s.p) @ I[Y], s.p)])
        out = []
        for g in range(NG):
            AX = vektoren_transponiert(s, s.G[g].T @ I[X], laenge - 1)
            AY = vektoren_transponiert(s, s.G[g].T @ I[Y], laenge - 1)
            out.append(np.fmod(np.einsum("ri,ri->r", np.fmod(AX @ O, s.p), AY), s.p))
        return np.concatenate(out)

    p2 = specs[1].p
    tk = [keys_links(s, O, b) for s, O in zip(specs, Om)]
    tab = Tabelle.aus(tk[0].astype(np.int64) * p2 + tk[1].astype(np.int64))
    qk = [keys_transp(s, O, a) for s, O in zip(specs, Om)]
    treffer = []
    kand = 0
    if bericht:
        bericht(f"  Ebenen-Suche: Tabelle und Anfragen fertig, {time.time() - t0:.0f} s")
    gesehen = set()
    for sig in vorzeichen:
        q = [np.fmod(sig * k + s.p, s.p) for k, s in zip(qk, specs)]
        qq = q[0].astype(np.int64) * p2 + q[1].astype(np.int64)
        # Treffer blockweise auswerten (es können sehr viele sein)
        for start in range(0, len(qq), 1 << 20):
            for i, pos in tab.treffer(qq[start:start + (1 << 20)]):
                for bi in pos:
                    kand += 1
                    if max_treffer and len(treffer) >= max_treffer:
                        continue
                    wort = ziffern(start + i, a) + ziffern(int(bi), b)
                    if normalisieren:
                        from .woerter import normalform
                        nf = normalform(wort)
                        if (sig, nf) in gesehen:
                            continue
                        gesehen.add((sig, nf))
                    if not exakt or _ebene_exakt(wort, x, y, X, Y, sig):
                        treffer.append((sig, wort))
    if bericht:
        bericht(f"  Ebenen-Suche e{x}∧e{y} -> e{X}∧e{Y}, Länge {n}: {len(treffer)} Treffer "
                f"({'exakt' if exakt else 'modulo p'}), Kandidaten {kand}, {time.time() - t0:.0f} s")
    return treffer


def _ebene_exakt(wort, x, y, X, Y, sig) -> bool:
    """Exakt: h(e_x ∧ e_y) = sig · e_X ∧ e_Y ⇔ h D_xy h⁻¹ = sig · D_XY (D = Viertel-Drehung e_x -> e_y in der Ebene).
    h D hᵀ hat Grad ≤ 2n in θ; Prüfung an 4n + 1 Kreispunkten in Z[√2]."""
    from .exakt import _z2_mul, wort_am_punkt
    n = len(wort)

    def D(p, q):
        m = np.zeros((DIM, DIM), dtype=np.int64)
        m[q, p], m[p, q] = 1, -1
        return m

    Dq = np.array(D(x, y), dtype=object)
    Ds = np.array(sig * D(X, Y), dtype=object)
    null = np.zeros((DIM, DIM), dtype=object)
    for t in range(4 * n + 1):
        a, b = wort_am_punkt(wort, t)                       # K^n h
        links = _z2_mul(_z2_mul((a, b), (Dq, null)), (a.T, b.T))   # K^{2n} h D hᵀ
        K2 = (16 * (1 + t * t)) ** (2 * n)
        if any(v != 0 for v in links[1].flat) or not np.array_equal(links[0], K2 * Ds):
            return False
    return True
