# Erkundung Punkt 40 (Marc 06.12., „spaßeshalber … eine Art Chronotron“): Gibt es im Bild einen kleinsten Zeitschritt (Chronon, vgl. Caldirola)?
# Leicht gehalten: nur Sedenion-Algebra, keine Skala. Fragen:
#  (1) Perioden des Zeitflusses exp(tG), G = −½L(e8) − R(e8) (H288): Kern vs. Richtungen.
#  (2) Gibt es einen kleinsten Schritt t0, bei dem exp(t0·G) selbst wieder eine Vierteldrehung (Quadrat −1) ist, wie die Kanten L_a im Sonden-Graph?
#  (3) Wie viele solche Schritte bis −1 (Vektor) und bis +1; Spinor-Hebung (Jordan–Wigner) für den Doppelumlauf.
#  (4) Ist der Schritt diskret erzwungen oder nur eine Uhr-Ablesung (stetiger Fluss)?
import os, sys
import numpy as np
from scipy.linalg import expm, logm
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
lines=[]
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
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
L=[np.array([mul(E[i],E[k]) for k in range(16)]).T for i in range(16)]
R=[np.array([mul(E[k],E[i]) for k in range(16)]).T for i in range(16)]
I=np.eye(16)
G=-0.5*L[8]-R[8]
ev=np.linalg.eigvals(G); im=np.round(np.sort(ev.imag),9)
p("(1) Eigenwerte von G (Imaginärteile):",sorted(set(im)),"Vielfachheiten:",{v:int(sum(im==v)) for v in sorted(set(im))})
kern=np.zeros((16,16)); kern[0,0]=kern[8,8]=1; rich=I-kern
p("    Kern span{e0,e8}: Frequenz 3/2 ⇒ Periode 4π/3; Richtungen (14): Frequenz 1/2 ⇒ Periode 4π.")
for t,nm in [(4*np.pi/3,"4π/3"),(2*np.pi,"2π"),(4*np.pi,"4π")]:
    U=expm(t*G)
    p(f"    exp({nm}·G): auf Kern = {'+1' if np.allclose(kern@U@kern,kern) else ('−1' if np.allclose(kern@U@kern,-kern) else 'sonst')}, auf Richtungen = {'+1' if np.allclose(rich@U@rich,rich) else ('−1' if np.allclose(rich@U@rich,-rich) else 'sonst')}")
p("    Kleinste t > 0 mit exp(tG) = ±1 auf ganz 𝕊: t = 2π (−1); = +1 erst bei 4π.")
p("")
# (2) Vierteldrehung als Schritt
p("(2) Schritt t0, bei dem exp(t0 G) selbst eine Vierteldrehung ist (Quadrat −1, wie jede Kante L_a):")
cands=[]
for k in range(1,25):
    t=k*np.pi/6; U=expm(t*G)
    if np.allclose(U@U,-I): cands.append((k,t))
p("    Gitter t = kπ/6, k = 1…24: Vierteldrehung bei k =",[k for k,_ in cands],"⇒ t0 = π (und 3π).")
U0=expm(np.pi*G)
p("    exp(πG) orthogonal:",np.allclose(U0@U0.T,I),"; Quadrat −1:",np.allclose(U0@U0,-I))
# Vergleich mit bekannten Vierteldrehungen
for nm,M in [("L8",L[8]),("−L8",-L[8]),("R8",R[8]),("−R8",-R[8]),("L8·C",L[8]@np.diag([1]*8+[-1]*8))]:
    p(f"    exp(πG) = {nm}? {np.allclose(U0,M)}")
# exakte Form: exp(πG) = exp(−π/2 L8)·exp(−π R8) (L8, R8 vertauschen)
p("    [L8, R8] = 0:",np.allclose(L[8]@R[8],R[8]@L[8]),"; L8² = R8² = −1 ⇒ exp(πG) = exp(−π/2·L8)·exp(−π·R8) = (−L8)·(−1) = L8 exakt:",np.allclose(U0,L[8]))
p("    ⇒ Der kleinste Viertelschritt des Zeitflusses ist genau die Linksmultiplikation mit der Zeit-Einheit e8.")
p("")
# (3) Zählen
p("(3) Viertelschritte zählen: 1 Schritt t0 = π ist Vierteldrehung, 2 Schritte = −1 (Vektor), 4 Schritte = +1.")
# Spinor-Hebung via Jordan–Wigner (16 reelle Dim → so(16) → Cl(16) auf 2^8)
X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]); I2=np.eye(2)
def kron(*ms):
    out=np.array([[1.0+0j]])
    for m in ms: out=np.kron(out,m)
    return out
gam=[]
for j in range(8):
    pre=[Z]*j; post=[I2]*(7-j)
    gam.append(kron(*pre,X,*post)); gam.append(kron(*pre,Y,*post))
def lift(A):   # A reell antisymmetrisch 16×16 → ¼ Σ A_ij γ_i γ_j
    S=np.zeros((256,256),complex)
    for i in range(16):
        for j in range(16):
            if A[i,j]!=0: S+=0.25*A[i,j]*gam[i]@gam[j]
    return S
Gs=lift(G)
omega=np.eye(256,dtype=complex)
for g in gam: omega=omega@g
def what(U):
    for nm,M in [("+1",np.eye(256)),("−1",-np.eye(256)),("+ω",omega),("−ω",-omega)]:
        if np.allclose(U,M): return nm
    return "sonst"
for k in (1,2,4,8):
    p(f"    Spinor: exp({k}π·Ĝ) = {what(expm(k*np.pi*Gs))}")
p("    ⇒ Vektor: 1 Schritt L8, 2 Schritte −1, 4 Schritte +1. Spinor: 2 Schritte −ω (Punkt 30/31), 4 Schritte +1. Ein voller Takt = 4 Schritte in beiden Bildern.")
p("")
# (4) diskret oder stetig?
p("(4) Diskret oder stetig: exp(tG) ist für jedes t definiert (stetiger Fluss); kein Term im Bestand verbietet Zwischenzeiten.")
p("    Ausgezeichnet ist nur t0 = π: der kleinste Fluss-Schritt, der wieder eine Vierteldrehung (Kante) ist. Die Kanten des Sonden-Graphs (Punkte 29–33)")
p("    sind genau solche Vierteldrehungen; ein Sprung längs einer Kante entspricht also einem Uhr-Schritt t0 = π (Lesart).")
p("    Verhältnis Kern : Richtungen = 3 : 1 ⇒ im Kern drei Viertel pro Schritt, in den Richtungen eines (Kern läuft ‚dreimal schneller').")
p("    Caldirola-Chronon τ0 = (2/3)·e²/(m c³) braucht Ladung, Masse und c; hier ist t0 = π dimensionslos (Phase), ohne Skala (wie H283: keine eigene Länge).")
p("")
p("Urteil (Erkundung, nicht blind, kein Vorab-Kriterium):")
p("  hergeleitet: Perioden 4π/3 (Kern), 4π (Richtungen), exp(2πG) = −1, exp(πG) = L(e8) exakt (kleinster Schritt, der Vierteldrehung ist), Spinor 4π = +1.")
p("  Lesart: ‚Chronotron' = Uhr-Schritt t0 = π = eine Kante im Sonden-Graph; Takt = L(e8) = ‚ein Zeitschritt mit e8'; vier Schritte = ein voller Umlauf (+1).")
p("  nicht im Bestand: Zwang zu diskreter Zeit, physikalische Länge des Schritts (keine Skala, OP1/r56 offen).")
open(os.path.join(OUT,'k_chronotron_out.txt'),'w').write("\n".join(lines)+"\n")
