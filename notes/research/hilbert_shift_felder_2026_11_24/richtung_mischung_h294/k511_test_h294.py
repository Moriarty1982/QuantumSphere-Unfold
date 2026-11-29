#!/usr/bin/env python3
"""k511 / H294: Kern scharf bei 45 Grad, Richtungsphase gemischt. Aufbau und Kandidaten wie in Vorab_H294_Richtung_Mischung.md.
Aufruf: python3 k511_test_h294.py > k511_out.txt"""
import numpy as np
from scipy.optimize import fsolve, brentq

PI = np.pi; D = PI / 180
X = 0.0395773; WX = 1.56e-6
BETA = 0.5494056410; GAM = 1.8646997646
P1 = 2 ** (1 - GAM); PPLUS = (1 + 1 / GAM) / 2
TH = 2 * PI * np.arange(3) / 3; W3 = np.exp(1j * TH)
BAUM = {"Im": PI / 12, "Re": PI / 6}

def amps(dl): return 1 / np.sqrt(2) + np.cos(dl + TH)
def koide(a): return np.sum(a ** 2) / np.sum(a) ** 2
def wrap(t): return (t + PI) % (2 * PI) - PI
def cvon(dl): return np.sqrt(2) * np.exp(1j * dl) + 0.5 * np.exp(-2j * dl)

me, mmu, mtau, dtau = 0.51099895, 105.6583755, 1776.93, 0.09
Kmeas = koide(np.sqrt([me, mmu, mtau])); SK = abs(koide(np.sqrt([me, mmu, mtau + dtau])) - Kmeas); WK = 2 * SK
SIGN = {s: np.sign(amps(BAUM[s] - X)) for s in BAUM}
CST = {s: cvon(BAUM[s] - X) for s in BAUM}

def aus_c(c, sektor="Im"):
    """Mischung: Massen m_k = 1 + Re(c e^{i theta_k}); Rueckgabe (phi_eff, K_eff)."""
    m = 1 + np.real(c * W3)
    a = SIGN[sektor] * np.sqrt(np.abs(m))
    Bc = (2 / 3) * np.sum(a * np.conj(W3))
    return wrap(BAUM[sektor] - np.angle(Bc)), koide(a)

print("== Eingaben und Kontrollen ==")
print(f"x = {X} +- {WX}; sigma_K = {SK:.3e}; enges K-Fenster +-{WK:.2e}")
dl = PI / 12 - X
print(f"T2-Kontrolle: max |a_k^2 - (1 + Re(c e^(i theta_k)))| = {np.max(np.abs(amps(dl)**2 - (1 + np.real(cvon(dl)*W3)))):.1e}")
rng = np.random.default_rng(511); mx = 0
for _ in range(1000):
    n = rng.integers(2, 6); ds = rng.uniform(-PI, PI, n); w = rng.dirichlet(np.ones(n))
    mk = sum(wi * amps(d) ** 2 for wi, d in zip(w, ds)); c = np.sum(w * cvon(ds))
    mx = max(mx, np.max(np.abs(mk - (1 + np.real(c * W3)))))
print(f"T2: Massen haengen nur von c ab, max Abweichung ueber 1000 Zufallsverteilungen: {mx:.1e}")
print(f"Auslese am Datenpunkt: phi, K = {aus_c(CST['Im'])}; c* = {CST['Im']:.7f}")
mxT1 = 0
for _ in range(1000):
    n = rng.integers(2, 6); ds = rng.uniform(-PI, PI, n); w = rng.dirichlet(np.ones(n))
    chi = np.sum(w * np.exp(1j * ds)); a = 1 / np.sqrt(2) + np.real(chi * W3)
    mxT1 = max(mxT1, abs(koide(a) - 2 / 3 + (1 - abs(chi) ** 2) / 3))
print(f"T1: K - 2/3 = -(1 - B^2)/3 im Feldmittel, max Abweichung: {mxT1:.1e}; Schranke s <= {np.sqrt(3*WK):.5f} rad = {np.sqrt(3*WK)/D:.3f} Grad")

RASTER = np.arange(-8, 17) * PI / 24
def rn(d): return f"{int(round(d/(PI/24)))}pi/24"
GEW = {"1/2": .5, "1/3": 1 / 3, "2/3": 2 / 3, "1/4": .25, "3/4": .75, "1/10": .1, "9/10": .9, "1/8": .125, "7/8": .875,
       "1/16": 1 / 16, "15/16": 15 / 16, "p1": P1, "1-p1": 1 - P1, "1/gamma": 1 / GAM, "1-1/gamma": 1 - 1 / GAM,
       "beta": BETA, "1-beta": 1 - BETA, "p+": PPLUS, "1-p+": 1 - PPLUS,
       "beta^2": BETA ** 2, "1-beta^2": 1 - BETA ** 2, "(1+beta)/2": (1 + BETA) / 2, "(1-beta)/2": (1 - BETA) / 2}
BETAGEW = ["beta", "1-beta", "beta^2", "1-beta^2", "(1+beta)/2", "(1-beta)/2", "p1", "1-p1", "1/gamma", "1-1/gamma"]
GV = np.array(list(GEW.values())); GN = list(GEW.keys())
def naechst(p):
    i = np.argmin(np.abs(GV - p)); return f"{GN[i]} ({100*(p/GV[i]-1):+.2f} %)"

def phiA(p, da, db, les):
    if les == "M2n+": v = np.sqrt(p) * np.exp(1j * da) + np.sqrt(1 - p) * np.exp(1j * db)
    elif les == "M2n-": v = np.sqrt(p) * np.exp(1j * da) - np.sqrt(1 - p) * np.exp(1j * db)
    else: v = p * np.exp(1j * da) + (1 - p) * np.exp(1j * db)
    return wrap(da - np.angle(v))

print("\n== Teil A: normierte Ueberlagerung, erste Lage pi/12 ==")
DA = PI / 12; ZW = [d for d in RASTER if abs(d - DA) > 1e-12]
A = [(rn(db), gn, les, phiA(p, DA, db, les)) for db in ZW for gn, p in GEW.items() for les in ("M2n+", "M2n-", "M1n")]
ph = np.array([c[3] for c in A]); NA = len(A)
print(f"Kandidaten: {NA}; enges Fenster: {np.sum(np.abs(ph-X)<=WX)}; weites Fenster (1 %): {np.sum(np.abs(ph-X)<=0.01*X)}; lambda_A = {NA*2*WX/(PI/12):.3f}")
n10 = np.sum(np.abs(ph - X) <= 0.1 * X)
print(f"im 10-%-Fenster: {n10}, daraus erwartet im 1-%-Fenster: {n10/10:.1f}; Zufallserwartung weit aus der Flaeche: {NA*0.02*X/(2*PI):.2f} bis {NA*0.02*X/(PI/12):.2f}")
print("Die zwoelf naechsten:")
for i in np.argsort(np.abs(ph - X))[:12]:
    print(f"  dphi/x={(ph[i]-X)/X:+.4f}  delta_b={A[i][0]:<9s} p={A[i][1]:<11s} {A[i][2]:<5s} phi_eff={ph[i]:+.7f}")
sub = [c for c in A if c[1] in BETAGEW]; phs = np.array([c[3] for c in sub])
print(f"Teilfrage beta in A: Kandidaten {len(sub)}; eng: {np.sum(np.abs(phs-X)<=WX)}; weit: {np.sum(np.abs(phs-X)<=0.01*X)}; die sechs naechsten:")
for i in np.argsort(np.abs(phs - X))[:6]:
    print(f"  dphi/x={(phs[i]-X)/X:+.4f}  delta_b={sub[i][0]:<9s} p={sub[i][1]:<11s} {sub[i][2]:<5s} phi_eff={phs[i]:+.7f}")
print("Nicht blind (T3): Baeume pi/12 und pi/6, M2n-: noetiges q =",
      f"{brentq(lambda q: phiA(1-q, DA, PI/6, 'M2n-') - X, 1e-6, 0.3):.6f}; b/a = {np.sin(X)/np.sin(PI/12+X):.6f}")

print("\n== Teil R zu A: noetiges p je zweiter Lage (phi_eff = x) ==")
for les in ("M2n+", "M2n-", "M1n"):
    out = []
    for db in ZW:
        ps = np.linspace(1e-6, 1 - 1e-6, 4001); fv = np.array([phiA(p, DA, db, les) - X for p in ps])
        for i in range(len(ps) - 1):
            if fv[i] * fv[i + 1] < 0 and abs(fv[i] - fv[i + 1]) < 1:
                p = brentq(lambda p: phiA(p, DA, db, les) - X, ps[i], ps[i + 1]); out.append((rn(db), p))
    print(f"  {les}: " + "; ".join(f"{n}: p={p:.5f} [{naechst(p)}]" for n, p in out))

def mix(p, da, db, sektor="Im"): return aus_c(p * cvon(da) + (1 - p) * cvon(db), sektor)
def sehne(da, db, cst):
    ca, cb = cvon(da), cvon(db)
    p = np.real((cst - cb) * np.conj(ca - cb)) / abs(ca - cb) ** 2
    p = min(max(p, 0.0), 1.0); return p, abs(p * ca + (1 - p) * cb - cst)

def auswerten(name, rows, zufall=None):
    ph = np.array([r[-2] for r in rows]); K = np.array([r[-1] for r in rows])
    e = (np.abs(ph - X) <= WX) & (np.abs(K - 2 / 3) <= WK); w = (np.abs(ph - X) <= 0.01 * X) & (np.abs(K - 2 / 3) <= 1e-3)
    print(f"{name}: Kandidaten {len(rows)}; beide enge Fenster: {e.sum()}; beide weite Fenster: {w.sum()}; "
          f"phi weit allein: {np.sum(np.abs(ph-X)<=0.01*X)}; K weit allein: {np.sum(np.abs(K-2/3)<=1e-3)}; K eng allein: {np.sum(np.abs(K-2/3)<=WK)}")
    d = np.hypot((ph - X) / X, (K - 2 / 3) / (2 / 3))
    return d, w

print("\n== Teil B1: Sehnentest (Gewicht frei), 300 Rasterpaare ==")
for sektor in ("Im", "Re"):
    B1 = []
    for i in range(len(RASTER)):
        for j in range(i + 1, len(RASTER)):
            p, dist = sehne(RASTER[i], RASTER[j], CST[sektor]); r = mix(p, RASTER[i], RASTER[j], sektor)
            B1.append((rn(RASTER[i]), rn(RASTER[j]), p, dist, r[0], r[1]))
    d, w = auswerten(f"B1 {sektor}", B1)
    for i in np.argsort([b[3] for b in B1])[:8]:
        b = B1[i]; print(f"  |c-c*|={b[3]:.5f}  {b[0]:<8s} {b[1]:<8s} p={b[2]:.5f} [{naechst(b[2])}] phi_eff={b[4]:+.7f} K={b[5]:.7f}")
rs = np.random.default_rng(1); n = 100000; ne = nw = 0
da = rs.uniform(-PI / 3, 2 * PI / 3, n); dbb = rs.uniform(-PI / 3, 2 * PI / 3, n)
for a_, b_ in zip(da, dbb):
    p, dist = sehne(a_, b_, CST["Im"])
    if dist < 0.01:
        r = mix(p, a_, b_)
        ne += (abs(r[0] - X) <= WX) and (abs(r[1] - 2 / 3) <= WK); nw += (abs(r[0] - X) <= 0.01 * X) and (abs(r[1] - 2 / 3) <= 1e-3)
print(f"Zufall (10^5 Paare, Im): beide enge Fenster {ne}, beide weite {nw}; Zufallserwartung fuer 300 Paare: eng {300*ne/n:.4f} (Aufloesung {300/n:.4f}), weit {300*nw/n:.3f}")

print("\n== Teil B2: Gewicht und Lagen fest (erste Lage = Baum) ==")
for sektor in ("Im", "Re"):
    d0 = BAUM[sektor]
    B2 = [(rn(db), gn, *mix(p, d0, db, sektor)) for db in RASTER if abs(db - d0) > 1e-12 for gn, p in GEW.items()]
    d, w = auswerten(f"B2 {sektor}", B2)
    for i in np.argsort(d)[:8]:
        b = B2[i]; print(f"  d={d[i]:.4f}  delta_b={b[0]:<9s} p={b[1]:<11s} phi_eff={b[2]:+.7f} K={b[3]:.7f}")
    if sektor == "Im":
        K = np.array([b[3] for b in B2]); fK = max(np.sum(np.abs(K - 2 / 3) <= WK), 1) / len(B2)
        print(f"  lambda_B2 = {len(B2)*2*WX/(PI/12)*fK:.2e}")
        sub = [b for b in B2 if b[1] in BETAGEW]; ds = np.hypot((np.array([b[2] for b in sub]) - X) / X, (np.array([b[3] for b in sub]) - 2 / 3) / (2 / 3))
        print(f"  Teilfrage beta in B2: Kandidaten {len(sub)}; die sechs naechsten:")
        for i in np.argsort(ds)[:6]:
            b = sub[i]; print(f"    d={ds[i]:.4f}  delta_b={b[0]:<9s} p={b[1]:<11s} phi_eff={b[2]:+.7f} K={b[3]:.7f}")

print("\n== Teil B3: Gleichverteilung zwischen zwei Rasterlagen ==")
def cgleich(a_, b_):
    L = b_ - a_
    return np.sqrt(2) * (np.exp(1j * b_) - np.exp(1j * a_)) / (1j * L) + 0.5 * (np.exp(-2j * b_) - np.exp(-2j * a_)) / (-2j * L)
B3 = [(rn(RASTER[i]), rn(RASTER[j]), *aus_c(cgleich(RASTER[i], RASTER[j]))) for i in range(len(RASTER)) for j in range(i + 1, len(RASTER))]
d, w = auswerten("B3 Im", B3)
for i in np.argsort(d)[:6]:
    b = B3[i]; print(f"  d={d[i]:.4f}  [{b[0]}, {b[1]}] phi_eff={b[2]:+.7f} K={b[3]:.7f}")

print("\n== Teil R zu B: erste Lage = Baum, (p, delta_b) aus c = c* ==")
for sektor in ("Im", "Re"):
    d0 = BAUM[sektor]; cst = CST[sektor]; sols = []
    for _ in range(600):
        v0 = [rs.uniform(0.02, 0.98), rs.uniform(-PI, PI)]
        def g(v):
            c = v[0] * cvon(d0) + (1 - v[0]) * cvon(v[1]) - cst; return [c.real, c.imag]
        v, info, ier, _ = fsolve(g, v0, full_output=True)
        if ier == 1 and 0 < v[0] < 1 and np.max(np.abs(g(v))) < 1e-12:
            db = wrap(v[1])
            if not any(abs(v[0] - s[0]) < 1e-7 and abs(db - s[1]) < 1e-7 for s in sols): sols.append((v[0], db))
    print(f"  {sektor}: " + ("; ".join(f"p={p:.6f} [{naechst(p)}], delta_b={db:+.6f} rad = {db/D:+.4f} Grad = {db/(PI/24):+.4f} pi/24" for p, db in sorted(sols)) if sols else "keine Loesung"))
    for p, db in sols: print(f"     Kontrolle: phi_eff, K = {mix(p, d0, db, sektor)}")
print("\n== Schar (T2): delta_a frei, zugehoerige (p, delta_b), Im ==")
for da_ in np.arange(-8, 17, 2) * PI / 24:
    sols = []
    for _ in range(200):
        v0 = [rs.uniform(0.02, 0.98), rs.uniform(-PI, PI)]
        def g(v):
            c = v[0] * cvon(da_) + (1 - v[0]) * cvon(v[1]) - CST["Im"]; return [c.real, c.imag]
        v, info, ier, _ = fsolve(g, v0, full_output=True)
        if ier == 1 and 1e-6 < v[0] < 1 - 1e-6 and np.max(np.abs(g(v))) < 1e-12:
            db = wrap(v[1])
            if not any(abs(v[0] - s[0]) < 1e-6 and abs(db - s[1]) < 1e-6 for s in sols): sols.append((v[0], db))
    print(f"  delta_a={rn(da_):<8s}: " + ("; ".join(f"p={p:.5f}, delta_b={db/D:+.3f} Grad" for p, db in sorted(sols)) if sols else "keine Loesung"))
