# Zwei Vierteldrehungen hintereinander: L(e_i) L(e_j) für Oktonionen (und Sedenionen), Tafel und Einordnung
import numpy as np, itertools, collections, sys
def cd_mult(n):
    if n==1: return lambda a,b: a*b
    m=cd_mult(n//2); h=n//2
    conj=lambda x: np.concatenate([[x[0]],-x[1:]])
    def mult(x,y):
        a,b=x[:h],x[h:]; c,d=y[:h],y[h:]
        cc=lambda v: conj(v) if h>1 else v
        return np.concatenate([m(a,c)-m(cc(d),b), m(d,a)+m(b,cc(c))])
    return mult
for n in (8,16):
    mul=cd_mult(n); E=np.eye(n)
    L=[np.array([mul(E[i],E[k]) for k in range(n)]).T for i in range(n)]
    R=[np.array([mul(E[k],E[i]) for k in range(n)]).T for i in range(n)]
    tab=np.zeros((n,n),int); idx=np.zeros((n,n),int)
    for i in range(n):
        for j in range(n):
            p=mul(E[i],E[j]); k=int(np.argmax(abs(p))); idx[i,j]=k; tab[i,j]=int(round(p[k]))
    print(f"=== Dimension {n} ===")
    print("Vorzeichentafel e_i e_j = s·e_k (Zeilen i, Spalten j):")
    for i in range(n): print(" ".join(f"{'+' if tab[i,j]>0 else '-'}{idx[i,j]:<2d}" for j in range(n)))
    C=collections.Counter()
    for i,j in itertools.product(range(1,n),repeat=2):
        M=L[i]@L[j]
        if np.allclose(M,-np.eye(n)): C["−1 (i = j: Halbdrehung)"]+=1; continue
        k=idx[i,j]; s=tab[i,j]
        if np.allclose(M,s*L[k]): C["= ±L(e_i e_j) (assoziativ, eine Vierteldrehung)"]+=1
        else:
            sq=M@M
            lab="≠ L(e_i e_j); Quadrat "+("−1" if np.allclose(sq,-np.eye(n)) else "+1" if np.allclose(sq,np.eye(n)) else "anders")
            C[lab]+=1
    print("L(e_i)·L(e_j) für imaginäre i, j:",dict(C))
    # Schleifenbedingung: symmetrische Vorzeichen e_i e_j + e_j e_i? -> antisymmetrisch, daher Dreiecke der Fano-Ebene
    tri=0; frust=0
    for a,b,c in itertools.combinations(range(1,n),3):
        if idx[a,b]==c:
            tri+=1; prod=tab[a,b]*tab[b,c]*tab[c,a]
            if prod<0: frust+=1
    print(f"Tripel mit e_a e_b = ±e_c: {tri}; davon mit Vorzeichenprodukt s_ab·s_bc·s_ca = −1: {frust}")
