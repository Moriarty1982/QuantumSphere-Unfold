"""k463c (Nachtrag zu H246, nachtraeglich): die 1-Parameter-Familie im Raum G_anti (rein Z3-geladen und antisymmetrisch, wie K2).
Aufruf aus diesem Ordner: python3 k463c_g_anti.py > k463c_out.txt
"""
import numpy as np
import k463_test_h246 as m

Ga = m.G_anti
K2 = m.DIRS["K-2"] / np.linalg.norm(m.DIRS["K-2"])
# Basis so drehen, dass die erste Richtung K2 ist
c1 = np.array([np.real(np.trace(B.conj().T @ K2)) for B in Ga]); c1 /= np.linalg.norm(c1)
e1 = sum(c * B for c, B in zip(c1, Ga)); e2 = sum(c * B for c, B in zip(np.array([-c1[1], c1[0]]), Ga))
print("G_anti: Basis e1 = K2, e2 senkrecht dazu (in G, antisymmetrisch)")
print("  e2 auf DIRS: " + ", ".join(f"{n} {np.real(np.trace((m.DIRS[n]/np.linalg.norm(m.DIRS[n])).conj().T @ e2)):+.4f}" for n in m.DIRS))
print("  e2 exakt reell-imaginaer (e2 = i*K, K reell antisymmetrisch):", np.allclose(e2.real, 0), "\n  K =", np.round(e2.imag, 6).tolist())
print("\n  Winkel a (e = cos a e1 + sin a e2), Staerke an th13 gepinnt; Massen exakt nachgefuehrt")
print("   a/deg   kappa     rho      sin2th12 (z)       sin2th23 (z)      sin d")
rows = []
for a in np.radians(np.arange(-90, 91, 5)):
    o = m.pin(np.cos(a) * e1 + np.sin(a) * e2)
    if o is None: print(f"  {np.degrees(a):+6.1f}   (th13 nicht erreicht)"); continue
    zz = m.z(o["s12"], o["s23"], o["s13"]); rows.append((a, o))
    print(f"  {np.degrees(a):+6.1f}  {o['kappa']:.5f}  {o['rho']:.5f}  {o['s12']:.5f} ({zz[1]:+5.2f})  {o['s23']:.5f} ({zz[2]:+5.2f})  {o['sd']:+.4f}")
ok = [(a, o) for a, o in rows if abs(o["rho"] - 1) < 2e-3 and abs(o["sd"]) > 0.99]
best = min(ok, key=lambda t: t[1]["s12"])
print(f"\n  Minimum (Massen + |sin d|>0,99) auf dem Raster: a = {np.degrees(best[0]):+.1f} deg, sin^2 th12 = {best[1]['s12']:.5f} ({m.z(best[1]['s12'], best[1]['s23'], best[1]['s13'])[1]:+.2f} s)")
from scipy.optimize import brentq
f = lambda a: m.pin(np.cos(a) * e1 + np.sin(a) * e2)["s12"] - m.S12
sgn = [(a, f(a)) for a, _ in rows]
for (a1, v1), (a2, v2) in zip(sgn, sgn[1:]):
    if v1 * v2 < 0:
        a0 = brentq(f, a1, a2, xtol=1e-10); o = m.pin(np.cos(a0) * e1 + np.sin(a0) * e2); zz = m.z(o["s12"], o["s23"], o["s13"])
        print(f"  sin^2 th12 = Datenwert bei a = {np.degrees(a0):+.3f} deg: rho = {o['rho']:.5f}, sin^2 th23 = {o['s23']:.5f} ({zz[2]:+.2f} s), sin d = {o['sd']:+.4f}, kappa = {o['kappa']:.5f}")
