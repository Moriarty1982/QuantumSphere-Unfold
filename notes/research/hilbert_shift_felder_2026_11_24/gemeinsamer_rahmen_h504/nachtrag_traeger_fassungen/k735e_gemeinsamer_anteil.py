"""k735e (Nachtrag zu H504): Verbindet die Rechnung von main (k735, Kanten-Woerterbuch K3 (b), Kriterium "Rest von Zeile k und Spalte k, minimiert nur ueber m")
mit der zweiten Rechnung (k735c, R6 (e), Zirkulanten im gemeinsamen Anteil). NACHTRAEGLICH, nicht blind: Die Erwartung stand vorher fest (aus k735c R6 (e)):
  F2 und F3: S, T und C alle Rest 0; F1 (wie main): nur S Rest 0.
Ergebnis (siehe k735e_out.txt): F1, F3 und F4 wie erwartet; F2 (nur U~ und Einheit, ohne T+T^2) trifft die Erwartung NICHT: T und C haben dort Rest ungleich 0.
Aufruf aus diesem Ordner: python3 k735e_gemeinsamer_anteil.py > k735e_out.txt 2> k735e_err.txt
Baustein (relativer Pfad): Aufbau-Teil von k732 (gsym_ausschluss_h501), wie in k735c, Ausgabe unterdrueckt.
Mass: B_k = L_Z(u_k) + B0, u_k = ON-Koordinaten der Kopie k (||u_k||^2 = 2/3, ||L(e_j)|| = 2, wie main). Rest_k = Euklidnorm der Eintraege von Zeile k und Spalte k
(Eintraege (k,k), (k,j), (j,k); (k,k) einmal gezaehlt), also der Eintraege ausserhalb des 2x2-Blocks der Kante gegenueber k (wie main, edge_vec).
Fassungen des gemeinsamen Anteils B0 (derselbe fuer alle drei Kopien k; "gemeinsam" = ein B0, Rest gemeinsam minimiert, dazu Rest je k mit eigenem B0):
  F0: B0 = 0;  F1: B0 = m U~ (U~ = i(T - T^2), wie main);  F2: B0 in span{U~, 1};  F3: B0 in span{1, T+T^2, U~};  F3s: wie F3 ohne die Einheit (Spur B0 = 0);
  F4: B0 beliebig hermitesch (9 reelle Parameter).
sympy: exakt (F0 bis F3s, Identitaeten); numpy: F4 und Kontrollen.
"""
import io, os, sys, math, contextlib
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
K732 = os.path.join(HERE, "..", "..", "gsym_ausschluss_h501", "k732_gsym_ausschluss_h501.py")
_src = open(K732, encoding="utf-8").read()
_cut = _src.index("# ================================================================== K0")
NS = {"__file__": os.path.abspath(K732), "__name__": "k732_aufbau"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_src[:_cut], K732, "exec"), NS)
LBAS, Lval, EXc, HS, nrm, Dd, Tn, T2n = (NS[k] for k in ("LBAS", "Lval", "EXc", "HS", "nrm", "Dd", "Tn", "T2n"))
R2, R3 = math.sqrt(2), math.sqrt(3)
np.set_printoptions(linewidth=200, precision=6, suppress=False)
ZN = "STC"
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
print("=" * 118); print("H504 Nachtrag (k735e)  Gemeinsamer Anteil B0 und Kanten-Woerterbuch  (nachtraeglich, nicht blind)"); print("=" * 118)

# ---------------------------------------------------------------- exakte S, T, C (wie k735c)
HSr = lambda A, B: sp.simplify(sp.re(sp.expand((A.H * B).trace())))
def exON(key):
    A = [EXc[key][0] / sp.sqrt(2), EXc[key][1] / sp.sqrt(6)]
    out = [M * 2 / sp.sqrt(sp.simplify((M.H * M).trace())) for M in A]
    num = np.array(out[0].evalf(30).tolist(), dtype=complex)
    s = 1 if HS(LBAS[key][0], num).real > 0 else -1
    return [sp.simplify(s * M) for M in out]
EXL = {z: exON(z) for z in ZN}
for z in ZN:
    r = max(np.abs(np.array(EXL[z][j].evalf(30).tolist(), dtype=complex) - LBAS[z][j]).max() for j in range(2))
    print(f"  Aufbau: exakte Fassung L_{z} (sympy) gegen numerisches LBAS: max Abweichung {r:.1e}")
ddx = sp.Matrix([[1 / sp.sqrt(2), 1 / sp.sqrt(6)], [-1 / sp.sqrt(2), 1 / sp.sqrt(6)], [0, -2 / sp.sqrt(6)]])      # Dd exakt
print(f"  Dd (numerisch, k732) gegen ddx (exakt): {np.abs(np.array(ddx.evalf(20).tolist(), dtype=float) - Dd).max():.1e}")
def Lex(z, o):
    u = ddx.T * sp.Matrix(o)
    return sp.simplify(u[0] * EXL[z][0] + u[1] * EXL[z][1])
I_ = sp.I
Ts = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
UT = (I_ * (Ts - Ts.T)).applyfunc(sp.simplify)       # U~ = i(T - T^2)
TT2 = Ts + Ts.T
ONE = sp.eye(3)
print(f"  Kontrolle: Ts.T = T^2: {Ts.T == Ts*Ts}; U~ numerisch gleich i(Tn - T2n): {np.abs(np.array(UT.evalf(20).tolist(), dtype=complex) - 1j*(Tn - T2n)).max():.1e}")
def opp(k): return tuple(i for i in range(3) if i != k)
def jsp(a, b):
    M = sp.zeros(3, 3); M[a, b] = I_; M[b, a] = -I_; return M
def ssp(a, b):
    M = sp.zeros(3, 3); M[a, b] = 1; M[b, a] = 1; return M
def Pisp(a):
    M = sp.zeros(3, 3); M[a, a] = 1; return M
def herm_basis():
    B = []
    for a in range(3): B.append(Pisp(a))
    for a in range(3):
        for b in range(a + 1, 3): B.append(ssp(a, b)); B.append(jsp(a, b))
    return B
FASS = {
    "F0": [],
    "F1": [UT],
    "F2": [UT, ONE],
    "F3": [ONE, TT2, UT],
    "F3s": [TT2, UT],
    "F4": herm_basis(),
}
BESCHR = {"F0": "B0 = 0", "F1": "B0 = m U~ (wie main)", "F2": "B0 in span{U~, 1}", "F3": "B0 in span{1, T+T^2, U~} (alle Zirkulanten)",
          "F3s": "B0 in span{T+T^2, U~} (Zirkulanten ohne Einheit, Spur B0 = 0)", "F4": "B0 beliebig hermitesch (9 reelle Parameter)"}

def evec(M, k):
    """Eintraege von Zeile k und Spalte k (ausserhalb des 2x2-Blocks der Kante gegenueber k) als reeller Vektor, Gewichte (1, sqrt2, sqrt2) fuer (k,k), (k,a), (k,b)."""
    a, b = opp(k); w = [1, sp.sqrt(2), sp.sqrt(2)]
    ents = [M[k, k], M[k, a], M[k, b]]
    out = []
    for wi, e in zip(w, ents):
        e = sp.expand_complex(sp.nsimplify(e) if False else e)
        out += [wi * sp.re(e), wi * sp.im(e)]
    return sp.Matrix([sp.simplify(x) for x in out])
LU = {z: [Lex(z, [1 if i == k else 0 for i in range(3)]) for k in range(3)] for z in ZN}     # L_Z(u_k) exakt

def exact_min(ys, bases):
    """min_c || y + B c || exakt; ys: Liste von Vektoren (gestapelt), bases: Liste von Listen von Vektoren (je Basismatrix gestapelt). Rueckgabe (rest, c)."""
    y = sp.Matrix.vstack(*ys)
    n = len(bases)
    if n == 0:
        return sp.simplify(sp.sqrt(sp.simplify((y.T * y)[0, 0]))), []
    B = sp.Matrix.hstack(*[sp.Matrix.vstack(*bk) for bk in bases])
    G = (B.T * B).applyfunc(sp.simplify)
    rhs = (-B.T * y).applyfunc(sp.simplify)
    sol = G.pinv() * rhs if G.rank() < n else G.LUsolve(rhs)
    sol = sol.applyfunc(sp.simplify)
    res = (y + B * sol).applyfunc(sp.simplify)
    return sp.simplify(sp.sqrt(sp.simplify((res.T * res)[0, 0]))), list(sol)

def rest_table(z, name, joint=True):
    bas = FASS[name]
    if joint:
        ys = [evec(LU[z][k], k) for k in range(3)]
        bs = [[evec(b, k) for k in range(3)] for b in bas]
        return exact_min(ys, bs)
    else:
        out = []
        for k in range(3):
            out.append(exact_min([evec(LU[z][k], k)], [[evec(b, k)] for b in bas]))
        return out

# ================================================================== K0: Kontrolle gegen main (F0, F1)
banner("A  Kontrolle gegen main (k735, K3 (b)): F0 (B0 = 0) und F1 (B0 = m U~), Rest je Kopie k, m je k frei und m gemeinsam fuer alle k (exakt, sympy)")
print("   (main: Rest(m=0) S 0.942809, T 1.217161, C 1.088662; bestes m: S +0.4714045 (= sqrt2/3), T 0, C 0; Rest S 0, T 1.217, C 1.089)")
for z in ZN:
    r0 = rest_table(z, "F0", joint=False)
    r1 = rest_table(z, "F1", joint=False)
    j1 = rest_table(z, "F1", joint=True)
    print(f"   {z}: F0 Rest je k: " + ", ".join(f"{float(sp.N(r[0], 10)):.6f}" for r in r0)
          + f" | F1 Rest je k (m je k frei): " + ", ".join(f"{float(sp.N(r[0], 10)):.6f} (m = {sp.nsimplify(r[1][0]) if r[1] else 0} = {float(sp.N(r[1][0],8)) if r[1] else 0:+.6f})" for r in r1)
          + f" | F1 gemeinsames m: Rest gesamt {float(sp.N(j1[0], 10)):.6f} (m = {sp.nsimplify(j1[1][0])} = {float(sp.N(j1[1][0],8)):+.6f})")
print("   Normierung: wie main (edge_vec, (k,k) einmal gezaehlt, ||L(e_j)|| = 2); es ist kein Normierungsfaktor zu main noetig (die Zahlen stimmen auf alle angegebenen Stellen). Mit sqrt(2) pro off-diag Eintrag ist dies dieselbe Euklidnorm der 5 Eintraege wie in main.")

# numerische Kontrolle derselben Groesse wie main (edge_vec in numpy)
def edge_vec_np(M, k):
    idx = [(k, j) for j in range(3)] + [(i, k) for i in range(3) if i != k]
    return np.array([M[i, j] for (i, j) in idx])
UTn = 1j * (Tn - T2n)
uk = [Dd.T @ np.eye(3)[k] for k in range(3)]
numchk = {}
for z in ZN:
    row = []
    for k in range(3):
        v0 = edge_vec_np(Lval(LBAS[z], uk[k]), k); v1 = edge_vec_np(UTn, k)
        A_r = np.concatenate([v1.real, v1.imag]); b_r = -np.concatenate([v0.real, v0.imag])
        mr = float(A_r @ b_r / (A_r @ A_r)); row.append(np.linalg.norm(v0 + mr * v1))
    numchk[z] = row
print("   Kontrolle (numpy, genau main edge_vec, bestes reelles m je k): " + "; ".join(f"{z}: " + ", ".join(f"{r:.6f}" for r in numchk[z]) for z in ZN))

# ================================================================== B: Tabelle F0 bis F4
banner("B  Rest von Zeile k und Spalte k von B_k = L_Z(u_k) + B0, minimiert ueber den gemeinsamen Anteil B0 (ein B0 fuer alle drei k; exakt, sympy)")
TAB = {}
for name in ("F0", "F1", "F2", "F3", "F3s", "F4"):
    print(f"\n  {name}: {BESCHR[name]}")
    for z in ZN:
        rj, cj = rest_table(z, name, joint=True)
        rk = rest_table(z, name, joint=False)
        TAB[(name, z)] = (rj, cj, rk)
        print(f"     {z}: gemeinsamer Rest (alle k, ein B0) = {rj} = {float(sp.N(rj, 12)):.6e};  Rest je k mit eigenem B0 (k = 0, 1, 2): " + ", ".join(f"{float(sp.N(r[0], 12)):.3e}" for r in rk)
              + (f";  Koeffizienten B0 (Reihenfolge der Basis): {[sp.nsimplify(c) for c in cj]}" if cj and name != "F4" else ""))
print("\n  Zusammenfassung (gemeinsamer Rest, Zahl; 0 = Zeile k und Spalte k verschwinden fuer alle drei k mit demselben B0):")
print(f"     {'':4s}" + "".join(f"{z:>14s}" for z in ZN))
for name in ("F0", "F1", "F2", "F3", "F3s", "F4"):
    print(f"     {name:4s}" + "".join(f"{float(sp.N(TAB[(name, z)][0], 12)):14.6e}" for z in ZN))

# Numerische Gegenkontrolle F4 (numpy, lstsq, ein gemeinsames hermitesches B0)
banner("C  Numerische Gegenkontrolle (numpy) fuer F2, F3, F3s, F4")
def np_joint(z, basis):
    y = np.concatenate([np.concatenate([edge_vec_np(Lval(LBAS[z], uk[k]), k).real, edge_vec_np(Lval(LBAS[z], uk[k]), k).imag]) for k in range(3)])
    if not basis: return np.linalg.norm(y)
    B = np.array([np.concatenate([np.concatenate([edge_vec_np(b, k).real, edge_vec_np(b, k).imag]) for k in range(3)]) for b in basis]).T
    c, *_ = np.linalg.lstsq(B, -y, rcond=None)
    return np.linalg.norm(y + B @ c)
hn = []
for a in range(3):
    M = np.zeros((3, 3), complex); M[a, a] = 1; hn.append(M)
for a in range(3):
    for b in range(a + 1, 3):
        M = np.zeros((3, 3), complex); M[a, b] = M[b, a] = 1; hn.append(M)
        M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; hn.append(M)
NB = {"F2": [UTn, np.eye(3, dtype=complex)], "F3": [np.eye(3, dtype=complex), Tn + T2n, UTn], "F3s": [Tn + T2n, UTn], "F4": hn}
print("     (Rest je Z; die Zahlen unterscheiden sich von der obigen Tabelle um das Rundungsniveau)")
for name, bas in NB.items():
    print(f"     {name:4s}" + "".join(f"{np_joint(z, bas):14.3e}" for z in ZN))

# ================================================================== D: exakte Identitaeten auf dem Dublett
banner("D  Auf dem Dublett (Summe_k o_k = 0): ein gemeinsamer Anteil B0 aendert die Kopplung nicht; Summe o_k Pi_k = - Summe o_k (Pi_a + Pi_b)  (exakt, sympy)")
o0, o1 = sp.symbols("o0 o1", real=True)
ovec = [o0, o1, -o0 - o1]
print(f"   Dublett: o = (o0, o1, o2) mit o2 = -o0 - o1, Summe o_k = {sp.simplify(sum(ovec))}")
B0s = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"b{i}{j}"))     # beliebige Matrix (also erst recht jede hermitesche)
print(f"   (1) Summe_k o_k B0 - 0 (B0 beliebige 3x3-Matrix mit Symbolen): {sp.simplify(sum((ok * B0s for ok in ovec), sp.zeros(3, 3)))}")
for z in ZN:
    Lo = Lex(z, ovec)
    S1 = sum((ovec[k] * LU[z][k] for k in range(3)), sp.zeros(3, 3))
    d = (Lo - S1).applyfunc(sp.simplify)
    S2 = sum((ovec[k] * (LU[z][k] + B0s) for k in range(3)), sp.zeros(3, 3))
    d2 = (Lo - S2).applyfunc(sp.simplify)
    print(f"   (2) {z}: L_Z(o) - Summe o_k L_Z(u_k) = {d.tolist()};  L_Z(o) - Summe o_k (L_Z(u_k) + B0) = {d2.tolist()}")
Sp = sum((ovec[k] * Pisp(k) for k in range(3)), sp.zeros(3, 3))
Sab = sum((ovec[k] * (Pisp(opp(k)[0]) + Pisp(opp(k)[1])) for k in range(3)), sp.zeros(3, 3))
print(f"   (3) Summe o_k Pi_k = {Sp.tolist()};  Summe o_k (Pi_a + Pi_b) = {Sab.tolist()};  Summe o_k Pi_k + Summe o_k (Pi_a + Pi_b) = {(Sp + Sab).applyfunc(sp.simplify).tolist()}")
print("       (Beweis: Pi_k + Pi_a + Pi_b = 1, also Summe o_k Pi_k = Summe o_k (1 - Pi_a - Pi_b) = (Summe o_k) 1 - Summe o_k (Pi_a + Pi_b) = - Summe o_k (Pi_a + Pi_b).)")

# ================================================================== E: Bloecke
banner("E  Bloecke von B_k in den Fassungen mit Rest 0 fuer T bzw. C: Anteile j_ab, s_ab, Pi_a, Pi_b auf der Kante (a, b) gegenueber k; Spur des Blocks")
def block(Bk, k):
    a, b = opp(k)
    x = sp.simplify(sp.re(Bk[a, b])); y = sp.simplify(sp.im(Bk[a, b]))
    return {"a,b": (a, b), "j": y, "s": x, "Pi_a": sp.simplify(sp.re(Bk[a, a])), "Pi_b": sp.simplify(sp.re(Bk[b, b])),
            "Spur": sp.simplify(sp.re(Bk[a, a] + Bk[b, b])), "Pi_a-Pi_b": sp.simplify(sp.re(Bk[a, a] - Bk[b, b]))}
for name in ("F2", "F3", "F3s", "F4"):
    for z in ZN:
        rj, cj, rk = TAB[(name, z)]
        if sp.simplify(rj) != 0:
            print(f"   {name} {z}: gemeinsamer Rest {float(sp.N(rj, 8)):.4f} ungleich 0, keine Bloecke (Zeile k und Spalte k verschwinden nicht)")
            continue
        if name == "F4" and z != "S":
            pass
        B0 = sp.zeros(3, 3)
        bas = FASS[name]
        if cj:
            for c, bm in zip(cj, bas): B0 += c * bm
        B0 = B0.applyfunc(sp.simplify)
        print(f"   {name} {z}: gemeinsamer Rest 0; B0 = {B0.tolist() if name == 'F4' else [sp.nsimplify(c) for c in cj]} (Spur B0 = {sp.simplify(B0.trace())})")
        for k in range(3):
            Bk = (LU[z][k] + B0).applyfunc(sp.simplify)
            bl = block(Bk, k)
            off = [Bk[k, j] for j in range(3)]
            print(f"       k = {k}, Kante {bl['a,b']}: j = {bl['j']}, s = {bl['s']}, Pi_a = {bl['Pi_a']}, Pi_b = {bl['Pi_b']}, Spur des Blocks = {bl['Spur']}, Pi_a - Pi_b = {bl['Pi_a-Pi_b']};  Zeile k: {[sp.simplify(e) for e in off]}")
print("   (F4 ist nicht eindeutig, wenn die Eintraege von B0 ausserhalb der Eintraege mit Index k nicht festgelegt sind; hier minimale Norm (pinv). Gezeigt wird nur, dass ein Block mit Spur ungleich 0 vorkommt oder nicht.)")

# ================================================================== F: spurfreier Block (Fassung der zweiten Rechnung)
banner("F  Kreuzprobe zu k735c R6 (Hauptfall): P_k = L_Z(u_k) hat bis auf Zirkulanten {1, T+T^2, U~} Anteil nur in span{j_ab, s_ab, Pi_a - Pi_b} der Kante gegenueber k (spurfreier Block), relativer Rest exakt")
def gs_orth(mats):
    ortho = []
    for m in mats:
        v = m
        for b, nb in ortho: v = v - (HSr(b, v) / nb) * b
        v = v.applyfunc(sp.simplify)
        nv = HSr(v, v)
        if nv != 0: ortho.append((v, nv))
    return ortho
def exact_rest(P, mats):
    orth = gs_orth(mats); pp = HSr(P, P)
    res = sp.simplify(pp - sum(HSr(b, P) ** 2 / nb for b, nb in orth))
    return sp.simplify(sp.sqrt(sp.simplify(res / pp)))
for z in ZN:
    vals = []
    for k in range(3):
        a, b = opp(k)
        vals.append(exact_rest(LU[z][k], [jsp(a, b), ssp(a, b), Pisp(a) - Pisp(b), ONE, TT2, UT]))
    vals2 = []
    for k in range(3):
        a, b = opp(k)
        vals2.append(exact_rest(LU[z][k], [jsp(a, b), ssp(a, b), Pisp(a) - Pisp(b), TT2, UT]))
    print(f"   {z}: relativer Rest, spurfreier Block (j, s, Pi_a - Pi_b) + Zirkulanten {{1, T+T^2, U~}}: {vals};  Zirkulanten ohne Einheit: {vals2}")
print("   (k735c R6 Hauptfall: S 0, T sqrt(6)/3, C sqrt(3)/3 relativ zu ||P_k||)")
print("\nEnde.")
