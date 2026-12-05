#!/usr/bin/env python3
"""NACHTRÄGLICH (nach dem Hauptlauf, zählt nicht fürs Vorab-Urteil): drei Fragen, die der Hauptlauf aufgeworfen hat.

1. Teilerregel: Schätzer L̂ = kleinster Teiler d ≥ 2 von L* = argmax mit Überschuss(d) ≥ 0,9 · Überschuss(L*),
   für Kasiski und Friedman gleich angewandt, auf alle Zellen von Teil A.
2. Rotes Rauschen: Fehlalarm in Teil C, wenn die Schwelle aus Markov-Ersatzströmen statt aus Gleichverteilung kommt,
   und verbliebene Nachweisstärke bei Schwingungen (Teil B) unter diesem Nullmodell.
3. Ganze Kette (`persistenz.pipeline`): Anteil richtig gewählter Perioden in zwei schweren Zellen von Teil A.
"""
import math
import os
import random
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import krypto_scan as ks  # noqa: E402
import persistenz as pz  # noqa: E402
import friedman_kasiski as fk  # noqa: E402

LMAX = 21


def teilerregel(scores: dict) -> int:
    Ls = max(scores, key=lambda L: (scores[L], -L))
    for d in range(2, Ls + 1):
        if Ls % d == 0 and scores[d] >= 0.9 * scores[Ls]:
            return d
    return Ls


def job_A(args):
    N, c, P, q, i = args
    rng = random.Random(f"A-{N}-{c}-{P}-{q}-{i}-2")  # dieselben Ströme wie im Hauptlauf
    s = fk.strom_A(N, c, P, q, rng)
    kas = pz.kasiski_scores(s, lmax=LMAX)
    fri = {L: ks.period_score(s, L) for L in range(2, LMAX + 1)}
    return (max(kas.values()), teilerregel(kas)), (max(fri.values()), teilerregel(fri))


def job_C_markov(args):
    N, i, n_sur = args
    rng = random.Random(f"C-{N}-{i}-4")
    s = fk.strom_C(N, rng)
    r2 = random.Random(f"sur-{N}-{i}")
    obs_f, obs_s = pz.friedman_stat(s, LMAX), pz._fisher_max(s)
    ge_f = ge_s = 0
    for _ in range(n_sur):
        t = pz.markov_surrogat(s, r2)
        ge_f += pz.friedman_stat(t, LMAX) >= obs_f
        ge_s += pz._fisher_max(t) >= obs_s
    return (1 + ge_f) / (1 + n_sur), (1 + ge_s) / (1 + n_sur)


def job_B_markov(args):
    N, P, sigma, i, n_sur = args
    rng = random.Random(f"B-{N}-{P}-{sigma}-0.0-{i}-3")
    s = ks.symbolize(fk.werte_B(N, P, sigma, 0.0, rng), "bin", 4)
    r2 = random.Random(f"surB-{N}-{P}-{i}")
    obs_f, obs_s = pz.friedman_stat(s, LMAX), pz._fisher_max(s)
    ge_f = ge_s = 0
    for _ in range(n_sur):
        t = pz.markov_surrogat(s, r2)
        ge_f += pz.friedman_stat(t, LMAX) >= obs_f
        ge_s += pz._fisher_max(t) >= obs_s
    return (1 + ge_f) / (1 + n_sur), (1 + ge_s) / (1 + n_sur)


def job_pipe(args):
    N, c, P, q, i = args
    rng = random.Random(f"A-{N}-{c}-{P}-{q}-{i}-2")
    s = fk.strom_A(N, c, P, q, rng)
    out = pz.pipeline(s, lmax=LMAX, n_perm=99, seed=i)
    rf = out["auslese"]["rangfolge"]
    return rf[0]["L"] if rf else None


def main():
    pool = Pool()
    thr = {}
    for N in (120, 400):
        for c in (2, 4, 8):
            res = pool.map(fk.job_null, [("A", N, c, i) for i in range(1000)], chunksize=10)
            thr[(N, c)] = {k: fk.quantil([r[k] for r in res], 0.99) for k in "KF"}
    print("NACHTRÄGLICH 1  Teilerregel (0,9) für beide Schätzer, Teil A, dieselben Ströme und Schwellen")
    print(f"{'N':>4} {'c':>2} {'P':>3} {'q':>4} | {'Kasiski':>8} {'Friedman':>8}")
    tot = {"K": 0, "F": 0}
    worse = {"K": 0, "F": 0}
    for N in (120, 400):
        for c in (2, 4, 8):
            for P in (5, 7, 12):
                for q in (0.2, 0.5, 0.7):
                    res = pool.map(job_A, [(N, c, P, q, i) for i in range(200)], chunksize=10)
                    t = thr[(N, c)]
                    rk = sum(1 for (k, f) in res if k[0] > t["K"] and k[1] == P) / 200
                    rf = sum(1 for (k, f) in res if f[0] > t["F"] and f[1] == P) / 200
                    tot["K"] += rk / 54
                    tot["F"] += rf / 54
                    worse["F"] += rk - rf > 0.05
                    worse["K"] += rf - rk > 0.05
                    print(f"{N:4d} {c:2d} {P:3d} {q:4.1f} | {rk:8.3f} {rf:8.3f}")
    print(f"Mittel richtig: Kasiski {tot['K']:.3f}, Friedman {tot['F']:.3f}; Friedman >5 pp schlechter in {worse['F']} "
          f"von 54 Zellen, Kasiski >5 pp schlechter in {worse['K']}")

    print("\nNACHTRÄGLICH 2  Nullmodell Markov-Ersatzströme (99 je Strom), α = 0,01")
    for N in (120, 400):
        res = pool.map(job_C_markov, [(N, i, 99) for i in range(200)], chunksize=5)
        print(f"Teil C N={N}: Fehlalarm Friedman {sum(p <= 0.01 for p, _ in res) / 200:.3f}, "
              f"Spektrum {sum(p <= 0.01 for _, p in res) / 200:.3f} (200 Markov-Ketten)")
    for P in (7, 7.3, 12.5):
        res = pool.map(job_B_markov, [(400, P, 1.0, i, 99) for i in range(100)], chunksize=5)
        print(f"Teil B N=400 P={P} σ=1 γ=0: Nachweis Friedman {sum(p <= 0.01 for p, _ in res) / 100:.2f}, "
              f"Spektrum {sum(p <= 0.01 for _, p in res) / 100:.2f} (100 Läufe)")

    print("\nNACHTRÄGLICH 3  Ganze Kette (Sieb α=0,01, 99 Permutationen): Anteil, in dem die Auslese P an erster Stelle hat")
    for cell in ((400, 4, 12, 0.5), (400, 4, 7, 0.7), (120, 2, 12, 0.2), (400, 2, 12, 0.7)):
        res = pool.map(job_pipe, [cell + (i,) for i in range(50)], chunksize=2)
        ok = sum(1 for L in res if L is not None and abs(float(L) - cell[2]) <= 0.5) / 50
        leer = sum(1 for L in res if L is None) / 50
        print(f"N={cell[0]} c={cell[1]} P={cell[2]} q={cell[3]}: richtig {ok:.2f}, keine Periode {leer:.2f} (50 Läufe)")


if __name__ == "__main__":
    main()
