"""k476 (Test H259): Legt die Chiralitaet (Kernphase arg M01 M12 M20) die Zuordnung Z01/Z11 aus H258 fest?
Vorab: Vorab_H259_Zuordnung_Chiralitaet.md (Commit 0386134). Maschinerie k475 (ganzes Skript, Ausgabe unterdrueckt).
Aufruf aus diesem Ordner: python3 k476_test_h259.py > k476_out.txt
"""
import os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K475 = os.path.join(HERE, "..", "kopien_freiheitsgrad_h258", "k475_test_h258.py")
ns = {"__name__": "k475_import", "__file__": K475}
cwd = os.getcwd(); os.chdir(os.path.dirname(K475))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K475).read(), ns)
os.chdir(cwd)
rows, C, m, X, UML, ganti, ip, Rr, D, do_exact = (ns[k] for k in ("rows", "C", "m", "X", "UML", "ganti", "ip", "Rr", "D", "do_exact"))
Z01, Z11 = rows[1], rows[11]
rho0, d0, _ = m.solve(0 * UML, X); C0 = C(rho0, d0)
def kern(M): return np.angle(M[0, 1] * M[1, 2] * M[2, 0])
def orders(P, eps=1e-4):
    f0, fp, fm = kern(C0), kern(C0 + eps * P), kern(C0 - eps * P)
    return (fp - fm) / (2 * eps), (fp + fm - 2 * f0) / eps ** 2
print("=" * 100); print("H259 (k476)  Kernphase arg(M01 M12 M20) des Ladungssektors unter der Stoerung P = lambda L(Delta o)"); print("=" * 100)
print(f"Vakuum: rho {rho0:.6f}, delta_e {np.degrees(d0):.4f} Grad; |C01|, |C12|, |C20| = {abs(C0[0,1]):.6f}, {abs(C0[1,2]):.6f}, {abs(C0[2,0]):.6f}; Kernphase {np.degrees(kern(C0)):+.4f} Grad")
print("\nK1 (nicht blind): erste Ordnung")
K1_ok = True; second = {}
for nm, r in (("Z01", Z01), ("Z11", Z11)):
    for lam in (+1, -1):
        P = lam * r["toP"](do_exact); nP = np.linalg.norm(P)
        f1, f2 = orders(P / nP)
        a = np.degrees(ganti(P)[0])
        print(f"  {nm}, lambda {lam:+d}: Lage {a:+.3f} Grad; d(Kernphase)/d eps = {f1:+.2e} (je Einheit Stoerung), zweite Ordnung {f2:+.6f}")
        K1_ok &= abs(f1) < 1e-9 * max(1, abs(f2)) or abs(f1) < 1e-8
        second[(nm, lam)] = 0.5 * f2 * nP ** 2
fU1, _ = orders(UML / np.linalg.norm(UML))
print(f"  Kontrolle Umlauf-Stoerung: erste Ordnung {fU1:+.6f}")
K1_ok &= abs(fU1) > 1e-3
print(f"  K1: {'erfuellt' if K1_ok else 'nicht erfuellt'}")
print("\nK2 (blind): zweite Ordnung bei der Groesse der Stoerung (kappa aus H258, ||L u|| = 2) und bei kappa*")
dphi_field = 3 * X
print(f"  Feld unter L(e8): Kernphase -3 delta_nu aendert sich beim Versatz um +3x = {np.degrees(dphi_field):+.4f} Grad")
for k, v in second.items(): print(f"  {k[0]}, lambda {k[1]:+d}: Aenderung der Kernphase (2. Ordnung) {np.degrees(v):+.6f} Grad")
s01 = np.sign(second[("Z01", 1)]); s11 = np.sign(second[("Z11", 1)])
sel = [nm for nm, s in (("Z01", s01), ("Z11", s11)) if s > 0]
K2_ok = len(sel) == 1
print(f"  gleicher Sinn wie das Feld (> 0): {sel}  -> K2 {'erfuellt (eindeutig)' if K2_ok else 'nicht erfuellt'}")
print("\nK3 (blind): Bezeichnungsumkehr k -> -k")
res = max(np.abs(Z11["toP"](D[:, i] * 0 + (Rr @ D[:, i])) - Z01["toP"](D[:, i])).max() for i in range(2))
res_m = max(np.abs(Z11["toP"](Rr @ D[:, i]) + Z01["toP"](D[:, i])).max() for i in range(2))
print(f"  L_Z11(R o) = +L_Z01(o)? Rest {res:.1e};  = -L_Z01(o)? Rest {res_m:.1e}")
# allgemein: welche Zuordnung ist L_Z01 o R?
for r in [q for q in rows if q]:
    rp = max(np.abs(r["toP"](Rr @ D[:, i]) - Z01["toP"](D[:, i])).max() for i in range(2))
    rm = max(np.abs(r["toP"](Rr @ D[:, i]) + Z01["toP"](D[:, i])).max() for i in range(2))
    if min(rp, rm) < 1e-10: print(f"  L_Z01 = {'+' if rp < rm else '-'}L_Z{r['n']:02d} o R  (k -> -k bildet Z01 auf Z{r['n']:02d} ab)")
K3_ok = min(res, res_m) < 1e-10
print(f"  K3: {'erfuellt' if K3_ok else 'nicht erfuellt'}")
verdict = "trägt" if (K1_ok and K2_ok) else ("trägt teilweise" if (K1_ok and K3_ok) else "widerlegt")
print(f"\nUrteil nach Vorab: {verdict}  (K1 {K1_ok}, K2 {K2_ok}, K3 {K3_ok})")
print("Ende k476.")
