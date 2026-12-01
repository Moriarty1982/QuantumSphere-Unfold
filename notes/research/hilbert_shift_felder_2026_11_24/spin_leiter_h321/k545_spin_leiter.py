"""k545 (Erkundung H321): Leiter beta(k_max) der abgeschnittenen Zaehlregel.  Plan: Plan_H321_Spin_Leiter.md.
Aufruf: python3 k545_spin_leiter.py > k545_out.txt"""
import math
import mpmath as mp

mp.mp.dps = 30
c = lambda k: mp.sqrt(mp.mpf(k) * (k + 2) / 3)
MZ = 91.1880


def gam(kmax, ks=None):
    ks = ks or range(1, kmax + 1)
    S = lambda g: mp.fsum(mp.mpf(2) ** (1 - g * c(k)) for k in ks)
    if list(ks) == [1]:
        return mp.mpf(1)
    return mp.findroot(lambda g: S(g) - 1, 1.6)


beta = lambda g: mp.sqrt((g - 1) / (g + 1))
mW = lambda b: MZ * float((1 + b * b) / (1 - b * b)) / math.sqrt(1 + float((1 + b * b) / (1 - b * b)) ** 2)
GINF = gam(400); BINF = beta(GINF); P0 = mp.log(3) / 2
WIN = (0.549074, 0.549784)
print(f"volle Regel: gamma_L = {mp.nstr(GINF, 12)}, beta = {mp.nstr(BINF, 12)}; 1/2 ln 3 = {mp.nstr(P0, 12)}")

print("\n== L1 Die Leiter ==")
print(f"{'k_max':>5s} {'j_max':>5s} {'gamma_L':>14s} {'beta':>13s} {'eta':>10s} {'Zuwachs beta':>13s} {'Verh.':>8s} {'Anteil an beta':>14s} {'p_k (volle Regel)':>18s} {'m_W':>9s} Fenster")
prev = mp.mpf(0); prevd = None; rows = {}
for k in range(1, 31):
    g = gam(k); b = beta(g); d = b - prev
    ratio = (d / prevd) if (prevd and prevd > 0) else None
    pk = mp.mpf(2) ** (1 - GINF * c(k))
    rows[k] = (g, b)
    print(f"{k:5d} {k / 2:5.1f} {mp.nstr(g, 12):>14s} {mp.nstr(b, 11):>13s} {mp.nstr(mp.atanh(b), 8):>10s} {mp.nstr(d, 6):>13s} "
          f"{(mp.nstr(ratio, 5) if ratio else '-'):>8s} {mp.nstr(b / BINF, 8):>14s} {mp.nstr(pk, 8):>18s} {mW(b):9.4f} {'ja' if WIN[0] <= b <= WIN[1] else 'nein'}")
    prev, prevd = b, d
print(f"Grenzverhaeltnis der Zuwaechse 2^(-gamma_L/sqrt3) = {mp.nstr(mp.mpf(2) ** (-GINF / mp.sqrt(3)), 8)}; Summe der p_k = {mp.nstr(mp.fsum(mp.mpf(2) ** (1 - GINF * c(k)) for k in range(1, 400)), 12)}")
print(f"p_1 = 2^(1 - gamma_L) = {mp.nstr(mp.mpf(2) ** (1 - GINF), 10)} (k396); p_1 - beta = {mp.nstr(mp.mpf(2) ** (1 - GINF) - BINF, 4)}")

print("\n== L2 Fenster ==")
kw = min(k for k in rows if WIN[0] <= rows[k][1] <= WIN[1])
print(f"kleinstes k_max im 2-sigma-Fenster von m_W: {kw} (j_max = {kw / 2}); beta = {mp.nstr(rows[kw][1], 9)}; davor {mp.nstr(rows[kw - 1][1], 9)}")
TAU = (0.549126, 0.549388)
kt = [k for k in rows if TAU[0] <= rows[k][1] <= TAU[1]]
print(f"k_max mit beta im 2-sigma-Bereich von m_tau ueber H102 [{TAU[0]}; {TAU[1]}] (aus k543): {kt}; die volle Regel liegt knapp darueber ({mp.nstr(BINF, 9)})")

print("\n== L3 Stufen des Turms ==")
for lab, ks in (("Darstellungsdimension k + 1 = 2^n", [1, 3, 7, 15]), ("k = 2^n", [1, 2, 4, 8, 16])):
    print(f"  {lab}: " + "; ".join(f"k_max = {k}: beta = {mp.nstr(rows[k][1], 9)} ({'im' if WIN[0] <= rows[k][1] <= WIN[1] else 'nicht im'} Fenster)" for k in ks))
for lab, ks in (("nur Spins mit k + 1 = 2^n (k = 1, 3, 7, 15, 31, 63)", [1, 3, 7, 15, 31, 63]), ("nur k = 2^n (1, 2, 4, ..., 64)", [1, 2, 4, 8, 16, 32, 64])):
    g = gam(None, ks); print(f"  Regel {lab}: gamma_L = {mp.nstr(g, 9)}, beta = {mp.nstr(beta(g), 9)}")

print("\n== L4 Frames als Spin-Inhalt ==")
print("  R: nur j = 1/2, gamma_L = 1 exakt (2^(1 - gamma) = 1).  M: alle Spins.  P: gamma_L -> unendlich, kein Spin traegt (S -> 0).")
print(f"  T: beta -> 1/beta gibt gamma_L -> (1 + 1/b^2)/(1 - 1/b^2) = -gamma_L = {mp.nstr(-(1 + BINF ** -2) / (BINF ** -2 - 1), 10)}; die Zaehlsumme divergiert fuer gamma < 0: keine Zaehlregel fuer T")
print("  Zwischenstufen liegen auf der Hoehenlinie zwischen R und M bei t = beta(k_max); in Rapiditaet von R aus:")
print("   " + "; ".join(f"k_max {k}: {mp.nstr(mp.atanh(rows[k][1]) / mp.atanh(BINF), 5)}" for k in (1, 2, 3, 4, 5, 7, 10, 15)) + "  (Anteil der Rapiditaet von M)")

print("\n== L5 Katalog (Schwelle 0,05 %) ==")
gs = mp.log(2) / (mp.pi * mp.sqrt(3)); phi = mp.mpf("0.0395773")
cat = {"1/2": mp.mpf(1) / 2, "1/3": mp.mpf(1) / 3, "2/3": mp.mpf(2) / 3, "1/4": mp.mpf(1) / 4, "3/4": mp.mpf(3) / 4, "1/sqrt2": 1 / mp.sqrt(2), "1/sqrt3": 1 / mp.sqrt(3),
       "sqrt3/2": mp.sqrt(3) / 2, "sqrt(2/3)": mp.sqrt(mp.mpf(2) / 3), "ln 2": mp.log(2), "1/2 ln 3": P0, "ln 3": mp.log(3), "tanh 1/2": mp.tanh(0.5), "tanh 1": mp.tanh(1),
       "arctan 1/2": mp.atan(0.5), "tan 1/2": mp.tan(0.5), "pi/6": mp.pi / 6, "pi/12": mp.pi / 12, "gamma_string": gs, "2 gamma_string": 2 * gs, "phi": phi}
catg = dict(cat); catg.update({"sqrt2": mp.sqrt(2), "sqrt3": mp.sqrt(3), "sqrt(5/2)": mp.sqrt(2.5), "3/2": mp.mpf(3) / 2, "5/3": mp.mpf(5) / 3, "7/4": mp.mpf(7) / 4, "11/6": mp.mpf(11) / 6,
                               "9/5": mp.mpf(9) / 5, "goldener Schnitt": (1 + mp.sqrt(5)) / 2})
for k in range(1, 8):
    catg[f"1 + {k} gamma_string"] = 1 + k * gs
targets = [(f"beta({k})", rows[k][1], cat) for k in (2, 3, 4, 5)] + [(f"gamma_L({k})", rows[k][0], catg) for k in (2, 3, 4, 5)] + [(f"eta({k})", mp.atanh(rows[k][1]), cat) for k in (2, 3)]
TOL = mp.mpf("0.0005")
hits = 0
for nm, val, cc in targets:
    best = min(cc.items(), key=lambda q: abs(q[1] / val - 1))
    h = [n for n, x in cc.items() if abs(x / val - 1) <= TOL]; hits += len(h)
    print(f"  {nm} = {mp.nstr(val, 9)}: Treffer {h or 'keine'}; naechster {best[0]} = {mp.nstr(best[1], 8)} ({mp.nstr((best[1] / val - 1) * 100, 3)} %)")
ch = 0; n_ctrl = 0
for s in (-0.03, -0.02, -0.01, 0.01, 0.02, 0.03):
    for nm, val, cc in targets:
        n_ctrl += 1; ch += sum(1 for x in cc.values() if abs(x / (val * (1 + s)) - 1) <= TOL)
print(f"  Treffer: {hits} bei {len(targets)} Zielen; Kontrolle: {ch} Treffer bei {n_ctrl} verschobenen Zielen")

print("\n== L6 Naehe zu 1/2 ln 3 ==")
for k in range(8, 14):
    print(f"  k_max = {k}: beta - 1/2 ln 3 = {mp.nstr(rows[k][1] - P0, 4)}; Abstand zur naechsten Stufe {mp.nstr(rows[k + 1][1] - rows[k][1], 4)}")
kb = min(rows, key=lambda k: abs(rows[k][1] - P0))
gap = rows[kb + 1][1] - rows[kb - 1][1]
print(f"  naechste Stufe: k_max = {kb} (j_max = {kb / 2}), Abstand {mp.nstr(rows[kb][1] - P0, 4)}; Zufallsmass: 2|Abstand| / (halber Abstand der Nachbarstufen {mp.nstr(gap / 2, 4)}) = {mp.nstr(2 * abs(rows[kb][1] - P0) / (gap / 2), 3)}")
