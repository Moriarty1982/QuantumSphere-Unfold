#!/usr/bin/env python3
"""k509c (nachtraeglich, nach dem ersten Lauf von k509 gestellt). Aufruf: python3 k509c_nachtrag.py > k509c_out.txt"""
import numpy as np, importlib.util, io, contextlib, os
from scipy.optimize import brentq
spec = importlib.util.spec_from_file_location("k509", os.path.join(os.path.dirname(os.path.abspath(__file__)), "k509_test_h292.py"))
k = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()), np.errstate(all="ignore"):
    spec.loader.exec_module(k)
PI, X, D = np.pi, k.X, np.pi / 180

print("== N1: M1/M2 mit m = 1: K haengt nur von phi ab ==")
rng = np.random.default_rng(1)
Kx = 1 / 3 + 1 / (6 * np.cos(PI / 4 - X) ** 2)
mx = 0
for _ in range(2000):
    n = rng.integers(2, 6); eps = rng.uniform(-1, 1, n); w = rng.dirichlet(np.ones(n))
    ph, K = k.lese(eps, w, 1.0, "M1")
    mx = max(mx, abs(K / (1 / 3 + 1 / (6 * np.cos(PI / 4 - ph) ** 2)) - 1))
print(f"max relative Abweichung von K = 1/3 + 1/(6 cos^2(pi/4 - phi)) ueber 2000 Zufallsverteilungen: {mx:.1e}; bei phi = x: K = {Kx:.7f}, K - 2/3 = {Kx-2/3:+.5f}")

print("\n== N2: fuehrende Ordnung, schmale einseitige Verschiebung e (ein Punkt bei 45 - e) ==")
for mn, m in k.KOPPL.items():
    e = X / m; ph, K = k.lese([e], [1.0], m, "M1")
    print(f"  m={mn:<4s}: e = phi/m = {e/D:.3f} Grad, K = {K:.5f}, K - 2/3 = {K-2/3:+.5f} = {(K-2/3)/k.SK:+.0f} sigma_K; Naeherung -(2/(3m)) x = {-2*X/(3*m):+.5f}")

print("\n== N3: Schranke fuer symmetrische Streuung am Datenpunkt (Kern 45 +- s je 1/2, Richtung fest bei pi/12 - x) ==")
def K3(s, modus):
    kap = np.array([PI / 4 - s, PI / 4 + s]); dl = PI / 12 - X
    if modus == "M1":
        a = np.mean(np.cos(kap)) + np.cos(dl + 2 * PI * np.arange(3) / 3)
    else:
        a = np.sqrt(sum(0.5 * k.amps(kk, dl) ** 2 for kk in kap))
    Bc = (2 / 3) * np.sum(a * np.conj(k.W3)); return k.koide(a), PI / 12 - np.angle(Bc)
for modus in ("M1", "M3"):
    f = lambda s: abs(K3(s, modus)[0] - 2 / 3) - 2 * k.SK
    s = brentq(f, 1e-9, 0.2)
    print(f"  {modus}: |K - 2/3| <= 2 sigma_K  =>  s <= {s:.6f} rad = {s/D:.4f} Grad; dort phi_eff - x = {K3(s,modus)[1]-X:+.2e}; (K-2/3)/s^2 bei s=1e-3: {(K3(1e-3,modus)[0]-2/3)/1e-6:+.3f}")

print("\n== N4: Kann symmetrische Streuung (M3) am Baum (phi = 0) die Elektronmasse und phi ersetzen? ==")
me, mmu, mtau = 0.51099895, 105.6583755, 1776.93
def spec3(s):
    kap = np.array([PI / 4 - s, PI / 4 + s])
    return np.sort(sum(0.5 * k.amps(kk, PI / 12) ** 2 for kk in kap))
s = brentq(lambda s: spec3(s)[0] / spec3(s)[1] - me / mmu, 1e-6, 0.3)
m = spec3(s)
print(f"  s aus m_e/m_mu: {s:.5f} rad = {s/D:.3f} Grad; dann m_mu/m_tau = {m[1]/m[2]:.5f} (gemessen {mmu/mtau:.5f}, Abweichung {100*(m[1]/m[2]/(mmu/mtau)-1):+.1f} %), K = {k.koide(np.sqrt(m)):.5f}")

print("\n== N5: Dichte der Kandidaten um x (Zufallserwartung fuer das 1-%-Fenster in phi allein) ==")
ph = np.array([c[4] for c in k.ALL])
n10 = np.sum(np.abs(ph - X) <= 0.10 * X); n50 = np.sum(np.abs(ph - X) <= 0.5 * X)
print(f"  N = {len(ph)}; im 10-%-Fenster: {n10}, im 50-%-Fenster: {n50}; daraus erwartet im 1-%-Fenster: {n10/10:.1f} bzw. {n50/50:.1f}; gefunden: {np.sum(np.abs(ph-X)<=0.01*X)}")
sub = np.array([c[4] for c in k.C if c[1] in k.BETAGEW])
print(f"  Teilmenge beta (N = {len(sub)}): im 10-%-Fenster {np.sum(np.abs(sub-X)<=0.1*X)}, erwartet im 1-%-Fenster {np.sum(np.abs(sub-X)<=0.1*X)/10:.1f}, gefunden {np.sum(np.abs(sub-X)<=0.01*X)}")
K = np.array([c[5] for c in k.ALL]); triv = (np.abs(K - 2 / 3) <= 2 * k.SK)
phm = np.abs(((ph[triv] + PI / 4) % (PI / 2)) - PI / 4)
print(f"  Kandidaten im engen K-Fenster: {triv.sum()}; davon phi_eff ein Vielfaches von 90 Grad (auf 1e-9): {np.sum(phm < 1e-9)}; kleinstes |phi_eff| ungleich 0 darunter: {np.min(np.abs(ph[triv])[np.abs(ph[triv])>1e-9]) if np.any(np.abs(ph[triv])>1e-9) else float('nan'):.6f}")
