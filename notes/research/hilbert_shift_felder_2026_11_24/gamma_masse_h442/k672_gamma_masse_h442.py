#!/usr/bin/env python3
"""k672 (H442): Legt eine Masse die Sprungamplitude Gamma fest?  T1-T5 wie in Vorab_H442.md.
Ausgabe: k672_out.txt neben diesem Skript (relativ aufgeloest)."""
import os, sys, itertools
import numpy as np, sympy as sp
from scipy.optimize import least_squares
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
class Tee:
    def __init__(s, f): s.f, s.o = f, sys.stdout
    def write(s, x): s.o.write(x); s.f.write(x)
    def flush(s): s.o.flush(); s.f.flush()
_fh = open(os.path.join(HERE, "k672_out.txt"), "w", encoding="utf-8")
sys.stdout = Tee(_fh)
rng = np.random.default_rng(672)

# ---------- Darstellungen ----------
s0 = sp.eye(2); sx = sp.Matrix([[0,1],[1,0]]); sy = sp.Matrix([[0,-sp.I],[sp.I,0]]); sz = sp.Matrix([[1,0],[0,-1]])
sig = [sx, sy, sz]
def blk(a,b,c,d): return sp.Matrix(sp.BlockMatrix([[a,b],[c,d]]))
Z2 = sp.zeros(2)
def rep(name):
    if name == "Dirac":
        g0 = blk(s0,Z2,Z2,-s0)
    else:
        g0 = blk(Z2,s0,s0,Z2)
    gs = [g0] + [blk(Z2,s,-s,Z2) for s in sig]
    g5 = sp.I*gs[0]*gs[1]*gs[2]*gs[3]
    return gs, g5
def sigmunu(gs, m, n): return sp.I/2*(gs[m]*gs[n]-gs[n]*gs[m])

def forms(gs):
    """Hermitesche Formen A_a (a=0..5: E1..3, B1..3) mit Bilinear_a = psi^dag A_a psi"""
    g0 = gs[0]
    E = [g0*sigmunu(gs,0,i) for i in (1,2,3)]
    B = [g0*sp.Rational(1,2)*sum((sp.LeviCivita(i,j,k)*sigmunu(gs,j,k) for j in (1,2,3) for k in (1,2,3)), sp.zeros(4)) for i in (1,2,3)]
    return E + B

print("="*70); print("T1  chirale Drehung = Dualitaetsdrehung der Bilineare?"); print("="*70)
th = sp.symbols("theta", real=True)
xs = sp.symbols("x0:4", real=True); ys = sp.symbols("y0:4", real=True)
psi = sp.Matrix([xs[k]+sp.I*ys[k] for k in range(4)])
for name in ("Dirac", "chiral"):
    gs, g5 = rep(name)
    assert sp.simplify(g5*g5 - sp.eye(4)) == sp.zeros(4)
    A = forms(gs)
    for a in A: assert a == a.H
    U = sp.cos(th)*sp.eye(4) + sp.I*sp.sin(th)*g5
    psi2 = U*psi
    bil = lambda p: [sp.expand((p.H*a*p)[0]) for a in A]
    b0 = bil(psi); b1 = bil(psi2)
    Ev, Bv = b0[:3], b0[3:]; E1, B1 = b1[:3], b1[3:]
    res = {}
    for sgn in (+1, -1):
        # E'+iB' = exp(-sgn*2 i th)(E+iB)  <=>  E' = cos2t E + sgn sin2t B,  B' = cos2t B - sgn sin2t E
        r = [sp.simplify(sp.expand_trig(E1[i] - (sp.cos(2*th)*Ev[i] + sgn*sp.sin(2*th)*Bv[i]))) for i in range(3)] + \
            [sp.simplify(sp.expand_trig(B1[i] - (sp.cos(2*th)*Bv[i] - sgn*sp.sin(2*th)*Ev[i]))) for i in range(3)]
        res[sgn] = all(x == 0 for x in r)
    print(f"[{name}] gamma5^2=1 ok; E'+iB' = exp(-2i*theta)(E+iB) exakt: {res[+1]};  exp(+2i*theta): {res[-1]}")
    print(f"[{name}] E_i (Beispiel i=1) = {sp.factor(Ev[0])}")
    # Zusatz: Invarianten
    print(f"[{name}] Konvention: E'+iB' = exp(+2i*theta)(E+iB), d.h. E' = cos2t E - sin2t B, B' = cos2t B + sin2t E (Drehung um +2theta in der (E,B)-Ebene)")
    inv1 = sp.simplify(sum(x**2 for x in E1)+sum(x**2 for x in B1) - sum(x**2 for x in Ev) - sum(x**2 for x in Bv))==0
    c0 = sum((Ev[i]+sp.I*Bv[i])**2 for i in range(3)); c1 = sum((E1[i]+sp.I*B1[i])**2 for i in range(3))
    inv2 = sp.simplify(sp.expand(c1 - sp.exp(4*sp.I*th)*c0).rewrite(sp.exp)) == 0
    print(f"[{name}] |E|^2+|B|^2 invariant: {inv1};  (E+iB).(E+iB) = E^2-B^2+2iE.B -> exp(4i*theta)*(...) : {inv2} (E.B und E^2-B^2 einzeln nicht invariant, erwartet)")

print(); print("="*70); print("T2  Spinor-Bild von J_B: O mit Bilinear(O psi) = J_B(Bilinear(psi))"); print("="*70)
gs_s, g5_s = rep("Dirac")
G = [np.array(g.evalf(), dtype=complex) for g in gs_s]; G5 = np.array(g5_s.evalf(), dtype=complex)
Af = [np.array(a.evalf(), dtype=complex) for a in forms(gs_s)]
Gm0 = G[0]
# 16 Basismatrizen
basis = {"1": np.eye(4, dtype=complex)}
for m in range(4): basis[f"g{m}"] = G[m]
basis["g5"] = G5
for m in range(4): basis[f"g{m}g5"] = G[m]@G5
for m in range(4):
    for n in range(m+1, 4): basis[f"s{m}{n}"] = G[m]@G[n]
assert len(basis) == 16
# Sanity: Basis vollstaendig (linear unabhaengig)
assert np.linalg.matrix_rank(np.array([b.flatten() for b in basis.values()])) == 16

def targets():
    out = {}
    for s1 in (+1, -1):
        for s2 in (+1, -1):
            R = np.zeros((6,6))
            for i in range(3):
                R[i, 3+i] = s1     # E' = s1 B
                R[3+i, i] = s2     # B' = s2 E
            out[(s1, s2)] = R
    return out
TG = targets()
tname = {(1,1):"E'=+B,B'=+E (J_B)", (1,-1):"E'=+B,B'=-E (J_B o P, Drehung +90)", (-1,1):"E'=-B,B'=+E (P o J_B, Drehung -90)", (-1,-1):"E'=-B,B'=-E (J_B o ChargeSign)"}
def Tform(R, a): return sum(R[a,b]*Af[b] for b in range(6))
def resid(M, R, anti):
    r = 0.0
    for a in range(6):
        K = M.conj().T @ Af[a] @ M
        if anti: K = K.T
        r += np.linalg.norm(K - Tform(R, a))**2
    return np.sqrt(r)
def classify(M, anti):
    """induzierte Wirkung auf (E,B): Kleinste-Quadrate-R, Restfehler"""
    Ks = []
    for a in range(6):
        K = M.conj().T @ Af[a] @ M
        Ks.append(K.T if anti else K)
    Rm = np.zeros((6,6)); err = 0.0
    for a in range(6):
        # Af[b] orthogonal bzgl. tr: tr(Af_a Af_b) = 4 delta
        coef = np.array([np.trace(Af[b].conj().T @ Ks[a]).real/4 for b in range(6)])
        Rm[a] = coef
        err += np.linalg.norm(Ks[a] - sum(coef[b]*Af[b] for b in range(6)))**2
    return Rm, np.sqrt(err)
for a in range(6):
    for b in range(6):
        assert abs(np.trace(Af[a]@Af[b]) - 4*(a==b)) < 1e-12

# (a) diskrete Suche: Basis x exp(i t g5), t = k pi/8, linear und antilinear
print("(a) diskret: M = Gamma_A * exp(i t gamma5), t = k*pi/8 (k=0..7), 16 Basismatrizen; Phase ist irrelevant (|Phase|^2 = 1)")
found = {}
n_exact = 0
for anti in (False, True):
    for nm, Bm in basis.items():
        for k in range(8):
            t = k*np.pi/8
            M = Bm @ (np.cos(t)*np.eye(4) + 1j*np.sin(t)*G5)
            Rm, err = classify(M, anti)
            if err < 1e-9:
                n_exact += 1
                # ist Rm gleich einem Zielwert?
                for key, R in TG.items():
                    if np.linalg.norm(Rm - R) < 1e-9:
                        found.setdefault((anti, key), []).append((nm, k))
print(f"    Kandidaten mit Bilinear(M psi) im Raum span(E,B) exakt: {n_exact}")
for anti in (False, True):
    for key in TG:
        lst = found.get((anti, key), [])
        print(f"    {'antilinear' if anti else 'linear   '} Ziel {tname[key]:45s}: Treffer {len(lst)}" + (f"  z.B. {lst[:4]}" if lst else ""))
# (b) kontinuierliche Suche: beliebiges M (32 reelle Parameter), viele Zufallsstarts
def unpack(p): return (p[:16] + 1j*p[16:]).reshape(4,4)
def fun(p, R, anti):
    M = unpack(p); out = []
    for a in range(6):
        K = M.conj().T @ Af[a] @ M
        if anti: K = K.T
        D = K - Tform(R, a)
        out += list(D.real.flatten()) + list(D.imag.flatten())
    return np.array(out)
print("\n(b) kontinuierlich: min ||M^dag A_a M - (R A)_a|| ueber alle M in C^(4x4), 300 Zufallsstarts je Fall (Referenzfaelle: Drehung exp(i pi/4 g5), P=g0 mit E->-E,B->B)")
def search(R, anti, n=300):
    best = np.inf; bestM = None
    for _ in range(n):
        p0 = rng.normal(size=32)
        sol = least_squares(fun, p0, args=(R, anti), xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=400)
        v = np.sqrt(2*sol.cost)
        if v < best: best, bestM = v, unpack(sol.x)
    return best, bestM
# Referenzen
Rrot = np.zeros((6,6))  # Drehung 90 grad (E'=-B? ) -- aus classify von exp(i pi/4 g5)
Mrot = np.cos(np.pi/4)*np.eye(4)+1j*np.sin(np.pi/4)*G5
Rrot, e = classify(Mrot, False)
Rpar, e2 = classify(G[0], False)
print(f"    Referenz exp(i pi/4 g5): induzierte Wirkung E->{Rrot[0,0]:+.0f}E{Rrot[0,3]:+.0f}B? (Restfehler {e:.1e}); E'={np.round(Rrot[0],3)}, B'={np.round(Rrot[3],3)}")
print(f"    Referenz Parität g0: E'={np.round(Rpar[0],3)}, B'={np.round(Rpar[3],3)} (Restfehler {e2:.1e})")
for anti in (False, True):
    b, _ = search(Rrot, anti, 40)
    print(f"    Kontrolle: Ziel = Drehung exp(i pi/4 g5) {'antilinear' if anti else 'linear   '}: min Residuum {b:.3e}")
for anti in (False, True):
    for key, R in TG.items():
        b, M = search(R, anti)
        print(f"    {'antilinear' if anti else 'linear   '} Ziel {tname[key]:45s}: min Residuum {b:.3e}")

print("\n(c) Strukturargument: det der Wirkung auf (E,B) in R^6")
for key, R in TG.items():
    print(f"    {tname[key]:45s}: det_6 = {np.linalg.det(R):+.0f};  det auf Ebene (E_i,B_i) je i = {np.linalg.det(np.array([[0,key[0]],[key[1],0]])):+.0f}")

print(); print("="*70); print("T3  Ruhe-Hamiltonian H = m g0: Zwei-Zustands-Block"); print("="*70)
def rand_spinor():
    v = rng.normal(size=4) + 1j*rng.normal(size=4); return v/np.linalg.norm(v)
def two_level(H, psi, Opsi):
    Q, _ = np.linalg.qr(np.stack([psi, Opsi], axis=1))
    return Q.conj().T @ H @ Q, np.linalg.svd(np.stack([psi,Opsi],axis=1), compute_uv=False)
m = 1.0
H = m*G[0]
MJ = G[0] @ Mrot
print("Eigenschaft O^2 fuer O = g0 exp(i pi/4 g5): ||O^2 - 1|| =", np.linalg.norm(MJ@MJ - np.eye(4)), "; g0*O = exp(i pi/4 g5), O*g0 = exp(-i pi/4 g5) -> [H,O] =", np.linalg.norm(G[0]@MJ-MJ@G[0]))
class Anti:
    def __init__(s, M): s.M = M
    def __matmul__(s, v): return s.M @ v.conj()
nm_a, k_a = found[(True,(1,1))][0]
MA = basis[nm_a] @ (np.cos(k_a*np.pi/8)*np.eye(4)+1j*np.sin(k_a*np.pi/8)*G5)
print(f"antilineare J_B-Loesung fuer T3: psi -> {nm_a} exp(i {k_a}pi/8 g5) psi*")
for label, O in (("O = g0 (Paritaet, Basis {psi, g0 psi})", G[0]), ("O = g0 exp(i pi/4 g5) (LINEARE J_B-Loesung aus T2)", MJ), ("O = antilineare J_B-Loesung", Anti(MA)), ("O = exp(i pi/4 g5) (Drehung +90 grad)", Mrot), ("O = g5", G5)):
    offs=[]; diags=[]; gaps=[]
    for _ in range(2000):
        ps = rand_spinor(); h, sv = two_level(H, ps, O@ps)
        ev = np.linalg.eigvalsh(h)
        offs.append(abs(h[0,1])); diags.append(abs(h[0,0])); gaps.append(ev[1]-ev[0])
    offs=np.array(offs); diags=np.array(diags); gaps=np.array(gaps)
    print(f"{label}: |H01|/m in [{offs.min():.4f},{offs.max():.4f}], |H00|/m in [{diags.min():.4f},{diags.max():.4f}], Luecke/(2m) in [{gaps.min()/2:.6f},{gaps.max()/2:.6f}]")
print("  (H00 = <psi|H|psi> = m psibar psi; reine X-Form -Gamma X nur wenn H00 = 0, d.h. psibar psi = 0)")
# Chiralitaetsbasis: exakt
chi_dev = 0.0
for _ in range(200):
    ps = rand_spinor()
    PL = (np.eye(4)-G5)/2 @ ps; PR = (np.eye(4)+G5)/2 @ ps
    for chi in (PL, PR):
        n = np.linalg.norm(chi); chi = chi/n
        h = np.array([[chi.conj()@H@chi, chi.conj()@H@(G[0]@chi)],[(G[0]@chi).conj()@H@chi, (G[0]@chi).conj()@H@(G[0]@chi)]])
        chi_dev = max(chi_dev, np.linalg.norm(h - m*np.array([[0,1],[1,0]])))
print(f"Chiralitaetsbasis {{chi, g0 chi}} (chi = P_L psi bzw. P_R psi): max |H - m X| ueber 400 Zufallsspinoren = {chi_dev:.2e} (g0 chi hat die andere Chiralitaet)")
print("  => exakt H = m X, Gamma = m (c = 1, Vorzeichen per Basiswahl), Luecke 2m. Aber der Partner g0 chi ist die Paritaets-/Chiralitaetsspiegelung, kein J_B-Bild (T2).")
# Qiskit
from qiskit.quantum_info import SparsePauliOp, Statevector
from qiskit.circuit.library import PauliEvolutionGate
from qiskit import QuantumCircuit
hbar_MeVs = 6.582119569e-22
for mname, mval in (("m = 1 (Einheiten)", 1.0), ("Elektron 0.51099895 MeV", 0.51099895)):
    Hq = SparsePauliOp.from_list([("X", mval)])
    dev = 0.0
    for t in np.linspace(0, 2*np.pi/mval, 25):
        qc = QuantumCircuit(1); qc.append(PauliEvolutionGate(Hq, time=t), [0])
        p1 = abs(Statevector(qc)[1])**2
        dev = max(dev, abs(p1 - np.sin(mval*t)**2))
    # gleiche Gate-Konvention exp(-iHt): P_flip(t) = sin^2(m t)
    print(f"Qiskit H = m X, {mname}: max|P_flip(t) - sin^2(m t)| = {dev:.2e}; Rabi-Kreisfrequenz Omega = 2m = {2*mval:.8f} (E-Einheiten), halber Flip bei t = pi/(2m) = {np.pi/(2*mval):.6f} /MeV"
          + (f" = {np.pi/(2*mval)*hbar_MeVs:.4e} s" if mval!=1.0 else ""))

print(); print("="*70); print("T4  Zwei Paare: H = -G1 X1 - G2 X2 + J Z1 Z2"); print("="*70)
G1, G2, J = sp.symbols("Gamma1 Gamma2 J", positive=True)
X = sp.Matrix([[0,1],[1,0]]); Z = sp.Matrix([[1,0],[0,-1]]); I2 = sp.eye(2)
kron = lambda a,b: sp.kronecker_product(a,b)
Hs = -G1*kron(X,I2) - G2*kron(I2,X) + J*kron(Z,Z)
ev = sp.simplify(Hs.eigenvals().keys().__iter__().__next__()) if False else None
cp = sp.factor(Hs.charpoly().as_expr())
print("charpoly:", cp)
evs = [sp.simplify(e) for e in Hs.eigenvals()]
print("Eigenwerte:", evs)
E0 = -sp.sqrt(J**2 + (G1+G2)**2)
# Pruefe gegen charpoly
lam = sp.symbols("lambda")
chk = sp.simplify(sp.expand(sp.Poly(cp, sp.Symbol('lambda')).as_expr().subs(sp.Symbol('lambda'), E0)) ) if False else None
print("Grundenergie E0 = -sqrt(J^2+(G1+G2)^2); Nullstelle des charpoly:", sp.simplify(cp.subs(list(cp.free_symbols - {G1,G2,J})[0], E0)))
ser = sp.series(E0, J, 0, 5).removeO()
print("Reihe in J:", sp.simplify(ser))
print("2. Ordnung:", sp.simplify(ser.coeff(J,2)), "* J^2   (erwartet -1/(2(G1+G2)))")
print("4. Ordnung:", sp.simplify(ser.coeff(J,4)), "* J^4")
print("Grenzfall G2->0 (Quelle springt nicht, Z2 erhalten): E0 =", sp.simplify(E0.subs(G2,0)), " = -G1 - J^2/(2 G1) + ...;  Koeff J^2:", sp.simplify(sp.series(E0.subs(G2,0), J, 0, 3).removeO().coeff(J,2)))
print("Grenzfall G2->oo: E0 + G1 + G2 =", sp.limit(E0 + G1 + G2, G2, sp.oo), " ; Koeff J^2 -> ", sp.limit(ser.coeff(J,2), G2, sp.oo))
print("Gleiche Gamma (G1=G2=G): J^2-Koeff =", sp.simplify(ser.coeff(J,2).subs(G2,G1)), " (-J^2/(4G), H440)")
# numerischer Gegencheck gegen exakte Diagonalisierung
def Hnum(g1,g2,j):
    x=np.array([[0,1],[1,0.]]); z=np.diag([1.,-1.]); i=np.eye(2)
    return -g1*np.kron(x,i)-g2*np.kron(i,x)+j*np.kron(z,z)
mx = 0
for _ in range(200):
    g1,g2,j = rng.uniform(0.2,3,3)
    mx = max(mx, abs(np.linalg.eigvalsh(Hnum(g1,g2,j))[0] + np.sqrt(j**2+(g1+g2)**2)))
print(f"numerisch: max |E0_exakt - (-sqrt(J^2+(G1+G2)^2))| ueber 200 Zufallswerte = {mx:.2e}")
# Vergleich KG-Term -V^2/(2 m1), V = -alpha/r  -> -alpha^2/(2 m1 r^2); unser Term J=alpha/r: -alpha^2/(2 (G1+G2) r^2)
print("\nVergleich mit -V^2/(2 m1), V = -alpha/r (Koeffizient von alpha^2/r^2):")
print("   unser Term: -1/(2(G1+G2)); KG: -1/(2 m1).  Verhaeltnis ours/KG = m1/(G1+G2) mit G1=m1 -> m1/(m1+G2).")
for lab, g2 in (("G2 = G1 (gleiche Masse, H440: -J^2/(4G))", 1.0), ("G2 = 0.001 G1 (Quelle springt kaum)", 1e-3), ("G2 = 1000 G1 (schwere Quelle mit G2=m2)", 1e3), ("G2 = 1e6 G1", 1e6)):
    print(f"   {lab:50s}: Verhaeltnis = {1/(1+g2):.6g}")
print("   => Gamma2 = m2 -> oo (statische Quelle) gibt Verhaeltnis -> 0; das KG-Verhalten (Verhaeltnis 1) entsteht nur fuer Gamma2 -> 0.")

print(); print("="*70); print("T5  Zahlen (nur Zahlen, kein Treffer gesucht)"); print("="*70)
hbarc = 197.3269804  # MeV fm
alpha = 1/137.035999
masses = {"e": 0.51099895, "mu": 105.6583755, "tau": 1776.86}
ell = {k: alpha/(2*v)*hbarc for k, v in masses.items()}
re = alpha/masses["e"]*hbarc
lam_E = 2.24e-3*1e-6   # meV -> MeV
Llen = hbarc/lam_E     # fm
print(f"hbar c = {hbarc} MeV fm, alpha = 1/137.035999 = {alpha:.9e}")
for k in masses: print(f"ell_{k} = alpha/(2 m_{k}) = {ell[k]:.6e} fm   (alpha/m_{k} = {2*ell[k]:.6e} fm)")
print(f"r_e = alpha/m_e = {re:.6e} fm; ell_e/r_e = {ell['e']/re:.4f}")
print(f"Lambda-Laenge hbar c / (2.24 meV) = {Llen:.6e} fm = {Llen*1e-9:.6e} um... (1 fm=1e-15 m): {Llen*1e-15*1e6:.4f} um")
for k in masses: print(f"ell_{k}/L_Lambda = {ell[k]/Llen:.6e};  L_Lambda/ell_{k} = {Llen/ell[k]:.6e}")
print(f"ell_mu/ell_e = {ell['mu']/ell['e']:.6f} (= m_e/m_mu = {masses['e']/masses['mu']:.6f}); ell_tau/ell_e = {ell['tau']/ell['e']:.6e}; ell_tau/ell_mu = {ell['tau']/ell['mu']:.6e}")
print(f"log10(L_Lambda/ell_e) = {np.log10(Llen/ell['e']):.4f}; log10(L_Lambda/ell_mu) = {np.log10(Llen/ell['mu']):.4f}; log10(L_Lambda/ell_tau) = {np.log10(Llen/ell['tau']):.4f}")
print("Hinweis: keine Treffersuche; die Laengen liegen ca. 10 Groessenordnungen auseinander.")
sys.stdout = sys.__stdout__
_fh.close()
