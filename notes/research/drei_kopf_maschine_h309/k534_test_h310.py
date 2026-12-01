#!/usr/bin/env python3
"""k534: Test H310, Spirale als wachsende Verzoegerungsstrecke und Uebergabe durch die Drehung.

Vorab-Notiz: Vorab_H310_Spirale_Uebergabe.md (vor der Rechnung committet).
Aufruf: python k534_test_h310.py > k534_out.txt
Nur numpy. Startwert fest (20261130).
"""
import math
import numpy as np

SEED = 20261130
PHI = [0.0, 2 * math.pi / 3, 4 * math.pi / 3]   # Kopf 0 = L1, Kopf 1 = L2, Kopf 2 = S
NAMEN = {0: "L1", 1: "L2", 2: "S selbst"}
LAMS = [4.0, 2.0, 1.0, 0.5, 0.3, 0.2, 0.1, 0.05]

print("k534: Test H310, Uebergabe durch die Drehung (Teil C) und Spirale (Teil S)")
print(f"Startwert {SEED}")

# ------------------------------------------------------------------ Teil C1
AG = np.linspace(-math.pi / 2, math.pi / 2, 400001)[1:-1] + 1.3e-7


def kanaele(lam, j):
    """Loesungen von 2cos a = lam*(pi - 2a + dphi + 2 pi n), a in (-pi/2, pi/2), rechte Seite > 0."""
    dphi = PHI[2] - PHI[j]
    out = []
    nmax = int(2 / (lam * 2 * math.pi)) + 3
    for n in range(-4, nmax + 1):
        g = 2 * np.cos(AG) - lam * (math.pi - 2 * AG + dphi + 2 * math.pi * n)
        idx = np.where(g[:-1] * g[1:] < 0)[0]
        for i in idx:
            a = AG[i] - g[i] * (AG[i + 1] - AG[i]) / (g[i + 1] - g[i])
            br = math.pi - 2 * a + dphi + 2 * math.pi * n
            if br > 1e-9:
                out.append((a, br))
    return out


def bahn(lam, j, t, verts=None):
    """Ort von Kopf j zur Zeit t (omega = 1, R = 1, v = lam)."""
    if verts is None:
        return lam * t + np.cos(t + PHI[j]), np.sin(t + PHI[j])
    vx, vy = verts[j]
    return lam * t + vx * np.cos(t) - vy * np.sin(t), vx * np.sin(t) + vy * np.cos(t)


def schnitte(lam, j, verts=None, nper=1500):
    """Zahl der Punkte, die S in einem Umlauf beschreibt und Kopf j spaeter trifft (Schnitt der Polygonzuege)."""
    T = 2 * math.pi
    t1 = np.linspace(0, T, nper + 1) + 0.123
    spaet = 2.6 / lam + 2 * T
    t2 = np.linspace(0.123, 0.123 + T + spaet, int(nper * (T + spaet) / T) + 1) + 0.377 * T / nper
    ax, ay = bahn(lam, 2, t1, verts)
    bx, by = bahn(lam, j, t2, verts)
    p, r = np.stack([ax[:-1], ay[:-1]], 1), np.stack([ax[1:] - ax[:-1], ay[1:] - ay[:-1]], 1)
    q, s = np.stack([bx[:-1], by[:-1]], 1), np.stack([bx[1:] - bx[:-1], by[1:] - by[:-1]], 1)
    cnt = 0
    for i in range(len(p)):
        d = q - p[i]
        den = r[i, 0] * s[:, 1] - r[i, 1] * s[:, 0]
        with np.errstate(divide="ignore", invalid="ignore"):
            u = (d[:, 0] * s[:, 1] - d[:, 1] * s[:, 0]) / den
            w = (d[:, 0] * r[i, 1] - d[:, 1] * r[i, 0]) / den
        ok = (u >= 0) & (u < 1) & (w >= 0) & (w < 1) & (t2[:-1] > t1[i] + 3 * T / nper)
        cnt += int(np.sum(ok))
    return cnt


print("\n=== Teil C1: Uebergabe-Kanaele je Umlauf (Kc1, Kc2) ===")
print("lambda = Vorschub je Umlauf / Umfang des Umkreises. Je Kopf: Zahl aus der Gleichung | Zahl der Bahnschnitte | Umlaeufe zurueck (Dt/T) der Kanaele")
c1_ok = True
tab = {}
for lam in LAMS:
    zeile = [f"  lambda={lam:5.2f}:"]
    for j in (0, 1, 2):
        ks = kanaele(lam, j)
        ns = schnitte(lam, j)
        c1_ok &= (len(ks) == ns)
        tab[(lam, j)] = len(ks)
        dts = sorted(round(2 * math.cos(a) / lam / (2 * math.pi), 2) for a, _ in ks)
        zeile.append(f"{NAMEN[j]} {len(ks)} | {ns} | {dts}")
    print("  ".join(zeile))
print(f"Gleichung und Bahnschnitte stimmen fuer alle lambda ueberein: {c1_ok}")

print("\nSchwellen (lambda, bei denen sich die Zahl der Kanaele aendert; Raster 0,04..5, 2000 Punkte logarithmisch):")
lgrid = np.exp(np.linspace(math.log(5.0), math.log(0.04), 2000))
schw = {}
for j in (0, 1, 2):
    cnts = [len(kanaele(l, j)) for l in lgrid]
    th = [(round(float(lgrid[i]), 4), cnts[i - 1], cnts[i]) for i in range(1, len(lgrid)) if cnts[i] != cnts[i - 1]]
    schw[j] = [t[0] for t in th]
    print(f"  {NAMEN[j]}: {[f'{a}: {b}->{c}' for a, b, c in th]}")

print("\nUngleiche Koepfe (Ecken um 0,03 R verschoben, 50 Ziehungen): Anteil der Ziehungen mit unveraenderter Zahl der Bahnschnitte")
rng = np.random.default_rng(SEED)
kc1b = True
for lam in LAMS:
    zeile = [f"  lambda={lam:5.2f}:"]
    for j in (0, 1, 2):
        nah = any(abs(lam - s) / s < 0.10 for s in schw[j])
        same = 0
        for _ in range(50):
            verts = np.array([[math.cos(p), math.sin(p)] for p in PHI])
            rad = 0.03 * np.sqrt(rng.uniform(0, 1, 3))
            ang = rng.uniform(0, 2 * math.pi, 3)
            verts = verts + np.stack([rad * np.cos(ang), rad * np.sin(ang)], 1)
            same += (schnitte(lam, j, verts, nper=600) == tab[(lam, j)])
        if not nah:
            kc1b &= same >= 45
        zeile.append(f"{NAMEN[j]} {same}/50{' (nahe Schwelle)' if nah else ''}")
    print("  ".join(zeile))
print(f"Kc1 erfuellt: {c1_ok and kc1b}")
w0, w1 = [tab[(4.0, j)] for j in (0, 1)], [tab[(0.05, j)] for j in (0, 1)]
print(f"Kc2: Kanaele zu (L1, L2) bei lambda = 4: {w0}; bei lambda = 0,05: {w1}; waechst mit dem Umkreis: {w1[0] > w0[0] and w1[1] > w0[1]};"
      f" schon beim kleinsten Umkreis je ein Kanal: {w0[0] >= 1 and w0[1] >= 1}")

# ------------------------------------------------------------------ Teil C2
print("\n=== Teil C2: Raster-Maschine (Kc3, Kc4) ===")
print("48 Schritte je Umlauf, Vorschub 6 Zellen je Umlauf, 256 Regeln x 8 Starts, 400 Umlaeufe")
SPT, ADV, TURNS, NST = 48, 6, 400, 8
RULES = np.repeat(np.arange(256), NST)
print("  R/l | lambda | Zellen von S je Umlauf | Anteil Lesungen auf Geschriebenem L1, L2, S_alt | groesste Periode (Umlaeufe) | Regeln mit Periode > 1 | > 2*Zellen von S | Regeln, bei denen ein umgedrehtes geschriebenes Bit (Umlauf 20) bis zum Ende nachwirkt | laengste endliche Nachwirkung (Umlaeufe) | Regeln, deren Endzustand vom Start abhaengt | groesste Zahl verschiedener Endzustaende aus 8 Starts")
for RR in (1, 2, 4, 8, 16):
    r = np.random.default_rng(SEED + RR)
    rows = 2 * RR + 5
    cols = ADV * TURNS + 4 * RR + 20
    x0 = RR + 3
    win = 2 * RR + 8
    tape = np.zeros((256 * NST, rows, cols), dtype=np.uint8)
    init = r.integers(0, 2, (NST, rows, win), dtype=np.uint8)
    tape[:, :, :win] = np.tile(init, (256, 1, 1))
    # Lauf 1 drehte ein Bit in der Mitte des Fensters um; dort kommt kein Kopf vorbei (Aufbaufehler, k534_out_lauf1.txt).
    # Jetzt: Start 0 je Regel doppelt fuehren und in Umlauf 20, Schritt 0 die eben von S geschriebene Zelle umdrehen.
    tape2 = tape[::NST].copy()
    ref2 = tape[::NST].copy()
    geschr = np.zeros((rows, cols), dtype=bool)
    hits = np.zeros(3)
    seen = [dict() for _ in range(256 * NST)]
    period = np.zeros(256 * NST, dtype=int)
    zellenS = set()
    gleich_ab = np.full(256, -1)
    for turn in range(TURNS):
        c0 = turn * ADV
        fenster = tape[:, :, c0:c0 + win].reshape(256 * NST, -1)
        packed = np.packbits(fenster, axis=1)
        for i in range(256 * NST):
            if period[i] == 0:
                key = packed[i].tobytes()
                if key in seen[i]:
                    period[i] = turn - seen[i][key]
                else:
                    seen[i][key] = turn
        if turn > 20:
            same = np.all(tape2[:, :, c0:c0 + win] == ref2[:, :, c0:c0 + win], axis=(1, 2))
            gleich_ab = np.where(same & (gleich_ab < 0), turn, np.where(same, gleich_ab, -1))
        if turn == TURNS - 1:
            endzustand = packed.copy()
        for st in range(SPT):
            tau = turn * SPT + st
            ang = 2 * math.pi * tau / SPT + 0.011
            xc = x0 + 0.5 + ADV * tau / SPT
            pos = []
            for k in range(3):
                cx = int(math.floor(xc + RR * math.cos(ang + PHI[k])))
                cy = int(math.floor(RR + 2.5 + RR * math.sin(ang + PHI[k])))
                pos.append((cy, cx))
            for k in range(3):
                hits[k] += geschr[pos[k]]
            for T_, rl in ((tape, RULES), (tape2, np.arange(256)), (ref2, np.arange(256))):
                l1, l2, s = T_[:, pos[0][0], pos[0][1]], T_[:, pos[1][0], pos[1][1]], T_[:, pos[2][0], pos[2][1]]
                T_[:, pos[2][0], pos[2][1]] = (rl >> (4 * l1.astype(int) + 2 * l2 + s)) & 1
            if turn == 20 and st == 0:
                tape2[:, pos[2][0], pos[2][1]] ^= 1
            geschr[pos[2]] = True
            if turn == 5:
                zellenS.add(pos[2])
    pm = period.reshape(256, NST)
    pmax = int(pm.max())
    nS = len(zellenS)
    offen = int(np.sum(pm == 0))
    dauer = int(np.sum(gleich_ab < 0))
    spaet = int(np.max(np.where(gleich_ab >= 0, gleich_ab - 20, 0)))
    ez = endzustand.reshape(256, NST, -1)
    nattr = np.array([len({ez[i, k].tobytes() for k in range(NST)}) for i in range(256)])
    print(f"  {RR:3d} | {ADV / (2 * math.pi * RR):5.3f} | {nS:3d} | {hits[0] / (TURNS * SPT):.3f}, {hits[1] / (TURNS * SPT):.3f}, {hits[2] / (TURNS * SPT):.3f}"
          f" | {pmax}{' (dazu ' + str(offen) + ' Laeufe ohne Wiederkehr in 400 Umlaeufen)' if offen else ''} | {int(np.sum(pm.max(axis=1) > 1))}"
          f" | {int(np.sum(pm.max(axis=1) > 2 * nS))} | {dauer} | {spaet} | {int(np.sum(nattr > 1))} | {int(nattr.max())}")

# ------------------------------------------------------------------ Teil S
print("\n=== Teil S: Spirale, Regel 110 auf Windungen (Ks1, Ks2) ===")
STEPS, N0, SEEDLEN = 3000, 200, 40


def r110(c, periodisch=True):
    l, r_ = np.roll(c, 1), np.roll(c, -1)
    if not periodisch:
        l[0] = 0
        r_[-1] = 0
    return ((110 >> (4 * l + 2 * c + r_)) & 1).astype(np.uint8)


rs = np.random.default_rng(SEED + 99)
saat = rs.integers(0, 2, SEEDLEN).astype(np.uint8)
REF = np.zeros(STEPS + SEEDLEN + 10, dtype=np.uint8)
REF[-SEEDLEN:] = saat
refs = [REF.copy()]
for _ in range(STEPS):
    refs.append(r110(refs[-1], periodisch=False))


def spirale(c, modus):
    """modus: 'rand' = Naht am ruhenden rechten Rand der Saat; 'gegenueber' = Naht an fester Stelle gegenueber; 'verteilt'."""
    ring = np.zeros(N0, dtype=np.uint8)
    ring[-SEEDLEN:] = saat
    re = N0 - 1                      # Index des rechten Rands der Saat
    naht = (N0 - SEEDLEN) // 2       # feste Stelle gegenueber (Index im leeren Bereich)
    gesehen = {}
    erste, periode = None, None
    for t in range(1, STEPS + 1):
        ring = r110(ring)
        if c:
            if modus == "rand":
                ring = np.concatenate([np.zeros(c, dtype=np.uint8), ring])
                re += c
            elif modus == "gegenueber":
                ring = np.concatenate([ring[:naht], np.zeros(c, dtype=np.uint8), ring[naht:]])
                re += c
            else:
                n = len(ring)
                stellen = sorted(int((k + 0.5) * n / c) for k in range(c))
                teile, last, vor = [], 0, 0
                for sidx in stellen:
                    teile += [ring[last:sidx], np.zeros(1, dtype=np.uint8)]
                    vor += sidx <= re
                    last = sidx
                teile.append(ring[last:])
                ring = np.concatenate(teile)
                re += vor
        n = len(ring)
        L = min(t + SEEDLEN, n)
        mein = ring[(re - np.arange(L)) % n]
        soll = refs[t][len(REF) - 1 - np.arange(L)]
        if erste is None and not np.array_equal(mein, soll):
            erste = t
        if c == 0 and periode is None:
            key = ring.tobytes()
            if key in gesehen:
                periode = (gesehen[key], t - gesehen[key])
            gesehen[key] = t
    return erste, periode, len(ring)


print(f"Start: {SEEDLEN} Zufallszellen im Ring N0 = {N0}, {STEPS} Schritte; Vergleich mit Regel 110 auf unbegrenztem Band im aktiven Bereich")
e, p, n = spirale(0, "rand")
print(f"  W  (Winkelzellen, c = 0): erste Abweichung bei Schritt {e}; periodisch ab Schritt {p[0] if p else None} mit Periode {p[1] if p else None}; Ringlaenge {n}")
for modus, name in (("gegenueber", "Ln, Naht an fester Stelle gegenueber (wie vorab)"), ("rand", "Ln, Naht am ruhenden Rand der Rechnung (Zusatz)"),
                    ("verteilt", "Lv, neue Zellen verteilt (starre Koepfe)")):
    for c in (1, 2, 3):
        e, _, n = spirale(c, modus)
        print(f"  {name}, c = {c}: erste Abweichung bei Schritt {e}; Ringlaenge am Ende {n}")
print("\nEnde k534.")
