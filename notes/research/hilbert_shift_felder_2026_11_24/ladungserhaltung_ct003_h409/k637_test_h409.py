"""H409 (k637): Ladungserhaltung unter der Zeit (CT-003).  Vorab: Vorab_H409.md.  Teile A, C (B, D = Katalog k637_katalog.md).  OHNE Urteil.
Aufruf aus diesem Ordner: python3 k637_test_h409.py > k637_out.txt   (numpy; Pfade relativ zum Skript).
Bausteine (Kopie aus ../bruecke_ladung_zeit_h407/k635_test_h407.py und ../ladung_kopie_uhr_h408/k636_test_h408.py): Cayley-Dickson-Produkt, L, R, G, K, KGK,
Bestandsladungen Q^L_u, Q^R_u, P0, P3, P3bar, psi, su(3)_c aus ../../op3_family_su2_right_action_2026_11_14.py (fs.setup()).
Konvention Qbar: komplexe Konjugation der Matrixeintraege in der reellen Basis e_0..e_15 (wie op3_sedenion_charge_2026_11_13.py, N3: Q.conj() = 1 - Q)."""
import importlib.util, io, contextlib, itertools, os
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
assert nrm(np.imag(PSI)) < 1e-14; PSI = np.real(PSI)
def QL(u): return P0 @ (0.5 * I16 - 0.5j * Lop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
def QR(u): return P0 @ (0.5 * I16 - 0.5j * Rop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
REF = {"Q^L_{+e8}": QL(E[8]), "Q^L_{-e8}": QL(-E[8]), "Q^R_{+e8}": QR(E[8]), "Q^R_{-e8}": QR(-E[8])}
SPECSET = [0.0, 1 / 3, 2 / 3, 1.0]; SPEC_MULT = {0.0: 2, 1 / 3: 6, 2 / 3: 6, 1.0: 2}
print("=" * 112); print("H409 (k637): Ladungserhaltung unter der Zeit (CT-003).  Python (numpy), Sedenionen 16-dim"); print("=" * 112)
print(f"Bausteine: Q_* = Q^L_e8 gleich fs-Q_*: {nrm(REF['Q^L_{+e8}']-Qstar_fs):.1e}; psi^3 = 1: {nrm(np.linalg.matrix_power(PSI,3)-I16):.1e}; "
      f"G antisymmetrisch: {nrm(G+G.T):.1e}; su(3)_c: {len(SU3)} Erzeuger, reell: {max(nrm(np.imag(s)) for s in SU3):.1e}, [su3, G] max {max(nrm(comm(s, G)) for s in SU3):.1e}, "
      f"[su3, K]: {max(nrm(comm(s, K)) for s in SU3):.1e}; Raenge P0, P3, P3bar: {int(round(np.trace(P0).real))}, {int(round(np.trace(P3).real))}, {int(round(np.trace(P3b).real))}")

# ============================================================================ TEIL A
print("\n##### TEIL A (nicht blind, exakt in Wolfram; hier numerisch): exp(tG), exp((2 pi/3) G) = -psi #####")
def expm_skew(A):   # A reell antisymmetrisch (oder normal): exp ueber Eigenzerlegung
    w, V = np.linalg.eig(A.astype(complex)); return (V @ np.diag(np.exp(w)) @ np.linalg.inv(V))
U = expm_skew((2 * np.pi / 3) * G)
print(f"  G^2 diagonal mit -9/4 auf span(e0,e8), -1/4 auf den 14 Richtungen: Abweichung {max(abs(np.diag(G@G)[[0,8]]+9/4).max(), abs(np.diag(G@G)[[i for i in range(16) if i not in (0,8)]]+1/4).max()):.1e}, "
      f"G^2 - diag: {nrm(G@G-np.diag(np.diag(G@G))):.1e}")
print(f"  exp((2pi/3) G) = -psi: |U + psi| = {nrm(U + PSI):.2e}  (|U - psi| = {nrm(U - PSI):.3f})")
print(f"  exp(2 (2pi/3) G) = psi^2 (= (-psi)^2): {nrm(expm_skew(2*(2*np.pi/3)*G) - PSI@PSI):.2e}; exp(3 (2pi/3) G) = exp(2 pi G) = -1: {nrm(expm_skew(2*np.pi*G) + I16):.2e}")
print("  Allgemein exp(tG): Kern span(e0,e8): Drehung mit Winkel (3/2)t in der Ebene (e0,e8); Richtungen (14): Drehung mit Winkel t/2 in sieben Ebenen (e_i, e_(i+8)) fuer i = 1..7:")
for t in (0.7, 2 * np.pi / 3, 2 * np.pi):
    Ut = expm_skew(t * G).real
    c3, s3, c1, s1 = np.cos(1.5 * t), np.sin(1.5 * t), np.cos(0.5 * t), np.sin(0.5 * t)
    # Vorzeichen aus G e0 und G e1
    ge0 = G[:, 0]; ge1 = G[:, 1]
    ref = np.eye(16)
    ref[np.ix_([0, 8], [0, 8])] = [[c3, np.sign(G[0, 8]) * s3], [np.sign(G[8, 0]) * s3, c3]]
    for i in range(1, 8):
        ref[np.ix_([i, i + 8], [i, i + 8])] = [[c1, np.sign(G[i, i + 8]) * s1], [np.sign(G[i + 8, i]) * s1, c1]]
    print(f"    t = {t:.6f}: |exp(tG) - Drehmodell| = {nrm(Ut-ref):.1e}; G[0,8] = {G[0,8]:+.2f}, G[1,9] = {G[1,9]:+.2f}, G[9,1] = {G[9,1]:+.2f}")
print(f"  Bahn exp(tG): Periode 4 pi (t = 4 pi gibt 1, t = 2 pi gibt -1): |exp(4piG) - 1| = {nrm(expm_skew(4*np.pi*G)-I16):.1e}; "
      f"psi = -exp((2pi/3)G) liegt im Fluss: ja (t0 = 2pi/3 + 2pi, d.h. psi = exp((2pi/3 + 2pi) G)): {nrm(expm_skew((2*np.pi/3+2*np.pi)*G) - PSI):.1e}")
print(f"  Folge: [Q,G] = 0 => [Q, exp(tG)] = 0 fuer alle t => [Q, psi] = 0.  Gegenrichtung (Test): ‖[psi, G]‖ = {nrm(comm(PSI, G)):.1e} (psi vertauscht mit G)")

# ============================================================================ TEIL C
def commutant(gens, tol=1e-9):
    """Komplexer Kommutant: Q mit [Q,X]=0 fuer alle X; Loesung als Basis (Liste von 16x16-komplex)."""
    M = np.vstack([np.kron(I16, X.T) - np.kron(X, I16) for X in gens]).astype(complex)   # vec zeilenweise
    u, s, vh = np.linalg.svd(M)
    r = int(np.sum(s > tol)); basis = [vh[k].conj().reshape(N, N) for k in range(r, vh.shape[0])]
    return basis
def real_antisym_commutant(gens, tol=1e-9):
    """Reelle antisymmetrische A mit [A,X] = 0: Basis."""
    idx = [(i, j) for i in range(N) for j in range(i + 1, N)]
    cols = []
    for (i, j) in idx:
        B = np.zeros((N, N)); B[i, j] = 1; B[j, i] = -1; cols.append(B)
    M = np.array([np.concatenate([comm(B, X).reshape(-1) for X in gens]) for B in cols]).T
    u, s, vh = np.linalg.svd(M); r = int(np.sum(s > tol))
    out = []
    for k in range(r, vh.shape[0]):
        A = sum(vh[k][m] * cols[m] for m in range(len(cols))); out.append(A)
    return out
def isotypes(gens, basis):
    """Isotyp-Zerlegung ueber das Zentrum des Kommutanten.  Rueckgabe: Liste (Projektor P_i, dim V_i, Multiplizitaet m_i)."""
    # Zentrum: Z = {z in C : [z, c] = 0 fuer alle c in C}
    nb = len(basis)
    M = np.array([np.concatenate([comm(z, c).reshape(-1) for c in basis]) for z in basis]).T
    u, s, vh = np.linalg.svd(M); r = int(np.sum(s > 1e-9))
    zc = [vh[k].conj() for k in range(r, nb)]
    Zb = [sum(c[m] * basis[m] for m in range(nb)) for c in zc]
    rng = np.random.default_rng(409)
    Zg = sum(rng.normal() * z + 1j * rng.normal() * z for z in Zb)
    w, V = np.linalg.eig(Zg)
    # gruppiere Eigenwerte
    groups = []
    for k in range(N):
        for g in groups:
            if abs(w[g[0]] - w[k]) < 1e-7: g.append(k); break
        else: groups.append([k])
    out = []
    for g in groups:
        # Projektor auf Eigenraum (Z normal): orthonormale Basis ueber SVD des Eigenraums
        Vg = V[:, g]; Qm, _ = np.linalg.qr(Vg); P = Qm @ Qm.conj().T
        dimC = sum(1 for _ in [0])  # Platzhalter
        out.append(P)
    return out, len(zc)
def structure(gens, name):
    basis = commutant(gens); nb = len(basis)
    projs, zdim = isotypes(gens, basis)
    print(f"  Kommutant von {name}: komplexe Dimension {nb}; Zentrum Dimension {zdim} (= Zahl der Isotypen); Isotypen:")
    info = []
    for P in projs:
        dimV = int(round(np.trace(P).real))
        dimCi = sum(1 for _ in [0])
        # Dimension des Kommutanten in diesem Block
        Mi = [P @ b @ P for b in basis]
        A = np.array([m.reshape(-1) for m in Mi]).T
        dc = int(np.linalg.matrix_rank(A, tol=1e-8)); m = int(round(np.sqrt(dc)))
        info.append((P, dimV, m, dimV // m))
    for k, (P, dimV, m, d) in enumerate(info):
        print(f"    Isotyp {k}: Dimension {dimV} = Multiplizitaet {m} x Irrep-Dimension {d}; Kommutant-Block M_{m} (Dimension {m*m})")
    print(f"    Summe m_i^2 = {sum(m*m for _,_,m,_ in info)} (= Kommutant-Dimension {nb}: {sum(m*m for _,_,m,_ in info)==nb}); Summe der Dimensionen {sum(d for _,d,_,_ in info)}")
    return basis, info
def label_proj(P, gens_named):
    """Erwartungswerte der Erzeuger auf einem Isotyp (nur G, psi, P3, P3b, P0)."""
    d = np.trace(P).real; out = {}
    for n, X in gens_named.items(): out[n] = np.trace(P @ X) / d
    return out
def search(gens, name, extra=None):
    print(f"\n  ===== Suche mit X = {name} =====")
    basis, info = structure(gens, name)
    A_basis = real_antisym_commutant(gens)
    r = len(A_basis)
    ab = max(nrm(comm(A_basis[i], A_basis[j])) for i in range(r) for j in range(r)) if r else 0.0
    print(f"  Reelle antisymmetrische A im Kommutanten (Q = 1/2 + i A erfuellt hermitesch und Qbar = 1 - Q  <=>  A reell antisymmetrisch): Dimension r = {r}; abelsch: max|[A_i,A_j]| = {ab:.1e}")
    # Gemeinsame Diagonalisierung (abelsch): Gewichte w_j in R^r mit A(t) v_j = i (w_j . t) v_j
    rng = np.random.default_rng(1409)
    c = rng.normal(size=r)
    Agen = sum(c[k] * A_basis[k] for k in range(r))
    w, V = np.linalg.eig(Agen.astype(complex))
    # Eigenraeume gruppieren ueber Gewichtsvektoren
    wts = []
    for k in range(N):
        v = V[:, k] / np.linalg.norm(V[:, k])
        wv = np.array([ (v.conj() @ A_basis[a] @ v) / 1j for a in range(r)]).real
        wts.append((np.round(wv, 6), k))
    groups = {}
    for wv, k in wts: groups.setdefault(tuple(wv + 0.0), []).append(k)
    print(f"  Gewichtsraeume (gemeinsame Eigenraeume von A(t) = sum t_k A_k): {len(groups)}; Dimensionen {sorted(len(v) for v in groups.values())}")
    gk = sorted(groups.keys(), key=lambda kk: (-len(groups[kk]), kk)); W = np.array(gk); mult = [len(groups[kk]) for kk in gk]; nw = len(W)
    rkW = np.linalg.matrix_rank(W, tol=1e-6) if r else 0
    # Gewichtsraum-Projektoren P_j (orthonormal), Etiketten: Farbe, <G>/i, <KGK>/i, <psi>
    PJ = []; LAB = []
    for jj, kk in enumerate(gk):
        Vg = V[:, groups[kk]]; Qm, _ = np.linalg.qr(Vg); Pw = Qm @ Qm.conj().T; dw = len(groups[kk]); PJ.append(Pw)
        col = "neutral" if abs(np.trace(Pw @ P0) - dw) < 1e-6 else ("3" if abs(np.trace(Pw @ P3) - dw) < 1e-6 else ("3bar" if abs(np.trace(Pw @ P3b) - dw) < 1e-6 else "gemischt"))
        g_ = np.trace(Pw @ G) / dw / 1j; kg_ = np.trace(Pw @ KGK) / dw / 1j; ps_ = np.trace(Pw @ PSI) / dw
        LAB.append((col, dw, round(g_.real, 4), round(kg_.real, 4), np.round(ps_, 3), jj))
        print(f"    Gewichtsraum {jj}: Farbe {col}, Dimension {dw}, <G>/i = {g_.real:+.3f}, <KGK>/i = {kg_.real:+.3f}, <psi> = {np.round(ps_, 3)}")
    print(f"  Rang der Gewichtsmatrix: {rkW} von r = {r}  (Gewichte der {nw} Gewichtsraeume bezueglich der A_k; die {nw} Projektoren spannen die {r+0} reellen + konj. Struktur des Kommutanten)")
    sols = []
    for assign in itertools.product(SPECSET, repeat=nw):
        mm = {q: 0 for q in SPECSET}
        for q, m in zip(assign, mult): mm[q] += m
        if any(mm[q] != SPEC_MULT[q] for q in SPECSET): continue
        Q = sum(q * Pw for q, Pw in zip(assign, PJ)).astype(complex)
        if nrm(Q.conj() - (I16 - Q)) > 1e-8: continue
        sols.append((Q, assign))
    print(f"  Zahl der Loesungen Q = sum_j q_j P_j (q_j in {{0,1/3,2/3,1}}, Spektrum 0(2), 1/3(6), 2/3(6), 1(2), hermitesch, Qbar = 1 - Q): {len(sols)}")
    print(f"  (Q ist diagonal in den Gewichtsraeumen, weil jedes hermitesche Q mit Qbar = 1 - Q im Kommutanten die Form 1/2 + iA mit A reell antisymmetrisch im Kommutanten hat und diese A (abelsch) gemeinsam diagonalisiert werden; Kontrolle: Dimension der Loesungsmenge 1/2 + iA ist r = {r}, die Spektralbedingung legt A bis auf endlich viele Punkte fest, da Rang W = r.)")
    res = []
    for Q, assign in sols:
        A = (Q - 0.5 * I16) / 1j
        ev = np.round(np.linalg.eigvalsh((Q + Q.conj().T) / 2), 6)
        okspec = all(np.sum(np.abs(ev - q) < 1e-6) == SPEC_MULT[q] for q in SPECSET)
        okc = nrm(Q.conj() - (I16 - Q)); okh = nrm(Q - Q.conj().T); okx = max(nrm(comm(Q, X)) for X in gens); oksu3 = max(nrm(comm(Q, s)) for s in SU3)
        n3 = nrm(Q @ P3 - (2 / 3) * P3) + nrm(Q @ P3b - (1 / 3) * P3b)
        dist = {nm: nrm(Q - Qr) for nm, Qr in REF.items()}; best = min(dist, key=dist.get)
        inA = max(nrm(A - sum(np.trace(A_basis[a].T @ A) / np.trace(A_basis[a].T @ A_basis[a]) * A_basis[a] for a in range(r))), 0) if False else 0.0
        res.append(dict(assign=assign, LAB=LAB, Q=Q, spec=okspec, c=okc, h=okh, x=okx, su3=oksu3, n3=n3, dist=dist, best=best, ev=ev))
    return res
def report(res, name):
    print(f"\n  --- Loesungsliste fuer {name}: {len(res)} Loesungen ---")
    n3 = 0
    for k, d in enumerate(res):
        Q = d["Q"]
        # Kern
        w, V = np.linalg.eigh((Q + Q.conj().T) / 2); Nv = V[:, np.abs(w) < 1e-6]
        Pn = Nv @ Nv.conj().T
        invN = nrm((I16 - Pn) @ PSI @ Pn)
        evpsi = np.linalg.eigvals(Nv.conj().T @ PSI @ Nv) if invN < 1e-8 else None
        evG = np.linalg.eigvals(Nv.conj().T @ G @ Nv) if nrm((I16 - Pn) @ G @ Pn) < 1e-8 else None
        # Kern-Spektrum: Q auf Kern 0 (2)
        # Typ im neutralen Block H_n: Abstand von P0 Q P0 zu Referenzen
        hn_d = {nm: nrm(P0 @ (Q - Qr) @ P0) for nm, Qr in REF.items()}
        hbest = min(hn_d, key=hn_d.get)
        # farbig: Q auf P3: Eigenwerte, Q auf P3b
        isN3 = d["n3"] < 1e-6; n3 += isN3
        ev3 = np.round(np.linalg.eigvalsh(((P3 @ Q @ P3 + P3.conj().T @ Q.conj().T @ P3.conj().T) / 2)[np.ix_(*[np.where(np.abs(np.diag(P3)) > 1e-9)[0]]*2)]) if False else [], 3)
        evP3 = np.round(np.sort(np.linalg.eigvalsh(Q)[:0]), 3)
        # Q auf 3-Teil / 3bar-Teil: Spur
        t3 = (np.trace(P3 @ Q) / 6).real; t3b = (np.trace(P3b @ Q) / 6).real
        # G-Eigenwert-Etikett der Kern-Vektoren
        lab = "; ".join(f"{lb[0]}({lb[2]:+.1f}) -> {q:.3f}" for lb, q in zip(d['LAB'], d['assign']))
        print(f"    Loesung {k+1:2d}: Zuordnung Gewichtsraum (Farbe, <G>/i) -> q: {lab}")
        print(f"    Loesung {k+1:2d}: Spektrum ok {d['spec']}, hermitesch {d['h']:.1e}, Qbar-(1-Q) {d['c']:.1e}, [Q,X] {d['x']:.1e}, [Q,su3] {d['su3']:.1e}; "
              f"Mittel Q auf P3 = {t3:.4f}, auf P3bar = {t3b:.4f} (N3: 3 -> 2/3 : {isN3}); "
              f"naechste Bestandsladung (ganz S): {d['best']} Abstand {d['dist'][d['best']]:.4f}; neutraler Block H_n: {hbest} Abstand {hn_d[hbest]:.1e}")
        print(f"                 Kern N = ker Q: Dimension {Nv.shape[1]}, psi-invariant: {invN < 1e-8}, psi auf N: Eigenwerte {np.round(evpsi, 4) if evpsi is not None else 'N nicht psi-invariant (Leck %.3f)' % invN}; "
              f"G auf N: {np.round(evG, 4) if evG is not None else 'N nicht G-invariant'}")
    print(f"    Anzahl Loesungen mit N3 (3 -> 2/3, 3bar -> 1/3): {n3} von {len(res)}")
    return n3
RESULT = {}
for nm, gens in (("G, su(3)_c", [G] + SU3), ("KGK, su(3)_c", [KGK] + SU3), ("psi, su(3)_c", [PSI] + SU3)):
    print(f"\n##### TEIL C: {nm} #####")
    res = search(gens, nm.split(",")[0]); RESULT[nm] = res
    report(res, nm)
# Kombination G und psi: Kontrolle (psi im Fluss von G -> gleicher Kommutant)
print("\n##### Kontrolle: Kommutant von {G, psi, su(3)_c} (psi liegt im Fluss von G) und {G, KGK, su(3)_c} #####")
print(f"  dim Kommutant {{G, psi, su3}} = {len(commutant([G, PSI] + SU3))}; dim Kommutant {{G, su3}} = {len(commutant([G] + SU3))}; dim Kommutant {{KGK, su3}} = {len(commutant([KGK] + SU3))}; "
      f"dim Kommutant {{psi, su3}} = {len(commutant([PSI] + SU3))}; dim Kommutant {{G, KGK, su3}} = {len(commutant([G, KGK] + SU3))}; dim Kommutant {{su3}} = {len(commutant(SU3))}; dim Kommutant {{G}} = {len(commutant([G]))}; dim Kommutant {{psi}} = {len(commutant([PSI]))}")
# Mengenvergleich
def keyset(res): return {tuple(np.round(d["Q"].reshape(-1), 4)) for d in res}
kG, kK, kP = (keyset(RESULT[n]) for n in ("G, su(3)_c", "KGK, su(3)_c", "psi, su(3)_c"))
print(f"\n  Mengenvergleich: |G| = {len(kG)}, |KGK| = {len(kK)}, |psi| = {len(kP)}; G = psi als Mengen: {kG == kP}; G subset psi: {kG <= kP}; G = KGK: {kG == kK}; G cap KGK: {len(kG & kK)}")
# Welche der vier Bestandsladungen liegen in der Menge?
for nm, Qr in REF.items():
    inG = any(nrm(Qr - d["Q"]) < 1e-6 for d in RESULT["G, su(3)_c"]); inK = any(nrm(Qr - d["Q"]) < 1e-6 for d in RESULT["KGK, su(3)_c"]); inP = any(nrm(Qr - d["Q"]) < 1e-6 for d in RESULT["psi, su(3)_c"])
    print(f"  {nm}: in der G-Menge {inG}; KGK-Menge {inK}; psi-Menge {inP}; |[Q,G]| = {nrm(comm(Qr,G)):.1e}; |[Q,KGK]| = {nrm(comm(Qr,KGK)):.1e}; |[Q,psi]| = {nrm(comm(Qr,PSI)):.1e}")
# Auch Bestandsladungen mit anderen Achsen: Q^L_{e7}: in psi-Menge?
for nm, Qr in (("Q^L_{e7}", QL(E[7])), ("Q^L_{e15}", QL(E[15])), ("Q^R_{e7}", QR(E[7]))):
    print(f"  Kontrolle {nm}: in G-Menge {any(nrm(Qr - d['Q'])<1e-6 for d in RESULT['G, su(3)_c'])}; psi-Menge {any(nrm(Qr - d['Q'])<1e-6 for d in RESULT['psi, su(3)_c'])}; |[Q,G]| = {nrm(comm(Qr,G)):.3f}; |[Q,psi]| = {nrm(comm(Qr,PSI)):.3f}")

print("\n##### Zusammenfassung Teil C #####")
for nm in ("G, su(3)_c", "KGK, su(3)_c", "psi, su(3)_c"):
    R_ = RESULT[nm]; n3 = [d for d in R_ if d["n3"] < 1e-6]
    names = sorted({min(d["dist"], key=d["dist"].get) for d in n3}); dmax = max(min(d["dist"].values()) for d in n3)
    typ = {}
    for d in R_:
        hn = {n_: nrm(P0 @ (d["Q"] - Qr) @ P0) for n_, Qr in REF.items()}; b = min(hn, key=hn.get); typ[b] = typ.get(b, 0) + 1
    print(f"  {nm}: {len(R_)} Loesungen (endlich; Rang der Gewichte = r); davon mit 3 -> 2/3, 3bar -> 1/3: {len(n3)} = {names} (groesster Abstand zur Bestandsladung {dmax:.1e}); "
          f"neutraler Block H_n der {len(R_)} Loesungen nach Typ: {typ}; alle {len(R_)} haben Kern N der Dimension {set(int(round(np.sum(np.abs(d['ev']) < 1e-6))) for d in R_)} und psi-invariantes N")

# ============================================================================ ZUSATZ (nach der Hauptrechnung; zaehlt nicht fuer das Urteil)
print("\n##### ZUSATZ (fuer den Katalog, B2): die vier N3-Loesungen = Q^{L,R}_{+-e8}: psi-Sektoren, Kern N, Seitenwirkung #####")
omega = np.exp(2j * np.pi / 3)
def psi_proj(lam): return sum((np.conj(lam) ** k) * np.linalg.matrix_power(PSI, k) for k in range(3)) / 3
SPEC = {"nu (q=0, farblos)": lambda Q: (P0, 0.0), "e+ (q=1, farblos)": lambda Q: (P0, 1.0), "u (3, q=2/3)": lambda Q: (P3, 2 / 3), "dbar (3bar, q=1/3)": lambda Q: (P3b, 1 / 3)}
def dim_species(Q, Pcol, q, Ppsi):
    Pq = np.eye(N, dtype=complex)
    for q2 in SPECSET:
        if abs(q2 - q) > 1e-9: Pq = Pq @ (Q - q2 * I16) / (q - q2)
    return float(np.real(np.trace(Ppsi @ Pcol @ Pq)))
x_names = ("e7", "e8", "e15"); xidx = (7, 8, 15)
for nm, Q in REF.items():
    print(f"  --- {nm} ---")
    for lamn, lam in (("1", 1.0), ("omega", omega), ("omegabar", np.conj(omega))):
        Pp = psi_proj(lam)
        dims = {sn: dim_species(Q, *f(Q), Pp) for sn, f in SPEC.items()}
        print(f"    psi = {lamn}: " + ", ".join(f"{sn} {dims[sn]:.0f}" for sn in SPEC))
    # Kern N und ihre Beschreibung
    w, V = np.linalg.eigh(Q); Nv = V[:, np.abs(w) < 1e-9]; Pn = Nv @ Nv.conj().T
    cands = {}
    for s8, nm8 in ((1, "+"), (-1, "-")):
        for s15, nm15 in ((1, "+"), (-1, "-")):
            v1 = (E[0] + 1j * s8 * E[8]) / np.sqrt(2); v2 = (E[7] + 1j * s15 * E[15]) / np.sqrt(2)   # span(1 +- i e8, e7 +- i e15)
            cands[f"span(1 {nm8} i e8, e7 {nm15} i e15)"] = nrm(Pn - (np.outer(v1, v1.conj()) + np.outer(v2, v2.conj())))
    bestc = min(cands, key=cands.get)
    print(f"    N = ker Q, dim {Nv.shape[1]}: = {bestc} (Projektor-Abstand {cands[bestc]:.1e}; die drei anderen Vorzeichenwahlen {', '.join(f'{v:.2f}' for k_, v in cands.items() if k_ != bestc)}); psi|N Eigenwerte: {np.round(np.linalg.eigvals(Nv.conj().T @ PSI @ Nv), 4)}")
    cl = [nrm(comm(Q, Lop(E[i]))) for i in xidx]; cr = [nrm(comm(Q, Rop(E[i]))) for i in xidx]
    print(f"    |[Q, L_x]| fuer x = e7, e8, e15: {np.round(cl, 4)}; |[Q, R_x]|: {np.round(cr, 4)}")
    Nrm = {}
    for side, Op in (("L", Lop), ("R", Rop)):
        invs = [nrm((I16 - Pn) @ (1j * Op(E[i])) @ Pn) for i in xidx]
        Ms = [Nv.conj().T @ (1j * Op(E[i])) @ Nv for i in xidx]
        sq = [nrm(M @ M - np.eye(2)) for M in Ms]; ac = [nrm(Ms[a] @ Ms[b] + Ms[b] @ Ms[a]) for a in range(3) for b in range(a + 1, 3)]
        print(f"    N invariant unter i{side}_x (Leck e7, e8, e15): {np.round(invs, 3)}; auf N: (i{side}_x)^2 - 1: {np.round(sq, 3)}, Antikommutatoren {np.round(ac, 3)}")
print("Ende k637.")
