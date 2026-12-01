"""k550 (Test H322): 't = it' als Postulat: Tausch X(theta0) = S(theta0) C psi^k auf den Sedenionen.
Vorab: Vorab_H322_Postulat_Tausch.md (Commit 290e9c3). Produkt wie k253/k464: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)).
Aufruf aus diesem Ordner: python3 k550_test_h322.py > k550_out.txt
"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(550)
N = 16
PHI = 0.0395773
TOL = 1e-12


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
G = -0.5 * L8 - R8
J = np.linalg.inv(L8) @ R8


def S(t):
    return expm(t * G)


C = np.diag([1.0] * 8 + [-1.0] * 8)          # z -> zbar, w -> wbar
# Phase e^(2 pi i/3) auf den Richtungen (Ebenen (e_i, e_{8+i})), Kern fest
PSI = np.eye(N)
c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
for i in range(1, 8):
    PSI[i, i] = c3; PSI[i, 8 + i] = -s3; PSI[8 + i, i] = s3; PSI[8 + i, 8 + i] = c3


def aut_defekt(A, n=200):
    m = 0.0
    for _ in range(n):
        x, y = rng.normal(size=N), rng.normal(size=N)
        m = max(m, np.linalg.norm(A @ mul(x, y) - mul(A @ x, A @ y)))
    return m


def uvec(t, p7):
    v = np.zeros(N); v[1:8] = np.cos(t) * p7; v[9:16] = np.sin(t) * p7; return v


def Lvec(v):
    return sum(v[i] * LB[i] for i in range(N))


print("=== Teil A: Struktur ===")
print(f"C Automorphismus: Defekt {aut_defekt(C):.1e}; psi Automorphismus: Defekt {aut_defekt(PSI):.1e}; psi^3 = 1: {np.linalg.norm(np.linalg.matrix_power(PSI, 3) - I):.1e}")
print(f"C S(t) C = S(-t): Rest {max(np.linalg.norm(C @ S(t) @ C - S(-t)) for t in (0.3, 1.1, 2.0)):.1e}; C G C = -G: Rest {np.linalg.norm(C @ G @ C + G):.1e}")
XT = S(np.pi / 3) @ C
print(f"X_T = S(pi/3) C: X_T^2 = 1: Rest {np.linalg.norm(XT @ XT - I):.1e}; X_T Automorphismus? Defekt {aut_defekt(XT):.2f}; -X_T: Defekt {aut_defekt(-XT):.2f}")
print("X_T auf dem Kern: 1 ->", np.round(XT @ E[0], 12)[[0, 8]], " e8 ->", np.round(XT @ E[8], 12)[[0, 8]], " (Komponenten 1, e8)")
# Wirkung auf D_theta
p = np.eye(7)
for t0lab, t0 in (("pi/3", np.pi / 3), ("pi", np.pi), ("5pi/3", 5 * np.pi / 3), ("2pi/3", 2 * np.pi / 3)):
    X = S(t0) @ C; Xi = np.linalg.inv(X)
    worst = 0.0; worst8 = 0.0
    for th in (0.0, 0.2, np.pi / 6, 0.9):
        for i in range(7):
            lhs = X @ Lvec(uvec(th, p[i])) @ Xi
            worst = max(worst, np.linalg.norm(lhs - Lvec(uvec(t0 - th, p[i]))))
        worst8 = max(worst8, np.linalg.norm(X @ L8 @ Xi + L8))
    print(f"X(theta0 = {t0lab}): X L(u_theta(e_i)) X^-1 = L(u_(theta0 - theta)(e_i)): Rest {worst:.1e}; X L(e8) X^-1 = -L(e8): Rest {worst8:.1e}; feste Gleichung bei theta = theta0/2")

print("\n=== Teil B: feste Felder F = z + u_delta(p) ===")
ME_MT, MMU_MT = 0.51099895 / 1776.93, 105.6583755 / 1776.93


def achse(M2):
    """Spiegelung 2x2 -> Winkel der festen Achse (Eigenwert +1), in Grad modulo 180; None falls keine Spiegelung"""
    if abs(np.linalg.det(M2) + 1) > 1e-9:
        return None
    w, v = np.linalg.eig(M2)
    k = int(np.argmin(abs(w - 1)))
    return np.degrees(np.arctan2(v[1, k].real, v[0, k].real)) % 180


def wurzeln(kap_deg, delta):
    ck = np.cos(np.radians(kap_deg))
    return np.array([ck + np.cos(delta + 2 * np.pi * k / 3) for k in range(3)])


def kenn(a):
    m = np.sort(a ** 2)
    K = np.sum(a ** 2) / np.sum(a) ** 2
    return K, m[0] / m[2], m[1] / m[2]


gef = []
print("theta0/(pi/3) | k | Kern: feste Achse (+) | Richtung: feste Achse (+) | Kern bei +-45?")
for m in range(0, 12):
    t0 = m * np.pi / 3
    for k in range(3):
        X = np.linalg.matrix_power(PSI, k) @ S(t0) @ C
        if np.linalg.norm(X @ X - I) > 1e-9:
            print(m, k, "keine Involution"); continue
        Mk = X[np.ix_([0, 8], [0, 8])]
        Md = X[np.ix_([1, 9], [1, 9])]
        ak, ad = achse(Mk), achse(Md)
        kern45 = ak is not None and (abs(ak - 45) < 1e-6 or abs(ak - 135) < 1e-6)
        if m < 6:
            print(f"  {m:2d} | {k} | {ak:8.4f} Grad | {ad:8.4f} Grad | {'ja' if kern45 else 'nein'}")
        if kern45:
            gef.append((m, k, ak, ad))
print("(theta0 und theta0 + 2 pi geben dasselbe bis aufs Vorzeichen; gelistet m = 0..5, gerechnet m = 0..11)")
fest = sorted({(round(ak, 6), round(ad % 30, 6)) for (_, _, ak, ad) in gef})
print("Feste Lagen mit Kern an +-45 Grad (Kernachse, Richtungsphase modulo 30 Grad):", fest)
alle_delta = sorted({round(ad, 4) for (_, _, _, ad) in gef} | {round((ad + 90) % 180, 4) for (_, _, _, ad) in gef})
print("Feste Richtungsphasen delta (Grad, modulo 180), Vorzeichen + und -:", alle_delta)
print(f"Datenpunkte: delta_Im = pi/12 - phi = {np.degrees(np.pi/12 - PHI):.4f} Grad, delta_Re = pi/6 - phi = {np.degrees(np.pi/6 - PHI):.4f} Grad; Abstand zum naechsten festen Punkt: {np.degrees(PHI):.4f} Grad")
print("Zahlen an festen Punkten (Kern 45 Grad) gegen die Daten der geladenen Leptonen (m_e/m_tau = %.6e, m_mu/m_tau = %.6f):" % (ME_MT, MMU_MT))
for lab, d in (("delta = 15 Grad (fest, Im-Baum)", np.pi / 12), ("delta = 45 Grad (fest)", np.pi / 4), ("delta = 75 Grad (fest)", 5 * np.pi / 12),
               ("delta = pi/12 - phi (Daten)", np.pi / 12 - PHI)):
    a = wurzeln(45, d); K, r1, r2 = kenn(a)
    print(f"  {lab}: Wurzeln {np.round(np.sort(a), 5)}, K = {K:.6f}, m_1/m_3 = {r1:.6e}, m_2/m_3 = {r2:.6f}; Abweichung m_2/m_3 von m_mu/m_tau: {100*(r2/MMU_MT-1):+.1f} %")

print("\n=== Teil C: Wand ===")
Lu = Lvec(uvec(np.pi / 6, p[0]))
worst = 0.0
for _ in range(20):
    a, b = rng.normal(size=2)
    M = L8 @ (a * I + b * Lu)
    worst = max(worst, np.linalg.norm(XT @ M @ XT + M))
print(f"D_(pi/6): X_T M(a,b) X_T^-1 = -M(a,b) fuer beliebige (a,b): Rest {worst:.1e}  => mit x8 -> -x8 ist jede Mode zulaessig, keine Bedingung an |a| = |b|")
f0 = rng.normal(size=N); fs = f0 + XT @ f0
print(f"Beispiel: X_T-festes Startfeld (Norm {np.linalg.norm(fs):.3f}), reelle Raten a = 0.7, b = 0.2: M^2 = {-(0.49+0.04):.2f} (Verdrehung), symmetrische Loesung existiert")

print("\n=== Teil D: Bruchmuster unter X_T ===")


def lage(v):
    w = XT @ v
    if np.linalg.norm(w - v) < 1e-10: return "fest (+)"
    if np.linalg.norm(w + v) < 1e-10: return "umgekehrt (-)"
    c = float(w @ v) / float(v @ v)
    return f"weder noch (Ueberlapp {c:+.4f})"


def lage_op(A):
    B = XT @ A @ XT
    if np.linalg.norm(B - A) < 1e-10: return "fest (+)"
    if np.linalg.norm(B + A) < 1e-10: return "umgekehrt (-)"
    return f"weder noch (Rest + {np.linalg.norm(B - A):.3f}, - {np.linalg.norm(B + A):.3f})"


z45 = (E[0] + E[8]) / np.sqrt(2)
feld = lambda kap, d: np.cos(kap) * E[0] + np.sin(kap) * E[8] + uvec(d, p[0])
# Vorzeichen-Konvention der Richtungsphase aus Teil B bestimmen
ad_T = achse(XT[np.ix_([1, 9], [1, 9])]); ak_T = achse(XT[np.ix_([0, 8], [0, 8])])
print(f"X_T: Kernachse {ak_T:.4f} Grad, Richtungsachse {ad_T:.4f} Grad")
print("Kern der Daten (Achse von X_T):", lage(np.cos(np.radians(ak_T)) * E[0] + np.sin(np.radians(ak_T)) * E[8]))
print("Feld mit Kern und Richtung auf den Achsen von X_T:", lage(feld(np.radians(ak_T), np.radians(ad_T))))
sg = 1 if ad_T < 90 else -1
print("Datenfeld Im (Richtung um phi von der Achse weg):", lage(feld(np.radians(ak_T), np.radians(ad_T) - sg * PHI)))
print("Feld Re-Baum (Richtung 15 Grad weiter, Kern 90 Grad):", lage(feld(np.pi / 2, np.radians(ad_T) + sg * np.pi / 12)))
print("Datenfeld Re (Kern auf der Achse, Richtung 15 Grad - phi weiter):", lage(feld(np.radians(ak_T), np.radians(ad_T) + sg * (np.pi / 12 - PHI))))
print("G:", lage_op(G)); print("J:", lage_op(J)); print("Kompensator (1+J)/2:", lage_op((I + J) / 2)); print("g = 1/2 + J:", lage_op(0.5 * I + J)); print("L(e8):", lage_op(L8))

print("\n=== Teil E: eingeschraenkte Fassung (Bericht) ===")
import mpmath as mp
mp.mp.dps = 25
me, mmu, mtau, dtau = mp.mpf("0.51099895069"), mp.mpf("105.6583755"), mp.mpf("1776.93"), mp.mpf("0.09")
Kf = lambda m3: (me + mmu + m3) / (mp.sqrt(me) + mp.sqrt(mmu) + mp.sqrt(m3)) ** 2
K = Kf(mtau); dK = abs(Kf(mtau + dtau) - Kf(mtau - dtau)) / 2
print(f"K = 2/3 gegen Messwert {mp.nstr(K, 10)} +- {mp.nstr(dK, 3)}: {mp.nstr((mp.mpf(2)/3 - K)/dK, 3)} sigma")
mZ = mp.mpf("91.1880")
for lab, be in (("beta = 1/2 ln 3 (Postulat T)", mp.log(3) / 2), ("beta = 0.5494056 (Zaehlpostulat, Register)", mp.mpf("0.5494056"))):
    g = (1 + be ** 2) / (1 - be ** 2); mW = mZ * g / mp.sqrt(1 + g ** 2)
    print(f"{lab}: gamma_L = {mp.nstr(g, 9)}, m_W = {mp.nstr(mW, 7)} GeV ({mp.nstr((mW - mp.mpf('80.3625'))/mp.mpf('0.0077'), 3)} sigma gegen 80.3625 +- 0.0077), Omega_m = beta^2 = {mp.nstr(be**2, 7)}")
print("Uebrige Registerzeilen: H308 (Delta chi^2 = +0,43 zwischen beiden beta); hier nicht neu gerechnet.")
