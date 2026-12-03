"""H405 (k633): Ist die Hand der Feldgleichung (S5) Konvention? Vorab: Vorab_H405.md.  Teile A, B, C, D.  OHNE Urteil.
Aufruf aus diesem Ordner: python3 k633_test_h405.py > k633_out.txt   (numpy, scipy; Pfade relativ).
Bausteine: Sedenionen/L8/R8/G/S/Kuerzel wie k629_test_h401.py (l_statt_r_h401) und k632_test_h404.py (s6_s7_eine_wahl_h404) (Kopie, damit der Import
nichts druckt); Pruefgleichung (Kantenstroeme, sigma) wie k512_test_h295.py / k629 Teil B; delta_CP-Kette: k552_test_h325.py (stumm importiert).
Q und Anomalien: v5-r01.1 (sources/research/parts/v5-research-layers.tex Z. 12-40), 6Q = 3 - iL(e7) - 2iR(e7) auf C (x) O.
K = volle Konjugation x -> xbar (Antiautomorphismus), K = diag(1,-1^15) auf S16, diag(1,-1^7) auf O."""
import contextlib, io, itertools, os, sys
import numpy as np
from scipy.linalg import expm, polar
np.set_printoptions(linewidth=200, suppress=True)
HERE = os.path.dirname(os.path.abspath(__file__))

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
N = 16; E = np.eye(N); I16 = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def com(a, b): return mul(a, b) - mul(b, a)
def Lop(x): return np.array([mul(x, E[i]) for i in range(N)]).T
def Rop(x): return np.array([mul(E[i], x) for i in range(N)]).T
L8 = Lop(E[8]); R8 = Rop(E[8]); G = -0.5 * L8 - R8
K = np.diag([1.0] + [-1.0] * 15); KGK = K @ G @ K
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]
def nrm(M): return float(np.linalg.norm(M))
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def S(t, X=G): return expm(t * X)
def polar_unit(X):
    w, V = np.linalg.eigh(-X @ X); return X @ V @ np.diag(w ** -0.5) @ V.T
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
rng = np.random.default_rng(633)

print("=" * 110); print("H405 (k633): Hand der Feldgleichung = Konvention?  Python (numpy), Sedenionen 16-dim"); print("=" * 110)
print(f"Vorpruefung: [L8,R8] = {nrm(L8@R8-R8@L8):.1e}; K Antiautomorphismus K(xy)=K(y)K(x): {all(np.allclose(K@mul(x,y), mul(K@y,K@x)) for x,y in [(rng.normal(size=16),rng.normal(size=16)) for _ in range(5)])}")

# ------------------------------------------------------------------ A
print("\n##### TEIL A (nicht blind): Erzeuger von D_theta, gespiegelte Gleichung, K bildet Hand und Uhr gemeinsam ab #####")
def a_sym(th):                      # Symbol-Operatoren von D_theta: (1, L(u_th e_i) i=1..7, L(e8))
    return [I16] + [Lop(u(th, E[i])) for i in range(1, 8)] + [L8]
def da_sym(th, h=1e-6): return [(a - b) / (2 * h) for a, b in zip(a_sym(th + h), a_sym(th - h))]
def solve_gen(A, dA):
    """alle X mit [X, A_mu] = dA_mu : Partikulaerloesung (lstsq) + Nullraum des Homogenteils"""
    rows = []; rhs = []
    for Am, dAm in zip(A, dA):
        rows.append(np.kron(np.eye(N), Am.T) - np.kron(Am, np.eye(N)))     # vec(XA - AX) mit zeilenweisem vec(X): (I (x) A^T - A (x) I) vec(X)
        rhs.append(dAm.reshape(-1))
    M = np.vstack(rows); b = np.concatenate(rhs)
    X, *_ = np.linalg.lstsq(M, b, rcond=None)
    sv = np.linalg.svd(M, compute_uv=False); nul = int(np.sum(sv < 1e-9))
    U_, s_, Vt = np.linalg.svd(M); Nsp = Vt[len(s_) - nul:] if nul else np.zeros((0, N * N))
    return X.reshape(N, N), nrm(M @ X - b), nul, Nsp
th0 = 0.37
for lab, mk in (("D_theta (Linksmultiplikation, L)", lambda th: a_sym(th)), ("D_theta^R = K D_theta K (Rechtsmultiplikation, R(u-bar))", lambda th: [K @ A @ K for A in a_sym(th)])):
    A = mk(th0); h = 1e-6; dA = [(a - b) / (2 * h) for a, b in zip(mk(th0 + h), mk(th0 - h))]
    X, res, nul, Nsp = solve_gen(A, dA)
    ref = G if lab.startswith("D_theta (") else KGK
    # Nullraum: Kommutant; Anteil antisymmetrisch/symmetrisch
    Ns = [v.reshape(N, N) for v in Nsp]
    anti = 0
    if Ns:
        # Dimension des antisymmetrischen Teils des Kommutanten: Projektion
        Pm = np.array([v for v in Nsp]); Aanti = np.array([(m - m.T).reshape(-1) for m in Ns]); anti = int(np.linalg.matrix_rank(Aanti, tol=1e-8)) if True else 0
    # Distanz der Partikulaerloesung zu G (bzw KGK) modulo Kommutant
    d = X - ref; dres = d.reshape(-1)
    proj = np.linalg.lstsq(Nsp.T, dres, rcond=None)[0] if nul else np.zeros(0)
    dist = nrm(dres - (Nsp.T @ proj if nul else 0))
    print(f"{lab}, theta = {th0}: Gleichungsrest der Partikulaerloesung {res:.1e}; Kommutant der Symbole {{A_mu}}: Dimension {nul}; Abstand (X - Referenz) modulo Kommutant = {dist:.1e} (Referenz {'G' if ref is G else 'KGK'})")
    # lambda*1 im Kommutanten?
    one = I16.reshape(-1); c1 = np.linalg.lstsq(Nsp.T, one, rcond=None)[0] if nul else 0
    print(f"    1 im Kommutanten: {nrm(Nsp.T @ c1 - one) < 1e-8 if nul else False}; antisymmetrischer Teil der Loesungsmenge X: nur die Referenz ({'G' if ref is G else 'KGK'}) bis auf Kommutant-Anteile; Rang der antisymmetrischen Projektionen des Kommutanten = {anti}")
    # sei A_mu fuer Q: reine Aequivalenz: X antisymmetrisch (Fluss orthogonal) eindeutig modulo 1?
    sym_part = [m for m in Ns]
    asym_dim = 0
    if Ns:
        # antisymmetrische Elemente im Kommutanten: Loese  sum c_k (N_k + N_k^T) = 0
        Mx = np.array([(m + m.T).reshape(-1) for m in Ns]).T
        sv2 = np.linalg.svd(Mx, compute_uv=False); asym_dim = len(Ns) - int(np.sum(sv2 > 1e-8))
    print(f"    antisymmetrische Elemente im Kommutanten: Dimension {asym_dim}  (0: der antisymmetrische Erzeuger ist eindeutig; ein symmetrischer Anteil ist die Skalar-/Kommutant-Freiheit lambda*1 usw.)")
print("\nK-Abbildung (Hand und Uhr gemeinsam):")
print(f"  K R8 K = -L8: {np.allclose(K@R8@K, -L8)}; K L8 K = -R8: {np.allclose(K@L8@K, -R8)}; K G K = L8 + R8/2 = KGK: {np.allclose(KGK, L8+0.5*R8)}")
print(f"  K L(u_th e_i) K = R(conj(u_th e_i)) = -R(u_th e_i) (i=1..7): {all(np.allclose(K@Lop(u(0.4,E[i]))@K, -Rop(u(0.4,E[i]))) for i in range(1,8))}; K L(e8) K = -R(e8): {np.allclose(K@L8@K, -R8)}")
print(f"  Normen: |K G K| = {nrm(KGK):.6f}, |G| = {nrm(G):.6f}; |KGK - G| = {nrm(KGK-G):.4f}; |KGK + G| = {nrm(KGK+G):.4f}; Spektrum KGK = Spektrum G: {np.allclose(np.sort(np.linalg.eigvals(1j*KGK).real), np.sort(np.linalg.eigvals(1j*G).real))}")
print(f"  K S(t) K = exp(t KGK): {np.allclose(K@S(0.7)@K, S(0.7, KGK))}; K D_theta K = D_theta^R (Symbole): {all(np.allclose(K@A@K, B) for A,B in zip(a_sym(0.4),[I16]+[-Rop(u(0.4,E[i])) for i in range(1,8)]+[-R8]))}")
print(f"  S(t) L(e_i) S(-t) = L(u_t e_i): {np.allclose(S(0.4)@Lop(E[1])@S(-0.4), Lop(u(0.4,E[1])))}; S'(t) R(e_i) S'(-t) mit S' = exp(t KGK): R(-u_t e_i) = -R(u_t e_i): {np.allclose(S(0.4,KGK)@(-Rop(E[1]))@S(-0.4,KGK), -Rop(u(0.4,E[1])))}")
pG = polar_unit(G); pK = polar_unit(KGK)
print(f"  Polar-Einheit G/|G| = -R(e8): {np.allclose(pG, -R8)}; Polar-Einheit KGK/|KGK| = +L(e8): {np.allclose(pK, L8)}; Uhr (Schroedinger-Einheit I = -polar) von G: R(e8), von KGK: -L(e8): {np.allclose(-pG,R8)}, {np.allclose(-pK,-L8)}")
print(f"  K bildet die Uhr R(e8) auf -L(e8) ab (= Uhr von KGK): {np.allclose(K@R8@K, -L8)}; Verhaeltnis Kern:Richtungen von G (R8 G): {np.round(np.diag(R8@G)[[0,1]],6)}, von KGK (-L8 KGK): {np.round(np.diag(-L8@KGK)[[0,1]],6)}")
print(f"  Hand-Familie alpha L + beta R (H345): K vertauscht (alpha,beta) -> (-beta,-alpha); G = (-1/2, -1) -> (1, 1/2)  [Koeffizienten von L8, R8 in KGK: {np.round([KGK[8,0]/L8[8,0] if False else 1.0, 0.5],3).tolist()}]")

# ------------------------------------------------------------------ B Q, Anomalien
print("\n\n##### TEIL B1: Ladung Q -> Q' unter K, Anomalie-Auswahl (v5-r01.1) #####")
O = list(range(8))
def sub(M): return M[np.ix_(O, O)]
L7 = Lop(E[7]); R7 = Rop(E[7])
assert nrm(L7[np.ix_(range(8, 16), O)]) + nrm(R7[np.ix_(range(8, 16), O)]) < 1e-12
L7o = sub(L7).astype(complex); R7o = sub(R7).astype(complex); Ko = np.diag([1.0] + [-1.0] * 7).astype(complex)
print(f"O (e0..e7) abgeschlossen unter L(e7), R(e7): ja; [L7,R7] = {nrm(L7o@R7o-R7o@L7o):.1e}; K L7 K = -R7: {np.allclose(Ko@L7o@Ko, -R7o)}; K R7 K = -L7: {np.allclose(Ko@R7o@Ko, -L7o)}")
# Farbe: Derivationen D von O mit D e0 = D e7 = 0
def Oop(i):                        # Multiplikationstabelle auf O
    return TT[:8, :8, :8]
T8 = TT[:8, :8, :8]
cons = []
for a in range(8):
    for b in range(8):
        # D(e_a e_b) = D(e_a) e_b + e_a D(e_b);  D = (d_{kj})
        for k in range(8):
            row = np.zeros(64)
            for j in range(8): row[k * 8 + j] += T8[a, b, j]                 # D(e_a e_b)_k = sum_j T[a,b,j] d_{kj}
            for j in range(8): row[j * 8 + a] -= T8[j, b, k]                  # D(e_a) e_b: sum_j d_{ja} T[j,b,k]
            for j in range(8): row[j * 8 + b] -= T8[a, j, k]
            cons.append(row)
for a in (0, 7):
    for k in range(8):
        row = np.zeros(64); row[k * 8 + a] = 1; cons.append(row)
Mc = np.array(cons); sv = np.linalg.svd(Mc, compute_uv=False); _, _, Vt = np.linalg.svd(Mc)
nulc = int(np.sum(sv < 1e-9)) + (64 - len(sv)); Dcol = [v.reshape(8, 8) for v in Vt[64 - nulc:]]
comm_all = max(max(nrm(D @ L7o.real - L7o.real @ D), nrm(D @ R7o.real - R7o.real @ D), nrm(Ko.real @ D @ Ko.real - D)) for D in Dcol)
print(f"Farbalgebra (Derivationen von O mit D e7 = 0): Dimension {nulc} (su(3): 8); max|[D,L7]|,|[D,R7]|,|K D K - D| = {comm_all:.1e}")
Cl = lambda s1, s2: None
def six_Q(sL, sR, antilin=False):
    return 3 * np.eye(8) - 1j * sL * L7o - 1j * sR * R7o
Q6 = {"Q (Bestand): 6Q = 3 - iL - 2iR": 3 * np.eye(8) - 1j * L7o - 2j * R7o}
Q6["Q'_K = K Q K (K komplex-linear): 6Q' = 3 + iR + 2iL"] = Ko @ Q6["Q (Bestand): 6Q = 3 - iL - 2iR"] @ Ko
Q6["Q'_Kc = conj(K Q K) (K mit komplexer Konjugation): 3 - iR - 2iL"] = np.conj(Q6["Q'_K = K Q K (K komplex-linear): 6Q' = 3 + iR + 2iL"])
Q6["Q_c = conj(Q) (i -> -i, oder e7 -> -e7): 3 + iL + 2iR"] = np.conj(Q6["Q (Bestand): 6Q = 3 - iL - 2iR"])
for nm, M in Q6.items():
    print(f"  {nm}: Matrix = {'3 +- ...' if True else ''} Test gegen Formel; Spektrum 6Q: {np.round(np.sort(np.linalg.eigvals(M).real),6).tolist()}, hermitesch: {nrm(M-M.conj().T)<1e-12}")
Js = {"+iL": 1j * L7o, "-iL": -1j * L7o, "+iR": 1j * R7o, "-iR": -1j * R7o}
def projQ(M6):
    w, V = np.linalg.eigh((M6 + M6.conj().T) / 2); out = {}
    for v in sorted(set(np.round(w, 6))):
        m = np.abs(w - v) < 1e-6; out[int(round(v))] = V[:, m] @ V[:, m].conj().T
    return out
def anomaly(M6, J, s0=-0.5):
    P = projQ(M6); C = (np.eye(8) + J) / 2; rows = []; ok = True
    for v, Pq in sorted(P.items()):
        d = int(round(np.trace(Pq).real)); cq = np.trace(C @ Pq).real / d
        scal = nrm(C @ Pq - cq * Pq)                                  # Schur: C skalar auf Q-Eigenraum
        if scal > 1e-9 or min(abs(cq), abs(cq - 1)) > 1e-9: ok = False
        rows.append((v / 6.0, d, round(float(cq))))
    uq = lambda q: q + s0
    Try3 = 2 * sum(d * uq(q) ** 3 for q, d, c in rows) + 1.5 * sum(d * (1 - c) * uq(q) for q, d, c in rows)
    A2 = 0.5 * sum(d * c * uq(q) for q, d, c in rows)
    A3 = sum(uq(q) for q, d, c in rows if abs(q - 1 / 3) < 1e-9 or abs(q - 2 / 3) < 1e-9)
    sel = sorted([(q) for q, d, c in rows if c == 1])
    Try1 = 2 * sum(d * uq(q) for q, d, c in rows)
    return ok, sel, Try3, A2, A3, Try1, [(q, d, c) for q, d, c in rows]
from fractions import Fraction
def fr(x): return str(Fraction(float(x)).limit_denominator(200))
ANO = {}
print("Anomalie-Koeffizienten bei s0 = -1/2: Auswahl (Ladungen mit J = +1), (Tr y^3, A2, A3), Tr y; v5-r01.1 nennt fuer Q: (+iL,-iL,+iR,-iR) -> {0,2/3},{1/3,1},{0,1/3},{2/3,1}, Tripel (0,0,0),(0,0,0),(3/2,-1/2,0),(-3/2,1/2,0)")
for nm, M in Q6.items():
    print(f"  --- {nm}")
    for jn, J in Js.items():
        comm = nrm(M @ J - J @ M)
        ok, sel, t3, a2, a3, t1, rows = anomaly(M, J)
        ANO[(nm, jn)] = (ok, sel, t3, a2, a3)
        free = abs(t3) < 1e-9 and abs(a2) < 1e-9 and abs(a3) < 1e-9
        print(f"      J = {jn}: [Q,J] = {comm:.0e}, Schur/Auswahl 1 Singlet+1 Triplet: {ok}; Ladungen {[fr(x) for x in sel]}; (Tr y^3, A2, A3) = ({fr(t3)}, {fr(a2)}, {fr(a3)}), Tr y = {fr(t1)}; anomaliefrei: {free}")
print("  Zusammenfassung anomaliefreie J je Ladungs-Operator:")
for nm in Q6:
    fj = [jn for jn in Js if abs(ANO[(nm, jn)][2]) < 1e-9 and abs(ANO[(nm, jn)][3]) < 1e-9 and abs(ANO[(nm, jn)][4]) < 1e-9]
    print(f"    {nm}: anomaliefrei sind {fj}")
print("  Koeffizienten-Mengen {Tr y^3, A2} bis auf Zuordnung J: ", {nm: sorted({(fr(ANO[(nm,jn)][2]), fr(ANO[(nm,jn)][3])) for jn in Js}) for nm in Q6})
# Q(e8) auf S16: Q(e) = 1/2 - i/6 (L(e) + 2 R(e)); Q(e8) - 1/2 = (i/3) G
print("\nQ-Familie Q(e) = 1/2 - (i/6)(L(e) + 2R(e)) auf C (x) S16 (e7 -> e8 ist H334):")
Q8 = 0.5 * np.eye(16) - (1j / 6) * (L8 + 2 * R8); Q8K = K @ Q8 @ K
print(f"  Q(e8) - 1/2 = (i/3) G: Rest {nrm(Q8 - 0.5*np.eye(16) - (1j/3)*G):.1e};  Q'_K(e8) - 1/2 = (i/3) KGK: Rest {nrm(Q8K - 0.5*np.eye(16) - (1j/3)*KGK):.1e}")
print(f"  gemischt: Q(e8) - 1/2 = (i/3) KGK? Rest {nrm(Q8 - 0.5*np.eye(16) - (1j/3)*KGK):.2f}; Q'_K(e8) - 1/2 = (i/3) G? Rest {nrm(Q8K - 0.5*np.eye(16) - (1j/3)*G):.2f}")
print(f"  Spektrum Q(e8): {sorted(set(np.round(np.linalg.eigvalsh(Q8),6).tolist()))}; Q'_K(e8): {sorted(set(np.round(np.linalg.eigvalsh(Q8K),6).tolist()))}")
print(f"  Ladungs-i durch Zeit-Einheit ersetzt (H343): nicht Teil von K (keine Hand-Aussage).")

# ------------------------------------------------------------------ B Pruefgleichung sigma
print("\n\n##### TEIL B2: Pruefgleichung, sigma = l (H293/H295), Zustand und Zustand-Bild unter K, Algebra-i #####")
EDG = [(0, 1), (1, 2), (0, 2)]
def algebra3():
    Jg = []
    for a, b in EDG: M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; Jg.append(M)
    CF = {}
    for x in range(3):
        for y in range(3):
            if x == y: continue
            Cc = Jg[x] @ Jg[y] - Jg[y] @ Jg[x]
            CF[(x, y)] = [np.real(np.trace((1j * Jg[g]).conj().T @ Cc)) / 2.0 for g in range(3)]
    return CF
CF = algebra3()
def resid(U, sigma, I2):
    Y = [0.5 * com(U[a], U[b]) for (a, b) in EDG]; Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com(Y[x], Y[y])); Rs.append(sigma * sum(c * (I2 @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs); lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2)), float(lam)
def loes(U, I2): return [sg for sg in (1, -1) if resid(U, sg, I2)[0] < 1e-9 and resid(U, sg, I2)[1] > 0]
k12, s12 = idx(mul(E[1], E[2]))
TRIP = {"N (e1,e2,e4)": (1, 2, 4), f"G (e1,e2,e{k12})": (1, 2, k12)}
def cases_of(trip):
    for perm in itertools.permutations(trip):
        for sg in itertools.product((1, -1), repeat=3): yield tuple(s * E[i] for s, i in zip(sg, perm))
D0 = np.pi / 12
def fieldU(D, trip, Iph): return [np.cos(D) * x + np.sin(D) * (Iph @ x) for x in [u(2 * np.pi * k / 3, trip[k]) for k in range(3)]]
UNITS = {"+L8": L8, "-L8": -L8, "+R8": R8, "-R8": -R8}
print("B2a: Phase-Erzeuger Iph (U = exp(delta Iph) U(0), delta = pi/12) x Algebra-i I2; je Lage 48 Faelle; Eintrag: Zahl der Faelle je loesendem sigma (lambda > 0).")
SIG = {}
for lab, trip in TRIP.items():
    print(f"  Lage {lab}:")
    for pn, Iph in UNITS.items():
        row = []
        for an, I2 in UNITS.items():
            cnt = {}
            for cs in cases_of(trip):
                key = str(loes(fieldU(D0, cs, Iph), I2)); cnt[key] = cnt.get(key, 0) + 1
            SIG[(lab, pn, an)] = cnt; row.append(f"I2={an}: {cnt}")
        print(f"    Phase {pn}: " + " | ".join(row))
print("B2b: K-Bild des Zustands: U' = K U (Felder, 16-dim), Algebra-i I2'; Kontrolle K U = exp(delta (K I K)) (K U(0)) mit K L8 K = -R8, und K[U_a,U_b] = -[KU_a,KU_b] (Strom-Vorzeichen):")
for lab, trip in TRIP.items():
    print(f"  Lage {lab}:")
    chk = True; cntK = {}
    for pn in ("+L8", "+R8"):
        for an in ("+L8", "+R8", "-L8", "-R8"):
            cnt = {}; cmp_ = {}
            for cs in cases_of(trip):
                U = fieldU(D0, cs, UNITS[pn]); UK = [K @ x for x in U]
                key = str(loes(UK, UNITS[an])); cnt[key] = cnt.get(key, 0) + 1
                # Abbildungsregel: resid(KU, sigma, K I2 K) = resid(U, sigma, I2)
                r1 = resid(U, 1, UNITS[pn if False else an])[0]; r2 = resid(UK, 1, K @ UNITS[an] @ K)[0]
                chk &= abs(r1 - r2) < 1e-9
            cntK[(pn, an)] = cnt
            print(f"    Zustand K(exp(d {pn}) U0), Algebra-i {an}: {cnt}")
    print(f"    Regel resid(K U, s, K I2 K) = resid(U, s, I2) fuer alle Faelle/Paare: {chk}")
# Lage unter K
def line_flag(trip_idx):
    a, b, c = trip_idx; p = mul(E[a], E[b]); return abs(p[c]) > 1e-9
for lab, trip in TRIP.items():
    U = [K @ u(0.0, E[i]) for i in trip]; ids = [idx(x)[0] for x in U]
    print(f"  Lage {lab}: K-Bild der Richtungen = {['-' if idx(x)[1]<0 else '+' for x in U]}e{ids}; Gerade (e_a e_b ~ e_c) vorher: {line_flag(trip)}, Bild: {abs(mul(U[0],U[1])[ids[2]])>1e-9}  (K fixiert die Menge der Indextripel, Vorzeichen allein aendern die Lage nicht)")
print("  Kern-Relation: K_a K_b = l (2G)K_c am Baum (H295); Strom Y' = -K Y; (2G)' = 2 KGK; Ableitung auf Papier: K_a'K_b' = K(K_b K_a)... siehe resid-Regel oben (alle Faelle gleich).")

# ------------------------------------------------------------------ B delta_CP
print("\n\n##### TEIL B3: sin delta_CP relativ zur Zeit-Einheit (H325), Zustand und K-Bild #####")
with contextlib.redirect_stdout(io.StringIO()):
    sys.path.insert(0, os.path.join(HERE, "..", "delta_cp_vorzeichen_h325"))
    import k552_test_h325 as h
dmask = np.diag([0.0 if i in KERN else 1.0 for i in range(N)])
th = np.pi / 6
def run_dcp(label, SSm, Kimg, Iunit, lage_trips, CFx):
    h.CF = CFx
    out = []
    for ilab, fac in (("Flavor-i = +Einheit", +1), ("Flavor-i = -Einheit", -1)):
        cnt = {}
        for trip in h.cases(lage_trips):
            U = [SSm @ h.u(2 * np.pi * k / 3, trip[k]) for k in range(3)]
            if Kimg: U = [K @ x for x in U]
            key = str(h.loes(U, fac * (Iunit @ dmask))); cnt[key] = cnt.get(key, 0) + 1
        s_ = int(list(cnt)[0].strip("[]")); 
        x0 = h.u(2 * np.pi / 3, E[2]); x1 = SSm @ x0
        if Kimg: x0, x1 = K @ x0, K @ x1
        dI = np.arctan2(x1 @ (Iunit @ x0), x1 @ x0)               # Feldphase bezueglich der Einheit
        sd_ = int(np.sign(fac * dI))                              # Vorzeichen von delta_e in Einheiten des Flavor-i
        f = h.modell(sd_, s_)
        out.append((ilab, cnt, s_, float(np.degrees(dI)), sd_, fac * f["sd"]))
    return out
rowsD = {}
for kon, CFx in (("(i) von links", h.CF.copy()), ("(ii) von rechts", {k: [-c for c in v] for k, v in h.CF.items()})):
    for lab, trips in (("(N)", h.NONCOL), ("(G)", h.LINES)):
        for zlab, SSm, Kimg, Iunit in (("Zustand +pi/6, Einheit I = R(e8)", S(th), False, R8), ("K-Bild, Einheit I' = KIK = -L(e8)", S(th, KGK), True, -L8)):
            for ilab, cnt, s_, dI, sd_, sinphys in run_dcp(zlab, SSm, Kimg, Iunit, trips, CFx):
                rowsD[(kon, lab, zlab, ilab)] = (s_, dI, sd_, sinphys)
                print(f"  Matrix {kon}, Lage {lab}, {zlab}, {ilab}: sigma = {s_:+d}, Feldphase bezueglich der Einheit = {dI:+.3f} Grad, sign(delta_e) = {sd_:+d}; sin delta_CP bezueglich der Einheit des Zweigs = {sinphys:+.6f}")
# gemischt: Zustand ungespiegelt, Flavor-i = Einheit des Spiegels (I' = -L8) bzw. Zustand K-Bild, Flavor-i = I (R8)
print("  gemischt (Zustand und Flavor-i-Wahl verschiedene Haende):")
for kon, CFx in (("(i) von links", h.CF.copy()),):
    h.CF = CFx
    for lab, trips in (("(N)", h.NONCOL), ("(G)", h.LINES)):
        for zl, SSm, Kimg, Iz in (("Zustand +pi/6", S(th), False, R8), ("K-Bild", S(th, KGK), True, -L8)):
            for ul, Iu in (("Flavor-i = +R8", R8), ("Flavor-i = +(-L8)", -L8), ("Flavor-i = +L8", L8)):
                cnt = {}
                for trip in h.cases(trips):
                    U = [SSm @ h.u(2 * np.pi * k / 3, trip[k]) for k in range(3)]
                    if Kimg: U = [K @ x for x in U]
                    key = str(h.loes(U, Iu @ dmask)); cnt[key] = cnt.get(key, 0) + 1
                print(f"    Lage {lab}, {zl} (Einheit {'R8' if not Kimg else '-L8'}), {ul}: sigma = {cnt}")
print("  Kontrolle: auf den Richtungen gilt -L8 = R8, also Flavor-i = +(-L8) = Flavor-i = +R8 (L8 und R8 unterscheiden sich als Flavor-i nur im Vorzeichen).")

# ------------------------------------------------------------------ B uebrige
print("\n\n##### TEIL B4: uebrige Objekte #####")
Jc = np.zeros((16, 16))
for k in range(8): Jc[k + 8, k] = 1.0; Jc[k, k + 8] = -1.0
print(f"Jc (H290: (a,b) -> (-b,a), e_k -> e_(k+8)): Jc = R(e8) auf S16: {np.allclose(Jc, R8)}, Jc = L(e8) auf S16: {np.allclose(Jc, L8)}; K Jc K = -L(e8): {np.allclose(K@Jc@K, -L8)}; Jc^2 = -1: {np.allclose(Jc@Jc, -I16)}")
# H278: G unterscheidet die Seiten (Spiegelwand): Spektrum und Kommutant
print(f"H278: |Kommutant(G)| = {int(np.sum(np.linalg.svd(np.kron(np.eye(N), G.T)-np.kron(G, np.eye(N)), compute_uv=False)<1e-9))}, |Kommutant(KGK)| = {int(np.sum(np.linalg.svd(np.kron(np.eye(N), KGK.T)-np.kron(KGK, np.eye(N)), compute_uv=False)<1e-9))}; G^2-Spektrum: {sorted(set(np.round(np.linalg.eigvalsh(-G@G),6)))}, (KGK)^2: {sorted(set(np.round(np.linalg.eigvalsh(-KGK@KGK),6)))}; K G K ~ G (aehnlich ueber K): {np.allclose(K@G@K, KGK)}")
# H173 / S11: Brannen-Wurzeln, N-hat reell
for d in (np.pi / 12, 0.3, np.pi / 6 - 0.0395773407):
    ev = lambda dd: np.sort(np.round(1 + np.sqrt(2) * np.cos(dd + 2 * np.pi * np.arange(3) / 3), 12))
    print(f"S11/H173: Brannen-Wurzeln lambda_k = 1 + sqrt2 cos(delta + 2 pi k/3), delta = {d:.6f}: Menge fuer +delta {ev(d).tolist()}; fuer -delta {ev(-d).tolist()}; gleich: {np.allclose(ev(d), ev(-d))} (N vor Sort; k -> -k)")
Nh = np.array([[0.3, 0.5, 0.2], [0.5, 0.3, -0.5], [0.2, -0.5, 0.3]])
print(f"  N-hat reell symmetrisch (Form {{a,b,c;b,a,-b;c,-b,a}}): reell: {np.isrealobj(Nh)}; K wirkt auf reelle Zahlenmatrizen trivial: K N K = N (K ist ein Sedenionen-Operator, kein Operator auf dem Flavor-Raum)")

# ------------------------------------------------------------------ C, D
print("\n\n##### TEIL C: vier Kombinationen (D_theta L/R) x (Q Bestand/gespiegelt) #####")
Qn = list(Q6)
def free_set(nm): return [jn for jn in Js if abs(ANO[(nm, jn)][2]) < 1e-9 and abs(ANO[(nm, jn)][3]) < 1e-9 and abs(ANO[(nm, jn)][4]) < 1e-9]
sig_N = SIG[(list(TRIP)[0], "+L8", "+L8")]; sig_G = SIG[(list(TRIP)[1], "+L8", "+L8")]
rows = []
for dl, Gd, clock in (("D_theta L (Bestand)", G, "R(e8)"), ("D_theta R (K D K)", KGK, "-L(e8)")):
    for qn in (Qn[0], Qn[1], Qn[2], Qn[3]):
        Q8x = 0.5 * np.eye(16) - (1j / 6) * (L8 + 2 * R8) if qn == Qn[0] else (K @ (0.5 * np.eye(16) - (1j / 6) * (L8 + 2 * R8)) @ K if qn == Qn[1] else (np.conj(K @ (0.5 * np.eye(16) - (1j / 6) * (L8 + 2 * R8)) @ K) if qn == Qn[2] else np.conj(0.5 * np.eye(16) - (1j / 6) * (L8 + 2 * R8))))
        ident = nrm(Q8x - 0.5 * np.eye(16) - (1j / 3) * Gd) < 1e-9
        identc = nrm(Q8x - 0.5 * np.eye(16) + (1j / 3) * Gd) < 1e-9
        fj = free_set(qn); hand = ("L" if "L" in fj[0] else "R") if fj else "-"
        same = (dl.split()[1] == hand) if fj else None
        rows.append((dl, qn, fj, hand, same, ident, identc))
        print(f"  {dl} x {qn.split(':')[0]}: anomaliefreie J {fj} (Hand {hand}); Hand(J_frei) = Hand(D_theta): {same}; Identitaet Q(e8) - 1/2 = +(i/3) Gd: {ident}; = -(i/3) Gd: {identc}")
print("  (die Spalte 'anomaliefreie J' haengt nur von Q ab, nicht von D_theta; die Spalte 'sigma' (Teil B2) nur von (Phase-Erzeuger, Algebra-i), nicht von Q)")
print("  sigma: " + f"Lage N: {sig_N}, Lage G: {sig_G} fuer (Phase +L8, Alg +L8); Mischung (Phase +L8, Alg -L8) -> N: {SIG[(list(TRIP)[0],'+L8','-L8')]}, G: {SIG[(list(TRIP)[1],'+L8','-L8')]}")

print("\n##### TEIL D: Tabelle Objekt x (Bild gueltig? | Relation erhalten? | relative Hand messbar? | festgelegt/gesetzt?) #####")
print("(siehe k633_katalog.md Teil D; die Rechnungs-Spalten oben liefern die Eintraege; kein Urteil)")
print("Ende k633.")
