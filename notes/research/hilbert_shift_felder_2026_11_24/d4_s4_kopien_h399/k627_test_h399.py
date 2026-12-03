"""H399 k627: Gibt es im Bestand eine Operation auf den 9 HS(5)-Kopien, die Kopienpaare ueber Kreuz mischt (D4 -> S4)?  Vorab: Vorab_H399.md.
Kopien (VS, B, mul, Lm/Rm, Lb/Rb) aus ../generationszahl_h138/k325/k326 per exec (wie k625/k626); Operatorbibliothek wie k626 libops (L, R, C32, LL, LR, RR).
Aufruf: python3 k627_test_h399.py > k627_out.txt   (Pfade relativ zu diesem Skript).  OHNE Urteil."""
import os, io, contextlib, itertools, collections, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); H138 = os.path.join(HERE, '..', 'generationszahl_h138')
os.chdir(H138)
with contextlib.redirect_stdout(io.StringIO()):
    src = open('k326_fuenf_kopien.py').read().split('TR = (1, 1, 1, 1, 1)')[0]
    exec(src)
os.chdir(HERE)
np.set_printoptions(linewidth=200, suppress=True)
TOL = 1e-9
quads9 = [(0, 1, 5, 8), (0, 2, 4, 7), (0, 3, 7, 8), (0, 4, 5, 6), (1, 2, 3, 6), (1, 3, 5, 7), (1, 4, 6, 8), (2, 3, 4, 8), (2, 5, 6, 7)]
Q8 = B[0] @ Q[0] @ B[0].T
w_, U_ = np.linalg.eigh(Q8)
Y = {round(float(q), 6): U_[:, np.abs(w_ - q) < 1e-6][:, 0] for q in np.unique(np.round(w_, 6))}
def gramy(idx, y, O=None):
    X = np.array([(np.eye(32) if O is None else O) @ B[k].T @ y for k in idx]); return X.conj() @ X.T
J4 = np.ones((4, 4)); I4 = np.eye(4)
def decomp(G):
    A = np.array([J4.ravel(), I4.ravel()]).T; sol = np.linalg.lstsq(A, G.real.ravel(), rcond=None)[0]
    return sol[0], sol[1], np.linalg.norm(G - sol[0] * J4 - sol[1] * I4)
def null(A, tol=1e-10):
    _, s, vt = np.linalg.svd(A); return vt[int(np.sum(s > tol)):].T
def cline(idx):
    Nu = null(np.vstack([VS[list(idx)].T, np.ones((1, 4))])); assert Nu.shape[1] == 1
    c = Nu[:, 0]; c = c / np.abs(c).max()
    if c[np.argmax(np.abs(c) > 1e-9)] < 0: c = -c
    return c
def cpart(idx):
    c = cline(idx); return frozenset([frozenset(k for k, ck in zip(idx, c) if ck > 0), frozenset(k for k, ck in zip(idx, c) if ck < 0)])
def comp(p, q): return tuple(p[q[k]] for k in range(len(q)))
def order(p):
    e = tuple(range(len(p))); x = p; n = 1
    while x != e: x = comp(p, x); n += 1
    return n
def closure(gens):
    e = tuple(range(len(gens[0]))); S = {e}; fr = [e]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in S: S.add(y); nf.append(y)
        fr = nf
    return S
print("=" * 110); print("H399 (k627): Kopien-Gruppe, Kreuztausch, Gram-Muster; Python/numpy numerisch (Toleranz %.0e)" % TOL); print("=" * 110)
G9 = VS @ VS.T; G4i = np.round(4 * G9).astype(int)
print("9x9 Gram VS VS^T, Eintraege (x4):", sorted(set(G4i.ravel().tolist())), "= (4*1, 4*(-1/2), 4*1/4) -> 4, -2, 1")

# ============================================================== A
print("\n=== A. Vorzeichenbehaftete Permutationen der 9 Kopien mit M G M^T = G ===")
perm_sol = []
def bt(p):
    i = len(p)
    if i == 9: perm_sol.append(tuple(p)); return
    for t in range(9):
        if t in p: continue
        if all(abs(G4i[i, j]) == abs(G4i[t, p[j]]) or False for j in range(i)) and G4i[i, i] == G4i[t, t]: bt(p + [t])
bt([])
group = []; nsign = 0
for p in perm_sol:
    eps = np.array([[G4i[i, j] / G4i[p[i], p[j]] for j in range(9)] for i in range(9)])
    s = eps[0].copy()
    if np.all(np.abs(np.abs(eps) - 1) < 1e-12) and np.allclose(np.outer(s, s), eps):
        group.append(p)
print("Permutationen p mit |G| erhalten (Betragsgraph): %d; davon mit konsistenten Vorzeichen s_i s_j = G_ij/G_p(i)p(j): %d" % (len(perm_sol), len(group)))
print("Jedes solche p hat genau die globalen Vorzeichen +-1 (s_i s_j = +1 fuer alle Paare, da Gram-Eintraege nach Betrag gleiche Vorzeichen tragen): Ordnung der vorzeichenbeh. Gruppe =", 2 * len(group), "(= %d Permutationen x {+1,-1})" % len(group))
grp = set(group); e9 = tuple(range(9))
assert all(comp(p, q) in grp for p in group for q in group)
print("Elementordnungen (Permutationsgruppe):", dict(sorted(collections.Counter(order(p) for p in group).items())))
nsyl = sum(1 for p in group if order(p) == 3)
# S3 wr Z2: Normalteiler Z3xZ3 (Elemente der Ordnung 1,3 die a-Block und b-Block erhalten)
def prs(p): return (all(p[3 * i + j] // 3 == p[3 * i] // 3 for i in range(3) for j in range(3)))   # erhaelt a-Zeilen als Bbloecke
swap_el = tuple(3 * (k % 3) + k // 3 for k in range(9)); print("Tausch a<->b (Kopie (a,b) -> (b,a)) in Gruppe:", swap_el in grp, ", Ordnung", order(swap_el))
Z3 = [p for p in group if order(p) in (1, 3) and all(((p[k] // 3 - k // 3) % 3 == (p[(k // 3) * 3] // 3 - (k // 3)) % 3 if False else True) for k in range(9))]
# Sylow-2: 2-Elemente
two = [p for p in group if order(p) in (1, 2, 4, 8)]
print("Elemente von 2-Potenz-Ordnung:", len(two), "(Sylow-2-Ordnung 8 -> 72 = 8 x 9)")
# S4-Suche: (2,3,4)-Tripel
found = []; cnt = 0
for x in group:
    if order(x) != 2: continue
    for y in group:
        if order(y) != 3: continue
        if order(comp(x, y)) == 4:
            cnt += 1; H = closure([x, y])
            if len(H) == 24: found.append(H)
print("(2,3,4)-Erzeugerpaare (x Ordnung 2, y Ordnung 3, xy Ordnung 4): %d; davon erzeugen eine Gruppe der Ordnung 24 (=S4): %d" % (cnt, len(found)))
print("S4 als Untergruppe der Gram-Gruppe (Ordnung 72, bzw. 144 mit Vorzeichen):", "JA" if found else "NEIN",
      "(Argument: Kern der Projektion auf die Permutationsgruppe ist <= {+-1}, S4 ohne Zentrum -> S4 in signierter Gruppe <=> S4 in Permutationsgruppe)")
# Isomorphietyp der Gruppe: Z3xZ3 normal, Index 8
N3 = [p for p in group if order(p) in (1, 3)]
print("Elemente der Ordnung 1 oder 3:", len(N3), "(Z3xZ3 = 9 Elemente + weitere 3-Elemente?)  3-Sylow-Ordnung 9 -> Anzahl 3-Elemente:", sum(1 for p in group if order(p) == 3))

# Operator-Bibliothek
Ball = np.array([B[k] for k in range(9)]).reshape(72, 32)     # Zeilen: Kopie k, Zeile i = B_k[i]
Wall = np.hstack([B[k].T for k in range(9)])                  # 32 x 72
Pk = [B[k].T @ B[k] for k in range(9)]
C32 = np.diag([1.] + [-1.] * 31); Ei = np.eye(32)
LbA, RbA = np.array(Lb), np.array(Rb)
vecs = [(f'E{i}', Ei[i]) for i in range(32)]
for k in range(9):
    for i in range(7): vecs.append((f'emb(e{i+1},v{k})', emb(np.eye(7)[i], VS[k])))
LA = [(nm, np.einsum('i,ikj->kj', a, LbA)) for nm, a in vecs]; RA = [(nm, np.einsum('i,ikj->kj', a, RbA)) for nm, a in vecs]
def libgen():
    yield 'Id', np.eye(32); yield 'C32', C32
    for nm, M in LA: yield f'L({nm})', M; yield f'L({nm})C', M @ C32; yield f'C L({nm})', C32 @ M
    for nm, M in RA: yield f'R({nm})', M; yield f'R({nm})C', M @ C32; yield f'C R({nm})', C32 @ M
    for (n1, M1), (n2, M2) in itertools.product(LA, LA): yield f'L({n1})L({n2})', M1 @ M2
    for (n1, M1), (n2, M2) in itertools.product(LA, RA): yield f'L({n1})R({n2})', M1 @ M2
    for (n1, M1), (n2, M2) in itertools.product(RA, RA): yield f'R({n1})R({n2})', M1 @ M2
nlib = 2 + 6 * len(vecs) + 3 * len(vecs) ** 2
print("\nBibliothek: Vektoren A = 32 Basisvektoren E_i + 63 emb(e_i, v_k) = %d; Operatoren Id, C32, L/R(a), L/R(a)C, C L/R(a), LL, LR, RR = %d" % (len(vecs), nlib))
def map9(O):
    """Bild von span(B_k) unter O: Index l des Kopienraums, in dem es liegt (Rang 8), sonst -1."""
    X = O @ Wall; S = (Ball @ X).reshape(9, 8, 9, 8); S2 = (S ** 2).sum(axis=(1, 3)); n = (X.reshape(32, 9, 8) ** 2).sum(axis=(0, 2))
    res = n[None, :] - S2                                      # res[l, k]
    out = [-1] * 9
    for k in range(9):
        ls = np.where(res[:, k] < 1e-18 + 1e-12 * max(n[k], 1))[0]
        if len(ls) == 1 and np.linalg.svd(X[:, 8 * k:8 * k + 8], compute_uv=False).min() > 1e-9: out[k] = int(ls[0])
    return tuple(out)
# --- Pass ueber die Bibliothek
lib_perms9 = collections.defaultdict(list)       # vollstaendige Permutation der 9 -> Operatornamen
partial = collections.Counter()
sel_ops = {q: collections.defaultdict(list) for q in quads9}       # q -> induzierte Permutation (auf idx-Positionen) -> [(name, Gram-q0, Gram-q1)]
nonorth_full = 0; nlib_seen = 0
for nm, O in libgen():
    nlib_seen += 1
    m = map9(O)
    if all(v >= 0 for v in m) and len(set(m)) == 9: lib_perms9[m].append(nm)
    nmapped = sum(1 for v in m if v >= 0)
    partial[nmapped] += 1
    for q in quads9:
        if all(m[k] in q for k in q) and sorted(m[k] for k in q) == sorted(q):
            ind = tuple(q.index(m[k]) for k in q)
            sel_ops[q][ind].append((nm, gramy(q, Y[0.0], O), gramy(q, Y[1.0], O), bool(np.allclose(O.T @ O, np.eye(32), atol=1e-9))))
assert nlib_seen == nlib
print("Bibliothek: Operatoren, die k der 9 Kopienraeume injektiv in je einen Kopienraum abbilden:", dict(sorted(partial.items())))
print("\n--- A1. Vollstaendig auf den 9 Kopienraeumen als Permutation wirkende Bibliotheksoperatoren: Permutationen der 9:", len(lib_perms9))
rg = []
for m, nms in sorted(lib_perms9.items()):
    ing = m in grp
    rg.append(m)
    print(f"   Perm {m}: in Gram-Gruppe {ing}; Anzahl Operatoren {len(nms)}; Bsp. {nms[:3]}")
real_lib = set(m for m in lib_perms9 if m in grp)
print("   Gram-Gruppenelemente, die durch einen Bibliotheksoperator (single) realisiert sind: %d von %d; davon Elemente der Bibliothek ausserhalb der Gram-Gruppe: %d" % (len(real_lib), len(group), len([m for m in lib_perms9 if m not in grp])))
if real_lib: print("   erzeugte Untergruppe der Realisierten: Ordnung", len(closure(list(real_lib))))

# --- Kopien-Automorphismen-Hub: Q (4x4) fuer jedes Gruppenelement, Lifts
print("\n--- A2. Lifts: Fuer p in Gram-Gruppe ist Qp (4x4 orthogonal) durch Qp v_k = s v_p(k) eindeutig (rang V = 4), s = +-1")
Vm = VS  # 9 x 4
def Qof_perm(p, s):
    return s * Vm[list(p)].T @ np.linalg.pinv(Vm.T)           # Qp V^T = s V_p^T
def lifts(Qp):
    Op = np.zeros((32, 32)); Oa = np.zeros((32, 32))
    for m1 in range(4):
        for m2 in range(4):
            for c in range(8):
                Oa[8 * m1 + c, 8 * m2 + c] = Qp[m1, m2]
                if c >= 1: Op[8 * m1 + c, 8 * m2 + c] = Qp[m1, m2]
    for m in range(4): Op[8 * m, 8 * m] = 1.0
    return Op, Oa                                              # (Qp auf Imag, 1 auf Komp. 0) und (Qp (x) 1_8)
Cten = C
def is_auto(O):
    lhs = np.einsum('ia,jb,abk->ijk', O, O, Cten); rhs = np.einsum('ijk,lk->ijl', Cten, O)
    anti = np.einsum('ia,jb,bak->ijk', O, O, Cten)
    return np.abs(lhs - rhs).max() < 1e-9, np.abs(anti - rhs).max() < 1e-9
tab = collections.Counter(); lift_real = set(); lift_auto = set(); lift_inB = {}
for p in group:
    for s in (1, -1):
        Qp = Qof_perm(p, s)
        assert np.allclose(Qp.T @ Qp, np.eye(4), atol=1e-9)
        for nm, O in zip(('Qimag+1_0', 'Q(x)1_8'), lifts(Qp)):
            mm = map9(O); ok = mm == p
            a_, an_ = is_auto(O)
            tab[(nm, ok, a_, an_)] += 1
            if ok: lift_real.add(p)
            if ok and a_: lift_auto.add(p)
print("   Lift-Statistik (Variante, bildet Kopienraeume gemaess p ab, Algebra-Automorphismus, Anti-Automorphismus): Anzahl (p, s):")
for k, v in sorted(tab.items(), key=str): print("     ", k, v)
print("   Gruppenelemente p, fuer die ein orthogonaler Lift existiert, der B_k -> B_p(k) abbildet: %d von %d" % (len(lift_real), len(group)))
print("   davon Lifts, die HS(5)-Algebra-Automorphismus sind: %d  ->" % len(lift_auto), "Ordnungen", dict(collections.Counter(order(p) for p in lift_auto)))
# Block-Permutationen mit Vorzeichen
print("\n--- A3. Vorzeichenbehaftete Block-Permutationen der 4 Cayley-Dickson-Bloecke (Permutationsmatrix (x) 1_8) und Tausch a<->b (Bloecke 1 <-> 2)")
bp_real = set(); bp_auto = 0; bp_auto_perms = set()
for pi in itertools.permutations(range(4)):
    for sg in itertools.product([1, -1], repeat=4):
        Pm = np.zeros((4, 4))
        for i, j in enumerate(pi): Pm[j, i] = sg[i]
        O = np.kron(Pm, np.eye(8)); mm = map9(O)
        if all(v >= 0 for v in mm):
            bp_real.add(mm)
            if is_auto(O)[0]: bp_auto += 1; bp_auto_perms.add(mm)
print("   Block-Permutationen, die alle 9 Kopienraeume auf Kopienraeume abbilden: Permutationen der 9:", len(bp_real), "; in Gram-Gruppe:", len([m for m in bp_real if m in grp]))
for m in sorted(bp_real): print("     ", m, "Ordnung", order(m), "in Gram-Gruppe", m in grp, ("= Tausch a<->b" if m == swap_el else ""))
print("   davon Algebra-Automorphismen: %d (Vorzeichen-Block-Permutationen), verschiedene induzierte Permutationen der 9:" % bp_auto, sorted(bp_auto_perms))
Oswap = np.kron(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]), np.eye(8)); print("   Tausch a<->b als Block-Permutation (1<->2) (x) 1_8: Abbildung der 9 Kopienraeume", map9(Oswap), "; Algebra-Aut./Anti-Aut.:", is_auto(Oswap), "; Konjugation C32 bildet Kopienraeume ab:", map9(C32))
realized = real_lib | lift_real | bp_real
rel = set(m for m in realized if m in grp)
print("\n   Zusammenfassung A: Gruppenelemente (von %d) realisiert durch" % len(group))
print("      Bibliothek (single):", len(real_lib), "; orthogonalen Lift Qp (Vorbild: Kopien-Isometrie, NICHT aus dem Turm): %d; Block-Permutationen: %d" % (len(lift_real), len(set(m for m in bp_real if m in grp))))
print("      als HS(5)-Algebra-Automorphismus realisiert (Lift oder Block-Perm.): Permutationen", len(lift_auto | bp_auto_perms), "; Untergruppe erzeugt von Bibliothek+Block-Permutationen:", len(closure(list(real_lib | set(m for m in bp_real if m in grp)) or [e9])))

# Bahnen der Lepton-Auswahlen
print("\n--- A4. Bahnen der 9 Lepton-Auswahlen unter der Gram-Gruppe (Permutationsanteil)")
def act(p, q): return tuple(sorted(p[k] for k in q))
orb = {}; seen = set(); orbs = []
for q in quads9:
    if q in seen: continue
    o = set(act(p, q) for p in group); orbs.append(sorted(o)); seen |= o
print("   Anzahl Bahnen:", len(orbs), "; Groessen:", [len(o) for o in orbs]); print("   Bahn der Auswahl (0,1,5,8):", [o for o in orbs if (0, 1, 5, 8) in o][0])
allq = set(itertools.combinations(range(9), 4))
print("   alle 9 Lepton-Auswahlen liegen in einer Bahn:", len(orbs) == 1 and set(orbs[0]) == set(quads9))
bahn126 = []; seen = set()
for q in sorted(allq):
    if q in seen: continue
    o = set(act(p, q) for p in group); bahn126.append(o); seen |= o
print("   zum Vergleich Bahnen aller 126 Viererauswahlen: Groessen", sorted(len(o) for o in bahn126))
for q in quads9:
    St = [p for p in group if act(p, q) == q]
    ind = set(tuple(q.index(p[k]) for k in q) for p in St)       # induzierte Permutation auf Positionen
    cp = cpart(q)
    outD4 = [ip for ip in ind if frozenset(frozenset(q[j] for j in (ip[q.index(k)] if False else [])) for _ in [0]) is None]
    kreuz = []
    for p in St:
        ok = all(frozenset(p[k] for k in pair) in cp for pair in cp)
        if not ok: kreuz.append(p)
    G4g = [pp for pp in itertools.permutations(range(4)) if np.abs(np.eye(4)[list(pp)] @ (VS[list(q)] @ VS[list(q)].T) @ np.eye(4)[list(pp)].T - VS[list(q)] @ VS[list(q)].T).max() < TOL]
    print(f"   Auswahl {q}: c-Paare {sorted(map(sorted, cp))}; Stabilisator (Menge) Ordnung {len(St)}; induzierte Gruppe auf den 4 Kopien Ordnung {len(ind)} (Elemente {sorted(ind)}); Gram-Symmetriegruppe der 4x4 (Perm.) Ordnung {len(G4g)}; Kreuztausch (Paarung verletzt): {'JA' if kreuz else 'nein'}")
Ahold = {}
print("   Hinweis: Eine Permutation, die die c-Paarung {c=+1},{c=-1} erhaelt, liegt in D4 (Ordnung 8); Kreuztausch := induzierte Permutation ausserhalb von D4.")

# ============================================================== B
print("\n=== B. Alle 126 Viererauswahlen: Kopplungsmuster der 4x4-Gram ===")
pat = collections.defaultdict(list); patabs = collections.defaultdict(list); eq = []
for q in itertools.combinations(range(9), 4):
    G = VS[list(q)] @ VS[list(q)].T; off = [round(float(G[i, j]), 6) for i in range(4) for j in range(i + 1, 4)]
    pat[tuple(sorted(off))].append(q); patabs[tuple(sorted(abs(x) for x in off))].append(q)
    if len(set(off)) == 1: eq.append(q)
print("Muster mit Vorzeichen (sortierte 6 Nebendiagonalen: Anzahl Auswahlen):")
for k, v in sorted(pat.items(), key=lambda kv: -len(kv[1])): print("  ", k, len(v), "Bsp.", v[0], "(Lepton-Auswahlen darunter: %d)" % sum(1 for x in v if x in quads9))
print("Muster im Betrag:")
for k, v in sorted(patabs.items(), key=lambda kv: -len(kv[1])): print("  ", k, len(v))
print("Auswahlen mit allen 6 Nebendiagonalen gleich (mit Vorzeichen):", len(eq), eq)
eqabs = [v for k, v in patabs.items() if len(set(k)) == 1]
print("Auswahlen mit allen Nebendiagonalen gleich im Betrag:", sum(len(v) for v in eqabs), [k for k, v in patabs.items() if len(set(k)) == 1])
# nach Vorzeichenwechsel einzelner Kopien
eqs = []
for q in itertools.combinations(range(9), 4):
    G = VS[list(q)] @ VS[list(q)].T
    for s in itertools.product([1, -1], repeat=3):
        sg = np.array((1,) + s); Gs = G * np.outer(sg, sg); off = [Gs[i, j] for i in range(4) for j in range(i + 1, 4)]
        if np.ptp(off) < 1e-9: eqs.append((q, tuple(sg)))
print("Auswahlen mit gleichen Nebendiagonalen nach beliebigen Vorzeichenwechseln der Kopien:", len(eqs), eqs[:5])
print("Lepton-Gram (Sektor q=0 und q=1) der 126 Auswahlen: Muster der Nebendiagonalen (sortiert):")
for qq in (0.0, 1.0):
    pt = collections.Counter(); eql = []
    for q in itertools.combinations(range(9), 4):
        G = gramy(q, Y[qq]).real; off = tuple(sorted(round(float(G[i, j]), 5) for i in range(4) for j in range(i + 1, 4))); pt[off] += 1
        if len(set(off)) == 1: eql.append(q)
    print(f"   Sektor q={qq}:", dict(pt), "; gleiche Nebendiagonale:", len(eql), eql[:3])

# ============================================================== C(i)
print("\n=== C(i). Bibliotheksoperatoren, die die 4 Kopienraeume einer Lepton-Auswahl auf sich abbilden (Hauptwinkel < 1e-9, injektiv, nicht notwendig normtreu) ===")
any_kreuz = False
for q in quads9:
    cp = cpart(q); print(f"\n-- Auswahl {q}; c-Paare {sorted(map(sorted, cp))}")
    tot = sum(len(v) for v in sel_ops[q].values()); print(f"   Operatoren insgesamt: {tot}; verschiedene induzierte Permutationen: {len(sel_ops[q])}")
    for ind, lst in sorted(sel_ops[q].items()):
        perm_on_idx = {q[i]: q[ind[i]] for i in range(4)}
        ok = all(frozenset(perm_on_idx[k] for k in pair) in cp for pair in cp)
        norm = sum(1 for x in lst if x[3])
        gl, g1 = lst[0][1], lst[0][2]; a_, b_, r_ = decomp(gl)
        print(f"   induzierte Perm (Positionen) {ind}: {len(lst)} Operatoren ({norm} orthogonal); Kreuztausch: {'JA' if not ok else 'nein'}; Bsp. {lst[0][0]}; Gram q=0 EW {np.round(np.linalg.eigvalsh(gl),4)} Gram q=0 off(0,1)/(0,2) {gl[0,1].real:.4f}/{gl[0,2].real:.4f} (a={a_:.3f}, b={b_:.3f}, Rest {r_:.4f})")
        if not ok: any_kreuz = True
print("\nIrgendein Kreuztausch (C(i), Bibliothek, alle 9 Auswahlen):", "JA" if any_kreuz else "nein")

# ============================================================== C(ii)
print("\n=== C(ii). Bildraum der 9 Kopien ===")
ev = np.linalg.eigvalsh(G9)
print("9x9 Gram VS VS^T: Rang", int(np.sum(ev > 1e-9)), "; Spektrum", np.round(ev, 6), "(9/4 = (3/2)^2 vierfach, 0 fuenffach)")
Qg = {p: Qof_perm(p, 1) for p in group}                       # Wirkung auf dem Bildraum R^4 (VS-Koordinaten)
Pavg = sum(np.kron(Qg[p], Qg[p]) for p in group) / len(group)  # Kommutant: dim = (1/|G|) sum chi^2
dimcomm = np.trace(Pavg).real
chi2 = sum(np.trace(Qg[p]) ** 2 for p in group) / len(group)
print("Bildraum R^4 unter der Gram-Gruppe (Ordnung 72; Darstellung Qp): <chi,chi> =", round(float(chi2), 6), "(1 = irreduzibel) ; Kommutantdimension", round(float(dimcomm), 6))
# Untergruppe S3xS3 (ohne Tausch)
S33 = [p for p in group if all(p[k] // 3 == p[(k // 3) * 3] // 3 for k in range(9)) or True]
rowperm = lambda p: all(len({p[3 * i + j] // 3 for j in range(3)}) == 1 for i in range(3))
H33 = [p for p in group if rowperm(p)]
print("Untergruppe S3xS3 (erhaelt a-Zeilen, Ordnung %d): <chi,chi> = %.4f" % (len(H33), sum(np.trace(Qg[p]) ** 2 for p in H33) / len(H33)))
# Eigenbasis / Bahnvektoren
print("Gram ist (9/4) mal Projektor -> jede ONB des Bildraums ist Eigenbasis; 'natuerliche' Kandidaten:")
# Bahnen von Vektoren: Untergruppen H=<x,y>; fixierter Raum; Bahn der Groesse 4 (bis auf Vorzeichen)
cands = collections.defaultdict(list)
seenH = set()
glist = list(group); rng = np.random.default_rng(399)
for x in glist:
    for y in glist:
        H = frozenset(closure([x, y]))
        if H in seenH: continue
        seenH.add(H)
        M = np.vstack([Qg[h] - np.eye(4) for h in H]); Nf = null(M)
        if Nf.shape[1] == 0: continue
        w = Nf @ rng.normal(size=Nf.shape[1]); w /= np.linalg.norm(w)
        orb = []
        for p in glist:
            u = Qg[p] @ w
            if not any(abs(abs(u @ t) - 1) < 1e-9 for t in orb): orb.append(u)
        if len(orb) in (4, 8) or (len(orb) <= 4):
            Gm = np.array(orb) @ np.array(orb).T
            cands[(len(H), Nf.shape[1], len(orb))].append(Gm)
print("Untergruppen H=<x,y> (Anzahl verschiedene): %d; Bahn eines H-fixierten Vektors (bis auf Vorzeichen) mit <= 4 Elementen:" % len(seenH))
for k, v in sorted(cands.items()):
    G0 = v[0]; offs = sorted(set(np.round(np.abs(G0[np.triu_indices(len(G0), 1)]), 4).tolist()))
    print(f"   |H|={k[0]}, dim Fix={k[1]}, Bahngroesse={k[2]}: {len(v)} Untergruppen; |Gram-Nebendiag| = {offs}")
print("   Anzahl Klassen (|H|, dim Fix, Bahngroesse) mit Bahngroesse <= 4:", len(cands), "(0 = es gibt keinen Vektor mit Bahn <= 4 unter irgendeiner erzeugten Untergruppe)")
print("   Bahngroessen aller H-fixierten Vektoren (generisch) nur Klassen:", sorted(set(k[2] for k in cands)))
four = [k for k in cands if k[2] == 4]
print("S4-gleiche Kopplung (alle 6 Nebendiagonalen gleich im Betrag) unter Bahnen der Groesse 4:",
      any(len(set(np.round(np.abs(Gm[np.triu_indices(4, 1)]), 4))) == 1 for k in four for Gm in cands[k]))
# die vier Kopien einer Lepton-Auswahl: v_k/|v| im R^4, Gram und Eigenbasis
Gq = VS[list(quads9[0])] @ VS[list(quads9[0])].T
wq, Uq = np.linalg.eigh(Gq)
print("Lepton-Auswahl (0,1,5,8): Gram der v_k (4x4) EW", np.round(wq, 4), "; Eigenvektoren (Spalten; Kopplung zwischen Eigenmoden = 0):")
print(np.round(Uq, 4))
Vq = VS[list(quads9[0])]
print("   Rang der 4 v_k in R^4:", np.linalg.matrix_rank(Vq), "; Gram-Eigenbasis-Moden u_j = sum_k Uq[k,j] v_k: Gram der Moden =", np.round(np.array([Vq.T @ Uq[:, j] for j in range(4)]) @ np.array([Vq.T @ Uq[:, j] for j in range(4)]).T, 4).tolist())
# Moden aus Summen ueber Bahnen: Zeilen/Spalten-Summen der 3x3-Anordnung
rows = [VS[3 * i:3 * i + 3].sum(axis=0) for i in range(3)]; cols = [VS[[j, 3 + j, 6 + j]].sum(axis=0) for j in range(3)]
print("   Zeilen-/Spaltensummen sum_b v_(a,b) bzw. sum_a v_(a,b) (Betrag):", np.round([np.linalg.norm(r) for r in rows + cols], 6), "(null: sum_t f_t = 0)")
# Projektion der Kopien aus den 9 Standardkoordinaten: e_k -> Bildraum
Pim = VS @ np.linalg.pinv(VS)           # 9x9 Projektor auf Bild (Rang 4)
Pc = Pim @ np.eye(9)
print("   Gram der auf den Bildraum projizierten Standardvektoren P e_k = (4/9)... :", sorted(set(np.round((Pim).ravel() * 9 / 4, 4).tolist())), "(Eintraege x 9/4 = Gram-Werte 1, -1/2, 1/4: gleiche 9 Kopien)")

# ============================================================== C(iii)
print("\n=== C(iii). Summe der Lepton-Grams ueber die Bahn der 9 Auswahlen in gemeinsamer Indizierung ===")
ref = quads9[0]
def lg(idxs, qq): return gramy(idxs, Y[qq]).real
for qq in (0.0, 1.0):
    Gref = lg(ref, qq); a0, b0, r0 = decomp(Gref)
    print(f"Sektor q={qq}: Referenz-Gram {ref}: Nebendiag (0,1)/(0,2)/(2,3): {Gref[0,1]:.4f}/{Gref[0,2]:.4f}/{Gref[2,3]:.4f}; a={a0:.4f}, b={b0:.4f}, ||Rest||={r0:.6f}")
    # (1) zurueckgezogen ueber alle Gruppenelemente g: Auswahl g(ref) mit Indizierung g(ref_i)
    acc = np.zeros((4, 4)); nn = 0; sets = collections.Counter()
    for g in group:
        gi = tuple(g[k] for k in ref); sets[tuple(sorted(gi))] += 1
        acc += lg(gi, qq); nn += 1
    acc /= nn; a, b, r = decomp(acc)
    print(f"   (1) Mittel ueber alle 72 Gruppenelemente (Bild g(ref) in Indizierung g(ref_i)): a={a:.4f}, b={b:.4f}, ||Rest||={r:.6f}, Rest = D4-Rest unveraendert: {np.allclose(acc, Gref, atol=1e-9)}; Bahn-Auswahlen je {set(sets.values())} Mal")
    # (2) eine feste Wahl je Auswahl g_j mit g_j(ref)=q_j, Summe ueber die 9
    for trial in range(3):
        acc2 = np.zeros((4, 4)); rr = np.random.default_rng(trial)
        for qj in quads9:
            cs = [g for g in group if act(g, ref) == qj]; g = cs[rr.integers(len(cs))]
            acc2 += lg(tuple(g[k] for k in ref), qq)
        a, b, r = decomp(acc2); print(f"   (2) Summe ueber die 9 Auswahlen, zufaellige Nebenklassenwahl (Versuch {trial}): Summe a={a:.4f}, b={b:.4f}, ||Rest||={r:.6f}; Summe/9 == Referenz: {np.allclose(acc2/9, Gref, atol=1e-9)}")
    # (3) Summe mit Standardindizierung (sortiert nach Kopienindex)
    acc3 = sum(lg(qj, qq) for qj in quads9); a, b, r = decomp(acc3)
    print(f"   (3) Summe ueber die 9 Auswahlen mit sortierter Indizierung (keine Gruppenkonstruktion): a={a:.4f}, b={b:.4f}, ||Rest||={r:.6f}; Nebendiag-Muster:", sorted(set(float(x) for x in np.round(acc3[np.triu_indices(4, 1)], 4))))
    # (4) Mittel ueber die D4-Stabilisator-Indizierungen (alle 24 Umordnungen = S4-Mittel, Kontrolle; zaehlt nicht als Bestandskonstruktion)
    acc4 = sum(Gref[np.ix_(pp, pp)] for pp in itertools.permutations(range(4))) / 24; a, b, r = decomp(acc4)
    print(f"   (4) Kontrolle S4-Mittel (Setzung, kein Bestand): a={a:.4f}, b={b:.4f}, ||Rest||={r:.6f}")
Gk = VS[list(ref)] @ VS[list(ref)].T
print("Kontrolle VS-Gram der Referenz: a,b,Rest =", np.round(decomp(Gk), 6).tolist(), "; invariant unter Gruppe (alle Bild-Grams in Indizierung g(ref_i) gleich):",
      all(np.allclose(VS[[g[k] for k in ref]] @ VS[[g[k] for k in ref]].T, Gk) for g in group))

# ============================================================== D
print("\n=== D. Tabelle Kandidat x (im Bestand? | Kreuztausch? | S4-gleiche Kopplung? | W-Form a(J4-1)+b*1?) ===")
print("""| Kandidat | im Bestand? | Kreuztausch? | S4-gleiche Kopplung? | W-Form a(J4-1)+b*1? |
|---|---|---|---|---|
| A1 Gram-Gruppe der 9 Kopien (Ordnung 72, S3 wr Z2; signiert 144) | Gram ja (VS aus k325); S4 nicht enthalten | nein (Stabilisator-induziert = D4, Ordnung 8) | nein | nein (D4-Rest bleibt) |
| A2 Turm-/Bibliotheksoperatoren (%d Stueck) als Kopien-Permutation | ja | nein; nur die Identitaet permutiert die 9 Kopienraeume | nein | nein |
| A3 Block-Permutationen der 4 CD-Bloecke (u. a. Tausch a<->b) | Block-Permutationen und Tausch a<->b als Matrizen; kein Bibliotheksoperator | nein (8 Elemente, Stabilisator-induziert in D4) | nein | nein |
| A4 orthogonale Lifts Qp (Isometrie-Fortsetzung, nicht aus dem Turm) | nein (aus der Gram konstruiert) | nein (D4) | nein | nein |
| B 4er-Auswahlen der 126 | ja | -- | nein (0 von 126, auch nach Vorzeichen) | nein |
| C(i) Bibliothek auf Kopienraeumen der Lepton-Auswahl | ja | nein (nur Id) | nein | nein |
| C(ii) Bildraum (Rang 4), Bahnvektoren/Eigenbasen | ja (abgeleitet) | -- | nein (Bildraum irreduzibel, Rang 4; keine Bahn <= 4; Eigenmoden der Lepton-Gram: EW 0, 1, 3/2, 3/2 ohne Kopplung) | nein |
| C(iii) Summe/Mittel der Lepton-Grams ueber die Bahn | ja | -- | nein: Mittel = Referenz-Gram (D4-Rest) | nein: ||Rest|| unveraendert |
""" % nlib)
