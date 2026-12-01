"""k486 (Test H269): Eine Drehung. Flavor-i := Erzeuger der Kopien-Drehung (2G auf Richtungen); stellt der Kopien-Kommutator die Flavor-Algebra
[j_ab, j_bc] = i j_ac dar, und mit welchem Woerterbuch-Vorzeichen sigma? Vorab: Vorab_H269_Eine_Drehung.md (Commit 9177e36).
Sedenionen per Cayley-Dickson wie k481/k484; Gesamtmodell ueber k485 (Maschinerie k475/k482).
Aufruf aus diesem Ordner: python3 k486_test_h269.py > k486_out.txt
"""
import os, io, contextlib
import numpy as np
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__))
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
E8 = basis(8)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def Gop(x): return -0.5 * mul(E8, x) - mul(x, E8)
Gm = np.array([Gop(basis(i)) for i in range(16)]).T          # Matrix von G (Spalten = Bilder der Basis)
def com(a, b): return mul(a, b) - mul(b, a)

print("=" * 100); print("H269 (k486)  Eine Drehung: Flavor-i = Erzeuger der Kopien-Drehung; Kopien-Kommutator gegen Flavor-Algebra"); print("=" * 100)
# Kopien-Richtungen: Quaternionen-Tripel in den imaginaeren Oktonionen
e1, e2 = basis(1), basis(2); e12 = mul(e1, e2)
print(f"\nVorpruefung: e1 e2 = Basis {np.flatnonzero(np.abs(e12) > 0.5)} mit Vorzeichen {e12[np.abs(e12) > 0.5]}")
TRIP = {"H242: n2 = n0 n1": (e1, e2, e12), "gespiegelt: n2 = -n0 n1": (e1, e2, -e12)}
# Drehung pruefen: exp(theta G) u(phi, n) = u(phi - theta/2, n)
th = 0.7; worst = 0
for k in range(3):
    for n in TRIP["H242: n2 = n0 n1"]:
        worst = max(worst, np.abs(expm(th * Gm) @ u(2 * np.pi * k / 3, n) - u(2 * np.pi * k / 3 - th / 2, n)).max())
print(f"  exp(theta G) u(phi, n) = u(phi - theta/2, n): max Rest {worst:.1e}  (Phase Lesart A: delta = theta/2)")
# Flavor-Algebra
def jab(a, b): M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
EDGES = [(0, 1), (1, 2), (0, 2)]; J = [jab(*e) for e in EDGES]
OPPK = {(1, 2): 0, (0, 2): 1, (0, 1): 2}                     # Kante -> Kopie des gegenueberliegenden Orts
CF = {}
for x in range(3):
    for y in range(3):
        if x == y: continue
        Cm = J[x] @ J[y] - J[y] @ J[x]
        coef = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / np.real(np.trace((1j * J[g]).conj().T @ (1j * J[g]))) for g in range(3)]
        assert np.allclose(sum(c * 1j * J[g] for g, c in enumerate(coef)), Cm)
        CF[(x, y)] = coef
print("  Flavor-Algebra [j_e, j_f] = sum_g c_g i j_g:", {f"{EDGES[x]}{EDGES[y]}": [round(c) for c in v] for (x, y), v in CF.items()})

def resid(delta, trip, sigma):
    X = [u(2 * np.pi * OPPK[e] / 3 - delta, trip[OPPK[e]]) for e in EDGES]          # Woerterbuch j_e <-> sigma X_e
    Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com(sigma * X[x], sigma * X[y]))
        Rs.append(sigma * sum(c * 2 * (Gm @ X[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    r = np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))
    return r, lam

print("\nT1 (nicht blind): Phasen delta, bei denen die Pruefgleichung loesbar ist (Rest < 1e-9, lambda > 0)")
grid = np.radians(np.arange(0, 360, 0.25))
for name, trip in TRIP.items():
    sols = []
    for d in grid:
        for sg in (1, -1):
            r, lam = resid(d, trip, sg)
            if r < 1e-9 and lam > 0: sols.append((round(np.degrees(d), 2), sg, round(lam, 6)))
    print(f"  {name}: Loesungen (delta Grad, sigma, lambda) = {sols}")
    rmin = min(min(resid(d, trip, sg)[0] for sg in (1, -1)) for d in grid)
    print(f"     kleinster Rest ueber das Gitter: {rmin:.1e};  Rest bei delta = 0 (sigma +-): {resid(0, trip, 1)[0]:.3f}, {resid(0, trip, -1)[0]:.3f}")

print("\nT2 (blind): Vorzeichen sigma bei delta = +pi/6 (Baum, positiver Zweig)")
sig = {}
for name, trip in TRIP.items():
    rr = {sg: resid(np.pi / 6, trip, sg) for sg in (1, -1)}
    ok = [sg for sg, (r, lam) in rr.items() if r < 1e-9 and lam > 0]
    sig[name] = ok
    print(f"  {name}: sigma +1: Rest {rr[1][0]:.1e}, lambda {rr[1][1]:+.4f};  sigma -1: Rest {rr[-1][0]:.1e}, lambda {rr[-1][1]:+.4f}  -> loesend: {ok}")
for name, trip in TRIP.items():
    rr = {sg: resid(-np.pi / 6, trip, sg) for sg in (1, -1)}
    ok = [sg for sg, (r, lam) in rr.items() if r < 1e-9 and lam > 0]
    print(f"  Kontrolle delta = -pi/6, {name}: loesend {ok}")

print("\nT3 (blind): Gesamtmodell mit s = sigma (H242-Orientierung)")
K485 = os.path.join(HERE, "..", "bit_suche_h268", "k485_test_h268.py")
ns = {"__name__": "k485_import", "__file__": K485}
cwd = os.getcwd(); os.chdir(os.path.dirname(K485))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K485).read(), ns)
os.chdir(cwd)
s_list = sig["H242: n2 = n0 n1"]
for s in s_list:
    r = ns["case"](s, 1, "id", False)
    print(ns["line"](f"s = {s:+d} (s_b +1, pi = id, ohne K)", r))
okT3 = len(s_list) == 1 and ns["case"](s_list[0], 1, "id", False)["ok"]
h242 = sig["H242: n2 = n0 n1"]; mir = sig["gespiegelt: n2 = -n0 n1"]
if len(h242) == 1 and h242[0] == 1 and okT3:
    verdict = "trägt" if (len(mir) == 1 and mir[0] == -1) is False else "trägt teilweise (sigma haengt an der Tripel-Orientierung; H242 legt sie fest?)"
elif len(h242) == 1 and h242[0] == -1:
    verdict = "widerlegt (H242-Orientierung gibt sigma = -1)"
elif not h242:
    verdict = "widerlegt (bei delta = +pi/6 nicht loesbar)"
else:
    verdict = "trägt teilweise"
print(f"\nsigma (H242) = {h242}, sigma (gespiegelt) = {mir}")
print(f"Urteil-Vorschlag nach Vorab (Orientierungsfrage im Ergebnis zu bewerten): {verdict}")
print("Ende k486.")
