#!/usr/bin/env python3
"""Vergleich Friedman / Kasiski / Spektrum für die Periodensuche (Aufbau fest in Vorab_Friedman_gegen_Kasiski.md).

Aufruf aus dem Repo:  python3 tools/krypto/vergleich/friedman_kasiski.py [--schnell] [--json out.json]
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import krypto_scan as ks  # noqa: E402
import persistenz as pz  # noqa: E402

LMAX = 21
ALPHA = 0.01


def spektrum_stat(stream):
    return pz._fisher_max(stream)


def spektrum_periode(stream):
    pw = pz._spektrum(stream)
    n = len(stream)
    m = (n - 1) // 2
    k = max(range(1, m + 1), key=lambda j: pw[j])
    return n / k


def auswerten(stream):
    kas = pz.kasiski_scan(stream, lmax=LMAX)
    fr = ks.friedman_scan(stream, lmax=LMAX)
    return {"K": (kas["max"], kas["fundamental"]),
            "F": (pz.friedman_stat(stream, LMAX), fr["fundamental"]),
            "S": (spektrum_stat(stream), spektrum_periode(stream))}


def quantil(vals, q):
    v = sorted(vals)
    return v[min(len(v) - 1, int(math.ceil(q * (len(v) + 1))) - 1)]


# ---------------------------------------------------------------------------------------------------------------
# Ströme
# ---------------------------------------------------------------------------------------------------------------


def strom_A(N, c, P, q, rng):
    alph = [str(i) for i in range(c)]
    muster = [rng.choice(alph) for _ in range(P)]
    while len(set(muster)) == 1:
        muster = [rng.choice(alph) for _ in range(P)]
    return [rng.choice(alph) if rng.random() < q else muster[i % P] for i in range(N)]


def werte_B(N, P, sigma, gamma, rng):
    ph = rng.uniform(0, 2 * math.pi)
    return [math.exp(-gamma * n) * math.cos(2 * math.pi * n / P + ph) + sigma * rng.gauss(0, 1) for n in range(N)]


def strom_C(N, rng, c=4, stay=0.6):
    alph = [str(i) for i in range(c)]
    s = [rng.choice(alph)]
    for _ in range(N - 1):
        s.append(s[-1] if rng.random() < stay else rng.choice([a for a in alph if a != s[-1]]))
    return s


# ---------------------------------------------------------------------------------------------------------------
# Arbeitspakete
# ---------------------------------------------------------------------------------------------------------------


def job_null(args):
    kind, N, c, i = args
    rng = random.Random(f"null-{kind}-{N}-{c}-{i}-1")
    if kind == "A":
        s = [str(rng.randrange(c)) for _ in range(N)]
    else:  # B: Gauß-Rauschen, symbolisiert
        s = ks.symbolize([rng.gauss(0, 1) for _ in range(N)], "bin", 4)
    r = auswerten(s)
    return {k: v[0] for k, v in r.items()}


def job_A(args):
    N, c, P, q, i = args
    rng = random.Random(f"A-{N}-{c}-{P}-{q}-{i}-2")
    return auswerten(strom_A(N, c, P, q, rng))


def job_B(args):
    N, P, sigma, gamma, i = args
    rng = random.Random(f"B-{N}-{P}-{sigma}-{gamma}-{i}-3")
    x = werte_B(N, P, sigma, gamma, rng)
    s = ks.symbolize(x, "bin", 4)
    r = auswerten(s)
    # Newton auf den Zahlen ab dem besten Spektrum-Bin der Zahlen (Bereich gewählt), Fehler vorher/nachher
    sp = ks.load_methods()["spektrum"]
    pw = sp.periodogram_numeric(x)
    m = (N - 1) // 2
    k = max(range(1, m + 1), key=lambda j: pw[j])
    nf = pz.newton_frequenz(x, N / k)
    r["newton"] = (N / k, nf["periode"])
    return r


def job_C(args):
    N, i = args
    rng = random.Random(f"C-{N}-{i}-4")
    r = auswerten(strom_C(N, rng))
    return {k: v[0] for k, v in r.items()}


def richtig_A(est, P):
    return est is not None and abs(est - P) < 1e-9 if isinstance(est, int) else est is not None and abs(est - P) <= 0.5


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--schnell", action="store_true", help="Probelauf mit wenigen Läufen (zählt nicht)")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    n_null, n_run, n_c = (100, 20, 50) if a.schnell else (1000, 200, 500)
    pool = Pool()
    print(f"Friedman gegen Kasiski (Vorab 05.12.2026)  α={ALPHA}  lmax={LMAX}  Null={n_null}  Läufe/Zelle={n_run}")

    # Schwellen
    thr = {}
    for kind, Ns, cs in (("A", (120, 400), (2, 4, 8)), ("B", (120, 400), (4,))):
        for N in Ns:
            for c in cs:
                res = pool.map(job_null, [(kind, N, c, i) for i in range(n_null)], chunksize=10)
                thr[(kind, N, c)] = {k: quantil([r[k] for r in res], 1 - ALPHA) for k in "KFS"}
                print(f"Schwelle {kind} N={N} c={c}: " + "  ".join(f"{k}={v:.5f}" for k, v in thr[(kind, N, c)].items()))

    zellen = []
    print("\nA  Symbolströme mit Ersetzungsrauschen: Anteil richtig (Nachweis und Periode getroffen) [Nachweis]")
    print(f"{'N':>4} {'c':>2} {'P':>3} {'q':>4} | {'Kasiski':>13} {'Friedman':>13} {'Spektrum':>13}")
    for N in (120, 400):
        for c in (2, 4, 8):
            for P in (5, 7, 12):
                for q in (0.2, 0.5, 0.7):
                    res = pool.map(job_A, [(N, c, P, q, i) for i in range(n_run)], chunksize=10)
                    t = thr[("A", N, c)]
                    row = {}
                    for k in "KFS":
                        det = [r[k][0] > t[k] for r in res]
                        ok = [d and richtig_A(r[k][1], P) for d, r in zip(det, res)]
                        row[k] = (sum(ok) / n_run, sum(det) / n_run)
                    zellen.append({"teil": "A", "N": N, "c": c, "P": P, "q": q, **{k: row[k] for k in "KFS"}})
                    print(f"{N:4d} {c:2d} {P:3d} {q:4.1f} | " + " ".join(f"{row[k][0]:6.3f} [{row[k][1]:.2f}]" for k in "KFS"))

    print("\nB  Schwingungen, 4 Quantilklassen: Anteil richtig [Nachweis]; Newton: mittlerer |P̂−P| vorher → nachher")
    print(f"{'N':>4} {'P':>5} {'σ':>4} {'γ':>6} | {'Kasiski':>13} {'Friedman':>13} {'Spektrum':>13} | Newton")
    for N in (120, 400):
        for P in (7, 7.3, 12.5):
            for sigma in (0.5, 1.0, 2.0):
                for gamma in (0.0, 0.005):
                    res = pool.map(job_B, [(N, P, sigma, gamma, i) for i in range(n_run)], chunksize=10)
                    t = thr[("B", N, 4)]
                    row = {}
                    for k in "KFS":
                        det = [r[k][0] > t[k] for r in res]
                        ok = [d and r[k][1] is not None and abs(r[k][1] - P) <= 0.5 for d, r in zip(det, res)]
                        row[k] = (sum(ok) / n_run, sum(det) / n_run)
                    e0 = sum(abs(r["newton"][0] - P) for r in res) / n_run
                    e1 = sum(abs(r["newton"][1] - P) for r in res) / n_run
                    zellen.append({"teil": "B", "N": N, "P": P, "sigma": sigma, "gamma": gamma,
                                   **{k: row[k] for k in "KFS"}, "newton": (e0, e1)})
                    print(f"{N:4d} {P:5.1f} {sigma:4.1f} {gamma:6.3f} | " + " ".join(f"{row[k][0]:6.3f} [{row[k][1]:.2f}]" for k in "KFS")
                          + f" | {e0:.4f} → {e1:.4f}")

    print("\nC  Markov-Kette ohne Periode (c=4, Verweilen 0,6): Fehlalarmrate bei Schwelle aus Gleichverteilung")
    fa = {}
    for N in (120, 400):
        res = pool.map(job_C, [(N, i) for i in range(n_c)], chunksize=10)
        t = thr[("A", N, 4)]
        fa[N] = {k: sum(r[k] > t[k] for r in res) / n_c for k in "KFS"}
        print(f"N={N}: " + "  ".join(f"{k}={v:.3f}" for k, v in fa[N].items()))

    # Entscheidung nach Vorab-Kriterium
    zaehl = [z for z in zellen if not ((z["K"][0] >= 0.95 and z["F"][0] >= 0.95) or (z["K"][0] <= 0.05 and z["F"][0] <= 0.05))]
    f_besser = sum(1 for z in zaehl if z["F"][0] - z["K"][0] >= 0.05)
    k_besser = sum(1 for z in zaehl if z["K"][0] - z["F"][0] >= 0.05)
    f_schlechter_max = max([z["K"][0] - z["F"][0] for z in zaehl] or [0])
    k_schlechter_max = max([z["F"][0] - z["K"][0] for z in zaehl] or [0])
    if zaehl and f_besser >= 2 / 3 * len(zaehl) and f_schlechter_max <= 0.05:
        urteil = "Friedman besser"
    elif zaehl and k_besser >= 2 / 3 * len(zaehl) and k_schlechter_max <= 0.05:
        urteil = "Kasiski besser"
    else:
        urteil = "gleichwertig/gemischt"
    s_vs_f = sum(1 for z in zellen if z["S"][0] - z["F"][0] >= 0.05), sum(1 for z in zellen if z["F"][0] - z["S"][0] >= 0.05)
    print(f"\nENTSCHEIDUNG  gezählte Zellen {len(zaehl)} von {len(zellen)}; Friedman ≥5 pp besser in {f_besser}, "
          f"Kasiski ≥5 pp besser in {k_besser}; größter Rückstand Friedman {f_schlechter_max:.3f}, Kasiski {k_schlechter_max:.3f}")
    print(f"URTEIL        {urteil}" + ("  (Probelauf, zählt nicht)" if a.schnell else ""))
    print(f"ZUSATZ        Spektrum ≥5 pp besser als Friedman in {s_vs_f[0]} Zellen, schlechter in {s_vs_f[1]}")
    print(f"MITTEL        richtig A: K={sum(z['K'][0] for z in zellen if z['teil']=='A')/54:.3f} "
          f"F={sum(z['F'][0] for z in zellen if z['teil']=='A')/54:.3f} S={sum(z['S'][0] for z in zellen if z['teil']=='A')/54:.3f};  "
          f"B: K={sum(z['K'][0] for z in zellen if z['teil']=='B')/36:.3f} F={sum(z['F'][0] for z in zellen if z['teil']=='B')/36:.3f} "
          f"S={sum(z['S'][0] for z in zellen if z['teil']=='B')/36:.3f}")
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump({"schwellen": {"/".join(map(str, k)): v for k, v in thr.items()}, "zellen": zellen,
                       "fehlalarm_C": fa, "urteil": urteil}, fh, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
