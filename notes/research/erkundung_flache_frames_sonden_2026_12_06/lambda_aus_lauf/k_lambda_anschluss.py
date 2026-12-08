# Erkundung Punkt 93, Teil C: Anschluss von H an das Original (H(t₀) = 1/t₀ ⇔ J'(t₀)/J(t₀) = 4/t₀ = 8, exakt in k_lambda_exakt.wl).
# J' hängt nicht von λ ab (C ist diagonal und vertauscht mit der Kopplung C t/(λJ)), also ist das eine Bedingung an die Daten, nicht an λ.
import os, numpy as np
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); _P=HERE
base=os.path.join(os.path.dirname(HERE),'rueckwirkung_blind_h538','k770_rueckwirkung_blind_h538.py')
src=open(base).read().rsplit('if __name__=="__main__":',1)[0]
__file__=base; exec(src); __file__=_me; HERE=_P
lines.clear()
U=hitsC(538,Cp)
def Jp(u,lam):
    G=-1j*(M0+Cp*T0_/(lam*JC(u,Cp)))
    du=G@u; return float(2*np.real(np.trace(u.conj().T@Cp@du)))
r=[]
for u in U:
    J0=JC(u,Cp); a=Jp(u,T0_**4/J0); b=Jp(u,7*T0_**4/J0); r.append((a/J0,abs(a-b)/max(abs(a),1e-30)))
r=np.array(r)
pl(f"Saat 538 ({len(U)}): J'(t₀)/J(t₀) Quantile 0/10/25/50/75/90/100 % = "+", ".join(f"{q:.3g}" for q in np.percentile(r[:,0],[0,10,25,50,75,90,100])))
pl(f"   Unabhängigkeit von λ (c = 1 gegen c = 7): max relative Differenz {r[:,1].max():.1e}")
pl(f"   Anteil mit |J'/J − 8| < 0,5: {np.mean(abs(r[:,0]-8)<0.5):.3f}; Anteil J' > 0: {np.mean(r[:,0]>0):.3f}")
open(os.path.join(HERE,'k_lambda_anschluss_out.txt'),'w').write("\n".join(lines)+"\n")
