"""H618 (k891): Kern-Leiter g_m(j) = h(m, 2j) in Moran-Form. Vorab: Vorab_H618_Grund_d2_Zaehlflaeche.md."""
from math import comb, sqrt, log
import mpmath as mp
mp.mp.dps = 30
J = [mp.mpf(n)/2 for n in range(1, 4001)]           # j = 1/2 ... 2000
a = lambda j: mp.sqrt(j*(j+1)); a0 = a(mp.mpf(1)/2)
r = [mp.power(2, -a(j)/a0) for j in J]
def h(m, k):
    return comb(k+m-1, m-1) - (comb(k+m-3, m-1) if k >= 2 else 0)
def D(g):
    f = lambda x: mp.fsum(gi*ri**x for gi, ri in zip(g, r) if gi) - 1
    return mp.findroot(f, (mp.mpf('0.2'), mp.mpf(12)), solver='bisect')  # f faellt streng in x
beta = lambda d: mp.sqrt((d-1)/(d+1)) if d > 1 else mp.nan
res = []
def chk(s, ok): res.append(ok); print(("PASS " if ok else "FAIL ") + s)
gL = mp.mpf('1.8646998'); DP = mp.mpf('2.151501')
Dm = {}
for m in range(1, 7):
    g = [h(m, int(2*j)) for j in J]
    if m == 1:   # nur j = 1/2 mit Gewicht 1: (1/2)^D = 1  =>  D = 0
        Dm[m] = mp.mpf(0)
    else:
        Dm[m] = D(g)
    print(f"m={m}: g(1/2..2)={g[:4]}  D_m={mp.nstr(Dm[m],15)}  in (m-1,m]: {m-1 < Dm[m] <= m}  beta={mp.nstr(beta(Dm[m]),10)}")
# Kontrolle w_max-Packung (Gewicht konstant w) aus H615
Dw = {w: D([w]*len(J)) for w in (2, 3)}
print("Moran D_2, D_3:", mp.nstr(Dw[2], 12), mp.nstr(Dw[3], 12))
chk("a: m=2 gibt D=gamma_L<=2, w_max(2)=2", abs(Dm[2]-gL) < 1e-6 and Dw[2] <= 2 < Dw[3])
inside = [m for m in Dm if m-1 < Dm[m] <= m]
print("m mit D_m in (m-1,m]:", inside)
chk("b1: nur m=2 liegt in (m-1,m]", inside == [2])
lo, hi = mp.mpf('0.549069'), mp.mpf('0.549779')
b2 = any((lo <= beta(Dm[m]) <= hi) or abs(Dm[m]-DP) < 1e-3 for m in (3, 4))
for m in (3, 4): print(f"m={m}: beta={mp.nstr(beta(Dm[m]),10)}, |D_m-D_P|={mp.nstr(abs(Dm[m]-DP),6)}")
chk("b2: m=3/4 im Fenster oder = D_P", b2)
# Nachtrag-Kontrolle: Abbruch j<=2000 ausreichend (letzter Term m=6)
print("letzter Term m=6 bei D_6:", mp.nstr(h(6, 4000)*r[-1]**Dm[6], 5))
print(f"{sum(res)} PASS, {len(res)-sum(res)} FAIL")
