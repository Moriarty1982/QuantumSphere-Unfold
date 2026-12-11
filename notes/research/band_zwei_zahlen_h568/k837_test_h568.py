#!/usr/bin/env python3
"""k837: Rechnung zum Test H568 (Band rueckwaerts, zwei freie Zahlen), genau nach Vorab_H568_Band_zwei_Zahlen.md.

Aufruf:  python3 k837_test_h568.py > k837_out.txt      (keine absoluten Pfade)
Saat 568 (numpy default_rng). Alle Gleichungen in Dist-Form: |r_m(x)| = dist(m x, Z), |v_m| = dist(m x + h, Z);
das ist stetig (kein Sprung des Faltens), alle Wurzeln werden exakt aus den linearen Stuecken berechnet
(x = (k +- t - b)/a) und bei den echten Zielwerten zusaetzlich per Vorzeichenwechsel + brentq gegengerechnet.

Gewaehlte Lesarten (Vorab-Notiz mehrdeutig):
 L1 V1 (C',D) zaehlt jede Wurzel von theta*dist(m'x)=q*phi*dist(x) mit alpha=theta/dist(x) in (0,2pi]; (B,*) in V1 hat x aus B
    (x=(n+-S_B)/m), alpha aus C' bzw. D (zulaessig wenn in (0,2pi]).
 L2 V2: alpha in {pi,2pi}; Versatz v_1 = +-theta/alpha (beide Vorzeichen, bei C'); in (B,*) wird h aus B eliminiert
    (h = +-S_B - m x mod 1, bei S_B=1/2 nur ein h); je diskrete Wahl (alpha, Vorzeichen, theta, q, m, m') einzeln gezaehlt.
 L3 n3 einer Variante = Summe ueber die drei Paare. F4 ueber m (B) und (q,m') (D) mit Minimum innerhalb von d_B bzw. d_D
    (gleich dem Minimum von max ueber alle diskreten Wahlen, da B und D unabhaengig gewaehlt werden).
 L4 F4-Minimierung: Gitter N Punkte + dreimal die besten drei Punkte mit 4 Zoomrunden (je 1001 Punkte, +-1 Zelle).
 L5 Zufallssaetze: Mitte c ~ U[1,10], Fensterbreite wie echt, phi' log-gleichverteilt [0,01;0,1], 3 theta' ~ U(0,pi/2),
    S_B' ~ U(0,1/2]; Reihenfolge der Ziehungen: c, phi', theta'(2000x3), S_B'.
"""
import math
import sys
import time
import numpy as np
import mpmath as mp
from scipy.optimize import brentq

mp.mp.dps = 40
PASS = 0
FAIL = 0
PI = math.pi


def check(name, ok, detail=""):
    global PASS, FAIL
    if ok:
        PASS += 1
        print(f"  PASS  {name} {detail}")
    else:
        FAIL += 1
        print(f"  FAIL  {name} {detail}")


def dist(y):
    return np.abs(y - np.rint(y))


LO, HI = 3.6378188, 3.6425228
PHI = 0.0395773
THETAS = [PI / 4, PI / 6, PI / 12]
THN = ["pi/4", "pi/6", "pi/12"]
MB = (1, 2, 4)
QS = (1, 3)
MP = (1, 2, 3, 4)
ALP = [("pi", PI), ("2pi", 2 * PI)]


class T:
    def __init__(self, lo, hi, phi, thetas, sb):
        self.lo, self.hi, self.phi, self.thetas, self.sb = lo, hi, phi, list(thetas), sb


T_REAL = T(LO, HI, PHI, THETAS, 0.5)


# ---------------------------------------------------------------- Fehlmasse
def f_v1(X, t, theta, det=False):
    r1 = dist(X)
    with np.errstate(divide="ignore", invalid="ignore"):
        alpha = theta / r1
        ok = (r1 > 0) & (alpha <= 2 * PI)
        dBs = [np.abs(dist(m * X) - t.sb) for m in MB]
        dDs = [np.abs(dist(mm * X) - q * t.phi * r1 / theta) for q in QS for mm in MP]
        dB = np.min(dBs, axis=0)
        dD = np.min(dDs, axis=0)
        f = np.where(ok, np.maximum(dB, dD), np.inf)
    if det:
        iB = int(np.argmin(dBs)); iD = int(np.argmin(dDs))
        qm = [(q, mm) for q in QS for mm in MP][iD]
        return dict(f=float(f), dB=float(dB), dD=float(dD), m=MB[iB], q=qm[0], mp=qm[1], alpha=float(alpha))
    return f


def f_v2(X, t, theta, alpha, sigma, det=False):
    b = sigma * theta / alpha
    v = {m: dist((m - 1) * X + b) for m in set(MB) | set(MP)}
    dBs = [np.abs(v[m] - t.sb) for m in MB]
    dDs = [np.abs(v[mm] - q * t.phi / alpha) for q in QS for mm in MP]
    dB = np.min(dBs, axis=0)
    dD = np.min(dDs, axis=0)
    f = np.maximum(dB, dD)
    if det:
        iB = int(np.argmin(dBs)); iD = int(np.argmin(dDs))
        qm = [(q, mm) for q in QS for mm in MP][iD]
        h = (b - float(X)) % 1.0
        return dict(f=float(f), dB=float(dB), dD=float(dD), m=MB[iB], q=qm[0], mp=qm[1], h=h)
    return f


def minimize(f, lo, hi, N):
    X = np.linspace(lo, hi, N)
    F = f(X)
    if not np.isfinite(F).any():
        return math.inf, None
    k = min(3, N)
    idx = np.argsort(F)[:k]
    best = (float(F[idx[0]]), float(X[idx[0]]))
    cx = X[idx]
    dx = (hi - lo) / (N - 1)
    sub = np.linspace(-dx, dx, 1001)
    for _ in range(4):
        W = np.clip(cx[:, None] + sub[None, :], lo, hi).ravel()
        FW = f(W)
        j = np.argsort(FW)[:3]
        if FW[j[0]] < best[0]:
            best = (float(FW[j[0]]), float(W[j[0]]))
        cx = W[j]
        dx = dx / 500.0
        sub = np.linspace(-dx, dx, 1001)
    return best


def f4_all(t, N):
    """F4 je Variante: Liste aller Kurven und Bestwert."""
    out1, out2 = [], []
    for ti, th in zip(THN, t.thetas):
        fv, xv = minimize(lambda X: f_v1(X, t, th), t.lo, t.hi, N)
        out1.append((fv, xv, ti, th))
    for ti, th in zip(THN, t.thetas):
        for an, al in ALP:
            for sg in (+1, -1):
                fv, xv = minimize(lambda X: f_v2(X, t, th, al, sg), t.lo, t.hi, N)
                out2.append((fv, xv, ti, th, an, al, sg))
    return min(out1, key=lambda r: r[0]), min(out2, key=lambda r: r[0]), out1, out2


# ---------------------------------------------------------------- exakte Wurzeln
def roots_dist(a, b, tt, lo, hi):
    """Alle x in [lo,hi] mit dist(a x + b, Z) = tt (a ganzzahlig != 0, 0 <= tt <= 1/2)."""
    if a == 0 or tt < 0 or tt > 0.5:
        return []
    y1, y2 = a * lo + b, a * hi + b
    ylo, yhi = min(y1, y2), max(y1, y2)
    out = set()
    for k in range(math.floor(ylo - tt) - 1, math.ceil(yhi + tt) + 2):
        for s in (1, -1):
            x = (k + s * tt - b) / a
            if lo <= x <= hi:
                out.add(round(x, 13))
    return sorted(out)


def v1_cd_roots(theta, q, mm, t):
    """Wurzeln von theta*dist(mm x) = q phi dist(x) in [lo,hi], alpha=theta/dist(x) in (0,2pi]."""
    out = set()
    lo, hi, phi = t.lo, t.hi, t.phi
    for k1 in range(math.floor(mm * lo) - 1, math.ceil(mm * hi) + 2):
        for k2 in range(math.floor(lo) - 1, math.ceil(hi) + 2):
            for s1 in (1, -1):
                for s2 in (1, -1):
                    den = theta * s1 * mm - q * phi * s2
                    if den == 0:
                        continue
                    x = (theta * s1 * k1 - q * phi * s2 * k2) / den
                    if not (lo <= x <= hi):
                        continue
                    res = theta * float(dist(mm * x)) - q * phi * float(dist(x))
                    r1 = float(dist(x))
                    if abs(res) < 1e-12 and r1 > 0 and theta / r1 <= 2 * PI:
                        out.add(round(x, 13))
    return sorted(out)


def solutions(t, want_list=False):
    """Alle Loesungen (x, zweite Zahl) fuer die drei Paare, beide Varianten."""
    V1, V2 = [], []
    lo, hi, phi, sb = t.lo, t.hi, t.phi, t.sb
    # ---- V1
    for th, tn in zip(t.thetas, THN):
        for q in QS:
            for mm in MP:
                for x in v1_cd_roots(th, q, mm, t):
                    V1.append(("CD", f"theta={tn} q={q} m'={mm}", x, th / float(dist(x)), dict(th=th, q=q, mp=mm)))
    for m in MB:
        xs = roots_dist(m, 0.0, sb, lo, hi)
        for x in xs:
            for th, tn in zip(t.thetas, THN):
                r1 = float(dist(x))
                if r1 > 0 and th / r1 <= 2 * PI:
                    V1.append(("BC", f"m={m} theta={tn}", x, th / r1, dict(th=th, m=m)))
            for q in QS:
                for mm in MP:
                    rr = float(dist(mm * x))
                    if rr > 0 and q * phi / rr <= 2 * PI:
                        V1.append(("BD", f"m={m} q={q} m'={mm}", x, q * phi / rr, dict(m=m, q=q, mp=mm)))
    # ---- V2
    for an, al in ALP:
        for sg in (1, -1):
            for th, tn in zip(t.thetas, THN):
                if th / al > 0.5:
                    continue
                b = sg * th / al
                for q in QS:
                    for mm in MP:
                        for x in roots_dist(mm - 1, b, q * phi / al, lo, hi):
                            V2.append(("CD", f"alpha={an} sig={sg:+d} theta={tn} q={q} m'={mm}", x, (b - x) % 1.0,
                                       dict(al=al, th=th, q=q, mp=mm, sg=sg)))
        shs = [sb] if abs(sb - 0.5) < 1e-15 else [sb, -sb]
        for sh in shs:
            for m in MB:
                for th, tn in zip(t.thetas, THN):
                    if th / al > 0.5:
                        continue
                    for x in roots_dist(1 - m, sh, th / al, lo, hi):
                        V2.append(("BC", f"alpha={an} h-Zweig={sh:+.4g} m={m} theta={tn}", x, (sh - m * x) % 1.0,
                                   dict(al=al, th=th, m=m, sh=sh)))
                for q in QS:
                    for mm in MP:
                        for x in roots_dist(mm - m, sh, q * phi / al, lo, hi):
                            V2.append(("BD", f"alpha={an} h-Zweig={sh:+.4g} m={m} q={q} m'={mm}", x, (sh - m * x) % 1.0,
                                       dict(al=al, m=m, q=q, mp=mm, sh=sh)))
    return V1, V2


def count_by_pair(L):
    return {p: sum(1 for s in L if s[0] == p) for p in ("CD", "BC", "BD")}


def fold(y):
    return y - mp.ceil(y - mp.mpf(1) / 2)


def residual(var, s, t):
    """Einsetzen in die Gleichungen (mpmath), maximaler Rest der zum Paar gehoerenden Gleichungen."""
    pair, _, x, sec, p = s
    X = mp.mpf(x)
    rs = []
    if var == 1:
        al = mp.mpf(sec)
        r = lambda m: m * X - mp.nint(m * X)
        if pair in ("CD", "BC"):
            rs.append(al * abs(r(1)) - mp.mpf(p["th"]))
        if pair in ("CD", "BD"):
            rs.append(al * abs(r(p["mp"])) - p["q"] * mp.mpf(t.phi))
        if pair in ("BC", "BD"):
            rs.append(abs(r(p["m"])) - mp.mpf(t.sb))
        al_ok = (al > 0) and (al <= 2 * mp.pi + mp.mpf(10) ** -30)
    else:
        h = mp.mpf(sec)
        al = mp.mpf(p["al"])
        v = lambda m: fold(m * X + h)
        if pair in ("CD", "BC"):
            if pair == "CD":
                rs.append(al * abs(v(1)) - mp.mpf(p["th"]))
            else:
                rs.append(al * abs(v(1)) - mp.mpf(p["th"]))
        if pair in ("CD", "BD"):
            rs.append(al * abs(v(p["mp"])) - p["q"] * mp.mpf(t.phi))
        if pair in ("BC", "BD"):
            rs.append(abs(v(p["m"])) - mp.mpf(t.sb))
        al_ok = True
    return float(max(abs(r) for r in rs)), al_ok


def brentq_counts(t, N=20001):
    """Gegenrechnung der echten Zaehlung per Vorzeichenwechsel + brentq (V1 CD, V2 alle Paare)."""
    X = np.linspace(t.lo, t.hi, N)

    def roots_of(g, feas=None):
        G = g(X)
        n = 0
        zs = []
        for i in range(N - 1):
            if G[i] == 0 or G[i] * G[i + 1] < 0:
                try:
                    z = brentq(lambda x: float(g(np.array([x]))[0]), X[i], X[i + 1], xtol=1e-15)
                except ValueError:
                    continue
                if feas is None or feas(z):
                    zs.append(round(z, 12))
        return sorted(set(zs))

    c1 = 0
    for th in t.thetas:
        for q in QS:
            for mm in MP:
                g = lambda x: th * dist(mm * x) - q * t.phi * dist(x)
                feas = lambda z, th=th: dist(z) > 0 and th / dist(z) <= 2 * PI
                c1 += len(roots_of(g, feas))
    c2 = {"CD": 0, "BC": 0, "BD": 0}
    for an, al in ALP:
        for sg in (1, -1):
            for th in t.thetas:
                b = sg * th / al
                for q in QS:
                    for mm in MP:
                        if mm - 1 == 0:
                            continue
                        c2["CD"] += len(roots_of(lambda x: dist((mm - 1) * x + b) - q * t.phi / al))
        shs = [t.sb] if abs(t.sb - 0.5) < 1e-15 else [t.sb, -t.sb]
        for sh in shs:
            for m in MB:
                for th in t.thetas:
                    if m != 1:
                        c2["BC"] += len(roots_of(lambda x: dist((1 - m) * x + sh) - th / al))
                for q in QS:
                    for mm in MP:
                        if mm != m:
                            c2["BD"] += len(roots_of(lambda x: dist((mm - m) * x + sh) - q * t.phi / al))
    return c1, c2


# ================================================================= Lauf
t0 = time.time()
print("k837 Rechnung zu H568 (Band rueckwaerts, zwei freie Zahlen); Vorab-Notiz: Vorab_H568_Band_zwei_Zahlen.md")
print("Saat 568, numpy", np.__version__, "mpmath dps 40")
try:
    import subprocess
    print("RAM vorher (free -g):", subprocess.run(["free", "-g"], capture_output=True, text=True).stdout.splitlines()[1])
except Exception as e:
    print("RAM: nicht ermittelbar", e)
print()

print("== S: Selbstkontrollen ==")
check("S1 Fenstergrenze unten 2/0,54978", abs(LO - 2 / 0.54978) < 5e-8, f"2/0,54978={2/0.54978:.10f} gesetzt {LO}")
check("S2 Fenstergrenze oben 2/0,54907", abs(HI - 2 / 0.54907) < 5e-8, f"2/0,54907={2/0.54907:.10f} gesetzt {HI}")
check("S3 Fensterbreite 0,0047040", abs((HI - LO) - 0.0047040) < 1e-9, f"{HI-LO:.10f}")
tau0 = -2 * mp.atan(3 / mp.sqrt(2))
cc = tau0 / (2 * mp.pi)
xch = 4 + cc
check("S4 cos(tau0) = -7/11", abs(mp.cos(tau0) + mp.mpf(7) / 11) < mp.mpf(10) ** -35, f"c={mp.nstr(cc,12)}")
check("S5 Kettenpunkt 4+c im Fenster A", LO <= float(xch) <= HI, f"x={mp.nstr(xch,15)} beta={mp.nstr(2/xch,12)}")
bad = [(n, m) for m in MB for n in range(0, 12) if LO <= (n + 0.5) / m <= HI]
check("S6 V1: kein x=(n+1/2)/m (m=1,2,4) im Fenster", len(bad) == 0, f"gefunden: {bad}")
print(f"  Fensterbreite {HI-LO:.7f}, phi={PHI}")
print()

# ---------------------------------------------------------------- Messgroesse 1
print("== M1: F4 (alle vier Ablesungen; C' schaltet die zweite Zahl aus) ==")
F1 = {}
for N in (4001, 20001, 200001):
    b1, b2, o1, o2 = f4_all(T_REAL, N)
    F1[N] = (b1, b2, o1, o2)
b1, b2, o1, o2 = F1[20001]
print("  V1 je theta (N=20001 + Verfeinerung):")
for fv, xv, ti, th in o1:
    print(f"    theta={ti:6s} F={fv:.9e} x={xv}")
print("  V2 je (theta, alpha, sigma):")
for fv, xv, ti, th, an, al, sg in o2:
    print(f"    theta={ti:6s} alpha={an:3s} sigma={sg:+d} F={fv:.9e} x={xv}")
fv, xv, ti, th = b1
d = f_v1(np.array(xv), T_REAL, th, det=True)
print(f"  F4(V1) = {fv:.10e}  bei theta={ti}, x={xv:.10f}, beta=2/x={2/xv:.9f}, alpha={d['alpha']:.9f}")
print(f"     d_B={d['dB']:.6e} (m={d['m']}), d_D={d['dD']:.6e} (q={d['q']}, m'={d['mp']})")
F4V1 = fv
fv, xv, ti, th, an, al, sg = b2
d = f_v2(np.array(xv), T_REAL, th, al, sg, det=True)
print(f"  F4(V2) = {fv:.10e}  bei theta={ti}, alpha={an}, sigma={sg:+d}, x={xv:.10f}, beta=2/x={2/xv:.9f}, h={d['h']:.9f}")
print(f"     d_B={d['dB']:.6e} (m={d['m']}), d_D={d['dD']:.6e} (q={d['q']}, m'={d['mp']})")
F4V2 = fv
for N in (4001, 200001):
    a1, a2 = F1[N][0][0], F1[N][1][0]
    print(f"  Gitter N={N}: F4(V1)={a1:.10e}  F4(V2)={a2:.10e}")
check("S7 F4 gitterunabhaengig (N=4001/20001/200001, V1, Abw. < 1e-9)",
      max(abs(F1[N][0][0] - F4V1) for N in F1) < 1e-9)
check("S8 F4 gitterunabhaengig (V2, Abw. < 1e-9)", max(abs(F1[N][1][0] - F4V2) for N in F1) < 1e-9)
print(f"  Kriterium H568a: F4 < 1e-6 ?  V1: {F4V1:.3e}  V2: {F4V2:.3e}")
H568a = (F4V1 < 1e-6) or (F4V2 < 1e-6)
print()

# ---------------------------------------------------------------- Messgroesse 2
print("== M2: Loesungen mit OP1 (A) und zwei Gleichungen ==")
V1, V2 = solutions(T_REAL)
c1, c2 = count_by_pair(V1), count_by_pair(V2)
for name, L in (("V1", V1), ("V2", V2)):
    print(f"  {name}: {len(L)} Loesungen, je Paar {count_by_pair(L)}")
    for pair, wahl, x, sec, p in L:
        lab = "alpha" if name == "V1" else "h"
        print(f"    {pair}  {wahl:48s} x={x:.10f} beta=2/x={2/x:.9f} {lab}={sec:.9f}")
bad = 0
for name, L in ((1, V1), (2, V2)):
    for s in L:
        r, ok = residual(name, s, T_REAL)
        if not (r < 1e-12 and ok):
            bad += 1
            print("   Rest zu gross:", name, s[:4], r, ok)
check("S9 Einsetzen jeder gefundenen Loesung: Rest < 1e-12 und alpha zulaessig", bad == 0,
      f"{len(V1)+len(V2)} Loesungen")
bc1, bc2 = brentq_counts(T_REAL)
check("S10 brentq-Gegenrechnung V1 (C',D) = exakte Zaehlung", bc1 == c1["CD"], f"brentq {bc1} exakt {c1['CD']}")
check("S11 brentq-Gegenrechnung V2 je Paar = exakte Zaehlung", bc2 == c2, f"brentq {bc2} exakt {c2}")
n3_1, n3_2 = len(V1), len(V2)
hand = [s for s in V1 if s[0] == "CD" and s[4].get("mp") == 3 and s[4].get("q") == 3 and abs(s[4]["th"] - PI / 6) < 1e-12]
print("  Hand-Erwartung (V1: m'=3, q=3, theta=pi/6, x~3,6394, alpha~1,45):")
if hand:
    for s in hand:
        print(f"    gefunden: x={s[2]:.10f} alpha={s[3]:.9f}")
    print("    Erwartung der Vorab-Notiz eingetroffen: ja" + ("" if len(V1) == 1 else f" (aber V1 hat insgesamt {len(V1)} Loesungen)"))
else:
    print("    nicht gefunden. Erwartung der Vorab-Notiz eingetroffen: nein")
print(f"  n3(V1) = {n3_1}  {c1};  n3(V2) = {n3_2}  {c2}")
print()

# ---------------------------------------------------------------- Kettenpunkt
print("== K: Kettenpunkt x = 4 + c (kein Kriterium) ==")
xc = float(xch)
r1 = float(dist(xc))
print(f"  x={xc:.12f}  |r_1|={r1:.9f}  |r_2|={float(dist(2*xc)):.9f}  |r_3|={float(dist(3*xc)):.9f}  |r_4|={float(dist(4*xc)):.9f}")
print("  V1: B-Rest min_m ||r_m|-1/2| =", f"{min(abs(float(dist(m*xc))-0.5) for m in MB):.6e}")
for th, tn in zip(THN and THETAS, THN):
    al = th / r1
    dDc = min(abs(al * float(dist(mm * xc)) - q * PHI) for q in QS for mm in MP)
    print(f"   theta={tn}: alpha=theta/|r_1|={al:.6f}, min |alpha|r_m'| - q phi| = {dDc:.6e}")
print("  V2: Rest bei h=0 (Kette ohne Versatz): v_m = dist(m x):")
for an, al in ALP:
    dB_ = min(abs(float(dist(m * xc)) - 0.5) for m in MB)
    dD_ = min(abs(al * float(dist(mm * xc)) - q * PHI) for q in QS for mm in MP)
    dC_ = min(abs(al * r1 - th) for th in THETAS)
    print(f"   alpha={an}: B {dB_:.6e}, C' {dC_:.6e}, D {dD_:.6e}")
print()

# ---------------------------------------------------------------- Messgroesse 3
print("== M3: Kontrolle mit zufaelligen Zielwerten (Saat 568, 2000 Saetze) ==")
NS = 2000
NC = 4001
W = HI - LO
rng = np.random.default_rng(568)
cen = rng.uniform(1, 10, NS)
phis = 10 ** rng.uniform(-2, -1, NS)
ths = rng.uniform(0, PI / 2, (NS, 3))
sbs = 0.5 - rng.uniform(0, 0.5, NS)
# dieselbe Routine auf echte Zielwerte
rb1, rb2, _, _ = f4_all(T_REAL, NC)
w1, w2 = solutions(T_REAL)
check("S12 Kontrollroutine (N=4001) auf echten Zielwerten: F4 und n3 gleich wie M1/M2",
      abs(rb1[0] - F4V1) < 1e-9 and abs(rb2[0] - F4V2) < 1e-9 and len(w1) == n3_1 and len(w2) == n3_2,
      f"F4 {rb1[0]:.6e}/{rb2[0]:.6e}, n3 {len(w1)}/{len(w2)}")
f4a, f4b, na, nb = (np.empty(NS) for _ in range(4))
pa, pb = np.zeros((NS, 3), int), np.zeros((NS, 3), int)
for i in range(NS):
    tt = T(cen[i] - W / 2, cen[i] + W / 2, phis[i], ths[i], sbs[i])
    r1_, r2_, _, _ = f4_all(tt, NC)
    f4a[i], f4b[i] = r1_[0], r2_[0]
    s1, s2 = solutions(tt)
    na[i], nb[i] = len(s1), len(s2)
    pa[i] = [count_by_pair(s1)[k] for k in ("CD", "BC", "BD")]
    pb[i] = [count_by_pair(s2)[k] for k in ("CD", "BC", "BD")]
print(f"  Laufzeit Kontrolle {time.time()-t0:.0f} s (Gitter {NC} Punkte je Kurve + Verfeinerung, 2000 Saetze)")

# Pruefung der Verfeinerung gegen Brute-Force-Gitter an 40 Saetzen
dev = 0.0
for i in range(0, NS, 50):
    tt = T(cen[i] - W / 2, cen[i] + W / 2, phis[i], ths[i], sbs[i])
    br = f4_all(tt, 400001)
    dev = max(dev, abs(br[0][0] - f4a[i]) if np.isfinite(f4a[i]) and np.isfinite(br[0][0]) else 0.0,
              abs(br[1][0] - f4b[i]))
check("S13 F4' (Zoom, N=4001) stimmt mit N=400001 an 40 Saetzen ueberein (max Abw. < 1e-8)", dev < 1e-8, f"max Abw. {dev:.2e}")

for name, F4r, Fc, nr, nc, pc in (("V1", F4V1, f4a, n3_1, na, pa), ("V2", F4V2, f4b, n3_2, nb, pb)):
    fin = np.isfinite(Fc)
    p4 = float(np.mean(Fc <= F4r))
    p3 = float(np.mean(nc >= nr))
    print(f"  {name}: F4 echt = {F4r:.6e}   p4 = Anteil F4' <= F4 = {p4:.4f}")
    print(f"       F4': Median {np.median(Fc):.4e}, 1%-Quantil {np.quantile(Fc, 0.01):.4e}, Minimum {np.min(Fc):.3e}, nicht endlich {int((~fin).sum())}")
    print(f"       n3 echt = {nr}   p3 = Anteil n3' >= n3 = {p3:.4f}")
    print(f"       n3': Mittel {nc.mean():.4f}, Median {np.median(nc):.1f}, Anteil 0 = {np.mean(nc==0):.4f}, Maximum {int(nc.max())}, Mittel je Paar (CD,BC,BD) = {pc.mean(axis=0).round(4).tolist()}")
    if name == "V1":
        P4_1, P3_1 = p4, p3
    else:
        P4_2, P3_2 = p4, p3
print()

# ---------------------------------------------------------------- Urteile
H568b = (P4_1 <= 0.005) or (P4_2 <= 0.005)
H568c = ((n3_1 >= 1) and (P3_1 <= 0.005)) or ((n3_2 >= 1) and (P3_2 <= 0.005))
print("== Ergebnis (Kriterien wörtlich nach Vorab-Notiz) ==")
print(f"H568a {'erfüllt' if H568a else 'nicht erfüllt'}  (F4 V1 = {F4V1:.3e}, V2 = {F4V2:.3e}; Schwelle 1e-6)")
print(f"H568b {'erfüllt' if H568b else 'nicht erfüllt'}  (p4 V1 = {P4_1:.4f}, V2 = {P4_2:.4f}; Schwelle 0,005)")
print(f"H568c {'erfüllt' if H568c else 'nicht erfüllt'}  (n3 V1 = {n3_1}, V2 = {n3_2}; p3 V1 = {P3_1:.4f}, V2 = {P3_2:.4f}; Schwelle 0,005)")
print(f"PASS {PASS}, FAIL {FAIL}")
print(f"Gesamtlaufzeit {time.time()-t0:.0f} s")
