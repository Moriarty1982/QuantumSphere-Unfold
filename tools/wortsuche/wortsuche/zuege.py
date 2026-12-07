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


def drehungs_konjugation(K: int, drehwoerter, max_a: int = 3, max_b: int = 2, specs=None, saat: int = 3,
                         bericht=None, je_ebene: int = 2000, pruef_je_laenge: int = 30):
    """W_K^{±1} = h · u · h⁻¹ mit u = zyklische Drehung eines Drehwortes und |h| ≤ max_a + max_b.

    drehwoerter: Liste (w, x, y): w ist die Viertel-Drehung e_x -> e_y (übrige Richtungen fest), z. B. (Wort für W_k, 0, k).
    Für u = w[j:] + w[:j] = r⁻¹ w r (r = w[:j]) ist u die Viertel-Drehung in der Ebene r⁻¹(e_x ∧ e_y). Gesucht wird
    h = A·B mit B r⁻¹(e_x ∧ e_y) = σ Aᵀ(e₀ ∧ e_K) (Mitte-Treffen über Ebenen-Schlüssel wie in ``suche.ebenen_suche``),
    vollständig für |A| ≤ max_a, |B| ≤ max_b. Treffer: h u h⁻¹ = W_K^σ, gekürzt und exakt bestätigt.
    Rückgabe: Liste (Länge, Wort, σ) aufsteigend.
    """
    from .algebra import DIM as _D, inverses_wort as _inv
    from .modp import standard_paar
    from .suche import NG, Tabelle, antisymmetrisch, vektoren_links, vektoren_transponiert, ziffern

    t0 = time.time()
    specs = specs or standard_paar()
    rng = np.random.default_rng(saat)
    Om = [antisymmetrisch(s, rng) for s in specs]
    I = np.eye(_D)
    p2 = specs[1].p

    def biv(s, O, X, Y):
        return np.fmod(np.einsum("ri,ri->r", np.fmod(X @ O, s.p), Y), s.p)

    # Tabelle: Aᵀ(e0 ∧ eK) für alle A der Längen 0..max_a (Index: (Länge, Nummer))
    teile, laengen = [], []
    for la in range(max_a + 1):
        ks = []
        for s, O in zip(specs, Om):
            if la == 0:
                ks.append(biv(s, O, I[0][None], I[K][None]))
                continue
            out = []
            for g in range(NG):
                AX = vektoren_transponiert(s, s.G[g].T @ I[0], la - 1)
                AY = vektoren_transponiert(s, s.G[g].T @ I[K], la - 1)
                out.append(biv(s, O, AX, AY))
            ks.append(np.concatenate(out))
        teile.append(ks[0].astype(np.int64) * p2 + ks[1].astype(np.int64))
        laengen.append(la)
    tabs = [Tabelle.aus(t, bitbreite=30 if len(t) > 1 << 20 else 24) for t in teile]
    if bericht:
        bericht(f"  Drehungs-Konjugation: Tabellen {[len(t) for t in teile]} ({time.time() - t0:.0f} s)")

    # Ebenen sammeln: gleiche Ebene -> eine Anfrage, alle zugehörigen Drehwörter u
    ebenen = {}
    for w, x, y in drehwoerter:
        for j in range(len(w)):
            r = tuple(w[:j])
            u = tuple(w[j:]) + r
            vs = []
            for s in specs:
                Rm = s.wort(r)
                vs.append((np.fmod(Rm.T @ I[x], s.p), np.fmod(Rm.T @ I[y], s.p)))
            ekey = tuple(int(k) for k in (biv(s, O, v1[None], v2[None])[0] for s, O, (v1, v2) in zip(specs, Om, vs)))
            if ekey not in ebenen:
                ebenen[ekey] = (vs, [])
            ebenen[ekey][1].append(u)
    if bericht:
        bericht(f"  Drehungs-Konjugation: {len(ebenen)} verschiedene Ebenen aus {len(drehwoerter)} Drehwörtern")
    # je Ebene: kleinste Konjugator-Länge |h| = la + lb zuerst, davon höchstens je_ebene Stichproben
    gefunden = {}
    kuerzeste_h = {}
    for nr, (ekey, (vs, us)) in enumerate(ebenen.items()):
        bvek = {}
        for L in range(max_a + max_b + 1):
            treffer_h = []
            for lb in range(min(L, max_b) + 1):
                la = L - lb
                if la > max_a:
                    continue
                if lb not in bvek:
                    bvek[lb] = [biv(s, O, vektoren_links(s, v1, lb), vektoren_links(s, v2, lb))
                                for s, O, (v1, v2) in zip(specs, Om, vs)]
                for sig in (1, -1):
                    q = [np.fmod(sig * k + s.p, s.p) for k, s in zip(bvek[lb], specs)]
                    qq = q[0].astype(np.int64) * p2 + q[1].astype(np.int64)
                    for ib, pos in tabs[la].treffer(qq):
                        for ia in pos[:je_ebene]:
                            treffer_h.append((sig, ziffern(int(ia), la) + ziffern(ib, lb)))
                        if len(treffer_h) >= je_ebene:
                            break
            if treffer_h:
                kuerzeste_h[ekey] = L
                for sig, h in treffer_h[:je_ebene]:
                    for u in us:
                        wort = normalform(h + u + _inv(h))
                        gefunden.setdefault((sig, wort), (h, u))
                break
    if bericht:
        from collections import Counter
        bericht(f"  kürzester Konjugator je Ebene (Länge: Anzahl Ebenen): {dict(sorted(Counter(kuerzeste_h.values()).items()))}, "
                f"ohne Konjugator bis {max_a + max_b}: {len(ebenen) - len(kuerzeste_h)}")
    liste = sorted(gefunden, key=lambda sw: (len(sw[1]), sw[1]))
    from collections import Counter
    verteilung = dict(sorted(Counter(len(w) for _, w in liste).items()))
    # exakt prüfen: je Länge höchstens pruef_je_laenge Wörter, nur die zwei kürzesten Längen
    ergebnis = []
    laengen_ = sorted(verteilung)[:2]
    for L in laengen_:
        for sig, wort in [sw for sw in liste if len(sw[1]) == L][:pruef_je_laenge]:
            if gleich_ziel(wort, W(K, inverse=(sig < 0))):
                ergebnis.append((len(wort), wort, sig))
    if bericht:
        bericht(f"  Längenverteilung der gekürzten Kandidaten: {verteilung}")
        bericht(f"  Drehungs-Konjugation W{K}: {len(ebenen)} Ebenen, {len(gefunden)} Kandidaten, kürzeste exakt "
                f"{ergebnis[0][0] if ergebnis else None} ({time.time() - t0:.0f} s)")
    return ergebnis
