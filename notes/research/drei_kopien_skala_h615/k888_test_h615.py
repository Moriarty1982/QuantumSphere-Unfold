"""H615 (k888): Welche Flaeche traegt drei Kopien je Skala (Vorab 97b13ade)."""
import numpy as np
from scipy.optimize import brentq
n = np.arange(1, 200001); j = n / 2
a = np.sqrt(j * (j + 1)); r = 2.0 ** (-a / a[0])
def D(g): return brentq(lambda x: np.sum(g * r ** x) - 1, 0.05, 20, xtol=1e-14)
Dw = {w: D(w + 0 * n) for w in range(1, 8)}
DT, DM, DP = 1.0, Dw[2], D(n + 1.0)
dJ = 1.2962; dK = 1 + np.log(4) / np.log(3)
res = []
def chk(s, ok): res.append(ok); print(("PASS " if ok else "FAIL ") + s)
print("D_w:", {w: round(v, 9) for w, v in Dw.items()}, " D_P =", round(DP, 9))
inv = {"1": 1, "2": 2, "3": 3, "d_K": dK, "1+dJ": 1 + dJ, "2dJ": 2 * dJ, "1+log2 3": 1 + np.log2(3),
       "D_M": DM, "D_P": DP, "1+D_M": 1 + DM, "1+D_P": 1 + DP}
def wmax(d): return max([0] + [w for w, v in Dw.items() if v <= d])
print("L1 Inventar:")
three = []
for k, d in inv.items():
    wm = wmax(d); print(f"  {k:9s} d = {d:.6f}  w_max = {wm}")
    if wm == 3: three.append(k)
chk(f"a: genau 1+dJ traegt w_max = 3 (gefunden {three})", three == ["1+dJ"])
lo, hi = 0.549069, 0.549779
def readouts(D3):
    out = {"beta": np.sqrt((D3 - 1) / (D3 + 1))}
    for X, DX in (("T", DT), ("M", DM), ("P", DP)):
        q = D3 / DX
        t = np.tanh(0.5 * np.arccosh(q)) if q >= 1 else np.nan
        out["t/" + X] = t; out["lam/" + X] = t / 2
    return out
def hits(o):
    h = int(lo <= o["beta"] <= hi)
    for k, v in o.items():
        if k.startswith("t/") and np.isfinite(v): h += any(abs(v - z) < 1e-3 for z in (0.5, 1.0))
        if k.startswith("lam/") and np.isfinite(v): h += any(abs(v - z) < 1e-3 for z in (0.25, 0.5))
    return h
o3 = readouts(Dw[3]); print("L2 Ablesungen D_3 =", f"{Dw[3]:.12f}")
for k, v in o3.items(): print(f"  {k:6s} = {v:.12f}")
h3 = hits(o3)
rng = np.random.default_rng(615); Ds = rng.uniform(2, 3, 2000)
p = np.mean([hits(readouts(x)) >= max(h3, 1) for x in Ds])
print(f"Treffer D_3: {h3}; Nullmodell Anteil >= max(h,1): {p:.4f}")
chk("b1: Treffer mit p <= 0,05", h3 >= 1 and p <= 0.05)
ids = [abs(Dw[3] - z) for z in (1.8646998, 1 + dJ, dK)] + [abs(o3["beta"] - 0.5 * np.log(3))] + \
      [abs(o3[k] - z) for k in o3 if k.startswith("t/") and np.isfinite(o3[k]) for z in (0.5, 1.0)]
print(f"kleinster Abstand zu Bestandszahl/Ziel: {min(ids):.3e}")
chk("b2: exakte Identitaet < 1e-9", min(ids) < 1e-9)
print(f"nachtraeglich: D_4 = {Dw[4]:.6f}, 1+dJ - D_3 = {1+dJ-Dw[3]:.6f}, D_P - D_3 = {DP-Dw[3]:.6f}")
print(f"Summe: {sum(res)} PASS, {len(res)-sum(res)} FAIL")
