# Sedenion-Nullteiler der Form e_i ± e_j zählen (Cayley-Dickson), Vergleich mit Marcs 16×15
import numpy as np, itertools
def cd_mult(n):
    if n==1: return lambda a,b: a*b
    m=cd_mult(n//2); h=n//2
    conj=lambda x: np.concatenate([[x[0]],-x[1:]])
    def mult(x,y):
        a,b=x[:h],x[h:]; c,d=y[:h],y[h:]
        cc=lambda v: conj(v) if h>1 else v
        return np.concatenate([m(a,c)-m(cc(d),b), m(d,a)+m(b,cc(c))])
    return mult
mul=cd_mult(16); E=np.eye(16)
diags=[]
for i,j in itertools.combinations(range(1,16),2):
    for s in (1,-1): diags.append(((i,j,s),E[i]+s*E[j]))
zd=set(); pairs=0
for (k1,x),(k2,y) in itertools.product(diags,repeat=2):
    if np.allclose(mul(x,y),0): zd.add(k1); pairs+=1
units=sorted({k[0] for k in zd}|{k[1] for k in zd})
print("Diagonalen e_i±e_j, die Nullteiler sind:",len(zd))
print("geordnete Paare (x,y) mit x·y = 0:",pairs)
print("beteiligte Einheiten:",units,"(Anzahl",len(units),")")
print("Assessoren (Einheitenpaare):",len({k[:2] for k in zd}))
print("Marc: 16×15 =",16*15)
