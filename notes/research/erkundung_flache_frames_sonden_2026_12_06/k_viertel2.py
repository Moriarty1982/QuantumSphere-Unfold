import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
import numpy as np, itertools, collections
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])
n=16; mul=cd_mult(n); E=np.eye(n)
L=[np.array([mul(E[i],E[k]) for k in range(n)]).T for i in range(n)]
odd=[]; ev=collections.Counter()
for i,j in itertools.product(range(1,n),repeat=2):
    if i==j: continue
    sq=L[i]@L[j]@L[i]@L[j]
    if not np.allclose(sq,-np.eye(n)):
        odd.append((i,j)); w=np.round(np.linalg.eigvalsh((sq+sq.T)/2),6); ev[tuple(sorted(set(w)))]+=1
print("Paare mit Quadrat ≠ −1:",len(odd))
print("alle mit i in 1..7, j in 9..15 (oder umgekehrt), j ≠ i+8:",all(((1<=i<=7 and 9<=j<=15) or (1<=j<=7 and 9<=i<=15)) and abs(i-j)!=8 for i,j in odd))
print("Eigenwerte (symm. Teil) des Quadrats:",dict(ev))
i,j=odd[0]; sq=L[i]@L[j]@L[i]@L[j]; print("Beispiel",(i,j),"Spur des Quadrats:",round(np.trace(sq),6))
