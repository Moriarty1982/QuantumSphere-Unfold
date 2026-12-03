"""H398 k626: Ist das Skalardublett (c (x) e0, c (x) e7) aus H147 dasselbe Objekt wie der Kern span{e0, e8} in S = HS(4)?  Vorab: Vorab_H398.md.
HS(5)-Arithmetik und die 9 Kopien aus ../generationszahl_h138/k325 (ueber k326 per exec, wie k625); Dublett wie k328 (spaces/place), k328b, k330/k330b;
Kernoperatoren wie ../psi_perp_kern_h395/k623.  Aufruf: python3 k626_test_h398.py > k626_out.txt  (Pfade relativ zu diesem Skript).  OHNE Urteil.
Quellenlage (Befund, s. A0): Das Dublett ist im Bestand KEIN 32-Komponenten-Vektor in HS(5), sondern ein Vektor im Traegerraum V = (+)_k O (m = 4 Kopien x 8
Oktonion-Koordinaten = 32 Komponenten): d0 = place(c, 0), d7 = place(c, 7) mit x[8k + comp] = c_k (k328 spaces(); k330b benutzt dieselben Vektoren
c (x) e0, c (x) e7).  Die Abbildung Phi: V -> HS(5), Phi = hstack(B_k^T) (k325/k326 ops()), hat den Kern K (dim 10), der die Rest-Generation traegt.
Lesarten, getrennt gerechnet:  (V) d in V;  (P) Phi d = sum_k c_k iota_k(y) in HS(5);  (Blk) Identifikation V = HS(5) mit Traeger k <-> Block k
(Komponente 8k + i), d. h. d0 = sum_k c_k e_{8k}, d7 = sum_k c_k e_{8k+7} (= E2 der Vorab-Notiz)."""
import os, io, contextlib, itertools, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); H138 = os.path.join(HERE, '..', 'generationszahl_h138')
os.chdir(H138)
with contextlib.redirect_stdout(io.StringIO()):
    src = open('k326_fuenf_kopien.py').read().split('TR = (1, 1, 1, 1, 1)')[0]
    exec(src)       # liefert N, E, mul, conj, Lb, Rb, Lm, Rm, VS, emb, B, Q, ops, stable_part, lab, ...
os.chdir(HERE)
np.set_printoptions(linewidth=200, suppress=True)
TOL = 1e-9
def null(A, tol=1e-10):
    _, s, vt = np.linalg.svd(A); return vt[int(np.sum(s > tol)):].T
def orth(M, tol=1e-10):
    if M.shape[1] == 0: return M
    u, s, _ = np.linalg.svd(M, full_matrices=False); return u[:, s > tol]
def angles(A, Bm):
    """Hauptwinkel (Grad) zwischen den Spaltenraeumen von A und B (nach Orthonormierung); Dimension min(rang)."""
    Qa, Qb = orth(A), orth(Bm)
    if Qa.shape[1] == 0 or Qb.shape[1] == 0: return None
    s = np.clip(np.linalg.svd(Qa.T @ Qb, compute_uv=False), 0, 1); return np.degrees(np.arccos(s))
def fa(a): return "undefiniert (ein Raum ist 0)" if a is None else str(np.round(a, 6))
def unit(x): return x / np.linalg.norm(x)
quads9 = [(0, 1, 5, 8), (0, 2, 4, 7), (0, 3, 7, 8), (0, 4, 5, 6), (1, 2, 3, 6), (1, 3, 5, 7), (1, 4, 6, 8), (2, 3, 4, 8), (2, 5, 6, 7)]
def cline(idx):
    Nu = null(np.vstack([VS[list(idx)].T, np.ones((1, 4))])); assert Nu.shape[1] == 1
    c = Nu[:, 0]; c = c / np.abs(c).max()
    if c[np.argmax(np.abs(c) > 1e-9)] < 0: c = -c
    return c
def place(c, comp):                     # wie k328 spaces()
    x = np.zeros(8*len(c))
    for k in range(len(c)): x[8*k + comp] = c[k]
    return x
def Phi_of(idx): return np.hstack([B[k].T for k in idx])        # 32 x 32: V -> HS(5)
I8 = np.eye(8)
L8o = lambda a: np.array([mul(I8[a], I8[j]) for j in range(8)]).T      # L_{e_a} auf O (8x8)
conj8 = np.diag([1] + [-1]*7)
Lmat = lambda a: Lm(a)                 # L_a auf HS(5) (32x32) fuer beliebigen Vektor a
Rmat = lambda a: Rm(a)
C32 = np.diag([1] + [-1]*31)
Ei = np.eye(32)
# Kern span{e0, e8} in S = HS(4) (erste 16 Komponenten): Kernoperatoren wie k623/k625
def Lm16(i): return np.array([mul(np.eye(16)[i], np.eye(16)[k]) for k in range(16)]).T
L8s, C16 = Lm16(8), np.diag([1]*8 + [-1]*8); KER = [0, 8]
Ckern = C16[np.ix_(KER, KER)]; L8kern = L8s[np.ix_(KER, KER)]
T1 = np.diag([1., -1.]); L7 = L8o(7)[np.ix_([0, 7], [0, 7])]     # T1 = Konjugation, L_e7 auf (e0, e7)
print("=" * 110); print("H398 (k626): Dublett (c (x) e0, c (x) e7) vs Kern span{e0, e8}; Python/numpy numerisch (Toleranz %.0e)" % TOL); print("=" * 110)
print("Kern: C|K =", Ckern.tolist(), " L8|K =", L8kern.tolist(), "; Dublett: T1 =", T1.tolist(), " L_e7 =", L7.tolist(), " -> gleich:", np.allclose(Ckern, T1) and np.allclose(L8kern, L7))
print("Kontrolle: HS(5)-Operatoren (k325-Arithmetik): Lb[8] auf (E0,E8) =", Lb[8][np.ix_([0, 8], [0, 8])].tolist(), "; C32 auf (E0,E8) =", C32[np.ix_([0, 8], [0, 8])].tolist())

# ------------------------------------------------------------------------------------------------ A
print("\n=== A0. Wie ist das Dublett im Bestand konstruiert? ===")
print("""  Quelle: k328_rest_hs0.py spaces(): R0 = null([(s v)^T; 1^T]), place(coef, comp): x[8k + comp] = coef_k (Traegerkoordinaten V = (+)_k O, 8m Komponenten);
  Wp = [place(c,0)] + [place(s c, 7)] + ...; k330b (2) c (x) e0, c (x) e7 mit Q(c (x) y) = c (x) Q8 y (k625 B2).  Es gibt in k328/k328b/k330/k330b KEINE Einbettung in 32 HS(5)-Komponenten.
  Phi: V -> HS(5), Phi = hstack(B_k^T); K = ker Phi traegt den Rest (k325 ops(): Kb = vt[r:]).  Das Dublett (R0 (x) {e0, e7}) liegt IN K.""")
print("\n=== A. Dublett fuer die 9 H142-Auswahlen mit Kern enthaelt 0 und 1 (transportierte Orientierung s = +1) ===")
DATA = {}
for idx in quads9:
    c = cline(idx); d0, d7 = place(c, 0), place(c, 7); Ph = Phi_of(idx)
    Kb, QV, _ = ops(idx, (1, 1, 1, 1)); Wb = stable_part(Kb, QV); PW = Wb @ Wb.conj().T; PK = Kb.T @ Kb
    r = np.linalg.matrix_rank(Ph, tol=1e-9)
    print(f"\n-- Auswahl {idx} = {[lab(k) for k in idx]}; c = {np.round(c, 4)}, |c|^2 = {c@c:.1f}, alle |c_k| gleich: {np.allclose(np.abs(c), 1)}; dim K = {len(Kb)}, dim W = {Wb.shape[1]}, Rang Phi = {r}")
    for nm, d, comp in (("d0 = c (x) e0", d0, 0), ("d7 = c (x) e7", d7, 7)):
        nz = [(k, comp, c[k]) for k in range(4)]
        print(f"   (V)   {nm}: Komponenten (Traeger k, Oktonion-Koord. {comp}) = " + ", ".join(f"(k={k}: {c[k]:+.0f})" for k in range(4)) + f"; |d|^2 = {d@d:.1f}; in K: {np.linalg.norm(d - PK@d):.1e}; in W: {np.linalg.norm(d - PW@d):.1e}")
        phd = Ph @ d
        print(f"   (P)   Phi d = sum_k c_k iota_k(e{comp}) in HS(5): |Phi d| = {np.linalg.norm(phd):.1e}   (E0-Summe sum c_k = {c.sum():+.1e}; emb-Summe c^T V = {np.round(c @ VS[list(idx)], 12).tolist()})")
        print(f"   (Blk) d (V = HS(5), Traeger k <-> Block k) in HS(5)-Komponenten: " + ", ".join(f"e{8*k+comp}: {c[k]:+.0f}" for k in range(4)))
    DATA[idx] = dict(c=c, d0=d0, d7=d7, Ph=Ph)
print("\n  Fazit A: Das Dublett ist nur in V (4 x 8) ein 32-Komponenten-Vektor; sein Phi-Bild in HS(5) ist 0 (Lesart P). Lesart Blk ist eine Identifikation, die nicht im Bestand steht.")

# ------------------------------------------------------------------------------------------------ B
S0 = np.array([Ei[0], Ei[8]]).T          # span{E0, E8} in HS(5): Standard-Einschluss S = HS(4) c HS(5) (erste 16 Komponenten)
print("\n=== B/E1. Standard-Einschluss S c HS(5): e0 -> E0, e8 -> E8 ===")
for idx in quads9:
    D = DATA[idx]; c = D['c']; d0n, d7n = unit(D['d0']), unit(D['d7']); Dblk = np.array([d0n, d7n]).T
    Ph = D['Ph']; Pim = orth(Ph)
    kopie = [np.linalg.norm(Ei[8] - B[k].T @ B[k] @ Ei[8]) for k in idx]
    print(f"  {idx}: (Blk) Hauptwinkel span{{E0,E8}} vs span{{d0,d7}}: {fa(angles(S0, Dblk))}; (P) Phi d = 0 -> {fa(angles(S0, np.array([unit(Ph@D['d0']) if np.linalg.norm(Ph@D['d0'])>1e-9 else np.zeros(32)]).T))}; "
          f"E8 in einer Kopie? Abstand zu B_k: {np.round(kopie, 3).tolist()}; E0 in allen Kopien; |P_Phi(V) E8| = {np.linalg.norm(Pim @ (Pim.T @ Ei[8])):.1e}, |P_Phi(V) E0| = {np.linalg.norm(Pim @ (Pim.T @ Ei[0])):.4f}")
print("  Kern-Bild span{E0,E8}  gegen Bild der Kopien Phi(V) (dim 22 = 1 + 7*3): Hauptwinkel", fa(angles(S0, orth(DATA[quads9[0]]['Ph']))), "(ein Winkel 0 = E0, ein Winkel 90 = E8)")

print("\n=== B/E2. Verdopplungsabbildungen und Blockzuordnung ===")
dbl = {"x -> (x,0): e0->E0, e8->E8": np.array([Ei[0], Ei[8]]).T, "x -> (0,x): e0->E16, e8->E24": np.array([Ei[16], Ei[24]]).T}
for nm, Im in dbl.items():
    print(f"  {nm}: Hauptwinkel zum Dublett (Blk, alle 9 Auswahlen): " + str(sorted({tuple(np.round(angles(Im, np.array([unit(DATA[i]['d0']), unit(DATA[i]['d7'])]).T), 4)) for i in quads9})))
print("  Blockzuordnung (Blk): d0 = sum_k c_k e_{8k}, d7 = sum_k c_k e_{8k+7}; Hauptwinkel zu span{E0,E8} fuer alle 24 Reihenfolgen der Traeger -> Bloecke:")
angset = set()
for idx in quads9:
    c = DATA[idx]['c']
    for p in itertools.permutations(range(4)):
        cp = c[list(p)]; Dm = np.array([unit(place(cp, 0)), unit(place(cp, 7))]).T
        angset.add(tuple(np.round(angles(S0, Dm), 4)))
print("   ", sorted(angset), "(alle |c_k| = 1, daher reihenfolgeunabhaengig)")
print("  Mit den Kopiengewichten v_k: Summe_k c_k * (sum_m v_k[m] e_{8m}) bzw. sum_k c_k emb(e7, v_k):")
for idx in quads9:
    c = DATA[idx]['c']; V4 = VS[list(idx)]
    ub = sum(c[k]*sum(V4[k][m]*Ei[8*m] for m in range(4)) for k in range(4)); uc = sum(c[k]*emb(np.eye(7)[6], V4[k]) for k in range(4))
    print(f"   {idx}: |sum_k c_k sum_m v_k[m] e_8m| = {np.linalg.norm(ub):.1e}, |sum_k c_k emb(e7,v_k)| = {np.linalg.norm(uc):.1e}", end=";")
print()

print("\n=== B/E3. Isometrien span{e0,e8} -> span{d0,d7} (Basis d0^, d7^) mit C -> T1, L8 -> L_e7 ===")
# U (2x2): U Ckern = T1 U, U L8kern = L7 U  (lineares Gleichungssystem fuer die 4 Eintraege)
Mrows = []
for A, Bt in ((Ckern, T1), (L8kern, L7)):
    for i in range(2):
        for j in range(2):
            row = np.zeros(4)
            for k in range(2): row[2*i + k] += A[k, j]          # (U A)_ij = sum_k U_ik A_kj
            for k in range(2): row[2*k + j] -= Bt[i, k]         # (Bt U)_ij = sum_k Bt_ik U_kj
            Mrows.append(row)
NU = null(np.array(Mrows)); print("  Loesungsraum des linearen Systems U C = T1 U, U L8 = L_e7 U: Dimension", NU.shape[1], "; Basis U =", NU[:, 0].reshape(2, 2).tolist() if NU.shape[1] else None)
if NU.shape[1] == 1:
    U = NU[:, 0].reshape(2, 2); U = U / np.sqrt(abs(np.linalg.det(U))); print("  isometrische Loesungen: U = +-", np.round(U, 12).tolist(), " (orthogonal:", np.allclose(U.T @ U, np.eye(2)), "); also e0 -> +-d0^, e8 -> +-d7^ mit gleichem Vorzeichen")
print("  Ist U Einschraenkung eines Turmoperators? Suche in HS(5) (Lesart Blk): O in {L(a), R(a), C L(a), L(a) C, R(a)C, ..., L(a)L(b), L(a)R(b), R(a)R(b)}, a, b in {E_0..E_31, d0^, d7^}; Bedingung: O e0 = s d0^, O e8 = s d7^ (s = +-1); schwaecher: O span{e0,e8} c Dublett isometrisch.")
def libops(A):
    ops_ = {}
    LA = [(nm, Lmat(a)) for nm, a in A]; RA = [(nm, Rmat(a)) for nm, a in A]
    ops_['C32'] = C32
    for nm, M in LA: ops_[f'L({nm})'] = M; ops_[f'L({nm})C'] = M @ C32; ops_[f'C L({nm})'] = C32 @ M
    for nm, M in RA: ops_[f'R({nm})'] = M; ops_[f'R({nm})C'] = M @ C32; ops_[f'C R({nm})'] = C32 @ M
    for (n1, M1), (n2, M2) in itertools.product(LA, LA): ops_[f'L({n1})L({n2})'] = M1 @ M2
    for (n1, M1), (n2, M2) in itertools.product(LA, RA): ops_[f'L({n1})R({n2})'] = M1 @ M2
    for (n1, M1), (n2, M2) in itertools.product(RA, RA): ops_[f'R({n1})R({n2})'] = M1 @ M2
    return ops_
nsub = {}; nexact = {}
for idx in quads9:
    c = DATA[idx]['c']; d0n, d7n = unit(place(c, 0)), unit(place(c, 7)); Dm = np.array([d0n, d7n]).T; PD = Dm @ Dm.T
    A = [(f'E{i}', Ei[i]) for i in range(32)] + [('d0^', d0n), ('d7^', d7n)]
    OO = libops(A); sub = []; exact = []
    for nm, O in OO.items():
        X = O[:, [0, 8]]
        if np.abs((np.eye(32) - PD) @ X).max() < 1e-9 and np.allclose(X.T @ X, np.eye(2), atol=1e-9): sub.append(nm)
        for s in (1, -1):
            if np.abs(X[:, 0] - s*d0n).max() < 1e-9 and np.abs(X[:, 1] - s*d7n).max() < 1e-9: exact.append((nm, s))
    nsub[idx] = sub; nexact[idx] = exact
    print(f"  {idx}: Bibliothek {len(OO)} Operatoren; Kern -> Dublett isometrisch (Unterraum): {len(sub)} {sub[:6]}; exakt e0->s d0^, e8->s d7^: {len(exact)} {exact[:6]}")
print("  Zusatz: Abbildung e0 -> d0^ ueber L(d0^) (liefert e0 -> d0^) und Bild von e8:")
for idx in quads9[:3]:
    c = DATA[idx]['c']; d0n, d7n = unit(place(c, 0)), unit(place(c, 7)); y = Lmat(d0n) @ Ei[8]
    print(f"   {idx}: L(d0^) e8 = Komponenten { {i: round(float(y[i]), 4) for i in np.nonzero(np.abs(y) > 1e-9)[0]} }; Abstand zu +-d7^: {min(np.linalg.norm(y - d7n), np.linalg.norm(y + d7n)):.4f}")

print("\n=== B/E4. Wirkung der Turmoperatoren auf span{e0,e8} und auf span{d0,d7}: Matrix (P^T O P) und Leck |(1-P) O P| ===")
for idx in quads9:
    c = DATA[idx]['c']; V4 = VS[list(idx)]; d0n, d7n = unit(place(c, 0)), unit(place(c, 7)); Dm = np.array([d0n, d7n]).T
    opsd = {"C32": C32, "L(e8)": Lmat(Ei[8]), "R(e8)": Rmat(Ei[8])}
    for k in range(4): opsd[f"L(emb(e7,v_{idx[k]}))"] = Lmat(emb(np.eye(7)[6], V4[k]))
    print(f"\n  -- Auswahl {idx}")
    for nm, O in opsd.items():
        ms = []
        for sp_, Pb in (("Kern", S0), ("Dublett(Blk)", Dm)):
            M = Pb.T @ O @ Pb; leak = np.linalg.norm(O @ Pb - Pb @ M, 2); ms.append((sp_, M, leak))
        print(f"     {nm:22s} Kern: M = {np.round(ms[0][1], 4).tolist()} Leck {ms[0][2]:.3f} | Dublett(Blk): M = {np.round(ms[1][1], 4).tolist()} Leck {ms[1][2]:.3f}")
    if idx == quads9[0]:
        print("     Hauptwinkel der Raeume (Blk):", fa(angles(S0, Dm)))
print("\n  E4 in Lesart V (Dublett in V; Operatoren auf V = (+)_k O): T1_V = (+)_k conj8, L_V = (+)_k L_e7 (Traegerkoordinaten, wie k328/k625) und HS(5)-Intertwiner")
for idx in quads9:
    c = DATA[idx]['c']; V4 = VS[list(idx)]; d0n, d7n = unit(place(c, 0)), unit(place(c, 7)); Dm = np.array([d0n, d7n]).T
    T1V = np.kron(np.eye(4), conj8); LV = np.kron(np.eye(4), L8o(7)); Ph = DATA[idx]['Ph']
    # C32 Phi = Phi T1V ?
    e1 = np.abs(C32 @ Ph - Ph @ T1V).max()
    # L(iota_k e7) auf Traeger k: L(emb(e7,v_k)) B_k^T = B_k^T L_e7 ; Intertwiner fuer Summe: Phi L_V = O Phi?
    e2 = max(np.abs(Lmat(emb(np.eye(7)[6], V4[k])) @ B[idx[k]].T - B[idx[k]].T @ L8o(7)).max() for k in range(4))
    M1 = Dm.T @ T1V @ Dm; M2 = Dm.T @ LV @ Dm; l1 = np.linalg.norm(T1V @ Dm - Dm @ M1, 2); l2 = np.linalg.norm(LV @ Dm - Dm @ M2, 2)
    Kb, QV, _ = ops(idx, (1, 1, 1, 1)); PK = Kb.T @ Kb
    lk = np.linalg.norm((np.eye(32) - PK) @ LV @ PK, 2); lkT = np.linalg.norm((np.eye(32) - PK) @ T1V @ PK, 2)
    # Gibt es O auf HS(5) mit O Phi = Phi LV?  Phi LV x fuer x = E0_k - E0_l (in ker Phi): 
    k0, l0 = 0, 1; x = np.zeros(32); x[8*k0] = 1; x[8*l0] = -1
    t = np.linalg.norm(Ph @ x); u = np.linalg.norm(Ph @ (LV @ x))
    print(f"  {idx}: |C32 Phi - Phi T1_V| = {e1:.1e}; |L(iota_k e7) iota_k - iota_k L_e7| = {e2:.1e}; Dublett(V): T1_V -> {np.round(M1, 6).tolist()} (Leck {l1:.1e}), L_V -> {np.round(M2, 6).tolist()} (Leck {l2:.1e}); "
          f"K unter T1_V: Leck {lkT:.1e}, unter L_V: Leck {lk:.3f}; Test Abstieg L_V: |Phi x| = {t:.1e} fuer x = E0_0 - E0_1, aber |Phi L_V x| = {u:.3f}")

# ------------------------------------------------------------------------------------------------ C
print("\n=== C. Tabelle Kandidat x (im Turm definiert? | Kern -> Dublett? | C -> T1? | L8 -> L_e7? | Zusatzwahl) ===")
ref = quads9[0]; c = DATA[ref]['c']; d0n, d7n = unit(place(c, 0)), unit(place(c, 7)); Dm = np.array([d0n, d7n]).T
def Cmap(Im, Cop, Lop):
    """Im: 32x2 Bild von (e0, e8); Operator-Ebene: ‖Cop Im - Im Ckern‖ und ‖Lop Im - Im L8kern‖; plus Bild in Dublett?"""
    PD = Dm @ Dm.T
    return np.abs((np.eye(32) - PD) @ Im).max(), np.abs(Cop @ Im - Im @ Ckern).max(), np.abs(Lop @ Im - Im @ L8kern).max()
Ls = {f"L(emb(e7,v_{ref[k]}))": Lmat(emb(np.eye(7)[6], VS[ref[k]])) for k in range(4)}; Ls["L(E7)"] = Lmat(Ei[7]); Ls["L(E8)"] = Lmat(Ei[8]); Ls["L(E15)"] = Lmat(Ei[15]); Ls["L(E16)"] = Lmat(Ei[16])
cands = {"Std-Einschluss (x,0): e0->E0, e8->E8": np.array([Ei[0], Ei[8]]).T, "(0,x): e0->E16, e8->E24": np.array([Ei[16], Ei[24]]).T,
         "Blockeinheit-Gewicht c (Blk): e0->d0^, e8->d7^": Dm, "Phi: e0->Phi d0^, e8->Phi d7^ (Lesart P)": np.array([Phi_of(ref) @ place(c, 0), Phi_of(ref) @ place(c, 7)]).T}
print("  Residuen (max-Norm) fuer Kandidaten (Beispiel Auswahl %s): [Bild ausserhalb Dublett(Blk), min_Cop |C32 iota - iota C|, min_Lop |L iota - iota L8| (L aus L(emb(e7,v_k)), L(E7), L(E8), L(E15), L(E16))]" % (ref,))
for nm, Im in cands.items():
    r = Cmap(Im, C32, Lmat(Ei[8])); rL = min(((np.abs(Lo @ Im - Im @ L8kern).max(), n) for n, Lo in Ls.items()))
    print(f"   {nm}: Bild ausserhalb Dublett {r[0]:.3f}; C32: {r[1]:.3f}; bestes L: {rL[0]:.3f} ({rL[1]}); Bild-Norm {np.linalg.norm(Im, axis=0).round(3).tolist()}")
print("""
| Kandidat | im Turm definiert? | Kern -> Dublett? | C -> T1? | L8 -> L_e7? | Zusatzwahl |
|---|---|---|---|---|---|
| Standard-Einschluss S c HS(5), (x,0) | ja (Verdopplung) | nein: Bild span{E0,E8}; Dublett(V) liegt in K = ker Phi, Phi-Bild 0; (Blk) Winkel 45 und 90 Grad | C32 = diag(1,-1) auf (E0,E8): ja, aber auf anderem Raum | L(E8) = 90-Grad-Drehung auf (E0,E8): ja, aber auf anderem Raum | keine fuer Einschluss; E8 liegt in keiner Kopie (E8 senkrecht Phi(V)) |
| (0,x): e0->E16, e8->E24 | ja (Verdopplung) | nein (Winkel 90/90 zu span{E0,E8}; 45/90 zu Dublett(Blk)) | nein: C32 E16 = -E16, Residuum 2 | ja mit L(E8) (Residuum 0; bestes der getesteten L) | keine; Bild ist nicht der Einschluss |
| Blockeinheit mit Gewicht c (Blk) | nein: V = HS(5) (Traeger k <-> Block k) steht nicht im Bestand | per Konstruktion ja (Bild = Dublett(Blk)) | nein: C32 d0 enthaelt e8, e16, e24 mit Vorzeichen -1 (Dublett nicht C32-invariant) | nein: kein HS(5)-Operator der Bibliothek bildet e0,e8 -> d0^,d7^ | Reihenfolge Traeger -> Block, Identifikation V = HS(5), Basiswechsel e8 <-> e7 |
| Phi (Kopieneinbettung, sum_k c_k iota_k) | ja (k325 ops()) | nein: Phi d0 = Phi d7 = 0 (Dublett = ker Phi) | C32 Phi = Phi T1_V: ja (iota_k Isomorphismen), nur auf Bild | nein: L_V steigt nicht auf Phi(V) ab (|Phi L_V x| != 0 fuer x in ker Phi) | - |
""")
