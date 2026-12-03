"""H408 (k636): Pruefrechnung zum Satz 'Ladung kopientreu und mit der Uhr G vertauschend sind unvereinbar'.  Erkundung (nicht blind), OHNE Urteil.
Aufruf aus diesem Ordner: python3 k636_test_h408.py > k636_out.txt   (numpy; Pfade relativ zum Skript).
Bausteine (Kopie aus ../bruecke_ladung_zeit_h407/k635_test_h407.py): Cayley-Dickson-Produkt, L, R, G, K, KGK, psi, P0, P3, P3bar, Q^L_u, Q^R_u, Q(e7)_S
(Bestandsladungen aus ../../op3_family_su2_right_action_2026_11_14.py, fs.setup()); Kopien O_k = span(e0, psi^k e_i, i=1..7), Ladungsachse u_k = psi^k e7."""
import importlib.util, io, contextlib, os
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, "..", ".."))
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
N = 16; E = np.eye(N); I16 = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def Lop(x): return np.array([mul(x, E[i]) for i in range(N)]).T
def Rop(x): return np.array([mul(E[i], x) for i in range(N)]).T
def nrm(M): return float(np.linalg.norm(M))
def comm(A, B): return A @ B - B @ A
L8 = Lop(E[8]); R8 = Rop(E[8]); G = -0.5 * L8 - R8
K = np.diag([1.0] + [-1.0] * 15); KGK = K @ G @ K
with contextlib.redirect_stdout(io.StringIO()):
    _spec = importlib.util.spec_from_file_location("fs", os.path.join(RES, "op3_family_su2_right_action_2026_11_14.py"))
    fs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(fs)
    PSI, SU3, P0, Pc, P3, P3b, Qstar_fs = fs.setup()
assert nrm(np.imag(PSI)) < 1e-14; PSI = np.real(PSI)   # psi ist reell (Drehung um 120 Grad in (e_i, e_(i+8)))
PSIi = np.linalg.inv(PSI)
def QL(u): return P0 @ (0.5 * I16 - 0.5j * Lop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
def QR(u): return P0 @ (0.5 * I16 - 0.5j * Rop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
def Q8h1(u): return 0.5 * I16 - (1j / 6) * Lop(u) - (1j / 3) * Rop(u)     # Q8 der Notiz (Hand 1)
def Q8h2(u): return 0.5 * I16 - (1j / 3) * Lop(u) - (1j / 6) * Rop(u)     # L <-> R (Hand 2)
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]
def PSIk(k): return np.linalg.matrix_power(PSI, k)
def Proj(k):                      # orthogonaler Projektor auf C (x) O_k = span(e0, psi^k e_i)
    B = np.array([E[0]] + [PSIk(k) @ E[i] for i in range(1, 8)]).T
    return B @ B.T
def axis(k): return PSIk(k) @ E[7]
e0 = E[0].astype(complex)

print("=" * 112); print("H408 (k636): Pruefrechnung Ladung kopientreu vs. Uhr G.  Python (numpy), Sedenionen 16-dim"); print("=" * 112)
print(f"Bausteine: Q_* = fs-Q_*: {nrm(QL(E[8])-Qstar_fs):.1e}; psi^3 = 1: {nrm(PSIk(3)-I16):.1e}; G antisymmetrisch: {nrm(G+G.T):.1e}; Projektoren P_k: Rang " +
      ", ".join(str(int(round(np.trace(Proj(k))))) for k in range(3)) + "; P_k^2 - P_k: " + ", ".join(f"{nrm(Proj(k)@Proj(k)-Proj(k)):.1e}" for k in range(3)))
print(f"Kopien: O_0 = span(e0..e7); O_1 = psi O_0, O_2 = psi^2 O_0; Achsen u_k = psi^k e7; e8 in O_k? Norm P_k e8 = " + ", ".join(f"{nrm(Proj(k)@E[8]):.1e}" for k in range(3)))

# ------------------------------------------------------------------ a)
print("\n##### a) G^2 und (KGK)^2 diagonal; K bildet Kern und Richtungen je in sich ab #####")
for nm, X in (("G", G), ("KGK", KGK)):
    X2 = X @ X; d = np.diag(X2)
    print(f"  {nm}^2: Abweichung von diagonal {nrm(X2-np.diag(d)):.1e}; Diagonale auf Kern {{e0, e8}}: {d[KERN]}  (-9/4 = {-9/4}); auf den 14 Richtungen: min {d[DIRS].min():.6f}, max {d[DIRS].max():.6f}  (-1/4 = {-1/4}); "
          f"Abweichung von (-9/4 | -1/4): {max(abs(d[KERN]+9/4).max(), abs(d[DIRS]+1/4).max()):.1e}")
Pk_ = np.zeros((N, N)); Pk_[KERN, KERN] = 1; Pd_ = I16 - Pk_
print(f"  K Pkern K - Pkern: {nrm(K@Pk_@K-Pk_):.1e}; K Pdir K - Pdir: {nrm(K@Pd_@K-Pd_):.1e}; [K, Pkern]: {nrm(comm(K,Pk_)):.1e}  -> K bildet Kern und Richtungen je in sich ab: {nrm(comm(K,Pk_)) < 1e-12}")
print(f"  (KGK)^2 = K G^2 K = G^2: {nrm(KGK@KGK-G@G):.1e}")
print(f"  G^2-Eigenraum -9/4 geschnitten mit C (x) O_k: Q-unabhaengig; Beitrag span(e0, e8), und P_k e8 = 0, also E_(-9/4) cap O_k = C e0 fuer k = 0,1,2: " + ", ".join(str(nrm(Proj(k)@E[8])<1e-12) for k in range(3)))

# ------------------------------------------------------------------ Varianten von Q8^(k)
def variants(k):
    """Liste (Name, Q16, Q8k) : Q16 unkomprimierter 16x16-Operator, Q8k = P_k Q16 P_k"""
    P = Proj(k); u = axis(k); Pk = PSIk(k); Pki = np.linalg.inv(Pk); out = []
    out.append(("Q8 Hand 1 direkt, 1/2 - i/6 L(u_k) - i/3 R(u_k)", Q8h1(u)))
    out.append(("Q8 Hand 2 direkt, 1/2 - i/3 L(u_k) - i/6 R(u_k)", Q8h2(u)))
    out.append(("Q8 Hand 1 psi^k-konjugiert, psi^k Q(e7)_S psi^-k", Pk @ Q8h1(E[7]) @ Pki))
    out.append(("Q8 Hand 2 psi^k-konjugiert, psi^k Q'(e7)_S psi^-k", Pk @ Q8h2(E[7]) @ Pki))
    out.append(("Q^L-Familie psi^k Q^L_e7 psi^-k", Pk @ QL(E[7]) @ Pki))
    out.append(("Q^R-Familie psi^k Q^R_e7 psi^-k", Pk @ QR(E[7]) @ Pki))
    return [(n, Q, P @ Q @ P) for n, Q in out]

# ------------------------------------------------------------------ b)
print("\n##### b) Q8^(k) laesst C*1 nicht invariant (Norm der Mischung |(1-|1><1|) Q8 e0|; Leck |(1-P_k) Q e0| des unkomprimierten Operators) #####")
MIX = {}
for k in range(3):
    print(f"  Kopie O_{k}  (u_k = psi^{k} e7, Achsenkomponenten (e7, e15) = ({axis(k)[7]:+.4f}, {axis(k)[15]:+.4f}), Achse in O_k: {nrm(Proj(k)@axis(k)-axis(k)) < 1e-12}):")
    for nm, Q, Q8 in variants(k):
        v = Q8 @ e0; mix = nrm(v - (e0.conj() @ v) * e0); leak = nrm((I16 - Proj(k)) @ Q @ e0); leak_all = nrm((I16 - Proj(k)) @ Q @ Proj(k))
        MIX[(k, nm)] = mix
        print(f"    {nm}: Mischung {mix:.6f}; <e0|Q8|e0> = {(e0.conj()@v).real:.4f}; Leck |(1-P_k)Q e0| = {leak:.1e}, |(1-P_k)Q P_k| = {leak_all:.1e}")

# ------------------------------------------------------------------ c)
def system(X, k, Q8):
    """Unbekannt Q (16x16 komplex, zeilenweise vec).  Zeilen: [Q,X]=0 ; [Q,P_k]=0 ; P_k Q P_k = Q8."""
    P = Proj(k); I = np.eye(N)
    def cm(A): return np.kron(I, A.T) - np.kron(A, I)          # vec(QA - AQ) = (I (x) A^T - A (x) I) vec(Q)
    M = np.vstack([cm(X), cm(P), np.kron(P, P.T)]).astype(complex)
    b = np.concatenate([np.zeros(N * N), np.zeros(N * N), Q8.reshape(-1)]).astype(complex)
    return M, b
def solve(X, k, Q8):
    M, b = system(X, k, Q8)
    x, *_ = np.linalg.lstsq(M, b, rcond=None)
    sv = np.linalg.svd(M, compute_uv=False); rM = int(np.sum(sv > 1e-9))
    sa = np.linalg.svd(np.column_stack([M, b]), compute_uv=False); rA = int(np.sum(sa > 1e-9))
    return nrm(M @ x - b), rM, rA, nrm(Q8), x.reshape(N, N)
print("\n##### c) Lineares Machbarkeitsproblem: [Q,X] = 0, [Q,P_k] = 0, P_k Q P_k = Q8^(k), Q auf C (x) S (16x16 komplex, 256 Unbekannte) #####")
print("  Kleinste-Quadrate-Rest |M x - b|; Rang M und Rang [M|b] (Schwelle 1e-9): Rang [M|b] > Rang M  <=>  keine Loesung.")
RESID = {}
for xn, X in (("G", G), ("KGK", KGK)):
    print(f"\n  --- Vertauschen mit X = {xn} ---")
    for k in range(3):
        for nm, Q, Q8 in variants(k):
            r, rM, rA, nq, _ = solve(X, k, Q8); RESID[(xn, k, nm)] = r
            print(f"    O_{k}, {nm}: Rest {r:.6f} (|Q8| = {nq:.4f}); Rang M = {rM}, Rang [M|b] = {rA}; Loesung existiert: {r < 1e-9}")
print("\n  --- Kontrolle: Vertauschen mit I = R(e8) statt G (Zeit-Einheit, I^2 = -1) ---")
for k in range(3):
    for nm, Q, Q8 in variants(k):
        r, rM, rA, nq, Qs = solve(R8, k, Q8); RESID[("I", k, nm)] = r
        ok = nrm(comm(Qs, R8)) + nrm(comm(Qs, Proj(k))) + nrm(Proj(k) @ Qs @ Proj(k) - Q8)
        print(f"    O_{k}, {nm}: Rest {r:.1e}; Rang M = {rM}, Rang [M|b] = {rA}; Loesung existiert: {r < 1e-9}; Gegenprobe der Loesung (Summe der drei Kommutator-/Gleichungsreste): {ok:.1e}")
print(f"\n  Zusammenfassung c): kleinster Rest bei X = G: {min(v for k_, v in RESID.items() if k_[0]=='G'):.6f}; bei X = KGK: {min(v for k_, v in RESID.items() if k_[0]=='KGK'):.6f}; "
      f"groesster Rest bei X = I = R(e8): {max(v for k_, v in RESID.items() if k_[0]=='I'):.1e}")
print(f"  Kleinste Mischung aus b) ueber alle Faelle: {min(MIX.values()):.6f}; (analytisch: |Q8 e0 - <e0|Q8|e0> e0| = |(1/2) u_k| = 0.5 fuer die direkten Varianten)")

# ------------------------------------------------------------------ d)
print("\n##### d) Kontrolle: Achse e8 vertauscht mit G (und mit KGK) #####")
for nm, Q in (("Q_* = Q^L_e8", QL(E[8])), ("Q^R_e8", QR(E[8]))):
    print(f"  {nm}: |[Q,G]| = {nrm(comm(Q,G)):.1e}; |[Q,KGK]| = {nrm(comm(Q,KGK)):.1e}; Q e0 = {np.round((Q@e0)[[0,8]],4)} in span(e0,e8) (Kern): {nrm((Q@e0)[DIRS])<1e-12}")
for nm, Q in (("Q^L_e7 (Kopienachse)", QL(E[7])), ("Q^R_e7", QR(E[7])), ("Q^L_e15", QL(E[15]))):
    print(f"  zum Vergleich {nm}: |[Q,G]| = {nrm(comm(Q,G)):.4f}; |[Q,KGK]| = {nrm(comm(Q,KGK)):.4f}")
print("Ende k636.")
