#!/usr/bin/env python3
"""k643 / H415: Sind S10 (Stromerhaltung beim Spalten) und S2 (Zaehlregel) vertraeglich?
Teile A, C (K1-K4), D nach Vorab_H415.md (Commit 81ddadc). Teil B: k643_katalog.md.
Bausteine: k584 (H356: Casimir-Verteilung, TV), k587 (H359: Familie w(eta)), k572 (H345: Gemisch).
Aufruf: python3 k643_test_h415.py > k643_out.txt   (Ausgabe nur tatsaechliche Ausgabe)
"""
import itertools
import math
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.optimize import brentq

mp.mp.dps = 30
BETA = 0.5494056
print("k643 / H415: S10 (Stromerhaltung beim Spalten) gegen S2 (Zaehlregel)")
print("=" * 72)

# ------------------------------------------------------------------ Teil A
print("\nTeil A (nicht blind, exakt, sympy)")
m, k = sp.symbols('m k', positive=True)
a = (1 + m) / 2
b = (1 - m) / 2

# A1: Gemisch aus H345, Wahrscheinlichkeit fuer n = k+1 gleiche Ausgaenge
def mix_seq(u, d):
    return sp.Rational(1, 2) * (a**u * b**d + b**u * a**d)

ok = True
for n in range(2, 8):
    p_same = mix_seq(n, 0) + mix_seq(0, n)
    ok &= sp.simplify(p_same - (a**n + b**n)) == 0
print("A1: Gemisch (je Zweig Gewicht 1/2, Trefferw. a, b = (1 +- m)/2): P(n gleiche Ausgaenge) = a^n + b^n fuer n = 2..7:", ok)
S_geschl = sp.simplify(sp.summation(a**(k + 1) + b**(k + 1), (k, 1, sp.oo)).rewrite(sp.Piecewise)) if False else None
S_ab = sp.simplify(a**2 / (1 - a) + b**2 / (1 - b))
print("A1: Summe_{k>=1} (a^(k+1) + b^(k+1)) =", sp.factor(S_ab), "; Rest gegen 4/(1-m^2) - 3:", sp.simplify(S_ab - (4 / (1 - m**2) - 3)))
mm = sp.symbols('mm', real=True)
print("A1: Summe = 1 fuer m in:", sp.solve(sp.Eq(4 / (1 - mm**2) - 3, 1), mm), "; Summe - 1 =", sp.factor(S_ab - 1))
print("A1: m = 0: Term k =", [sp.simplify((a**(kk + 1) + b**(kk + 1)).subs(m, 0)) for kk in range(1, 7)], "(= 2^(-k), H356)")

# A2: Bayessche Fortschreibung von z unter S10 und Nachweis: gleiches Gemisch
def s10_path_prob(seq):
    z = sp.Integer(0)
    p = sp.Integer(1)
    zs = []
    for s in seq:
        w = (1 + s * m * z) / 2
        p *= w
        z = sp.cancel((z + s * m) / (1 + s * m * z))
        zs.append(z)
    return sp.cancel(p), zs

worst_p = 0
worst_z = 0
cnt = 0
for n in range(1, 7):
    for seq in itertools.product((1, -1), repeat=n):
        pr, zs = s10_path_prob(seq)
        u = sum(1 for s in seq if s == 1)
        d = n - u
        mix = mix_seq(u, d)
        if sp.cancel(pr - mix) != 0:
            worst_p += 1
        # z nach der Fortschreibung = Posterior des Zweigs: (P(+|Verlauf) - P(-|Verlauf))
        post = sp.cancel((a**u * b**d - b**u * a**d) / (a**u * b**d + b**u * a**d))
        if sp.cancel(zs[-1] - post) != 0:
            worst_z += 1
        cnt += 1
print(f"A2: Bayessche Fortschreibung z' = (z +- m)/(1 +- m z), w+- = (1 +- m z)/2, z_0 = 0: Verlaufswahrscheinlichkeit = Gemisch aus H345 "
      f"fuer alle {cnt} Verlaeufe n <= 6: Abweichungen {worst_p} (0 = exakt gleich)")
print(f"A2: z nach dem Verlauf = Posterior-Differenz des Zweigs (P(+) - P(-)) fuer alle {cnt} Verlaeufe: Abweichungen {worst_z}")
# Stromerhaltung je Knoten (lokal) und im Ensemble
z0 = sp.symbols('z0', real=True)
w_ = (1 + m * z0) / 2
loc = sp.simplify(w_ * (z0 + m) / (1 + m * z0) + (1 - w_) * (z0 - m) / (1 - m * z0) - z0)
print("A2: S10 erhaelt den Strom je Knoten: E[z'] - z =", loc)
w_half = sp.Rational(1, 2)
loc_half = sp.simplify(w_half * (z0 + m) / (1 + m * z0) + (1 - w_half) * (z0 - m) / (1 - m * z0) - z0)
print("A2: faire Gewichte 1/2 je Knoten: E[z'] - z =", sp.factor(loc_half))

# ------------------------------------------------------------------ Casimir-Verteilung (wie k584)
def ck(kk):
    return mp.sqrt(mp.mpf(kk) * (kk + 2) / 3)

def summe(g):
    return mp.fsum(2 * mp.power(2, -g * ck(kk)) for kk in range(1, 3000))

gL = mp.findroot(lambda g: summe(g) - 1, mp.mpf('1.86'))
KMAX = 400000
kk_arr = np.arange(1, KMAX + 1, dtype=float)
ck_arr = np.sqrt(kk_arr * (kk_arr + 2) / 3)
P_cas = 2.0 * np.power(2.0, -float(gL) * ck_arr)
Q_glatt = np.power(2.0, -kk_arr)
print(f"\nCasimir-Verteilung wie H356: gamma_L = {mp.nstr(gL, 13)}, Summe bis {KMAX}: {P_cas.sum():.15f}; p_1..p_3 = {P_cas[:3]}")
print(f"glatte Verteilung 2^(-k): Summe {Q_glatt.sum():.15f}; TV(glatt, Casimir) = {0.5 * np.abs(P_cas - Q_glatt).sum():.7f} (H356: 0.0491607)")

def tv(p, q):
    return 0.5 * float(np.abs(p - q).sum())

def chain_terms(mv):
    """S10-Kette (= Gemisch aus H345): p_k = a^(k+1) + b^(k+1), k = 1..KMAX"""
    aa, bb = (1 + mv) / 2, (1 - mv) / 2
    return np.exp((kk_arr + 1) * math.log(aa)) + (np.exp((kk_arr + 1) * math.log(bb)) if bb > 0 else 0.0)

# Katalog-Staerken (Teil B, k643_katalog.md)
MM = 2 * BETA / (1 + BETA**2)
MK = math.tanh(3 * math.atanh(MM))
catalog = [("0 (erster Stoss, H324)", 0.0), ("0.2 (Testwert H345 Teil C)", 0.2), ("1/3 (Liste H356)", 1 / 3), ("1/2 (Liste H356)", 0.5),
           ("0.6 (Testwert H345/H359)", 0.6), ("1/sqrt3 (Liste H356)", 1 / math.sqrt(3)), ("beta_sym (H356 Liste, H359 D)", BETA),
           ("4/5 (eps = 1/2, H324 B2)", 0.8), ("m_M = 2b/(1+b^2) (H324, H343, H345)", MM),
           ("m_Kern = tanh(3 artanh m_M) (H345/H359 Kern 3 mu)", MK)]

# ------------------------------------------------------------------ K1
print("\nK1 (S10-Kette ab dem reellen Feld, Gemisch aus H345): p_k = a^(k+1) + b^(k+1), k >= 1")
print("   Spalten: m | Summe (Zahl) | 4/(1-m^2)-3 | p_1 unnorm | p_1 norm | TV glatt (norm) | TV Casimir (norm) | halbe L1 glatt (unnorm) | halbe L1 Casimir (unnorm)")
def k1_row(name, mv):
    p = chain_terms(mv)
    S = p.sum()
    pn = p / S
    return (name, mv, S, 4 / (1 - mv**2) - 3, p[0], pn[0], tv(pn, Q_glatt), tv(pn, P_cas), tv(p, Q_glatt), tv(p, P_cas))
k1_grid = [(f"{x:.1f}", x) for x in np.linspace(0, 0.9, 10)]
for name, mv in k1_grid + catalog:
    r = k1_row(name, mv)
    print("   m = %-8.7f %-52s S = %-13.7f (%.7f) p1 = %.6f/%.6f TVg = %.6f TVc = %.6f  L1g = %.6f L1c = %.6f" %
          (r[1], r[0], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9]))
# Verlauf der Verhaeltnisse p_{k+1}/p_k (nicht geometrisch ausser m = 0)
for name, mv in (("m = 1/3", 1 / 3), ("m = beta_sym", BETA), ("m = m_M", MM)):
    p = chain_terms(mv)
    print("   Verhaeltnisse p_(k+1)/p_k, k = 1..6, %s:" % name, [round(float(p[i + 1] / p[i]), 6) for i in range(6)], " Grenzwert (1+m)/2 =", round((1 + mv) / 2, 6))
# Normierung: m mit unnormiertem p_1 = Casimir p_1 (rueckwaerts bestimmt)
p1c = float(P_cas[0])
m_p1 = math.sqrt(2 * p1c - 1)
print(f"   (rueckwaerts bestimmt, zaehlt nicht) unnormiertes p_1 = (1+m^2)/2 gleich Casimir p_1 = {p1c:.7f} bei m = {m_p1:.6f}; dort S = {4 / (1 - m_p1**2) - 3:.6f}")

# ------------------------------------------------------------------ K2
print("\nK2: Menge der m, fuer die die S10-Kette schliesst")
print("   Summe - 1 = 4 m^2/(1 - m^2) (exakt, A1): Nullstelle nur m = 0; Summe steigt monoton in |m| und geht gegen unendlich fuer |m| -> 1.")
ms = np.linspace(0, 0.999, 200001)
Sg = 4 / (1 - ms**2) - 3
print("   numerisch: kleinstes Summe-1 auf [0, 0.999] bei m = %.3g, Wert %.3g; Anzahl m > 0 mit |Summe - 1| < 1e-9: %d" %
      (ms[np.argmin(np.abs(Sg - 1))], np.min(np.abs(Sg - 1)), int(np.sum((np.abs(Sg - 1) < 1e-9) & (ms > 0)))))
print("   Erster Stoss aus z = 0 ist fuer jede Staerke fair (w = 1/2): P(+) = ", float((1 + 0) / 2), "(H324); die Zaehlung ab k = 1 braucht k + 1 >= 2 Ausgaenge, also auch Schritt 2 mit z = +-m.")
print("   P(2 gleiche Ausgaenge) = (1 + m^2)/2 gegen 1/2 (m = 0): Abweichung m^2/2; fuer m_M = %.7f: %.6f" % (MM, (1 + MM**2) / 2))
print("   Katalog: Staerke 0 im Bestand nur als erster Stoss (z = 0), keine Stufe/Frame mit m = 0 fuer die Zaehlung von M (siehe k643_katalog.md).")

# ------------------------------------------------------------------ K3
print("\nK3: Familie w_s(eta) = cosh(s(eta + mu)) / (2 cosh(s eta) cosh(s mu)) (H359), mu = artanh m")
def _lc(x):
    x = abs(x)
    return x + math.log1p(math.exp(-2 * x)) - math.log(2)

def w_s(s, eta, mu):
    return math.exp(_lc(s * (eta + mu)) - _lc(s * eta) - _lc(s * mu)) / 2

def S_family(s, mu, Kmax=200000):
    """Summe_{k>=1} 2 prod_{j=0}^k w_s(j mu): alle gleichen Ausgaenge (alle + oder alle -; beide gleich schwer, w_s(-eta) = 1 - w_s(eta))"""
    logp = math.log(w_s(s, 0.0, mu))
    tot = 0.0
    for kk in range(1, Kmax + 1):
        logp += math.log(w_s(s, kk * mu, mu))
        t = 2 * math.exp(logp)
        tot += t
        if t < 1e-17 * max(tot, 1e-300):
            break
    return tot

def drift(s, eta, mu):
    w = w_s(s, eta, mu)
    return w * math.tanh(eta + mu) + (1 - w) * math.tanh(eta - mu) - math.tanh(eta)

print("   Kontrolle: w_s(eta) + w_s(-eta) = 1 (Rest):", max(abs(w_s(s, e, 0.7) + w_s(s, -e, 0.7) - 1) for s in (0, .5, 1, 2) for e in (0.1, 0.5, 1.3)))
print("   Kontrolle: s = 1 gibt (1 + m z)/2:", max(abs(w_s(1, e, 0.7) - (1 + math.tanh(0.7) * math.tanh(e)) / 2) for e in (0.1, 0.5, 1.3)), "; s = 0 gibt 1/2:", w_s(0, 0.3, 0.7))
print("   Summe_s (Zaehlkette, Faktor 2 je Spin) fuer s = 0, .25, .5, ..., 2 und mu = artanh m:")
for nm, mv in (("m = 1/3", 1 / 3), ("m = beta_sym", BETA), ("m = m_M", MM)):
    mu = math.atanh(mv)
    row = [(s, S_family(s, mu)) for s in (0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0)]
    print("   %-14s" % nm, " ".join("s=%.2f:%.7f" % r for r in row), "; s = 1 geschlossen:", round(4 / (1 - mv**2) - 3, 7))
print("   Schlussbedingung Summe_s(mu) = 1: Nullstellen in s (Suche auf (0.01, 3], Vorzeichenwechsel von Summe_s - 1):")
for nm, mv in (("m = 1/3", 1 / 3), ("m = beta_sym", BETA), ("m = m_M", MM), ("m = 0.9", 0.9)):
    mu = math.atanh(mv)
    grid = np.linspace(0.01, 3, 60)
    vals = np.array([S_family(float(s), mu) - 1 for s in grid])
    sgn = int(np.sum(np.diff(np.sign(vals)) != 0))
    mono = bool(np.all(np.diff(vals) > -1e-12))
    print("   %-14s Summe_s - 1 bei s = 0.01: %.3e, bei s = 3: %.3e; Vorzeichenwechsel in (0.01, 3]: %d; monoton steigend in s: %s" % (nm, vals[0], vals[-1], sgn, mono))
print("   also: Summe_s = 1 bei mu != 0 nur bei s = 0 (Gewichte 1/2), nicht bei s = 1 (S10).")
print("   Stromerhaltung (Drift E[z'] - z = 0): Nullstellen in s (Zufallszustaende (eta, mu), Suche (0.001, 6], mehrfach?):")
rng = np.random.default_rng(643)
bad = 0
roots = []
for _ in range(2000):
    eta = rng.uniform(0.05, 2.0) * rng.choice([-1, 1])
    mu = rng.uniform(0.05, 2.0)
    grid = np.linspace(0.001, 6, 400)
    v = [drift(float(s), eta, mu) for s in grid]
    ch = np.where(np.diff(np.sign(v)) != 0)[0]
    if len(ch) != 1:
        bad += 1
        continue
    r = brentq(lambda s: drift(s, eta, mu), grid[ch[0]], grid[ch[0] + 1], xtol=1e-13)
    roots.append(r)
print(f"   2000 Zustaende: genau eine Nullstelle in (0.001, 6] bei {2000 - bad}; Abweichung der Nullstellen von s = 1: max {max(abs(np.array(roots) - 1)):.1e}")
print("   Drift bei s = 0 (faire Gewichte), eta = 0.3, mu = 0.6:", "%.6f" % drift(0.0, 0.3, 0.6), "; bei s = 1:", "%.1e" % drift(1.0, 0.3, 0.6), "; Drift bei eta = 0 (erster Stoss) fuer jedes s:", max(abs(drift(s, 0.0, 0.6)) for s in (0, .5, 1, 2)))
print("   Folge (Rechnung, kein Urteil): Summe = 1 mit Faktor 2 je Spin wird bei mu != 0 von s = 0 erfuellt, Stromerhaltung von s = 1; die Erhaltungssaetze der Feldgleichung (H359 B) geben ebenfalls 1/2 : 1/2, also s = 0.")
print("   Umgekehrt S10: legt s = 1 fest, daraus p_k = a^(k+1) + b^(k+1): zwei verschiedene geometrische Terme (keine Form 2 x^(k+1) ausser a = b).")
# Passt p_k = a^(k+1)+b^(k+1) zu 2 x^(k+1) mit einem x? Test: p_k^2 = p_(k-1) p_(k+1)
for nm, mv in (("m = 1/3", 1 / 3), ("m = beta_sym", BETA), ("m = m_M", MM)):
    p = chain_terms(mv)
    print("   %-14s Mass der Abweichung von der geometrischen Form: max_k |p_k^2/(p_(k-1) p_(k+1)) - 1| (k = 2..6) = %.4e" %
          (nm, max(abs(p[i] ** 2 / (p[i - 1] * p[i + 1]) - 1) for i in range(1, 6))))

# ------------------------------------------------------------------ K4
print("\nK4: drei vorab festgelegte andere stromerhaltende Lesarten (Operationalisierung steht im Kopf von k643_katalog.md, Abschnitt Festlegung)")
print("\n(i) Gewichte aus der Erwartung <z> ueber die Zweige: w_j = (1 + m <z_j>)/2, <z_j> = Erwartung ueber alle Verlaeufe (Ensemble), Rekursion")
def ensemble_ez(mv, nmax):
    """Rekursion: <z_0> = 0; w_j = (1 + m <z_j>)/2 fuer alle Knoten; <z_(j+1)> = Summe_Knoten P(Knoten) [w z+ + (1-w) z-]"""
    nodes = {0: mp.mpf(1)}      # net = n+ - n-, P(net)
    ez = []
    mvv = mp.mpf(mv)
    mu = mp.atanh(mvv)
    for j in range(nmax):
        Ez = mp.fsum(P * mp.tanh(net * mu) for net, P in nodes.items())
        ez.append(Ez)
        w = (1 + mvv * Ez) / 2
        new = {}
        for net, P in nodes.items():
            new[net + 1] = new.get(net + 1, 0) + P * w
            new[net - 1] = new.get(net - 1, 0) + P * (1 - w)
        nodes = new
    return ez
for nm, mv in (("beta_sym", BETA), ("m_M", MM), ("0.9", 0.9)):
    ez = ensemble_ez(mv, 16)
    print("   m = %-8s <z_j>, j = 0..15: max |<z_j>| = %s" % (nm, mp.nstr(max(abs(v) for v in ez), 5)))
print("   Folge: w_j = 1/2 fuer alle j und m; Kette = faire Kette, P(k+1 gleiche) = 2^(-k), Summe = 1 fuer jedes m.")
print("   Stromerhaltung dieser Lesart: im Ensemble-Mittel (E z_{j+1} = E z_j = 0, Rest 0), je Knoten nicht: E[z'] - z bei z = 0.3, m = beta_sym:",
      "%.6f" % (0.5 * ((0.3 + BETA) / (1 + BETA * 0.3)) + 0.5 * ((0.3 - BETA) / (1 - BETA * 0.3)) - 0.3), "; bei m = m_M: %.6f" % (0.5 * ((0.3 + MM) / (1 + MM * 0.3)) + 0.5 * ((0.3 - MM) / (1 - MM * 0.3)) - 0.3))
p_i = Q_glatt.copy()
print("   Summe_(k>=1) 2^(-k) = %.12f; TV glatt = %.3e; TV Casimir = %.7f (unabhaengig von m)" % (p_i.sum(), tv(p_i, Q_glatt), tv(p_i, P_cas)))

print("\n(ii) Zaehlung ueber Stromwechsel: T = erster Schritt n >= 2, an dem das Vorzeichen von z wechselt oder z = 0 wird (Strom c z aendert die Richtung);")
print("     p_k := P(T = k+1), k >= 1; Tail t_k := P(T > k+1) = P(kein Stromwechsel in k+1 Schritten)")
print("     exakt (Erststuerzzeit der Irrfahrt): P(T = 2r+2) = 2 C_r (ab)^(r+1), C_r Catalan, nur gerade T; Summe = 1 - sqrt(1 - 4ab) = 1 - m")
r_ = sp.symbols('r', integer=True, nonnegative=True)
Sr = sp.simplify(sp.summation(2 * sp.catalan(r_) * (a * b)**(r_ + 1), (r_, 0, sp.oo)))
print("   sympy: Summe_r 2 C_r (ab)^(r+1) =", sp.simplify(Sr), " (erwartet 1 - m)")
# unabhaengige Kontrolle durch direkte Dynamik (Gemisch, Verlaufsaufzaehlung) bis n = 22
def T_pmf_enum(mv, nmax=22):
    aa, bb = (1 + mv) / 2, (1 - mv) / 2
    pm = {}
    for n in range(2, nmax + 1):
        tot = 0.0
        for seq in itertools.product((1, -1), repeat=n):
            S = np.cumsum(seq)
            s1 = seq[0]
            ok_ = all(S[i] * s1 > 0 for i in range(n - 1)) and S[n - 1] * s1 <= 0
            if ok_:
                u = sum(1 for s in seq if s == 1); d = n - u
                tot += 0.5 * (aa**u * bb**d + bb**u * aa**d)
        pm[n] = tot
    return pm
if True:
    mvt = 0.6
    pm = T_pmf_enum(mvt, 14)
    aa, bb = (1 + mvt) / 2, (1 - mvt) / 2
    form = {n: (2 * math.comb(n - 2, (n - 2) // 2) / ((n - 2) // 2 + 1) * (aa * bb)**((n - 2) // 2 + 1) if n % 2 == 0 else 0.0) for n in pm}
    print("   Kontrolle Verlaufsaufzaehlung (n <= 14, m = 0.6) gegen Formel: max Abweichung %.2e" % max(abs(pm[n] - form[n]) for n in pm))
def catalan_arr(R):
    r = np.arange(R)
    return np.exp(np.array([math.lgamma(2 * i + 1) - math.lgamma(i + 1) - math.lgamma(i + 2) for i in r]))
Rmax = KMAX // 2
logC = np.array([math.lgamma(2 * i + 1) - math.lgamma(i + 1) - math.lgamma(i + 2) for i in range(Rmax)])
def pmf_T(mv):
    ab = (1 - mv**2) / 4
    p = np.zeros(KMAX)
    r = np.arange(Rmax)
    vals = np.exp(math.log(2) + logC + (r + 1) * math.log(ab)) if ab > 0 else np.zeros(Rmax)
    # P(T = 2r+2) -> k = 2r+1 -> Index k-1 = 2r
    p[0::2][:Rmax] = vals[:len(p[0::2])]
    return p
print("   Spalten: m | Masse bis k=%d (1 - m) | p_1 | Tail-Summe_(k<=1000) | Tail-Summe_(k<=100000) | TV glatt (norm) | TV Casimir (norm) | halbe L1 glatt (unnorm) | halbe L1 Casimir (unnorm)" % KMAX)
for name, mv in k1_grid[:1] + [(n, v) for n, v in k1_grid[1:]] + catalog[1:]:
    p = pmf_T(mv)
    mass = p.sum()
    tail = 1.0 - np.cumsum(p)          # P(T > k+1)
    tsum1000 = tail[:1000].sum()
    tsum1e5 = tail[:100000].sum()
    pn = p / mass
    print("   m = %-8.7f %-50s Masse %.7f (%.7f) p1 = %.6f Tail<=1000: %.3f Tail<=1e5: %.3f TVg = %.6f TVc = %.6f L1g = %.6f L1c = %.6f" %
          (mv, name, mass, 1 - mv, p[0], tsum1000, tsum1e5, tv(pn, Q_glatt), tv(pn, P_cas), tv(p, Q_glatt), tv(p, P_cas)))
print("   Folge: Der Tail P(T > k+1) geht gegen m (m > 0) bzw. wie k^(-1/2) (m = 0): die Summe der Tails divergiert; die Wahrscheinlichkeitsmasse der T-Verteilung ist 1 - m (schliesst nur bei m = 0).")

print("\n(iii) Zaehlung ueber die Norm des Zweigs: Term = Norm^2 des Verlaufs 'k+1 gleiche Ausgaenge' mit den Norm-Koeffizienten c+-^2 = 1/(2 cosh 2 kappa) (H359 A) auf dem reellen Feld (N_A = N_B)")
mu_s, n_s = sp.symbols('mu n', positive=True)
c2 = 1 / (2 * sp.cosh(mu_s))
t_norm = 2 * c2**n_s * sp.cosh(n_s * mu_s)        # alle + und alle -, N_A = N_B = 1/2: |e^{n mu/2}A|^2 + |e^{-n mu/2}B|^2 -> cosh(n mu)
a_mu = sp.exp(mu_s) / (2 * sp.cosh(mu_s))
t_mix = a_mu**n_s + (1 - a_mu)**n_s
print("   Term_norm(n) - (a^n + b^n) mit a = e^mu/(2 cosh mu) (m = tanh mu): n = 2..7:", [sp.simplify((t_norm - t_mix).subs(n_s, nn).rewrite(sp.exp)) for nn in range(2, 8)])
print("   Das ist dieselbe Kette wie K1 (Born-Gewicht = Anteil der Norm, H359 A); numerisch: groesste Differenz Norm-Term gegen K1-Term fuer k = 1..50, m = m_M:",
      max(abs(2 * (1 / (2 * math.cosh(math.atanh(MM))))**(kk + 1) * math.cosh((kk + 1) * math.atanh(MM)) - chain_terms(MM)[kk - 1]) for kk in range(1, 51)))
print("   Summe, Schluss, TV: wie K1 (Tabelle oben); die Lesart ist keine neue Kette.")

# weitere Lesart, nur Bericht: Norm in erster Potenz (nicht Quadrat) je Schritt, state-abhaengig
print("\n   (Bericht, nicht Hauptergebnis) (iii-b) Gewicht je Schritt = Norm (erste Potenz) statt Norm^2 der Zweigamplituden:")
def chain_iiib(mv, nmax=60):
    mu = math.atanh(mv)
    # reales Feld: |K+ psi|^2 ~ e^{+-mu}-gewichtete Normen; Norm = Wurzel; Gewicht w+ = sqrt(Np)/(sqrt(Np)+sqrt(Nm)), Np/Nm = e^{2 mu z-Anteil}
    # Zustand: N_A, N_B ~ (1+z)/2, (1-z)/2; Np = N_A e^{mu} + N_B e^{-mu} (normiert), Nm = N_A e^{-mu} + N_B e^{mu}
    out = []
    logp = 0.0
    eta = 0.0
    for j in range(nmax):
        z = math.tanh(eta)
        NA, NB = (1 + z) / 2, (1 - z) / 2
        Np = NA * math.exp(mu) + NB * math.exp(-mu)
        Nm = NA * math.exp(-mu) + NB * math.exp(mu)
        w = math.sqrt(Np) / (math.sqrt(Np) + math.sqrt(Nm))
        logp += math.log(w)
        eta += mu
        out.append(logp)
    return out
for nm, mv in (("beta_sym", BETA), ("m_M", MM)):
    lg = chain_iiib(mv, 400)
    terms = [2 * math.exp(lg[kk]) for kk in range(1, 400)]
    print("   m = %-8s Summe_(k=1..399) = %.7f (Berichtswert; K1: %.7f); Stromerhaltung je Knoten: nicht gegeben (Gewicht ist nicht der Norm-Anteil)" % (nm, sum(terms), 4 / (1 - mv**2) - 3))

# ------------------------------------------------------------------ D
print("\nTeil D: Tabelle Kandidat x (schliesst? | bei welchem m | Abstand glatt / Casimir | S2 aus S10? | S10 aus S2?)")
def best_tv(name):
    return None
rows = []
# K1
tvs_g = [k1_row(n, v)[6] for n, v in catalog if v > 0]
tvs_c = [k1_row(n, v)[7] for n, v in catalog if v > 0]
r0 = k1_row("0", 0.0)
print("  K1  S10-Kette ab z = 0 (Summe a^(k+1) + b^(k+1))")
print("      schliesst: nur m = 0 (Summe - 1 = 4m^2/(1-m^2)); Bestandsstaerken (alle m > 0): Summe von %.4f (m = 0.2) bis %.4g (m_Kern)" % (k1_row('', 0.2)[2], k1_row('', MK)[2]))
print("      Abstand (normiert, m aus Katalog m > 0): glatt %.4f bis %.4f; Casimir %.4f bis %.4f; bei m = 0: glatt %.1e, Casimir %.7f" % (min(tvs_g), max(tvs_g), min(tvs_c), max(tvs_c), r0[6], r0[7]))
print("      S2 aus S10: nur bei m = 0 (dann glatte Kette, nicht Casimir); S10 aus S2: siehe K3")
print("  K2  Schluss erzwingt m: m = 0 allein; S10 dort leer (Gewichte (1 +- 0*z)/2 = 1/2); Bestand: m = 0 nur als erster Stoss")
sK3 = S_family(1.0, math.atanh(MM)) - 1
print("  K3  Familie s: Summe = 1 bei mu != 0 nur s = 0 (Gewichte 1/2); Stromerhaltung nur s = 1 (Summe - 1 = %.4f bei m_M); Erhaltungssaetze der Feldgleichung: s = 0" % sK3)
print("      S10 aus S2 (Summe 1, Faktor 2) + Erhaltungssaetze: Nein (liefert s = 0, Strom nicht erhalten, Drift %.4f bei eta = 0.3, mu = 0.6); S2-Form aus S10: Faktor 2 und geometrische Form nur bei m = 0" % drift(0.0, 0.3, 0.6))
print("  (i) Gewichte aus <z>: schliesst fuer jedes m (w = 1/2); Abstand glatt 0, Casimir %.7f; Strom nur im Ensemble-Mittel erhalten, je Knoten nicht; keine m-Abhaengigkeit, S10 wirkt nicht" % tv(Q_glatt, P_cas))
pT = pmf_T(MM)
print("  (ii) Stromwechsel: schliesst bei m = 0 (Masse 1) fuer die Wahrscheinlichkeit (T-Verteilung), Masse 1 - m sonst; Tail-Summe divergiert fuer jedes m; Abstand bei m = m_M: glatt %.4f, Casimir %.4f (normiert)" % (tv(pT / pT.sum(), Q_glatt), tv(pT / pT.sum(), P_cas)))
print("  (iii) Norm des Zweigs: identisch mit K1 (Born-Gewicht = Normanteil), keine eigene Kette; Zahlen wie K1")
