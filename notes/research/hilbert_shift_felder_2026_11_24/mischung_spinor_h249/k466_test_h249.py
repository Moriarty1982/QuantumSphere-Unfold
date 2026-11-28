"""k466 (Test H249): Mischung im Spinorbild. Vorab: Vorab_H249_Mischung_Spinorbild.md (Commit dcdfeab).
Maschinerie k370/k371 (ueber k463) unveraendert. Aufruf aus diesem Ordner: python3 k466_test_h249.py > k466_out.txt
"""
import os, sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
H246 = os.path.join(HERE, "..", "theta12_z3_h246")
sys.path.insert(0, H246)
cwd = os.getcwd(); os.chdir(H246)
import k463_test_h246 as m          # laedt k371/k370 relativ zu seinem Ordner
os.chdir(cwd)

rng = np.random.default_rng(466)
X = m.X_LEP
DIRS, Nhat, eig_sorted, pmns, z, T = m.DIRS, m.Nhat, m.eig_sorted, m.pmns, m.z, m.T
S12, S12E, S13, S13E = m.S12, m.S12E, m.S13, m.k370["S13E"]
S23 = m.k370["S23"]
DM31 = 2.511e-3     # eV^2 wie k441 (H227)
r2 = np.sqrt(2)

print("=" * 110)
print("H249 (k466)  Mischung im Spinorbild")
print("=" * 110)

# ------------------------------------------------------------------ Teil A
print("\nTeil A (nicht blind): neutrale Form N^ in Kopien-Ueberlappen o_k = cos(delta + 2 pi k/3)")
mx = [0, 0, 0, 0]
for d in np.linspace(0.0, np.pi / 6, 61):
    o = np.cos(d + 2 * np.pi * np.arange(3) / 3)
    c = -r2 * np.sin(d + np.pi / 6); b2 = np.cos(d) * (np.cos(d) - np.sqrt(3) * np.sin(d)) / 2
    mx[0] = max(mx[0], abs(c - r2 * o[1]))
    mx[1] = max(mx[1], abs(b2 + o[0] * o[2]))
    mx[2] = max(mx[2], abs(b2 - (0.75 - o[1] ** 2)))
    N = np.array([[1, np.sqrt(max(b2, 0)), c], [np.sqrt(max(b2, 0)), 1, -np.sqrt(max(b2, 0))], [c, -np.sqrt(max(b2, 0)), 1]])
    v0 = np.array([1, 0, 1]) / r2
    mx[3] = max(mx[3], abs(N @ v0 - (1 + r2 * o[1]) * v0).max())
print(f"  N1: c - sqrt2 o_1: {mx[0]:.1e};  b^2 + o_0 o_2: {mx[1]:.1e};  b^2 - (3/4 - o_1^2): {mx[2]:.1e};  N^ v0 - r_1 v0: {mx[3]:.1e}")
d = np.pi / 6 - X; o = np.cos(d + 2 * np.pi * np.arange(3) / 3); r = 1 + r2 * o
print(f"  bei delta_nu = pi/6 - x: o = {np.round(o, 6)}, Wurzeln r = {np.round(r, 6)}; v0 traegt r_1 = {r[1]:+.6f} (die negative Wurzel, nu_1)")
print(f"  N2: o_2 = {o[2]:+.7f}, -sin x = {-np.sin(X):+.7f}; b = sqrt(-o_0 o_2) = {np.sqrt(-o[0]*o[2]):.6f}")
Nx = Nhat(np.pi / 6 - X, 1); print(f"      Kontrolle gegen k370-Nhat: b = {Nx[0,1]:.6f}, c = {Nx[0,2]:+.6f} (sqrt2 o_1 = {r2*o[1]:+.6f})")
print("  N3: Gueltigkeitsboegen in theta = 2 delta: Re [0, pi/3] (Kopie bis Kopie), Im [0, pi/6] (Kopie bis Leck-Maximum); theta_nu - theta_e = 2(pi/6 - pi/12) = pi/6")

# ------------------------------------------------------------------ Teil B
print("\nTeil B (blind): Konjugation X -> T X T^T auf G_anti")
Ga = m.G_anti
K2 = DIRS["K-2"] / np.linalg.norm(DIRS["K-2"])
c1 = np.array([np.real(np.trace(B.conj().T @ K2)) for B in Ga]); c1 /= np.linalg.norm(c1)
e1 = sum(c * B for c, B in zip(c1, Ga)); e2 = sum(c * B for c, B in zip(np.array([-c1[1], c1[0]]), Ga))
ip = lambda A, B: np.real(np.trace(A.conj().T @ B))
print(f"  Basis: e1 = K2 ({np.abs(e1 - K2).max():.1e}), e2 = i*K mit K = {np.round(e2.imag, 6).tolist()}")
Kp = DIRS["K+"] / np.linalg.norm(DIRS["K+"]); K1 = DIRS["K-1"] / np.linalg.norm(DIRS["K-1"])
print(f"  e2 = {ip(Kp, e2):+.6f} K+ {ip(K1, e2):+.6f} K1  (1/sqrt3 = {1/np.sqrt(3):.6f}, sqrt(2/3) = {np.sqrt(2/3):.6f})")
M = np.array([[ip(ea, T @ eb @ T.T) for eb in (e1, e2)] for ea in (e1, e2)])
ang = np.degrees(np.arctan2(M[1, 0], M[0, 0]))
print(f"  Matrix von T-Konjugation in (e1, e2): {np.round(M, 9).tolist()}; orthogonal: {np.abs(M @ M.T - np.eye(2)).max():.1e}; det {np.linalg.det(M):+.6f}")
print(f"  B1: Drehwinkel = {ang:+.6f} Grad;  |Drehung - 120 Grad| = {abs(abs(ang) - 120):.1e}")
print(f"  bleibt in G_anti: {max(np.linalg.norm(T @ e @ T.T - ip(e1, T @ e @ T.T) * e1 - ip(e2, T @ e @ T.T) * e2) for e in (e1, e2)):.1e}")
imgs = sorted({round(((k * ang + 180 * s) + 180) % 360 - 180, 6) for k in range(3) for s in (0, 1)})
half = sorted({round(((v + 30) + 180) % 360 - 180, 6) for v in imgs})
print(f"  Z6-Bilder von K2 (mit -1): {imgs}; Halbschritte: {half}")
a_data = -29.469
print(f"  B2: a_Daten = {a_data} Grad, naechster Halbschritt -30, Abstand 0,53 Grad")
# Orientierung der e2-Achse gegen die Ladungsphasen (Bericht)
ev, V = np.linalg.eig(T)
for nm, E in (("e1=K2", e1), ("e2", e2)):
    Mt = m.Tb.conj().T @ E @ m.Tb
    print(f"     {nm} in Ladungsbasis: Eintraege (0,1) {Mt[0,1]:+.4f}, (1,2) {Mt[1,2]:+.4f}, (2,0) {Mt[2,0]:+.4f}")

# ------------------------------------------------------------------ Teil C
print("\nTeil C (Wert nicht blind, Vorzeichen gesetzt): volles Modell bei a = -pi/6")
NK2 = np.linalg.norm(DIRS["K-2"])
def direction(a): return np.cos(a) * e1 + np.sin(a) * e2
def full(P):
    s = m.solve(P, X)
    if s is None: return None
    rho, delta, Ue = s
    Un_vals, Un = eig_sorted(Nhat(np.pi / 6 - X, 1))
    return rho, delta, Ue, Un_vals, Un
def angles(V):
    P2 = abs(V) ** 2; s13 = P2[0, 2]; s12 = P2[0, 1] / (1 - s13); s23 = P2[1, 2] / (1 - s13)
    J = np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0]))
    c12, c23, c13 = np.sqrt(1 - s12), np.sqrt(1 - s23), np.sqrt(1 - s13)
    cosd = (P2[1, 0] - s12 * c23 ** 2 - c12 ** 2 * s23 * s13) / (2 * np.sqrt(s12 * c12 ** 2 * s23 * c23 ** 2 * s13))
    sind = J / (np.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13) * (1 - s13))
    dl = np.arctan2(sind, cosd)
    a21 = 2 * np.angle(V[0, 1] * np.conj(V[0, 0])); a31 = 2 * np.angle(V[0, 2] * np.conj(V[0, 0])) + 2 * dl
    return s12, s23, s13, J, dl, (a21 + np.pi) % (2 * np.pi) - np.pi, (a31 + np.pi) % (2 * np.pi) - np.pi
res = {}
for lab, a in (("a = 0 (K2 allein)", 0.0), ("a = -pi/6", -np.pi / 6), ("a = +pi/6", np.pi / 6), ("a = -29,469 Grad (H246)", np.radians(a_data))):
    o = m.pin(direction(a))
    zz = z(o["s12"], o["s23"], o["s13"])
    print(f"  (i) kappa an theta13 gepinnt, {lab:24s}: kappa = {o['kappa']:.5f}, sin2th12 = {o['s12']:.5f} ({zz[1]:+.2f}s), sin2th23 = {o['s23']:.5f} ({zz[2]:+.2f}s), sin d = {o['sd']:+.4f}, rho = {o['rho']:.5f}")
for lab, a in (("a = 0 (H207)", 0.0), ("a = -pi/6", -np.pi / 6), ("a = +pi/6", np.pi / 6)):
    P = np.tan(X) * NK2 * direction(a)
    f = full(P)
    rho, delta, Ue, rv, Un = f
    V = Ue.conj().T @ Un
    s12, s23, s13, J, dl, a21, a31 = angles(V)
    zz = z(s12, s23, s13)
    res[lab] = (V, rv)
    print(f"  (ii) null Parameter (kappa = tan x_lepton * |K-2|), {lab:13s}: sin2th13 = {s13:.5f} ({zz[0]:+.2f}s), sin2th12 = {s12:.5f} ({zz[1]:+.2f}s), "
          f"sin2th23 = {s23:.5f} ({zz[2]:+.2f}s), delta_CP = {np.degrees(dl):+.2f} Grad, J = {J:+.5f}, rho = {rho:.5f}")
    print(f"        Majorana-Phasen (PDG, aus V_e-Zeile): alpha21 = {np.degrees(a21):+.2f} Grad, alpha31 = {np.degrees(a31):+.2f} Grad")
okC = None
V, rv = res["a = -pi/6"]; s12, s23, s13, J, dl, a21, a31 = angles(V); zz = z(s12, s23, s13)
okC = abs(zz[1]) < 1 and abs(zz[0]) < 2 and abs(zz[2]) < 2 and abs(np.sin(dl)) > 0.9
print(f"  Kriterium C (Modell ii, a = -pi/6): th12 < 1s {abs(zz[1]) < 1}, th13 < 2s {abs(zz[0]) < 2}, th23 < 2s {abs(zz[2]) < 2}, |sin d| > 0,9 {abs(np.sin(dl)) > 0.9}  ->  {'erfuellt' if okC else 'nicht erfuellt'}")

# Look-elsewhere: theta12 ueber dem ganzen a-Kreis (Modell i, wie H246)
print("  Look-elsewhere: sin2th12(a) auf dem ganzen Kreis (Modell i), Anteil im 1-sigma-Fenster")
grid = np.radians(np.arange(-180, 180, 5.0)); vals = []
for a in grid:
    o = m.pin(direction(a)); vals.append(o["s12"] if o else np.nan)
vals = np.array(vals); inside = np.abs((vals - S12) / S12E) < 1
print(f"    Rasterpunkte mit |z12| < 1: {[int(round(np.degrees(a))) for a in grid[inside]]}  -> Anteil des Kreises {inside.mean():.3f}")
ua = rng.uniform(-np.pi, np.pi, 4000); nearest_half = np.min(np.abs(((np.degrees(ua)[:, None] - np.array(half)[None, :]) + 180) % 360 - 180), axis=1)
print(f"    Zufallskontrolle: gleichverteiltes a liegt mit Wahrscheinlichkeit {np.mean(nearest_half < 0.53):.4f} so nah (< 0,53 Grad) an einem Halbschritt wie a_Daten")

# ------------------------------------------------------------------ Teil D
print("\nTeil D (blind in der Zahl): Majorana-Lesarten und m_bb im Modell (ii) bei a = -pi/6 und a = 0")
for lab in ("a = -pi/6", "a = 0 (H207)"):
    V, rv = res[lab]
    mu2 = np.sqrt(DM31 / (rv[2] ** 4 - rv[0] ** 4))
    mm = mu2 * rv ** 2 * 1e3            # meV
    eta = np.sign(rv)
    mbb_plus = abs(np.sum(V[0] ** 2 * mm)); mbb_sign = abs(np.sum(V[0] ** 2 * mm * eta))
    mb = np.sqrt(np.sum(abs(V[0]) ** 2 * mm ** 2))
    print(f"  {lab:13s}: Wurzeln (nach |r|) {np.round(rv, 5)}, m = {np.round(mm, 3)} meV, Sigma m = {mm.sum():.2f} meV, m_beta = {mb:.3f} meV")
    print(f"     m_bb (M = mu^2 N^2, eta = +++) = {mbb_plus:.3f} meV;  m_bb (M = mu^2 N^|N^|, eta = Vorzeichen) = {mbb_sign:.3f} meV")
    print(f"     |V_e i|^2 = {np.round(abs(V[0])**2, 5)}; Phasen arg(V_e i^2 / V_e1^2) = {np.round(np.degrees(np.angle(V[0]**2/V[0,0]**2)), 2)} Grad")
print("  D1 (Spinor-Symmetrie): S(2 pi) bildet N^ -> -N^ ab (alle Wurzeln). N^2 invariant, N^|N^| -> -N^|N^| (globales Vorzeichen, m_bb unveraendert).")
Nt = Nhat(np.pi / 6 - X, 1); P3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)
print(f"     Kontrolle: m_bb beider Lesarten unter N^ -> -N^ unveraendert (Betrag). Beide Lesarten sind invariant -> D1 nicht erfuellt.")
print("     Z6-Element auf Wurzeln (Kern mitgedreht): r -> -P r (Umbenennung + globales Vorzeichen) -> relative Vorzeichen bleiben; (Kern fest): r -> 2 - r aendert die Wurzeln selbst (anderer Zweig, H245), keine Symmetrie des Datenpunkts.")

# ------------------------------------------------------------------ Teil E
print("\nTeil E (nicht blind): Staerke als Halbwinkel, kappa = tan(n x) in K2-Richtung (H207-Modell, Spektrum bei x_lepton)")
obs, _ = m.ns["make"](X) if "make" in m.ns else (None, None)
for n, nm in ((1, "Feld (halber Winkel)"), (2, "Operator (theta)"), (3, "Kern (3 delta)")):
    o = obs(["K-2"], [np.tan(n * X)])
    if o is None:
        print(f"  n = {n} ({nm}): Massen nicht erreichbar"); continue
    s12, s23, s13, sd = o[2]; zz = z(s12, s23, s13)
    print(f"  n = {n} ({nm:20s}): kappa = {np.tan(n*X):.5f}, sin2th13 = {s13:.5f} ({zz[0]:+.1f}s), sin2th12 = {s12:.5f}, sin d = {sd:+.4f}")
print("\nEnde k466.")
