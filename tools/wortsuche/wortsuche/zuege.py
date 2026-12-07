"""Züge aus Bausteinen (Go-artig: fertige exakte Teilzüge kombinieren statt Buchstabe für Buchstabe suchen).

- ``produkt_suche``: Dijkstra/Mitte-Treffen in der endlichen Gruppe der vorzeichenbehafteten Permutationen. Züge sind
  Bausteine der Bibliothek (Kosten = Wortlänge). Gefunden wird ein Produkt von Bausteinen mit Wert = Ziel.
- ``konjugations_suche``: Ziel = Viertel-Drehung W_K. Ist h ein Wort mit h(e₀ ∧ e_k) = σ e₀ ∧ e_K und w ein Wort für
  W_k^{σ}, dann ist h w h⁻¹ = W_K (die übrigen 14 Richtungen bleiben fest, weil W_k sie festhält). Kombiniert werden
  Konjugatoren h (aus der Bibliothek oder der Ebenen-Suche) mit Wörtern w (aus der Matrix-Suche), danach gekürzt.

Jedes Ergebnis wird exakt bestätigt (``exakt.gleich_ziel``).
"""
from __future__ import annotations

import heapq
import itertools
import time

import numpy as np

from .algebra import DIM, W, inverses_wort
from .exakt import gleich_ziel
from .symmetrie import erzeuger_wirkung, stabilisator
from .woerter import kuerzen, normalform


def _vp(m):
    """Vorzeichen-Permutation als (perm, sign): m e_j = sign[j] e_{perm[j]}."""
    m = np.asarray(m)
    perm = np.argmax(np.abs(m), axis=0)
    sign = m[perm, np.arange(DIM)]
    return perm.astype(np.int8), sign.astype(np.int8)


def _mal(x, y):
    """(x·y) als (perm, sign): x y e_j = x(σʸ_j e_{πʸ j}) = σʸ_j σˣ_{πʸ j} e_{πˣ πʸ j}."""
    px, sx = x
    py, sy = y
    return px[py], (sy * sx[py]).astype(np.int8)


def _inv(x):
    p, s = x
    q = np.empty_like(p)
    q[p] = np.arange(DIM, dtype=p.dtype)
    return q, s[q].astype(np.int8)


def _key(x):
    return x[0].tobytes() + x[1].tobytes()


def produkt_suche(ziel, bibliothek, max_kosten: int = 18, bericht=None, max_zustaende: int = 5_000_000):
    """Kürzestes Produkt von Bausteinen mit Wert = ziel (bidirektionaler Dijkstra). Rückgabe (Kosten, Wort) oder None."""
    t0 = time.time()
    steine = [b for b in bibliothek.liste() if b.laenge > 0]
    zuege = [(_vp(b.matrix), b.laenge, b.wort) for b in steine]
    start = _vp(np.eye(DIM, dtype=np.int64))
    T = _vp(ziel)
    # vorwärts: Zustand g = Produkt; rückwärts: Zustand g mit g · Rest = T, also Rest = g⁻¹ T
    fw = {_key(start): (0, ())}
    bw = {_key(T): (0, ())}
    qf = [(0, 0, start, ())]
    qb = [(0, 0, T, ())]
    zaehler = itertools.count(1)
    beste = None
    while qf or qb:
        if len(fw) + len(bw) > max_zustaende:
            break
        df = qf[0][0] if qf else 10 ** 9
        db = qb[0][0] if qb else 10 ** 9
        if beste is not None and df + db >= beste[0]:
            break
        if min(df, db) > max_kosten:
            break
        vorwaerts = df <= db
        q, eigene, andere = (qf, fw, bw) if vorwaerts else (qb, bw, fw)
        d, _, g, w = heapq.heappop(q)
        k = _key(g)
        if eigene[k][0] < d:
            continue
        for x, c, ww in zuege:
            nd = d + c
            if nd > max_kosten:
                continue
            if vorwaerts:
                ng = _mal(g, x)
                nw = w + ww
            else:
                ng = _mal(g, _inv(x))      # g · x⁻¹ : Rest wird x · Rest
                nw = ww + w
            nk = _key(ng)
            if nk in eigene and eigene[nk][0] <= nd:
                continue
            eigene[nk] = (nd, nw)
            heapq.heappush(q, (nd, next(zaehler), ng, nw))
            if nk in andere:
                od, ow = andere[nk]
                gesamt = nd + od
                wort = (nw + ow) if vorwaerts else (ow + nw)
                if beste is None or gesamt < beste[0]:
                    beste = (gesamt, wort)
    if bericht:
        bericht(f"  Produkt-Suche: {len(fw)} + {len(bw)} Zustände, bestes {beste[0] if beste else None}, "
                f"{time.time() - t0:.0f} s")
    if beste is None:
        return None
    assert gleich_ziel(beste[1], ziel)
    return beste


def konjugatoren_aus_bibliothek(bibliothek, k: int, K: int):
    """Bausteine h mit h e₀ = ±e₀ … genauer: h(e₀ ∧ e_k) = σ (e₀ ∧ e_K). Rückgabe [(σ, Wort)]."""
    out = []
    for b in bibliothek.liste():
        m = b.matrix
        x, y = m[:, 0], m[:, k]
        # Plücker-Koordinate (0, K) und alle übrigen null
        pl = np.outer(x, y) - np.outer(y, x)
        soll = np.zeros((DIM, DIM), dtype=np.int64)
        soll[0, K], soll[K, 0] = 1, -1
        if np.array_equal(pl, soll):
            out.append((1, b.wort))
        elif np.array_equal(pl, -soll):
            out.append((-1, b.wort))
    return out


def woerter_fuer(ziel, laenge: int, suche=None, symmetrie_aufklappen: bool = True, bericht=None):
    """Alle Wörter der gegebenen Länge für ziel (Matrix-Suche mit Symmetrie, Treffer über den Stabilisator aufgeklappt)."""
    from .suche import MatrixSuche
    s = suche or MatrixSuche({"Z": ziel})
    erg = s.suche(laenge, symmetrie=True)
    woerter = {w for w, _ in erg.treffer}
    if symmetrie_aufklappen:
        P = erzeuger_wirkung()
        gruppe = stabilisator([ziel])
        woerter = {tuple(int(P[g, a]) for a in w) for w in woerter for g in gruppe}
        woerter = {w for w in woerter if True}
    if bericht:
        bericht(f"  Wörter der Länge {laenge}: {len(woerter)} ({erg.sekunden:.0f} s)")
    return sorted(woerter)


def konjugations_suche(K: int, konjugatoren: dict, woerter: dict, guckloch=None, bericht=None, pruefen_top: int = 20):
    """konjugatoren: k -> [(σ, h)], woerter: (k, σ) -> [w] mit w = W_k^{σ}. Ergebnis: sortierte Liste (Länge, Wort)."""
    t0 = time.time()
    ziel = W(K)
    kandidaten = {}
    for k, hs in konjugatoren.items():
        for sig, h in hs:
            hi = inverses_wort(h)
            for w in woerter.get((k, sig), []):
                x = normalform(tuple(h) + tuple(w) + hi)
                if x not in kandidaten:
                    kandidaten[x] = (k, sig, h, w)
    liste = sorted(kandidaten, key=len)
    if guckloch is not None:
        kurz = []
        for x in liste[: max(pruefen_top * 50, pruefen_top)]:
            kurz.append(kuerzen(x, guckloch))
        liste = sorted(set(kurz) | set(liste), key=len)
    ergebnis = []
    for x in liste[:pruefen_top]:
        if gleich_ziel(x, ziel):
            ergebnis.append((len(x), x))
    if bericht:
        bericht(f"  Konjugations-Suche W{K}: {len(kandidaten)} Kombinationen, kürzeste exakt bestätigt "
                f"{ergebnis[0][0] if ergebnis else None}, {time.time() - t0:.0f} s")
    return ergebnis
