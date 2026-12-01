"""k467 (Test H250): kanonische Orientierungsabbildung Halbwinkel <-> G_anti. Vorab: Vorab_H250_Orientierung_Theta12.md (Commit cc9c6e0).
Maschinerie k463/k466 unveraendert eingebunden. Aufruf aus diesem Ordner: python3 k467_test_h250.py > k467_out.txt
"""
import os, sys, io, contextlib
import numpy as np
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
H249 = os.path.join(HERE, "..", "mischung_spinor_h249")
sys.path.insert(0, H249)
cwd = os.getcwd(); os.chdir(H249)
src = open("k466_test_h249.py").read().split("# ------------------------------------------------------------------ Teil C")[0]
ns = {"__name__": "k466_import", "__file__": os.path.join(H249, "k466_test_h249.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
from k466_angles import angles
os.chdir(cwd)

m, X, T, e1, e2, DIRS, Nhat, eig_sorted, z = (ns[k] for k in ("m", "X", "T", "e1", "e2", "DIRS", "Nhat", "eig_sorted", "z"))
S12, S12E = ns["S12"], ns["S12E"]
NK2 = np.linalg.norm(DIRS["K-2"]); DM31 = 2.511e-3
w = np.exp(2j * np.pi / 3); r2 = np.sqrt(2)
ip = lambda A, B: np.real(np.trace(A.conj().T @ B))
rng = np.random.default_rng(467)
deg = np.degrees


def ang(Y):
    """Winkel der Projektion auf G_anti, Projektionsanteil, Rest ausserhalb."""
    c1, c2 = ip(e1, Y), ip(e2, Y); nY = np.linalg.norm(Y)
    rest = np.linalg.norm(Y - c1 * e1 - c2 * e2)
    return deg(np.arctan2(c2, c1)), np.hypot(c1, c2) / nY if nY > 0 else 0.0, rest / nY if nY > 0 else 0.0


def C(rho, d): return np.eye(3) + rho / r2 * (np.exp(1j * d) * T + np.exp(-1j * d) * T @ T)


def Phi(d): return np.exp(1j * d) * T + np.exp(-1j * d) * T @ T


def brannen_delta(M):
    """delta aus den Eigenwerten eines Zirkulanten 1 + sqrt2 rho cos(delta + 2 pi k/3) in Ladungsbasis-Reihenfolge."""
    lam = np.real(np.diag(Fc.conj().T @ M @ Fc)) - 1
    zc = sum(lam[k] * np.exp(-2j * np.pi * k / 3) for k in range(3))   # = (3/sqrt2) rho e^{i delta}
    return deg(np.angle(zc))


def wrap(a): return (a + 180) % 360 - 180


# kanonische Ladungsbasis: T = D P D, Eigenvektoren v_k = D f_k mit T v_k = w^k v_k, erste Komponente reell positiv
D = np.diag([1.0, -1.0, 1.0])
cols = []
for k in range(3):
    ev, V = np.linalg.eig(T); v = V[:, np.argmin(abs(ev - w ** k))]; v = v / np.linalg.norm(v); v = v * np.exp(-1j * np.angle(v[0])); cols.append(v)
Fc = np.column_stack(cols)
print("=" * 110)
print("H250 (k467)  kanonische Orientierungsabbildung Halbwinkel <-> G_anti")
print("=" * 110)
print(f"kanonische Ladungsbasis (Spalten v_k, T v_k = w^k v_k): Kontrolle {max(np.abs(T @ Fc[:, k] - w ** k * Fc[:, k]).max() for k in range(3)):.1e}")
print("  v_k*sqrt3 =", [np.round(Fc[:, k] * np.sqrt(3), 6).tolist() for k in range(3)])
Mk = lambda Y: Fc.conj().T @ Y @ Fc
for nm, E in (("K2", e1), ("e2", e2)):
    M = Mk(E); print(f"  {nm} in kanonischer Ladungsbasis: (0,1) {M[0,1]:+.4f}, (0,2) {M[0,2]:+.4f}, (1,2) {M[1,2]:+.4f}, Diagonale max {np.abs(np.diag(M)).max():.1e}")
a0 = -30.0
Xa = lambda a: np.cos(np.radians(a)) * e1 + np.sin(np.radians(a)) * e2
print(f"  X(a) in Ladungsbasis: (0,1) = {Mk(Xa(37.0))[0,1]:+.4f} bei a = 37 Grad; -(i/2) e^(i a) = {-0.5j*np.exp(1j*np.radians(37)):+.4f}")

# ------------------------------------------------------------------ Teil A
print("\nTeil A (blind): Wirkungen auf (delta, a)")
rho0, d0 = 1.0, 0.3
Sig = Fc @ np.roll(np.eye(3), 1, axis=0) @ Fc.conj().T          # Umbenennung k -> k+1 (v_k -> v_{k+1})
def R(t): return Fc @ np.diag([1, np.exp(1j * t), np.exp(-1j * t)]) @ Fc.conj().T
print(f"  R(t) reell: {np.abs(R(0.7).imag).max():.1e};  R(2 pi/3) = T: {np.abs(R(2*np.pi/3) - T).max():.1e}")
ops = {
    "(1) T X T^T":           (lambda Y: T @ Y @ T.T),
    "(2) R(t), t = 25 Grad": (lambda Y: R(np.radians(25)) @ Y @ R(np.radians(25)).T),
    "(3) Umbenennung k->k+1": (lambda Y: Sig @ Y @ Sig.conj().T),
    "(4) komplex konjugiert": (lambda Y: Y.conj()),
    "(5) transponiert":      (lambda Y: Y.T),
}
print(f"  {'Operation':26s} {'delta: 0,3 rad ->':>18s} {'C-Rest':>8s} | {'a: -30 ->':>10s} {'Anteil G_anti':>13s} {'Rest':>8s}")
dref = deg(d0)
for nm, op in ops.items():
    Cn = op(C(rho0, d0)); herm = np.abs(Cn - Cn.conj().T).max()
    circ = np.abs(T @ Cn - Cn @ T).max()
    dn = brannen_delta(Cn) if circ < 1e-9 else float("nan")
    an, fr, rest = ang(op(Xa(a0)))
    print(f"  {nm:26s} {dref:7.2f} -> {dn:8.2f} Grad {circ:8.1e} | {an:+10.3f} {fr:13.6f} {rest:8.1e}")
print("  (6)/(7) siehe Teil B (Fourier, Umeichung)")
# Umeichung der Ladungsbasis: Fc -> Fc diag(e^{i phi}) ist Konjugation mit einem unitaeren Zirkulanten U = Fc diag Fc^dagger
U = Fc @ np.diag(np.exp(1j * np.array([0.0, 0.4, -1.1]))) @ Fc.conj().T
an, fr, rest = ang(U @ Xa(a0) @ U.conj().T)
print(f"  (7) unitaerer Zirkulant U (Phasen 0, 0,4, -1,1): C invariant {np.abs(U @ C(rho0,d0) @ U.conj().T - C(rho0,d0)).max():.1e}; a: -30 -> {an:+.3f}, Anteil G_anti {fr:.4f}, Rest {rest:.1e}")
print("     reelle Untergruppe R(t) dreht a um -t (Zeile (2)); allgemeines U verlaesst G_anti, sobald phi_1 + phi_2 != 2 phi_0")

# ------------------------------------------------------------------ Teil B
print("\nTeil B (blind): Kandidaten")
dnu, de = np.pi / 6 - X, np.pi / 12 - X
print(f"  delta_nu = pi/6 - x = {deg(dnu):.4f} Grad, delta_e = pi/12 - x = {deg(de):.4f} Grad, x = {deg(X):.4f} Grad")
Par = np.eye(3)[:, [0, 2, 1]]
FOR = {"F (v_k)": Fc, "F' = F Paritaet (v_-k)": Fc @ Par}
print("  B1 Fourier-Dual P(delta) = F Phi(delta) F^-1, Projektion auf G_anti:")
B1 = {}
for fn, F in FOR.items():
    row = []
    for dn_, dv in (("delta_nu", dnu), ("delta_e", de), ("0", 0.0), ("30 Grad", np.pi / 6)):
        a_, fr, rest = ang(F @ Phi(dv) @ F.conj().T); row.append(f"{dn_}: a = {a_:+8.3f} (Anteil {fr:.3f})")
        B1[(fn, dn_)] = a_
    sl = (ang(F @ Phi(0.01) @ F.conj().T)[0] - ang(F @ Phi(-0.01) @ F.conj().T)[0]) / deg(0.02)
    print(f"    {fn:24s}: " + "; ".join(row) + f";  Steigung da/ddelta = {sl:+.3f}")
# Eichabhaengigkeit von B1 (Zufallskontrolle)
spread = []
for _ in range(1000):
    ph = rng.uniform(-np.pi, np.pi, 3); F = Fc @ np.diag(np.exp(1j * ph))
    a_, fr, rest = ang(F @ Phi(dnu) @ F.conj().T); spread.append((a_, fr))
spread = np.array(spread)
print(f"  Zufallskontrolle B1 (1000 Umeichungen der Eigenvektorphasen): a_F bei delta_nu zwischen {spread[:,0].min():+.1f} und {spread[:,0].max():+.1f} Grad, "
      f"Standardabweichung {np.std(spread[:,0]):.1f} Grad; Projektionsanteil {spread[:,1].min():.3f}..{spread[:,1].max():.3f}")
# eichinvariante Groesse des Fourier-Duals: Phase des Dreierprodukts der Kopplungen
for fn, F in FOR.items():
    M = Fc.conj().T @ (F @ Phi(dnu) @ F.conj().T) @ Fc
    print(f"    {fn:24s}: arg(P01 P12 P20) = {deg(np.angle(M[0,1]*M[1,2]*M[2,0])):+.4f} Grad (3 delta_nu = {3*deg(dnu):.4f}); "
          f"|P12|/|P01| = {abs(M[1,2])/abs(M[0,1]):.4f}")
print("  B2 Nabe (Kopie 0): Abstand des Feldes von der Nabe = delta; Orientierung aus 'Kopplungsphase zu Kopie 1 gleichsinnig mit Lage von Kopie 1':")
print(f"    Lesart (a) Feld wandert zu Kopie 1 (delta nimmt ab) <-> Phase zu Kopie 1 waechst: a = -delta  ->  a = {-deg(dnu):+.4f} (Re), {-deg(de):+.4f} (Im), Baum -30")
print(f"    Lesart (b) Phasenlage +2pi/3 von Kopie 1 in o_1 <-> Phase +a:                   a = +delta  ->  a = {+deg(dnu):+.4f} (Re), {+deg(de):+.4f} (Im), Baum +30")
# Pruefe, ob eine Operation aus Teil A, die G_anti erhaelt und die Nabe festhaelt, die beiden Lesarten verbindet
an4 = ang(ops["(4) komplex konjugiert"](Xa(a0)))[0]; an5 = ang(ops["(5) transponiert"](Xa(a0)))[0]
print(f"    Konjugation: (delta, a) -> (-delta, {an4:+.1f} bei a = -30), Transposition: (delta, a) -> (-delta, {an5:+.1f})")
print(f"    Gleichwertigkeit a ~ a+180 (kappa -> -kappa): Konjugation wirkt als (delta, a) -> (-delta, a) bis aufs Vorzeichen von kappa?  {abs(wrap(an4 - (a0+180))) < 1e-6}")
print("  B3 Relativwinkel der Sektoren: a = -/+ 2(delta_nu - delta_e) = -/+30 Grad;  a = -/+(delta_nu - delta_e) = -/+15 Grad (Orientierung wie B2)")

# ------------------------------------------------------------------ Teil C
print("\nTeil C: volles Modell an den Kandidatenwinkeln (Maschinerie k463/k466)")
def model(a_deg, kap_rule):
    a = np.radians(a_deg)
    k = np.tan(X) * NK2 * (1 / np.cos(a) if kap_rule == "iii" else 1.0)
    P = k * (np.cos(a) * e1 + np.sin(a) * e2)
    s = m.solve(P, X)
    if s is None: return None
    rho, delta, Ue = s
    rv, Un = eig_sorted(Nhat(np.pi / 6 - X, 1)); V = Ue.conj().T @ Un
    s12, s23, s13, J, dl, a21, a31 = angles(V); zz = z(s12, s23, s13)
    mu2 = np.sqrt(DM31 / (rv[2] ** 4 - rv[0] ** 4)); mm = mu2 * rv ** 2 * 1e3
    eta_sp = np.where(rv < 0, 1j, 1.0)
    mbb = [abs(np.sum(V[0] ** 2 * mm)), abs(np.sum(V[0] ** 2 * mm * np.sign(rv))), abs(np.sum(V[0] ** 2 * mm * eta_sp))]
    return dict(rho=rho, s13=s13, s12=s12, s23=s23, zz=zz, dl=deg(dl), J=J, a21=deg(a21), a31=deg(a31), mbb=mbb)
cands = [("-delta_nu (B2a Re)", -deg(dnu), "neu, blind"), ("-30 (Baum, B2a/B3)", -30.0, "k466c bekannt, nicht blind"),
         ("-15 (B3 einfach)", -15.0, "neu, blind"), ("+delta_nu (B2b Re)", deg(dnu), "neu, blind"), ("-delta_e (B2a Im)", -deg(de), "neu, blind")]
resC = {}
for nm, a_, tag in cands:
    for rule in ("ii", "iii"):
        o = model(a_, rule)
        if o is None: print(f"  {nm:22s} {rule:3s}: keine Loesung"); continue
        zz = o["zz"]; okC = abs(zz[1]) < 1 and abs(zz[0]) < 2 and abs(zz[2]) < 2 and abs(np.sin(np.radians(o['dl']))) > 0.9
        resC[(nm, rule)] = o
        print(f"  a = {a_:+8.3f} [{nm}; {tag}] Regel {rule:3s}: th13 {o['s13']:.5f} ({zz[0]:+.2f}s), th12 {o['s12']:.5f} ({zz[1]:+.2f}s), "
              f"th23 {o['s23']:.5f} ({zz[2]:+.2f}s), dCP {o['dl']:+.2f}, J {o['J']:+.5f}, a21 {o['a21']:+.1f}, a31 {o['a31']:+.1f}, rho {o['rho']:.5f}  C: {'ja' if okC else 'nein'}")
        print(f"        m_bb (+++) {o['mbb'][0]:.3f}, (Vorzeichen) {o['mbb'][1]:.3f}, (Spinor, i fuer nu1) {o['mbb'][2]:.3f} meV")
# 1-sigma-Fenster in a (Modell i, gepinnt, wie H246) zur Einordnung
print("  1-sigma-Fenster von sin2th12 in a (kappa gepinnt, Modell i): ", end="")
grid = np.arange(-60, 0.01, 0.5); ins = []
for a_ in grid:
    o = m.pin(Xa(a_))
    if o and abs((o["s12"] - S12) / S12E) < 1: ins.append(a_)
print(f"[{min(ins):+.1f}, {max(ins):+.1f}] Grad" if ins else "leer")

# ------------------------------------------------------------------ Teil D
print("\nTeil D (blind): Majorana-Lesarten unter den Operationen aus Teil A")
rv, Un = eig_sorted(Nhat(np.pi / 6 - X, 1))
print(f"  Wurzeln r = {np.round(rv, 6)}; S(2pi): r -> -r (alle Wurzeln)")
a = np.radians(-30.0); P = np.tan(X) * NK2 / np.cos(a) * (np.cos(a) * e1 + np.sin(a) * e2)
rho, delta, Ue = m.solve(P, X); V = Ue.conj().T @ Un
mu2 = np.sqrt(DM31 / (rv[2] ** 4 - rv[0] ** 4)); mm = mu2 * rv ** 2 * 1e3
readings = {"+++": lambda r: np.ones(3, complex), "Vorzeichen": lambda r: np.sign(r).astype(complex), "Spinor (i fuer r<0)": lambda r: np.where(r < 0, 1j, 1.0)}
for nm, f in readings.items():
    e0, e1_ = f(rv), f(-rv)
    m0, m1 = abs(np.sum(V[0] ** 2 * mm * e0)), abs(np.sum(V[0] ** 2 * mm * e1_))
    rel0 = deg(np.angle(e0 / e0[2])); rel1 = deg(np.angle(e1_ / e1_[2]))
    print(f"  {nm:20s}: relative Phasen {np.round(rel0, 1)} -> unter r -> -r {np.round(rel1, 1)};  m_bb {m0:.3f} -> {m1:.3f} meV  invariant: {abs(m0-m1) < 1e-9}")
print("  Komplexe Konjugation (Teil A (4)) kehrt alle Majorana-Phasen um: alpha -> -alpha; |m_bb| bleibt fuer jede Lesart gleich.")
print("\nEnde k467.")
