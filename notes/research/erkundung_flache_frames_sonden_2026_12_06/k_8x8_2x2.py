# 16 = 8 ⊗ 2 (Cayley-Dickson-Verdopplung: Paare (e_k, e_{k+8}), Kern-Paar (e_0, e_8)).
# Wie viele Summanden X⊗Y (X 8×8, Y 2×2) braucht eine Doppeldrehung M = L(e_i)L(e_j)? (Operator-Schmidt-Rang)
import os, sys, itertools, collections
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k_viertel.py')).read().split("for n in (8,16):")[0])
n=16; mul=cd_mult(n); E=np.eye(n)
L=[np.array([mul(E[i],E[k]) for k in range(n)]).T for i in range(n)]
def schmidt(M):
    # Index e_{a + 8 s}: a in 0..7 (8er-Faktor), s in 0..1 (2er-Faktor); M[(a,s),(b,t)] -> R[(a,b),(s,t)]
    T=M.reshape(2,8,2,8)            # [s,a,t,b]
    R=T.transpose(1,3,0,2).reshape(64,4)
    sv=np.linalg.svd(R,compute_uv=False); return int(np.sum(sv>1e-9))
lines=[]
for name,ops in [("einzelne Vierteldrehung L(e_i)",[(i,) for i in range(1,16)]),
                 ("Doppeldrehung L(e_i)L(e_j), i≠j",[(i,j) for i,j in itertools.product(range(1,16),repeat=2) if i!=j])]:
    C=collections.Counter()
    for op in ops:
        M=L[op[0]] if len(op)==1 else L[op[0]]@L[op[1]]
        r=schmidt(M)
        if len(op)==2:
            i,j=op; ass=((1<=i<=7 and 9<=j<=15) or (1<=j<=7 and 9<=i<=15)) and abs(i-j)!=8
            C[(r,"Assessor" if ass else "sonst")]+=1
        else: C[(r,"")]+=1
    lines.append(name+": "+", ".join(f"Rang {r} {t}: {c}" for (r,t),c in sorted(C.items())))
# Beispiel: Zerlegung von L(e_1) als Summe X⊗Y
print("\n".join(lines)); open(os.path.join(OUT,"k_8x8_2x2_out.txt"),"w").write("\n".join(lines)+"\n")
r1=[i for i in range(1,16) if schmidt(L[i])==1]
r1d=[(i,j) for i,j in itertools.product(range(1,16),repeat=2) if i!=j and schmidt(L[i]@L[j])==1]
extra=[f"Rang 1 (rein X⊗Y) einzeln: {r1}", f"Rang 1 doppelt: {r1d}"]
M=L[8]; T=M.reshape(2,8,2,8); Y=T[:,0,:,0]; extra.append(f"L(e_8): 2×2-Faktor (Ausschnitt a=b=0) = {Y.tolist()}")
print("\n".join(extra)); open(os.path.join(OUT,"k_8x8_2x2_out.txt"),"a").write("\n".join(extra)+"\n")
