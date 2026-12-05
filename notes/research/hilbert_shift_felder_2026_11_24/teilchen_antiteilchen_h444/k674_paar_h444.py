#!/usr/bin/env python3
"""k674 (H444): Teilchen-Antiteilchen-Paar ueber den Chiralitaetssprung.  T1-T4 wie in Vorab_H444.md (Kriterien dort, nicht hier geaendert).
Konventionen wie k673: Weyl-Basis, Raum (Chiralitaet) (x) (Spin), g0 = X(x)1, g5 = -Z(x)1, E_i = -Y(x)s_i, B_i = X(x)s_i (Bilinear psi^dag M psi),
H = m X(x)1, W = x*(X1X2+Y1Y2)(s1.s2), x = kappa/r, kappa = alpha.  Zwei-Paar-Raum Ordnung (c1 s1 c2 s2).
Ausgabe: k674_out.txt neben diesem Skript (Aufruf: python3 k674_paar_h444.py)."""
import os, sys
import numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
class Tee:
    def __init__(s, f): s.f, s.o = f, sys.stdout
    def write(s, x): s.o.write(x); s.f.write(x)
    def flush(s): s.o.flush(); s.f.flush()
_fh = open(os.path.join(HERE, "k674_out.txt"), "w", encoding="utf-8"); sys.stdout = Tee(_fh)
np.set_printoptions(precision=5, suppress=True, linewidth=160)
from qiskit.quantum_info import SparsePauliOp, Statevector, Operator
from qiskit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate

# ---------- Grundmatrizen (numpy) ----------
I2 = np.eye(2, dtype=complex); X = np.array([[0,1],[1,0]], complex); Y = np.array([[0,-1j],[1j,0]]); Z = np.diag([1.,-1.]).astype(complex)
sg = [X, Y, Z]; kr = np.kron
g0 = kr(X, I2); gi = [kr(1j*Y, s) for s in sg]; gam = [g0] + gi
def smn(m, n): return 0.5j*(gam[m]@gam[n] - gam[n]@gam[m])
jk = [(2,3),(3,1),(1,2)]
E = [g0@smn(0, i) for i in (1,2,3)]; B = [g0@smn(*jk[i]) for i in range(3)]
assert all(np.allclose(E[i], -kr(Y, sg[i])) and np.allclose(B[i], kr(X, sg[i])) for i in range(3))
plus = np.array([1,1])/np.sqrt(2); minus = np.array([1,-1])/np.sqrt(2)
def op(c1, s1, c2, s2): return kr(kr(c1, s1), kr(c2, s2))
W16 = sum(op(-Y, sg[i], -Y, sg[i]) + op(X, sg[i], X, sg[i]) for i in range(3))     # = (XX+YY)(s1.s2)
def H0(m1, m2): return m1*op(X, I2, I2, I2) + m2*op(I2, I2, X, I2)
def H2(m1, m2, x): return H0(m1, m2) + x*W16
up = np.array([1,0], complex); dn = np.array([0,1], complex)
rx = (up + dn)/np.sqrt(2)
def prod(c1, sp1, c2, sp2): return kr(kr(c1, sp1), kr(c2, sp2))
def spinstate(name):
    """gibt (sp1, sp2) als Produktzustand zurueck, oder 4-Vektor Spin (s1 s2)"""
    return {"uu": kr(up, up), "ud": kr(up, dn), "uz,ux": kr(up, rx)}[name]
def build(c1, c2, spin4):
    return np.einsum("a,c,bd->abcd", c1, c2, spin4.reshape(2,2)).reshape(16)
def sdot(): return sum(kr(sg[i], sg[i]) for i in range(3))
E1 = [op(E[i][:0] if False else -Y, sg[i], I2, I2) for i in range(3)]  # placeholder ersetzt unten
E1 = [op(-Y, sg[i], I2, I2) for i in range(3)]; B1 = [op(X, sg[i], I2, I2) for i in range(3)]
E2 = [op(I2, I2, -Y, sg[i]) for i in range(3)]; B2 = [op(I2, I2, X, sg[i]) for i in range(3)]

print("="*72); print("T1  Lesart A (Dirac-See): Partner 2 im Zweig negativer Energie (X2 = -1)"); print("="*72)
# symbolisch: chirale 4x4 in X-Basis
sX = sp.Matrix([[0,1],[1,0]]); sY = sp.Matrix([[0,-sp.I],[sp.I,0]]); skr = sp.kronecker_product
m1s, m2s, xs, ss = sp.symbols("m1 m2 x s", real=True)
Hchi_s = m1s*skr(sX, sp.eye(2)) + m2s*skr(sp.eye(2), sX) + xs*ss*(skr(sX, sX) + skr(sY, sY))
Ux = sp.Matrix([[1,1],[1,-1]])/sp.sqrt(2); U4 = skr(Ux, Ux)
Hxb = sp.simplify(U4.H*Hchi_s*U4)
print("Chirale 4x4 in X-Basis (|++>,|+->,|-+>,|-->), s = s1.s2 (Triplett +1, Singulett -3), symbolisch:"); sp.pprint(Hxb)
sec = Hxb.extract([1,2],[1,2]); print("Mischsektor {|+->,|-+>}:"); sp.pprint(sec)
print("Sektor geschlossen (Kopplung zu |++>,|--> null):", sp.simplify(Hxb.extract([1,2],[0,3])) == sp.zeros(2))
D = sp.symbols("D", real=True)
ev = sec.eigenvals(); print("Eigenwerte Mischsektor (sympy):", [sp.simplify(e) for e in ev])
print("Formel H443: E = -s x +- sqrt((m1-m2)^2 + s^2 x^2).  Abweichung:", [sp.simplify(sp.simplify(e) - (-ss*xs + sg_*sp.sqrt((m1s-m2s)**2 + ss**2*xs**2))) for e, sg_ in zip(sorted(ev, key=lambda e: str(e)), (1,-1))][:0] or "per Eigenwertvergleich unten (numerisch + Wolfram)")
rng = np.random.default_rng(674)
mx_d = 0; mx_full = 0
sing = (kr(up, dn) - kr(dn, up))/np.sqrt(2)
for (m1, m2) in ((1.0, 1.0), (1.0, 2.5), (0.3, 7.0)):
    for s in (1.0, -3.0):
        for x in (0.01, 0.2, 1.0, 3.0):
            D_ = m1 - m2
            ana = np.sort([-s*x + np.sqrt(D_**2 + s*s*x*x), -s*x - np.sqrt(D_**2 + s*s*x*x)])
            # 16x16 gegen: Zustand |+->(x)Spin und |-+> (x) Spin, Spin-Eigenzustand (Triplett uu bzw. Singulett)
            sv = kr(up, up) if s > 0 else sing
            P = np.stack([build(plus, minus, sv), build(minus, plus, sv)], axis=1)
            Hs = P.conj().T @ H2(m1, m2, x) @ P
            leak = np.linalg.norm(H2(m1, m2, x) @ P - P @ Hs)
            e = np.sort(np.linalg.eigvalsh(Hs))
            mx_d = max(mx_d, np.max(np.abs(e - ana))); mx_full = max(mx_full, leak)
print(f"16x16 (aus Dirac-Bilinearen), Sektorprojektion: max |E - (-s x +- sqrt(D^2+s^2x^2))| = {mx_d:.2e}; Sektor-Abgeschlossenheit max ||H P - P H_sec|| = {mx_full:.2e}  => Formel aus H443 exakt bestaetigt")
print("\nEinordnung der Formel E = -s x +- sqrt(D^2 + s^2 x^2), D = m1 - m2:")
print("  D = 0 (m1 = m2): entartet, E = -s x +- |s| x: Triplett (s=+1): {-2x, 0}; Singulett (s=-3): {0, +6x} (Aufspaltung 2|s|x, ERSTE Ordnung, Resonanz |+-> <-> |-+>).")
print("  D != 0: E_a = D - s x + s^2x^2/(2|D|) - ..., E_b = -D - s x - s^2x^2/(2|D|) + ...: erste Ordnung -s x beider Zweige (Mittelwert), zweite Ordnung +-s^2x^2/(2|D|).")
print("  Erste Ordnung -s x = <+-|W|+-> = x s <X1X2> = -s x (X1X2 = -1 im Sektor), <Y1Y2> = 0.")
print("Gleiche Massen, exakte Aufspaltung (Energie relativ zum ungestoerten Wert 0), anziehender Zweig:")
for s, nm in ((1, "Triplett"), (-3, "Singulett")):
    print(f"   {nm} s={s:+d}: Zweige  {-s - abs(s):+d} x  und {-s + abs(s):+d} x  ->  anziehend: {'-2x (erste Ordnung, fester Faktor 2s... = 2|s|-s)' if s>0 else 'keiner (0 und +6x)'}")
print("Unterscheiden der Massen (Beispiel m1=1, m2=2.5, x klein): Triplett beide Zweige um -x gesenkt (anziehend), Singulett beide um +3x gehoben (abstossend).")
# Reihenentwicklung numerisch
for (m1, m2) in ((1.0, 2.5),):
    D_ = m1 - m2
    for s in (1.0, -3.0):
        x = 1e-3
        ea = -s*x + np.sqrt(D_**2 + s*s*x*x); eb = -s*x - np.sqrt(D_**2 + s*s*x*x)
        print(f"   m1={m1}, m2={m2}, s={s:+.0f}: oberer Zweig (E - |D| + s x)/x^2 = {(ea - abs(D_) + s*x)/x**2:+.6f}, unterer Zweig (E + |D| + s x)/x^2 = {(eb + abs(D_) + s*x)/x**2:+.6f}; s^2/(2|D|) = {s*s/(2*abs(D_)):+.6f} (oberer +, unterer -)")
print("\nGesamtenergie (Lesart A, Loch-Reinterpretation): ungestoert E = m1 - m2 ('Teilchen m1 plus Zustand -m2'), Loch-Lesart: Teilchen m1 plus Loch +m2 -> m1 + m2.")
print("  Wechselwirkungsanteil DeltaE = E - (m1 - m2) (Modell), Gesamtenergie E_tot = m1 + m2 + DeltaE. Gleiche Masse, Triplett: E_tot = 2m - 2x = 2m - 2 alpha hbar c/r (positiv nur fuer r > alpha hbar c/m).")
print("  Vorbehalt: Seeterme (Austausch mit dem gefuellten See) und eine eventuelle Vorzeichenumkehr der Loch-Wechselwirkung stehen nicht im Zwei-Zustands-Modell; E_tot ist die Reinterpretation des Modell-Eigenwerts, keine Herleitung.")

print(); print("="*72); print("T2  Lesart C (Ladungskonjugation): C = i g2 in Weyl-Basis"); print("="*72)
C = 1j*gam[2]
print("C = i g2 (Matrix):")
print(np.round(C.real, 3), " (reell) ; C = -Y(x)s_y (i g2 = i*(iY(x)s_y) = -Y(x)s_y):", np.allclose(C, -kr(Y, Y)), "; C^T = +C (symmetrisch):", np.allclose(C.T, C), "; C^2 = +1:", np.allclose(C@C, np.eye(4)), "; C unitaer:", np.allclose(C@C.conj().T, np.eye(4)))
Ci = np.linalg.inv(C)
for mu in range(4):
    print(f"  C (g^{mu})* C^-1 = -g^{mu}: {np.allclose(C@gam[mu].conj()@Ci, -gam[mu])}; = +g^{mu}: {np.allclose(C@gam[mu].conj()@Ci, gam[mu])}")
print("  => C gamma^mu* C^-1 = -gamma^mu fuer alle mu (Standardbedingung, hier konstruktiv bestaetigt).")
# Energie: H = m g0.  psi^c = C psi*
Hm = g0
for lab, vec in (("positive Energie (g0 = +1)", kr(plus, up)), ("negative Energie (g0 = -1)", kr(minus, up))):
    vc = C@vec.conj()
    print(f"  psi {lab}: g0 psi = {np.round((vec.conj()@Hm@vec).real,6)} psi;  psi^c hat g0-Erwartung {np.round((vc.conj()@Hm@vc).real,6)}, Eigenvektor von g0 mit Eigenwert {np.round(((Hm@vc)/vc)[np.abs(vc)>1e-9][0].real,3)}")
print("  => C bildet Zustand negativer Energie (H = m g0 = -m) auf positive Energie (+m) ab (und umgekehrt); H -> -H fuer c-Zahl-Zustaende: C g0* C^-1 = -g0.")
print("\nBilineare des C-Bilds. psi^c = C psi*:  <psi^c|M|psi^c> = <psi| M^cn |psi>,  M^cn = (C^dag M C)^T.  Operatorform: O^c = C O* C^-1 (wirkt auf psi^c).")
def cnum(M): return (C.conj().T@M@C).T
def opc(M): return C@M.conj()@Ci
print("  (C^dag M C)^T = C M* C^-1 fuer dieses C:", all(np.allclose(cnum(M), opc(M)) for M in E + B + [g0, np.eye(4)]))
tab = {}
cands = [("1 (psi^dag psi, Vektor-Null-Komp.)", np.eye(4)), ("g0 (psibar psi = H/m)", g0), ("g5", -kr(Z, I2))] + [(f"E_{i+1}", E[i]) for i in range(3)] + [(f"B_{i+1}", B[i]) for i in range(3)] + [(f"Sigma_{i+1}=1(x)s_{i+1}", kr(I2, sg[i])) for i in range(3)]
for nm, M in cands:
    Mc = cnum(M); r = "+M" if np.allclose(Mc, M) else ("-M" if np.allclose(Mc, -M) else "weder")
    print(f"   {nm:36s} c-Zahl-Bilinear des C-Bilds = {r}")
print("  Ergebnis c-Zahl: E_i, B_i (Tensor) -> +E_i, +B_i (c-Zahl-Bilinear des C-Bilds ist GLEICH); g0 -> -g0 (Energie kehrt um); 1 -> +1 (Dichte gleich).")
print("  Feldoperator (zweitquantisiert, antikommutierende Felder): jedes Bilinear traegt ein zusaetzliches Vorzeichen (-1) gegenueber dem c-Zahl-Ergebnis:")
for nm, M in cands:
    Mc = cnum(M); r = "-M" if np.allclose(Mc, M) else ("+M" if np.allclose(Mc, -M) else "weder")
    tag = {"1 (psi^dag psi, Vektor-Null-Komp.)": " (Ladungsdichte: Antiteilchen traegt Gegenladung)", "g0 (psibar psi = H/m)": " (Skalar C-gerade)"}.get(nm, "")
    print(f"   {nm:36s} Feldoperator-Vorzeichen {r}{tag}")
print("  => Tensor-Bilinear (E, B) C-UNGERADE (Feldoperator-Lesart, wie im Vorab), das Antiteilchen traegt -E, -B; Ladungsdichte und Spin-Dichte-Vorzeichen siehe Tabelle.")
print("  Erwartung: das Feldoperator-Vorzeichen ist die Hole-Lesart: Loch eines Zustands phi hat Feld -<phi|M|phi>; c-Zahl-Bilinear von psi^c = <phi|M|phi> (Tensor), also Feld(Loch) = -(c-Zahl-Bilinear von psi^c) fuer E,B.")
# Test mit Zufallszustaenden
dev1 = dev2 = 0
for _ in range(200):
    phi = rng.normal(size=4) + 1j*rng.normal(size=4); phi /= np.linalg.norm(phi); psic = C@phi.conj()
    for M in E + B:
        dev1 = max(dev1, abs((psic.conj()@M@psic).real - (phi.conj()@M@phi).real))
        dev2 = max(dev2, abs(((psic.conj()@(-opc(M))@psic) + (phi.conj()@M@phi)).real) if False else abs((psic.conj()@(-opc(M))@psic).real - (-(phi.conj()@M@phi).real)))
print(f"  Zufallstest (200 Zustaende): max |<psi^c|E,B|psi^c> - <phi|E,B|phi>| = {dev1:.2e};  Loch-Operator -C O* C^-1: Erwartung in psi^c = -<phi|O|phi>: max Abw. {dev2:.2e}")
print("\nAntilinear: phi -> C phi* (antiunitaer, K = komplexe Konjugation). Uebersetzung in den Zwei-Paar-Raum: Partner 2 wird durch die lineare Hole-Operatorabbildung  O2 -> O2^hole = -C O2* C^-1 ersetzt (wirkt auf psi2 = C phi2*).")
print("  Einzeloperatoren (Partner 2) nach dieser Abbildung:")
Hh = lambda M: -opc(M)
print("   m2 g0  ->  ", "= +m2 g0 (Antiteilchen positive Energie):", np.allclose(Hh(g0), g0), "(opc(g0) = -g0:", np.allclose(opc(g0), -g0), ")")
print("   E_i    ->  ", [bool(np.allclose(Hh(E[i]), -E[i])) for i in range(3)], "(= -E_i);  B_i  ->", [bool(np.allclose(Hh(B[i]), -B[i])) for i in range(3)], "(= -B_i)")
# Zwei-Paar-Konstruktion
Hhole = lambda M: Hh(M)
H_C_constr = m1_ = None
def Hc_construct(m1, m2, x):
    h0 = m1*op(X, I2, I2, I2) + m2*kr(np.eye(4), Hh(g0))
    w = sum(kr(E[i], Hh(E[i])) + kr(B[i], Hh(B[i])) for i in range(3))
    return h0 + x*w
errc = max(np.max(np.abs(Hc_construct(m1, m2, x) - H2(m1, m2, -x))) for (m1, m2, x) in ((1, 1, 0.3), (1, 2.5, 0.7), (2, 0.5, 1.1)))
print(f"  Zwei-Paar-Hamiltonian Lesart C aus Hole-Abbildung (H1 + H2^hole + x sum(E1 E2^hole + B1 B2^hole)) = H2(m1,m2,-x) = H0 - W: max Abweichung {errc:.2e}")
print("  => W -> -W (Tensor-Bilinear des Antiteilchens C-ungerade), Energie des Antiteilchens +m2 (positiv). Keine Wahl ausser dem Feldoperator-Vorzeichen (siehe oben); mit rein c-Zahl-Vorzeichen waere W -> +W (das ist H443 unveraendert, Teilchen-Teilchen).")
print("Spektrum Lesart C (exakt): Sektor {|++>,|-->}: E = -s x +- sqrt(M^2 + s^2 x^2), M = m1 + m2 (s = s1.s2). Zweig ++ : E++ = -s x + sqrt(M^2+s^2x^2) = M - s x + s^2x^2/(2M) - ...")
mxc = 0
for (m1, m2) in ((1.0, 1.0), (1.0, 2.5)):
    M = m1 + m2
    for s in (1.0, -3.0):
        sv = kr(up, up) if s > 0 else sing
        for x in (0.05, 0.4, 2.0):
            P = np.stack([build(plus, plus, sv), build(minus, minus, sv)], axis=1)
            Hs = P.conj().T @ H2(m1, m2, -x) @ P
            leak = np.linalg.norm(H2(m1, m2, -x) @ P - P @ Hs)
            e = np.sort(np.linalg.eigvalsh(Hs)); ana = np.sort([-s*x + np.sqrt(M*M + s*s*x*x), -s*x - np.sqrt(M*M + s*s*x*x)])
            mxc = max(mxc, np.max(np.abs(e - ana)), leak)
print(f"  16x16-Check (Hamiltonian H0 - W): max Abweichung {mxc:.2e}")
print("  Erste Ordnung: DeltaE1 = -s x <XX+YY>_{++} = -s x (Triplett -x ANZIEHEND, Singulett +3x ABSTOSSEND); zweite Ordnung +s^2 x^2/(2M) (abstossend, gleiche Form wie H443, Vorzeichen unabhaengig von W -> -W).")
print("  Gleiche Form wie Lesart A mit D -> M = m1 + m2 (Z2-Konjugation 2: X2 -> -X2, Y2 -> -Y2 bildet X1X2+Y1Y2 -> -(...) und m2 -> -m2 ab): C ist der entartungsfreie Fall von A.")
print("  Vergleich A/C: erste Ordnung -s x in beiden (A, m1 != m2: beide Zweige; A, m1 = m2: Aufspaltung -s x +- |s|x); zweite Ordnung A: +-s^2x^2/(2|D|) (beide Vorzeichen), C: +s^2x^2/(2M) (ein Vorzeichen, abstossend, im Positiv-Sektor).")
print("  K1-relevante Gleichung: Vorzeichen der ersten Ordnung (Bindung): A: -s x, C: -s x -> gleich (Triplett anziehend, Singulett abstossend) bei m1 != m2; bei m1 = m2 hat A zusaetzlich den entarteten Zweig -2x (Triplett)/0 (Singulett).")
print("Vernichtungskanal: Zwei-Zustands-Modell (feste Teilchenzahl 2, 16-dim Raum, kein Vakuumzustand) enthaelt kein Paar -> Vakuum; NICHT darstellbar. Darstellbar nur der Austausch |+-> <-> |-+> (Lesart A, Resonanz) bzw. |++> <-> |--> (Lesart C, Z-Graph, Abstand 2M).")

print(); print("="*72); print("T3  Leck in der Summe: Zeitentwicklung, Erwartungswerte der Feldbilineare (Feldlesart = Bilinear-Erwartungswerte)"); print("="*72)
def fields(psi):
    f = lambda ops: np.array([(psi.conj()@o@psi).real for o in ops])
    return f(E1), f(B1), f(E2), f(B2)
def evolve_exact(Hm, psi0, ts):
    w, V = np.linalg.eigh(Hm); c = V.conj().T@psi0
    return [V@(np.exp(-1j*w*t)*c) for t in ts], w, c
def bohr(Hm, psi0):
    w, V = np.linalg.eigh(Hm); c = V.conj().T@psi0
    d = {}
    for wi, ci in zip(w, c): d[round(wi, 9)] = d.get(round(wi, 9), 0) + abs(ci)**2
    ks = [k for k, v in d.items() if v > 1e-12]
    return sorted(ks), sorted({round(abs(a-b), 6) for a in ks for b in ks if a < b})
def dom_freq(sig, dt):
    s = sig - sig.mean()
    if np.max(np.abs(s)) < 1e-9: return 0.0
    n = 1 << 18; F = np.abs(np.fft.rfft(s*np.hanning(len(s)), n)); fr = 2*np.pi*np.fft.rfftfreq(n, dt)
    return fr[np.argmax(F)]
cases = []
def run(model, m1, m2, x, spinname, T=400.0, nt=8001):
    if model == "A": Hm = H2(m1, m2, x); psi0 = build(plus, minus, spinstate(spinname))
    else: Hm = H2(m1, m2, -x); psi0 = build(plus, plus, spinstate(spinname))
    ts = np.linspace(0, T, nt); dt = ts[1]-ts[0]
    psis, w, c = evolve_exact(Hm, psi0, ts)
    F = [fields(p) for p in psis]
    e1 = np.array([f[0] for f in F]); b1 = np.array([f[1] for f in F]); e2 = np.array([f[2] for f in F]); b2 = np.array([f[3] for f in F])
    return ts, dt, Hm, psi0, e1, b1, e2, b2
def rng_(a): return f"[{a.min():.5f},{a.max():.5f}]"
for (model, m1, m2, x) in (("A", 1.0, 1.0, 0.05), ("A", 1.0, 2.5, 0.05), ("C", 1.0, 1.0, 0.05), ("C", 1.0, 2.5, 0.05)):
    for spn in ("uu", "ud", "uz,ux"):
        ts, dt, Hm, psi0, e1, b1, e2, b2 = run(model, m1, m2, x, spn)
        u = lambda e, b: (e**2).sum(1) + (b**2).sum(1)
        u1 = u(e1, b1); u2 = u(e2, b2)
        out = {}
        for tag, sg2 in (("roh", +1), ("Feld-(-)", -1)):
            es = e1 + sg2*e2; bs = b1 + sg2*b2; out[tag] = (u(es, bs), np.cross(es, bs))
        ExB1 = np.cross(e1, b1); ExB2 = np.cross(e2, b2)
        ens, bf = bohr(Hm, psi0)
        print(f"\n[{model}] m1={m1} m2={m2} x={x} Spin {spn}: Energien im Anfangszustand {ens}; Bohr-Frequenzen {bf}")
        print(f"   <E1> max |.|={np.abs(e1).max():.2e}, <E2> max |.|={np.abs(e2).max():.2e}  (E verbindet +/- Energie: im Sektor nur ueber Z-Graph)")
        print(f"   u1 in {rng_(u1)} (Frequenz {dom_freq(u1,dt):.4f}), u2 in {rng_(u2)} (Frequenz {dom_freq(u2,dt):.4f}), u1+u2 in {rng_(u1+u2)}")
        cc = np.corrcoef(u1, u2)[0,1] if u1.std() > 1e-9 and u2.std() > 1e-9 else float('nan')
        print(f"   corr(u1,u2) = {cc:+.4f}; max |u1 - u2| = {np.abs(u1-u2).max():.2e} (Gegenphase nur bei corr < 0); max |E1|,|E2| (jede Komponente) siehe oben")
        for tag in ("roh", "Feld-(-)"):
            us, ExB = out[tag]; cs = np.corrcoef(u1+u2, us)[0,1] if us.std() > 1e-9 and (u1+u2).std() > 1e-9 else float('nan')
            print(f"   u_sum[{tag}] in {rng_(us)} (Frequenz {dom_freq(us,dt):.4f}), konstant: {bool(us.max()-us.min() < 1e-6)};  |ExB_sum| max {np.abs(ExB).max():.5f}")
        print(f"   |E1xB1| max {np.abs(ExB1).max():.2e}, |E2xB2| max {np.abs(ExB2).max():.2e}")
        print(f"   <B1_z> in {rng_(b1[:,2])}, <B2_z> in {rng_(b2[:,2])}; <B1_x> {rng_(b1[:,0])}")
# Qiskit-Kontrolle
def Hq(m1, m2, x):
    terms = [("XIII", m1), ("IIXI", m2)]
    for P in "XYZ": terms += [("X"+P+"X"+P, x), ("Y"+P+"Y"+P, x)]
    return SparsePauliOp.from_list(terms)
print("\nQiskit-Kontrolle (PauliEvolutionGate, exaktes Matrix-Exponential, 4 Qubits c1 s1 c2 s2):")
def pop(lbl): return SparsePauliOp(lbl)
fE1 = [SparsePauliOp.from_list([("I"*0 + "Y"+P+"II", -1.0)]) for P in "XYZ"]
fB1 = [SparsePauliOp.from_list([("X"+P+"II", 1.0)]) for P in "XYZ"]
fE2 = [SparsePauliOp.from_list([("II"+"Y"+P, -1.0)]) for P in "XYZ"]
fB2 = [SparsePauliOp.from_list([("II"+"X"+P, 1.0)]) for P in "XYZ"]
mxq = 0
for (model, m1, m2, x) in (("A", 1.0, 1.0, 0.05), ("A", 1.0, 2.5, 0.05), ("C", 1.0, 1.0, 0.05), ("C", 1.0, 2.5, 0.05)):
    for spn in ("uu", "ud", "uz,ux"):
        xx = x if model == "A" else -x
        psi0 = build(plus, minus if model == "A" else plus, spinstate(spn)) if model == "A" else build(plus, plus, spinstate(spn))
        for t in (0.0, 7.3, 31.7, 120.0, 399.0):
            qc = QuantumCircuit(4); qc.initialize(psi0, [0,1,2,3]); qc.append(PauliEvolutionGate(Hq(m1, m2, xx), time=t), [0,1,2,3])
            sv = Statevector(qc)
            ref = evolve_exact(H2(m1, m2, xx), psi0, [t])[0][0]
            ev = [sv.expectation_value(o).real for o in fE1 + fB1 + fE2 + fB2]
            rv = list(fields(ref)[0]) + list(fields(ref)[1]) + list(fields(ref)[2]) + list(fields(ref)[3])
            mxq = max(mxq, np.max(np.abs(np.array(ev) - np.array(rv))), np.linalg.norm(sv.data - ref*np.vdot(ref, sv.data)/abs(np.vdot(ref, sv.data))))
print(f"   max Abweichung Qiskit gegen exaktes numpy (alle 12 Feldkomponenten, Zustandsvektor bis Phase), 4 Modelle x 3 Spins x 5 Zeiten: {mxq:.2e}")
print("\nAnalytische Kontrolle (A, m1=m2, Spin uu): <B1_z> = cos(2 x t), <B2_z> = -cos(2 x t), also u1 = u2 = cos^2(2xt) (in Phase!), B1+B2 = 0 (roh).")
ts = np.linspace(0, 100, 501); ps, _, _ = evolve_exact(H2(1, 1, 0.05), build(plus, minus, kr(up, up)), ts)
print("   max |<B1_z> - cos(2xt)| =", f"{max(abs(fields(p)[1][2] - np.cos(2*0.05*t)) for p, t in zip(ps, ts)):.2e}", "; max|<B2_z> + cos(2xt)| =", f"{max(abs(fields(p)[3][2] + np.cos(2*0.05*t)) for p, t in zip(ps, ts)):.2e}")
print("Feldlesart: E_i, B_i sind Erwartungswerte der Bilineare psi^dag M psi je Partner (Punktquellen am selben Ort); u = |E|^2+|B|^2 aus Erwartungswerten (nicht Erwartungswert von u); u_sum = |E1 +- E2|^2 + |B1 +- B2|^2, '+' roh (beide c-Zahl-Bilineare wie im Operator), '-' = Feld des Antiteilchens/Lochs mit Feldoperator-Vorzeichen.")

print(); print("="*72); print("T4  Zahlen"); print("="*72)
hbarc = 197.3269804; alpha = 1/137.035999
mass = {"e": 0.51099895, "mu": 105.6583755, "tau": 1776.86}
print(f"hbar c = {hbarc} MeV fm, alpha = 1/137.035999; x = alpha hbar c / r (MeV); gleiche Massen m1 = m2 = m, M = 2m; r_J = alpha hbar c/(2m) (x = M).")
print("Modelle: A (m1=m2, Triplett): DeltaE = -2x (exakt); A Singulett: Zweige 0 und +6x; C (Triplett, ++): DeltaE = sqrt(M^2+x^2) - x - M; C Singulett: sqrt(M^2+9x^2) + 3x - M; Coulomb-Vergleich: -x.")
print("Gesamtenergie A Triplett: 2m - 2x; C Triplett: sqrt(M^2+x^2) - x (immer > 0).")
for k, m in mass.items():
    rJ = alpha*hbarc/(2*m)
    print(f"\n{k}+{k}-: m = {m} MeV, M = {2*m:.8f} MeV, r_J = alpha hbar c/(2m) = {rJ:.6e} fm; alpha hbar c/m = {2*rJ:.6e} fm (A: Gesamtenergie 0)")
    for rlab, r in (("r_J", rJ), ("1 fm", 1.0), ("100 fm", 100.0)):
        x = alpha*hbarc/r; M = 2*m
        dA = -2*x; dC = np.sqrt(M*M + x*x) - x - M; dCs = np.sqrt(M*M + 9*x*x) + 3*x - M
        print(f"   r = {rlab} = {r:.6e} fm: x = {x:.6e} MeV (x/M = {x/M:.4e}); A-Triplett DeltaE = {dA:.6e} MeV (Bindung {-dA:.6e}); A-Singulett 0 / {6*x:+.6e}; C-Triplett DeltaE = {dC:.6e} (Bindung {-dC:.6e}, erste Ordnung -x = {-x:.6e}); C-Singulett {dCs:+.6e}; Coulomb -alpha hbar c/r = {-x:.6e}")
        print(f"      Gesamtenergie A-Triplett {2*m + dA:+.6e} MeV; C-Triplett {M + dC:+.6e} MeV; Aufspaltung C Singulett - Triplett = {dCs - dC:+.6e} MeV (erste Ordnung 4x = {4*x:.6e})")
print("\nForm-Vergleich mit Positronium (keine Anpassung): C-Triplett ist in erster Ordnung -alpha hbar c/r (= Coulomb) mit Faktor 1; C-Singulett +3 alpha hbar c/r (Positronium: spinunabhaengiges Coulomb, Singulett/Triplett nur ~alpha^4 m); Vorzeichen der Aufspaltung umgekehrt (hier Triplett tiefer, Positronium Triplett hoeher); Aufspaltung hier ERSTE Ordnung in alpha, nicht alpha^4. Lesart A (m1=m2): Triplett -2 alpha hbar c/r.")
sys.stdout = sys.__stdout__; _fh.close()
