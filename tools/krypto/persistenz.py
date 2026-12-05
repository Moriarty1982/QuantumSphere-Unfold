#!/usr/bin/env python3
"""Krypto-geführte Persistenz-Analyse (Companion `def:crypto-guided-persistence-analysis-pipeline`).

Kette nach `cor:current-post-r16-persistence-working-rule`:

    Kasiski -> Hash -> Markov -> Bombe/Sieb -> spektrale Menü-Auslese -> Newton-Nachschärfung

Die ersten drei Glieder stehen schon in `krypto_scan.py`. Hier kommen dazu:

* `kasiski_scan`      Kasiski als Periodenschätzer mit Kennzahl (für Nullmodell und Vergleich mit Friedman).
* `periodenmenue`     Kandidaten aus Kasiski, Friedman und Spektrum (das „continuation menu“).
* `bombe_sieb`        `def:bombe-sieve-persistence-elimination`: (1) Sieb an der globalen Nullschwelle,
                      (2) Bombe = Widerspruch (Vielfaches eines Teilers, Muster hält in der zweiten Hälfte nicht),
                      (3) verschachtelte Rückverfolgung je überlebender Periode (welche Phasen tragen das Muster).
* `menue_auslese`     `def:spectral-menu-readout`: selbstadjungierter Menü-Operator aus den Mustern, Rangfolge
                      über die oberste Eigenrichtung.
* `newton_frequenz`   `def:newton-persistence-refinement`: Newton-Schritt auf P'(ω) = 0 des kontinuierlichen
                      Periodogramms, erst NACH der Wahl des Bereichs (`rem:why-newton-comes-last`).
* `newton_gedaempft`  Gauß-Newton (Levenberg-Marquardt) für die gedämpfte Schwingung
                      x_n = μ + A e^{-γn} cos(ωn + φ), d. h. Lösung von x'' + 2γx' + ω₀²x = 0 mit ω₀² = ω² + γ².

Alles rein diagnostisch (Companion `thm:first-crypto-guided-persistence-scan-theorem`: die Kette ist eine
untergeordnete Schicht und ersetzt kein Zulässigkeitskriterium). Herleitungen und Grenzen: METHODEN.md.
"""
from __future__ import annotations

import cmath
import math
import random
from collections import Counter
from typing import Sequence

import krypto_scan as ks

Sym = object


# ---------------------------------------------------------------------------------------------------------------
# Kasiski als Schätzer
# ---------------------------------------------------------------------------------------------------------------


def kasiski_scores(stream: Sequence[Sym], lmax: int = 21, min_len: int = 3) -> dict:
    """Kennzahl je L: s(L) = L · (Anteil der Wiederholungsabstände, die durch L teilbar sind) − 1.

    Unter Zufall ist ein Abstand mit Wahrscheinlichkeit ≈ 1/L durch L teilbar, also E s(L) ≈ 0. Bei Periode P
    sind (fast) alle Abstände Vielfache von P: s(P) ≈ P − 1, Teiler d | P geben d − 1, Vielfache kP etwa P − 1."""
    dist = ks.kasiski_distances(stream, min_len=min_len)
    tot = sum(dist.values())
    out = {}
    for L in range(2, lmax + 1):
        if tot == 0:
            out[L] = 0.0
            continue
        div = sum(c for d, c in dist.items() if d % L == 0)
        out[L] = L * div / tot - 1.0
    return out


def kasiski_scan(stream: Sequence[Sym], lmax: int = 21, comb: float = 0.5, min_len: int = 3) -> dict:
    """Fundamentale Periode = kleinstes L im Kamm (s(L) > comb · max s), wie beim Friedman-Scan."""
    sc = kasiski_scores(stream, lmax=lmax, min_len=min_len)
    mx = max(sc.values()) if sc else 0.0
    peaks = [L for L, v in sc.items() if mx > 0 and v > comb * mx]
    return {"scores": sc, "max": mx, "peaks": peaks, "fundamental": min(peaks) if peaks else None}


def kasiski_stat(stream: Sequence[Sym], lmax: int = 21) -> float:
    return max(kasiski_scores(stream, lmax=lmax).values())


def friedman_stat(stream: Sequence[Sym], lmax: int = 21) -> float:
    lmax = max(2, min(lmax, len(stream) // 2))
    return max(ks.period_score(stream, L) for L in range(2, lmax + 1))


# ---------------------------------------------------------------------------------------------------------------
# Menü und Bombe/Sieb
# ---------------------------------------------------------------------------------------------------------------


def periodenmenue(stream: Sequence[Sym], lmax: int = 21, top: int = 4) -> dict:
    """Kandidaten aus drei Quellen. Kasiski und Friedman liefern ganzzahlige Perioden L; das Spektrum liefert
    Perioden N/k (auch nicht ganzzahlig, wie bei Schwingungen). Schlüssel: Periode, Wert: Quellen."""
    menu: dict = {}
    for L in kasiski_scan(stream, lmax=lmax)["peaks"]:
        menu.setdefault(L, set()).add("kasiski")
    for L in ks.friedman_scan(stream, lmax=lmax)["peaks"]:
        menu.setdefault(L, set()).add("friedman")
    lm = max(2, min(lmax, len(stream) // 2))
    T = teilerregel({L: ks.period_score(stream, L) for L in range(2, lm + 1)})
    if T:
        menu.setdefault(T, set()).add("friedman-teiler")
    n = len(stream)
    if n >= 8:
        pw = _spektrum(stream)
        m = (n - 1) // 2
        for k in sorted(range(1, m + 1), key=lambda j: -pw[j])[:top]:
            P = n / k
            if 2 < P <= lmax + 0.5:
                key = int(P) if abs(P - round(P)) < 1e-9 else round(P, 4)
                menu.setdefault(key, set()).add("spektrum")
    return {L: sorted(v) for L, v in sorted(menu.items())}


def _spektrum(stream):
    return ks.load_methods()["spektrum"].periodogram(stream)


def _ganz(P) -> bool:
    return isinstance(P, int)


def _template(stream: Sequence[Sym], L: int) -> list:
    return [Counter(stream[j::L]).most_common(1)[0][0] if stream[j::L] else None for j in range(L)]


def _coverage(stream: Sequence[Sym], tpl: Sequence[Sym], offset: int = 0) -> float:
    L = len(tpl)
    if not stream:
        return 0.0
    return sum(1 for i, s in enumerate(stream) if s == tpl[(i + offset) % L]) / len(stream)


def _fisher_anteil(stream, P) -> float:
    """Anteil des Bins k = round(N/P) am Periodogramm (k = 1..⌊(N−1)/2⌋)."""
    pw = _spektrum(stream)
    n = len(stream)
    m = (n - 1) // 2
    k = round(n / P)
    tot = sum(pw[1:m + 1])
    return pw[k] / tot if 1 <= k <= m and tot > 0 else 0.0


def _fisher_max(stream) -> float:
    pw = _spektrum(stream)
    m = (len(stream) - 1) // 2
    tot = sum(pw[1:m + 1])
    return max(pw[1:m + 1]) / tot if tot > 0 else 0.0


def markov_surrogat(stream: Sequence[Sym], rng: random.Random) -> list:
    """Ersatzstrom gleicher Länge aus der empirischen Übergangsmatrix erster Ordnung (Startsymbol wie im Original).
    Behält Häufigkeiten und kurze Korrelationen (rotes Rauschen), zerstört Perioden > 1."""
    trans: dict = {}
    for a, b in zip(stream, stream[1:]):
        trans.setdefault(a, []).append(b)
    allsyms = list(stream)
    out = [stream[0]]
    for _ in range(len(stream) - 1):
        nxt = trans.get(out[-1]) or allsyms
        out.append(rng.choice(nxt))
    return out


def nullschwellen(stream: Sequence[Sym], lmax: int, alpha: float, n_perm: int, seed: int, null: str = "perm") -> dict:
    """(1 − α)-Quantile unter dem Nullmodell (Look-elsewhere eingerechnet):
    friedman = max_{L ≤ lmax} Spalten-IC-Überschuss, spektrum = Fisher-g (max über alle Bins).
    null = "perm" (Permutationen: unabhängige Werte) oder "markov" (Ersatzströme aus der Übergangsmatrix erster
    Ordnung: nötig bei korrelierten Signalen, sonst meldet das Spektrum rotes Rauschen als Periode, siehe vergleich/)."""
    rng = random.Random(seed)
    s = list(stream)
    vf, vg = [], []
    for _ in range(n_perm):
        if null == "markov":
            s = markov_surrogat(stream, rng)
        else:
            rng.shuffle(s)
        vf.append(friedman_stat(s, lmax))
        vg.append(_fisher_max(s))
    i = min(n_perm - 1, int(math.ceil((1 - alpha) * (n_perm + 1))) - 1)
    return {"friedman": sorted(vf)[i], "spektrum": sorted(vg)[i]}


def vielfaches_test(stream: Sequence[Sym], d: int, L: int) -> tuple[float, int, float]:
    """Trägt Periode L (Vielfaches von d) mehr als d? Je Restklasse r mod d eine Kontingenztafel
    (Unterspalten r, r+d, …, r+L−d) × Symbol; χ² summiert über r, Freiheitsgrade Σ (Zeilen−1)(Spalten−1).
    Unter „nur Periode d“ sind die Unterspalten gleich verteilt (p groß) -> L ist redundant (Bombe, Minimalität)."""
    chi = 0.0
    dof = 0
    for r in range(d):
        rows = [Counter(stream[r + j * d::L]) for j in range(L // d)]
        rows = [c for c in rows if sum(c.values()) > 0]
        col = Counter()
        for c in rows:
            col.update(c)
        tot = sum(col.values())
        syms = [a for a in col if col[a] > 0]
        for c in rows:
            rs = sum(c.values())
            for a in syms:
                e = rs * col[a] / tot
                chi += (c.get(a, 0) - e) ** 2 / e
        dof += max(0, (len(rows) - 1) * (len(syms) - 1))
    return chi, dof, ks.chi2_sf(chi, dof) if dof > 0 else 1.0


def teilerregel(scores: dict, anteil: float = 0.9):
    """L* = argmax, dann kleinster Teiler d ≥ 2 von L* mit Kennzahl(d) ≥ anteil · Kennzahl(L*).
    Vergleich vom 05.12.2026 (vergleich/): macht Friedman in allen Zellen mindestens so gut wie Kasiski."""
    if not scores:
        return None
    Ls = max(scores, key=lambda L: (scores[L], -L))
    if scores[Ls] <= 0:
        return None
    for d in range(2, Ls + 1):
        if Ls % d == 0 and d in scores and scores[d] >= anteil * scores[Ls]:
            return d
    return Ls


def _halbtest_spektral(stream, P, h) -> float:
    """Verhältnis P(ω)/E_Null P(ω) auf der zweiten Hälfte; unter Zufall etwa Exp(1)-verteilt."""
    sec = list(stream[h:])
    n2 = len(sec)
    cnt = Counter(sec)
    e = n2 * (1 - sum((c / n2) ** 2 for c in cnt.values()))
    return leistung(sec, 2 * math.pi / P)[0] / e if e > 0 else 0.0


def bombe_sieb(stream: Sequence[Sym], menu: dict | None = None, lmax: int = 21, alpha: float = 0.01,
               n_perm: int = 199, seed: int = 0, z_halb: float = 3.0, null: str = "perm") -> dict:
    """`def:bombe-sieve-persistence-elimination` auf einem Periodenmenü.

    (1) Sieb: ganzzahliges L bleibt, wenn sein Spalten-IC-Überschuss die globale Friedman-Nullschwelle erreicht;
        eine Spektral-Periode N/k bleibt, wenn der Anteil ihres Bins die globale Fisher-g-Nullschwelle erreicht.
        Beide Schwellen sind (1 − α)-Quantile der Maxima unter Permutationen (Look-elsewhere eingerechnet).
    (2) Bombe (Widerspruch):
        (a) Minimalität: L fällt, wenn ein überlebender echter Teiler d | L es erklärt (χ²-Test der Unterspalten,
            `vielfaches_test`, p > α);
            eine Spektral-Periode fällt als Oberschwingung, wenn eine überlebende längere Periode P sie als P/j
            (j = 2..4, auf ein Bin genau) enthält: jede Struktur der Periode P trägt ihre Oberschwingungen schon,
            und Symbolisieren erzeugt sie zusätzlich (METHODEN.md, Quantisierung).
        (b) Persistenz: das Muster der ersten Hälfte (Mehrheit je Spalte) muss in der zweiten Hälfte mit
            z ≥ z_halb über der Häufigkeitserwartung decken; für Spektral-Perioden muss die Leistung bei ω auf der
            zweiten Hälfte das −ln α-fache der Nullerwartung erreichen.
    (3) Verschachtelt: je überlebender ganzzahliger Periode die Phasen, deren Spalten-IC über dem globalen IC liegt."""
    menu = periodenmenue(stream, lmax=lmax) if menu is None else menu
    thr = nullschwellen(stream, lmax, alpha, n_perm, seed, null=null)
    log, alive = [], []
    for P in sorted(menu, key=float):
        if _ganz(P):
            v = ks.period_score(stream, P)
            ok, txt = v + 1e-12 >= thr["friedman"], f"Spalten-IC-Überschuss {v:.4f} vs Nullschwelle {thr['friedman']:.4f}"
        else:
            v = _fisher_anteil(stream, P)
            ok, txt = v + 1e-12 >= thr["spektrum"], f"Fisher-Anteil {v:.4f} vs Nullschwelle {thr['spektrum']:.4f}"
        (alive.append(P) if ok else log.append({"L": P, "quellen": menu[P], "status": "Sieb", "grund": txt}))
    n = len(stream)
    h = n // 2
    first, second = list(stream[:h]), list(stream[h:])
    freq2 = Counter(second)
    keep: list = []
    # längere Perioden zuerst für die Oberton-Prüfung, ganzzahlige Teiler-Prüfung braucht kürzere zuerst
    for P in sorted(alive, key=float):
        reason = None
        if _ganz(P):
            for d in [q for q in keep if _ganz(q)]:
                if P % d == 0:
                    chi, dof, pv = vielfaches_test(stream, d, P)
                    if pv > alpha:
                        reason = (f"Vielfaches von {d}: Unterspalten unterscheiden sich nicht "
                                  f"(χ²={chi:.1f}, dof {dof}, p={pv:.3g} > α)")
                        break
            if reason is None:
                tpl1 = _template(first, P)
                cov = _coverage(second, tpl1, offset=h)
                p0 = sum(freq2[t] for t in tpl1) / (P * len(second)) if second else 0.0
                sd = math.sqrt(max(p0 * (1 - p0), 1e-12) / max(1, len(second)))
                z = (cov - p0) / sd
                if z < z_halb:
                    reason = f"Muster der 1. Hälfte trägt in der 2. Hälfte nicht (Deckung {cov:.3f}, erwartet {p0:.3f}, z={z:.2f})"
        else:
            r = _halbtest_spektral(stream, P, h)
            if r < -math.log(alpha):
                reason = f"Leistung bei ω=2π/{P} in der 2. Hälfte nur {r:.2f}-fach der Nullerwartung (< {-math.log(alpha):.2f})"
        if reason:
            log.append({"L": P, "quellen": menu[P], "status": "Bombe", "grund": reason})
        else:
            keep.append(P)
    # Oberschwingungen (gilt für Spektral-Kandidaten, nach Leistung)
    final = []
    for P in keep:
        reason = None
        if not _ganz(P):
            kP = n / P
            for Q in keep:
                if float(Q) > float(P):
                    for j in (2, 3, 4):
                        if abs(kP - j * n / float(Q)) <= 1.0:
                            reason = f"Oberschwingung {j}. Ordnung von Periode {Q}"
                            break
                if reason:
                    break
        if reason:
            log.append({"L": P, "quellen": menu[P], "status": "Bombe", "grund": reason})
        else:
            final.append(P)
    ico = ks.ic(stream)
    nested = {}
    for P in final:
        if _ganz(P):
            cols = [ks.ic(stream[j::P]) for j in range(P)]
            nested[P] = {"muster": [str(t) for t in _template(stream, P)],
                         "phasen_mit_struktur": [j for j, v in enumerate(cols) if v > ico], "spalten_ic": cols}
        log.append({"L": P, "quellen": menu[P], "status": "überlebt", "grund": "Sieb und Bombe bestanden"})
    return {"nullschwellen": thr, "null": null, "alpha": alpha, "n_perm": n_perm, "seed": seed, "ueberlebende": final,
            "protokoll": sorted(log, key=lambda r: float(r["L"])), "verschachtelt": nested}


def _projektion(stream, P) -> list[list[float]]:
    """Projektion der zentrierten Indikator-Kanäle: ganzzahliges L -> Spaltenmittel (periodischer Anteil),
    Spektral-Periode -> Sinus-Anpassung bei ω = 2π/P."""
    out = []
    for x in _kanaele(stream):
        n = len(x)
        if _ganz(P):
            mean = [sum(x[j::P]) / len(x[j::P]) for j in range(P)]
            out.append([mean[t % P] for t in range(n)])
        else:
            w = 2 * math.pi / P
            f = _sinus_fit(x, w)
            out.append([f["mu"] + f["amplitude"] * math.cos(w * t + f["phase"]) for t in range(n)])
    return out


def menue_auslese(stream: Sequence[Sym], perioden: Sequence) -> dict:
    """`def:spectral-menu-readout`: Menü-Operator A_ij = ⟨r_i, r_j⟩ / ⟨x, x⟩ (Gram-Matrix der Projektionen r_i der
    zentrierten Indikator-Kanäle auf die Kandidaten, summiert über Kanäle). A ist symmetrisch und positiv
    semidefinit; A_ii = erklärter Varianzanteil. Rangfolge = Beträge der obersten Eigenrichtung."""
    per = list(perioden)
    if not per:
        return {"rangfolge": [], "eigenwert": None}
    proj = [_projektion(stream, P) for P in per]
    tot = sum(v * v for ch in _kanaele(stream) for v in ch) or 1.0
    A = [[sum(a * b for ci, cj in zip(proj[i], proj[j]) for a, b in zip(ci, cj)) / tot for j in range(len(per))]
         for i in range(len(per))]
    try:
        import numpy as np
        w, v = np.linalg.eigh(np.array(A))
        vec = [abs(float(x)) for x in v[:, -1]]
        lam = float(w[-1])
    except ImportError:  # Potenzmethode
        vec, lam = [1.0] * len(per), 0.0
        for _ in range(200):
            y = [sum(A[i][j] * vec[j] for j in range(len(per))) for i in range(len(per))]
            lam = math.sqrt(sum(t * t for t in y))
            vec = [t / lam for t in y]
    order = sorted(range(len(per)), key=lambda i: (-round(vec[i], 9), float(per[i])))
    return {"rangfolge": [{"L": per[i], "gewicht": vec[i], "erklaert": A[i][i]} for i in order], "eigenwert": lam,
            "operator": A}


# ---------------------------------------------------------------------------------------------------------------
# Newton-Nachschärfung
# ---------------------------------------------------------------------------------------------------------------


def _kanaele(data) -> list[list[float]]:
    """Reelle Folge -> ein Kanal (Mittelwert abgezogen); Symbolstrom -> Indikator je Symbol (zentriert)."""
    if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in data):
        mu = sum(data) / len(data)
        return [[float(x) - mu for x in data]]
    out = []
    for a in sorted(set(data), key=str):
        ind = [1.0 if s == a else 0.0 for s in data]
        mu = sum(ind) / len(ind)
        out.append([x - mu for x in ind])
    return out


def leistung(data, omega: float) -> tuple[float, float, float]:
    """P(ω) = Σ_Kanäle |X(ω)|², X(ω) = Σ_n x_n e^{−iωn}, mit P' und P'' (analytisch)."""
    P = dP = d2P = 0.0
    for x in _kanaele(data):
        X = X1 = X2 = 0j
        for n, v in enumerate(x):
            e = cmath.exp(-1j * omega * n)
            X += v * e
            X1 += -1j * n * v * e
            X2 += -(n * n) * v * e
        P += abs(X) ** 2
        dP += 2 * (X.conjugate() * X1).real
        d2P += 2 * (abs(X1) ** 2 + (X.conjugate() * X2).real)
    return P, dP, d2P


def _sinus_fit(x: Sequence[float], omega: float) -> dict:
    """Kleinste Quadrate x ≈ μ + a cos ωn + b sin ωn."""
    n = len(x)
    rows = [(1.0, math.cos(omega * t), math.sin(omega * t)) for t in range(n)]
    M = [[sum(r[i] * r[j] for r in rows) for j in range(3)] for i in range(3)]
    y = [sum(r[i] * v for r, v in zip(rows, x)) for i in range(3)]
    c = _solve(M, y)
    res = [v - (c[0] + c[1] * r[1] + c[2] * r[2]) for r, v in zip(rows, x)]
    mu = sum(x) / n
    sst = sum((v - mu) ** 2 for v in x)
    sse = sum(e * e for e in res)
    return {"mu": c[0], "amplitude": math.hypot(c[1], c[2]), "phase": math.atan2(-c[2], c[1]),
            "r2": 1 - sse / sst if sst > 0 else 0.0, "rest_varianz": sse / max(1, n - 4)}


def _solve(M, y):
    n = len(y)
    A = [row[:] + [y[i]] for i, row in enumerate(M)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        if abs(A[c][c]) < 1e-300:
            raise ZeroDivisionError("singuläres System")
        for r in range(n):
            if r != c:
                f = A[r][c] / A[c][c]
                for k in range(c, n + 1):
                    A[r][k] -= f * A[c][k]
    return [A[i][n] / A[i][i] for i in range(n)]


def newton_frequenz(data, periode0: float, max_iter: int = 50, tol: float = 1e-12) -> dict:
    """Gedämpfter Newton auf P'(ω) = 0 ab ω₀ = 2π/periode0: Schritt −P'/P'' wenn P'' < 0 (Maximum), sonst ein
    Viertel-Bin bergauf; Schritt halbieren, bis P steigt und ω im Fenster |ω − ω₀| ≤ 2π/N bleibt (ein Bin um den
    Start). Newton schärft nur den schon gewählten Bereich (`rem:why-newton-comes-last`), er wählt keinen neuen."""
    N = len(data)
    w0 = 2 * math.pi / periode0
    win = 2 * math.pi / N
    w = w0
    hist = []
    conv = False
    P, dP, d2P = leistung(data, w)
    for it in range(max_iter):
        step = -dP / d2P if d2P < 0 else math.copysign(math.pi / (2 * N), dP) if dP else 0.0
        lam = 1.0
        moved = False
        while lam > 1e-9:
            wn = w + lam * step
            if abs(wn - w0) <= win:
                Pn, dPn, d2Pn = leistung(data, wn)
                if Pn >= P - 1e-12 * max(1.0, P):
                    moved = True
                    break
            lam /= 2
        if not moved:
            conv = abs(dP) <= 1e-8 * max(1.0, P) * N
            break
        w, P, dP, d2P = wn, Pn, dPn, d2Pn
        hist.append({"iter": it + 1, "omega": w, "P": P, "dP": dP})
        if abs(lam * step) < tol:
            conv = True
            break
    if abs(w - w0) >= win * (1 - 1e-9):
        hist.append({"abbruch": "Fensterrand erreicht: Maximum liegt nicht im gewählten Bereich"})
        conv = False
    out = {"N": N, "periode_start": periode0, "omega": w, "periode": 2 * math.pi / w, "konvergiert": conv,
           "iterationen": len(hist), "verlauf": hist, "P": P, "P2": d2P}
    if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in data):
        fit = _sinus_fit(list(map(float, data)), w)
        out.update(fit)
        # Cramér-Rao-Näherung für eine Sinusschwingung in weißem Gauß-Rauschen: Var ω̂ = 24 σ² / (A² N (N² − 1))
        if fit["amplitude"] > 0:
            sw = math.sqrt(24 * fit["rest_varianz"] / (fit["amplitude"] ** 2 * N * (N * N - 1)))
            out["omega_fehler_naeherung"] = sw
            out["periode_fehler_naeherung"] = 2 * math.pi * sw / w ** 2
    return out


def newton_gedaempft(values: Sequence[float], omega0: float, gamma0: float = 0.0, max_iter: int = 200,
                     tol: float = 1e-12) -> dict:
    """Gauß-Newton mit Levenberg-Marquardt-Dämpfung für x_n = μ + A e^{−γn} cos(ωn + φ).

    Das ist die abgetastete Lösung der Schwingungsgleichung x'' + 2γx' + ω₀²x = 0 (Schrittweite 1):
    ω = gedämpfte Kreisfrequenz, ω₀ = √(ω² + γ²), Güte Q = ω₀/(2γ). Startwerte aus `newton_frequenz`."""
    x = list(map(float, values))
    n = len(x)
    f0 = _sinus_fit(x, omega0)
    th = [f0["mu"], max(f0["amplitude"], 1e-9), gamma0, omega0, f0["phase"]]

    def model(t):
        mu, A, g, w, ph = t
        return [mu + A * math.exp(-g * k) * math.cos(w * k + ph) for k in range(n)]

    def jac(t):
        mu, A, g, w, ph = t
        J = []
        for k in range(n):
            e = math.exp(-g * k)
            c, s = math.cos(w * k + ph), math.sin(w * k + ph)
            J.append([1.0, e * c, -k * A * e * c, -k * A * e * s, -A * e * s])
        return J

    def sse(t):
        return sum((a - b) ** 2 for a, b in zip(x, model(t)))

    lam = 1e-3
    cur = sse(th)
    conv = False
    it = 0
    for it in range(1, max_iter + 1):
        J = jac(th)
        r = [a - b for a, b in zip(x, model(th))]
        JTJ = [[sum(J[k][i] * J[k][j] for k in range(n)) for j in range(5)] for i in range(5)]
        JTr = [sum(J[k][i] * r[k] for k in range(n)) for i in range(5)]
        while True:
            M = [[JTJ[i][j] * (1 + lam if i == j else 1) for j in range(5)] for i in range(5)]
            try:
                d = _solve(M, JTr)
            except ZeroDivisionError:
                lam *= 10
                continue
            cand = [a + b for a, b in zip(th, d)]
            new = sse(cand)
            if new <= cur:
                lam = max(lam / 10, 1e-12)
                break
            lam *= 10
            if lam > 1e12:
                break
        if lam > 1e12:
            break
        step = max(abs(v) for v in d)
        th, cur = cand, new
        if step < tol:
            conv = True
            break
    mu, A, g, w, ph = th
    if A < 0:
        A, ph = -A, ph + math.pi
    w = abs(w)
    w0 = math.sqrt(w * w + g * g)
    mean = sum(x) / n
    sst = sum((v - mean) ** 2 for v in x)
    return {"mu": mu, "amplitude": A, "gamma": g, "omega": w, "periode": 2 * math.pi / w if w else None,
            "omega0": w0, "guete_Q": w0 / (2 * g) if g > 0 else math.inf, "phase": math.atan2(math.sin(ph), math.cos(ph)),
            "r2": 1 - cur / sst if sst > 0 else 0.0, "konvergiert": conv, "iterationen": it}


# ---------------------------------------------------------------------------------------------------------------
# Gesamte Kette
# ---------------------------------------------------------------------------------------------------------------


def pipeline(stream: Sequence[Sym], werte: Sequence[float] | None = None, lmax: int = 21, window: int = 1,
             alpha: float = 0.01, n_perm: int = 199, seed: int = 0, gedaempft: bool = False, null: str = "perm") -> dict:
    """Kasiski -> Hash -> Markov -> Bombe/Sieb -> Menü-Auslese -> Newton (auf `werte`, falls gegeben, sonst auf
    den Symbol-Indikatoren). Newton läuft nur, wenn Bombe/Sieb eine Periode übrig lässt."""
    out: dict = {"N": len(stream), "lmax": lmax, "alpha": alpha, "n_perm": n_perm, "seed": seed}
    out["kasiski"] = {k: v for k, v in kasiski_scan(stream, lmax=lmax).items() if k != "scores"}
    out["hash"] = {"fenster": window, "verschiedene_fenster": len({ks.window_hash(w) for w in ks.hashed_windows(stream, max(1, window))})}
    mk = ks.markov_surface(stream, m=window)
    _, mp = ks.permutation_pvalue(stream, lambda s: ks.markov_surface(s, m=window)["information_gain_bits"],
                                  n_perm=n_perm, seed=seed + 1)
    out["markov"] = {"informationsgewinn_bits": mk["information_gain_bits"], "perm_p": mp}
    menu = periodenmenue(stream, lmax=lmax)
    out["menue"] = menu
    bs = bombe_sieb(stream, menu, lmax=lmax, alpha=alpha, n_perm=n_perm, seed=seed + 2, null=null)
    out["bombe_sieb"] = bs
    ra = menue_auslese(stream, bs["ueberlebende"])
    out["auslese"] = {k: v for k, v in ra.items() if k != "operator"}
    if ra["rangfolge"]:
        L = ra["rangfolge"][0]["L"]
        src = werte if werte is not None else stream
        # Startwert: bestes Spektrum-Bin neben N/L (auf ein Bin genau), Newton schärft innerhalb dieses Bins
        N = len(src)
        k0 = max(1, round(N / float(L)))
        cand = [kk for kk in (k0 - 1, k0, k0 + 1) if 1 <= kk <= (N - 1) // 2]
        kbest = max(cand, key=lambda kk: leistung(src, 2 * math.pi * kk / N)[0])
        nf = newton_frequenz(src, N / kbest)
        nf.pop("verlauf", None)
        out["newton"] = nf
        if gedaempft and werte is not None:
            out["newton_gedaempft"] = newton_gedaempft(werte, nf["omega"])
    out["lesart"] = lesart(out)
    return out


def lesart(out: dict) -> str:
    bs = out["bombe_sieb"]
    if not bs["ueberlebende"]:
        return ("Keine Periode übersteht Sieb und Bombe (Nullschwelle α=%.3g, Look-elsewhere über L≤%d); Newton nicht angewandt. "
                "Rein diagnostisch." % (out["alpha"], out["lmax"]))
    L = out["auslese"]["rangfolge"][0]["L"]
    s = f"Bereich gewählt: Periode {L} (überlebt Sieb und Bombe; Menü {sorted(out['menue'])}, überlebend {bs['ueberlebende']})"
    if "newton" in out:
        nf = out["newton"]
        s += f"; Newton schärft auf Periode {nf['periode']:.6g}"
        if "periode_fehler_naeherung" in nf:
            s += f" ± {nf['periode_fehler_naeherung']:.2g} (Cramér-Rao-Näherung)"
    if "newton_gedaempft" in out:
        g = out["newton_gedaempft"]
        s += f"; gedämpft: γ={g['gamma']:.4g}, ω₀={g['omega0']:.6g}, Q={g['guete_Q']:.4g}"
    return s + ". Rein diagnostisch: bestimmt höchstens die Reihenfolge der nächsten Prüfung."


def print_pipeline(out: dict) -> None:
    k = out["kasiski"]
    print(f"N={out['N']}  lmax={out['lmax']}  α={out['alpha']}  Permutationen={out['n_perm']}  Seed={out['seed']}")
    print(f"1 KASISKI   Kamm={k['peaks']} fundamental={k['fundamental']} max s(L)={k['max']:.3f}")
    print(f"2 HASH      Fenster={out['hash']['fenster']} verschiedene={out['hash']['verschiedene_fenster']}")
    print(f"3 MARKOV    Gewinn={out['markov']['informationsgewinn_bits']:.4f} Bit  Perm-p={out['markov']['perm_p']:.4g}")
    print(f"  MENÜ      {out['menue']}")
    bs = out["bombe_sieb"]
    print(f"4 BOMBE/SIEB Nullmodell={bs['null']}  Nullschwellen Friedman={bs['nullschwellen']['friedman']:.5f} Spektrum={bs['nullschwellen']['spektrum']:.5f}")
    for r in bs["protokoll"]:
        print(f"    L={r['L']!s:>7} {r['status']:9s} {r['grund']}  [{', '.join(r['quellen'])}]")
    for L, v in bs["verschachtelt"].items():
        print(f"    L={L}: Muster={v['muster']} Phasen mit Struktur={v['phasen_mit_struktur']}")
    print("5 AUSLESE  " + ", ".join(f"L={r['L']} (Gewicht {r['gewicht']:.3f}, erklärt {r['erklaert']:.3f})"
                                   for r in out["auslese"]["rangfolge"]))
    if "newton" in out:
        nf = out["newton"]
        line = (f"6 NEWTON    Start {nf['periode_start']:.5g} -> Periode {nf['periode']:.8g} (ω={nf['omega']:.8g}), "
                f"{nf['iterationen']} Schritte, konvergiert={nf['konvergiert']}")
        if "amplitude" in nf:
            line += f", Amplitude={nf['amplitude']:.4g}, R²={nf['r2']:.4f}"
        print(line)
    if "newton_gedaempft" in out:
        g = out["newton_gedaempft"]
        print(f"  GEDÄMPFT  γ={g['gamma']:.6g} ω={g['omega']:.8g} ω₀={g['omega0']:.8g} Q={g['guete_Q']:.5g} R²={g['r2']:.4f}")
    print("LESART    ", out["lesart"])
