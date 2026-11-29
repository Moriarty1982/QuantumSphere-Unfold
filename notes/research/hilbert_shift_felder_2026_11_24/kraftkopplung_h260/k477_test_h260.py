"""k477 (Test H260): Kopplung an die Kraft des symmetrischen Kopien-Potentials V = cos 6 delta: P = lambda L(F), F = -V'(delta) do/ddelta.
Vorab: Vorab_H260_Kraftkopplung.md (Commit 0386134). Maschinerie k475 (ganzes Skript, Ausgabe unterdrueckt).
Aufruf aus diesem Ordner: python3 k477_test_h260.py > k477_out.txt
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
rows, X, ganti, kstar, model, do_exact = (ns[k] for k in ("rows", "X", "ganti", "kstar", "model", "do_exact"))
def dodd(d): return np.array([-np.sin(d + 2 * np.pi * k / 3) for k in range(3)])
def force(d): return 6 * np.sin(6 * d) * dodd(d)          # F = -V'(d) do/dd, V = cos 6d
print("=" * 100); print("H260 (k477)  Kraftkopplung: P = lambda L(F(delta_nu)), V_sym = cos 6 delta (Minimum am Baum pi/6)"); print("=" * 100)
Z = {"Z01": rows[1], "Z11": rows[11]}
print("\nS1 (nicht blind): Baum-Anteil und Linearitaet")
S1_ok = True
for nm, r in Z.items():
    t = np.linalg.norm(r["toP"](force(np.pi / 6)))
    n1, n2 = np.linalg.norm(r["toP"](force(np.pi / 6 - X))), np.linalg.norm(r["toP"](force(np.pi / 6 - X / 2)))
    ex = np.log(n1 / n2) / np.log(2)
    print(f"  {nm}: |L(F)| am Baum {t:.1e}; bei x {n1:.6f}, bei x/2 {n2:.6f}, Exponent {ex:.4f}")
    S1_ok &= t < 1e-12 and 0.95 <= ex <= 1.05
print(f"  S1: {'erfuellt' if S1_ok else 'nicht erfuellt'}")
print("\nS2/S3/S4 (blind): Lage, volles Modell, Staerke ohne Anpassung (lambda = 1, ||L u|| = 2)")
S2_ok, S3_ok, S4_ok = True, True, False
for nm, r in Z.items():
    best = None
    for lam in (+1, -1):
        P = lam * r["toP"](force(np.pi / 6 - X)); a, kap = ganti(P)[:2]; a = np.degrees(a)
        if -40 <= a <= -18: best = (lam, P, a, kap)
    PW = r["toP"](do_exact); aW = np.degrees(ganti(PW)[0])
    if best is None:
        print(f"  {nm}: keine Lage im Fenster"); S2_ok = False; continue
    lam, P, a, kap = best; ks = kstar(np.radians(a))
    print(f"  {nm}, lambda {lam:+d}: Lage {a:+.4f} Grad (Versatz-Kopplung H258: {aW:+.4f}; Soll von Hand -30 {'-' if nm=='Z01' else '+'} x = {-30 - np.degrees(X) if nm=='Z01' else -30 + np.degrees(X):+.4f}); "
          f"kappa {kap:.6f}, kappa* {ks:.6f}, Verhaeltnis {kap/ks:.3f}")
    zz = model("Staerke nach Regel (iv)", P * ks / kap)
    S3_ok &= zz is not None and abs(zz[1]) < 1
    S4_ok |= abs(kap / ks - 1) <= 0.10
    # welche Staerke-Konstante waere noetig?
    print(f"    noetige Konstante lambda*V''-Faktor: kappa*/kappa = {ks/kap:.5f}  (V'' = 36 am Baum; kappa/(6 sin 6x |L(do/dd)|) = Normierung)")
print(f"  S2 {S2_ok}, S3 {S3_ok}, S4 {S4_ok}")
verdict = "trägt" if (S1_ok and S2_ok and S3_ok and S4_ok) else ("trägt teilweise" if (S1_ok and S2_ok and S3_ok) else "widerlegt")
print(f"\nUrteil nach Vorab: {verdict}")
print("Ende k477.")
