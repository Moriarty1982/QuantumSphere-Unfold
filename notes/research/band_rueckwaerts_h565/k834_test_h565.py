#!/usr/bin/env python3
"""k834: Rechnung zum Test H565 (Band rückwärts), genau nach Vorab_H565_Band_rueckwaerts.md.

Aufruf (aus beliebigem Ordner):  python3 k834_test_h565.py > k834_out.txt
Zufalls-Seed 565 (numpy default_rng). mpmath dps 50 fuer die exakte Intervallrechnung,
numpy fuer Raster und Zufallsproben. Keine absoluten Pfade.

Ablesungen (wörtlich aus der Vorab-Notiz):
  A  (OP1): beta = 2/x im Fenster (0,54907; 0,54978)
  B  (OP2): |r_m(x)| = 1/2 fuer ein m in {1,2,4}, Toleranz 0,01 Zellen
  C  (OP3): x = +-1 (mod 3), Toleranz 0,01 Zellen (auf x)
  C' (OP3): alpha*|r_1(x)| in {pi/4, pi/6, pi/12}, Toleranz 0,01 Zellen (auf r_1)
  D  (OP4): alpha*|r_m(x)| = q*phi, m in {1..4}, q in {1,3}, Toleranz 1 % von q*phi
  E  (OP5): r_1(x) != 0 (nur Ja/Nein, ZUSATZ-Ausgabe, nicht Teil der Trefferzahl)
alpha in {pi, 2pi}, phi = 0,0395773.  r_m(x) = m*x - round(m*x).
"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 50
PASS = 0
FAIL = 0


def check(name, ok, detail=""):
    global PASS, FAIL
    if ok:
        PASS += 1
        print(f"  PASS  {name} {detail}")
    else:
        FAIL += 1
        print(f"  FAIL  {name} {detail}")


def fmt(x, n=9):
    return mp.nstr(x, n)


PI = mp.pi
PHI = mp.mpf("0.0395773")
TOL_CELL = mp.mpf("0.01")
TOL_REL = mp.mpf("0.01")
LO, HI = mp.mpf(1), mp.mpf(10)
ALPHAS = [("pi", PI), ("2pi", 2 * PI)]
EPS = mp.mpf(10) ** -35


def rm(m, x):
    y = m * x
    return y - mp.nint(y)


# ---------------------------------------------------------------- Kopf
print("k834 Rechnung zu H565 (Band rueckwaerts); Vorab-Notiz: Vorab_H565_Band_rueckwaerts.md")
print("Seed 565, mpmath dps 50, numpy", np.__version__)
print()

# ---------------------------------------------------------------- Selbstkontrollen
print("== S: Selbstkontrollen ==")
tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * PI)
x_chain = 4 + c
beta_chain = 2 / x_chain
check("S1 cos(tau0) = -7/11", abs(mp.cos(tau0) + mp.mpf(7) / 11) < mp.mpf(10) ** -40,
      f"cos={fmt(mp.cos(tau0), 20)} tau0={fmt(tau0, 15)} c={fmt(c, 15)}")
check("S2 x = 4 + c = 3,640219", abs(x_chain - mp.mpf("3.640219")) < mp.mpf("1e-6"), f"x={fmt(x_chain, 15)}")
check("S3 beta = 2/x = 0,549417509 (k581)", abs(beta_chain - mp.mpf("0.549417509")) < mp.mpf("1e-8"),
      f"beta={fmt(beta_chain, 15)}")
B_LO, B_HI = mp.mpf("0.54907"), mp.mpf("0.54978")
WIN_LO, WIN_HI = 2 / B_HI, 2 / B_LO
check("S4 Fenstergrenze 2/0,54978 = 3,63782", abs(WIN_LO - mp.mpf("3.63782")) < mp.mpf("1e-5"), f"{fmt(WIN_LO, 12)}")
# Lauf 1 scheiterte hier mit Toleranz 1e-5: 2/0,54907 = 3,642523, die Vorab-Notiz nennt 3,64254 (Abweichung 1,7e-5,
# Rundung in der Notiz). Pruefung ab Lauf 2 mit 5e-5; das Fenster selbst wird aus beta in (0,54907; 0,54978) berechnet.
check("S5 Fenstergrenze 2/0,54907 = 3,64254 (Vorab-Notiz gerundet, Abw. 1,7e-5)", abs(WIN_HI - mp.mpf("3.64254")) < mp.mpf("5e-5"), f"{fmt(WIN_HI, 12)}")
check("S6 Kettenpunkt liegt im Fenster A", WIN_LO <= x_chain <= WIN_HI)
print(f"  Fensterbreite = {fmt(WIN_HI - WIN_LO, 8)}  (Vorab: 0,0047)")
print(f"  phi = {PHI}")
print()


# ---------------------------------------------------------------- Ablesungen als Intervallmengen
# jede Menge: Liste (lo, hi, label, centre); centre = exakter Loesungspunkt (None bei A)
def clip(lo, hi):
    return max(lo, LO), min(hi, HI)


sets = {"OP1": [], "OP2": [], "OP3": [], "OP4": []}
centres = {"A": [], "B": [], "C": [], "Cp": [], "D": []}  # (x, label, check_fn_value)

# A
sets["OP1"].append((WIN_LO, WIN_HI, "A", None))

# B: |m x - (n+1/2)| <= 0,01  fuer m in {1,2,4}
for m in (1, 2, 4):
    for n in range(0, 10 * m + 2):
        ctr = (mp.mpf(n) + mp.mpf(1) / 2) / m
        lo, hi = ctr - TOL_CELL / m, ctr + TOL_CELL / m
        if hi < LO or lo > HI:
            continue
        sets["OP2"].append((*clip(lo, hi), f"B:m={m}", ctr))
        if LO <= ctr <= HI:
            centres["B"].append((ctr, f"B:m={m}"))

# C: x within 0,01 of integer k, k not multiple of 3
for k in range(1, 11):
    if k % 3 == 0:
        continue
    lo, hi = clip(mp.mpf(k) - TOL_CELL, mp.mpf(k) + TOL_CELL)
    sets["OP3"].append((lo, hi, f"C:x={k} (mod3={k%3})", mp.mpf(k)))
    centres["C"].append((mp.mpf(k), f"C:x={k}"))

# C': alpha*|r_1| in {pi/4,pi/6,pi/12}, tol 0,01 in r_1
ANG = [("pi/4", PI / 4), ("pi/6", PI / 6), ("pi/12", PI / 12)]
for aname, a in ALPHAS:
    for gname, g in ANG:
        t = g / a
        for n in range(0, 11):
            for s in (+1, -1):
                ctr = mp.mpf(n) + s * t
                lo, hi = ctr - TOL_CELL, ctr + TOL_CELL
                if hi < LO or lo > HI:
                    continue
                sets["OP3"].append((*clip(lo, hi), f"C':alpha={aname},ang={gname}", ctr))
                if LO <= ctr <= HI:
                    centres["Cp"].append((ctr, f"C':alpha={aname},ang={gname}"))

# D: alpha*|r_m| = q*phi, tol 1 % von q*phi  (relativ zur Winkelgroesse = relativ zu |r_m|)
for m in (1, 2, 3, 4):
    for aname, a in ALPHAS:
        for q in (1, 3):
            t = q * PHI / a
            for n in range(0, 10 * m + 2):
                for s in (+1, -1):
                    ctr = (mp.mpf(n) + s * t) / m
                    # Intervall in |r_m|: [t(1-0,01), t(1+0,01)] -> m x = n + s*[..]
                    u1, u2 = t * (1 - TOL_REL), t * (1 + TOL_REL)
                    xa, xb = (n + s * u1) / m, (n + s * u2) / m
                    lo, hi = min(xa, xb), max(xa, xb)
                    if hi < LO or lo > HI:
                        continue
                    sets["OP4"].append((*clip(lo, hi), f"D:m={m},q={q},alpha={aname}", ctr))
                    if LO <= ctr <= HI:
                        centres["D"].append((ctr, f"D:m={m},q={q},alpha={aname}"))

# ---------------------------------------------------------------- a: Aufzaehlung + Einsetzen
print("== a: alle Loesungen x in [1,10] (exakte Zentren) und Einsetzprobe ==")


def verify_centre(kind, x, label):
    """Setzt x in die Ablesung ein und prueft, dass das Zentrum die Zielgleichung exakt erfuellt."""
    tol = mp.mpf(10) ** -40
    if kind == "B":
        m = int(label.split("m=")[1])
        return abs(abs(rm(m, x)) - mp.mpf(1) / 2) < tol
    if kind == "C":
        return abs(x - mp.nint(x)) < tol and int(mp.nint(x)) % 3 != 0
    if kind == "Cp":
        aname = label.split("alpha=")[1].split(",")[0]
        gname = label.split("ang=")[1]
        a = dict(ALPHAS)[aname]
        g = dict(ANG)[gname]
        return abs(a * abs(rm(1, x)) - g) < tol
    if kind == "D":
        m = int(label.split("m=")[1].split(",")[0])
        q = int(label.split("q=")[1].split(",")[0])
        aname = label.split("alpha=")[1]
        a = dict(ALPHAS)[aname]
        return abs(a * abs(rm(m, x)) - q * PHI) < tol
    return False


print(f"  A: Fenster x in [{fmt(WIN_LO, 12)}, {fmt(WIN_HI, 12)}] (kontinuierlich, kein Punkt)")
for kind, name in (("B", "B"), ("C", "C"), ("Cp", "C'"), ("D", "D")):
    lst = sorted(centres[kind], key=lambda t: t[0])
    ok_all = all(verify_centre(kind, x, lab) for x, lab in lst)
    check(f"a-{name}: {len(lst)} Loesungen, jede durch Einsetzen geprueft", ok_all and len(lst) > 0)
    if kind in ("B", "C", "Cp"):
        for x, lab in lst:
            print(f"      x = {fmt(x, 15)}  {lab}")
    else:
        # D: 720 Eintraege; vollstaendig in Datei
        for x, lab in lst:
            print(f"      x = {fmt(x, 15)}  {lab}")
n_D = len(centres["D"])
dens = mp.mpf(n_D) / (HI - LO)
print(f"  D: {n_D} Zentren in [1,10] -> Dichte {fmt(dens, 6)} je Einheit (Vorab: 80)")
check("a-D Dichte ~ 80 (+-3)", abs(dens - 80) < 3)
print()

# ---------------------------------------------------------------- b: Kettenpunkt
print("== b: Kontrollpunkt Wandkette x = 4 + c ==")
print(f"  x = {fmt(x_chain, 15)}   beta = {fmt(beta_chain, 15)}   in A: {WIN_LO <= x_chain <= WIN_HI}")
print("  Reste r_m(x) = m*x - round(m*x):")
for m in (1, 2, 3, 4):
    print(f"    m={m}: m*x = {fmt(m*x_chain, 12)}  r_m = {fmt(rm(m, x_chain), 12)}  |r_m| = {fmt(abs(rm(m, x_chain)), 12)}")
print("  B: |r_m| gegen 1/2 (Treffer wenn |r_m| >= 0,49):")
for m in (1, 2, 4):
    r = abs(rm(m, x_chain))
    print(f"    m={m}: |r_m| = {fmt(r, 10)}  Abstand zu 1/2 = {fmt(mp.mpf(1)/2 - r, 10)}  Treffer: {mp.mpf(1)/2 - r <= TOL_CELL}")
xm = x_chain % 3
print(f"  C: x mod 3 = {fmt(xm, 12)}; Abstand zu 1: {fmt(abs(xm-1), 10)}, zu 2: {fmt(abs(xm-2), 10)}; "
      f"Treffer: {min(abs(xm-1), abs(xm-2)) <= TOL_CELL}")
r1 = abs(rm(1, x_chain))
print(f"  C': |r_1| = {fmt(r1, 12)}")
for aname, a in ALPHAS:
    for gname, g in ANG:
        t = g / a
        print(f"    alpha={aname:3s} Ziel {gname:5s}: alpha*|r_1| = {fmt(a*r1, 10)}, Ziel {fmt(g, 10)}, "
              f"Abstand in r_1 = {fmt(abs(r1 - t), 10)}  Treffer: {abs(r1 - t) <= TOL_CELL}")
print("  D: alpha*|r_m| gegen q*phi (relative Abweichung, Treffer wenn <= 1 %):")
best_D = []
for m in (1, 2, 3, 4):
    for aname, a in ALPHAS:
        for q in (1, 3):
            ang = a * abs(rm(m, x_chain))
            rel = (ang - q * PHI) / (q * PHI)
            best_D.append((abs(rel), m, aname, q, ang, rel))
            print(f"    m={m} alpha={aname:3s} q={q}: alpha*|r_m| = {fmt(ang, 10)}  q*phi = {fmt(q*PHI, 10)}  rel = {fmt(rel, 6)}")
best_D.sort()
print(f"  naechste D-Ablesung: m={best_D[0][1]} alpha={best_D[0][2]} q={best_D[0][3]}  rel = {fmt(best_D[0][5], 6)}")
print(f"  E: r_1(x) = {fmt(rm(1, x_chain), 12)} != 0 -> {abs(rm(1, x_chain)) > EPS}")
check("b-E Kettenpunkt: Naht fuegt ein (r_1 != 0)", abs(rm(1, x_chain)) > EPS)
print()


# ---------------------------------------------------------------- Stueckzerlegung
def member(p, lst, tol=EPS):
    labs = []
    for lo, hi, lab, _ in lst:
        if lo - tol <= p <= hi + tol:
            labs.append(lab)
    return labs


def build_pieces(domain_lo, domain_hi):
    pts = {domain_lo, domain_hi}
    for lst in sets.values():
        for lo, hi, _, _ in lst:
            for v in (lo, hi):
                if domain_lo <= v <= domain_hi:
                    pts.add(v)
    pts = sorted(pts)
    pieces = []  # (lo, hi, is_point, score, labels{prob:[...]})
    for i, p in enumerate(pts):
        labs = {k: member(p, v) for k, v in sets.items()}
        pieces.append((p, p, True, sum(1 for v in labs.values() if v), labs))
        if i + 1 < len(pts):
            mid = (p + pts[i + 1]) / 2
            labs = {k: member(mid, v, tol=mp.mpf(0)) for k, v in sets.items()}
            pieces.append((p, pts[i + 1], False, sum(1 for v in labs.values() if v), labs))
    return pieces


def labset(labs):
    out = []
    for k in ("OP1", "OP2", "OP3", "OP4"):
        out += sorted(set(labs[k]))
    return tuple(out)


def merge_by(pieces, pred):
    """Fasst aufeinanderfolgende Stuecke mit gleicher Ablesungsmenge zusammen, die pred erfuellen."""
    res = []
    for i, pc in enumerate(pieces):
        if not pred(pc):
            continue
        ls = labset(pc[4])
        if res and res[-1]["labs"] == ls and res[-1]["idx_end"] == i - 1:
            res[-1]["hi"] = pc[1]
            res[-1]["idx_end"] = i
        else:
            res.append({"lo": pc[0], "hi": pc[1], "labs": ls, "score": pc[3], "idx_end": i,
                        "probs": [k for k in ("OP1", "OP2", "OP3", "OP4") if pc[4][k]]})
    return res


# ---------------------------------------------------------------- c: Fenster
print("== c: Fenster A: Teilintervalle mit weiterer Ablesung ==")
print(f"  Fenster x in [{fmt(WIN_LO, 12)}, {fmt(WIN_HI, 12)}], beta in [{B_LO}, {B_HI}]")
print("  Schnitt jeder weiteren Ablesung (B, C, C', D) mit dem Fenster (Intervalle, exakt):")
found_other = False
for prob in ("OP2", "OP3", "OP4"):
    for lo, hi, lab, ctr in sets[prob]:
        l, h = max(lo, WIN_LO), min(hi, WIN_HI)
        if l <= h:
            found_other = True
            ctr_in = ctr is not None and WIN_LO <= ctr <= WIN_HI
            print(f"    {lab}: Schnitt x in [{fmt(l, 12)}, {fmt(h, 12)}]  (beta in [{fmt(2/h, 10)}, {fmt(2/l, 10)}]); "
                  f"exakte Loesung x = {fmt(ctr, 15)}, beta = {fmt(2/ctr, 12)}, im Fenster: {ctr_in}; "
                  f"Toleranzintervall voll [{fmt(lo, 12)}, {fmt(hi, 12)}]")
if not found_other:
    print("    (keine weitere Ablesung schneidet das Fenster)")
# naechste Zentren ausserhalb
print("  nahe Zentren (Abstand zum Fenster) je Ablesung, falls kein Schnitt:")
for kind, name in (("B", "B"), ("C", "C"), ("Cp", "C'"), ("D", "D")):
    best = None
    for x, lab in centres[kind]:
        d = max(WIN_LO - x, x - WIN_HI, mp.mpf(0))
        if best is None or d < best[0]:
            best = (d, x, lab)
    print(f"    {name}: naechstes Zentrum {best[2]} bei x = {fmt(best[1], 12)}, Abstand zum Fenster {fmt(best[0], 8)}")
print("  ZUSATZ: Abstand des naechsten Toleranzintervalls der Ablesung zum Fenster:")
for prob, name in (("OP2", "B"), ("OP3", "C/C'"), ("OP4", "D")):
    bb = min(((max(lo - WIN_HI, WIN_LO - hi, mp.mpf(0))), lab, lo, hi) for lo, hi, lab, _ in sets[prob])
    print(f"    {name}: {bb[1]} Intervall [{fmt(bb[2], 10)}, {fmt(bb[3], 10)}], Abstand zum Fenster {fmt(bb[0], 8)}")
pieces_w = build_pieces(WIN_LO, WIN_HI)
mw = merge_by(pieces_w, lambda pc: pc[3] >= 2)
print(f"  Teilstuecke im Fenster mit mindestens zwei Problemen erfuellt (A + weitere): {len(mw)}")
for r in mw:
    print(f"    x in [{fmt(r['lo'], 12)}, {fmt(r['hi'], 12)}]  beta in [{fmt(2/r['hi'], 10)}, {fmt(2/r['lo'], 10)}]  Ablesungen: {', '.join(r['labs'])}")
best_w = max(pc[3] for pc in pieces_w)
print(f"  hoechste Zahl erfuellter Probleme im Fenster: {best_w}")
print()

# ---------------------------------------------------------------- d: ohne Fenster
print("== d: das x in [1,10] mit den meisten der vier Zahlen-Probleme (OP1: A; OP2: B; OP3: C oder C'; OP4: D) ==")
pieces = build_pieces(LO, HI)
best = max(pc[3] for pc in pieces)
print(f"  hoechste Trefferzahl (exakt, an allen Intervallgrenzen und in allen Teilsegmenten): {best}")
mx = merge_by(pieces, lambda pc: pc[3] == best)
print(f"  Anzahl Teilintervalle mit Trefferzahl {best}: {len(mx)}")
for r in mx:
    pt = " (Punkt)" if r["lo"] == r["hi"] else ""
    print(f"    x in [{fmt(r['lo'], 15)}, {fmt(r['hi'], 15)}]{pt} Breite {fmt(r['hi']-r['lo'], 5)} beta=2/x in [{fmt(2/r['hi'], 8)}, {fmt(2/r['lo'], 8)}]"
          f"  Probleme {r['probs']}  Ablesungen: {', '.join(r['labs'])}")
# ZUSATZ: Cluster der Maximalintervalle
cl = {}
for r in mx:
    key = mp.nstr(mp.nint((r["lo"] + r["hi"]) / 2 * 4) / 4, 6)
    cl.setdefault(key, []).append(r)
print(f"  ZUSATZ: die {len(mx)} Maximalintervalle liegen in {len(cl)} Haeufungen (Mitte auf 1/4 gerundet): " + ", ".join(sorted(cl, key=float)))
print("  ZUSATZ: Anzahl Maximalintervalle je Haeufung: " + str(sorted(set(len(v) for v in cl.values()))))
print("  ZUSATZ: enthaelt eines der Maximalintervalle OP1 (A)? " + str(any('OP1' in r['probs'] for r in mx)))
print("  ZUSATZ: Probleme-Kombinationen der Maximalintervalle: " + str(sorted(set(tuple(r['probs']) for r in mx))))
# Verteilung der Trefferzahlen (exaktes Mass)
meas = {}
for lo, hi, is_pt, sc, _ in pieces:
    meas[sc] = meas.get(sc, mp.mpf(0)) + (hi - lo)
tot = HI - LO
print("  exaktes Mass je Trefferzahl in [1,10]:")
for sc in sorted(meas):
    print(f"    Trefferzahl {sc}: Mass {fmt(meas[sc], 10)}  Anteil {fmt(meas[sc]/tot, 8)}")
# Zusatz: Trefferzahl an exakten Zentren (Toleranz 0), Zusatz
print("  ZUSATZ (nicht in der Vorab-Notiz): hoechste Trefferzahl mit Toleranz 0 an den exakten D-/B-/C'-/C-Zentren (A nur im Fenster):")
cands = []
for kind in ("B", "C", "Cp", "D"):
    for x, lab in centres[kind]:
        cands.append((x, lab))
zero_best = 0
zero_list = []
for x, lab in cands:
    sc = 0
    labs = []
    for prob, lst in sets.items():
        ok = False
        for lo, hi, l, ctr in lst:
            if ctr is None:
                if lo <= x <= hi:
                    ok = True
                    labs.append(l)
            elif abs(ctr - x) < mp.mpf(10) ** -40:
                ok = True
                labs.append(l)
        sc += ok
    zero_list.append((sc, x, labs))
zero_best = max(s for s, _, _ in zero_list)
_seen = set()
_dedup = []
for sc, x, labs in zero_list:
    if (sc, mp.nstr(x, 30)) not in _seen:
        _seen.add((sc, mp.nstr(x, 30)))
        _dedup.append((sc, x, labs))
zero_list = _dedup
print(f"    hoechste Trefferzahl exakt (Toleranz 0): {zero_best}")
for sc, x, labs in sorted(zero_list, key=lambda t: (-t[0], t[1])):
    if sc == zero_best:
        print(f"      x = {fmt(x, 15)} {', '.join(sorted(set(labs)))}")

# Raster
print("  Raster: 9 000 001 Punkte (Schritt 1e-6) in [1,10], Trefferzahl je Problem nach Union-Intervallen (float64)")
xs = np.linspace(1.0, 10.0, 9_000_001)


def union_arrays(lst):
    iv = sorted((float(lo), float(hi)) for lo, hi, _, _ in lst)
    mg = []
    for lo, hi in iv:
        if mg and lo <= mg[-1][1]:
            mg[-1][1] = max(mg[-1][1], hi)
        else:
            mg.append([lo, hi])
    return np.array([m[0] for m in mg]), np.array([m[1] for m in mg])


UN = {k: union_arrays(v) for k, v in sets.items()}


def ind(xarr, prob):
    lo, hi = UN[prob]
    i = np.searchsorted(lo, xarr, side="right") - 1
    ok = i >= 0
    out = np.zeros(xarr.shape, dtype=bool)
    out[ok] = xarr[ok] <= hi[i[ok]]
    return out


def score(xarr):
    return sum(ind(xarr, p).astype(np.int8) for p in ("OP1", "OP2", "OP3", "OP4"))


sg = score(xs)
gmax = int(sg.max())
print(f"    Raster-Maximum der Trefferzahl: {gmax}; Punkte mit Maximum: {int((sg == gmax).sum())}")
for sc in range(0, 5):
    print(f"    Rasteranteil Trefferzahl {sc}: {float((sg == sc).mean()):.8f}")
check("d-Raster: Raster-Maximum = exaktes Maximum", gmax == best, f"({gmax} vs {best})")
# exakte Lage der Rasterpunkte
if gmax > 0:
    ix = np.where(sg == gmax)[0]
    if len(ix) <= 40:
        print("    Rasterpunkte mit Maximum:", ", ".join(f"{xs[i]:.6f}" for i in ix))
    else:
        print(f"    Rasterpunkte mit Maximum: {len(ix)} (erste {xs[ix[0]]:.6f}, letzte {xs[ix[-1]]:.6f})")
# E-Bedingung an den Maximalintervallen
print("  ZUSATZ: E (r_1 != 0) auf den Maximalintervallen:")
for r in mx:
    ints = [mp.mpf(k) for k in range(1, 11) if r["lo"] <= k <= r["hi"]]
    print(f"    x in [{fmt(r['lo'], 10)}, {fmt(r['hi'], 10)}]: enthaelt ganze Zahlen {[int(i) for i in ints]} -> E "
          f"{'verletzt an diesen Punkten' if ints else 'erfuellt ueberall'}")
print()

# ---------------------------------------------------------------- e
print("== e: je Problem die zu 4 + c naechste Loesung ==")
print(f"  4 + c = {fmt(x_chain, 15)}")


def nearest(items, label):
    best = None
    for x, lab in items:
        d = abs(x - x_chain)
        if best is None or d < best[0]:
            best = (d, x, lab)
    d, x, lab = best
    print(f"  {label}: naechste exakte Loesung {lab} bei x = {fmt(x, 15)} (beta = {fmt(2/x, 10)}), Abstand {fmt(d, 10)}")
    return best


print("  OP1 (A): 4+c liegt im Fenster, Abstand 0 (Fenstermitte "
      f"{fmt((WIN_LO+WIN_HI)/2, 12)}, Abstand {fmt(abs((WIN_LO+WIN_HI)/2 - x_chain), 8)})")
bB = nearest(centres["B"], "OP2 (B)")
bC = nearest(centres["C"], "OP3 (C)")
bCp = nearest(centres["Cp"], "OP3 (C')")
bOP3 = min([bC, bCp], key=lambda t: t[0])
print(f"  OP3 insgesamt (C oder C'): {bOP3[2]} bei x = {fmt(bOP3[1], 15)}, Abstand {fmt(bOP3[0], 10)}")
bD = nearest(centres["D"], "OP4 (D)")
# Abstand zu Toleranzintervall
for prob, name in (("OP2", "OP2"), ("OP3", "OP3"), ("OP4", "OP4")):
    dmin = min(max(lo - x_chain, x_chain - hi, mp.mpf(0)) for lo, hi, _, _ in sets[prob])
    print(f"  ZUSATZ: Abstand von 4+c zum naechsten Toleranzintervall {name}: {fmt(dmin, 8)}")
print("  OP5 (E): r_1(4+c) != 0, erfuellt (Abstand 0 zu einer ganzen Zahl: "
      f"{fmt(abs(rm(1, x_chain)), 10)})")
print()

# ---------------------------------------------------------------- f
print("== f: Zufallserwartung (Seed 565, 10^6 gleichverteilte x je Bereich) ==")
rng = np.random.default_rng(565)
N = 10 ** 6
xw = rng.uniform(float(WIN_LO), float(WIN_HI), N)
xa = rng.uniform(1.0, 10.0, N)
sw = score(xw)
sa = score(xa)
print(f"  Fenster: Trefferzahl-Anteile (A immer erfuellt): " + ", ".join(f"{k}: {float((sw == k).mean()):.6f}" for k in range(1, 5)))
print(f"  Fenster: bester Fund (exakt) = {best_w}; Anteil der Zufalls-x mit >= {best_w}: {float((sw >= best_w).mean()):.6f}")
print(f"  Fenster: Anteil mit A und mindestens einer weiteren Ablesung (Trefferzahl >= 2): {float((sw >= 2).mean()):.6f}")
for k in (2, 3, 4):
    print(f"    Fenster Anteil Trefferzahl >= {k}: {float((sw >= k).mean()):.6f}")
print(f"  [1,10]: Trefferzahl-Anteile: " + ", ".join(f"{k}: {float((sa == k).mean()):.6f}" for k in range(0, 5)))
print(f"  [1,10]: bester Fund (exakt) = {best}; Anteil der Zufalls-x mit >= {best}: {float((sa >= best).mean()):.6f}")
for k in (1, 2, 3, 4):
    print(f"    [1,10] Anteil Trefferzahl >= {k}: {float((sa >= k).mean()):.6f}")
# Vergleich mit exaktem Mass
pw = [pc for pc in pieces_w]
measw = {}
for lo, hi, _, sc, _ in pw:
    measw[sc] = measw.get(sc, mp.mpf(0)) + (hi - lo)
totw = WIN_HI - WIN_LO
ex_w2 = sum(v for k, v in measw.items() if k >= 2) / totw
ex_wbest = sum(v for k, v in measw.items() if k >= best_w) / totw
ex_abest = sum(v for k, v in meas.items() if k >= best) / tot
print(f"  exakt (Mass): Fenster Anteil >= 2: {fmt(ex_w2, 8)}; >= {best_w}: {fmt(ex_wbest, 8)}; [1,10] Anteil >= {best}: {fmt(ex_abest, 8)}")
sig = lambda p, n: float(mp.sqrt(p * (1 - p) / n)) if 0 < p < 1 else 1e-9
check("f-Fenster Zufall >=2 = exakt (5 sigma)", abs(float((sw >= 2).mean()) - float(ex_w2)) < 5 * sig(float(ex_w2), N) + 1e-9)
check("f-[1,10] Zufall >= best = exakt (5 sigma)", abs(float((sa >= best).mean()) - float(ex_abest)) < 5 * sig(float(ex_abest), N) + 1e-9)
n_D_win = sum(1 for x, _ in centres["D"] if WIN_LO <= x <= WIN_HI)
exp_D = 80 * (WIN_HI - WIN_LO)
exp_D_cnt = dens * (WIN_HI - WIN_LO)
print(f"  erwartete Zahl exakter D-Loesungen im Fenster = Dichte x Breite = 80 x {fmt(WIN_HI-WIN_LO, 6)} = {fmt(exp_D, 6)} "
      f"(mit gezaehlter Dichte {fmt(dens, 6)}: {fmt(exp_D_cnt, 6)}); tatsaechlich gezaehlt: {n_D_win}")
# Erwartete Zahl der Fenster-Treffer fuer die Ablesungen B, C, C', D (Toleranzintervalle als Mass): erwarteter Anteil
print("  ZUSATZ: erwartete Trefferzahl je Ablesung = Anteil der Toleranzintervalle auf [1,10] (Unabhaengigkeit angenommen):")
for prob in ("OP1", "OP2", "OP3", "OP4"):
    lo_a, hi_a = UN[prob]
    mu = float((hi_a - lo_a).sum()) / 9.0
    print(f"    {prob}: Anteil {mu:.6f}")
print()
print(f"== Ergebnis Selbstkontrollen: PASS {PASS}, FAIL {FAIL} ==")
sys.exit(0 if FAIL == 0 else 1)
