#!/usr/bin/env python3
"""k511c (nachtraeglich, nach dem ersten Lauf von k511 gestellt): Warum gibt es im Im-Sektor keine Mischung?
Kruemmung und konvexe Huelle der Kurve c(delta). Aufruf: python3 k511c_nachtrag.py > k511c_out.txt"""
import numpy as np
from scipy.optimize import brentq, fsolve
PI = np.pi; D = PI / 180; X = 0.0395773
def c(d, A=1 / np.sqrt(2)): return 2 * A * np.exp(1j * d) + 0.5 * np.exp(-2j * d)
def c1(d, A=1 / np.sqrt(2)): return 2j * A * np.exp(1j * d) - 1j * np.exp(-2j * d)
def c2(d, A=1 / np.sqrt(2)): return -2 * A * np.exp(1j * d) - 2 * np.exp(-2j * d)
G = np.linspace(-PI, PI, 2000001)

print("== N1: Kruemmung der Kurve c(delta) = 2A e^{i delta} + (1/2) e^{-2i delta} ==")
d = np.linspace(-PI, PI, 7); 
for A in (1 / np.sqrt(2), 0.6, 0.8):
    kr = np.imag(np.conj(c1(d, A)) * c2(d, A)); formel = 4 * A ** 2 - 2 + 2 * A * np.cos(3 * d)
    print(f"  A = {A:.6f}: max |Im(conj(c')c'') - (4A^2 - 2 + 2A cos 3 delta)| = {np.max(np.abs(kr-formel)):.1e}; "
          f"Wendepunkte bei cos 3 delta = {(2-4*A**2)/(2*A):+.6f}" + (f", also delta = {np.arccos(np.clip((2-4*A**2)/(2*A),-1,1))/3/D:.4f} Grad" if abs((2-4*A**2)/(2*A)) <= 1 else ", keine"))
print("  Bei A = 1/sqrt(2) (Kern bei 45 Grad, K = 2/3): Kruemmung = sqrt(2) cos 3 delta, Wendepunkt genau bei delta = pi/6 (Re-Baum).")

print("\n== N2: konvexe Huelle; ist c* ein Randpunkt, der nur von einer Phase erreicht wird? ==")
def abstand(ds):
    """groesster Ueberstand der Kurve ueber die Tangente bei ds (<= 0 heisst: Tangente ist Stuetzgerade)"""
    n = -1j * c1(ds); n /= abs(n)
    return np.max(np.real((c(G) - c(ds)) * np.conj(n)))
dt = brentq(lambda s: abstand(s) - 1e-9, 0.05, PI / 6 - 1e-4)
print(f"  Stuetzgerade bis delta_t = {dt:.6f} rad = {dt/D:.4f} Grad (Doppeltangente zum Nachbarbogen); Wendepunkt bei 30 Grad")
for name, ds in (("Im: delta* = pi/12 - x", PI / 12 - X), ("Re: delta* = pi/6 - x", PI / 6 - X), ("Im-Baum pi/12", PI / 12), ("Re-Baum pi/6", PI / 6)):
    print(f"  {name:<24s} = {ds/D:7.4f} Grad: Ueberstand ueber die Tangente = {abstand(ds):+.6f} -> " + ("Eckpunkt der Huelle, keine Mischung moeglich" if abstand(ds) < 1e-9 else "im Inneren der Huelle, Mischungen moeglich"))
print(f"  Versatz, ab dem der Re-Sektor im Inneren liegt: phi > pi/6 - delta_t = {PI/6-dt:.6f} (x = {X})")
print(f"  Versatz, ab dem der Im-Sektor im Inneren laege: delta < -delta_t oder > delta_t, also nie fuer 0 < phi < pi/12 + delta_t")

print("\n== N3: Re-Sektor, Schar der Zwei-Punkt-Mischungen mit c = c* ==")
cst = c(PI / 6 - X); rs = np.random.default_rng(3)
print("  erste Lage delta_a (Raster pi/24) -> (p bei delta_a, delta_b):")
for k in range(-8, 17):
    da = k * PI / 24; sols = []
    for _ in range(300):
        v0 = [rs.uniform(0.02, 0.98), rs.uniform(-PI, PI)]
        g = lambda v: [(v[0] * c(da) + (1 - v[0]) * c(v[1]) - cst).real, (v[0] * c(da) + (1 - v[0]) * c(v[1]) - cst).imag]
        v, info, ier, _ = fsolve(g, v0, full_output=True)
        if ier == 1 and 1e-6 < v[0] < 1 - 1e-6 and max(abs(np.array(g(v)))) < 1e-12:
            db = (v[1] + PI) % (2 * PI) - PI
            if not any(abs(v[0] - s[0]) < 1e-6 and abs(db - s[1]) < 1e-6 for s in sols): sols.append((v[0], db))
    if sols: print(f"    {k}pi/24: " + "; ".join(f"p={p:.5f}, delta_b={db/D:+.3f} Grad = {db/(PI/24):+.3f} pi/24" for p, db in sorted(sols)))
print("  Zufallserwartung fuer den Sehnentest im Re-Sektor (10^5 zufaellige Paare, weite Fenster phi 1 %, K 1e-3):")
import importlib.util, io, contextlib, os
spec = importlib.util.spec_from_file_location("k511", os.path.join(os.path.dirname(os.path.abspath(__file__)), "k511_test_h294.py"))
k = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(k)
n = 100000; nw = 0; nphi = 0
for a_, b_ in zip(rs.uniform(-PI / 3, 2 * PI / 3, n), rs.uniform(-PI / 3, 2 * PI / 3, n)):
    p, dist = k.sehne(a_, b_, k.CST["Re"])
    if dist < 0.01:
        r = k.mix(p, a_, b_, "Re"); nphi += abs(r[0] - X) <= 0.01 * X; nw += (abs(r[0] - X) <= 0.01 * X) and (abs(r[1] - 2 / 3) <= 1e-3)
print(f"    beide weite Fenster: {nw} von {n}; erwartet fuer 300 Paare: {300*nw/n:.2f}; gefunden im Raster: 2")

print("\n== N4: der eine Kandidat aus A im 1-%-Fenster ohne die Normierung ==")
p = 1 - 0.5494056410 ** 2; chi = p * np.exp(1j * PI / 12) + (1 - p) * np.exp(1j * PI / 24)
print(f"  p = 1 - beta^2 bei pi/12, Rest bei pi/24: B = {abs(chi):.6f}, K - 2/3 = {-(1-abs(chi)**2)/3:+.2e} = {-(1-abs(chi)**2)/3/5.081e-6:+.0f} sigma_K; phi_eff = {PI/12-np.angle(chi):.7f} ({(PI/12-np.angle(chi)-X)/0.78e-6:+.0f} sigma)")
