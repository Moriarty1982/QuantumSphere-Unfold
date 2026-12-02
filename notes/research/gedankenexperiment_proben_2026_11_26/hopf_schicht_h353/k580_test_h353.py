"""k580 (Test H353): Legt die x^3-Lichtlinie die Hopf-Schicht (und damit beta_sym = sin chi) fest? Und: pi/beta_sym gegen Ganghoehe 2pi/ln3.
Vorab: Vorab_H353_Hopf_Schicht.md (Commit 74b3e66). Kurve (Ringwinkel phi, Drehwinkel psi) aus ../hopf_ring_h352/k579_test_h352.py, Verdrehung 230,48 Grad (w = 1).
Schicht chi: z1 = cos(chi) e^{i phi}, z2 = sin(chi) e^{i psi} auf S^3; Hopf-Feld (i z1, i z2).
Aufruf: python k580_test_h353.py > k580_out.txt"""
import importlib.util, io, contextlib, os, numpy as np, sympy as sp
HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("k579", os.path.join(HIER, "..", "hopf_ring_h352", "k579_test_h352.py"))
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
B = 0.5494056
print("== Teil A (K-A) ==")
b = sp.symbols("beta", positive=True)
print(f"  2pi/ln3 = {float(2*sp.pi/sp.log(3)):.10f}; pi/beta_sym = {np.pi/B:.10f}; relativ {2*np.pi/np.log(3)/(np.pi/B)-1:+.3e}")
print(f"  2pi/ln3 = pi/beta  <=>  beta = {sp.solve(sp.Eq(2*sp.pi/sp.log(3), sp.pi/b), b)[0]} = {0.5*np.log(3):.10f} (= artanh 1/2, H271); beta_sym/(ln3/2) - 1 = {B/(0.5*np.log(3))-1:+.3e}")
print("  -> gleiche Abweichung wie beta_sym gegen 1/2 ln 3: der Zusammenhang IST die Identifikation aus H271, keine neue Beziehung.")

print("\n== Teil B ==")
tau = 360 - 2 * np.degrees(np.arctan(3 / np.sqrt(2)))
_, w, rest, phg, psg = m.ringlinie(tau)
phg = np.unwrap(phg); phg = phg - phg[0]
print(f"  Kurve: Windung w = {w}, Knick {abs(rest):.3f} Grad; phi laeuft {np.degrees(phg[-1]-phg[0]):.1f} Grad, psi {np.degrees(psg[-1]-psg[0]):.1f} Grad (+Schluss)")
print("  psi(phi) haengt nicht von der Streckung K ab: phi = (pi - gam/2) s fuer jedes K (Ringwinkel = Bruchteil der Wurst), psi aus der Sphaere.")
def s3(chi, ph, ps): return np.stack([np.cos(chi) * np.cos(ph), np.cos(chi) * np.sin(ph), np.sin(chi) * np.cos(ps), np.sin(chi) * np.sin(ps)], -1)
def proj(X): return X[:, :3] / (1 - X[:, 3:4])
def gl(X, Y):
    X2 = np.roll(X, -1, 0); Y2 = np.roll(Y, -1, 0); mx = (X + X2) / 2; my = (Y + Y2) / 2; dx = X2 - X; dy = Y2 - Y; tot = 0.0
    for i in range(0, len(mx), 400):
        r = mx[i:i + 400, None, :] - my[None, :, :]; cr = np.cross(dx[i:i + 400, None, :], dy[None, :, :])
        tot += np.sum(np.einsum("ijk,ijk->ij", cr, r) / np.linalg.norm(r, axis=2)**3)
    return tot / (4 * np.pi)
print("  K-B1 Verschlingung zweier Kopien (Versatz 90 Grad) auf der Schicht chi, stereografisch:")
for chi in (0.3, np.arcsin(B), np.arcsin(1 / np.sqrt(3)), 1.0, 1.3):
    # Projektionspunkt (0,0,0,1) liegt nicht auf der Schicht (sin chi < 1)
    L = gl(proj(s3(chi, phg, psg)), proj(s3(chi, phg, psg + np.pi / 2)))
    print(f"    chi = {chi:.6f} (sin chi = {np.sin(chi):.6f}): Lk = {L:+.4f}")
# K-B2: D(chi)
dph = np.gradient(phg); dps = np.gradient(psg)
def D(chi, vorz):
    X = s3(chi, phg, psg); T = np.gradient(X, axis=0)
    H = np.stack([-np.cos(chi) * np.sin(phg), np.cos(chi) * np.cos(phg), -vorz * np.sin(chi) * np.sin(psg), vorz * np.sin(chi) * np.cos(psg)], -1)
    ds = np.linalg.norm(T, axis=1)
    cosang = np.abs(np.sum(T * H, 1)) / (ds * np.linalg.norm(H, axis=1))
    return np.degrees(np.sum(np.arccos(np.clip(cosang, -1, 1)) * ds) / np.sum(ds))
chis = np.linspace(1e-3, np.pi / 2 - 1e-3, 400)
for vorz, name in ((1, "Hopf (i z1, i z2)"), (-1, "Gegen-Hopf (i z1, -i z2)")):
    d = np.array([D(c, vorz) for c in chis])
    innen = [i for i in range(1, len(d) - 1) if d[i] < d[i - 1] and d[i] < d[i + 1]]
    print(f"  K-B2 {name}: D von {d[0]:.3f} Grad (chi -> 0) ueber max {d.max():.2f} Grad bei chi = {chis[d.argmax()]:.4f} bis {d[-1]:.3f} Grad (chi -> pi/2);"
          f" innere lokale Minima: {len(innen)}" + ("".join(f"; chi* = {chis[i]:.5f}, beta* = sin chi* = {np.sin(chis[i]):.6f}" for i in innen)))
    print(f"     D bei chi_M = arcsin beta_sym: {D(np.arcsin(B), vorz):.3f} Grad; bei chi_H = arcsin(1/sqrt3): {D(np.arcsin(1/np.sqrt(3)), vorz):.3f} Grad")
