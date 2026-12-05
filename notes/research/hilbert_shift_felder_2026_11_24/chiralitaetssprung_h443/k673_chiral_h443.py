#!/usr/bin/env python3
"""k673 (H443): Chiralitaetssprung statt J_B.  T1-T4 wie in Vorab_H443.md.
Konventionen wie k672: psibar = psi^dag g0, E_i = psibar s^{0i} psi, B_i = psibar s^{jk} psi ((jk)=(23),(31),(12)),
s^{mn} = i/2 [g^m,g^n]. Weyl-Darstellung (chiral): g0 = X (x) 1 in (Chiralitaet) (x) (Spin), g5 = i g0g1g2g3.
Normierung des Kopplungsterms: W = (kappa/r) sum_i (E_i (x) E_i + B_i (x) B_i), kappa = alpha
(H441: kappa = alpha gilt in der Normierung W = 2(E1.E2+B1.B2) fuer reine elektrische Quelle; ohne Faktor 2 waere kappa = alpha/2;
hier wird kappa = alpha uebernommen, Bilinear-Normierung psi^dag M psi bei ||psi|| = 1).
Ausgabe: k673_out.txt neben diesem Skript."""
import os, sys
import numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
class Tee:
    def __init__(s, f): s.f, s.o = f, sys.stdout
    def write(s, x): s.o.write(x); s.f.write(x)
    def flush(s): s.o.flush(); s.f.flush()
_fh = open(os.path.join(HERE, "k673_out.txt"), "w", encoding="utf-8")
sys.stdout = Tee(_fh)
rng = np.random.default_rng(673)

I2 = sp.eye(2); X = sp.Matrix([[0,1],[1,0]]); Y = sp.Matrix([[0,-sp.I],[sp.I,0]]); Z = sp.Matrix([[1,0],[0,-1]])
kr = sp.kronecker_product
sig = [X, Y, Z]
# Weyl: g0 = X(x)1, g^i = [[0,s],[-s,0]] = iY (x) s_i
g = [kr(X, I2)] + [kr(sp.I*Y, s) for s in sig]
g5 = sp.simplify(sp.I*g[0]*g[1]*g[2]*g[3])
def smn(m, n): return sp.I/2*(g[m]*g[n] - g[n]*g[m])
jk = [(2,3),(3,1),(1,2)]
E = [g[0]*smn(0,i) for i in (1,2,3)]
B = [g[0]*smn(*jk[i]) for i in range(3)]
def pauli_dec(M):
    """Zerlegung in P (x) sigma_s; P in I,X,Y,Z (Chiralitaet), s in I,x,y,z (Spin)"""
    P = {"I": I2, "X": X, "Y": Y, "Z": Z}
    out = {}
    for a, Pa in P.items():
        for b, Sb in P.items():
            c = sp.simplify((kr(Pa, Sb)*M).trace()/4)
            if c != 0: out[a + "(x)" + b.lower()] = c
    return out

print("="*70); print("T1  Operator-Form von E, B im Raum Chiralitaet (x) Spin (Weyl-Darstellung)"); print("="*70)
print("g0 =", pauli_dec(g[0]), "; g5 =", pauli_dec(g5), "(g5 = -Z (x) 1: L = Z=+1, R = Z=-1)")
for i in range(3):
    print(f"E_{i+1} = g0 s^(0{i+1}) =", pauli_dec(E[i]), f";  B_{i+1} =", pauli_dec(B[i]))
okE = all(sp.simplify(E[i] + kr(Y, sig[i])) == sp.zeros(4) for i in range(3))
okB = all(sp.simplify(B[i] - kr(X, sig[i])) == sp.zeros(4) for i in range(3))
print(f"=> E_i = -Y (x) sigma_i : {okE};  B_i = +X (x) sigma_i : {okB};  H = m g0 = m X (x) 1")
print("Kommutatoren mit H = m X(x)1: [H,B_i] = 0 (B diagonal in Energie), {H,E_i} = 0 (E verbindet positive und negative Energie)")
print("  ", all((g[0]*B[i]-B[i]*g[0]) == sp.zeros(4) for i in range(3)), all((g[0]*E[i]+E[i]*g[0]) == sp.zeros(4) for i in range(3)))
# Chiralitaetsprojektoren
PL = (sp.eye(4) - g5)/2; PR = (sp.eye(4) + g5)/2
# reine Chiralitaet verschwindet:
print("Reine Chiralitaet: P_L E_i P_L, P_R E_i P_R, P_L B_i P_L, P_R B_i P_R alle Null:",
      all(sp.simplify(P*M*P) == sp.zeros(4) for P in (PL, PR) for M in E+B))
print("Nur Blockdiagonal-fremd: P_L E_i P_R + P_R E_i P_L = E_i (E_i ist rein ausserdiagonal in {L,R}):", all(sp.simplify(PL*E[i]*PR + PR*E[i]*PL - E[i]) == sp.zeros(4) for i in range(3)))
# feste Spinrichtung n
th, ph = sp.symbols("theta phi", real=True)
n = [sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)]
sn = sum((n[i]*sig[i] for i in range(3)), sp.zeros(2))
print("\nFeste Spinrichtung n (Spin-Zustand |n,s>, sigma.n = s = +-1): <E_i> = -n_i s <Y>_chi, <B_i> = n_i s <X>_chi")
for s in (+1, -1):
    # Eigenvektor von sn zu s
    rr = np.random.default_rng(5); ok = True
    for _ in range(20):
        tv, pv = rr.uniform(0, np.pi), rr.uniform(0, 2*np.pi)
        nn = np.array([np.sin(tv)*np.cos(pv), np.sin(tv)*np.sin(pv), np.cos(tv)])
        snn = sum(nn[i]*np.array(sig[i].tolist(), complex) for i in range(3))
        w_, V_ = np.linalg.eigh(snn); vv = V_[:, 1 if s == 1 else 0]
        for i in range(3):
            ok &= abs((vv.conj()@np.array(sig[i].tolist(), complex)@vv).real - s*nn[i]) < 1e-12
    print(f"  s={s:+d}: <sigma_i> = s n_i fuer alle i: {ok}  => Form im Chiralitaetsraum: E ~ {-s:+d}*Y n, B ~ {s:+d}*X n: unabhaengig von n bis auf die Richtung n und das Vorzeichen s")
print("Gemischter Spinzustand mit Bloch-Vektor p (rho = (1 + p.sigma)/2): <E> = -p <Y>_chi, <B> = p <X>_chi  (immer parallel zu p, daher E x B = 0)")
print("Fuer p = 0 (unpolarisiert) verschwinden E und B im Mittel; Betrag |p| nur ein Faktor.  (n = z: E_3 = -Y(x)sz, B_3 = X(x)sz.)")

print(); print("="*70); print("T2  Zitterbewegung mit H = m g0 = m X"); print("="*70)
# Zustand im Chiralitaetsraum: a|+x> + b|-x>, Phasen e^{-i m t}, e^{+i m t};  Spin: Bloch-Vektor p
def chi_state(beta, phi0):
    a = np.cos(beta/2); b = np.sin(beta/2)*np.exp(1j*phi0); return a, b
Xn = np.array([[0,1],[1,0]], complex); Yn = np.array([[0,-1j],[1j,0]]); Zn = np.diag([1.,-1.]).astype(complex)
plus = np.array([1,1])/np.sqrt(2); minus = np.array([1,-1])/np.sqrt(2)
def expv(M, v): return (v.conj()@M@v).real
def evolve(beta, phi0, t, m):
    a, b = chi_state(beta, phi0)
    return a*np.exp(-1j*m*t)*plus + b*np.exp(1j*m*t)*minus
m = 1.0
print("Eigenzustand positiver Energie (beta=0): <X>=1, <Y>(t)=0 => E = 0, B = p, Winkel arg(E+iB) = pi/2 stationaer:")
for t in (0, 0.7, 2.1):
    v = evolve(0, 0, t, m); print(f"   t={t}: <X>={expv(Xn,v):+.6f} <Y>={expv(Yn,v):+.6f}")
print("Eigenzustand negativer Energie (beta=pi): <X>=-1, <Y>=0, E=0, B=-p: Winkel -pi/2 stationaer (Gegenzustand).")
print("Ueberlagerung: <X> = cos(beta) = |a|^2-|b|^2 (konstant), <Y>(t) = sin(beta) * cos(2 m t + chi0)-artig (Frequenz 2m); analytischer Test gegen Numerik:")
mx = 0; mxt = 0
for _ in range(200):
    beta = rng.uniform(0, np.pi); phi0 = rng.uniform(0, 2*np.pi); t = rng.uniform(0, 10)
    v = evolve(beta, phi0, t, m)
    # <Y> = 2 Re(a* b i e^{2imt}) mit <+|Y|-> = i
    a, b = chi_state(beta, phi0)
    Yan = 2*np.real(np.conj(a)*b*1j*np.exp(2j*m*t))
    mx = max(mx, abs(expv(Yn, v) - Yan)); mxt = max(mxt, abs(expv(Xn, v) - np.cos(beta)))
print(f"   max |<Y>_num - 2Re(a* b i e^(2imt))| = {mx:.2e};  max |<X> - cos(beta)| = {mxt:.2e}")
print("Formeln (E = -p<Y>, B = p<X>; Winkel delta = arg(E+iB) - pi/2 = -atan2.. ): tan(pi/2 - arg(E+iB)) = E/B = -<Y>/<X>")
print("  arg(E+iB) = atan2(cos beta, -sin beta cos(2mt+chi0)); Pendeln um pi/2 mit Amplitude beta zwischen pi/2 - beta und pi/2 + beta (Extremwerte bei cos = +-1), Frequenz 2m, Rueckkehr T = pi/m")
print("  u = |p|^2 (cos^2 beta + sin^2 beta cos^2(2mt+chi0)) (NICHT konstant), E.B = -|p|^2 cos(beta) sin(beta) cos(2mt+chi0), E^2-B^2 = |p|^2 (sin^2 beta cos^2(.) - cos^2 beta), E x B = 0 (immer parallel)")
print("  Ausnahme: beta = pi/2 (gleiche Mischung): B = 0, E = -p cos(2mt+chi0): Winkel springt zwischen 0 und pi (E wechselt Vorzeichen), u = |p|^2 cos^2(.) schwankt zwischen 0 und |p|^2")
print("  beta = 0 oder pi: nur eine Energie: nichts schwingt, u konstant = |p|^2.")
print("Numerische Tabelle (beta = 1.0, chi0 = 0.3, |p| = 1, m = 1), Periode pi/m = 3.141593:")
beta, chi0 = 1.0, 0.3
phi0 = chi0   # b-Phase: <Y> = 2Re(a* b i e^{2imt}); wir lesen die Phase numerisch ab
for t in np.linspace(0, np.pi, 9):
    v = evolve(beta, phi0, t, m); xx = expv(Xn, v); yy = expv(Yn, v)
    Ev, Bv = -yy, xx
    print(f"   t={t:.4f}: E={Ev:+.5f} B={Bv:+.5f} arg(E+iB)={np.arctan2(Bv,Ev):.5f} u={Ev**2+Bv**2:.5f} E.B={Ev*Bv:+.5f} E^2-B^2={Ev**2-Bv**2:+.5f}")
v0 = evolve(beta, phi0, 0, m); vT = evolve(beta, phi0, np.pi/m, m)
print(f"   Rueckkehr: |<psi(0)|psi(pi/m)>|^2 = {abs(v0.conj()@vT)**2:.6f} (Zustand selbst kehrt bis auf Phase zurueck); <Y>(pi/m) - <Y>(0) = {expv(Yn,vT)-expv(Yn,v0):.2e}")
# Spin-Vollcheck: 4x4 Dirac-Bilineare, Spin n beliebig, Dirac-Zustand = chi (x) spin
En = [np.array(e.evalf(), complex) for e in E]; Bn = [np.array(b.evalf(), complex) for b in B]
g0n = np.array(g[0].evalf(), complex)
dev = 0
for _ in range(100):
    beta = rng.uniform(0, np.pi); phi0 = rng.uniform(0, 2*np.pi); t = rng.uniform(0, 10)
    chi = evolve(beta, phi0, t, m)
    nv = rng.normal(size=3); nv /= np.linalg.norm(nv)
    sv = sum(nv[i]*np.array([[0,1],[1,0]]) if i==0 else nv[i]*(np.array([[0,-1j],[1j,0]]) if i==1 else np.diag([1.,-1.])) for i in range(3))
    w, V = np.linalg.eigh(sv); spin = V[:, 1]    # s=+1
    psi = np.kron(chi, spin)
    Ev = np.array([(psi.conj()@e@psi).real for e in En]); Bv = np.array([(psi.conj()@b@psi).real for b in Bn])
    dev = max(dev, np.linalg.norm(Ev - (-expv(Yn,chi))*nv), np.linalg.norm(Bv - expv(Xn,chi)*nv))
print(f"Kontrolle 4x4: <E>,<B> aus Dirac-Bilinearen = -<Y>n, <X>n fuer 100 Zufallszustaende/-richtungen: max Abweichung {dev:.2e}")
from qiskit.quantum_info import SparsePauliOp, Statevector, Operator
from qiskit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
dq = 0
for t in np.linspace(0, 2*np.pi, 13):
    qc = QuantumCircuit(1); qc.initialize(chi_state(1.0, 0.3)[0]*plus + chi_state(1.0,0.3)[1]*minus, 0)
    qc.append(PauliEvolutionGate(SparsePauliOp("X"), time=t), [0])   # exp(-i X t), m = 1
    sv = Statevector(qc).data
    dq = max(dq, abs(expv(Yn, sv) - expv(Yn, evolve(1.0, 0.3, t, 1.0))))
print(f"Qiskit (PauliEvolutionGate X, m=1) <Y>(t) gegen analytisch: max Abweichung {dq:.2e}")
mu_h = 6.582119569e-22
print("Zitterbewegung: Kreisfrequenz 2m: Elektron: 2m = 1.0219979 MeV -> T = pi/m =", f"{np.pi/0.51099895*mu_h:.4e} s (hbar=6.5821e-22 MeV s)")

print(); print("="*70); print("T3  Zwei Paare: H2 = m1 g0(x)1 + 1(x)m2 g0 + (kappa/r) sum_i (E_i(x)E_i + B_i(x)B_i)"); print("="*70)
# Reduktion: E_i(x)E_i + B_i(x)B_i = (Y(x)Y + X(x)X)_chi * sigma_i(x)sigma_i;  sum_i -> (XX+YY)_chi (sigma1.sigma2)_spin
chiXX_YY = np.kron(Xn, Xn) + np.kron(Yn, Yn)
W16 = sum(np.kron(En[i], En[i]) + np.kron(Bn[i], Bn[i]) for i in range(3))
# Umordnung (c1 s1 c2 s2) -> (c1 c2 s1 s2) in W16: Ordnung von kron(En,En) = (c1 s1 c2 s2). Vergleich mit direktem Aufbau in dieser Ordnung
def op(c1, s1, c2, s2): return np.kron(np.kron(c1, s1), np.kron(c2, s2))
sg = [Xn, Yn, Zn]; I = np.eye(2, dtype=complex)
Wdirect = sum(op(Xn, sg[i], Xn, sg[i]) + op(Yn, sg[i], Yn, sg[i]) for i in range(3))   # (-Y)(x)(-Y) = Y(x)Y
print("W aus 4x4-Bilinearen (16x16) = (XX+YY)_chi (sigma1.sigma2): max Abweichung", f"{np.max(np.abs(W16 - Wdirect)):.2e}")
print("=> W_op = (kappa/r) (X1X2 + Y1Y2)_chi * (sigma1.sigma2)_spin; sigma1.sigma2 = +1 (Triplett), -3 (Singulett); [W, S_tot] = 0, nur S=0/1 zaehlt, keine Richtung n.")
H0 = lambda m1, m2: m1*op(Xn, I, I, I) + m2*op(I, I, Xn, I)
def H2(m1, m2, x): return H0(m1, m2) + x*W16     # x = kappa/r
# Spin-Projektoren (Spin-Anteile Ordnung s1 s2)
sdots = sum(np.kron(sg[i], sg[i]) for i in range(3))     # sigma1.sigma2 auf (s1,s2)
w, V = np.linalg.eigh(sdots)
trip = V[:, w > 0]; sing = V[:, w < 0]
print(f"sigma1.sigma2 Eigenwerte: {np.round(w,6)} (Triplett x3: +1, Singulett: -3)")
# chiral block: Basis (c1 c2) in X-Eigenbasis; build 4x4 chi-Hamiltonian fuer Spin-Sektor s
def Hchi(m1, m2, x, s):
    return m1*np.kron(Xn, I) + m2*np.kron(I, Xn) + x*s*chiXX_YY
# Basis |++>,|+->,|-+>,|--> in x-Basis
Bx = np.stack([plus, minus], axis=1)
U = np.kron(Bx, Bx)
def Hchi_xb(m1, m2, x, s): return U.conj().T @ Hchi(m1, m2, x, s) @ U
np.set_printoptions(precision=5, suppress=True, linewidth=150)
x0 = 0.37; m1_, m2_ = 1.0, 2.5
print(f"Beispiel-Matrix in der X-Basis (|++>,|+->,|-+>,|-->), m1={m1_}, m2={m2_}, x={x0}, s=+1:\n{Hchi_xb(m1_, m2_, x0, 1).real}  (Imaginaerteil max {np.max(np.abs(Hchi_xb(m1_, m2_, x0, 1).imag)):.1e})")
print("  => Bloecke {|++>,|-->}: [[M+x s, x s],[x s, -M+x s]] mit M = m1+m2 ; {|+->,|-+>}: [[D - x s, -x s],[-x s, -D - x s]] mit D = m1-m2 (Vorzeichen der Aussendiagonalen siehe Matrix)")
print("  Wahl des Sektors: |++> = beide Teilchen im Zustand positiver Energie (H0 = +(m1+m2)); |--> hat H0 = -(m1+m2). Der Zustand |++> wird adiabatisch (x von 0 an hochgefahren, Ueberlapp-Verfolgung) in den exakten Eigenzustand mit Namen '++' ueberfuehrt.")
def follow(m1, m2, s, x_end, n=400, start=0):
    """adiabatisch folgen: x von 0 nach x_end, Eigenvektor mit max Ueberlapp; start = Index der X-Basis (0=|++>, 3=|-->)"""
    xs = np.linspace(0, x_end, n); vprev = np.zeros(4, complex); vprev[start] = 1; Es = []
    for x in xs:
        w, V = np.linalg.eigh(Hchi_xb(m1, m2, x, s)); k = np.argmax(np.abs(V.conj().T @ vprev)); vprev = V[:, k]; Es.append(w[k])
    return np.array(Es), xs
print("\nExakte Energie des '++'-Zweigs vs. geschlossene Form E++ = s x + sqrt(M^2 + (s x)^2) (numerisch, adiabatisch verfolgt):")
for (mm1, mm2) in ((1.0, 1.0), (1.0, 2.5), (1.0, 50.0)):
    for s in (1, -3):
        M = mm1 + mm2
        Es, xs = follow(mm1, mm2, s, 2.0*M)
        cf = s*xs + np.sqrt(M**2 + (s*xs)**2)
        print(f"  m1={mm1}, m2={mm2}, s={s:+d}: max |E_num - E_closed| = {np.max(np.abs(Es-cf)):.2e}")
print("Analog '--'-Zweig: E-- = s x - sqrt(M^2 + (s x)^2). Gemischter Sektor |+->,|-+>: E = -s x +- sqrt(D^2 + (s x)^2).")
for (mm1, mm2) in ((1.0, 2.5),):
    for s in (1, -3):
        M = mm1+mm2; Es, xs = follow(mm1, mm2, s, 2*M, start=3)
        cf = s*xs - np.sqrt(M**2+(s*xs)**2); print(f"  '--'-Zweig m1={mm1}, m2={mm2}, s={s:+d}: max |E_num - E_closed| = {np.max(np.abs(Es-cf)):.2e}")
print("\nStoerungsreihe: E++ = M + s x + s^2 x^2/(2M) - s^4 x^4/(8 M^3) + ...  (Reihe von sqrt). Numerischer Koeffizient (E - M - s x)/x^2 bei x -> 0:")
for (mm1, mm2) in ((1.0, 1.0), (1.0, 2.5), (1.0, 100.0), (1.0, 1e4)):
    for s in (1, -3):
        M = mm1+mm2; xs_ = 1e-3*M
        e = np.linalg.eigvalsh(Hchi_xb(mm1, mm2, xs_, s)); Ep = e[np.argmin(np.abs(e - (M + s*xs_)))]
        c2 = (Ep - M - s*xs_)/xs_**2
        print(f"  m1={mm1}, m2={mm2}, s={s:+d}: c2 = {c2:.8f}; s^2/(2M) = {s**2/(2*M):.8f}")
print("Qiskit-Kontrolle: 4 Qubits (c1,s1,c2,s2), SparsePauliOp, exakte Diagonalisierung, Zweig ++ ueber Ueberlapp mit |++>(x)Spin-Zustand (Triplett |uu>):")
def sp_op(lbls_coefs):
    return SparsePauliOp.from_list(lbls_coefs)
def Hq(m1, m2, x):
    # Qubit-Reihenfolge Label: links = hoechstes Qubit = c1 (kron-Ordnung c1 s1 c2 s2)
    terms = [("XIII", m1), ("IIXI", m2)]
    for i, P in enumerate("XYZ"):
        terms += [("X" + P + "X" + P, x), ("Y" + P + "Y" + P, x)]
    return SparsePauliOp.from_list(terms)
mxq = 0; 
for (mm1, mm2) in ((1.0, 1.0), (1.0, 2.5)):
    for xq in (0.05, 0.3, 1.0, 3.0):
        Hqm = Hq(mm1, mm2, xq).to_matrix()
        err = np.max(np.abs(Hqm - H2(mm1, mm2, xq)))
        mxq = max(mxq, err)
print(f"  Qiskit-Matrix vs. 16x16 aus Dirac-Bilinearen: max Abweichung {mxq:.2e}")
# Zweig '++' fuer Triplett |uu> und Singulett, per Ueberlapp mit dem Startzustand, adiabatisch in Qiskit-Matrix
def follow_q(m1, m2, vstart, x_end, n=300):
    vprev = vstart; E = []
    for x in np.linspace(0, x_end, n):
        w, V = np.linalg.eigh(Hq(m1, m2, x).to_matrix()); k = np.argmax(np.abs(V.conj().T@vprev)); vprev = V[:, k]; E.append(w[k])
    return np.array(E)
up = np.array([1, 0], complex); dn = np.array([0, 1], complex)
def full_start(spinvec): return np.kron(np.kron(plus, spinvec[:2] if False else np.zeros(0)), np.zeros(0)) if False else None
# Startzustand: c1=c2=|+x>, Spin-Zustand v (4-dim, Ordnung s1 s2) -> Ordnung (c1 s1 c2 s2)
def build(chi1, chi2, spin4):
    T = np.einsum("a,c,bd->abcd", chi1, chi2, spin4.reshape(2,2))   # a=c1,b=s1,c=c2,d=s2 -> Indizes (c1,c2,s1,s2) aus (a,c,b,d)
    return T.reshape(2,2,2,2).reshape(16)   # (a,b,c,d) Ordnung c1 s1 c2 s2
def build2(chi1, chi2, spin4):
    s = spin4.reshape(2,2)    # (s1,s2)
    T = np.einsum("a,c,bd->abcd", chi1, chi2, s)
    return T.reshape(16)
uu = np.kron(up, up); singlet = (np.kron(up, dn) - np.kron(dn, up))/np.sqrt(2)
for (mm1, mm2) in ((1.0, 1.0), (1.0, 2.5)):
    M = mm1+mm2
    for nm, sv, s in (("Triplett |uu>", uu, 1), ("Singulett", singlet, -3)):
        st = build2(plus, plus, sv)
        Eq = follow_q(mm1, mm2, st, 1.0*M)
        xs = np.linspace(0, 1.0*M, 300); cf = s*xs + np.sqrt(M**2 + (s*xs)**2)
        print(f"  Qiskit m1={mm1}, m2={mm2}, {nm}: max |E_qiskit - (s x + sqrt(M^2+(s x)^2))| = {np.max(np.abs(Eq-cf)):.2e}")

print("\nSpinmittel/Spinzustaende, erste Ordnung <W>/(kappa/r) im Zustand |++>(x)Spin:  <XX+YY>_{++} = 1, <sigma1.sigma2>:")
rho_avg = (3*1 + 1*(-3))/4
print(f"  Triplett: +1 (alle m, jede Quantisierungsachse); Singulett: -3; unpolarisiert (Mittel ueber 4 Spinzustaende): {rho_avg:+.1f}; Produktzustand parallel (n,n): +1; antiparallel (n,-n): -1 (= 1/2*(Triplett,m=0 +  Singulett): (1-3)/2); orthogonale Richtungen: 0")
print("  Zweite Ordnung <(sigma1.sigma2)^2> = 1 (Triplett), 9 (Singulett), Mittel (3*1+9)/4 = 3; Produkt n,-n: 5.")
print("Brown-Ravenhall-Projektion auf Zwei-Teilchen-Sektor positiver Energie (|++>): Effektiv-W = <++|W|++> = s kappa/r exakt, kein Term zweiter Ordnung; der Term zweiter Ordnung ist der Beitrag der Kopplung an |--> (Paar-/Z-Graph, Abstand 2M).")

print(); print("="*70); print("T4  Form der Bindung zweiter Ordnung"); print("="*70)
Ms, ss, xs_ = sp.symbols("M s x", positive=True)
ser = sp.series(ss*xs_ + sp.sqrt(Ms**2 + (ss*xs_)**2), xs_, 0, 5).removeO()
print("Reihe E++ =", sp.simplify(ser))
print("Reihe E-- =", sp.simplify(sp.series(ss*xs_ - sp.sqrt(Ms**2 + (ss*xs_)**2), xs_, 0, 5).removeO()))
print("Mit x = kappa/r, kappa = alpha (hbar c): Delta E2(++) = + s^2 alpha^2 (hbar c)^2 / (2 (m1+m2) r^2)  (ABSTOSSEND, c = +1/2 s^2),  Delta E2(--) = - s^2 alpha^2 (hbar c)^2/(2(m1+m2) r^2) (anziehend, = H442-Form mit Gamma = m).")
print("Massenabhaengigkeit f(m1,m2) = m1+m2 (nur Summe); Grenzfall m2 -> oo: Delta E2 ~ 1/(m1+m2) -> 0 (keine Bindung, auch kein KG-Term -V^2/(2 m1)); Gleiche Masse: s^2 alpha^2/(4 m r^2).")
print("Vergleich -V^2/(2 m1) (Klein-Gordon, V = -+alpha/r): Verhaeltnis ours/KG = (m1/(m1+m2)) * s^2 mit umgekehrtem Vorzeichen fuer ++ (|++> abgestossen, KG anziehend). Verhaeltnis zu H442 (-J^2/(2(G1+G2)), G=m): +s^2 fuer '++', -> Betrag gleich, wenn s^2=1 (Triplett); H442 betrifft den unteren Zweig.")
print("Tiefster Zweig des vollen H2 (nicht positive Energie) ist '--': E = -M + s x - s^2 x^2/(2M): zweite Ordnung anziehend, Betrag gleich dem von '++' (Spiegelung H0 -> -H0 mit festem W).")
print("Mischsektor (Teilchen 1 positiv, Teilchen 2 negativ, |+->,|-+>): E = -s x +- sqrt(D^2 + (s x)^2), D = m1-m2; zweite Ordnung +- s^2x^2/(2|D|) (m1 != m2), divergiert bei m1 = m2 (entartet: erste Ordnung +-s x, Aufspaltung).")
hbarc = 197.3269804; alpha = 1/137.035999
mass = {"e": 0.51099895, "mu": 105.6583755, "tau": 1776.86}
print(f"\nhbar c = {hbarc} MeV fm, alpha = 1/137.035999 = {alpha:.9e}")
print("Kennlaengen (gleiche Massen m1=m2=m, M=2m, Triplett s=1): r_J = alpha hbar c/(2m) (J = M, Stoerungsreihe bricht zusammen), r_* = alpha hbar c/(4m) (zweite Ordnung = erste Ordnung); sowie Kopplung bei dem x = kappa/r = M => nur diese Skala, keine weitere Setzung:")
for k, v in mass.items():
    print(f"  {k}{k}: r_J = alpha hbar c/(2 m_{k}) = {alpha*hbarc/(2*v):.6e} fm;  r_* = {alpha*hbarc/(4*v):.6e} fm;  Koeffizient alpha^2 hbar^2c^2/(4 m) = {alpha**2*hbarc**2/(4*v):.4e} MeV fm^2 (Stoerungsreihe gilt nur fuer r >> r_J)")
for (a, b) in (("e","mu"), ("e","tau"), ("mu","tau")):
    M = mass[a]+mass[b]
    print(f"  {a}{b}: M = {M:.6f} MeV, r_J = {alpha*hbarc/M:.6e} fm, Koeffizient s^2 alpha^2 hbar^2c^2/(2M) = {alpha**2*hbarc**2/(2*M):.6e} MeV fm^2 (Triplett)")
print("  alpha^2 hbar^2 c^2 / (2M) fuer Gleichmasse: e: ", f"{alpha**2*hbarc**2/(4*mass['e']):.6e} MeV fm^2")
print("Vergleich ell = alpha/(2 Gamma) aus H441/H442 (Gamma = m, 1 Teilchen): ell_e = ", f"{alpha*hbarc/(2*mass['e']):.6e} fm = r_J(ee)*{mass['e']*2/(mass['e']*2):.0f} (r_J(ee) = alpha hbar c/(2m) = ell(Gamma=m)) -> gleiche Skala.")
print("Normierungsvorbehalt: kappa = alpha folgt H441 (Normierung W = 2(E1.E2 + B1.B2), Bilinear |psi|=1); in der Normierung ohne den Faktor 2 ist kappa = alpha/2, Koeffizient dann 1/4 davon. Der Faktor ist KEINE Folge von T1-T3 und bleibt eine Konvention der Quellennormierung.")
sys.stdout = sys.__stdout__
_fh.close()
