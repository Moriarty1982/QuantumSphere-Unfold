"""k468 (Test H251): Chiralitaet der Feldgleichung (L statt R) und Orientierung der Fourier-Dualitaet.
Vorab: Vorab_H251_Chiralitaet_Orientierung.md (Commit 189b11b). Produkt wie k464: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)).
Aufruf aus diesem Ordner: python3 k468_test_h251.py > k468_out.txt
"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(468)
N = 16


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
G = -0.5 * LB[8] - RB[8]
S = lambda t: expm(t * G)


def u(t, p7):
    v = np.zeros(N); v[1:8] = np.cos(t) * p7; v[9:16] = np.sin(t) * p7; return v


KERN = [0, 8]


def split(F):
    k = np.zeros(N); k[KERN] = F[KERN]; return k, F - k


def phase_under(J, v0, v):
    """Phase phi mit v = exp(phi J) v0 in der Ebene span{v0, J v0}; Rest, falls v nicht in der Ebene liegt oder J sie nicht erhaelt."""
    n0 = np.linalg.norm(v0)
    if n0 < 1e-12: return np.nan, np.nan
    a = v0 / n0; b = J @ a; nb = np.linalg.norm(b)
    if nb < 1e-12: return np.nan, np.nan
    b = b / nb
    orth = abs(a @ b)
    x, y = v @ a, v @ b
    rest = np.linalg.norm(v - x * a - y * b) / max(np.linalg.norm(v), 1e-300)
    jj = np.linalg.norm(J @ b + a)      # J^2 = -1 auf der Ebene?
    return np.arctan2(y, x), max(rest, orth, jj)


def rates(J, F0, ts=np.linspace(0.05, 1.0, 12)):
    """mittlere Phasenraten d phi/d delta (delta = theta/2) fuer Kern- und Richtungsteil von F(theta) = S(theta) F0 unter der Einheit J."""
    k0, d0 = split(F0); rk, rd, rest = [], [], 0.0
    for t in ts:
        k, d = split(S(t) @ F0)
        pk, ek = phase_under(J, k0, k); pd, ed = phase_under(J, d0, d)
        rk.append(pk / (t / 2)); rd.append(pd / (t / 2)); rest = max(rest, ek if np.isfinite(ek) else 0, ed if np.isfinite(ed) else 0)
    return np.mean(rk), np.std(rk), np.mean(rd), np.std(rd), rest


print("=" * 110)
print("H251 (k468)  Chiralitaet der Feldgleichung und Orientierung der Fourier-Dualitaet")
print("=" * 110)

# ------------------------------------------------------------------ Teil A
print("\nTeil A: Phasen von Kern und Richtungsteil unter L(e8) und R(e8)")
p1 = np.zeros(7); p1[0] = 1
F0 = E[0] + u(0, p1)
for nm, J in (("L(e8)", LB[8]), ("R(e8)", RB[8])):
    mk, sk, md, sd, rest = rates(J, F0)
    print(f"  A{'1' if nm == 'L(e8)' else '2'} Einheit {nm}: Kernphase / delta = {mk:+.6f} (Streuung {sk:.1e}), Richtungsphase / delta = {md:+.6f} (Streuung {sd:.1e}), "
          f"Rest {rest:.1e};  Verhaeltnis Kern : Richtung = {mk/md:+.4f}")
# Wirkung von R(e8) auf u_theta und 1 (blind in A2)
t0 = 0.37
for nm, J in (("L(e8)", LB[8]), ("R(e8)", RB[8])):
    v = J @ u(t0, p1)
    best = min(((s, abs(np.linalg.norm(v - u(t0 + s, p1)))) for s in (np.pi / 2, -np.pi / 2)), key=lambda q: q[1])
    print(f"     {nm} u_theta(p) = u_(theta {'+' if best[0] > 0 else '-'} pi/2)(p): Rest {best[1]:.1e};  {nm}*1 = e8: {np.abs(J @ E[0] - E[8]).max():.1e}, {nm}*e8 = -1: {np.abs(J @ E[8] + E[0]).max():.1e}")
# A3: eichinvariante Kernphase des Fourier-Duals (wie H250)
T = np.array([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], float); w = np.exp(2j * np.pi / 3)
cols = []
for k in range(3):
    ev, V = np.linalg.eig(T); v = V[:, np.argmin(abs(ev - w ** k))]; v = v / np.linalg.norm(v); cols.append(v * np.exp(-1j * np.angle(v[0])))
Fc = np.column_stack(cols); Par = np.eye(3)[:, [0, 2, 1]]
Phi = lambda d: np.exp(1j * d) * T + np.exp(-1j * d) * T @ T
dtest = 0.31
for nm, F in (("F ", Fc), ("F'", Fc @ Par)):
    M = Fc.conj().T @ (F @ Phi(dtest) @ F.conj().T) @ Fc
    ph = np.angle(M[0, 1] * M[1, 2] * M[2, 0])
    print(f"  A3 Dual {nm}: arg(P01 P12 P20) / delta = {ph/dtest:+.6f}  (Feld im Lepton-Sektor: e^(+i delta))")
mk, _, md, _, _ = rates(LB[8], F0)
sel = "F" if np.sign(mk / md) == -1 else "F'"
print(f"  Kriterium A: Verhaeltnis unter L(e8) = {mk/md:+.4f} -> Dual mit gleicher Kernphase: {sel}")

# ------------------------------------------------------------------ Teil B
print("\nTeil B (blind): Robustheit ueber zufaellige p und Startwerte")
signs = {"L(e8)": [], "R(e8)": []}; ratios = {"L(e8)": [], "R(e8)": []}; worst = 0.0
for trial in range(200):
    p = rng.normal(size=7); p /= np.linalg.norm(p)
    lam, mu = rng.normal(size=2)
    for F0v in (E[0] + u(0, p), E[8] + u(0, p), lam * E[0] + mu * E[8] + u(0, p)):
        for nm, J in (("L(e8)", LB[8]), ("R(e8)", RB[8])):
            mk, sk, md, sd, rest = rates(J, F0v, ts=np.linspace(0.1, 0.9, 5))
            if nm == "L(e8)": worst = max(worst, rest)
            ratios[nm].append(mk / md); signs[nm].append(np.sign(mk / md))
for nm in signs:
    r = np.array(ratios[nm]); s = np.array(signs[nm])
    print(f"  {nm}: Verhaeltnis Kern : Richtung min {np.nanmin(r):+.4f}, max {np.nanmax(r):+.4f};  Vorzeichen -: {int(np.sum(s < 0))}, +: {int(np.sum(s > 0))}  (von {len(s)})")
print(f"  groesster Rest (Ebene/J^2) unter L(e8): {worst:.1e}")
print("  sieben Richtungsebenen einzeln (F0 = 1 + u_0(e_i)):")
row = []
for i in range(7):
    p = np.zeros(7); p[i] = 1
    mk, _, md, _, rest = rates(LB[8], E[0] + u(0, p))
    row.append(f"e{i+1}: {mk/md:+.3f}")
print("    L(e8): " + ", ".join(row))
row = []
for i in range(7):
    p = np.zeros(7); p[i] = 1
    mk, _, md, _, rest = rates(RB[8], E[0] + u(0, p))
    row.append(f"e{i+1}: {mk/md:+.3f}")
print("    R(e8): " + ", ".join(row))

# ------------------------------------------------------------------ Teil C
print("\nTeil C (blind): chiraler Term der gemischten Relation, E_i = L_i L_(8+i)")
print(f"  {'i':>2s} {'E_i^2+1':>9s} {'E_i u_th(e_i)':>16s} {'E_i 1':>12s} {'E_i e8':>12s}  Verhaeltnis Kern:Richtung unter E_i")
for i in range(1, 8):
    Ei = LB[i] @ LB[8 + i]
    p = np.zeros(7); p[i - 1] = 1
    sq = np.abs(Ei @ Ei + np.eye(N)).max()
    v = Ei @ u(t0, p)
    cand = {"u(th-pi/2)": u(t0 - np.pi / 2, p), "u(th+pi/2)": u(t0 + np.pi / 2, p)}
    dname = min(cand, key=lambda k: np.linalg.norm(v - cand[k])); drest = np.linalg.norm(v - cand[dname])
    k1 = Ei @ E[0]; k8 = Ei @ E[8]
    kn1 = "+e8" if np.allclose(k1, E[8]) else ("-e8" if np.allclose(k1, -E[8]) else f"anders(|{np.linalg.norm(k1):.2f}|)")
    kn8 = "-1" if np.allclose(k8, -E[0]) else ("+1" if np.allclose(k8, E[0]) else f"anders(|{np.linalg.norm(k8):.2f}|)")
    # Kern-/Richtungsphasen von F(theta) unter E_i (Ebene von e_i)
    mk, sk, md, sd, rest = rates(Ei, E[0] + u(0, p))
    print(f"  {i:2d} {sq:9.1e} {dname:>12s} ({drest:.0e}) {kn1:>12s} {kn8:>12s}  {mk/md if np.isfinite(mk) and md else float('nan'):+.4f} (Rest {rest:.1e})")
print("  Vergleich: L(e8) u_th = u(th-pi/2), L(e8) 1 = +e8, L(e8) e8 = -1")

# ------------------------------------------------------------------ Teil D
print("\nTeil D (nicht blind): Anker und Majorana")
print("  Steigung aus Teil A: F -> a = -delta + c. Die Konstante c haengt in H250 von den Eigenvektorphasen ab (Wolfram k467b, Faktor cos((p1+p2)/2));")
print("  die eichinvariante Kernphase arg(P01 P12 P20) enthaelt c nicht (Teil A3: reine -3 delta). Die Kernphasen-Bedingung legt den Anker nicht fest.")
print("  Kandidaten (Zahlen aus H250/k466c): Nabe mit delta_nu a = -27,73 (th12 +0,36s, th13 -1,22s, dCP 100,3), Nabe mit delta_e a = -12,73 (th12 +1,60s),")
print("  Baum a = -30 (th12 +0,14s, th13 -1,09s, dCP 101,2); Regel kappa = tan x / cos a (gesetzt).")
print("  Majorana: Die Kernphase e^(-3 i delta) ist fuer alle drei Kopien dieselbe (Kern = span{1, e8} ist kopienunabhaengig) -> globale Phase,")
print("  ordnet der negativen Wurzel keine relative Phase zu. Keine neue Lesart; m_bb bleibt 3,44 oder 3,94 meV.")
print("\nEnde k468.")
