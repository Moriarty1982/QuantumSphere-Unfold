# -*- coding: utf-8 -*-
"""k942 - Test H667 (Vorab: Vorab_H667_OP1_H666_Bedingung.md, Commit 2f639ab3).

H666-Abschlussbedingung ("kein exaktes Nullwerden fast ueberall") auf die
OP1-Ring-Zaehlgleichung anwenden: 36 Gleichungen je Drehsinn (aus H629/k904
uebernommen), Wurzelabstand zu ganzen Zahlen, Stoerungs-Monte-Carlo ueber die
gamma-Werte (Saat 667).

Aufruf: python3 k942_op1_h666.py > k942_out.txt
Das Skript liefert Zahlen und PASS/FAIL nach dem Wortlaut der Kriterien
a-d; es faellt kein Urteil.
"""
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 40


def P(s=""):
    print(s, flush=True)


CHK = []


def chk(name, ok):
    CHK.append((name, bool(ok)))
    P(f"{'PASS' if ok else 'FAIL'}  {name}")


# --- Ring-Zaehlgleichung, uebernommen aus k904 (H629, v5-r146) ---
tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * mp.pi)
P(f"c = tau0/(2 pi) = {mp.nstr(c, 25)}")

NJ = 2000
A_area = [mp.sqrt(mp.mpf(n) / 2 * (mp.mpf(n) / 2 + 1)) for n in range(1, NJ + 1)]


def gam_count(weight):
    f = lambda g: mp.fsum(weight(n) * mp.exp(-2 * mp.pi * g * A_area[n - 1]) for n in range(1, NJ + 1)) - 1
    return mp.findroot(f, mp.mpf("0.25"))


g_M = gam_count(lambda n: 2)
g_P = gam_count(lambda n: n + 1)
g_T = mp.findroot(lambda g: 2 * mp.exp(-2 * mp.pi * g * A_area[0]) - 1, mp.mpf("0.13"))
for n_, v in (("gamma_T", g_T), ("gamma_M", g_M), ("gamma_P", g_P)):
    P(f"{n_} = {mp.nstr(v, 25)}")
chk("c.1 gamma_T, gamma_M, gamma_P wie in H629 (15 Stellen)",
    all(abs(a - mp.mpf(b)) < mp.mpf("1e-14") for a, b in ((g_T, "0.127384023140948"), (g_M, "0.237532957965921"), (g_P, "0.274066858232830"))))
GAM = {"T": g_T, "M": g_M, "P": g_P}


def F_mp(k, s, cc, area, g, rng, gamma):
    """Summe - 1 (mpmath); A1, A3 geschlossen, A2 abgeschnitten (wie k904)."""
    D = k + s * cc
    e = s * cc
    x = 2 * mp.pi * gamma / D
    q = mp.exp(-x)
    if area in ("A1", "A3"):
        S = mp.exp(-x * abs(e)) + mp.exp(-x * (1 + e)) / (1 - q)
        if rng == "Z":
            S += mp.exp(-x * (1 - e)) / (1 - q)
        if area == "A3":
            S *= mp.exp(-mp.pi * gamma)
        return g * S - 1
    N = int(mp.ceil(mp.mpf(80) / x)) + 2
    y = 2 * mp.pi * gamma

    def term(n):
        nu = abs(n + e) / D
        return mp.exp(-y * mp.sqrt(nu * (nu + 1)))

    S = mp.fsum(term(n) for n in range(0, N))
    if rng == "Z":
        S += mp.fsum(term(-n) for n in range(1, N))
    return g * S - 1


def tail_bound(k, s, cc, g, rng, gamma):
    D = k + s * cc
    x = 2 * mp.pi * gamma / D
    N = int(mp.ceil(mp.mpf(80) / x)) + 2
    b = g * mp.exp(-x * (N - abs(cc))) / (1 - mp.exp(-x))
    return b * (2 if rng == "Z" else 1)


mb = max(tail_bound(mp.mpf(k), s, c, 2, "Z", g_) for k in (0.5, 4, 12) for s in (1, -1) for g_ in GAM.values())
P(f"A2-Abschneidefehler max {mp.nstr(mb, 3)}")
chk("c.2 Abschneidefehler A2 < 1e-30", mb < mp.mpf("1e-30"))


def F_np(k, s, cc, area, g, rng, gamma, N=900):
    k = np.atleast_1d(np.asarray(k, float))
    cc = np.atleast_1d(np.asarray(cc, float))
    k, cc = np.broadcast_arrays(k, cc)
    D = k + s * cc
    e = s * cc
    x = 2 * np.pi * gamma / D
    if area in ("A1", "A3"):
        q1 = -np.expm1(-x)
        S = np.exp(-x * np.abs(e)) + np.exp(-x * (1 + e)) / q1
        if rng == "Z":
            S = S + np.exp(-x * (1 - e)) / q1
        if area == "A3":
            S = S * np.exp(-np.pi * gamma)
        return g * S - 1
    y = 2 * np.pi * gamma
    n = np.arange(0, N, dtype=float)
    out = np.zeros(k.shape)
    for i0 in range(0, k.size, 400):
        ee = e[i0:i0 + 400, None]
        DD = D[i0:i0 + 400, None]
        nu = np.abs(n + ee) / DD
        S = np.exp(-y * np.sqrt(nu * (nu + 1))).sum(axis=1)
        if rng == "Z":
            nu = np.abs(-n[1:] + ee) / DD
            S = S + np.exp(-y * np.sqrt(nu * (nu + 1))).sum(axis=1)
        out[i0:i0 + 400] = g * S - 1
    return out


EQS = [(area, g, rng, gn) for area in ("A1", "A2", "A3") for g in (1, 2) for rng in ("Z", "N0") for gn in ("T", "M", "P")]
assert len(EQS) == 36
grid = np.linspace(0.5, 12.0, 2301)


def all_roots(s, gam_override=None):
    """Alle Wurzeln der 36 Gleichungen fuer Drehsinn s; gam_override: dict gn->gamma."""
    out = {}
    for area, g, rng, gn in EQS:
        gam = gam_override[gn] if gam_override else GAM[gn]
        v = F_np(grid, s, float(c), area, g, rng, float(gam))
        idx = np.nonzero(np.signbit(v[:-1]) != np.signbit(v[1:]))[0]
        rl = []
        for i in idx:
            f = lambda k: F_mp(k, s, c, area, g, rng, gam)
            r = mp.findroot(f, (mp.mpf(float(grid[i])), mp.mpf(float(grid[i + 1]))), solver="anderson", tol=mp.mpf("1e-34"), maxsteps=80)
            rl.append((r, abs(f(r))))
        out[(area, g, rng, gn)] = rl
    return out


def dist_to_int(r):
    n = int(mp.nint(r))
    return n, r - n


P()
P("== H667a: Wurzelabstand zu ganzen Zahlen, 36 Gleichungen x 2 Drehsinne ==")
results = []
per_sense = {}
min_dist = mp.mpf(1)
min_entry = None
maxres = mp.mpf(0)
for s in (1, -1):
    roots = all_roots(s)
    n_roots_s = sum(len(rl) for rl in roots.values())
    n_no_root = sum(1 for rl in roots.values() if not rl)
    per_sense[s] = {"roots": n_roots_s, "eq_without_root": n_no_root}
    for key, rl in roots.items():
        for r, res in rl:
            maxres = max(maxres, res)
            n, d = dist_to_int(r)
            results.append({"s": s, "eq": list(key), "kstar": mp.nstr(r, 30), "nearest_int": n, "dist": mp.nstr(abs(d), 6), "res": mp.nstr(res, 3)})
            if abs(d) < min_dist:
                min_dist = abs(d)
                min_entry = (s, key, mp.nstr(r, 30), n, mp.nstr(d, 6))
n_roots = len(results)
P(f"Wurzeln gesamt: {n_roots} je Drehsinn: {per_sense} (H629: s=+1 -> 36, s=-1 -> 20, 16 ohne Wurzel)")
P(f"max Residuum: {mp.nstr(maxres, 3)}")
P(f"min |k* - n| = {mp.nstr(min_dist, 12)} bei s={min_entry[0]:+d} {min_entry[1]} k*={min_entry[2]} n={min_entry[3]} d={min_entry[4]}")
chk("a.1 Wurzelzahl wie H629 (36 bei s=+1, 20 bei s=-1, 56 gesamt)", per_sense[1]["roots"] == 36 and per_sense[-1]["roots"] == 20 and n_roots == 56)
chk("a.2 Residuen < 1e-30", maxres < mp.mpf("1e-30"))
chk("a.3 kein |k* - n| < 1e-8 (kein exaktes Nullwerden auf der gesetzten Familie)", min_dist > mp.mpf("1e-8"))
chk("b.1 Kontrolle: min |k* - n| in (1e-3, 1e-1) (Scan sensitiv)", mp.mpf("1e-3") < min_dist < mp.mpf("1e-1"))

P()
P("== H667c: Stoerungs-Monte-Carlo ueber gamma_T, gamma_M, gamma_P (Saat 667, N=64, delta in [-1e-3, 1e-3]) ==")
rng = np.random.default_rng(667)
NMISS = 0
NTOT = 0
delta_hits = []
for trial in range(64):
    go = {gn: GAM[gn] * (1 + mp.mpf(float(rng.uniform(-1e-3, 1e-3)))) for gn in GAM}
    for s in (1, -1):
        roots = all_roots(s, gam_override=go)
        for key, rl in roots.items():
            for r, res in rl:
                NTOT += 1
                n, d = dist_to_int(r)
                if abs(d) < mp.mpf("1e-8"):
                    NMISS += 1
                    delta_hits.append((trial, s, key, mp.nstr(r, 20), n, mp.nstr(d, 4)))
P(f"gestoerte Gleichungen gesamt: {NTOT}, mit |k* - n| < 1e-8: {NMISS}")
chk("c.1 Anteil exakten Nullwerdens unter Stoerung = 0 (Mass-null, konsistent mit H666)", NMISS == 0)

P()
P("== H667d: Selektion von k unter der H666-Bedingung ==")
k4 = mp.mpf(4)
vals_at_4 = []
for s in (1, -1):
    for area, g, rn, gn in EQS:
        v = F_mp(k4, s, c, area, g, rn, GAM[gn])
        vals_at_4.append((s, area, g, rn, gn, mp.nstr(v, 10)))
min_abs_F4 = min(abs(mp.mpf(v[5])) for v in vals_at_4)
P(f"min |F(k=4)| ueber alle 72 Gleichungen: {mp.nstr(min_abs_F4, 15)} (0 hieße exaktes Nullwerden bei k=4)")
chk("d.1 kein F(k=4) = 0 (k=4 wird nicht selektiert, H629 konsistent)", min_abs_F4 > mp.mpf("1e-8"))

P()
P("== JSON ==")
out = {
    "test": "H667", "k": "k942", "seed": 667,
    "min_dist_to_int": mp.nstr(min_dist, 12),
    "min_dist_entry": {"s": min_entry[0], "eq": list(min_entry[1]), "kstar": min_entry[2], "n": min_entry[3], "d": min_entry[4]},
    "max_residuum": mp.nstr(maxres, 6),
    "mc_trials": 64, "mc_total": NTOT, "mc_hits_lt_1e-8": NMISS,
    "min_abs_F_at_k4": mp.nstr(min_abs_F4, 12),
    "n_roots": n_roots,
    "per_sense": {str(k): v for k, v in per_sense.items()},
    "roots": results,
    "chk": [[n, o] for n, o in CHK],
}
with open("k942_daten.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
P("k942_daten.json geschrieben")
P()
P(f"== chk summary: {sum(1 for _, o in CHK if o)} PASS, {sum(1 for _, o in CHK if not o)} FAIL ==")
