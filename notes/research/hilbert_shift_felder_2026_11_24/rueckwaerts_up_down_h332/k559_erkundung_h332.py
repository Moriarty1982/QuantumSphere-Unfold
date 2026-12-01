"""k559 (Erkundung H332, kein Test): Rueckwaertssuche nach einer Beziehung zwischen den Kennzahlen von Up und Down.
Plan: Plan_H332_Erkundung_Rueckwaerts.md (Commit f467b2ff). Massendaten wie k401. Teil D benutzt die Loesungssuche aus k558 (H331).
Aufruf aus diesem Ordner: python k559_erkundung_h332.py > k559_out.txt        (Teil D dauert einige Minuten; mit Argument "ohneD" entfaellt er)
"""
import contextlib
import io
import itertools
import math
import os
import sys

import numpy as np

rng = np.random.default_rng(559)
BETA = 0.5494056
DATA = {
    "Up PDG":   (np.array([2.16e-3, 1.2730, 172.4]), np.array([0.04e-3, 0.0028, 0.7])),
    "Down PDG": (np.array([4.70e-3, 93.5e-3, 4.183]), np.array([0.09e-3, 0.5e-3, 0.007])),
    "Up MZ":    (np.array([7.04e-6, 3.56e-3, 0.967]), np.array([0.15e-6, 0.06e-3, 0.004])),
    "Down MZ":  (np.array([1.54e-5, 3.06e-4, 1.630e-2]), np.array([0.02e-5, 0.04e-4, 0.009e-2])),
    "Leptonen": (np.array([0.51099895e-3, 105.6583755e-3, 1.77686]), np.array([1.5e-13, 2.3e-9, 1.2e-4])),
}
DELTA_E = 0.2222; DELTA_NU = 0.480


def kenn(m, s1=1):
    """K, r, T, delta aus drei Massen; s1 = Vorzeichen der kleinsten Wurzel. Wurzeln a_k = c (r + cos(delta + 2 pi k/3))."""
    w = np.sqrt(np.sort(m)); w = w * np.array([s1, 1, 1])
    S = np.sum(w); K = float(np.sum(w * w) / S ** 2)
    r = math.sqrt(1.0 / (6.0 * (K - 1.0 / 3.0)))
    c = S / (3 * r)
    cosd = (w[2] / c - r)                       # groesste Wurzel bei k = 0
    delta = math.acos(max(-1.0, min(1.0, cosd)))
    return {"K": K, "r": r, "T": 2 * r * r, "delta": delta}


# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: Kennzahlen aus den Massen (Fehler aus 20000 Ziehungen der Massenfehler) ===")
KZ = {}
for nm, (m, s) in DATA.items():
    for s1 in (1, -1):
        base = kenn(m, s1)
        zs = np.array([[kenn(np.abs(m + s * rng.normal(size=3)), s1)[q] for q in ("K", "r", "T", "delta")] for _ in range(20000)])
        err = zs.std(axis=0)
        KZ[(nm, s1)] = (base, dict(zip(("K", "r", "T", "delta"), err)))
        print(f"  {nm:9s} kleinste Wurzel {'+' if s1 > 0 else '-'}: K = {base['K']:.5f} +- {err[0]:.5f}; r = {base['r']:.5f}; T = 2 r^2 = {base['T']:.5f} +- {err[2]:.5f}; "
              f"delta = {base['delta']:.5f} +- {err[3]:.5f}")
print("  Vergleich Bestand (k374, M_Z): Down (0.748; 0.100), Up (0.888; 0.052), geladene Leptonen (2/3; 0.222)")

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Beziehungen gegen die feste Kandidatenliste (Toleranz 1 % bei M_Z) ===")
KAND = {}
for p, q in itertools.product(range(1, 7), repeat=2):
    v = p / q
    if not any(abs(v - x) < 1e-12 for x in KAND.values()):
        KAND[f"{p}/{q}" if q > 1 else f"{p}"] = v
KAND.update({"beta": BETA, "beta^2": BETA ** 2, "2 beta^2": 2 * BETA ** 2, "1 - beta^2": 1 - BETA ** 2, "1/2 ln 3": 0.5 * math.log(3), "pi/12": math.pi / 12,
             "pi/6": math.pi / 6, "2/9": 2 / 9, "1/9": 1 / 9, "4/9": 4 / 9, "1/sqrt2": 1 / math.sqrt(2), "sqrt2": math.sqrt(2), "sqrt3/2": math.sqrt(3) / 2,
             "sqrt3": math.sqrt(3)})
print(f"Kandidaten: {len(KAND)} Werte zwischen {min(KAND.values()):.3f} und {max(KAND.values()):.3f}")
VORHER = {("T", "Up einzeln"), ("T", "Down einzeln"), ("delta", "Up/Down"), ("delta", "Down/delta_e"), ("delta", "Up/delta_e")}


def groessen(u, d):
    out = {}
    for X in ("K", "K-1/3", "K-2/3", "T", "r", "delta"):
        xu = u["K"] - 1 / 3 if X == "K-1/3" else (u["K"] - 2 / 3 if X == "K-2/3" else u[X])
        xd = d["K"] - 1 / 3 if X == "K-1/3" else (d["K"] - 2 / 3 if X == "K-2/3" else d[X])
        out[(X, "Up/Down")] = xu / xd; out[(X, "Up-Down")] = xu - xd; out[(X, "Up+Down")] = xu + xd; out[(X, "Up*Down")] = xu * xd
    for X in ("T", "r"):
        out[(X, "Up einzeln")] = u[X]; out[(X, "Down einzeln")] = d[X]
    out[("delta", "Up/delta_e")] = u["delta"] / DELTA_E; out[("delta", "Down/delta_e")] = d["delta"] / DELTA_E
    out[("delta", "Up/delta_nu")] = u["delta"] / DELTA_NU; out[("delta", "Down/delta_nu")] = d["delta"] / DELTA_NU
    return out


def treffer(vals, tol=0.01):
    hits = []
    for key, v in vals.items():
        if not np.isfinite(v):
            continue
        for kn, kv in KAND.items():
            if abs(abs(v) - kv) <= tol * kv:
                hits.append((key, v, kn, kv))
    return hits


ECHT = {}
for s1u, s1d in itertools.product((1, -1), repeat=2):
    vMZ = groessen(KZ[("Up MZ", s1u)][0], KZ[("Down MZ", s1d)][0])
    vPDG = groessen(KZ[("Up PDG", s1u)][0], KZ[("Down PDG", s1d)][0])
    h = treffer(vMZ)
    ECHT[(s1u, s1d)] = h
    print(f"Lesart kleinste Wurzel Up {'+' if s1u > 0 else '-'}, Down {'+' if s1d > 0 else '-'}: {len(vMZ)} Groessen, Treffer bei M_Z: {len(h)}")
    for key, v, kn, kv in h:
        vp = vPDG[key]
        auch = abs(abs(vp) - kv) <= 0.01 * kv
        print(f"   {key[0]:6s} {key[1]:14s} = {v:+.5f} (M_Z) ~ {kn} = {kv:.5f} (Abweichung {100 * (abs(v) - kv) / kv:+.2f} %); bei PDG-Skalen {vp:+.5f} "
              f"({'passt auch' if auch else 'passt nicht'}){'  [vorher gesehen]' if key in VORHER else ''}")
vMZ = groessen(KZ[("Up MZ", 1)][0], KZ[("Down MZ", 1)][0]); vPDG = groessen(KZ[("Up PDG", 1)][0], KZ[("Down PDG", 1)][0])
print("Alle Groessen, Lesart ++ (M_Z | PDG-Skalen):")
for key in vMZ:
    print(f"   {key[0]:6s} {key[1]:14s}: {vMZ[key]:+.5f} | {vPDG[key]:+.5f}")

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: Zufallskontrolle (2000 erfundene Sektorpaare, log-Verhaeltnisse je um -1..+1 Dekade verschoben) ===")


def erfunden(m):
    l1 = math.log10(m[1] / m[0]) + rng.uniform(-1, 1); l2 = math.log10(m[2] / m[1]) + rng.uniform(-1, 1)
    return np.array([1.0, 10 ** l1, 10 ** (l1 + l2)])


cnt = []
for _ in range(2000):
    try:
        u = kenn(erfunden(DATA["Up MZ"][0])); d = kenn(erfunden(DATA["Down MZ"][0]))
    except (ValueError, ZeroDivisionError):
        continue
    cnt.append(len(treffer(groessen(u, d))))
cnt = np.array(cnt); e0 = len(ECHT[(1, 1)])
print(f"Trefferzahl je erfundenem Paar: Mittel {cnt.mean():.2f}, Median {np.median(cnt):.0f}, 95 %-Punkt {np.percentile(cnt, 95):.0f}, groesste {cnt.max()}")
print(f"echtes Paar (Lesart ++, M_Z): {e0} Treffer; Anteil der erfundenen Paare mit mindestens so vielen Treffern: {np.mean(cnt >= e0):.3f}")
neu = [h for h in ECHT[(1, 1)] if h[0] not in VORHER]
print(f"davon nicht vorher gesehen: {len(neu)}")

# ------------------------------------------------------------------------------------------- Teil D
if len(sys.argv) > 1 and sys.argv[1] == "ohneD":
    sys.exit(0)
print("\n=== Teil D: (E, B)-Paare aus H331, M_Z ===")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "e_b_eingaben_h331"))
with contextlib.redirect_stdout(io.StringIO()):
    import k558_test_h331 as m8
REL = {
    "B_Up = B_Down": lambda u, d: abs(u[1] - d[1]),
    "B_Up = -B_Down": lambda u, d: abs(u[1] + d[1]),
    "|E_Up| = |E_Down|": lambda u, d: abs(abs(u[0]) - abs(d[0])),
    "E^2 - B^2 gleich": lambda u, d: abs((u[0] ** 2 - u[1] ** 2) - (d[0] ** 2 - d[1] ** 2)),
    "E^2 + B^2 gleich": lambda u, d: abs((u[0] ** 2 + u[1] ** 2) - (d[0] ** 2 + d[1] ** 2)),
    "B_Up/B_Down = 2": lambda u, d: abs(u[1] - 2 * d[1]), "B_Up/B_Down = 1/2": lambda u, d: abs(2 * u[1] - d[1]),
    "B_Up/B_Down = -2": lambda u, d: abs(u[1] + 2 * d[1]), "B_Up/B_Down = -1/2": lambda u, d: abs(2 * u[1] + d[1]),
    "|E_Up/E_Down| = 2": lambda u, d: abs(abs(u[0]) - 2 * abs(d[0])), "|E_Up/E_Down| = 1/2": lambda u, d: abs(2 * abs(u[0]) - abs(d[0])),
}
tD = m8.ZIEL["Down MZ"]
SHIFT = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
rang1 = {rn: 0 for rn in REL}; nf = 0
for fass in m8.FASS:
    for tl in m8.THETAS:
        up = m8.SOL[(fass, tl, "Up MZ")]; dn = m8.SOL[(fass, tl, "Down MZ")]
        if not up or not dn:
            continue
        nf += 1
        fake = []
        for a, b in SHIFT:
            s, _ = m8.loesungen(fass, tl, (tD[0] * 10.0 ** a, tD[1] * 10.0 ** b))
            if s:
                fake.append(s)
        print(f"Fassung X = {fass[0]}, Psi = {fass[1]}, theta = {tl}: {len(up)} Loesungen Up, {len(dn)} Loesungen Down, {len(fake)} von 8 verschobenen Down-Zielen mit Loesungen")
        for rn, rf in REL.items():
            echt = min(rf(u, d) for u in up for d in dn)
            fk = [min(rf(u, d) for u in up for d in s) for s in fake]
            rang = 1 + sum(1 for x in fk if x < echt)
            if rang == 1 and fake:
                rang1[rn] += 1
            print(f"   {rn:22s}: kleinste Abweichung echt {echt:.4f}; verschoben {np.round(sorted(fk), 4).tolist() if fk else '-'}; Rang {rang} von {len(fk) + 1}")
print(f"Fassungen mit Loesungen: {nf}. Beziehungen mit Rang 1 in mindestens zwei Fassungen: {[rn for rn, c in rang1.items() if c >= 2] or 'keine'}")
print("Rang 1 je Beziehung (Zahl der Fassungen): " + str(rang1))
