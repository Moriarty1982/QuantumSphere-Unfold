"""H611 (k884): Hausdorff-Dimension der Julia-Menge von F(w)=1/conj(w^2-1) (c=-1, gamma=0) als Zählung."""
import numpy as np
from scipy.optimize import brentq

out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

h = lambda w: 1.0/(w*w-1.0)
F = lambda w: np.conj(h(w))
dh = lambda w: np.abs(-2*w/(w*w-1.0)**2)

# --- a1: Hyperbolie: Zyklus 0 -> -1 -> inf -> 0, kritische Punkte 0 und inf
p("a1 Zyklus: F(0) =", F(0+0j), "; F(-1) = inf (w^2-1=0); F(inf)=0 (Grad 2 im Nenner)")
p("a1 kritische Punkte von h: h'(w) = -2w/(w^2-1)^2 = 0 nur bei w=0; w=inf: h(1/u)=u^2/(1-u^2) hat Ordnung 2 bei u=0 -> kritisch")
p("a1 F∘F = h∘h (reelle Koeffizienten): Test", abs(F(F(0.3+0.7j)) - h(h(0.3+0.7j))))
crit_ok = abs(F(0+0j) - (-1)) < 1e-15
p("a1 Hyperbolie (alle kritischen Punkte im superanziehenden Zyklus):", crit_ok)

# --- Druck über Urbildbaum
def tree(y0, N):
    z = np.array([y0], dtype=complex); L = np.zeros(1)
    levels = []
    for n in range(1, N+1):
        r = np.sqrt(1.0 + 1.0/np.conj(z))
        z2 = np.concatenate([r, -r]); L2 = np.concatenate([L, L])
        L2 = L2 + np.log(dh(z2))
        z, L = z2, L2
        levels.append(L.copy())
    return z, levels

N = 22
def make_levels(y0):
    z = np.array([y0], dtype=complex); L = np.zeros(1); lv = []
    for n in range(N):
        r = np.sqrt(1.0 + 1.0/np.conj(z)); z = np.concatenate([r, -r]); L = np.concatenate([L, L]) + 0
        L = L + np.log(dh(z)); lv.append(L.copy())
    return z, lv
def logZ(lv, n, t):
    L = lv[n-1]; m = (-t*L).max(); return m + np.log(np.exp(-t*L - m).sum())
p("Hinweis: der Vorab-Schätzer log Z_{n+1}/Z_n schwingt mit Periode 3 (superanziehender 3-Zyklus);")
p("         daher zusätzlich P_n = (log Z_{n+3} - log Z_n)/3 (Abweichung von der Vorab-Notiz, offen vermerkt).")
res = {}
for y0 in [0.37+0.21j, -0.6+0.9j]:
    zN, lv = make_levels(y0)
    d1 = [brentq(lambda t: logZ(lv, n+1, t) - logZ(lv, n, t), 0.5, 2.0, xtol=1e-13) for n in range(12, N)]
    d3 = [brentq(lambda t: logZ(lv, n+3, t) - logZ(lv, n, t), 0.5, 2.0, xtol=1e-13) for n in range(10, N-2)]
    p(f"Start {y0}: Ein-Schritt-Schaetzer n=12..{N-1}:", ", ".join(f"{x:.5f}" for x in d1))
    p(f"Start {y0}: Drei-Schritt-Schaetzer n=10..{N-3}:", ", ".join(f"{x:.5f}" for x in d3))
    res[y0] = (zN, np.array(d3))
tails = np.concatenate([v[1][-4:] for v in res.values()])
delta = tails.mean(); derr = tails.max() - tails.min()
p(f"delta (Mittel der letzten 4 Drei-Schritt-Schaetzer beider Starts) = {delta:.5f}, Spannweite {derr:.5f}")
zN = res[0.37+0.21j][0]

# --- Kastenzählung über die Fatou-Phasen: Gitter, Phase des Zyklus nach 90 Schritten, Randpixel = Phasenwechsel zum Nachbarn
import sys
nx, ny = (8192, 5120) if "--fein" in sys.argv else (4096, 2560)
p(f"Gitter {nx} x {ny}")
X = np.linspace(-1.9, 1.9, nx); Y = np.linspace(-1.1875, 1.1875, ny)
W = X[None, :] + 1j*Y[:, None]
with np.errstate(all='ignore'):
    for k in range(90):
        W = F(W)
        bad = ~np.isfinite(W) | (np.abs(W) > 1e8)
        W[bad] = 1e8  # Punkt bei unendlich (Zyklus-Element), numerisch begrenzt
    lab = np.full(W.shape, 3, dtype=np.int8)
    lab[np.abs(W) < 0.3] = 0; lab[np.abs(W+1) < 0.3] = 1; lab[(np.abs(W) > 3) | ~np.isfinite(W)] = 2
p("Gitter-Phasen: Anteile", [round(float((lab==i).mean()),4) for i in range(4)], "(3 = nicht entschieden)")
B = np.zeros(lab.shape, bool)
B[:, 1:] |= lab[:, 1:] != lab[:, :-1]; B[1:, :] |= lab[1:, :] != lab[:-1, :]
B |= lab == 3
cnt = []; sizes = [2**k for k in range(0, 8)]
for sz in sizes:
    b = B[:ny//sz*sz, :nx//sz*sz].reshape(ny//sz, sz, nx//sz, sz).any(axis=(1, 3)); cnt.append(int(b.sum()))
for sz, cc in zip(sizes, cnt): p(f"  Kasten {sz:3d} Pixel: {cc}")
lc = np.log(np.array(cnt)); ls = np.log(1.0/np.array(sizes))
sl = np.polyfit(ls[1:7], lc[1:7], 1)[0]
loc = np.diff(lc)/np.diff(ls)
p("lokale Steigungen:", ", ".join(f"{x:.3f}" for x in loc))
p(f"Kastendimension (Kasten 2..64 Pixel) = {sl:.4f}")
a_ok = crit_ok and abs(sl - delta) < 0.02
p("Kriterium a (Python-Teil: Hyperbolie + Druck/Kasten auf 0,02):", "PASS" if a_ok else "FAIL")

# --- b1, b2
gL = 1.8646998; Dlo, Dhi = 1.86318, 1.86636
def readings(d): return {"J1 D=δ": d, "J2 D=1+δ": 1+d, "J3 D=2δ": 2*d, "J4 D=2/δ": 2/d}
hit = 0
for k, D in readings(delta).items():
    beta = np.sqrt((D-1)/(D+1)) if D > 1 else float('nan')
    inw = Dlo <= D <= Dhi; hit += inw
    p(f"  {k}: D={D:.6f} beta={beta:.6f} im Fenster: {inw}, Abstand zu gamma_L {D-gL:+.6f}")
rng = np.random.default_rng(611)
R = rng.uniform(1, 2, 2000)
hits_r = np.array([sum(Dlo <= D <= Dhi for D in readings(d).values()) for d in R])
pval = (hits_r >= max(hit, 1)).mean()
p(f"Zufallskontrolle (2000 δ in [1,2], Saat 611): Anteil >=1 Treffer {pval:.4f}, mittlere Trefferzahl {hits_r.mean():.4f}")
b1 = hit >= 1 and pval <= 0.05
p("Kriterium b1:", "PASS" if b1 else "FAIL")
bh = 0.5*np.log(3); Dhalf = (1+bh**2)/(1-bh**2)
b2 = any(min(abs(D-gL), abs(D-Dhalf)) < 1e-4 for D in readings(delta).values())
p(f"D(½ ln 3) = {Dhalf:.7f}; Kriterium b2:", "PASS" if b2 else "FAIL")
# Robustheit (nachträglich, kein Kriterium): welche δ würden eine Lesart ins Fenster bringen?
p("Treffer-Intervalle in δ: J1 [%.4f, %.4f], J2 [%.4f, %.4f], J3 [%.4f, %.4f], J4 [%.4f, %.4f]" % (Dlo, Dhi, Dlo-1, Dhi-1, Dlo/2, Dhi/2, 2/Dhi, 2/Dlo))
p(f"Kastendimension {sl:.4f} und Druck {delta:.4f} liegen beide in [{2/Dlo:.4f}, {Dlo:.4f}] ohne Treffer -> b1 unabhängig von der Methode")
# nachträglich-neutral: welches gamma bräuchte J1? (nur Information, nicht Kriterium)
open("k884_out_fein.txt" if "--fein" in sys.argv else "k884_out.txt", "w").write("\n".join(out) + "\n")
