#!/usr/bin/env python3
"""k675 (H445): Ladung und Dipol getrennt.  T1-T4 wie in Vorab_H445.md (Kriterien dort, hier nicht geaendert).
Konventionen wie k673/k674: Weyl-Basis, Raum (Chiralitaet) (x) (Spin), g0 = X(x)1, g^i = iY(x)s_i, g5 = -Z(x)1, E_i = -Y(x)s_i, B_i = X(x)s_i
(Bilinear psi^dag M psi), H = m X(x)1, Zwei-Paar-Raum Ordnung (c1 s1 c2 s2).  Einheiten Heaviside-Lorentz, hbar = c = 1.
Ausgabe: k675_out.txt neben diesem Skript (Aufruf: python3 k675_ladung_dipol_h445.py)."""
import os, sys, math
import numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
class Tee:
    def __init__(s, f): s.f, s.o = f, sys.stdout
    def write(s, x): s.o.write(x); s.f.write(x)
    def flush(s): s.o.flush(); s.f.flush()
_fh = open(os.path.join(HERE, "k675_out.txt"), "w", encoding="utf-8"); sys.stdout = Tee(_fh)
np.set_printoptions(precision=6, suppress=True, linewidth=170)
from qiskit.quantum_info import SparsePauliOp, Statevector, Operator

ALPHA = 1/137.035999; HBARC = 197.3269804
MASS = {"e": 0.51099895, "mu": 105.6583755, "tau": 1776.86}

# ---------------- numpy-Grundmatrizen ----------------
I2 = np.eye(2, dtype=complex); X = np.array([[0,1],[1,0]], complex); Y = np.array([[0,-1j],[1j,0]]); Z = np.diag([1.,-1.]).astype(complex)
sg = [X, Y, Z]; kr = np.kron
g0 = kr(X, I2); gi = [kr(1j*Y, s) for s in sg]; gam = [g0] + gi
def smn(m, n): return 0.5j*(gam[m]@gam[n] - gam[n]@gam[m])
jk = [(2,3),(3,1),(1,2)]
E = [g0@smn(0, i) for i in (1,2,3)]; B = [g0@smn(*jk[i]) for i in range(3)]
assert all(np.allclose(E[i], -kr(Y, sg[i])) and np.allclose(B[i], kr(X, sg[i])) for i in range(3))
plus = np.array([1,1])/np.sqrt(2); minus = np.array([1,-1])/np.sqrt(2)
up = np.array([1,0], complex); dn = np.array([0,1], complex)
def op(c1, s1, c2, s2): return kr(kr(c1, s1), kr(c2, s2))
def H0(m1, m2): return m1*op(X, I2, I2, I2) + m2*op(I2, I2, X, I2)
def build(c1, c2, spin4): return np.einsum("a,c,bd->abcd", c1, c2, spin4.reshape(2,2)).reshape(16)
sing = (kr(up, dn) - kr(dn, up))/np.sqrt(2)
t0 = (kr(up, dn) + kr(dn, up))/np.sqrt(2)
SPIN = {"Singulett": sing, "T(+1)=uu": kr(up, up), "T(0)": t0, "T(-1)=dd": kr(dn, dn)}
Pc = {"+": np.outer(plus, plus), "-": np.outer(minus, minus)}
def Pxx(a, b): return kr(kr(Pc[a], I2), kr(Pc[b], I2))
def Tmat(n): return np.eye(3) - 3*np.outer(n, n)
def Smat(n):  # sigma1 . T . sigma2 auf Spinraum (s1 s2)
    T = Tmat(n); return sum(T[a, b]*kr(sg[a], sg[b]) for a in range(3) for b in range(3))

# =====================================================================
print("="*72); print("T1  Gordon-Zerlegung (symbolisch, sympy): Superposition zweier ebener Wellen positiver Energie"); print("="*72)
# sympy-Matrizen
sX = sp.Matrix([[0,1],[1,0]]); sY = sp.Matrix([[0,-sp.I],[sp.I,0]]); sZ = sp.Matrix([[1,0],[0,-1]]); s2 = sp.eye(2); skr = sp.kronecker_product
sgs = [sX, sY, sZ]
G0 = skr(sX, s2); Gi = [skr(sp.I*sY, s) for s in sgs]; G = [G0] + Gi
SIG = [[sp.I/2*(G[m]*G[n] - G[n]*G[m]) for n in range(4)] for m in range(4)]
t, x, y, z = sp.symbols("t x y z", real=True); co = [t, x, y, z]; eta = [1, -1, -1, -1]
mm = 12   # Masse, rational
def plane(p, chi, ampl):
    px, py, pz = p; En = sp.sqrt(mm**2 + px**2 + py**2 + pz**2); assert En == int(En); En = sp.Integer(int(En))
    Hp = sum((G0*Gi[i]*p[i] for i in range(3)), sp.zeros(4)) + mm*G0     # alpha.p + m beta
    u = (En*sp.eye(4) + Hp)*sp.Matrix(chi)                                  # Projektor positive Energie * Vektor (rational)
    assert sp.simplify(Hp*u - En*u) == sp.zeros(4, 1)
    return ampl*u*sp.exp(-sp.I*(En*t - px*x - py*y - pz*z)), En
p1 = (0, 3, 4); p2 = (1, 4, 8)
w1, E1 = plane(p1, [1, 2, 0, sp.I], 1)
w2, E2 = plane(p2, [0, 1, sp.I, 3], sp.Rational(1, 3) - sp.I*sp.Rational(2, 3))
psi = w1 + w2
print(f"m = {mm}, p1 = {p1} (E1 = {E1}), p2 = {p2} (E2 = {E2}); u = (E + alpha.p + m beta) chi (rational, positive Energie)")
# Dirac-Gleichung
Hdirac = sum((G0*Gi[i]*(-sp.I)*sp.diff(psi, co[i+1]) for i in range(3)), sp.zeros(4, 1)) + mm*G0*psi
rd = (sp.I*sp.diff(psi, t) - Hdirac).applyfunc(lambda e: sp.simplify(sp.expand(e)))
print("Freie Dirac-Gleichung i d_t psi = (-i alpha.grad + m beta) psi, Residuum:", list(rd))
psibar = psi.H*G0
sc = lambda M: sp.expand((psibar*M*psi)[0])
def dup(f, mu): return eta[mu]*sp.diff(f, co[mu])
def dlo(f, nu): return sp.diff(f, co[nu])
rng = np.random.default_rng(675)
def zero_check(expr, name):
    e = sp.simplify(sp.expand(expr))
    pts = [{t: sp.Rational(int(rng.integers(1, 9)), 7), x: sp.Rational(int(rng.integers(1, 9)), 5), y: sp.Rational(int(rng.integers(1, 9)), 3), z: sp.Rational(int(rng.integers(1, 9)), 11)} for _ in range(3)]
    num = max(abs(sp.N(expr.subs(pt), 40)) for pt in pts)
    print(f"  {name}: symbolisch simplify -> {e}; numerisch (3 Zufallspunkte, 40 Stellen) max |.| = {sp.N(num, 3)}")
    return e == 0
print("Gordon-Identitaet  psibar g^mu psi - (1/2m)[psibar i d^mu psi - (i d^mu psibar) psi] - (1/2m) d_nu(psibar sigma^{mu nu} psi) :")
ok = True
for mu in range(4):
    lhs = sc(G[mu])
    conv = (1/(2*sp.Integer(mm)))*(sp.expand((psibar*(sp.I*dup(psi, mu)))[0]) - sp.expand(((sp.I*dup(psibar, mu))*psi)[0]))
    tens = (1/(2*sp.Integer(mm)))*sum(dlo(sc(SIG[mu][nu]), nu) for nu in range(4))
    ok &= zero_check(lhs - conv - tens, f"mu = {mu}")
print("Gordon-Identitaet fuer alle 4 Komponenten symbolisch exakt:", ok)
# M und P ablesen
m_ = sp.Integer(mm)
sc2 = lambda M: sp.expand((psi.H*M*psi)[0])   # psi^dag M psi (ohne gamma0)
Mv = [sc2(skr(sX, sgs[l]))/(2*m_) for l in range(3)]    # (1/2m) psi^dag (X (x) s_l) psi  (mal e)
Pv = [sc2(skr(sY, sgs[l]))/(2*m_) for l in range(3)]    # (1/2m) psi^dag (Y (x) s_l) psi  (mal e)
curlM = [sp.diff(Mv[2], y) - sp.diff(Mv[1], z), sp.diff(Mv[0], z) - sp.diff(Mv[2], x), sp.diff(Mv[1], x) - sp.diff(Mv[0], y)]
print("Ablesung: Spin-/Tensorteil von j^i = (1/2m)[d_t(psibar sigma^{i0} psi) + d_k(psibar sigma^{ik} psi)], sigma^{ik} = eps^{ikl} Sigma^l, psibar Sigma^l psi = psi^dag X(x)s_l psi, psibar sigma^{i0} psi = psi^dag Y(x)s_i psi")
ok2 = True
for i in range(3):
    tens_i = (1/(2*m_))*sum(dlo(sc(SIG[i+1][nu]), nu) for nu in range(4))
    ok2 &= zero_check(tens_i - (curlM[i] + sp.diff(Pv[i], t)), f"i = {i+1}: Tensorteil - (rot M + d_t P)")
tens0 = (1/(2*m_))*sum(dlo(sc(SIG[0][nu]), nu) for nu in range(4))
divP = sum(sp.diff(Pv[i], co[i+1]) for i in range(3))
ok2 &= zero_check(tens0 + divP, "mu = 0: Tensorteil + div P (also rho_Tensor = -div P)")
print("=> j_el = e[ Konvektion + rot M + d_t P ],  rho_el = e[ Konvektion_0 - div P ],  M = (e/2m) psi^dag (X(x)sigma) psi  (Vorzeichen +),  P = (e/2m) psi^dag (Y(x)sigma) psi  (Vorzeichen +;",
      "im E-Bilinear E_i = -Y(x)s_i: P = -(e/2m) E-Bilinear). Gesamt:", ok and ok2)
print("Ladungsdichte psi^dag psi = psibar g0 psi: Operator 1(x)1 (Identitaet im Raum Chiralitaet (x) Spin):", np.allclose(gam[0]@gam[0], np.eye(4)))
# Kommutatoren
m_s = sp.symbols("m", positive=True); Hs = m_s*skr(sX, s2)
comm = lambda A, Bm: sp.simplify(A*Bm - Bm*A); acomm = lambda A, Bm: sp.simplify(A*Bm + Bm*A)
one = sp.eye(4)
print("Kommutatoren mit H = m X(x)1 (sympy, exakt):")
print("  [1(x)1, H] =", comm(one, Hs).tolist() == sp.zeros(4).tolist() and "0 (Ladungsdichte sieht den Sprung nicht)")
print("  [X(x)s_l, H] (M_l) = 0 fuer l=1,2,3:", all(comm(skr(sX, sgs[l]), Hs) == sp.zeros(4) for l in range(3)))
print("  {Y(x)s_l, H} (P_l) = 0 fuer l=1,2,3:", all(acomm(skr(sY, sgs[l]), Hs) == sp.zeros(4) for l in range(3)), "; [Y(x)s_l, H] =", comm(skr(sY, sgs[0]), Hs).tolist(), "(= 2 i m Z(x)s_1 -> ungleich 0: P wirkt zwischen +m und -m)")
print("  => M_l diagonal in Energie (vertauscht mit H), P_l antidiagonal (antivertauscht mit H, verbindet E=+m und E=-m).")
rngc = np.random.default_rng(1)
dmax = 0; dneg = 0
for _ in range(200):
    chi = rngc.normal(size=2) + 1j*rngc.normal(size=2); chi /= np.linalg.norm(chi)
    sv = np.array([(chi.conj()@s@chi).real for s in sg])
    for sgn, vec in ((1, kr(plus, chi)), (-1, kr(minus, chi))):
        Mv_ = np.array([(vec.conj()@kr(X, s)@vec).real for s in sg]); Pv_ = np.array([(vec.conj()@kr(Y, s)@vec).real for s in sg])
        if sgn == 1: dmax = max(dmax, np.max(np.abs(Mv_ - sv)), np.max(np.abs(Pv_)))
        else: dneg = max(dneg, np.max(np.abs(Mv_ + sv)), np.max(np.abs(Pv_)))
print(f"Ruhe-Eigenzustand E = +m (X=+1) mit Spinor chi: <psi^dag X(x)s psi> = <sigma> (max Abw. {dmax:.1e}), <psi^dag Y(x)s psi> = 0 => <M> = (e/2m)<sigma>, d.h. magnetisches Moment e/(2m) sigma = g (e/2m) S mit g = 2: Faktor 1, keine Anpassung noetig.")
print(f"E = -m (X=-1): <X(x)s> = -<sigma> (Abw. {dneg:.1e}), <Y(x)s> = 0 (Zustand negativer Energie traegt das umgekehrte Moment).")
print("Faktor-Festlegung: m_k = q_k e/(2 m_k) (X(x)sigma) (Ladungsvorzeichen q_k = +-1, e = sqrt(4 pi alpha)), p_k = q_k e/(2 m_k) (Y(x)sigma).")

# =====================================================================
print(); print("="*72); print("T2  Ladungsteil  W_Q = q1 q2 alpha/r (1(x)1)(x)(1(x)1)  im Zwei-Paar-Raum (16-dim)"); print("="*72)
m1, m2 = 1.0, 2.5
Id16 = np.eye(16)
print(f"[W_Q, H0] = 0:  ||W_Q H0 - H0 W_Q|| = {np.linalg.norm((Id16)@H0(m1, m2) - H0(m1, m2)@Id16):.1e}  (W_Q = c*1 mit c = q1 q2 alpha/r)")
rr = 7.0
def make_WD(m1, m2, rr, n, q1q2=1.0, parts="MP"):
    """literale Konstruktion: U = 1/(4 pi r^3) [a1.a2 - 3 (a1.n)(a2.n)], a_k = q_k e/(2 m_k) (X oder Y (x) sigma)"""
    e = math.sqrt(4*math.pi*ALPHA); n = np.asarray(n, float)
    def vec(c, which):
        if which == 1: return [ (e/(2*m1))*op(c, sg[a], I2, I2) for a in range(3)]
        return [(e/(2*m2))*op(I2, I2, c, sg[a]) for a in range(3)]
    W = np.zeros((16, 16), complex)
    for c, lab in ((X, "M"), (Y, "P")):
        if lab not in parts: continue
        a1 = vec(c, 1); a2 = vec(c, 2)
        W += q1q2/(4*math.pi*rr**3)*(sum(a1[i]@a2[i] for i in range(3)) - 3*(sum(n[i]*a1[i] for i in range(3)))@(sum(n[i]*a2[i] for i in range(3))))
    return W
WQ = lambda q1q2, rr: q1q2*ALPHA/rr*Id16
print("Erste Ordnung: <W_Q> = q1 q2 alpha/r auf jedem Zustand (spin- und chiralitaetsunabhaengig): Eigenwerte von W_Q:", sorted(set(np.round(np.linalg.eigvalsh(WQ(1, rr)), 12))), "(q1q2 = +1, gleiche Ladungen: +alpha/r, abstossend);",
      sorted(set(np.round(np.linalg.eigvalsh(WQ(-1, rr)), 12))), "(q1q2 = -1, Teilchen/Antiteilchen: -alpha/r, anziehend)")
# zweite Ordnung 0: Q W_Q P = 0 weil W_Q ~ 1
P_ = Pxx("+", "+"); Q_ = np.eye(16) - P_
print(f"Zweite Ordnung: ||Q W_Q P|| = {np.linalg.norm(Q_@WQ(1, rr)@P_):.1e} => Matrixelemente zu allen anderen Zwischenzustaenden null, Delta E2 = 0 (exakt, W_Q vertauscht mit H0).")
Wd = make_WD(m1, m2, rr, [0, 0, 1])
for q in (1, -1):
    Hq = H0(m1, m2) + WQ(q, rr) + Wd*q   # Dipolteil traegt q1q2 mit
    Hd = H0(m1, m2) + Wd*q
    print(f"  q1q2 = {q:+d}: Eigenwerte von H0 + W_Q + W_D  minus  (Eigenwerte von H0 + W_D + q alpha/r): max Abw. {np.max(np.abs(np.linalg.eigvalsh(Hq) - (np.linalg.eigvalsh(Hd) + q*ALPHA/rr))):.1e} (exakt: Ladungsteil verschiebt das ganze Spektrum um q alpha/r, mischt nichts)")
print("=> Ladungsteil: nur erste Ordnung q1 q2 alpha/r (1/r, spinunabhaengig, ohne Sprung), zweite Ordnung 0 exakt; es gibt in ihm keine Laenge (kein Matrixelement, das H = mX verbindet).")

# =====================================================================
print(); print("="*72); print("T3  Dipolteil  W_D = U_M + U_P  (16-dim, H0 = m1 X1 + m2 X2)"); print("="*72)
# 3a Struktur
n_z = np.array([0, 0, 1.0]); rr = 7.0
A = lambda m1, m2, rr, q=1.0: q*ALPHA/(4*m1*m2*rr**3)
WM = make_WD(m1, m2, rr, n_z, 1, "M"); WP = make_WD(m1, m2, rr, n_z, 1, "P"); WD = WM + WP
XX = op(X, I2, X, I2); YY = op(Y, I2, Y, I2)
Sz = Smat(n_z)
print("Struktur: U_M = A X1X2 (x) S(r^), U_P = A Y1Y2 (x) S(r^), S(r^) = sigma1.(1 - 3 r^r^).sigma2, A = q1 q2 alpha/(4 m1 m2 r^3); Pruefung unten.")
def embed(Cc, S4):
    C4 = Cc.reshape(2, 2, 2, 2); S = S4.reshape(2, 2, 2, 2)   # C4[c1,c2,c1',c2'], S[s1,s2,s1',s2']
    return np.einsum("acpr,bdqs->abcdprqs".replace("abcdprqs", "abcdpqrs").replace("abcdpqrs", "acbdprqs"), C4, S).reshape(16, 16)
# Ordnung (c1 s1 c2 s2): Zeilenindex (c1 s1 c2 s2) -> einsum Ausgabe a=c1,b=s1,c=c2,d=s2 -> "a b c d" mit Eingangsindizes p r q s analog
def embed(Cc, S4):
    C4 = Cc.reshape(2, 2, 2, 2); S = S4.reshape(2, 2, 2, 2)
    T = np.einsum("acAC,bdBD->abcdABCD", C4, S)   # Zeile (a,b,c,d) = (c1,s1,c2,s2), Spalte (A,B,C,D)
    return T.reshape(16, 16)
print("  U_M = A (X1X2)(x)S:", np.allclose(WM, A(m1, m2, rr)*embed(kr(X, X), Sz)), ";  U_P = A (Y1Y2)(x)S:", np.allclose(WP, A(m1, m2, rr)*embed(kr(Y, Y), Sz)), f"(A = {A(m1, m2, rr):.6e} bei m1={m1}, m2={m2}, r={rr}, q1q2=+1)")
print("  W_D = A (X1X2 + Y1Y2)(x)S: nur X1X2 (diagonal in X-Basis) und Y1Y2 (Y kehrt X um: |++> <-> |-->, |+-> <-> |-+>); nie ein einzelnes Y -> |++> koppelt NUR an |-->.")
print("  Spektrum S(z^) (spin) :", np.round(np.linalg.eigvalsh(Sz), 9), "; Eigenzustaende: Singulett 0, T(+-1): -2, T(0): +4;  Tr S = 0, Tr S^2 = 24 fuer jede Richtung (Zufallsrichtungen:",
      [round(float(np.trace(Smat(v/np.linalg.norm(v))@Smat(v/np.linalg.norm(v))).real), 9) for v in np.random.default_rng(3).normal(size=(3, 3))], ")")
print("  S|Singulett> = 0 (rotationsinvariant: sigma2 = -sigma1 auf Singulett, Spur von T = 0):", max(np.linalg.norm(Smat(v/np.linalg.norm(v))@sing) for v in np.random.default_rng(4).normal(size=(5, 3))))
# Matrixelement
Mst = build(plus, plus, kr(up, up)); 
Pmm = Pxx("-", "-")
Wsub = lambda a, b, c, d: Pxx(a, b)@Wd@Pxx(c, d)
print("Block-Normen (r^ = z, m1=1, m2=2.5, r=7, q=+1) ||P_ab W_D P_cd|| / A:")
for (a, b) in (("+", "+"), ("+", "-"), ("-", "+"), ("-", "-")):
    print("   ", "  ".join(f"{a}{b}<-{c}{d}: {np.linalg.norm(Wsub(a, b, c, d))/A(m1, m2, rr):7.4f}" for (c, d) in (("+", "+"), ("+", "-"), ("-", "+"), ("-", "-"))))
print("   (Zeile = Ziel, Spalte = Quelle)  => |++> <-> |--> mit ||.||/A = 2 sqrt(6)... (Frobenius ueber 4 Spinzustaende: sqrt(Tr S^2) = sqrt(24)); keine Kopplung zu |+-> oder |-+>.")
# Phase des Matrixelements |-->  <- |++>
Pva = lambda a: plus if a == "+" else minus
def spinblock(a, b, c, d):
    M_ = np.zeros((4, 4), complex)
    for i, (s1_, s2_) in enumerate(((up, up), (up, dn), (dn, up), (dn, dn))):
        for j, (t1_, t2_) in enumerate(((up, up), (up, dn), (dn, up), (dn, dn))):
            L = kr(kr(Pva(a), s1_), kr(Pva(b), s2_)); R = kr(kr(Pva(c), t1_), kr(Pva(d), t2_))
            M_[i, j] = L.conj()@Wd@R
    return M_
SB = spinblock("-", "-", "+", "+")/A(m1, m2, rr); u_ph = SB[np.nonzero(np.abs(SB) > 1e-9)][0]/Sz[np.nonzero(np.abs(SB) > 1e-9)][0]
print(f"  Spinblock <--|W_D|++> / A = u * S(z^) mit Phase u = {np.round(u_ph, 9)} (|u| = 1):", np.allclose(SB, u_ph*Sz), "(spaetere Rechnung braucht nur |u|^2 = 1)")
SBmix = spinblock("+", "-", "-", "+")/A(m1, m2, rr); print("  Mischsektor: <+-|W|-+>/A = u' S:", np.allclose(SBmix, SBmix[0, 1]/Sz[0, 1]*Sz if abs(Sz[0, 1]) > 1e-9 else SBmix[np.nonzero(np.abs(SBmix) > 1e-9)][0]/Sz[np.nonzero(np.abs(SBmix) > 1e-9)][0]*Sz), "; <+-|W|+-> = -A S, <++|W|++> = <--|W|--> = +A S:",
      np.allclose(spinblock("+", "+", "+", "+")/A(m1, m2, rr), Sz), np.allclose(spinblock("-", "-", "-", "-")/A(m1, m2, rr), Sz), np.allclose(spinblock("+", "-", "+", "-")/A(m1, m2, rr), -Sz))

# 3b erste Ordnung
print("\n--- 3b  Erste Ordnung in |++> (x) Spin (Delta E1 = <W_D>) ---")
def E1(m1, m2, rr, n, spin, q=1.0): 
    return (build(plus, plus, spin).conj()@(make_WD(m1, m2, rr, n, q))@build(plus, plus, spin)).real
Aunit = A(m1, m2, rr)
print(f"  r^ = z: Delta E1/A (A = q alpha/(4 m1 m2 r^3), q = q1q2): " + ", ".join(f"{k}: {E1(m1, m2, rr, n_z, v)/Aunit:+.6f}" for k, v in SPIN.items()))
print("   (parallele Momente laengs der Verbindungsachse (uu): -2 A, anziehend fuer q=+1 (gleiche Ladungen); T(0): +4 A; Singulett 0)")
print("   mit q = -1 (Teilchen/Antiteilchen) kehrt sich das Vorzeichen jeder ersten Ordnung um (A -> -A).")
print(f"  r^ = x: " + ", ".join(f"{k}: {E1(m1, m2, rr, [1,0,0], v)/Aunit:+.6f}" for k, v in SPIN.items()))
# Kugelmittel
xg, wg = np.polynomial.legendre.leggauss(12); NP = 24
dirs = [(math.sqrt(1 - u*u)*math.cos(2*math.pi*k/NP), math.sqrt(1 - u*u)*math.sin(2*math.pi*k/NP), u, w/2/NP) for u, w in zip(xg, wg) for k in range(NP)]
def sphavg(f): return sum(d[3]*f(np.array(d[:3])) for d in dirs)
print("  Kugelmittel (Gauss-Legendre 12 x 24, exakt fuer Polynome bis Grad 23): <Delta E1>_r^/A pro Spinzustand:",
      ", ".join(f"{k}: {sphavg(lambda n, v=v: E1(m1, m2, rr, n, v))/Aunit:+.2e}" for k, v in SPIN.items()), " -> erste Ordnung mittelt sich fuer jeden Spinzustand zu 0 (S spurfrei, Quadrupol)")
print("  Spinmittel (Spur/4) bei fester Richtung: ", f"{np.trace(Smat(np.array([0.3,0.5,0.8])/np.linalg.norm([0.3,0.5,0.8]))).real/4:+.2e}", "(Tr S = 0)")

# 3c zweite Ordnung: Stoerungsrechnung
print("\n--- 3c  Zweite Ordnung in |++> (x) Spin ---")
def heff2(m1, m2, rr, n, q=1.0, detail=False):
    W = make_WD(m1, m2, rr, n, q); M = m1 + m2; P = Pxx("+", "+")
    out = np.zeros((16, 16), complex); parts = {}
    for (a, b, Ea) in (("+", "-", m1 - m2), ("-", "+", -m1 + m2), ("-", "-", -m1 - m2)):
        Pi = Pxx(a, b); contrib = P@W@Pi@W@P/(M - Ea); out += contrib; parts[a + b] = (np.linalg.norm(P@W@Pi), np.trace(contrib).real/4)
    return (out, parts) if detail else out
Hz, parts = heff2(m1, m2, rr, n_z, detail=True)
print("  Zwischenzustaende (E0 = m1+m2): Beitrag Tr(.)/4 zu Delta E2 und Norm ||P W Pi||:")
for k, (nrm, tr) in parts.items():
    print(f"     |{k}>: ||P W P_{k}|| = {nrm:.3e},  Beitrag Delta E2 (Spinmittel) = {tr:.6e}")
M_ = m1 + m2
pred = lambda m1, m2, rr: 3*ALPHA**2/(16*m1**2*m2**2*(m1 + m2)*rr**6)
print(f"  Summe = {sum(v[1] for v in parts.values()):.6e}; Formel 3 alpha^2/(16 m1^2 m2^2 (m1+m2) r^6) = {pred(m1, m2, rr):.6e}  (Differenz {abs(sum(v[1] for v in parts.values()) - pred(m1, m2, rr)):.1e})")
print("  => nur |--> (Paarzweig, Abstand E0 - E_n = +2(m1+m2) > 0) traegt; Mischsektor |+->, |-+> traegt 0 (kein Matrixelement von |++> aus).")
print("     Weil |--> UNTER |++> liegt, ist die Verschiebung durch Level-Repulsion nach OBEN: Delta E2 = + |<-- W ++>|^2/(2(m1+m2)) > 0 (ABSTOSSEND).")
# Effektiv im Spinraum fuer |++>: einfach ueber spinblock
SB_ = spinblock("-", "-", "+", "+"); H2eff = SB_.conj().T@SB_/(2*M_)
print("  H_eff2 = A^2 S^2/(2M) im Spinraum (r^=z), Eigenwerte/A^2*(2M):", np.round(np.sort(np.linalg.eigvalsh(H2eff))*2*M_/A(m1, m2, rr)**2, 9), " (= S^2: 0, 4, 4, 16) ; Spinmittel =", f"{np.trace(H2eff).real/4/(A(m1, m2, rr)**2/(2*M_)):.6f}", "x A^2/(2M) (= Tr S^2/4 = 6)")
# Mittel ueber r^ pro Spinzustand
def dE2_state(m1, m2, rr, n, spin): 
    v = build(plus, plus, spin); Hh = heff2(m1, m2, rr, n); return (v.conj()@Hh@v).real
print("  Kugelmittel von <Delta E2> pro Spinzustand (in Einheiten A^2/(2M)):", ", ".join(f"{k}: {sphavg(lambda n, v=v: dE2_state(m1, m2, rr, n, v))/(A(m1, m2, rr)**2/(2*M_)):.6f}" for k, v in SPIN.items()))
print("   (Singulett: 0 exakt; Triplett: 8 fuer jede Komponente; Mittel 3*8/4 = 6)")
avg = sphavg(lambda n: np.trace(heff2(m1, m2, rr, n)).real/4)
print(f"  Kugel- und Spinmittel: <Delta E2> = {avg:.6e} = {avg/pred(m1, m2, rr):.9f} x Formel")
# 3d exakte Diagonalisierung, adiabatischer Zweig
print("\n--- 3d  Exakte Diagonalisierung (16x16), adiabatisch verfolgter Zweig |++> (x) 4 Spinzustaende ---")
def branch(m1, m2, rr, n, q=1.0):
    Hm = H0(m1, m2) + make_WD(m1, m2, rr, n, q); w, V = np.linalg.eigh(Hm); P = Pxx("+", "+")
    wt = np.array([np.linalg.norm(P@V[:, i])**2 for i in range(16)]); idx = np.argsort(-wt)[:4]
    return np.sort(w[idx]), wt[idx]
w_, wt_ = branch(m1, m2, rr, n_z)
a_S = {"Singulett": 0.0, "T(+-1)": -2.0, "T(0)": 4.0}
anaE = sorted([A(m1, m2, rr)*s + math.sqrt(M_**2 + (A(m1, m2, rr)*s)**2) for s in (0, -2, -2, 4)])
print(f"  r^ = z, m1={m1}, m2={m2}, r={rr}: Zweig-Eigenwerte {np.round(w_, 9)}; Gewichte in |++>-Sektor {np.round(wt_, 9)}; analytisch a + sqrt(M^2 + a^2), a = A s: {np.round(anaE, 9)}; max Abw. {np.max(np.abs(w_ - anaE)):.1e}")
print("  (exakt: E_Zweig = A s + sqrt((m1+m2)^2 + A^2 s^2), s in {0,-2,-2,4} fuer r^ = z; Mischsektor-Zweige -A s +- sqrt((m1-m2)^2 + A^2 s^2))")
print("  Koeffizient aus exakter Diagonalisierung (Spinmittel, r^-Mittel; Delta E = Mittel der 4 Zweig-Eigenwerte minus (m1+m2)), r in Einheiten 1/m1, m1 = 1:")
def exact_avg(m1, m2, rr, q=1.0): return sphavg(lambda n: np.mean(branch(m1, m2, rr, n, q)[0]) - (m1 + m2))
for (a1, a2) in ((1.0, 1.0), (1.0, 2.5), (0.3, 7.0)):
    for rr_ in (4.0, 8.0, 16.0):
        dE = exact_avg(a1, a2, rr_)
        c = dE*a1**2*a2**2*(a1 + a2)*rr_**6/ALPHA**2
        print(f"     m1={a1}, m2={a2}, r={rr_}: Delta E_exakt = {dE:+.6e};  Delta E * m1^2 m2^2 (m1+m2) r^6/alpha^2 = {c:.8f}  (Erwartung 3/16 = {3/16:.8f})")
print("  Vorzeichen: Delta E_exakt > 0 (abstossend) fuer alle gepruefte Faelle; Fuer q1q2 = -1: ", f"{exact_avg(1.0, 1.0, 8.0, -1.0):+.6e}", "vs q1q2 = +1:", f"{exact_avg(1.0, 1.0, 8.0, 1.0):+.6e}", "(gleich: nur A^2 geht ein; erste Ordnung kehrt sich um, mittelt sich weg)")
print(f"  Gleiche Massen: Delta E2 = + (3/32) alpha^2/(m^5 r^6) (Spinmittel, Kugelmittel); in der Form Delta E2 = -c alpha^2/(m^5 r^6): c = -3/32 = {-3/32:.6f} (negativ: kein Anziehungskoeffizient).")
print("  Allgemein: Delta E2 = + 3 alpha^2/(16 m1^2 m2^2 (m1+m2) r^6)  [Spinmittel];  Triplett (kugelgemittelt) + alpha^2/(4 m1^2 m2^2 (m1+m2) r^6) = 4 A^2/(m1+m2);  Singulett 0.")
print("  Exponent: r^-6 (van-der-Waals-artig), Massen: m^-5 bei m1=m2 (m1^-2 m2^-2 (m1+m2)^-1).")
print("  Mischsektor (nicht |++>): <+-|W|-+> koppelt |+-> <-> |-+> (Abstand 2|m1-m2|): exakt E = -A s +- sqrt((m1-m2)^2 + A^2 s^2) [H443 mit x s -> A S]; bei m1 = m2 erste Ordnung, entartet. Sektor geschlossen; |++> bleibt davon unberuehrt.")
# Mischsektor-Test
mxm = 0
for (a1, a2) in ((1.0, 1.0), (1.0, 2.5)):
    Hm = H0(a1, a2) + make_WD(a1, a2, 7.0, n_z); w = np.linalg.eigvalsh(Hm)
    ana = []
    for s in (0, -2, -2, 4):
        a = A(a1, a2, 7.0)*s; ana += [a + math.sqrt((a1 + a2)**2 + a*a), a - math.sqrt((a1 + a2)**2 + a*a), -a + math.sqrt((a1 - a2)**2 + a*a), -a - math.sqrt((a1 - a2)**2 + a*a)]
    mxm = max(mxm, np.max(np.abs(np.sort(w) - np.sort(ana))))
print(f"  Vollspektrum (16 Eigenwerte) = Vereinigung der Zweige (++,--): a +- sqrt(M^2+a^2) und (+-,-+): -a +- sqrt(D^2+a^2): max Abw. {mxm:.1e}")

# 3e Qiskit
print("\n--- 3e  Qiskit-Kontrolle (SparsePauliOp, exakte Diagonalisierung, Statevector) ---")
PL = {0: "I", 1: "X", 2: "Y", 3: "Z"}
def sp_label(c1, s1, c2, s2): return c1 + s1 + c2 + s2
def qiskit_WD(m1, m2, rr, n, q=1.0):
    Aq = q*ALPHA/(4*m1*m2*rr**3); T = Tmat(np.asarray(n, float)); terms = []
    for a in range(3):
        for b in range(3):
            if abs(T[a, b]) < 1e-14: continue
            for c in ("X", "Y"): terms.append((sp_label(c, "XYZ"[a], c, "XYZ"[b]), Aq*T[a, b]))
    return SparsePauliOp.from_list(terms).simplify()
def qiskit_H(m1, m2, rr, n, q=1.0): return SparsePauliOp.from_list([("XIII", m1), ("IIXI", m2)]) + qiskit_WD(m1, m2, rr, n, q)
mx = 0; mxe = 0
for n in ([0, 0, 1.0], [1, 0, 0], list(np.array([0.3, -0.5, 0.8])/np.linalg.norm([0.3, -0.5, 0.8]))):
    Wq = qiskit_WD(m1, m2, rr, n).to_matrix(); mx = max(mx, np.max(np.abs(Wq - make_WD(m1, m2, rr, n))))
    Hq = qiskit_H(m1, m2, rr, n); wq = np.linalg.eigvalsh(Hq.to_matrix()); wn = np.linalg.eigvalsh(H0(m1, m2) + make_WD(m1, m2, rr, n)); mxe = max(mxe, np.max(np.abs(wq - wn)))
print(f"  SparsePauliOp-W_D ({len(qiskit_WD(m1, m2, rr, [0,0,1.0]))} Pauli-Terme bei r^ = z) gegen numpy-W_D: max Abw. {mx:.1e}; Eigenwerte H: max Abw. {mxe:.1e}")
# Statevector erste Ordnung + zweite Ordnung ueber Operator-Algebra
Wq = qiskit_WD(m1, m2, rr, n_z); Pp = (SparsePauliOp.from_list([("I", .5), ("X", .5)]).tensor(SparsePauliOp("I")).tensor(SparsePauliOp.from_list([("I", .5), ("X", .5)])).tensor(SparsePauliOp("I")))
Hq0 = SparsePauliOp.from_list([("XIII", m1), ("IIXI", m2)])
print("  <W_D> Statevector auf |++> (x) Spin (r^ = z, in Einheiten A):", ", ".join(f"{k}: {Statevector(build(plus, plus, v)).expectation_value(Wq).real/Aunit:+.6f}" for k, v in SPIN.items()))
Wm = Wq.to_matrix(); Pm = Pp.to_matrix(); H0m = Hq0.to_matrix(); Qm = np.eye(16) - Pm
R = Qm@np.linalg.pinv(((m1 + m2)*np.eye(16) - H0m) + Pm)@Qm  # Resolvente auf Q (Pm addiert nur zur Invertierbarkeit)
Hd2 = Pm@Wm@R@Wm@Pm
print("  Zweite Ordnung (Qiskit-Operatoren, Resolvente auf Q): Spur(P W Q (E0-H0)^-1 Q W P)/4 =", f"{np.trace(Hd2).real/4:.6e}", "vs Formel", f"{pred(m1, m2, rr):.6e}")
wq_branch = []
Hm = Hq0 + Wq; w, V = np.linalg.eigh(Hm.to_matrix()); wt = np.array([np.linalg.norm(Pm@V[:, i])**2 for i in range(16)]); idx = np.argsort(-wt)[:4]
print(f"  Exakte Diagonalisierung (Qiskit-Operator): Zweig-Eigenwerte - (m1+m2) = {np.round(np.sort(w[idx]) - M_, 9)}; Spinmittel {np.mean(w[idx]) - M_:.6e} (numpy: {np.mean(branch(m1, m2, rr, n_z)[0]) - M_:.6e}); Singulett-Zweig-Eigenwert exakt m1+m2? {np.isclose(np.sort(w[idx])[np.argmin(np.abs(np.sort(w[idx]) - M_))], M_)}")
# Qiskit: Spin-gemittelte Zweigenergie bei mehreren Richtungen
vals = []
for _ in range(20):
    n = np.random.default_rng(len(vals)).normal(size=3); n /= np.linalg.norm(n)
    Hm = (SparsePauliOp.from_list([('XIII', 1.0), ('IIXI', 1.0)]) + qiskit_WD(1.0, 1.0, 8.0, n)).to_matrix(); w, V = np.linalg.eigh(Hm); wt = np.array([np.linalg.norm(Pm@V[:, i])**2 for i in range(16)]); idx = np.argsort(-wt)[:4]
    vals.append(np.mean(w[idx]) - 2.0)
print(f"  Qiskit, 20 Zufallsrichtungen, m1=m2=1, r=8: spingemittelte Zweig-Verschiebung min/max = {min(vals):.6e} / {max(vals):.6e}; Formel 3 alpha^2/(32 r^6) (+ O(A^4)) = {3*ALPHA**2/(32*8**6):.6e}")

# =====================================================================
print(); print("="*72); print("T4  Laenge r*:  |<-- W_D |++>| = m1 + m2"); print("="*72)
print("Definition: Operatornorm des Kopplungsterms |++> -> |-->: ||A S|| = A * s_max, s_max = 4 (Betrag des groessten Eigenwerts von S, Triplett T(0) bei r^ = z; fuer jede Richtung gilt Spektrum {0,-2,-2,4} bis auf Drehung).")
print("  Bedingung A s = m1 + m2 (Halbluecke M = m1+m2; bei a = A s = M ist der Stoerungsparameter a/M = 1, die exakten Zweige a +- sqrt(M^2 + a^2) weichen von der Reihe a + a^2/(2M) ab).")
print("  A = alpha/(4 m1 m2 r^3), s = 4  ->  r*^3 = alpha/(m1 m2 (m1+m2))  ->  gleiche Massen: r* = (alpha/2)^{1/3}/m = 2^{-1/3} alpha^{1/3}/m;  allgemein r* = [alpha/(m1 m2 (m1+m2))]^{1/3}.")
print("  Varianten (Konvention s): r*(s) = [s alpha/(4 m1 m2 (m1+m2))]^{1/3}:  s=4 (Norm): C = 2^{-1/3} = %.6f;  s=sqrt(6) (Spin-RMS): C = (sqrt(6)/8)^{1/3} = %.6f;  s=2: C = 4^{-1/3}... = %.6f" % (2**(-1/3), (math.sqrt(6)/8)**(1/3), (2/8)**(1/3)))
def rstar(m1, m2, s=4.0): return (s*ALPHA/(4*m1*m2*(m1 + m2)))**(1/3)
print("  Numerik exakt: Operatornorm von P(--) W_D P(++) bei r = r*:")
for (a1, a2) in ((1.0, 1.0), (1.0, 2.5)):
    rs = rstar(a1, a2); Wb = make_WD(a1, a2, rs, n_z); nrm = np.linalg.norm(Pxx("-", "-")@Wb@Pxx("+", "+"), 2)
    print(f"     m1={a1}, m2={a2}: r* = {rs:.9f} (1/m1); ||P-- W P++||_2 = {nrm:.9f}  vs m1+m2 = {a1 + a2}")
print("  Tabelle (hbar c = %.7f MeV fm, alpha = 1/%.6f):" % (HBARC, 1/ALPHA))
print("   %-4s %-12s %-12s %-12s %-12s %-12s %-12s %-10s %-10s" % ("", "lam_C [fm]", "alpha/(2m)", "alpha/m", "r*(s=4)", "r*(s=sqrt6)", "r*/lam_C", "r*/(a/m)", "r*/(a/2m)"))
for k, m in MASS.items():
    lc = HBARC/m; ra = ALPHA/(2*m)*HBARC; rcl = ALPHA/m*HBARC; r4 = rstar(m, m)*HBARC; r6 = rstar(m, m, math.sqrt(6))*HBARC
    print("   %-4s %-12.6f %-12.6f %-12.6f %-12.6f %-12.6f %-12.6f %-10.3f %-10.3f" % (k, lc, ra, rcl, r4, r6, r4/lc, r4/rcl, r4/ra))
print("  Hinweis: alpha/(m1+m2) = alpha/(2m) (H443: 1,41 fm bei e); alle Laengen skalieren mit 1/m, r*/lam_C = 2^{-1/3} alpha^{1/3} = %.6f unabhaengig von m." % (2**(-1/3)*ALPHA**(1/3)))
print("  r*/(alpha/m) = 2^{-1/3} alpha^{-2/3} = %.3f ; r*/(alpha/(2m)) = %.3f." % (2**(-1/3)*ALPHA**(-2/3), 2**(2/3)*ALPHA**(-2/3)))
for (n1, n2) in (("e", "mu"), ("e", "tau"), ("mu", "tau")):
    a1, a2 = MASS[n1], MASS[n2]; print(f"  gemischt {n1}-{n2}: r* = [alpha/(m1 m2 (m1+m2))]^(1/3) = {rstar(a1, a2)*HBARC:.6f} fm;  alpha/(m1+m2) = {ALPHA/(a1 + a2)*HBARC:.6f} fm")
print("Was bleibt von alpha/(m1+m2): Die Laenge entstand in H443 aus der Kopplung kappa/r (sigma1.sigma2) mit der Ladungsnorm kappa = alpha; |kappa s/r| = m1+m2 gibt r = alpha s/(m1+m2).")
print("  Die Gordon-Zerlegung gibt den Tensorteil nicht mit kappa/r, sondern mit A/r^3-Dipolgesetz (alpha/(4 m1 m2)), die Laenge wird r* ~ alpha^{1/3}/m statt alpha/m (Faktor 2^{2/3} alpha^{-2/3} = 42,2 groesser; 59,4 fm vs 1,41 fm bei e (s=4)).")
print("  Im Ladungsteil gibt es keine Laenge (kein Sprung). Die Laenge alpha/(m1+m2) bleibt nur als Lesart 'Tensor-Bilinear mit Ladungsnorm' (H441/H443) bestehen, die jetzt als Lesart, nicht aus der Gordon-Zerlegung, steht.")
print("\nDone.")
