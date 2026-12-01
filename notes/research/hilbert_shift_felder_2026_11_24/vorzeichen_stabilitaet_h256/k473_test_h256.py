"""k473 (Test H256): Vorzeichen der theta12-Stoerung aus der Stabilitaet (Gegenumlauf). Vorab: Vorab_H256_Vorzeichen_Stabilitaet.md (Commit 3a760c4).
Maschinerie k471 (ganzes Skript, Ausgabe unterdrueckt) eingebunden. Aufruf aus diesem Ordner: python3 k473_test_h256.py > k473_out.txt
"""
import os, io, contextlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
K471 = os.path.join(HERE, "..", "k2_spinorfeld_h254", "k471_test_h254.py")
ns = {"__name__": "k471_import", "__file__": K471}
cwd = os.getcwd(); os.chdir(os.path.dirname(K471))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K471).read(), ns)
os.chdir(cwd)
g = ns
m, X, e1, e2, ip, ganti, kstar, run, report, cand, dirn = (g[k] for k in ("m", "X", "e1", "e2", "ip", "ganti", "kstar", "run", "report", "cand", "dirn"))
j01, j12, j02, UML = g["j01"], g["j12"], g["j02"], g["UML"]
C = m.k370["C"]; T = m.T
r2 = np.sqrt(2)
rng = np.random.default_rng(473); p = rng.normal(size=7); p /= np.linalg.norm(p)

ORIENT = {"d4": {0: (1, 2), 1: (0, 2), 2: (0, 1)}, "O+": {0: (1, 2), 1: (2, 0), 2: (0, 1)}, "O-": {0: (2, 1), 1: (0, 2), 2: (1, 0)}}
def place(zs, orn):
    P = np.zeros((3, 3), complex)
    for k, zk in enumerate(zs):
        i, j = ORIENT[orn][k]; P[i, j] += zk; P[j, i] += np.conj(zk)
    return P


print("=" * 110)
print("H256 (k473)  Vorzeichen der theta12-Stoerung aus der Stabilitaet: E = ||C + P||^2, c > 0 => <C, P> < 0")
print("=" * 110)
rho0, d0, _ = m.solve(0 * e1, X)
C0 = C(rho0, d0)
print(f"Vakuum ohne Stoerung (Massenfit): rho = {rho0:.6f}, delta_e = {np.degrees(d0):.4f} Grad, sin delta_e = {np.sin(d0):+.6f}")
print(f"  Soll delta_e = pi/12 - x + 2pi/3 = {np.degrees(np.pi/12 - X + 2*np.pi/3):.4f} Grad")
print(f"  T-ungerader Teil von C: Im-antisymmetrisch = (rho/sqrt2) sin delta_e * U?  Rest {np.abs((C0 - C0.T)/2 - (rho0/r2)*np.sin(d0)*UML).max():.1e}")
for nm, J in (("j01", j01), ("j12", j12), ("j02", j02)):
    print(f"  <C, {nm}> = {ip(C0, J):+.8f};  sqrt2 rho sin delta_e = {r2*rho0*np.sin(d0):+.8f};  <C^2, {nm}> = {ip(C0 @ C0, J):+.8f}")

# ------------------------------------------------------------------ B: F3
P3 = r2 * np.sin(X) * j01
print("\nB (nicht blind): F3 = s * sqrt2 sin x * j01")
E = {s: np.linalg.norm(C0 + s * P3) ** 2 for s in (+1, -1)}
s_star = min(E, key=E.get)
a, kap, f, uml = ganti(s_star * P3)
print(f"  E(+1) = {E[+1]:.10f}, E(-1) = {E[-1]:.10f} -> gewaehlt s = {s_star:+d};  <C, s P3> = {ip(C0, s_star*P3):+.8f}")
print(f"  Lage a = {np.degrees(a):+.4f} Grad, kappa = {kap:.6f}, im Fenster [-40, -18]: {-40 <= np.degrees(a) <= -18}")
B_ok = -40 <= np.degrees(a) <= -18

# ------------------------------------------------------------------ R1: nachgefittetes Vakuum
print("\nR1 (blind): Stoerung anlegen, (rho, delta_e) nachfitten")
R1_ok = True
for s in (+1, -1):
    sol = m.solve(s * P3, X)
    if sol is None: print(f"  s = {s:+d}: kein Massenfit"); R1_ok = False; continue
    rf, df, _ = sol; Cf = C(rf, df)
    print(f"  s = {s:+d}: rho {rf:.6f}, delta_e {np.degrees(df):.4f} (Verschiebung {np.degrees(df-d0):+.4f}); <C_fit, sP> = {ip(Cf, s*P3):+.8f}; "
          f"||C_fit + sP||^2 = {np.linalg.norm(Cf + s*P3)**2:.10f}; ||C_fit||^2 = {np.linalg.norm(Cf)**2:.10f}")
    if s == s_star: Ef_star, ipf = np.linalg.norm(Cf + s*P3)**2, ip(Cf, s*P3)
    else: Ef_other = np.linalg.norm(Cf + s*P3)**2
dE = Ef_star - Ef_other
lower = dE < -1e-9 * Ef_other          # Toleranz: Gleichheit im Rahmen der Fit-Genauigkeit zaehlt nicht als kleiner
R1_ok = R1_ok and ipf < 0 and lower
print(f"  Energiedifferenz gewaehlt - andere = {dE:+.3e} (relativ {dE/Ef_other:+.1e})")
print(f"  Spektralkontrolle: ||C_fit + sP||^2 = Summe der Eigenwerte^2 (Massen fest) -> {np.sum(np.linalg.eigvalsh(C(*m.solve(s_star*P3, X)[:2]) + s_star*P3)**2):.10f}")
print(f"  R1: <C_fit, P> < 0 fuer gewaehltes s: {ipf < 0}; Energie gewaehlt < andere (ueber Toleranz): {lower}  ->  {'erfuellt' if R1_ok else 'nicht erfuellt'}")

# ------------------------------------------------------------------ R2: Massenebene
print("\nR2 (blind): Massenebene M = C^2 (C hermitesch, also = C C^dagger)")
print(f"  C hermitesch: {np.abs(C0 - C0.conj().T).max():.1e}")
M0 = C0 @ C0
EM = {s: np.linalg.norm(M0 + s * P3) ** 2 for s in (+1, -1)}
sM = min(EM, key=EM.get)
print(f"  <M, P3> = {ip(M0, P3):+.8f}; E(+1) = {EM[+1]:.10f}, E(-1) = {EM[-1]:.10f} -> gewaehlt s = {sM:+d}")
# Kontrolle: Massenebene mit der Stoerung im Quadrat, (C + sP)^2
EM2 = {s: np.linalg.norm((C0 + s * P3) @ (C0 + s * P3)) ** 2 for s in (+1, -1)}
sM2 = min(EM2, key=EM2.get)
print(f"  Variante ||(C + sP)^2||^2: E(+1) = {EM2[+1]:.10f}, E(-1) = {EM2[-1]:.10f} -> gewaehlt s = {sM2:+d}")
R2_ok = (sM == s_star) and (sM2 == s_star)
print(f"  R2: {'erfuellt' if R2_ok else 'nicht erfuellt'}")

# ------------------------------------------------------------------ R3: verworfener Zweig
print("\nR3 (blind): Zweig mit sin delta_e < 0 (delta_e -> -delta_e, gleiche Massen)")
Cm = C(rho0, -d0)
s3 = min((+1, -1), key=lambda s: np.linalg.norm(Cm + s * P3) ** 2)
a3 = ganti(s3 * P3)[0]
print(f"  sin(-delta_e) = {np.sin(-d0):+.6f}; gewaehlt s = {s3:+d}; Lage {np.degrees(a3):+.4f} Grad; im Fenster: {-40 <= np.degrees(a3) <= -18}")
print("  -> das Vorzeichen haengt am hergeleiteten Zweig (H222/H245), nicht an einer neuen Wahl" if s3 != s_star else "  -> unabhaengig vom Zweig")

# ------------------------------------------------------------------ R4: alle Kandidaten
print("\nR4 (Bericht): Auswahl fuer alle Kandidaten aus H254/H255")
dnu, dtree = np.pi / 6 - X, np.pi / 6
zW2D = [a_ - b_ for a_, b_ in zip(cand("W2", dnu, p), cand("W2", dtree, p))]
zF3 = [0j, 0j, zW2D[2]]
for nm, zs in (("W1", cand("W1", dnu, p)), ("W2D", zW2D), ("F1", [2/3*z_ for z_ in zW2D]), ("F3", zF3)):
    for orn in ORIENT:
        P = place(zs, orn); v = ip(C0, P)
        s = -1 if v > 1e-12 else (+1 if v < -1e-12 else 0)
        if s == 0: print(f"  {nm:4s} {orn:3s}: <C,P> = {v:+.2e} -> keine Auswahl"); continue
        a_ = np.degrees(ganti(s * P)[0])
        print(f"  {nm:4s} {orn:3s}: <C,P> = {v:+.6f} -> s = {s:+d}, Lage {a_:+9.3f}, im Fenster: {-40 <= a_ <= -18}")

# ------------------------------------------------------------------ R5: volles Modell
print("\nR5 (Bericht): volles Modell, F3 mit gewaehltem Vorzeichen")
report("F3, s gewaehlt, eigene Staerke", s_star * P3)
report("F3, s gewaehlt, Regel (iv)    ", kstar(a) * dirn(a))

print("\nUrteil nach Vorab:")
v = "traegt" if (B_ok and R1_ok and R2_ok) else ("traegt teilweise" if B_ok else "widerlegt")
print(f"  B {B_ok}, R1 {R1_ok}, R2 {R2_ok}  ->  {v}")
print("\nEnde k473.")
