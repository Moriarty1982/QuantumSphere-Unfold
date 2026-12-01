#!/usr/bin/env python3
"""k509 / H292: Kernwinkel um 45 Grad gestreut. Folgt der Versatz phi als Mittel einer Verteilung?
Aufbau und Kandidaten wie in Vorab_H292_Kern_Streuung.md (mit Nachtrag). Aufruf: python3 k509_test_h292.py > k509_out.txt"""
import numpy as np
from scipy.optimize import fsolve, brentq

PI = np.pi
X = 0.0395773; WX = 1.56e-6
BETA = 0.5494056410; GAM = 1.8646997646
P1 = 2 ** (1 - GAM); PPLUS = (1 + 1 / GAM) / 2
W3 = np.exp(2j * PI * np.arange(3) / 3)
BAUM = {"Im": PI / 12, "Re": PI / 6}

def amps(kap, dl):
    return np.cos(kap) + np.cos(dl + 2 * PI * np.arange(3) / 3)

def koide(a):
    return np.sum(a ** 2) / np.sum(a) ** 2

def wrap(t):
    return (t + PI) % (2 * PI) - PI

# Messwert K und Fehler
me, mmu, mtau, dtau = 0.51099895, 105.6583755, 1776.93, 0.09
Kmeas = koide(np.sqrt([me, mmu, mtau]))
SK = abs(koide(np.sqrt([me, mmu, mtau + dtau])) - Kmeas)
print("== Eingaben ==")
print(f"x = {X}, enges Fenster +-{WX}; K_mess = {Kmeas:.9f}, sigma_K = {SK:.3e}, K_mess - 2/3 = {Kmeas-2/3:+.3e} ({(Kmeas-2/3)/SK:+.2f} sigma)")
WK = 2 * SK
SIGN = {s: np.sign(amps(PI / 4, BAUM[s] - X)) for s in BAUM}

def lese(eps, w, m, modus, sektor="Im"):
    """eps: Kernabweichungen (kappa = pi/4 - eps), w: Gewichte (M1/M3 Wahrscheinlichkeiten, M2 Amplituden).
    Rueckgabe (phi_eff, K_eff)."""
    eps = np.asarray(eps, float); w = np.asarray(w, float)
    kap = PI / 4 - eps; d0 = BAUM[sektor]; dl = d0 - m * eps
    if modus in ("M1", "M2"):
        A = np.sum(w * np.cos(kap)); Bc = np.sum(w * np.exp(1j * dl))
        return wrap(d0 - np.angle(Bc)), 1 / 3 + abs(Bc) ** 2 / (6 * A ** 2)
    mk = sum(wi * amps(k, d) ** 2 for wi, k, d in zip(w, kap, dl))
    a = SIGN[sektor] * np.sqrt(mk)
    Bc = (2 / 3) * np.sum(a * np.conj(W3))
    return wrap(d0 - np.angle(Bc)), koide(a)

# Kontrolle: Datenpunkt (Kern fest, Richtung um x gedreht) als Ein-Punkt-Verteilung mit m -> Richtung direkt
a = amps(PI / 4, PI / 12 - X); Bc = (2 / 3) * np.sum(a * np.conj(W3))
print(f"Kontrolle Auslese: phi = {PI/12-np.angle(Bc):.7f}, K = {koide(a):.12f}, Wurzeln*sqrt2 = {np.round(np.sqrt(2)*a,4)}")
print(f"Kontrolle starre Familie bei delta = pi/12 - x: K = {lese([3*X],[1.0],1/3,'M1')[1]:.4f} (H247: 0,6032)")

D = PI / 180
LAGEN = {"-45": -45 * D, "0": 0.0, "90": 90 * D, "135": 135 * D, "15": 15 * D, "30": 30 * D, "60": 60 * D, "75": 75 * D,
         "acos sqrt(2/3)=35,26": np.arccos(np.sqrt(2 / 3)), "acos sqrt(1/3)=54,74": np.arccos(np.sqrt(1 / 3)),
         "atan 1/2=26,57": np.arctan(0.5), "atan 2=63,43": np.arctan(2.0),
         "asin beta": np.arcsin(BETA), "acos beta": np.arccos(BETA), "asin 1/gamma": np.arcsin(1 / GAM), "acos 1/gamma": np.arccos(1 / GAM)}
GEW = {"1/2": .5, "1/3": 1 / 3, "2/3": 2 / 3, "1/4": .25, "3/4": .75, "1/10": .1, "9/10": .9, "1/8": .125, "7/8": .875,
       "1/16": 1 / 16, "15/16": 15 / 16, "p1": P1, "1-p1": 1 - P1, "1/gamma": 1 / GAM, "1-1/gamma": 1 - 1 / GAM,
       "beta": BETA, "1-beta": 1 - BETA, "p+": PPLUS, "1-p+": 1 - PPLUS,
       "beta^2": BETA ** 2, "1-beta^2": 1 - BETA ** 2, "(1+beta)/2": (1 + BETA) / 2, "(1-beta)/2": (1 - BETA) / 2}
BETAGEW = ["beta", "1-beta", "beta^2", "1-beta^2", "(1+beta)/2", "(1-beta)/2", "p1", "1-p1", "1/gamma", "1-1/gamma"]
KOPPL = {"1/3": 1 / 3, "1": 1.0, "2": 2.0, "3": 3.0}
LES = ["M1", "M2+", "M2-", "M3"]

def zweipunkt(p, kap1, m, les, sektor="Im"):
    eps = [0.0, PI / 4 - kap1]
    if les == "M1": return lese(eps, [p, 1 - p], m, "M1", sektor)
    if les == "M2+": return lese(eps, [np.sqrt(p), np.sqrt(1 - p)], m, "M2", sektor)
    if les == "M2-": return lese(eps, [np.sqrt(p), -np.sqrt(1 - p)], m, "M2", sektor)
    return lese(eps, [p, 1 - p], m, "M3", sektor)

print("\n== Teil C1: Zwei-Punkt-Kandidaten ==")
C = []
for ln, k1 in LAGEN.items():
    for gn, p in GEW.items():
        for mn, m in KOPPL.items():
            for les in LES:
                ph, K = zweipunkt(p, k1, m, les)
                phR, KR = zweipunkt(p, k1, m, les, "Re")
                C.append((ln, gn, mn, les, ph, K, phR, KR))
N1 = len(C)
print("Zahl der Kandidaten:", N1)

# C2
def quad(f, a, b, n=2000):
    t, w = np.polynomial.legendre.leggauss(n)
    kap = 0.5 * (b - a) * t + 0.5 * (b + a)
    w = w * f(kap); return kap, w / w.sum()
C2 = []
def add(name, kap, w):
    for mn, m in KOPPL.items():
        for les in ("M1", "M3"):
            ph, K = lese(PI / 4 - np.asarray(kap), w, m, les)
            phR, KR = lese(PI / 4 - np.asarray(kap), w, m, les, "Re")
            C2.append((name, "-", mn, les, ph, K, phR, KR))
for dd in (15, 30):
    add(f"E1 drei Punkte 45, 45+-{dd}", [PI / 4, PI / 4 + dd * D, PI / 4 - dd * D], [1 / 3] * 3)
ks = np.arange(1, 400); j = ks / 2
kapk = np.arccos(j / np.sqrt(j * (j + 1)))
add("E2 Zaehlregel glatt 2^-k, Vektormodell", kapk, 2.0 ** (-ks) / np.sum(2.0 ** (-ks)))
wc = 2.0 ** (1 - GAM * np.sqrt(ks * (ks + 2) / 3)); add("E2 Zaehlregel Casimir, Vektormodell", kapk, wc / wc.sum())
kap, w = quad(lambda k: 1 + 0 * k, 0, PI / 4); add("E3 gleichverteilt [0,45]", kap, w)
for gn in ("1/2", "2/3", "3/4", "beta", "(1+beta)/2"):
    p = GEW[gn]; add(f"E3 gemischt p={gn} bei 45", np.append(kap, PI / 4), np.append((1 - p) * w, p))
kap, w = quad(lambda k: 1 + 0 * k, 0, PI / 2); add("E4 gleichverteilt [0,90]", kap, w)
kap, w = quad(lambda k: np.sin(2 * k) ** 2, 0, PI / 2); add("E5 Dichte sin^2 2kappa [0,90]", kap, w)
print("Zahl der Kandidaten C2:", len(C2))
ALL = C + C2; N = len(ALL)

def zeile(c):
    return f"  {c[0]:<26s} p={c[1]:<11s} m={c[2]:<4s} {c[3]:<4s} phi={c[4]:+.7f} K={c[5]:.7f} | Re: phi={c[6]:+.7f} K={c[7]:.5f}"

ph = np.array([c[4] for c in ALL]); K = np.array([c[5] for c in ALL])
engphi = np.abs(ph - X) <= WX; engK = np.abs(K - 2 / 3) <= WK
weitphi = np.abs(ph - X) <= 0.01 * X; weitK = np.abs(K - 2 / 3) <= 1e-3
fK = max(engK.sum(), 1) / N; fKw = max(weitK.sum(), 1) / N
lam = N * (2 * WX / (PI / 12)) * fK; lamw = N * (2 * 0.01 * X / (PI / 12)) * fKw
print(f"\n== Auswertung (N = {N}) ==")
print(f"im engen phi-Fenster: {engphi.sum()}; im engen K-Fenster (+-{WK:.2e}): {engK.sum()}; beide: {(engphi&engK).sum()}")
print(f"im weiten phi-Fenster (1 %): {weitphi.sum()}; im weiten K-Fenster (1e-3): {weitK.sum()}; beide: {(weitphi&weitK).sum()}")
print(f"Zufallserwartung Treffer lambda = {lam:.2e}; naher Kandidat lambda_weit = {lamw:.2e}")
print("Kandidaten im weiten phi-Fenster:")
for i in np.where(weitphi)[0]: print(zeile(ALL[i]))
print("Kandidaten im engen K-Fenster (triviale Faelle p -> Kern bei 45 ausgenommen gibt es keine Sonderbehandlung):")
for i in np.where(engK)[0][:40]: print(zeile(ALL[i]))
print("Kandidaten im weiten K-Fenster:")
for i in np.where(weitK & ~engK)[0][:40]: print(zeile(ALL[i]))
# naechste Kandidaten im gemeinsamen Abstand
dist = np.hypot((ph - X) / X, (K - 2 / 3) / (2 / 3))
print("Die zwoelf naechsten Kandidaten (relativer Abstand in phi und K zusammen):")
for i in np.argsort(dist)[:12]: print(f"  d={dist[i]:.4f}" + zeile(ALL[i]))
print("Die zwoelf naechsten in phi allein:")
for i in np.argsort(np.abs(ph - X))[:12]: print(f"  dphi/x={(ph[i]-X)/X:+.4f}" + zeile(ALL[i]))
print("Nicht blinde Kandidaten (T3-Ueberschlag): kappa1 = 15, q = 1/4 und q = (1-beta)/2:")
for c in C:
    if c[0] == "15" and c[1] in ("3/4", "(1+beta)/2"): print(zeile(c))

print("\n== Kontrolle T1: symmetrische Verteilungen ==")
for c in C2:
    if c[0].startswith(("E1", "E4", "E5")): print(zeile(c))

print("\n== Teilfrage beta: Gewichte aus der Zaehlregel ==")
sub = [c for c in C if c[1] in BETAGEW]
phs = np.array([c[4] for c in sub]); Ks = np.array([c[5] for c in sub])
print(f"Kandidaten: {len(sub)}; enges phi-Fenster: {(np.abs(phs-X)<=WX).sum()}; weites phi-Fenster: {(np.abs(phs-X)<=0.01*X).sum()}; "
      f"weites K-Fenster: {(np.abs(Ks-2/3)<=1e-3).sum()}; beide weit: {((np.abs(phs-X)<=0.01*X)&(np.abs(Ks-2/3)<=1e-3)).sum()}")
ds = np.hypot((phs - X) / X, (Ks - 2 / 3) / (2 / 3))
for i in np.argsort(ds)[:8]: print(f"  d={ds[i]:.4f}" + zeile(sub[i]))
print("Die acht naechsten in phi allein:")
for i in np.argsort(np.abs(phs - X))[:8]: print(f"  dphi/x={(phs[i]-X)/X:+.4f}" + zeile(sub[i]))

print("\n== Teil T2: Schranke fuer symmetrische Streuung (zwei Punkte 45 +- s, je 1/2) ==")
for les, m in (("M1", 0.0), ("M1", 1 / 3), ("M3", 0.0), ("M3", 1 / 3)):
    f = lambda s: lese([s, -s], [.5, .5], m, les)[1] - 2 / 3
    kr = (f(1e-3)) / 1e-6
    for nm, grenze in (("2/3 + 2 sigma_K", 2 * SK), ("K_mess + 2 sigma_K", Kmeas - 2 / 3 + 2 * SK)):
        try: s = brentq(lambda s: abs(f(s)) - grenze, 1e-7, 0.3) if grenze > 0 else float("nan")
        except ValueError: s = float("nan")
        print(f"  {les} m={m:.3f}: (K-2/3)/s^2 = {kr:+.4f}; Schranke bis {nm}: s <= {s:.5f} rad = {s/D:.3f} Grad; phi_eff = {lese([s,-s],[.5,.5],m,les)[0]:+.2e}")

print("\n== Teil R: Rueckwaertssuche, zwei Punkte (q bei kappa1), phi = x und K = 2/3 ==")
rng = np.random.default_rng(509)
for les in LES:
    for mn, m in KOPPL.items():
        sols = []
        for _ in range(400):
            q0, k0 = rng.uniform(0.01, 0.99), rng.uniform(-PI / 2, PI)
            def g(v):
                q, k1 = v
                if not 0 < q < 1: return [10, 10]
                r = zweipunkt(1 - q, k1, m, les); return [(r[0] - X) / X, (r[1] - 2 / 3) * 10]
            v, info, ier, _ = fsolve(g, [q0, k0], full_output=True)
            if ier == 1 and 0 < v[0] < 1 and np.max(np.abs(g(v))) < 1e-9:
                k1 = wrap(v[1])
                if not any(abs(v[0] - s[0]) < 1e-6 and abs(k1 - s[1]) < 1e-6 for s in sols): sols.append((v[0], k1))
        sols.sort(key=lambda s: s[1])
        txt = "; ".join(f"q={q:.5f}, kappa1={k/D:+.3f} Grad" for q, k in sols) if sols else "keine Loesung"
        print(f"  {les:<4s} m={mn:<4s}: {txt}")

print("\n== Teil R (beta): p fest, kappa1 aus phi_eff = x, K als Vorhersage ==")
for gn in ("beta", "1-beta", "beta^2", "1-beta^2", "(1+beta)/2", "(1-beta)/2", "p1"):
    p = GEW[gn]
    for les in LES:
        for mn, m in KOPPL.items():
            f = lambda k1: zweipunkt(p, k1, m, les)[0] - X
            ks_ = np.linspace(-PI / 2, PI, 5401); fv = np.array([f(k) for k in ks_]); out = []
            for i in range(len(ks_) - 1):
                if fv[i] * fv[i + 1] < 0 and abs(fv[i] - fv[i + 1]) < 1:
                    k1 = brentq(f, ks_[i], ks_[i + 1]); Kv = zweipunkt(p, k1, m, les)[1]
                    out.append(f"kappa1={k1/D:+.3f} -> K={Kv:.5f}" + ("  <== weites K-Fenster" if abs(Kv - 2 / 3) < 1e-3 else ""))
            print(f"  p={gn:<10s} {les:<4s} m={mn:<4s}: " + ("; ".join(out) if out else "keine Loesung"))
