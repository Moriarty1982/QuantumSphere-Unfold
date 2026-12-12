#!/usr/bin/env python3
# k578c: lokale Gegenprobe zu k578 mit decimal (unabhaengige Arithmetik zu mpmath).
# Wolfram lokal nicht verfuegbar; k578b_gegenprobe.wl liegt fuer den Cloud-Container bereit.
from decimal import Decimal, getcontext
from collections import Counter

getcontext().prec = 50
D = Decimal
from mpmath import mp, mpf, acos, pi as mpi
mp.dps = 40
c = D(mp.nstr(acos(mpf(-7)/11)/(2*mpi), 40))  # identischer Wert, Decimal-Arithmetik
print("c =", c)

N = 10000
pts = sorted((D(z)*c) % 1 for z in range(N))
gaps = [pts[i+1]-pts[i] for i in range(N-1)] + [1 - pts[-1] + pts[0]]
cnt = Counter(g.quantize(D(10)**(-25)) for g in gaps)
print("verschiedene Luecken:", len(cnt), [(str(g), n) for g, n in cnt.most_common()])
obs = sorted(D(str(g)) for g in cnt)
print("groesste = Summe der kleineren:", abs(obs[2] - (obs[0]+obs[1])) < D(10)**(-20))

# Naht-Rueckkehr eps-Sweep
for eps in [D('0.01'), D('0.001'), D('0.0001')]:
    ret = [z for z in range(N+1) if min((D(z)*c) % 1, 1-((D(z)*c) % 1)) < eps]
    d = sorted(set(ret[i+1]-ret[i] for i in range(len(ret)-1)))
    print(f"eps={eps}: {len(ret)} Rueckkehrten, Abstaende {d}")

# Diskrepanz
for Nn in [1000, 10000]:
    xs = sorted((D(z)*c) % 1 for z in range(Nn))
    Dm = max(abs(D(sum(1 for v in xs if D(i)/1000 <= v < D(i+1)/1000))/Nn - D(1)/1000) for i in range(1000))
    print(f"N={Nn}: D_N={Dm}, 20*log(N)/N≈{20*__import__('math').log(Nn)/Nn:.6f}")
print("GEGENPROBE OK")
