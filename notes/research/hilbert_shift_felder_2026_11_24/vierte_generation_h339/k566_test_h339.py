# k566 (H339): vierte Generation -- Algebra (vier Phasen, Automorphismus), extrem leicht (Koide nach unten), schwer (Higgs, Z, CKM)
# Aufruf: python3 k566_test_h339.py > k566_out.txt   (Vorab-Notiz: Vorab_H339_Vierte_Generation.md)
import itertools
import numpy as np
from scipy.optimize import minimize, brentq

# ---------- Wandprodukt wie k512 ----------
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
e = [basis(i) for i in range(16)]; E8 = e[8]
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def com(a, b): return mul(a, b) - mul(b, a)
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
def algebra(n):
    edges = [(a, b) for a in range(n) for b in range(a + 1, n)]
    J = []
    for a, b in edges: M = np.zeros((n, n), complex); M[a, b] = 1j; M[b, a] = -1j; J.append(M)
    CF = {}
    for x in range(len(J)):
        for y in range(len(J)):
            if x == y: continue
            Cm = J[x] @ J[y] - J[y] @ J[x]
            CF[(x, y)] = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / 2.0 for g in range(len(J))]
    return edges, CF
ALG = {3: algebra(3), 4: algebra(4)}
I2 = 2 * Gm
def resid(U, sigma):
    edges, CF = ALG[len(U)]
    Y = [0.5 * com(U[a], U[b]) for (a, b) in edges]
    Ls = np.array([com(Y[x], Y[y]) for (x, y) in CF]); Rs = np.array([sigma * sum(c * (I2 @ Y[g]) for g, c in enumerate(cf)) for cf in CF.values()])
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)

print("=" * 100); print("H339 (k566)  Vierte Generation: Algebra, extrem leicht, schwer"); print("=" * 100)
D = np.pi / 12
tN = (e[1], e[2], e[4]); n3 = mul(mul(tN[0], tN[1]), tN[2]); k3, s3 = idx(n3)
print(f"\nLage (N): n0, n1, n2 = e1, e2, e4; vierte Richtung n3 = (n0 n1) n2 = {'+' if s3 > 0 else '-'}e{k3}")
# Kontrolle H295
U3 = [u(2 * np.pi * k / 3 - D, tN[k]) for k in range(3)]
print(f"  Kontrolle H293/H295: drei Felder am Baum, Rest sigma=+1: {resid(U3, 1)[0]:.1e};  viertes Feld bei alpha3 = 0: Rest^2 = {resid(U3 + [u(0.0, n3)], 1)[0]**2:.6f} (17/18 = {17/18:.6f})")

DIRS4 = list(tN) + [n3]
rng = np.random.default_rng(566)
def r4(al, sg):
    r, lam = resid([u(a, n) for a, n in zip(al, DIRS4)], sg)
    return r if lam > 0 else 1.0 + r

print("\nT1 (a) vier freie Phasen: volles Gitter mod 180 Grad, Schritt 7,5 Grad (24^4 Punkte je sigma); Nullstellen (Rest < 1e-9, sigma*lambda > 0)")
# u(a + pi, n) = -u(a, n): Stroeme bilinear, daher genuegt mod 180 Grad
grid = np.radians(np.arange(0, 180, 7.5))
sols = []; near = 0
for al in itertools.product(grid, repeat=4):
    U = [u(a, n) for a, n in zip(al, DIRS4)]
    for sg in (1, -1):
        r, lam = resid(U, sg)
        if lam > 0 and r < 1e-9: sols.append((sg, np.array(al), r))
        elif lam > 0 and r < 0.05: near += 1
print(f"  Loesungen: {len(sols)} (sigma +1: {sum(1 for s in sols if s[0] == 1)}, sigma -1: {sum(1 for s in sols if s[0] == -1)});  Gitterpunkte mit 1e-9 <= Rest < 0,05: {near}")
def dist_mod(x, m): y = np.mod(x, m); return min(y, m - y)
klassen = {}
kop = 0
for sg, al, r in sols:
    dd = tuple(int(round(np.degrees(dist_mod(al[a] - al[0], np.pi)))) for a in range(1, 4))
    a0 = int(round(np.degrees(np.mod(al[0], np.pi)) * 2)) / 2
    klassen.setdefault((sg, dd), []).append(a0)
    for t in itertools.combinations(range(4), 3):
        ph = np.sort(np.mod(al[list(t)], 2 * np.pi))
        # Kopienabstand 2pi/3 mod pi (Feldvorzeichen frei): Differenzen = +-60 Grad mod 180
        dif = [dist_mod(ph[1] - ph[0], np.pi), dist_mod(ph[2] - ph[1], np.pi), dist_mod(ph[2] - ph[0], np.pi)]
        if all(abs(x - np.pi / 3) < 1e-6 for x in dif): kop += 1
for k, v in sorted(klassen.items()):
    print(f"  sigma {k[0]:+d}, |alpha_k - alpha_0| mod 180 = {k[1]}: alpha_0 in {sorted(set(v))}")
print(f"  T1 (b) Loesungen mit drei Phasen im Kopienabstand (60 Grad mod 180): {kop}")
print("  T1 (c) Z4-Lage alpha_k = alpha0 + k pi/2: Rest je sigma (sigma*lambda > 0)")
for a0d in (0, 7.5, 15, 30, 45, 60, 75):
    a0 = np.radians(a0d); al = [a0 + k * np.pi / 2 for k in range(4)]
    rr = [resid([u(a, n) for a, n in zip(al, DIRS4)], sg) for sg in (1, -1)]
    print(f"    alpha0 = {a0d:5.1f} Grad: sigma +1 Rest {rr[0][0]:.2e} (lambda {rr[0][1]:+.4f}); sigma -1 Rest {rr[1][0]:.2e} (lambda {rr[1][1]:+.4f});  cos^2 6a0 = {np.cos(6*a0)**2:.4f}")
print("  Drei Kopienphasen + vierte frei (H295 T4) zum Vergleich, Minimierung ueber alpha3 und delta:")
best = 9
for sg in (1, -1):
    for _ in range(30):
        x0 = rng.uniform(0, 2 * np.pi, 2)
        f = lambda p: r4([2 * np.pi * k / 3 - p[0] for k in range(3)] + [p[1]], sg) ** 2
        res = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-20, "maxiter": 1500})
        best = min(best, np.sqrt(res.fun))
print(f"    kleinster Rest ueber (delta, alpha3, sigma): {best:.6f}  (Rest^2 = {best**2:.6f})")

# Lage (G) als Kontrolle: Generationen auf Gerade e1,e2,e3; Komplement e4..e7 -> vierte = e4 (keine Gerade mit allen)
k12, s12 = idx(mul(e[1], e[2])); tG = (e[1], e[2], s12 * e[k12])
cand = [e[i] for i in range(1, 8) if i not in (1, 2, k12)]
print(f"\n  Kontrolle Lage (G) e1, e2, e{k12}: viertes Feld auf jeder der 4 uebrigen Richtungen, Minimierung ueber (delta, alpha3)")
for n4 in cand:
    bestG = 9
    for sg in (1, -1):
        for _ in range(10):
            x0 = rng.uniform(0, 2 * np.pi, 2)
            def f(p):
                U = [u(2 * np.pi * k / 3 - p[0], tG[k]) for k in range(3)] + [u(p[1], n4)]
                r, lam = resid(U, sg); return (r if lam > 0 else 1 + r) ** 2
            res = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-20, "maxiter": 1500})
            bestG = min(bestG, np.sqrt(res.fun))
    print(f"    e{idx(n4)[0]}: kleinster Rest {bestG:.6f}")

print("\nT2 Automorphismus P_theta (Kern span{1,e8} fest, Richtungen u(phi,n) -> u(phi+theta,n)): Defekt ueber 50 Zufallspaare")
def P(th, x):
    a, b = x[:8].copy(), x[8:].copy(); ra, rb = a[0], b[0]; a[0] = b[0] = 0.0
    a2 = np.cos(th) * a - np.sin(th) * b; b2 = np.sin(th) * a + np.cos(th) * b
    a2[0], b2[0] = ra, rb; return np.concatenate([a2, b2])
X = rng.normal(size=(50, 16)); Y = rng.normal(size=(50, 16))
defs = []
for thd in np.arange(0, 360, 1.0):
    th = np.radians(thd)
    d = max(np.abs(P(th, mul(x, y)) - mul(P(th, x), P(th, y))).max() for x, y in zip(X, Y)); defs.append((thd, d))
zer = [t for t, d in defs if d < 1e-10]
print(f"  Defekt < 1e-10 genau bei theta = {zer} Grad;  kleinster Defekt sonst {min(d for t, d in defs if d >= 1e-10):.3f};  bei 90 Grad {dict(defs)[90.0]:.3f}")
for thd in (90.0, 180.0, 270.0):
    print(f"    theta = {thd:5.1f}: Defekt {dict(defs)[thd]:.4f}")

print("\nT3 Extrem leicht: Koide nach unten (K = (sum m)/(sum sqrt m)^2 = 2/3)")
me, mmu, mtau = 0.51099895, 105.6583755, 1776.93
def K(r): r = np.array(r, float); return np.sum(r**2) / np.sum(r)**2
print(f"  Kontrolle K(e, mu, tau) = {K([np.sqrt(me), np.sqrt(mmu), np.sqrt(mtau)]):.6f}")
def koide_x(r1, r2):
    # (s + r1 + r2)^2 = 3/2 (s^2 + r1^2 + r2^2), s = vorzeichenbehaftete Wurzel; quadratisch in s
    A, B, C = 1 - 1.5, 2 * (r1 + r2), (r1 + r2)**2 - 1.5 * (r1**2 + r2**2)
    return sorted(np.roots([A, B, C]).real)
for s in koide_x(np.sqrt(me), np.sqrt(mmu)):
    print(f"  (m0, e, mu): sqrt m0 = {s:+.6f} MeV^1/2  ->  m0 = {s*s:.6f} MeV = {s*s*1e3:.3f} keV  (m0/m_e = {s*s/me:.4f})")
for s in koide_x(np.sqrt(mmu), np.sqrt(mtau)):
    print(f"  Kontrolle (x, mu, tau): sqrt x = {s:+.6f} -> x = {s*s:.6f} MeV (m_e = {me})")
rnu = (-0.1958, 0.9440, 2.2518); m3 = 50.11; mu_nu = m3 / rnu[2]**2
print(f"  Neutrinos H227: Wurzeln {rnu}, K = {K(rnu):.5f}, mu_nu^2 aus m3: {mu_nu:.4f} meV")
for s in koide_x(rnu[0], rnu[1]):
    print(f"  (m0, nu1, nu2): Wurzel {s:+.5f} -> m0 = {s*s*mu_nu:.4f} meV")
# Brannen-Periode
def brannen(delta, k, mu=1.0): return mu * (1 + np.sqrt(2) * np.cos(delta + 2 * np.pi * k / 3))
dl = 2 / 9 + 0.0   # nur fuer die Periodenkontrolle
print(f"  Brannen-Periode: r(k=-1) - r(k=2) = {brannen(dl, -1) - brannen(dl, 2):.1e};  r(k=3) - r(k=0) = {brannen(dl, 3) - brannen(dl, 0):.1e}")
# Brannen mit Z4 statt Z3 (Spielzeug): sqrt m_k = 1 + a cos(d + k pi/2); K = (1 + a^2/2)/4
print(f"  Spielzeug Z4-Brannen: K = (1 + a^2/2)/4; K = 2/3 verlangt a^2 = {2*(4*2/3 - 1):.4f} (a = {np.sqrt(2*(4*2/3-1)):.4f}); bei a = sqrt2: K = {(1+1)/4:.4f}")
print("  Grenzen: geladenes Lepton < m_e: ausgeschlossen (e ist das leichteste geladene Teilchen);")
Nnu, sNnu = 2.9963, 0.0074
print(f"  viertes leichtes aktives Neutrino: N_nu = 4 gegen {Nnu} +- {sNnu}: Abstand {(4 - Nnu)/sNnu:.0f} sigma")
Neff, sNeff = 2.99, 0.17; Nst = 3.044 + 1.0
print(f"  steriles, voll thermalisiert: N_eff ~ {Nst:.3f} gegen {Neff} +- {sNeff}: Abstand {(Nst - Neff)/sNeff:.1f} sigma (nicht thermalisiert: kein Beitrag)")
print(f"  Sigma m_nu mit m0 <= m1 = 0,379 meV: Zuwachs <= 0,379 meV -> Sigma <= {59.30+0.379:.2f} meV < 64,2 meV")

print("\nT4 Schwer: Higgs-Produktion ueber Gluonfusion, fuehrende Ordnung")
def A12(tau):
    f = np.arcsin(np.sqrt(tau))**2 if tau <= 1 else None
    return 2 * (tau + (tau - 1) * f) / tau**2
mh, mt = 125.1, 172.5
At = A12(mh**2 / (4 * mt**2)); Ainf = 4 / 3
print(f"  A_1/2(top) = {At:.4f};  schwerer Grenzwert 4/3 = {Ainf:.4f}")
for nq in (2,):
    ratio = ((At + nq * Ainf) / At)**2
    print(f"  sequentielle vierte Generation (t', b' schwer): sigma(gg->h) / SM = {ratio:.3f}  (gegen mu_ggF = 1,0 +- 0,1: {(ratio-1)/0.1:.0f} sigma)")
# h -> gamma gamma: W-Schleife -8.32, top N_c Q^2 A: 3*(4/9)*At ; vierte: t' 3*(4/9)*4/3, b' 3*(1/9)*4/3, L 1*1*4/3
AW = -8.32
ASM = AW + 3 * (4 / 9) * At; A4 = ASM + 3 * (4 / 9) * Ainf + 3 * (1 / 9) * Ainf + 1 * Ainf
print(f"  h -> gamma gamma: Amplitude SM {ASM:.3f}, mit vierter Generation {A4:.3f}, Verhaeltnis der Breiten {(A4/ASM)**2:.3f}")
dCKM, sCKM = 1 - 0.9984, 0.0007
print(f"  CKM erste Zeile: Luecke 1 - Summe = {dCKM:.4f} +- {sCKM:.4f} -> |V_ub'| ~ {np.sqrt(dCKM):.3f} (2 sigma oben: |V_ub'| < {np.sqrt(dCKM + 2*sCKM):.3f})")
print("  Z-Breite: schweres nu4 mit m > m_Z/2 = 45,6 GeV zaehlt nicht in N_nu; geladenes L4 > ~100 GeV (LEP)")
print("\nEnde k566")
