#!/usr/bin/env python3
"""k753: H522 negative Register-Temperatur von T, Gibbs-Beziehung gegen k182, OP5-Familie mit Besetzungsumkehr.
Aufruf: python3 k753_negative_temperatur.py [pfad/zu/k182_out.json] > k753_out.txt"""
import json, os, sys
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
k182 = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '..', '..', 'v4_10_0_w1', 'llm', 'k182_out.json')
beta = 0.549405640974529

print("== K1 Register-Temperatur auf der Hoehenlinie: Delta/Theta = ln(p+/p-) = -2 ln t")
for nm, t in (("M", beta), ("P", 1.0), ("T", 1 / beta)):
    pp, pm = 1 / (1 + t * t), t * t / (1 + t * t)
    print(f"{nm}: t = {t:.6f}  p+ : p- = {pp:.6f} : {pm:.6f}  ln(p+/p-) = {np.log(pp/pm):+.6f}  -2 ln t = {-2*np.log(t):+.6f}")
ts = np.linspace(0.05, 20, 400)
print("J_B (t -> 1/t): max |b(1/t) + b(t)| =", np.max(np.abs(-2 * np.log(1 / ts) - 2 * np.log(ts))))

print("\n== K2 Gibbs-Beziehung Theta*s = rho + p gegen k182")
rows = json.load(open(k182))
print("eta      (rho+p)_M   (rho+p)_T   Verhaeltnis   s(eta)     b(eta)     Delta = b*(rho+p)_M/s")
D = []
for r in rows:
    eta = r["eta"]; t = np.tanh(eta)
    pp, pm = 1 / (1 + t * t), t * t / (1 + t * t)
    s = -(pp * np.log(pp) + pm * np.log(pm)); b = -2 * np.log(t)
    eM = r["M_rho"] + r["M_p"]; eT = r["T_rho"] + r["T_p"]
    d = b * eM / s; D.append((eta, d))
    print(f"{eta:7.4f}  {eM:+.6f}   {eT:+.6f}   {eT/eM:+.6f}     {s:.6f}   {b:+.6f}   {d:.6f}")
sel = [d for e, d in D if 0.1 <= e <= 2]
print(f"K2a Vorzeichen: (rho+p)_M > 0 und (rho+p)_T < 0 in allen Zeilen: {all(r['M_rho']+r['M_p'] > 0 and r['T_rho']+r['T_p'] < 0 for r in rows)}")
print("K2b Verhaeltnis (rho+p)_T/(rho+p)_M: Soll -1 (gleiche Entropie, umgekehrte Temperatur); Ist -1/3 in allen Zeilen")
print(f"K2c Delta(eta) auf [0,1; 2]: min {min(sel):.4f}, max {max(sel):.4f}, max/min = {max(sel)/min(sel):.3f} (konstant auf 5 %: {max(sel)/min(sel) <= 1.05})")
print("     analytisch: (rho+p)_M = m/cosh(eta);  Delta/m = -2 ln tanh(eta) / (cosh(eta) s(eta))")

print("\n== K3/K4 OP5-Familie bei t0 = 1/2 (Punkt 48): u1 = (cos chi, e^{i phi} sin chi, 0), u2 = e3")
M = np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]])
C = np.diag([1.0, -1.0, 0.0]) / 4
t0 = 0.5

def jets(chi, phi, Cd, Cr):
    """J, J', J'' der Ablesung J = Spur(u^dagger Cr u) unter i u' = [M + Cd/t^3] u bei t0."""
    u = np.zeros((3, 2), complex); u[0, 0] = np.cos(chi); u[1, 0] = np.exp(1j * phi) * np.sin(chi); u[2, 1] = 1
    Hm = M + Cd / t0**3
    ud = -1j * Hm @ u
    udd = -1j * ((-3 * Cd / t0**4) @ u + Hm @ ud)
    tr = lambda A: np.trace(A).real
    return tr(u.conj().T @ Cr @ u), 2 * tr(u.conj().T @ Cr @ ud), 2 * (tr(ud.conj().T @ Cr @ ud) + tr(u.conj().T @ Cr @ udd))

def scan(lo, hi, Cd, Cr, nchi=799, nphi=1600, bins=None):
    chis = np.linspace(lo, hi, nchi + 2)[1:-1]; phis = np.linspace(0, 2 * np.pi, nphi + 1)[:-1]
    n = 0; nacc = 0; nph = 0; per = {}
    for i, chi in enumerate(chis):
        for phi in phis:
            J, Jd, Jdd = jets(chi, phi, Cd, Cr)
            n += 1
            if J <= 0: continue
            h = (Jd / J - 1 / t0) / 3; hd = (Jdd / J - (Jd / J)**2 + 1 / t0**2) / 3
            if h > 0 and hd + h * h > 0:
                nacc += 1; nph += hd > 0
                if bins:
                    k = min(int((chi - lo) / (hi - lo) * bins), bins - 1)
                    a, b = per.get(k, (0, 0)); per[k] = (a + 1, b + (hd > 0))
    return n, nacc, nph, per

n, na, nphm, per = scan(0, np.pi / 4, C, C, bins=5)
print(f"M-Lesart (chi < pi/4, Ablesung +J): Anteil H, ae > 0: {na/n:.4f}; davon w < -1: {nphm/na:.4f}   (Punkt 48: 0,0260 und 0,925)")
fM = nphm / na
print("K4 Trend in chi (kalt -> heiss), fuenf Abschnitte: " + "; ".join(f"[{k}] n = {per.get(k,(0,0))[0]}, Phantom {per[k][1]/per[k][0]:.3f}" if per.get(k, (0, 0))[0] else f"[{k}] n = 0" for k in range(5)))
for nm, Cd in (("T1 (nur Ablesung vertauscht)", C), ("T2 (Ablesung und Dynamik vertauscht)", -C)):
    n, na, nph, per = scan(np.pi / 4, np.pi / 2, Cd, -C, bins=5)
    f = nph / na if na else float('nan')
    print(f"T-Lesart {nm}: Anteil H, ae > 0: {na/n:.4f}; davon w < -1: {f:.4f}; Differenz zur M-Lesart {100*(f-fM):+.2f} Punkte; K3 erfuellt: {f - fM >= 0.05}")
    print("   Abschnitte in chi (pi/4 -> pi/2): " + "; ".join(f"[{k}] n = {per[k][0]}, Phantom {per[k][1]/per[k][0]:.3f}" if per.get(k, (0, 0))[0] else f"[{k}] n = 0" for k in range(5)))
