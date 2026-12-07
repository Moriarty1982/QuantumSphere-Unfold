# Erkundung (ohne Vorab-Notiz): Coleman-Bounce im Kern-Paar des OP5-Sonden-Laufs. Gibt es eine euklidische Bounce-Lösung, und folgt eine Zahl für Λ?
import os, numpy as np
from scipy.linalg import expm
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me)
k762=os.path.join(os.path.dirname(HERE),'tunnel_e8_h530','k762_tunnel_e8_h530.py')
src=open(k762).read().split('# ---------- Propagator')[0]
__file__=k762; exec(src); __file__=_me; HERE=os.path.dirname(_me)
lines.clear()
H0=1j*S/np.sqrt(15); assert np.allclose(H0,H0.conj().T)
ev=np.linalg.eigvalsh(H0); p("A) Spektrum von H₀ = iS/√15:",sorted(set(np.round(ev,10))),"Vielfachheiten",[int((np.abs(ev-x)<1e-9).sum()) for x in (-1,1)])
# B) euklidischer Fluss bei eingefrorenem t: <H> fällt monoton (d<H>/dτ = -2 Var H)
rng=np.random.default_rng(76); worst=0; ret=np.inf
for t in (0.5,1.0,2.0,4.0,8.0):
    Ht=H0+Cp/t**3
    for _ in range(200):
        u=rng.normal(size=16)+1j*rng.normal(size=16); u/=np.linalg.norm(u)
        E=[];
        for tau_ in np.linspace(0,6,301):
            v=expm(-Ht*tau_)@u; v/=np.linalg.norm(v); E.append((v.conj()@Ht@v).real)
        E=np.array(E); worst=max(worst,np.diff(E).max())
        ret=min(ret,np.abs(E[1:]-E[0]).max())
p(f"B) euklidischer Fluss e^(-H(t)τ), t ∈ {{½,1,2,4,8}}, je 200 Zustände: größter Anstieg von ⟨H⟩ je Schritt {worst:.1e} (≤ 0 ⇒ monoton fallend); kein Lauf kehrt zu ⟨H⟩(0) zurück (kleinster Abstand max|ΔE| {ret:.2e})")
# C) Kern-Paar: Kompression und Schur-Komplement sind 2x2 hermitesch => V(θ,φ) ist eine Sinusform, ein Minimum je Strahl
c=[e0,e8]; Hc=H0[np.ix_(c,c)]; p("C) Kompression von H₀ auf (e₀, e₈):",np.round(Hc*np.sqrt(15),6).tolist(),"/√15; C auf dem Kern = 0:",bool(np.allclose(Cp[np.ix_(c,c)],0)))
pr=[i for i in range(16) if i not in c]
for t in (0.5,2.0,8.0):
    Ht=H0+Cp/t**3
    for E in (-1.5,-0.5):
        Sig=Ht[np.ix_(c,pr)]@np.linalg.inv(E*np.eye(14)-Ht[np.ix_(pr,pr)])@Ht[np.ix_(pr,c)]; Heff=Hc+Sig
        th=np.linspace(0,np.pi,721); ph=np.linspace(0,2*np.pi,361)
        V=np.array([[ (np.array([np.cos(a),np.exp(1j*b)*np.sin(a)]).conj()@Heff@np.array([np.cos(a),np.exp(1j*b)*np.sin(a)])).real for b in ph] for a in th])
        # 2x2 hermitesch: V = Spur/2 + (Bloch-Vektor h)·n, auf der Kern-Kugel genau ein Minimum (Eigenvektor zu λ_min) und ein Maximum
        lam=np.linalg.eigvalsh(Heff)
        p(f"   t = {t}, E = {E}: H_eff hermitesch {np.allclose(Heff,Heff.conj().T)}, Eigenwerte {np.round(lam,5).tolist()}, min V (Gitter) {V.min():.5f} = λ_min {lam[0]:.5f}; max V {V.max():.5f} = λ_max {lam[1]:.5f}")
# D) euklidische Drehung e0 -> e8 im Kern-Paar allein: Amplitude ~ sinh, kein exp(-B)
taus=np.array([1,2,4,8,16]); amp=[abs((expm(-Hc*x)@np.array([1,0]))[1])/np.linalg.norm(expm(-Hc*x)@np.array([1,0])) for x in taus]
p("D) Kern-Paar allein, euklidisch: Anteil e₈ nach τ =",taus.tolist(),":",np.round(amp,5).tolist(),"(strebt gegen 1/√2: Eigenvektor zu −1/√15, kein Tunnelfaktor e^(−B))")
# E) Λ-Ablesung: Laufzeit ohne Skala; am de-Sitter-Augenblick t = ½, H = 2/3: Λ_eff t² = 3 (H t)²
p(f"E) dimensionslos Λ_eff·t² = 3·(H·t)² am de-Sitter-Augenblick (t = ½, H = 2/3): {3*(2/3*0.5)**2:.6f} = 1/3 (Datenwahl, Punkt 48)")
open(os.path.join(HERE,'k_coleman_out.txt'),'w').write("\n".join(lines)+"\n")
