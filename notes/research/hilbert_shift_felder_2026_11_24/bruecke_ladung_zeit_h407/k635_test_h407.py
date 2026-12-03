"""H407 (k635): Bruecke Ladung - Zeit-Erzeuger.  Vorab: Vorab_H407.md.  Teile A, C, D (B = Katalog).  OHNE Urteil.
Aufruf aus diesem Ordner: python3 k635_test_h407.py > k635_out.txt   (numpy, sympy; Pfade relativ zum Skript).
Bausteine: Cayley-Dickson-Produkt, L, R, G, K, KGK wie ../ursprung_eins_zwei_h406/k634_test_h406.py; die Bestandsladungen
Q^L_u, Q^R_u, P0, P3, P3bar, psi und su(3)_c stammen aus ../../op3_family_su2_right_action_2026_11_14.py (fs.setup(), wie k360/k361, H162);
Felder und Resid-Pruefung (u, resid, loes, Lage N/G) wie ../lage_vertraeglich_h295/k512_test_h295.py."""
import importlib.util, io, contextlib, itertools, os
import numpy as np
import sympy as sp
from fractions import Fraction
np.set_printoptions(linewidth=200, suppress=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, "..", ".."))

# ----------------------------------------------------------------------- Grundbausteine (wie k634)
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
N = 16; E = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def Lop(x): return np.array([mul(x, E[i]) for i in range(N)]).T
def Rop(x): return np.array([mul(E[i], x) for i in range(N)]).T
def nrm(M): return float(np.linalg.norm(M))
def fr(x): return str(Fraction(float(x)).limit_denominator(1000))
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(round(v[k]))
I16 = np.eye(N)
L8 = Lop(E[8]); R8 = Rop(E[8]); G = -0.5 * L8 - R8
K = np.diag([1.0] + [-1.0] * 15); KGK = K @ G @ K
L7 = Lop(E[7]); R7 = Rop(E[7])

with contextlib.redirect_stdout(io.StringIO()):
    _spec = importlib.util.spec_from_file_location("fs", os.path.join(RES, "op3_family_su2_right_action_2026_11_14.py"))
    fs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(fs)
    PSI, SU3, P0, Pc, P3, P3b, Qstar_fs = fs.setup()
assert nrm(fs.L(fs.su(8)) - L8) < 1e-12 and nrm(fs.R(fs.su(7)) - R7) < 1e-12 and nrm(fs.smul(E[3], E[9]) - mul(E[3], E[9])) < 1e-12
HN = [0, 7, 8, 15]; KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]
Pkern = np.zeros((N, N)); Pkern[KERN, KERN] = 1
def su_vec(c7, c8, c15): x = np.zeros(N); x[7], x[8], x[15] = c7, c8, c15; return x / np.linalg.norm(x)
def QL(u): return P0 @ (0.5 * I16 - 0.5j * Lop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
def QR(u): return P0 @ (0.5 * I16 - 0.5j * Rop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
def Qthree(e):   # Q(e) = 1/2 - (i/6)L(e) - (i/3)R(e) auf ganz S (volle S-Multiplikation)
    return 0.5 * I16 - (1j / 6) * Lop(e) - (1j / 3) * Rop(e)
Qstar = QL(E[8])
assert nrm(Qstar - Qstar_fs) < 1e-12
def comm(A, B): return A @ B - B @ A
print("=" * 112); print("H407 (k635): Bruecke Ladung - Zeit-Erzeuger.  Python (numpy, sympy)"); print("=" * 112)
print(f"Kontrolle der Bausteine: Q_* = Q^L_e8 gleich fs.setup()-Q_*: {nrm(Qstar-Qstar_fs):.1e}; psi^3 = 1: {nrm(np.linalg.matrix_power(PSI,3)-I16):.1e}; "
      f"P3, P3bar, P0 Raenge {int(round(np.trace(P3).real))}, {int(round(np.trace(P3b).real))}, {int(round(np.trace(P0)))}; G antisymmetrisch: {nrm(G+G.T):.1e}")

# ======================================================================= TEIL A
print("\n##### TEIL A (teilweise nicht blind, exakt): Verflechter-Gleichung [X, L(x)] = L(x*u) (bzw. L(u*x)) fuer x in Im A_(n-1), [X, L(u)] = 0 #####")
def sub(M, n): return M[:n, :n]
def Lsub(i_or_vec, n):
    v = E[i_or_vec] if np.isscalar(i_or_vec) else i_or_vec
    return sub(Lop(v), n)
def Rsub(i_or_vec, n):
    v = E[i_or_vec] if np.isscalar(i_or_vec) else i_or_vec
    return sub(Rop(v), n)
def system(pairs, u_idx, n, order):
    """pairs: Indizes a der Einheiten x = e_a; Gleichung [X, L(e_a)] = s L(e_k), e_a e_u = s e_k (order 'xu') bzw. e_u e_a (order 'ux'); dazu [X, L(e_u)] = 0."""
    rows, rhs = [], []
    def add(A, B):
        rows.append(np.kron(np.eye(n), A.T) - np.kron(A, np.eye(n))); rhs.append(B.reshape(-1))
    for a in pairs:
        k, s = idx(mul(E[a], E[u_idx]) if order == "xu" else mul(E[u_idx], E[a]))
        add(Lsub(a, n), s * Lsub(k, n))
    add(Lsub(u_idx, n), np.zeros((n, n)))
    return np.vstack(rows), np.concatenate(rhs)
def analyse(M, b, n, u_idx):
    X0, *_ = np.linalg.lstsq(M, b, rcond=None)
    res = nrm(M @ X0 - b)
    sv = np.linalg.svd(M, compute_uv=False); nul_all = n * n - int(np.sum(sv > 1e-9))
    # antisymmetrische Loesungen
    Bs = []
    for i in range(n):
        for j in range(i + 1, n):
            Bm = np.zeros((n, n)); Bm[i, j] = 1; Bm[j, i] = -1; Bs.append(Bm.reshape(-1))
    Ba = np.array(Bs).T
    Xa, *_ = np.linalg.lstsq(M @ Ba, b, rcond=None); res_a = nrm(M @ Ba @ Xa - b)
    sva = np.linalg.svd(M @ Ba, compute_uv=False); nul_a = Ba.shape[1] - int(np.sum(sva > 1e-9))
    Xanti = (Ba @ Xa).reshape(n, n)
    # Ansatz span{L(u), R(u)} (mit und ohne 1)
    Lu, Ru = Lsub(u_idx, n), Rsub(u_idx, n)
    out = {}
    for nm, cols in (("{L,R}", [Lu, Ru]), ("{1,L,R}", [np.eye(n), Lu, Ru])):
        C = np.array([c.reshape(-1) for c in cols]).T
        co, *_ = np.linalg.lstsq(M @ C, b, rcond=None); r = nrm(M @ C @ co - b)
        svc = np.linalg.svd(M @ C, compute_uv=False); nu = C.shape[1] - int(np.sum(svc > 1e-9))
        out[nm] = (r, nu, [fr(c) for c in co])
    # antisymmetrische Loesung in der Basis L, R (falls im Ansatz)
    C2 = np.array([Lu.reshape(-1), Ru.reshape(-1)]).T
    co2, *_ = np.linalg.lstsq(C2, Xanti.reshape(-1), rcond=None); r2 = nrm(C2 @ co2 - Xanti.reshape(-1))
    return dict(res=res, nul_all=nul_all, res_a=res_a, nul_a=nul_a, ans=out, anti_in_LR=(r2, [fr(c) for c in co2]), Xanti=Xanti)
def show(name, d, n):
    print(f"  {name}:")
    print(f"    voller Operatorraum ({n}x{n}): konsistent (Rest {d['res']:.1e}); Loesungsmenge affin, Dimension {d['nul_all']} (= Kommutant der L(x), L(u)); "
          f"antisymmetrisch: Rest {d['res_a']:.1e}, Dimension {d['nul_a']}")
    for k, (r, nu, co) in d['ans'].items():
        print(f"    Ansatz {k}: Rest {r:.1e}, Loesungsdimension {nu}, Koeffizienten (Minimum-Norm) {co}")
    r2, co2 = d['anti_in_LR']
    print(f"    antisymmetrische Loesung (Minimum-Norm) in (L(u), R(u)): Koeffizienten {co2}, Rest {r2:.1e}")

# Quaternion-Teilalgebren von O_0
lines = sorted({tuple(sorted((a, b, idx(mul(E[a], E[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
print(f"Fano-Geraden (Quaternion-Teilalgebren span(1, e_a, e_b, e_c) von O_0), 7 Stueck: {lines}")
def cd_mismatch(Hidx, u_idx, n=8, trials=30):
    """Pruefe (h1 + h2 u)(h3 + h4 u) = (h1 h3 - conj(h4) h2) + (h4 h1 + h2 conj(h3)) u fuer h_i in H' = span(1, e_Hidx)."""
    rng = np.random.default_rng(635); worst = 0.0
    def rh(): v = np.zeros(N); v[[0] + list(Hidx)] = rng.normal(size=1 + len(Hidx)); return v
    for _ in range(trials):
        h1, h2, h3, h4 = rh(), rh(), rh(), rh()
        lhs = mul(h1 + mul(h2, E[u_idx]), h3 + mul(h4, E[u_idx]))
        rhs = mul(h1, h3) - mul(conj(h4), h2) + mul(mul(h4, h1) + mul(h2, conj(h3)), E[u_idx])
        worst = max(worst, nrm(lhs - rhs))
    return worst
def decomposes(Hidx, u_idx):
    vecs = [E[0]] + [E[a] for a in Hidx] + [mul(E[0], E[u_idx])] + [mul(E[a], E[u_idx]) for a in Hidx]
    return int(np.linalg.matrix_rank(np.array(vecs), tol=1e-9))
print("Verdopplungsform O_0 = H' + H' e7 (Reihenfolge h*e7 wie e_(i+8) = e_i e8):")
good = []
for ln in lines:
    through7 = 7 in ln
    if through7:
        print(f"  H' = {ln}: e7 liegt in H' -> e7 nicht senkrecht zu H', keine Verdopplungsform"); continue
    mm = cd_mismatch(ln, 7); rk = decomposes(ln, 7)
    print(f"  H' = {ln}: e7 senkrecht zu H' ja; Rang span(H', H' e7) = {rk}; Abweichung vom Cayley-Dickson-Produkt (Ordnung Hh*e7) {mm:.1e}"
          f"{'  [= Standard-Quaternionen span(e0..e3) des Bestandsturms]' if ln == (1, 2, 3) else ''}")
    if mm < 1e-9 and rk == 8: good.append(ln)
print(f"  => Teilalgebren H' senkrecht zu e7 mit O_0 = H' + H' e7 und CD-Produkt: {good}  (Anzahl {len(good)})")
print(f"  Bestandsturm (mul_rek): H = span(e0..e3), Verdopplungseinheit H -> O ist e4 (e_(i+4) = e_i e4); e7 = {idx(mul(E[3],E[4]))} * e3 e4 liegt in H e4; "
      f"CD-Abweichung O_0 = H + H e4: {cd_mismatch((1,2,3),4):.1e}; O_0 = H + H e7: {cd_mismatch((1,2,3),7):.1e}")
print(f"  S = O_0 + O_0 e8: CD-Abweichung (u = e8, O_0 = span(e0..e7)): {cd_mismatch(tuple(range(1,8)),8):.1e}")
# Verflechter
print("\nA1  Verflechter auf O_0 (8x8) mit u = e7:")
orders = (("xu", "Partner x*u (e_a u), Reihenfolge wie e_(i+8) = e_i e8"), ("ux", "Partner u*x (u e_a), Reihenfolge der Furey-Leiter"))
results_O = {}
for ln in good:
    for od, odn in orders:
        M, b = system(list(ln), 7, 8, od); d = analyse(M, b, 8, 7); results_O[(ln, od)] = d
        show(f"H' = {ln} (3 Paare), {odn}", d, 8)
M, b = system(list(range(1, 7)), 7, 8, "xu"); d_all6 = analyse(M, b, 8, 7); show("alle e_a, a = 1..6 (6 Paare, wie k634/H345-Form auf O), Partner x*u", d_all6, 8)
M, b = system(list(range(1, 7)), 7, 8, "ux"); d_all6u = analyse(M, b, 8, 7); show("alle e_a, a = 1..6 (6 Paare), Partner u*x", d_all6u, 8)
G7o = -0.5 * sub(L7, 8) - sub(R7, 8)
print(f"  Vergleich: antisymmetrische Loesung (6 Paare, x*u) = G_e7 := -1/2 L(e7) - R(e7): Rest {nrm(d_all6['Xanti']-G7o):.1e}; (u*x) = -G_e7: Rest {nrm(d_all6u['Xanti']+G7o):.1e}")
for ln in good:
    print(f"  H' = {ln}: antisymmetrische Loesung (3 Paare, x*u) - G_e7: Rest {nrm(results_O[(ln,'xu')]['Xanti']-G7o):.1e}; (u*x) + G_e7: Rest {nrm(results_O[(ln,'ux')]['Xanti']+G7o):.1e}")
print("\nA2  Verflechter auf S (16x16) mit u = e8, x in Im O_0 = e1..e7:")
for od, odn in orders:
    M, b = system(list(range(1, 8)), 8, 16, od); d = analyse(M, b, 16, 8); show(f"7 Paare, {odn}", d, 16)
    if od == "xu": dS = d
print(f"  Vergleich: antisymmetrische Loesung (x*u) = G = G_e8: Rest {nrm(dS['Xanti']-G):.1e}")
print("\nA3  Dimension 4: C in H (H = span(e0..e3), C = span(1, e1), u = e2) und Vergleich Bestands-Verdopplung H in O (u = e4):")
M, b = system([1], 2, 4, "xu"); d4 = analyse(M, b, 4, 2); show("C in H, u = e2, x = e1, Partner x*u (e1 e2 = e3)", d4, 4)
M, b = system([1], 2, 4, "ux"); d4u = analyse(M, b, 4, 2); show("C in H, u = e2, x = e1, Partner u*x (e2 e1 = -e3)", d4u, 4)
M, b = system([1, 2, 3], 4, 8, "xu"); d4o = analyse(M, b, 8, 4); show("Bestandsturm H in O: H = span(e0..e3), Verdopplungseinheit u = e4, x = e1, e2, e3, Partner x*u", d4o, 8)
print(f"  Antisymmetrische Loesung H in O (u = e4): gleich -1/2 L(e4) - R(e4): Rest {nrm(d4o['Xanti']-(-0.5*sub(Lop(E[4]),8)-sub(Rop(E[4]),8))):.1e}")
# Exakt mit sympy fuer 8x8 (e7, alle 6 Paare und H'=(1,2,3), alle 4 Linien)
print("\nA4  Exakte Kontrolle (sympy, rational) fuer O_0, u = e7: Loesungsraum des linearen Systems [X,L(x)] = L(xu) (x in Im H'), [X,L(u)] = 0")
def sym_solve(pairs, u_idx, n, order):
    M, b = system(pairs, u_idx, n, order); Ms = sp.Matrix(np.rint(M).astype(int).tolist()); bs = sp.Matrix(np.rint(b).astype(int).tolist())
    aug = Ms.row_join(bs); rk_a = Ms.rank(); rk_aug = aug.rank()
    return rk_a, rk_aug, n * n - rk_a
for ln in good:
    for od in ("xu", "ux"):
        rk_a, rk_aug, nul = sym_solve(list(ln), 7, 8, od)
        print(f"  H' = {ln}, {od}: Rang(M) = {rk_a}, Rang(M|b) = {rk_aug} -> {'konsistent' if rk_a == rk_aug else 'inkonsistent'}, Loesungsdimension (affin) {nul}")
rk_a, rk_aug, nul = sym_solve(list(range(1, 7)), 7, 8, "xu"); print(f"  alle 6 Paare, xu: Rang(M) = {rk_a}, Rang(M|b) = {rk_aug}, Loesungsdimension {nul}")
# Identitaet Q(e7) = 1/2 +- (i/3) G_e7 auf C (x) O
print("\nA5  Identitaet Q(e7) und G_e7 auf C (x) O_0:")
Q7o = 0.5 * np.eye(8) - (1j / 6) * sub(L7, 8) - (1j / 3) * sub(R7, 8)
print(f"  Q(e7) - 1/2 - (i/3) G_e7: Rest {nrm(Q7o-0.5*np.eye(8)-(1j/3)*G7o):.1e};  Q(e7) - 1/2 + (i/3) G_e7: Rest {nrm(Q7o-0.5*np.eye(8)+(1j/3)*G7o):.1e}")
print("  => mit G_e7 := -1/2 L(e7) - R(e7) gilt Q(e7) = 1/2 + (i/3) G_e7 (wie H334: Q(e8) - 1/2 = (i/3) G); die Form 1/2 - (i/3)G der Vorab-Notiz gilt fuer G_e7' := +1/2 L(e7) + R(e7) = -G_e7 (Partner u*x).")
w, V = np.linalg.eigh(Q7o)
print(f"  Spektrum Q(e7) auf O: {fr(0)}: {int(np.sum(abs(w)<1e-9))}, 1/3: {int(np.sum(abs(w-1/3)<1e-9))}, 2/3: {int(np.sum(abs(w-2/3)<1e-9))}, 1: {int(np.sum(abs(w-1)<1e-9))}; [Q(e7), G_e7] = {nrm(comm(Q7o,G7o)):.1e}")
print("  G_e7 je Q(e7)-Sektor (Eigenwerte i*g):")
for qv in (0, 1/3, 2/3, 1):
    Vq = V[:, abs(w - qv) < 1e-9]; gq = np.linalg.eigvals(Vq.conj().T @ G7o @ Vq)
    print(f"    q = {fr(qv)}: dim {Vq.shape[1]}, g = {sorted(set(round(float(z.imag),6) for z in gq))}  (Eigenwerte {sorted(round(float(z.imag),6) for z in gq)})")
print("  => auf O ist G_e7 auf jedem Q(e7)-Sektor ein festes Vielfaches von i (Schur, Fock-Raum), mit Vorzeichen -(q-1/2)*3.")

# ======================================================================= TEIL C
print("\n\n##### TEIL C (blind, rechnend) #####")
print("C1  Kommutatoren [Q, G] und [Q, KGK], K = diag(1,-1,...,-1)")
rng = np.random.default_rng(635)
cands = []
for nm, u in (("e7", E[7]), ("e8", E[8]), ("e15", E[15])):
    cands.append((f"Q^L_{nm}" + (" (= Q_*)" if nm == "e8" else ""), QL(u))); cands.append((f"Q^R_{nm}", QR(u)))
PSIm1 = np.linalg.inv(PSI)
for k in range(3):
    Pk = np.linalg.matrix_power(PSI, k); Pki = np.linalg.matrix_power(PSIm1, k)
    cands.append((f"psi^{k} Q(e7)_S psi^-{k} (Kopienladung H140)", Pk @ Qthree(E[7]) @ Pki))
for k in range(3):
    Pk = np.linalg.matrix_power(PSI, k); Pki = np.linalg.matrix_power(PSIm1, k)
    cands.append((f"psi^{k} Q^L_e7 psi^-{k}", Pk @ QL(E[7]) @ Pki))
cands.append(("Q(e7)_S (volle S-Multiplikation)", Qthree(E[7])))
cands.append(("Q(e8)_S (v5-r04.26: nicht Bestandsladung)", Qthree(E[8])))
for nm, Qm in cands:
    print(f"  {nm}: |[Q,G]| = {nrm(comm(Qm,G)):.2e};  |[Q,KGK]| = {nrm(comm(Qm,KGK)):.2e};  |[KQK,G]| = {nrm(comm(K@Qm@K,G)):.2e};  Hermitesch: {nrm(Qm-Qm.conj().T):.0e}")
print("  Stichproben u in Im H_n (20 zufaellige Einheiten), Q^L_u und Q^R_u:")
print("   (c7, c8, c15)             |[QL,G]|   |[QR,G]|   |[QL,KGK]| |[QR,KGK]|  c7^2+c15^2")
cnt0 = 0
for _ in range(20):
    c = rng.normal(size=3); c /= np.linalg.norm(c); u = su_vec(*c)
    a, b_, c_, d_ = nrm(comm(QL(u), G)), nrm(comm(QR(u), G)), nrm(comm(QL(u), KGK)), nrm(comm(QR(u), KGK))
    print(f"   ({c[0]:+.3f},{c[1]:+.3f},{c[2]:+.3f})   {a:9.4f} {b_:9.4f} {c_:9.4f} {d_:9.4f}   {c[0]**2+c[2]**2:.4f}")
    cnt0 += (a < 1e-9) or (b_ < 1e-9)
print(f"  Zufallsachsen, bei denen Q^L_u oder Q^R_u mit G vertauscht: {cnt0} von 20")
print("  Achsen mit u = +-e8 (Zufallsvorzeichen, exakt): vertauschen beide: " + str(all(nrm(comm(QL(s*E[8]),G))<1e-9 and nrm(comm(QR(s*E[8]),G))<1e-9 for s in (1,-1))))
print(f"  Bausteine: [P0, G] = {nrm(comm(P0,G)):.1e}, [P3, G] = {nrm(comm(P3,G)):.1e}, [P3bar, G] = {nrm(comm(P3b,G)):.1e}  (farbiger Teil von Q^L_u, Q^R_u vertauscht mit G fuer jedes u); [P0, KGK], [P3, KGK]: {nrm(comm(P0,KGK)):.1e}, {nrm(comm(P3,KGK)):.1e}")
print(f"  Auf H_n: G = -3/2 L8 auf span(1,e8): Rest {nrm((G+1.5*L8)[np.ix_(KERN,KERN)]):.1e}; G = +1/2 L8 auf span(e7,e15): Rest {nrm((G-0.5*L8)[np.ix_([7,15],[7,15])]):.1e}")

# --- C2 Eigenwerte von G je Sektor
print("\nC2  Eigenwerte von G (Operator auf C (x) S, aeusseres i) auf den Ladungssektoren der mit G vertauschenden Ladungen")
Hg = -1j * G                      # G = i Hg, Hg hermitesch, Eigenwerte g
wg, Vg = np.linalg.eigh(Hg)
print(f"  Spektrum von G (auf ganz C (x) S): Eigenwerte i*g mit g = " + str({fr(v): int(np.sum(abs(wg - v) < 1e-9)) for v in sorted(set(np.round(wg, 6)))}) + "  (+-3/2: Kern span(1,e8); +-1/2: 14 Richtungen)")
GVALS = (1.5, -1.5, 0.5, -0.5)
def Pg(g): m = abs(wg - g) < 1e-9; return Vg[:, m] @ Vg[:, m].conj().T
PG = {g: Pg(g) for g in GVALS}
QV = (0.0, 1 / 3, 2 / 3, 1.0)
def Pq_of(Q):
    w, V = np.linalg.eigh((Q + Q.conj().T) / 2); out = {}
    for qv in QV:
        m = abs(w - qv) < 1e-9; out[qv] = V[:, m] @ V[:, m].conj().T
    return out
def sector_table(name, Q):
    PQ = Pq_of(Q); cm = nrm(comm(Q, G))
    print(f"  {name}: |[Q,G]| = {cm:.1e}; Summe der Sektordimensionen {int(round(sum(np.trace(P).real for P in PQ.values())))}")
    print("    q     dim | dim je g:  g=+3/2  g=-3/2  g=+1/2  g=-1/2 | g-Werte auf dem Sektor | G ein festes Vielfaches von i?")
    for qv in QV:
        d = int(round(np.trace(PQ[qv]).real)); row = [int(round(np.trace(PQ[qv] @ PG[g]).real)) for g in GVALS]
        used = [fr(g) for g, c_ in zip(GVALS, row) if c_ > 0]
        fixed = len(used) == 1
        print(f"    {fr(qv):>4}  {d:3d} |           {row[0]:6d} {row[1]:7d} {row[2]:7d} {row[3]:7d} | {used} | {'ja: G = i*'+used[0] if fixed else 'nein'}")
    return PQ
SECT = {}
for nm, Qm in cands:
    if nrm(comm(Qm, G)) < 1e-9 and "Kopien" not in nm and "(volle" not in nm:
        SECT[nm] = sector_table(nm, Qm)
print("  Kopienladungen und Q(e7)_S vertauschen nicht mit G (siehe C1): G-Eigenwerte je Sektor dort nicht definiert; zur Information das Gewicht der Q-Eigenraeume auf den G-Eigenraeumen (Spur P_q P_g):")
for nm, Qm in cands:
    if nrm(comm(Qm, G)) > 1e-9 and ("Kopien" in nm or "volle" in nm) and ("psi^0" in nm or "volle" in nm or "psi^1" in nm):
        PQ = Pq_of(Qm)
        print(f"    {nm}: " + "; ".join(f"q={fr(qv)}: " + ",".join(f"{np.trace(PQ[qv] @ PG[g]).real:.3f}" for g in GVALS) for qv in QV) + "   (g = +3/2, -3/2, +1/2, -1/2)")
print("  KGK statt G (Hg' = -i KGK): Eigenwerte auf den Sektoren der mit KGK vertauschenden Ladungen:")
KG = {}
HgK = -1j * KGK; wk, Vk = np.linalg.eigh(HgK)
for nm, Qm in cands:
    if nrm(comm(Qm, KGK)) < 1e-9 and "Kopien" not in nm and "volle" not in nm:
        PQ = Pq_of(Qm); rows = []
        for qv in QV:
            Vq = np.linalg.eigh(PQ[qv] + 0 * I16)[1]; wq = np.linalg.eigvalsh(PQ[qv]); Vq = Vq[:, wq > 0.5]
            gq = np.linalg.eigvalsh(Vq.conj().T @ HgK @ Vq)
            rows.append(f"q={fr(qv)}: g={sorted(set(round(float(x),3) for x in gq))}")
        print(f"    {nm}: " + "; ".join(rows))

# --- C3 Felder U_k und Stroeme K_a (H295, Lage N und G) auf die Sektoren projizieren
print("\nC3  Felder U_k und Kantenstroeme K_a (H295, delta = pi/12) auf die Sektoren (q, g) projiziert")
def ufield(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
D = np.pi / 12
e = [E[i] for i in range(16)]
tN = (e[1], e[2], e[4]); k12, s12 = idx(mul(e[1], e[2])); tG = (e[1], e[2], s12 * e[k12])
def fields(delta, trip): return [ufield(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
def currents(delta, trip):
    U = fields(delta, trip); return [0.5 * comm_v(U[1], U[2]), 0.5 * comm_v(U[0], U[2]), 0.5 * comm_v(U[0], U[1])]
def comm_v(a, b): return mul(a, b) - mul(b, a)
def weights(v, PQ):
    t = float(v @ v); out = {}
    for qv in QV:
        for g in GVALS:
            out[(qv, g)] = float(np.real(np.vdot(v, PQ[qv] @ PG[g] @ v))) / t
    return out
def wtable(vecs, PQ, title):
    tot = {k: 0.0 for k in itertools.product(QV, GVALS)}
    for v in vecs:
        for k_, x in weights(v, PQ).items(): tot[k_] += x / len(vecs)
    sup = {k_: x for k_, x in tot.items() if x > 1e-9}
    s = "; ".join(f"(q={fr(q)}, g={fr(g)}): {x:.4f}" for (q, g), x in sup.items())
    print(f"    {title}: Traeger {s}  [Summe {sum(tot.values()):.6f}]")
    return tot
chosen = [n_ for n_ in SECT if n_ in ("Q^L_e8 (= Q_*)", "Q^R_e8", "Q(e8)_S (v5-r04.26: nicht Bestandsladung)")]
LAGE = {"(N) e1,e2,e4": tN, "(G) e1,e2,s e_(k12)": tG}
WT = {}
for nm in chosen:
    PQ = SECT[nm]; print(f"  Ladung {nm}:")
    for lg, trip in LAGE.items():
        WT[(nm, lg, "U")] = wtable(fields(D, trip), PQ, f"Lage {lg}, Felder U_k (Mittel ueber k)")
        WT[(nm, lg, "K")] = wtable(currents(D, trip), PQ, f"Lage {lg}, Stroeme K_a (Mittel ueber a)")
print("  Zusatz: Sektor-Traeger je Einzelfeld, Q_* und Lage N: ")
for k_, v in enumerate(fields(D, tN)):
    wt = weights(v, SECT["Q^L_e8 (= Q_*)"]); print(f"    U_{k_}: " + "; ".join(f"(q={fr(q)}, g={fr(g)}) {x:.4f}" for (q, g), x in wt.items() if x > 1e-9))

# --- C4 sigma beim Lesen auf Sektor Q vs konjugiertem Sektor
print("\nC4  sigma beim Lesen von Phase und Flavor-Algebra auf demselben bzw. dem konjugierten Sektor")
def com16(a, b): return mul(a, b) - mul(b, a)
def algebra3():
    edges = [(0, 1), (1, 2), (0, 2)]; J = []
    for a, b in edges: M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; J.append(M)
    CF = {}
    for x in range(3):
        for y in range(3):
            if x == y: continue
            Cm = J[x] @ J[y] - J[y] @ J[x]
            coef = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / 2.0 for g in range(3)]
            CF[(x, y)] = coef
    return edges, CF
EDG, CF = algebra3()
def resid(U, sigma, I2):
    Y = [0.5 * com16(U[a], U[b]) for (a, b) in EDG]; Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com16(Y[x], Y[y])); Rs.append(sigma * sum(c * (I2 @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs); lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def loes(U, I2):
    return [sg for sg in (1, -1) if (lambda r: r[0] < 1e-9 and r[1] > 0)(resid(U, sg, I2))]
LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINES]
def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * e[i] for s, i in zip(sg, perm))
print(f"  Kontrolle H293/H295: Lage (N) loest sigma = {loes(fields(D,tN), 2*G)}, Lage (G) loest sigma = {loes(fields(D,tG), 2*G)} (mit I = 2G fuer die Algebra, Felder exp(delta I) mit I = L(e8) = 2G auf Richtungen)")
print("  Phase exp(delta I_ph) U_k(0) mit I_ph = s_ph * 2G, Flavor-i I_alg = s_alg * 2G; Zaehlung der loesenden sigma ueber alle Faelle (N: 1344, G: 336):")
PAIR = {}
for sp_, sa in ((1, 1), (-1, -1), (1, -1), (-1, 1)):
    row = []
    for lab, trips in (("(N)", NONCOL), ("(G)", LINES)):
        cn = {}
        for trip in cases(trips):
            U0 = [ufield(2 * np.pi * k / 3, trip[k]) for k in range(3)]
            U = [np.cos(D) * x + np.sin(D) * (sp_ * 2 * G @ x) for x in U0]
            key = str(loes(U, sa * 2 * G)); cn[key] = cn.get(key, 0) + 1
        row.append(f"{lab} {cn}"); PAIR[(sp_, sa, lab)] = cn
    print(f"    s_ph = {sp_:+d}, s_alg = {sa:+d} ({'gleiches Vorzeichen, C-linear' if sp_==sa else 'gemischt, antilinear'}): " + ";  ".join(row))
print("  Zuordnung zum Sektor: auf einem Sektor mit G = i*g (g = +-1/2) ist das aeussere i = s * 2G mit s = sign(g)*(+1)  (da 2G = 2 i g = +-i).")
print("  Fuer die vertauschenden Ladungen (C2) und die Traeger von Feldern/Stroemen (C3) ergibt sich je Sektor q auf den Richtungen:")
for nm in chosen:
    PQ = SECT[nm]; row = []
    for qv in QV:
        gs = [g for g in (0.5, -0.5) if np.trace(PQ[qv] @ PG[g]).real > 1e-9]
        row.append(f"q={fr(qv)}: g in {[fr(g) for g in gs]}")
    print(f"    {nm}: " + "; ".join(row))
print("  Konjugation: conj(P_{q,g}) = P_{1-q,-g}, da G und L, R reell sind: auf dem konjugierten Sektor 1-q hat das aeussere i das umgekehrte Vorzeichen s -> -s;")
print("  also: Phase auf q, Algebra auf 1-q = gemischte Paarung (s_ph, s_alg) = (s, -s) mit dem Ergebnis der gemischten Zeilen oben (sofern s fest ist, d.h. q-Sektor nur ein Vorzeichen von g auf den Richtungen traegt).")

# ======================================================================= Turm-Hebung
print("\n\n##### C5  Turm-Hebung von G_e7 (O_0) nach S #####")
print("Hebungsregeln (O_0 -> S = O_0 + O_0 e8, Cayley-Dickson-Regel (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)); x in O_0 als (x,0)):")
print("  (1) buchstabenweise: L_O(x) -> L_S(x) = diag(L_O(x), R_O(x)), R_O(x) -> R_S(x) = diag(R_O(x), R_O(conj x)); fuer Im O: diag(R, -R). Das ist die S-Multiplikation von (x,0).")
print("  (2) diagonal: M -> diag(M, M) (iota ohne Vertauschung der Haelften).")
print("  (3) diagonal mit Konjugation der zweiten Haelfte durch die Rechtsmultiplikation: M -> diag(M, M'), M' = G_e7 mit L, R vertauscht (L<->R) - Kontrollfall der Reihenfolge.")
G7S1 = -0.5 * L7 - R7                      # Regel 1: G_e7 mit S-Multiplikation (L_S(e7), R_S(e7))
blk = lambda A, B: np.block([[A, np.zeros((8, 8))], [np.zeros((8, 8)), B]])
Lo7, Ro7 = sub(L7, 8), sub(R7, 8)
print(f"  Kontrolle Regel (1): L_S(e7) = diag(L_O, R_O): Rest {nrm(L7-blk(Lo7,Ro7)):.1e}; R_S(e7) = diag(R_O, -R_O): Rest {nrm(R7-blk(Ro7,-Ro7)):.1e}")
G7S2 = blk(G7o, G7o)
G7S3 = blk(G7o, -0.5 * Ro7 - Lo7)
lifts = (("Regel 1 (S-Multiplikation)", G7S1), ("Regel 2 (diagonal diag(G,G))", G7S2), ("Regel 3 (diag(G, -1/2 R - L))", G7S3))
base_charges = [(n_, q_) for n_, q_ in cands if "Kopien" not in n_ and "volle" not in n_ and "psi" not in n_]
for ln_, Gh in lifts:
    print(f"  Hebung {ln_}: antisymmetrisch: {nrm(Gh+Gh.T):.1e}; |[G^, G]| = {nrm(comm(Gh,G)):.3e}; |[G^, KGK]| = {nrm(comm(Gh,KGK)):.3e}; Spektrum i*g, g = " + str({fr(v): int(np.sum(abs(np.linalg.eigvalsh(-1j*Gh)-v)<1e-9)) for v in sorted(set(np.round(np.linalg.eigvalsh(-1j*Gh),6)))}))
    for sg in (+1, -1):
        Qh = 0.5 * I16 + sg * (1j / 3) * Gh
        w_ = np.linalg.eigvalsh((Qh + Qh.conj().T) / 2)
        spec = {}
        for v in np.round(w_, 6): spec[fr(v)] = spec.get(fr(v), 0) + 1
        spec = dict(sorted(spec.items(), key=lambda t: Fraction(t[0])))
        herm = nrm(Qh - Qh.conj().T)
        dist = min((nrm(Qh - Qb), nb) for nb, Qb in base_charges)
        dist_psi = min(((nrm(Qh - np.linalg.matrix_power(PSI, k) @ Qb @ np.linalg.matrix_power(PSIm1, k)), f"psi^{k} {nb}") for nb, Qb in base_charges for k in range(3)), key=lambda t: t[0])
        print(f"    Q^ = 1/2 {'+' if sg>0 else '-'} (i/3) G^: hermitesch {herm:.1e}; Spektrum {spec}; |[Q^,G]| = {nrm(comm(Qh,G)):.2e}; kleinster Abstand zu einer Bestandsladung (ohne Kopien): {dist[0]:.2e} ({dist[1]}); mit psi-Kopien {dist_psi[0]:.2e} ({dist_psi[1]})")
    if nrm(comm(Gh, G)) < 1e-9:
        for sg in (+1, -1):
            Qh = 0.5 * I16 + sg * (1j / 3) * Gh
            print(f"    G-Sektoren von Q^ ({'+' if sg>0 else '-'}): ", end="")
            w_, V_ = np.linalg.eigh((Qh + Qh.conj().T) / 2)
            row = []
            for qv in QV:
                m = abs(w_ - qv) < 1e-9
                if m.sum() == 0: continue
                Vq = V_[:, m]; gq = np.linalg.eigvalsh(Vq.conj().T @ Hg @ Vq)
                row.append(f"q={fr(qv)} (dim {Vq.shape[1]}): g in {sorted(set(round(float(x),3) for x in gq))}")
            print("; ".join(row))
print(f"  Zusatz: Regel 2 liefert diag(Q(e7)_O, Q(e7)_O); Abstand zu Q^L_e7: {nrm(0.5*I16+(1j/3)*G7S2-QL(E[7])):.2e}; zu Q^R_e7: {nrm(0.5*I16+(1j/3)*G7S2-QR(E[7])):.2e}; Q^L_e7 auf C (x) O_0 gleich Q(e7)_O (Leck, Abweichung): {nrm(QL(E[7])[:8,8:]):.1e}, {nrm((QL(E[7])-Qthree(E[7]))[:8,:8]):.1e}")
# Verflechter-Hebung: X auf S mit [X, L_S(e_a)] = L_S(e_a e7), a = 1..6, [X, L_S(e7)] = 0
M, b = system(list(range(1, 7)), 7, 16, "xu"); dH = analyse(M, b, 16, 7)
print(f"  (4) Verflechter-Fortsetzung auf S mit u = e7 (x = e1..e6 in O_0, Partner x*u; Gleichung wie A1 auf 16-dim Raum): Rest {dH['res']:.1e}; Loesungsdimension (voller Raum) {dH['nul_all']}; antisymmetrisch: Rest {dH['res_a']:.1e}, Dim {dH['nul_a']}")
for k_, (r, nu, co) in dH['ans'].items(): print(f"      Ansatz {k_}: Rest {r:.1e}, Loesungsdimension {nu}, Koeffizienten {co}")
dHv = dH['Xanti']; print(f"      antisymmetrische Minimum-Norm-Loesung: |[X,G]| = {nrm(comm(dHv,G)):.2e}; gleich Regel 1 (G_e7 mit S-Multiplikation)? Rest {nrm(dHv-G7S1):.2e}")

# ======================================================================= D
print("\n##### TEIL D: Tabelle Weg x Kriterien siehe k635_katalog.md Teil D; die Rechnungen oben liefern die Eintraege (kein Urteil) #####")
print("Ende k635.")
