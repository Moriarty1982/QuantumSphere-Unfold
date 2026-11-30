#!/usr/bin/env python3
"""k533: Test H309, rotierende Drei-Kopf-Maschine auf dem Spinorband.

Vorab-Notiz: Vorab_H309_Drei_Kopf_Maschine.md (vor der Rechnung committet).
Aufruf: python k533_test_h309.py > k533_out.txt
Nur numpy. Startwert fest (20261130).
"""
import itertools
import math
import numpy as np

SEED = 20261130
rng = np.random.default_rng(SEED)
R = 1.0
S = math.sqrt(3.0) * R
NTH = 7200
# Gitter um einen krummen Bruchteil eines Schritts versetzt: sonst liegen die idealen Nullstellen (30 Grad usw.) genau auf
# Gitterpunkten, und der Vorzeichenwechsel f*f2 < 0 uebersieht sie (Lauf 1, siehe k533_out_lauf1_fehlerhaft.txt).
TH = np.linspace(0.0, 2 * math.pi, NTH, endpoint=False) + 0.37 * 2 * math.pi / NTH
PAIRS = [(0, 1), (1, 2), (0, 2)]
IDEAL = {(0, 1): math.pi / 6, (1, 2): math.pi / 2, (0, 2): 5 * math.pi / 6}
IDEAL_WORD = [(0, 1), (1, 2), (0, 2)] * 2
EPS = [0.0, 0.01, 0.03, 0.1, 0.3, 1.0]
EPS_FEIN = [0.01, 0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 0.5, 0.7, 1.0]
NDRAW = 200


def kopf_orte(theta, verts=None, zentrum=(0.0, 0.0), versatz=(0.0, 0.0)):
    """Orte der drei Koepfe; verts: Ecken relativ zum Schwerpunkt bei theta=0."""
    if verts is None:
        verts = np.array([[R * math.cos(2 * math.pi * k / 3), R * math.sin(2 * math.pi * k / 3)] for k in range(3)])
    v = verts + np.array(versatz)
    c, s = np.cos(theta), np.sin(theta)
    x = zentrum[0] + np.outer(c, v[:, 0]) - np.outer(s, v[:, 1])
    y = zentrum[1] + np.outer(s, v[:, 0]) + np.outer(c, v[:, 1])
    return x, y


def zufallsfeld(r):
    """Glattes Zufallsfeld g mit |g| <= 1: 6 Moden, Wellenlaengen 2R..8R."""
    lam = r.uniform(2 * R, 8 * R, 6)
    ang = r.uniform(0, 2 * math.pi, 6)
    ph = r.uniform(0, 2 * math.pi, 6)
    c = r.uniform(0.2, 1.0, 6)
    c /= c.sum()
    kx, ky = 2 * math.pi / lam * np.cos(ang), 2 * math.pi / lam * np.sin(ang)

    def g(x, y):
        out = np.zeros_like(x)
        for j in range(6):
            out += c[j] * np.sin(kx[j] * x + ky[j] * y + ph[j])
        return out
    return g


def ereignisse(h):
    """h: Array (NTH,3) der Kopfhoehen. Liefert Liste (Winkel, Paar) der Vorzeichenwechsel."""
    ev = []
    for (a, b) in PAIRS:
        f = h[:, a] - h[:, b]
        f2 = np.roll(f, -1)
        idx = np.where(f * f2 < 0)[0]
        for i in idx:
            t = TH[i] + (TH[1] - TH[0]) * f[i] / (f[i] - f2[i])
            ev.append((t, (a, b)))
    ev.sort()
    return ev


def reduziere(word):
    """Benachbarte gleiche Paare zyklisch streichen (Kreuzung hin und zurueck)."""
    w = list(word)
    changed = True
    while changed and len(w) > 1:
        changed = False
        for i in range(len(w)):
            j = (i + 1) % len(w)
            if i != j and w[i] == w[j]:
                for k in sorted([i, j], reverse=True):
                    w.pop(k)
                changed = True
                break
    return w


def zyklisch_gleich(w, ref):
    if len(w) != len(ref):
        return False
    for seq in (ref, ref[::-1]):
        for sh in range(len(ref)):
            if w == seq[sh:] + seq[:sh]:
                return True
    return False


def auswerten(h):
    ev = ereignisse(h)
    word = [p for _, p in ev]
    n = len(ev)
    ok6 = (n == 6) and zyklisch_gleich(word, IDEAL_WORD)
    okred = zyklisch_gleich(reduziere(word), IDEAL_WORD)
    dev = np.nan
    if ok6:
        d = []
        for t, p in ev:
            x = (t - IDEAL[p]) % math.pi
            d.append(min(x, math.pi - x))
        dev = float(np.mean(d))
    return n, ok6, okred, dev


def stoerlauf(name, hoehen_fn, eps_list):
    print(f"\n[{name}]  eps | Anteil genau 6 richtig | Anteil reduziertes Wort richtig | Anzahl min/max | alle gerade | mittl. Winkelversatz (Grad)")
    schwelle = None
    res = {}
    for eps in eps_list:
        r = np.random.default_rng(SEED + int(round(eps * 1e4)))
        ns, ok, okr, devs = [], 0, 0, []
        for _ in range(NDRAW):
            n, o6, ored, dev = auswerten(hoehen_fn(eps, r))
            ns.append(n)
            ok += o6
            okr += ored
            if o6:
                devs.append(dev)
        gerade = all(n % 2 == 0 for n in ns)
        md = math.degrees(np.mean(devs)) if devs else float("nan")
        res[eps] = (ok / NDRAW, okr / NDRAW, min(ns), max(ns), gerade, md)
        print(f"  {eps:5.2f} | {ok / NDRAW:6.3f} | {okr / NDRAW:6.3f} | {min(ns)}/{max(ns)} | {gerade} | {md:8.4f}")
        if all(res[e][0] == 1.0 for e in res):
            schwelle = eps
    print(f"  Schwelle eps* (groesstes eps des Gitters, bis zu dem alle Ziehungen richtig sind): {schwelle}")
    return res, schwelle


def h_p1(eps, r):
    g = zufallsfeld(r)
    zen = r.uniform(-4 * R, 4 * R, 2)
    x, y = kopf_orte(TH, zentrum=zen)
    return y + eps * R * g(x, y)


def h_p2(eps, r):
    verts = np.array([[R * math.cos(2 * math.pi * k / 3), R * math.sin(2 * math.pi * k / 3)] for k in range(3)])
    rad = eps * R * np.sqrt(r.uniform(0, 1, 3))
    ang = r.uniform(0, 2 * math.pi, 3)
    verts = verts + np.stack([rad * np.cos(ang), rad * np.sin(ang)], axis=1)
    _, y = kopf_orte(TH, verts=verts)
    return y


def h_p3(eps, r):
    a = r.uniform(0, 2 * math.pi)
    _, y = kopf_orte(TH, versatz=(eps * R * math.cos(a), eps * R * math.sin(a)))
    return y


def h_p13(eps, r):
    g = zufallsfeld(r)
    a = r.uniform(0, 2 * math.pi)
    zen = r.uniform(-4 * R, 4 * R, 2)
    x, y = kopf_orte(TH, zentrum=zen, versatz=(eps * R * math.cos(a), eps * R * math.sin(a)))
    return y + eps * R * g(x, y)


def h_p12(eps, r):
    g = zufallsfeld(r)
    verts = np.array([[R * math.cos(2 * math.pi * k / 3), R * math.sin(2 * math.pi * k / 3)] for k in range(3)])
    rad = eps * R * np.sqrt(r.uniform(0, 1, 3))
    ang = r.uniform(0, 2 * math.pi, 3)
    verts = verts + np.stack([rad * np.cos(ang), rad * np.sin(ang)], axis=1)
    zen = r.uniform(-4 * R, 4 * R, 2)
    x, y = kopf_orte(TH, verts=verts, zentrum=zen)
    return y + eps * R * g(x, y)


print("k533: Test H309, Drei-Kopf-Maschine auf dem Spinorband")
print(f"Startwert {SEED}, {NTH} Winkelschritte je Umlauf, {NDRAW} Ziehungen je Punkt, R = 1, s = sqrt(3)")

# ---------------------------------------------------------------- Teil 0
print("\n=== Teil 0: Ausnahmelagen im Ideal und unter Stoerung (K0a, K0b) ===")
_, y0 = kopf_orte(TH)
ev0 = ereignisse(y0)
print("Ideal: Lagen (Grad, Paar):", [(round(math.degrees(t), 3), p) for t, p in ev0])
print("Ideal: Abstaende (Grad):", [round(math.degrees(ev0[(i + 1) % 6][0] - ev0[i][0]) % 360, 3) for i in range(6)])
r1, s1 = stoerlauf("P1 gekruemmte Linien", h_p1, EPS)
r2, s2 = stoerlauf("P2 ungleiche Koepfe (gerade Linien)", h_p2, EPS)
r3, s3 = stoerlauf("P3 versetztes Drehzentrum (gerade Linien)", h_p3, EPS)
print("\nFeineres Gitter zur Schwelle (Zusatz, nicht in der Vorab-Liste der eps):")
r1f, s1f = stoerlauf("P1 fein", h_p1, EPS_FEIN)
r12f, s12f = stoerlauf("P1+P2 zusammen, fein", h_p12, EPS_FEIN)
r13f, s13f = stoerlauf("P1+P3 zusammen, fein", h_p13, EPS_FEIN)
k0a = (r1[0.01][0] == 1.0 and r1[0.03][0] == 1.0 and r3[0.01][0] == 1.0 and r3[0.03][0] == 1.0
       and all(r1[e][4] and r1[e][2] >= 6 for e in EPS))
print(f"\nK0a erfuellt: {k0a}")
band = r1[0.1][5]
print(f"K0b: Idealisierungsfehler der Winkel bei eps = 0,1 (P1): {band:.3f} Grad; Trefferfenster Klasse 3 = ein Zehntel = {band / 10:.3f} Grad")
print("     Versatz je eps (P1, Grad):", {e: round(r1[e][5], 4) for e in EPS if not math.isnan(r1[e][5])})
print("     Verhaeltnis Versatz/eps (Grad je Einheit):", {e: round(r1[e][5] / e, 2) for e in EPS[1:] if not math.isnan(r1[e][5])})

# P5 Rauschen
print("\n[P5 Rauschen auf den Kopfhoehen]  eps | rohe Wechsel je Umlauf (Mittel) | Anteil Umlaeufe mit richtig dekodiertem Wort (Buendel < 30 Grad)")
for eps in EPS[1:]:
    r = np.random.default_rng(SEED + 500 + int(eps * 1e4))
    roh, ok = [], 0
    for _ in range(NDRAW):
        h = y0 + eps * R * r.standard_normal(y0.shape)
        ev = ereignisse(h)
        roh.append(len(ev))
        # buendeln: gleiche Paare innerhalb 30 Grad zusammenfassen, ungerade Buendel zaehlen als Lage
        word = []
        for p in PAIRS:
            ts = sorted(t for t, q in ev if q == p)
            cl = []
            for t in ts:
                if cl and t - cl[-1][-1] < math.pi / 6:
                    cl[-1].append(t)
                else:
                    cl.append([t])
            if len(cl) > 1 and (cl[0][0] + 2 * math.pi - cl[-1][-1]) < math.pi / 6:
                cl[0] = cl.pop() + cl[0]
            for c in cl:
                if len(c) % 2 == 1:
                    word.append((float(np.mean(c)), p))
        word.sort()
        ok += zyklisch_gleich([p for _, p in word], IDEAL_WORD)
    z = (math.sqrt(3) / 2) / (math.sqrt(2) * eps)
    print(f"  {eps:5.2f} | {np.mean(roh):9.1f} | {ok / NDRAW:6.3f} | Abstand Mitte zwischen zwei Lagen in Sigma: {z:7.2f}")

# P4 Raster mit ungleichen Abstaenden, und Zaehlung 2<->3 (Ka1)
print("\n=== Teil (a): Zaehlung 2 <-> 3 (Ka1) und Raster (P4) ===")
NT = 100000
th = np.linspace(0, 2 * math.pi, NT, endpoint=False) + 0.37 * 2 * math.pi / NT
_, yk = kopf_orte(th)
for nm, fn in (("ideal", None), ("P1 eps=0,1", h_p1), ("P2 eps=0,1", h_p2)):
    if fn is None:
        h = yk
    else:
        TH_alt = TH
        TH = th
        h = fn(0.1, np.random.default_rng(SEED + 7))
        TH = TH_alt
    wechsel = sum(int(np.sum((h[:, a] - h[:, b]) * np.roll(h[:, a] - h[:, b], -1) < 0)) for a, b in PAIRS)
    print(f"Kontinuum {nm}: Winkelschritte mit zwei Koepfen auf einer Linie {wechsel} von {NT} (Anteil {wechsel / NT:.1e}); drei Linien sonst")


def linienindex(y, a, xi):
    """Naechste Rasterlinie bei a*(m + xi_m)."""
    m0 = np.floor(y / a).astype(int)
    best = None
    bestd = None
    for dm in (-1, 0, 1, 2):
        m = m0 + dm
        pos = a * (m + xi[(m + 5000) % len(xi)])
        d = np.abs(y - pos)
        if best is None:
            best, bestd = m.copy(), d
        else:
            sel = d < bestd
            best[sel] = m[sel]
            bestd[sel] = d[sel]
    return best


print("Raster: a/s | eps(P4) | Anteil 1 Linie | 2 Linien | 3 Linien | Lagen richtig dekodiert (Anteil Zentren)")
for a_s in (0.5, 0.2, 0.1, 0.05, 0.01):
    for eps in (0.0, 0.1, 0.3):
        r = np.random.default_rng(SEED + 900 + int(a_s * 1000) + int(eps * 100))
        a = a_s * S
        cnt = np.zeros(4)
        ok = 0
        nz = 100
        for _ in range(nz):
            xi = eps * r.uniform(-1, 1, 20000)
            yc = r.uniform(0, 50 * a)
            idx = linienindex(yk[::20] + yc, a, xi)
            nd = np.array([len(set(row)) for row in idx])
            for q in (1, 2, 3):
                cnt[q] += np.sum(nd == q)
            # Dekodierung: an den sechs idealen Winkeln teilt genau das richtige Paar eine Linie
            good = True
            for p, t0 in IDEAL.items():
                for t in (t0, t0 + math.pi):
                    _, yy = kopf_orte(np.array([t]))
                    ii = linienindex(yy + yc, a, xi)[0]
                    good &= ii[p[0]] == ii[p[1]]
            ok += good
        tot = cnt.sum()
        print(f"  {a_s:5.2f} | {eps:4.2f} | {cnt[1] / tot:6.4f} | {cnt[2] / tot:6.4f} | {cnt[3] / tot:6.4f} | {ok / nz:5.2f}")

# A8 Rastertypen
print("\nA8 Rastertypen: Hoehe (Typ A, zwei Linien) = 1,5 R; Linienabstand Typ B (drei Linien) = (sqrt3/2) R; Verhaeltnis sqrt(3)")
print("  Naeherungsbrueche p/q fuer sqrt(3) und Restfehler |sqrt3 - p/q| (beide Typen zugleich nur naeherungsweise):")
for p, q in ((2, 1), (5, 3), (7, 4), (19, 11), (26, 15), (71, 41), (97, 56)):
    print(f"    {p}/{q}: {abs(math.sqrt(3) - p / q):.2e}")

# Rollen: Rastlagen und Linienzahl (Ka2, Ka3), Dreifaerbung (Kb2)
print("\n=== Rollen ohne Schlupf auf dem Dreiecksgitter ===")
E1 = np.array([1.0, 0.0]) * S
E2 = np.array([0.5, math.sqrt(3) / 2]) * S


def rollweg(nsteps, r):
    """Dreieck als drei Gitterpunkte (i,j); Rollen ueber die Kante gegenueber Kopf k = Spiegeln von Kopf k."""
    P = [np.array([0, 0]), np.array([1, 0]), np.array([0, 1])]
    weg = [tuple(map(tuple, P))]
    for _ in range(nsteps):
        k = r.integers(3)
        a, b = [q for q in range(3) if q != k]
        P = list(P)
        P[k] = P[a] + P[b] - P[k]
        weg.append(tuple(map(tuple, P)))
    return weg


def farbe(p):
    return (p[0] - p[1]) % 3


rr = np.random.default_rng(SEED + 1)
farb_ok, rueck, rueck_ok, zellen = True, 0, 0, set()
linien_A, linien_B = set(), set()
for _ in range(1000):
    weg = rollweg(int(rr.integers(20, 201)), rr)
    start = weg[0]
    for P in weg:
        farb_ok &= [farbe(P[k]) for k in range(3)] == [farbe(start[k]) for k in range(3)]
        zellen.add(frozenset(P))
        pts = [P[k][0] * E1 + P[k][1] * E2 for k in range(3)]
        linien_A.add(len({round(q[1], 6) for q in pts}))   # Linien parallel zu einer Kante (y = const)
        linien_B.add(len({round(q[0], 6) for q in pts}))   # Linien senkrecht zu einer Kante (x = const)
    for P in weg[1:]:
        if frozenset(P) == frozenset(start):
            rueck += 1
            rueck_ok += (P == start)
print(f"1000 Zufallswege (20..200 Schritte): Kopf k immer auf Farbe k: {farb_ok}")
print(f"  Rueckkehr auf das Startdreieck {rueck} mal, davon mit jedem Kopf auf seiner Ecke: {rueck_ok}")
print(f"  verschiedene besuchte Dreiecke insgesamt: {len(zellen)}")
print(f"  Linienzahl in den Rastlagen, Linien parallel zu einer Gitterkante (Typ A): {sorted(linien_A)}")
print(f"  Linienzahl in den Rastlagen, Linien senkrecht zu einer Gitterkante (Typ B): {sorted(linien_B)}")


def kegel_faerbbar(n, ringe=6):
    """Kegel aus n 60-Grad-Keilen des Dreiecksgitters; prueft Dreifaerbung der Ecken (= Koepfe wegunabhaengig)."""
    def vid(r, t):
        return (0, 0) if r == 0 else (r, t % (n * r))
    tris = []
    for w in range(n):
        tris.append((vid(0, 0), vid(1, w), vid(1, w + 1)))
        for r in range(1, ringe):
            for j in range(r + 1):
                tris.append((vid(r, w * r + j), vid(r + 1, w * (r + 1) + j), vid(r + 1, w * (r + 1) + j + 1)))
            for j in range(r):
                tris.append((vid(r, w * r + j), vid(r, w * r + j + 1), vid(r + 1, w * (r + 1) + j + 1)))
    col = {tris[0][0]: 0, tris[0][1]: 1, tris[0][2]: 2}
    changed = True
    while changed:
        changed = False
        for t in tris:
            known = [v for v in t if v in col]
            if len(known) == 3:
                if len({col[v] for v in t}) != 3:
                    return False
            elif len(known) == 2:
                if col[known[0]] == col[known[1]]:
                    return False
                v = [u for u in t if u not in col][0]
                col[v] = 3 - col[known[0]] - col[known[1]]
                changed = True
    return all(len({col[v] for v in t}) == 3 for t in tris)


print("P6 Kegel mit n Dreiecken um die Spitze: n | Koepfe wegunabhaengig (Dreifaerbung) | Spinorphase eines Umlaufs um die Spitze gegen flach, exp(i(n-6)pi/6)")
for n in range(3, 13):
    ph = (n - 6) * 30 % 360
    print(f"  n={n:2d} | {kegel_faerbbar(n)} | {ph:3d} Grad{'  (gleich flach)' if ph == 0 else ''}")

# ---------------------------------------------------------------- Teil (b)
print("\n=== Teil (b): Paket V ===")
print("Kb1: verschiedene besuchte Zellen (Linie, Zelle) nach n Umlaeufen; a = 0,1 s, Zellenlaenge = a, 360 Schritte je Umlauf")
a = 0.1 * S
th360 = np.linspace(0, 2 * math.pi, 360, endpoint=False)
for name, vorschub in (("reine Drehung", 0.0), ("Drehung mit Vorschub 3 s je Umlauf", 3 * S)):
    out = []
    seen = set()
    n_done = 0
    for n in (1, 10, 100, 1000):
        for u in range(n_done, n):
            x, y = kopf_orte(th360)
            x = x + vorschub * (u + th360[:, None] / (2 * math.pi))
            seen.update(zip(np.round(y / a).astype(int).ravel().tolist(), np.floor(x / a).astype(int).ravel().tolist()))
        n_done = n
        out.append((n, len(seen)))
    print(f"  {name}: {out}")
out = []
for n in (1, 10, 100, 1000):
    seen = set()
    P = [np.array([0, 0]), np.array([1, 0]), np.array([0, 1])]
    for stp in range(3 * n):
        seen.update(tuple(p) for p in P)
        k = min(range(3), key=lambda q: P[q][0] + 0.5 * P[q][1])  # hinterster Kopf klappt nach vorn
        a_, b_ = [q for q in range(3) if q != k]
        P[k] = P[a_] + P[b_] - P[k]
    out.append((n, len(seen)))
print(f"  Rollen laengs einer Linie (besuchte Gitterpunkte): {out}")

print("\nKb3 mit Vorschub auf gekruemmten Linien (P1): Anteil der Umlaeufe mit richtigem Wort, 5 Flaechen x 200 Umlaeufe, Vorschub 3 s je Umlauf")
for eps in EPS_FEIN:
    ok = tot = 0
    for fl in range(5):
        r = np.random.default_rng(SEED + 3000 + fl)
        g = zufallsfeld(r)
        for u in range(200):
            x, y = kopf_orte(TH, zentrum=(3 * S * u, 0.0))
            x = x + 3 * S * TH[:, None] / (2 * math.pi)
            n, o6, ored, _ = auswerten(y + eps * R * g(x, y))
            ok += o6
            tot += 1
    print(f"  eps={eps:4.2f}: {ok / tot:6.3f}")

# Kb4: die Faelle LL, LS, SL
print("\nKb4: Nachwirkung eines umgedrehten Bits (256 Regeln f(L1, L2, S_alt), 20 Zufallsbaender, N = 400, Bit bei Zelle 50 auf Linie A)")
N = 400


def lauf(case, rule, d, A, B):
    A = A.copy()
    B = B.copy()
    f = lambda l1, l2, s: (rule >> (4 * l1 + 2 * l2 + s)) & 1
    for x in range(N - d):
        if case == "LL":      # beide Lesekoepfe auf A (x, x+d), S schreibt auf B
            B[x] = f(A[x], A[x + d], B[x])
        elif case == "LS":    # Lesekopf voraus (x+d), S dahinter (x) auf A; zweiter Lesekopf auf B
            A[x] = f(A[x + d], B[x], A[x])
        elif case == "SL":    # S voraus (x+d), Lesekopf dahinter (x) auf A; zweiter Lesekopf auf B
            A[x + d] = f(A[x], B[x], A[x + d])
    return A, B


rb = np.random.default_rng(SEED + 4)
baender = [(rb.integers(0, 2, N), rb.integers(0, 2, N)) for _ in range(20)]
print("  Fall | d | Regeln mit Nachwirkung > d Zellen | Regeln mit Nachwirkung bis zum Bandende | groesste Reichweite bei den uebrigen")
kb4 = {}
for case in ("LL", "LS", "SL"):
    for d in (1, 2, 3, 5):
        n_gt, n_end, mx_rest = 0, 0, 0
        for rule in range(256):
            reich = 0
            for A, B in baender:
                A2 = A.copy()
                A2[50] ^= 1
                a1, b1 = lauf(case, rule, d, A, B)
                a2, b2 = lauf(case, rule, d, A2, B)
                diff = np.where((a1 != a2) | (b1 != b2))[0]
                diff = diff[diff != 50]
                if len(diff):
                    reich = max(reich, int(np.max(np.abs(diff - 50))))
            if reich > d:
                n_gt += 1
            if reich >= N - 50 - 2 * d - 1:
                n_end += 1
            else:
                mx_rest = max(mx_rest, reich)
        kb4[(case, d)] = (n_gt, n_end)
        print(f"  {case} | {d} | {n_gt:3d} | {n_end:3d} | {mx_rest}")

print("  Fall SL bei konstantem zweitem Eingang und konstantem Altband: groesste Periode der Zustandsfolge ueber alle Regeln und Starts")
for d in (1, 2, 3, 5):
    pmax = 0
    for rule in range(256):
        f = lambda l1, l2, s: (rule >> (4 * l1 + 2 * l2 + s)) & 1
        for bconst in (0, 1):
            for aconst in (0, 1):
                for start in range(2 ** d):
                    st = tuple((start >> i) & 1 for i in range(d))
                    seen = {}
                    t = 0
                    while st not in seen:
                        seen[st] = t
                        st = st[1:] + (f(st[0], bconst, aconst),)
                        t += 1
                    pmax = max(pmax, t - seen[st])
    print(f"    d={d}: groesste Periode {pmax} (Schranke 2^d = {2 ** d}, vorab d*2^d = {d * 2 ** d})")

# Kb5: Regel 110 aus Schritten "zwei lesen auf Linie m, einer schreibt auf Linie m+1"
print("\nKb5: Regel 110 mit Bitpaaren aus Dreikopf-Schritten (Fall LL ueber Linien hinweg)")


def r110(c):
    l, r_ = np.roll(c, 1), np.roll(c, -1)
    return ((110 >> (4 * l + 2 * c + r_)) & 1).astype(int)


def dreikopf(c0, T):
    W = len(c0)
    c = c0.copy()
    zeilen = [c.copy()]
    for m in range(T):
        neu = np.zeros(W, dtype=int)
        for x in range((m + 1) % 2, W + (m + 1) % 2, 2):     # Schreibkopf auf Linie m+1 bei x, Lesekoepfe auf Linie m bei x-1, x+1
            L1 = (c[(x - 1) % W], c[x % W])                   # Paar der Zelle x-1
            L2 = (c[(x + 1) % W], c[(x + 2) % W])             # Paar der Zelle x+1
            neu[x % W] = (110 >> (4 * L1[0] + 2 * L1[1] + L2[0])) & 1
            neu[(x + 1) % W] = (110 >> (4 * L1[1] + 2 * L2[0] + L2[1])) & 1
        c = neu
        zeilen.append(c.copy())
    return zeilen


rc = np.random.default_rng(SEED + 5)
for W in (64, 128):
    c0 = rc.integers(0, 2, W)
    z = dreikopf(c0, 64)
    c = c0.copy()
    gleich = True
    for m in range(64):
        c = r110(c)
        gleich &= bool(np.all(c == z[m + 1]))
    print(f"  Fenster W = {W}, 64 Schritte: Dreikopf-Maschine gleich direkter Regel 110 in allen Zellen: {gleich}")
gross = rc.integers(0, 2, 128)
klein = gross[32:96].copy()
T = 24
zg = dreikopf(gross, T)[-1][32:96]
zk = dreikopf(klein, T)[-1]
kegel = slice(T + 2, 64 - T - 2)
print(f"  Einschraenkung: grosses Fenster (128) auf kleines (64) nach {T} Schritten, Zellen im Abhaengigkeitskegel gleich: {bool(np.all(zg[kegel] == zk[kegel]))}"
      f"; ausserhalb des Kegels verschieden (erwartet): {bool(np.any(zg != zk))}")
print("\nEnde k533.")
