# Bahnen der 28 Sondenpaare unter der Symmetrie des Bildes (Linien mod 180°)
import itertools
d=16.2218
L=sorted({round((k*45+s*d)%180,4) for k in range(4) for s in (1,-1)})
nm={t:("A" if min(t%90,90-t%90)<20 else "L")+str(round(t,1)) for t in L}
def n(x): return round(x%180,4)
G=[lambda t,c=c:n(t+c) for c in (0,45,90,135)]+[lambda t,c=c:n(c-t) for c in (0,45,90,135)]
seen=set(); k=0
for p in itertools.combinations(L,2):
    if frozenset(p) in seen: continue
    orb={frozenset((g(p[0]),g(p[1]))) for g in G}; seen|=orb; k+=1
    ang=round(min(abs(p[0]-p[1]),180-abs(p[0]-p[1])),1)
    print(f"Kantenart {k}: Winkel {ang}°, {len(orb)} Paare:",sorted(tuple(sorted(nm[x] for x in q)) for q in orb))
