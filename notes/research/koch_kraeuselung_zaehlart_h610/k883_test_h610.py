"""H610 (k883): Koch-Kräuselung als Zählart (OP1). Vorab: Vorab_H610_Koch_Kraeuselung_Zaehlart.md (cd2e8d31)."""
import numpy as np
from scipy.optimize import brentq
n = np.arange(1, 4001); j = n/2
DK = np.log(4)/np.log(3); dK = 1 + DK
gL = 1.8646998; bsym = 0.5494056; half_ln3 = 0.5*np.log(3)
win_b = (2/3.6425228, 2/3.6378188)
a = lambda jj: np.sqrt(jj*(jj+1))
def Dmoran(g, r): return brentq(lambda D: np.sum(g*r**D)-1, 0.05, 20, xtol=1e-14)
def beta(D): return np.sqrt((D-1)/(D+1)) if D > 1 else float('nan')
inwin = lambda b: win_b[0] <= b <= win_b[1]
res = []
def chk(name, ok): res.append(ok); print(("PASS " if ok else "FAIL ")+name)
print(f"D_Koch = {DK:.9f}, d_K = 1+D_Koch = {dK:.9f}; Fenster beta {win_b[0]:.6f}..{win_b[1]:.6f}")
r0 = 2.0**(-a(j)/a(0.5))
# Kontrolle Moran
DM = Dmoran(2+0*n, r0); print(f"Kontrolle D_M = {DM:.9f} (gamma_L 1.8646998), beta = {beta(DM):.9f}")
chk("Kontrolle D_M = gamma_L auf 1e-6", abs(DM-gL) < 1e-6)
# K1
print("K1 Einbettung d_K:")
wmax = 0
for w in range(1, 6):
    Dw = Dmoran(w+0*n, r0); s = np.sum(w*r0**dK); s2 = np.sum(w*r0**2)
    fits = s <= 1 and Dw <= dK
    if fits: wmax = w
    print(f"  w={w}: D={Dw:.6f}, sum w r^dK = {s:.6f}, sum w r^2 = {s2:.6f}, passt in d_K: {fits}")
chk("a: K1 groesste ganze Kopienzahl w = 2", wmax == 2)
# K2
print("K2 gekraeuseltes Spektrum:")
exps = {"DK/2": DK/2, "DK": DK, "1/DK": 1/DK, "2/DK": 2/DK}
def k2(e, gname):
    ae = a(j)**e; r = 2.0**(-ae/ae[0]); g = 2+0*n if gname == "2" else n+1.0
    return Dmoran(g, r)
hits = 0; exact = []
for en, e in exps.items():
    for gname in ("2", "2j+1"):
        D = k2(e, gname); b = beta(D); h = inwin(b); hits += h
        print(f"  e={en:5s} ({e:.6f}), g={gname:5s}: D={D:.9f}, beta={b:.9f}, im Fenster: {h}, |beta-1/2 ln3|={abs(b-half_ln3):.2e}, |D-gL|={abs(D-gL):.2e}")
        if abs(b-half_ln3) < 1e-9 or abs(D-gL) < 1e-7: exact.append((en, gname))
# K3
print("K3 Koch als Regel:")
for name, D in (("D_Koch", DK), ("1+D_Koch", dK)):
    b = beta(D); h = inwin(b); hits += h
    print(f"  {name}: D={D:.9f}, beta={b:.9f}, im Fenster: {h}")
    if abs(b-half_ln3) < 1e-9 or abs(D-gL) < 1e-7: exact.append((name, ""))
print(f"Treffer im Fenster: {hits} von 10")
# Zufallskontrolle
rng = np.random.default_rng(610); cnt = 0; N = 2000; dist = []
for _ in range(N):
    d = rng.uniform(1, 2); hr = 0
    for e in (d/2, d, 1/d, 2/d):
        for gname in ("2", "2j+1"):
            ae = a(j)**e; r = 2.0**(-ae/ae[0]); g = 2+0*n if gname == "2" else n+1.0
            hr += inwin(beta(Dmoran(g, r)))
    hr += inwin(beta(d)) + inwin(beta(1+d)); dist.append(hr)
    cnt += hr >= max(hits, 1)
p = cnt/N; print(f"Zufall: Anteil mit >= max(Treffer,1) = {p:.4f}; mittlere Trefferzahl {np.mean(dist):.4f}")
chk("b1: Treffer im Fenster und p <= 0.05", hits >= 1 and p <= 0.05)
chk("b2: exakte Identitaet (beta = 1/2 ln3 oder D = gamma_L)", len(exact) > 0)
# nachgerechnete Identitaeten (Information)
print(f"Identitaeten: D_Koch*log2(3) = {DK*np.log2(3):.12f}; ln2/D_Koch = {np.log(2)/DK:.12f} = 1/2 ln3 {half_ln3:.12f}")
print(f"D_M fuer beta = 1/2 ln3: {(1+half_ln3**2)/(1-half_ln3**2):.9f}; D(w=3) - d_K = {Dmoran(3+0*n, r0)-dK:.6f}")
print(f"Ergebnis: {sum(res)} PASS, {len(res)-sum(res)} FAIL")
