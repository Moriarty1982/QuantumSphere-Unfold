# Symmetrie der 8 Sonden-Linien {k*45° ± 16,22°} mod 180° und Zerlegung in Vierer
import itertools
d=16.2218
L=sorted({round((k*45+s*d)%180,4) for k in range(4) for s in (1,-1)})
print("Linien:",L)
def norm(x): return round(x%180,4)
G=[("rot%d"%c,lambda t,c=c:norm(t+c)) for c in (0,45,90,135)]+[("refl%d"%c,lambda t,c=c:norm(c-t)) for c in (0,45,90,135)]
for n,g in G: assert sorted(norm(g(t)) for t in L)==L
Edom=[t for t in L if min(t,180-t)<45]
print("E-dominant:",Edom)
def stab(S): return [n for n,g in G if sorted(g(t) for t in S)==sorted(S)]
print("Stabilisator E-Menge:",stab(Edom))
for a,b,c in [("rot0","rot90","refl0"),("rot0","rot45","rot90"),("rot0","rot90","refl45")]:
    H=[x for x in G if x[0] in (a,b,c)]
    orb=sorted({g(L[0]) for _,g in H}|{g(g2(L[0])) for _,g in H for _,g2 in H})
    print("Untergruppe",a,b,c,"-> Bahn von",L[0],":",orb)
