"""k478 (Test H261): Staerke der theta12-Stoerung aus dem Anteil c_k = (2/3) o_k der Kopien (straffer Rahmen), ohne Regel (iv).
Vorab: Vorab_H261_Staerke_Anteil.md (Commit 6659300). Maschinerie k475 (ganzes Skript, Ausgabe unterdrueckt).
Aufruf aus diesem Ordner: python3 k478_test_h261.py > k478_out.txt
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
rows, X, ganti, kstar, model, do_exact, j01 = (ns[k] for k in ("rows", "X", "ganti", "kstar", "model", "do_exact", "j01"))
r2 = np.sqrt(2)
def dodd(d): return np.array([-np.sin(d + 2 * np.pi * k / 3) for k in range(3)])
def force(d): return 6 * np.sin(6 * d) * dodd(d)

print("=" * 100); print("H261 (k478)  Staerke aus dem Anteil der Kopien am Feld: c = (2/3) o, ohne Regel (iv)"); print("=" * 100)
# T1: straffer Rahmen auf der Kopien-Ebene (2-dim Darstellung der Kopien w_k = (cos 2pi k/3, -sin 2pi k/3), u = (cos d, sin d); Vorzeichen im ersten Lauf falsch gesetzt, korrigiert)
print("\nT1 (nicht blind): straffer Rahmen")
W = np.array([[np.cos(2 * np.pi * k / 3), -np.sin(2 * np.pi * k / 3)] for k in range(3)])
print(f"  sum w_k w_k^T = {np.round(W.T @ W, 12).tolist()} (Soll 3/2 * 1)")
res = 0
for d in np.linspace(0, 2 * np.pi, 13):
    u = np.array([np.cos(d), np.sin(d)]); o = W @ u
    res = max(res, np.abs(u - (2 / 3) * W.T @ o).max(), np.abs(o - np.cos(d + 2 * np.pi * np.arange(3) / 3)).max())
print(f"  u = (2/3) sum o_k w_k und o_k = cos(d + 2pi k/3): Rest {res:.1e}")
T1_ok = res < 1e-12 and np.allclose(W.T @ W, 1.5 * np.eye(2))
print(f"  T1: {'erfuellt' if T1_ok else 'nicht erfuellt'}")

print("\nVolles Modell, Staerke aus der Anteils-Lesart (Faktor 2/3 auf die H258-Normierung), Vorzeichen fuers Fenster")
VAR = [("V1 Versatz Z01", rows[1], do_exact, False), ("V2 Versatz Z11", rows[11], do_exact, True),
       ("V3 Kraft Z01", rows[1], force(np.pi / 6 - X) / 36, True), ("V4 Kraft Z11", rows[11], force(np.pi / 6 - X) / 36, True)]
ok_blind = []
for nm, r, src, blind in VAR:
    for lam in (+1, -1):
        P = lam * (2 / 3) * r["toP"](src); a, kap = ganti(P)[:2]; a = np.degrees(a)
        if -40 <= a <= -18: break
    ks = kstar(np.radians(a))
    print(f"  {nm} ({'blind' if blind else 'nicht blind'}): Lage {a:+.4f} Grad, kappa {kap:.6f}, kappa*(iv) {ks:.6f}, Verhaeltnis {kap/ks:.4f}")
    zz = model("Anteils-Staerke", P)
    if blind:
        good = zz is not None and abs(zz[0]) < 2 and abs(zz[1]) < 1 and abs(zz[2]) < 2 and abs(kap / ks - 1) <= 0.05
        ok_blind.append(good); print(f"    Kriterium: {good}")
# V5 Knotenkopie
P5 = -r2 * np.sin(X) * j01; a5, k5 = ganti(P5)[:2]
print(f"  V5 Knotenkopie (nicht blind): Lage {np.degrees(a5):+.4f} Grad, kappa {k5:.6f}, kappa*(iv) {kstar(a5):.6f}, Verhaeltnis {k5/kstar(a5):.4f}")
model("Knotenkopie", P5)
n_ok = sum(ok_blind)
verdict = "trägt" if (T1_ok and n_ok == len(ok_blind)) else ("trägt teilweise" if n_ok > 0 else "widerlegt")
print(f"\nBlinde Varianten im Kriterium: {n_ok} von {len(ok_blind)}.  Urteil nach Vorab: {verdict}")
print("Ende k478.")
