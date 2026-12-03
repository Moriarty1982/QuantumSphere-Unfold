"""H392 k620: Kernblock (Kern = span{e0,e8}, z = (phi, chi)) der Gruppe aus H390/H391, invariante Quartiken/Quadratiken.
Konstruktion uebernommen aus ../restgruppe_kopien_h391/k619_test_h391.py (Sedenionen, L8, R8, C16, J_B, X, J_L, G, psi).
Aufruf aus diesem Ordner: python3 k620_kern.py > k620_out.txt"""
import numpy as np
from scipy.linalg import expm
nrm = np.linalg.norm
N = 16
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N); I = np.eye(N)
L = lambda i: np.array([mul(E[i], E[k]) for k in range(N)]).T
R = lambda i: np.array([mul(E[k], E[i]) for k in range(N)]).T
L8, R8 = L(8), R(8); L8i = np.linalg.inv(L8)
G = -0.5 * L8 - R8
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = L8i @ R8
KER = [0, 8]
def rot(d):
    M = np.eye(N)
    for i in range(1, 8):
        M[i, i] = np.cos(d); M[i + 8, i + 8] = np.cos(d); M[i + 8, i] = np.sin(d); M[i, i + 8] = -np.sin(d)
    return M
PSI = rot(2 * np.pi / 3)
kb = lambda M: M[np.ix_(KER, KER)]
def rd(M): return np.round(M, 9) + 0.0
def ang(M):  # Drehwinkel/pi falls Drehung
    return np.arctan2(M[1, 0], M[0, 0]) / np.pi
def kind(M):
    if nrm(M @ M.T - np.eye(2)) > 1e-9: return "nicht orthogonal"
    d = np.linalg.det(M)
    if d > 0: return "Drehung %+.4f pi" % ang(M)
    ev = np.linalg.eigh((M + M.T) / 2)  # Spiegelung: Achse = Eigenvektor zu +1
    v = ev[1][:, np.argmax(ev[0])]
    return "Spiegelung an Achse %.2f Grad" % (np.degrees(np.arctan2(v[1], v[0])) % 180)

print("=" * 100); print("H392 (k620) Kernblock, Kern = span{e0,e8}, z = (phi,chi) = (Koeff. e0, Koeff. e8)"); print("=" * 100)
print("Kernbloecke ([[00,08],[80,88]] der 16x16-Matrizen; Zeilen = Bild):")
for nm, M in (("L8", L8), ("R8", R8), ("G", G), ("C16", C16), ("J_B", JB), ("X", X), ("J_L", JL), ("psi", PSI)):
    print("  %-4s %s  -> %s" % (nm, rd(kb(M)).tolist(), kind(kb(M)) if nm not in ("L8","R8","G") else "(schiefsymmetrisch)"))
print("\n=== 1: Kernbloecke U_t = e^{tG}, t = k pi/3 ===")
print(" k   Kernblock                                   Art                       Soll Drehwinkel -3t/2 (pi)")
for k in range(7):
    U = expm(k * np.pi / 3 * G); B = kb(U)
    print(" %d   %-42s  %-24s  %+.4f" % (k, rd(B).tolist(), kind(B) if nrm(B-np.eye(2))>1e-9 else "Identitaet", -1.5*k/3))
print("U_{2pi/3}|Kern = -1: %s (Rest %.1e); U_{4pi/3}|Kern = +1: %s (Rest %.1e); psi|Kern = 1: %s (Rest %.1e)" % (
    nrm(kb(expm(2*np.pi/3*G)) + np.eye(2)) < 1e-9, nrm(kb(expm(2*np.pi/3*G)) + np.eye(2)), nrm(kb(expm(4*np.pi/3*G)) - np.eye(2)) < 1e-9,
    nrm(kb(expm(4*np.pi/3*G)) - np.eye(2)), nrm(kb(PSI) - np.eye(2)) < 1e-9, nrm(kb(PSI) - np.eye(2))))
print("Kopien-Z3 auf dem Kern: U_{2pi/3} -> -1, U_{4pi/3} -> +1 (= psi^-1 -> 1), psi -> 1 ; erzeugte Kopien-Gruppe {1,-psi,psi^-1,-1,psi,-psi^-1} bildet auf {+1,-1} ab.")
print("Kopien-Z3 allein (psi, psi^2) auf dem Kern: triviale Wirkung (Identitaet).")
print("Kern-Block-Identitaeten: J_L|Kern = 1: %s ; X|Kern = J_B|Kern: %s ; J_B|Kern = Tausch phi<->chi: %s" % (
    nrm(kb(JL)-np.eye(2))<1e-9, nrm(kb(X)-kb(JB))<1e-9, nrm(kb(JB)-np.array([[0,1],[1,0]]))<1e-9))
# Gruppe erzeugen
gens = {"U_{pi/3}": kb(expm(np.pi/3*G)), "psi": kb(PSI), "C16": kb(C16), "J_B": kb(JB), "X": kb(X), "J_L": kb(JL)}
def key(M): return tuple(np.round(M, 6).flatten() + 0.0)
def gen_group(gs):
    grp = {key(np.eye(2)): np.eye(2)}
    ch = True
    while ch:
        ch = False
        for A in list(grp.values()):
            for g in gs:
                P = A @ g
                if key(P) not in grp: grp[key(P)] = P; ch = True
    return list(grp.values())
Gk = gen_group(list(gens.values()))
print("\nErzeugte Gruppe auf dem Kern (alle Erzeuger): Ordnung %d" % len(Gk))
for M in sorted(Gk, key=lambda M: (np.linalg.det(M) < 0, np.arctan2(M[1,0],M[0,0]))): print("   ", rd(M).tolist(), kind(M))
rots = [M for M in Gk if np.linalg.det(M) > 0]; refl = [M for M in Gk if np.linalg.det(M) < 0]
print("  Drehungen: %d (Winkel/pi: %s), Spiegelungen: %d" % (len(rots), sorted(round(ang(M) % 2, 4) for M in rots), len(refl)))
g0 = kb(expm(np.pi/3*G)); c = kb(C16)
def order(M): return next(n for n in range(1, 50) if nrm(np.linalg.matrix_power(M, n) - np.eye(2)) < 1e-9)
print("  Ordnung U_{pi/3}|Kern: %d ; C: %d ; J_B: %d ; C J_B Ordnung %d ; Relation C r C = r^-1: %s" % (order(g0), order(c), order(kb(JB)), order(c @ kb(JB)), nrm(c @ g0 @ c - np.linalg.inv(g0)) < 1e-9))
print("  => Diedergruppe D4 (Ordnung 8): %s" % (len(Gk) == 8 and order(g0) == 4 and nrm(c @ g0 @ c - np.linalg.inv(g0)) < 1e-9))
print("  Untergruppen: nur Drehungen (U_{pi/3}) Z4 ; mit C16 und J_B/X: Spiegelungen an Achsen 0/90 Grad (C16) und 45/135 Grad (J_B, X); J_L, psi trivial.")
Z6 = gen_group([kb(expm(np.pi/3*G))]); print("  Nur Fluss-Restgruppe {U_{k pi/3}}: Ordnung %d (Z4, da U_{2pi/3}=-1 auf Kern)" % len(Z6))
Gk_nocop = gen_group([kb(expm(np.pi/3*G)), kb(C16)])
print("  Fluss + C16 allein: Ordnung %d ; Fluss + J_B allein: Ordnung %d" % (len(Gk_nocop), len(gen_group([kb(expm(np.pi/3*G)), kb(JB)]))))
Z3k = gen_group([kb(expm(2*np.pi/3*G)), kb(PSI)]); print("  Kopien-Z3-Gruppe (U_{2pi/3}, U_{4pi/3}, psi) auf dem Kern: Ordnung %d = {+1,-1}" % len(Z3k))

# ---------------------------------------------------------------- 2
mon = [(4,0),(3,1),(2,2),(1,3),(0,4)]
rng = np.random.default_rng(1); Z = rng.normal(size=(40, 2))
def mvec(z): return np.array([z[0]**p * z[1]**q for p, q in mon])
def inv_null(group):
    A = []
    for M in group:
        for z in Z: A.append(mvec(M @ z) - mvec(z))
    u, s, vt = np.linalg.svd(np.array(A)); r = (s > 1e-9).sum(); return vt[r:], s
print("\n=== 2: homogene Quartiken c0 phi^4 + c1 phi^3 chi + c2 phi^2 chi^2 + c3 phi chi^3 + c4 chi^4 ===")
for nm, grp in (("volle Gruppe (D4)", Gk), ("nur Kopien-Z3 (U_{2pi/3}, psi)", Z3k), ("nur Drehungen Z4", Z6), ("Fluss + C16", Gk_nocop)):
    ns, s = inv_null(grp)
    print("  %-34s invariante Quartiken: Dimension %d; Basis (c0..c4): %s" % (nm, len(ns), [np.round(v / np.abs(v).max(), 6).tolist() for v in ns]))
print("  Erwartung D4: V = a(phi^4+chi^4) + b phi^2 chi^2 (c1=c3=0, c0=c4=a, c2=b): Dimension 2. Kopien-Z3: alle 5 (da -1).")
print("  Winkelform V(theta) = a - (2a-b)/4 sin^2(2theta) ; stationaer: sin 4theta = 0, theta = k*45 Grad (mod 90 Symmetrie): Achsen 0,90 (V=a) und 45,135 (V=(2a+b)/4)")
print("  Krümmung d^2V/dtheta^2 (auf |z|=1): bei 0 Grad: -2(2a-b); bei 45 Grad: +2(2a-b). 2a-b>0: Minimum bei 45 Grad (K=2/3), Maximum bei 0; 2a-b<0 umgekehrt; 2a-b=0: V=const (alle theta; entartet)")
th = np.linspace(0, np.pi/2, 9)
for (a, b) in ((1, 0), (1, 1), (1, 3), (1, 2), (0, 1), (1, -2)):
    V = lambda t: a*(np.cos(t)**4 + np.sin(t)**4) + b*np.cos(t)**2*np.sin(t)**2
    h = 1e-4; d2 = lambda t0: (V(t0+h) - 2*V(t0) + V(t0-h)) / h**2
    print("   a=%+d b=%+d: 2a-b=%+d ; V''(0)=%+.4f (soll %+.1f) ; V''(45)=%+.4f (soll %+.1f)" % (a, b, 2*a-b, d2(0), -2*(2*a-b), d2(np.pi/4), 2*(2*a-b)))
print("  Kopien-Z3 allein: Drehung -1 und Identitaet: V(-z)=V(z) fuer alle Quartiken -> alle 5 Koeffizienten frei: keine Richtungswahl.")

# ---------------------------------------------------------------- 3
print("\n=== 3: Bestandsquartiken (z in e0,e8 eingebettet, 16-dim Formen) ===")
def emb(z): v = np.zeros(N); v[0] = z[0]; v[8] = z[1]; return v
forms = {"|z|^4": lambda v: (v @ v)**2, "<z,G^2 z>^2": lambda v: (v @ G @ G @ v)**2, "<z,J_B z>^2": lambda v: (v @ JB @ v)**2,
         "<z,L8 z>^2": lambda v: (v @ L8 @ v)**2, "<z,C16 z>^2": lambda v: (v @ C16 @ v)**2, "<z,J_L z>^2": lambda v: (v @ JL @ v)**2,
         "<z,X z>^2": lambda v: (v @ X @ v)**2, "(3/2(phi^2-chi^2))^2": None}
Zs = rng.normal(size=(30, 2))
print("%-22s %-9s %-9s %-9s %-9s %-9s  a      b      2a-b   Rest   Minimum bei" % ("Quartik", "c0", "c1", "c2", "c3", "c4"))
tab = {}
for nm, f in forms.items():
    if f is None: g = lambda z: (1.5*(z[0]**2 - z[1]**2))**2
    else: g = lambda z, f=f: f(emb(z))
    A = np.array([mvec(z) for z in Zs]); y = np.array([g(z) for z in Zs])
    c, *_ = np.linalg.lstsq(A, y, rcond=None); res = nrm(A @ c - y)
    a, b = c[0], c[2]; tab[nm] = (a, b)
    s = 2*a - b
    where = "alle theta (V=const)" if abs(s) < 1e-9 and nrm(c[[0,1,3,4]] - [a,0,0,a]) < 1e-9 and abs(b-2*a)<1e-9 else ("45 Grad" if s > 1e-9 else ("0 Grad" if s < -1e-9 else "—"))
    if abs(c).max() < 1e-12: where = "Null (Form verschwindet auf Kern)"
    print("%-22s %+8.4f %+8.4f %+8.4f %+8.4f %+8.4f  %+.4f %+.4f %+.4f %.0e  %s" % (nm, *c, a, b, s, res, where))
print("Hinweis: c1=c3=0 und c0=c4 fuer alle (D4-invariant). 2a-b>0 -> Minimum der Quartik bei 45 Grad (K=2/3), <0 -> bei 0 Grad (Achse).")
print("Vergleich H386 B2: Vorzeichen-Zeile oben (J_B, X: -4 -> Minimum bei 0 Grad / Maximum 45; C16, (3/2..)^2: +4 bzw. +9 -> Minimum bei 45 Grad; |z|^4, G^2, J_L: 0; L8: Null).")

# ---------------------------------------------------------------- 4
print("\n=== 4: Quadratische Terme ===")
mq = [(2,0),(1,1),(0,2)]
def qv(z): return np.array([z[0]**p * z[1]**q for p, q in mq])
for nm, grp in (("volle Gruppe D4", Gk), ("nur Kopien-Z3", Z3k), ("nur Drehungen Z4", Z6), ("Fluss + C16", Gk_nocop), ("nur C16 / J_B Spiegelung", [np.eye(2), kb(JB)])):
    A = np.array([qv(M @ z) - qv(z) for M in grp for z in Z]); u, s, vt = np.linalg.svd(A); r = (s > 1e-9).sum(); ns = vt[r:]
    print("  %-26s invariante Quadratiken (d0 phi^2 + d1 phi chi + d2 chi^2): Dim %d, Basis %s" % (nm, len(ns), [np.round(v / np.abs(v).max(), 6).tolist() for v in ns]))
print("  => D4: nur |z|^2 (Dim 1); Kopien-Z3: alle 3 (Dim 3); keine Richtungswahl aus Masse unter D4. (Spiegelung J_B allein laesst phi^2+chi^2 und phi chi frei.)")
print("\nFERTIG")
