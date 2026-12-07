# Erkundung Punkt 58: Frequenzen von A(ω) = s + ω X_k exakt, s = S/√15 (Vierteldrehung), X_k Drehung e0 → e_k
# Herleitung: V = span{e0, e_k, s e0, s e_k} ist invariant; auf V⊥ ist X_k = 0 und s eine Vierteldrehung (Frequenz 1, 12-fach).
# Auf V (Basis e0, e_k, f0 = s e0, fk = s e_k; a = ⟨e_k, s e0⟩): A e0 = f0 + ω e_k, A e_k = fk − ω e0, A f0 = −(1+aω) e0, A fk = −(1+aω) e_k.
import os, json
import numpy as np, sympy as sp
_me=os.path.abspath(__file__); _HERE=os.path.dirname(_me)
base=os.path.join(os.path.dirname(_HERE),'omega_fenster','k_omega_fenster.py')
src=open(base).read().split('import time, sys')[0]
__file__=base; exec(src); __file__=_me
lines.clear()
def p(*a): s_=" ".join(str(x) for x in a); print(s_); lines.append(s_)
s=S/np.sqrt(15)
p("Kontrolle s² = −1:", np.allclose(s@s,-np.eye(16)))
# symbolisch, reduziert
w,x,a=sp.symbols('omega x a')
M4=sp.Matrix([[0,-w,-(1+w*a),0],[w,0,0,-(1+w*a)],[1,0,0,0],[0,1,0,0]])
cp=sp.factor((M4-x*sp.eye(4)).det())
p("det(A|_V − x) =", cp, " = (x² + 1 + aω)² + ω² x² :", sp.expand(cp-((x**2+1+a*w)**2+w**2*x**2))==0)
nu=sp.symbols('nu',positive=True)
p("Frequenzen ν (x = ±iν):", sp.solve(cp.subs(x,sp.I*nu),nu), " mit a = 1/√15")
mats={}
for k in range(9,16):
    X=Xk(k); i0,ik=int(np.argmax(P[0])),int(np.argmax(P[k]))
    E0=np.zeros(16); E0[i0]=1; Ek=np.zeros(16); Ek[ik]=1
    av=Ek@s@E0
    B=np.column_stack([E0,Ek,s@E0,s@Ek]); Q,_=np.linalg.qr(B)
    inv=max(np.linalg.norm((np.eye(16)-Q@Q.T)@(M@Q)) for M in (s,X))
    Bp=np.linalg.pinv(B); red=Bp@(s+0.37*X)@B
    M4n=np.array(M4.subs({w:0.37,a:av}).evalf(),dtype=float)
    err=0
    for om in np.linspace(-2,2,41):
        ev=np.sort(np.abs(np.linalg.eigvals(s+om*X).imag))
        r=np.sqrt(1+om/np.sqrt(15)+om**2/4); fo=np.sort(np.r_[np.ones(12),[abs(om/2+r)]*2,[abs(-om/2+r)]*2])
        err=max(err,np.max(np.abs(ev-fo)))
    p(f"k = {k}: a = ⟨e_k, s e0⟩ = {av:.6f} (1/√15 = {1/np.sqrt(15):.6f}); V invariant unter s, X_k (Rest {inv:.1e}); reduzierte Matrix = Formel ({np.abs(red-M4n).max():.1e}); "
      f"Frequenzen 16×16 gegen Formel, ω ∈ [−2, 2]: max Abweichung {err:.1e}")
    mats[k]=np.rint(X).astype(int).tolist()
p("Folgerungen: ν₊ − ν₋ = |ω|; ν₊ ν₋ = 1 + ω/√15; ν₊ + ν₋ = 2√(1 + ω/√15 + ω²/4), kleinst bei ω = −2/√15 (dort 2√(14/15)); ν₋ = 0 erst bei ω = −√15.")
json.dump({'S':S.astype(int).tolist(),'X':mats},open(os.path.join(_HERE,'matrizen.json'),'w'))
open(os.path.join(_HERE,'k_frequenzformel_out.txt'),'w').write("\n".join(lines)+"\n")
