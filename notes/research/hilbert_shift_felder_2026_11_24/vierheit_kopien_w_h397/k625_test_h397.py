"""H397 k625: Sind die vier Kopien (H142/H146/H147) dieselbe Vierheit wie die W-Vierheit g(J4-1) auf (A, B, e0, e8)? Vorab: Vorab_H397.md.
Kopienkonstruktion aus ../generationszahl_h138/k325 und k326 (per exec, wie k329), Gram wie k329, Kernoperatoren wie ../psi_perp_kern_h395/k623.
Aufruf: python3 k625_test_h397.py > k625_out.txt   (Pfade relativ zu diesem Skript). OHNE Urteil."""
import os, io, contextlib, itertools, numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); H138 = os.path.join(HERE, '..', 'generationszahl_h138')
os.chdir(H138)
with contextlib.redirect_stdout(io.StringIO()):
    src = open('k326_fuenf_kopien.py').read().split('TR = (1, 1, 1, 1, 1)')[0]
    exec(src)
os.chdir(HERE)
TOL = 1e-9
Q8 = B[0] @ Q[0] @ B[0].T
w_, U_ = np.linalg.eigh(Q8)
Y = {round(float(q), 6): U_[:, np.abs(w_ - q) < 1e-6][:, 0] for q in np.unique(np.round(w_, 6))}
SECT = {0.0: "Lepton q=0", 1.0: "Lepton q=1", 0.333333: "Farbe q=1/3", 0.666667: "Farbe q=2/3"}
def gram(idx, y):
    X = np.array([B[k].T @ y for k in idx]); return X.conj() @ X.T
J4 = np.ones((4, 4)); I4 = np.eye(4)
perms = list(itertools.permutations(range(4)))
def pmat(p):
    P = np.zeros((4, 4))
    for i, j in enumerate(p): P[j, i] = 1
    return P
def pgroup(G):
    return [p for p in perms if np.abs(pmat(p) @ G @ pmat(p).T - G).max() < TOL]
def sgroup(G):   # vorzeichenbehaftete Permutationen (monomial), Gram erhalten
    n = 0
    for p in perms:
        for s in itertools.product([1, -1], repeat=4):
            M = pmat(p) @ np.diag(s)
            if np.abs(M @ G @ M.T - G).max() < TOL: n += 1
    return n
def cvec(idx):
    V4 = VS[list(idx)]; Nu = null(np.vstack([V4.T, np.ones(4)])) if 'null' in globals() else None
    return Nu
def null(A, tol=1e-10):
    _, s, vt = np.linalg.svd(A); return vt[int(np.sum(s > tol)):].T
def cline(idx):
    Nu = null(np.vstack([VS[list(idx)].T, np.ones((1, 4))]))
    if Nu.shape[1] != 1: return None, Nu.shape[1]
    c = Nu[:, 0]; c = c / np.abs(c).max()
    if c[np.argmax(np.abs(c) > 1e-9)] < 0: c = -c
    return c, 1
def sgnpat(c):
    if c is None: return "-"
    return "(" + ",".join("%+d" % int(np.sign(round(x, 6))) if abs(x) > 1e-9 else "0" for x in c) + ")"
def decomp(G):
    A = np.array([J4.ravel(), I4.ravel()]).T; sol = np.linalg.lstsq(A, G.real.ravel(), rcond=None)[0]
    R = G - sol[0] * J4 - sol[1] * I4; return sol[0], sol[1], np.linalg.norm(R)
def exch_fit(G, c):
    X = G.real - np.diag(np.diag(G.real)); Ex = J4 - I4
    a = (X.ravel() @ Ex.ravel()) / (Ex.ravel() @ Ex.ravel()); r1 = np.linalg.norm(X - a * Ex)
    out = dict(a=a, r1=r1, nX=np.linalg.norm(X))
    if c is not None:
        ch = c / np.linalg.norm(c); Pi = I4 - np.outer(ch, ch)
        Xp = Pi @ X @ Pi; Ep = Pi @ Ex @ Pi; a2 = (Xp.ravel() @ Ep.ravel()) / (Ep.ravel() @ Ep.ravel())
        out.update(a2=a2, r2=np.linalg.norm(Xp - a2 * Ep), nXp=np.linalg.norm(Xp))
        Cc = np.outer(ch, ch) - np.diag(np.diag(np.outer(ch, ch)))
        M = np.array([Ex.ravel(), Cc.ravel()]).T; sol = np.linalg.lstsq(M, X.ravel(), rcond=None)[0]
        out.update(a3=sol[0], t3=sol[1], r3=np.linalg.norm(X - sol[0] * Ex - sol[1] * Cc))
    return out
def lead_weights(G, c):
    lam, E = np.linalg.eigh(G.real); top = lam[-1]; deg = int(np.sum(np.abs(lam - top) < 1e-8))
    v = E[:, -1]; wt = np.abs(v)**2; res = dict(lam=lam, deg=deg, w=wt)
    if c is not None:
        neg = [k for k in range(4) if c[k] < -1e-9]; pos = [k for k in range(4) if c[k] > 1e-9]
        for name, pr in (("c=-1-Paar", neg), ("c=+1-Paar", pos)):
            rest = [k for k in range(4) if k not in pr]; ww = sorted([wt[rest[0]], wt[rest[1]], wt[pr[0]] + wt[pr[1]]])
            res[name] = ww; res[name + "_d"] = np.linalg.norm(np.array(ww) - np.array([.25, .25, .5]))
        res['overlap_c'] = abs(v @ c) / np.linalg.norm(c)
    return res
quads9 = [(0, 1, 5, 8), (0, 2, 4, 7), (0, 3, 7, 8), (0, 4, 5, 6), (1, 2, 3, 6), (1, 3, 5, 7), (1, 4, 6, 8), (2, 3, 4, 8), (2, 5, 6, 7)]
print("=" * 100); print("H397 (k625): vier Kopien vs. W-Vierheit; Python/numpy numerisch (Toleranz %.0e); Kopien aus k325/k326, Gram wie k329" % TOL); print("=" * 100)
print("Ladungen der Oktonion-Kopie (Y):", sorted(Y))
print("Gram G_kl = <iota_k y, iota_l y> = |y0|^2 + |y_im|^2 (v_k.v_l): analytisch geprueft in A.")
# Kopiengram der Vektoren v
print("\n=== A. 9 H142-Auswahlen mit Kern enthaelt 0 und 1 (quads aus k329) ===")
Gv = VS @ VS.T
print("Gram der v_k (9 Kopien): Eintraege", sorted(set(np.round(Gv.ravel(), 6))))
rowsA = []
for idx in quads9:
    c, nd = cline(idx); r = run(idx, (1, 1, 1, 1))
    print(f"\n-- Auswahl {idx} = {[lab(i) for i in idx]}; Rang v {r['rank_v']}, dim Kern {r['dimK']}, dim W {r['dimW']}, Ladungsspektrum W {r['specW']}, Lepton (q=0 und 1 in W): {r['n0']>0 and r['n1']>0}")
    print(f"   Linie c: Nulldim {nd}, c = {np.round(c, 6) if c is not None else None}, Vorzeichenmuster {sgnpat(c)}, c reell: {c is not None}")
    if c is not None:
        neg = tuple(k for k in range(4) if c[k] < 0); pos = tuple(k for k in range(4) if c[k] > 0)
        print(f"   Paare (Positionen in der Auswahl): c=-1: {neg} = Kopien {tuple(idx[k] for k in neg)}; c=+1: {pos} = Kopien {tuple(idx[k] for k in pos)}")
    Gvq = VS[list(idx)] @ VS[list(idx)].T
    pgv = pgroup(Gvq)
    print(f"   Gram der v (4x4): {np.round(Gvq, 4).tolist()}; Permutationsgruppe der v-Gram: Ordnung {len(pgv)}; mit Vorzeichen: {sgroup(Gvq)}")
    for q, nm in SECT.items():
        G = gram(idx, Y[round(q, 6)]); a, b, rn = decomp(G); lam = np.linalg.eigvalsh(G)
        pg = pgroup(G); sgn = sgroup(G)
        print(f"   {nm}: G reell {np.abs(G.imag).max() < 1e-12}; EW {np.round(lam, 6)}; G = {a:+.6f} J4 {b:+.6f} 1 + Rest, ||Rest|| = {rn:.6f} (||G|| = {np.linalg.norm(G):.4f}); Perm-Gruppe Ordnung {len(pg)}, vorzeichenbeh. Gruppe Ordnung {sgn}; G c = {np.abs(G @ c).max() if c is not None else float('nan'):.1e}")
print("\n=== A (Vergleich). alle 126 Viererauswahlen ===")
cls = {}
for idx in itertools.combinations(range(9), 4):
    c, nd = cline(idx); r = run(idx, (1, 1, 1, 1)); row = [nd, sgnpat(c), r['rank_v'], r['dimK'], bool(r['n0'] > 0 and r['n1'] > 0)]
    for q in (0.0, 1.0, 0.333333, 0.666667):
        G = gram(idx, Y[round(q, 6)]); a, b, rn = decomp(G); row += [len(pgroup(G)), round(rn, 5)]
    cls.setdefault(tuple(row), []).append(idx)
print("Schluessel: (Nulldim von [v;1], Vorzeichenmuster c, Rang v, dim Kern, Lepton (0 und 1 in W), [Perm-Ordnung, ||Rest|| fuer q=0,1,1/3,2/3]) -> Anzahl")
for k, l in sorted(cls.items(), key=lambda t: -len(t[1])): print("  ", k, "->", len(l), "Auswahlen, z. B.", l[0])
# B
print("\n=== B(i). Kopien-Operationen: Permutationen (und vorzeichenbeh.), die Gram erhalten; Paare nach c ===")
for idx in quads9:
    c, _ = cline(idx); neg = [k for k in range(4) if c[k] < 0]; pos = [k for k in range(4) if c[k] > 0]
    out = []
    for q, nm in SECT.items():
        G = gram(idx, Y[round(q, 6)]); pg = pgroup(G); Pgs = [p for p in pg]
        def ap(p, i): return p[i]
        within = [p for p in Pgs if sorted([p[i] for i in neg]) == sorted(neg) and p != tuple(range(4)) and (p[neg[0]] == neg[1])]   # tauscht c=-1 Paar innen
        within2 = [p for p in Pgs if (p[pos[0]] == pos[1])]
        swap = [p for p in Pgs if sorted([p[i] for i in neg]) == sorted(pos)]
        keepc = [p for p in Pgs if np.abs(pmat(p) @ c - c).max() < TOL or np.abs(pmat(p) @ c + c).max() < TOL]
        out.append((nm, len(Pgs), len(within) > 0, len(within2) > 0, len(swap) > 0, len(keepc)))
    print(f"  {idx}: " + "; ".join(f"{nm}: |Perm|={n}, tauscht innen (c=-1-Paar) {w1}, innen (c=+1-Paar) {w2}, tauscht die Paare {sw}, erhaelt Linie c (+-): {kc}" for nm, n, w1, w2, sw, kc in out))
print("  (D4 = (S2 x S2) x| Z2 hat Ordnung 8 = Stabilisator der Zweiteilung {neg|pos} in S4)")
print("\n=== B(ii). Abstand ||offdiag(G) - a(J4-1)||_F (bestes a); a2/r2: nach Projektion auf Raum senkrecht c; a3/t3/r3: Fit a(J4-1)+t*offdiag(c c^T) ===")
for idx in quads9:
    c, _ = cline(idx)
    for q, nm in SECT.items():
        G = gram(idx, Y[round(q, 6)]); f = exch_fit(G, c)
        print(f"  {idx} {nm}: a = {f['a']:+.6f}, Abstand {f['r1']:.6f} (||offdiag G|| = {f['nX']:.6f}); senkrecht c: a2 = {f['a2']:+.6f}, Abstand {f['r2']:.6f} (||.|| = {f['nXp']:.6f}); mit c-Anteil: a3 = {f['a3']:+.6f}, t3 = {f['t3']:+.6f}, Abstand {f['r3']:.6f}")
print("\n=== B(iii). fuehrender Eigenvektor von G (liegt in Raum senkrecht c): Gewichte |v_k|^2, nach Zusammenlegen eines Paares, Abstand zu (1/4,1/4,1/2) ===")
for idx in quads9:
    c, _ = cline(idx)
    for q, nm in SECT.items():
        L = lead_weights(gram(idx, Y[round(q, 6)]), c)
        print(f"  {idx} {nm}: EW {np.round(L['lam'], 5)}, fuehrender EW Entartung {L['deg']}; Gewichte {np.round(L['w'], 5)}; |<v,c>|/|c| = {L['overlap_c']:.1e}; zusammengelegt c=-1-Paar {np.round(L['c=-1-Paar'], 5)} (Abstand {L['c=-1-Paar_d']:.5f}); c=+1-Paar {np.round(L['c=+1-Paar'], 5)} (Abstand {L['c=+1-Paar_d']:.5f})")
# B2
print("\n=== B2. Skalardublett (c (x) e0, c (x) e7) ===")
print("Q8 (Ladung in Oktonion-Koordinaten) auf span{e0,e7} abgeschlossen:", np.abs(Q8[np.ix_([1,2,3,4,5,6], [0, 7])]).max() < 1e-12, "; Q_k in Oktonion-Koordinaten gleich fuer alle 9 Kopien:", max(np.abs(B[k] @ Q[k] @ B[k].T - Q8).max() for k in range(9)) < 1e-12)
for idx in quads9[:3]:
    c, _ = cline(idx); ok = True; err = 0
    for e in (0, 7):
        yv = np.zeros(8); yv[e] = 1; v = sum(c[j] * (B[idx[j]].T @ yv) for j in range(4))        # c (x) y in A5
        Qv = sum(c[j] * (Q[idx[j]] @ (B[idx[j]].T @ yv)) for j in range(4)); target = sum(c[j] * (B[idx[j]].T @ (Q8 @ yv)) for j in range(4))
        err = max(err, np.abs(Qv - target).max())
    print(f"  Auswahl {idx}: Q(c (x) y) = c (x) Q8 y, max Abweichung {err:.1e}")
E0, E7 = np.eye(8)[:, 0], np.eye(8)[:, 7]
D = np.array([E0, E7]).T        # 8x2
Qd = D.T @ Q8 @ D
print("Q auf (e0, e7) =", sp.nsimplify(sp.Matrix(np.round(Qd, 12)), rational=True).tolist())
# exakt
Qs = sp.Matrix([[sp.Rational(1, 2), sp.I / 2], [-sp.I / 2, sp.Rational(1, 2)]])
print("   exakt (aus L,R mit Q = 1/2 - i/6 L_e7 - i/3 R_e7):", Qs.tolist(), "; numerisch gleich:", np.abs(np.array(Qs.evalf(), dtype=complex) - Qd).max() < 1e-12)
phi = sp.symbols('phi', real=True)
Uphi = sp.simplify((sp.I * phi * Qs).exp())
print("   exp(i phi Q) =", Uphi.applyfunc(sp.simplify).tolist())
for ph, nm in ((sp.pi, "pi"), (sp.pi / 2, "pi/2"), (2 * sp.pi / 3, "2pi/3")):
    M = Uphi.subs(phi, ph).applyfunc(sp.simplify); print(f"   phi = {nm}: exp(i phi Q) = {M.tolist()}; angewandt auf e0 = {M[:, 0].T.tolist()}")
Mpi = Uphi.subs(phi, sp.pi).applyfunc(sp.simplify)
def mulo(x, y): return mul(np.array(x, dtype=float), np.array(y, dtype=float))
I8 = np.eye(8)
Lo7 = np.array([mul(I8[7], I8[j]) for j in range(8)]).T; Rot = sp.Matrix(np.round(D.T @ Lo7 @ D).astype(int).tolist())   # L_e7 auf (e0,e7)
Cc = sp.Matrix(np.round(D.T @ np.diag([1, -1, -1, -1, -1, -1, -1, -1]) @ D).astype(int).tolist())                          # Oktonion-Konjugation auf (e0,e7)
print("   Zeitumkehr T1 = Oktonionkonjugation x -> xbar auf (e0,e7):", Cc.tolist(), " (z -> zbar)")
print("   T2 = komplexe Konjugation K (antiunitaer) auf (e0,e7): Matrix 1; Wirkung auf Q: K Q K^-1 = Q* =", Qs.conjugate().tolist(), " = 1 - Q:", sp.simplify(Qs.conjugate() - (sp.eye(2) - Qs)) == sp.zeros(2, 2))
print("   T1 Q T1 = ", (Cc * Qs * Cc).tolist(), " = 1 - Q:", sp.simplify(Cc * Qs * Cc - (sp.eye(2) - Qs)) == sp.zeros(2, 2), "; T1 = diag(1,-1) = C|Kern aus k623:", Cc == sp.diag(1, -1))
print("   L_e7 auf (e0,e7) =", Rot.tolist(), "(90-Grad-Drehung; Kern: L8|Kern)")
# Kernoperatoren wie k623
E16 = np.eye(16, dtype=int)
def Lm16(i): return sp.Matrix(np.array([mul(E16[i], E16[k]) for k in range(16)]).T.tolist())
L8 = Lm16(8); C16 = sp.diag(*([1] * 8 + [-1] * 8)); JB16 = L8 * C16
kb = lambda M: M.extract([0, 8], [0, 8])
print("   Kern: C|K =", kb(C16).tolist(), "; L8|K =", kb(L8).tolist(), "; J_B|K =", kb(JB16).tolist())
print("   Gleichheit Dublett vs Kern (Basis e7 <-> e8): T1 = C|K:", Cc == kb(C16), "; L_e7 = L8|K:", Rot == kb(L8), "; L_e7 . T1 = J_B|K = sigma_x:", Rot * Cc == kb(JB16))
r_ = sp.simplify(Mpi * Rot.inv()); print("   exp(i pi Q) * L_e7^-1 =", r_.tolist(), " (Vielfaches der Einheitsmatrix? ", r_[0, 1] == 0 and r_[1, 0] == 0 and sp.simplify(r_[0, 0] - r_[1, 1]) == 0, ")")
for ph, nm in ((sp.pi, "pi"), (sp.pi / 2, "pi/2")):
    M = Uphi.subs(phi, ph).applyfunc(sp.simplify); lam_, = [None]
    # Phase abspalten: M = e^{i ph/2} * R(ph/2) mit R reell?
    Mn = (sp.exp(-sp.I * ph / 2) * M).applyfunc(sp.simplify); print(f"   e^(-i phi/2) exp(i phi Q) fuer phi={nm}: {Mn.tolist()} (reelle Drehung um phi/2 = {nm}/2)")
sx = sp.Matrix([[0, 1], [1, 0]]); th = sp.symbols('theta', real=True)
vth = sp.Matrix([sp.cos(th), sp.sin(th)])
print("   sigma_x = J_B|Dublett: Fixpunktgleichung sigma_x v(theta) = +-v(theta) -> theta =", sp.solve(sp.Eq(sp.simplify((sx * vth - vth)[0]), 0), th), "(+1); (-1):", sp.solve(sp.Eq(sp.simplify((sx * vth + vth)[0]), 0), th))
print("   C = diag(1,-1): Fixpunkte theta = 0, pi/2 (Eigenzustaende e0, e7), nicht pi/4; L_e7 hat keinen reellen Fixpunkt (Drehung).")
print("   J_B-Typ Spiegelung im Bestand: J_B|Dublett = L_e7 . T1 = sigma_x (Produkt aus 90-Grad-Drehung und Zeitumkehr T1); Dublett-Gruppe <T1, L_e7> = D4 der Ordnung", end=" ")
Gp = {tuple(M.tolist().__repr__() for _ in [0]) for M in []}
els = [sp.eye(2)]; chg = True
while chg:
    chg = False
    for a in list(els):
        for g in (Cc, Rot):
            n = (a * g)
            if all(n != e for e in els): els.append(n); chg = True
print(len(els), "; Elemente:", [e.tolist() for e in els])
print("   Ladungsdrehung exp(i phi Q) liegt (bis auf Phase) in der von L_e7 erzeugten Drehgruppe SO(2) mit Winkel phi/2; theta = pi/4 = Bild von e0 unter Drehwinkel pi/4, d.h. phi = pi/2 (Viertelladungsdrehung).")
print("   Spiegelung durch pi/4: sigma_x = R(pi/4) T1 R(-pi/4)?:", sp.simplify(sp.Matrix([[sp.cos(sp.pi/4), -sp.sin(sp.pi/4)], [sp.sin(sp.pi/4), sp.cos(sp.pi/4)]]) * Cc * sp.Matrix([[sp.cos(sp.pi/4), sp.sin(sp.pi/4)], [-sp.sin(sp.pi/4), sp.cos(sp.pi/4)]])).tolist())
# Koide
print("   H148c: Amplituden-Auslesung K = 1/(3 cos^2 theta); K = 2/3 bei theta = pi/4:", sp.simplify(1 / (3 * sp.cos(sp.pi / 4)**2)))
print("   Koide-Zustand cos(pi/4) e0 + sin(pi/4) e7 = sigma_x-Eigenvektor (+1); reell, zeitumkehrfest unter K (komplex), unter T1 nicht fest (T1 -> (e0 - e7)/sqrt2 = sigma_x-Eigenvektor -1).")
# C
print("\n=== C. Tabelle Merkmal x (Kopien | W-Vierheit | gleich?) ===")
Om = J4 - I4; aW, bW, rW = decomp(Om); lw = np.linalg.eigvalsh(Om); Wl = lead_weights(Om, np.array([1., 1., -1., -1.]))
Gl = gram(quads9[0], Y[0.0]); Gc = gram(quads9[0], Y[round(1 / 3, 6)])
print(f"W-Vierheit Omega/g = J4 - 1: EW {np.round(lw, 6)}; a = {aW:+.3f}, b = {bW:+.3f}, ||Rest|| = {rW:.1e}; Perm-Gruppe Ordnung {len(pgroup(Om))} (S4); vorzeichenbeh. Gruppe Ordnung {sgroup(Om)}; fuehrender EV Gewichte {np.round(Wl['w'], 4)} (EW 3 einfach), Paar zusammengelegt {np.round(Wl['c=-1-Paar'], 4)}")
print(f"Kopien (Beispiel {quads9[0]}): Lepton-Gram EW {np.round(np.linalg.eigvalsh(Gl), 4)} (D4-Irreps: 1 -> 5/2, Zeichen c -> 0, 2-dim -> 3/4), a = 1/2, b = 1/2, ||Rest|| = {decomp(Gl)[2]:.4f} = sqrt(3/8); Farb-Gram EW {np.round(np.linalg.eigvalsh(Gc), 4)} (1 -> 1, c -> 0, 2-dim -> 3/2), a = 0, b = 1, ||Rest|| = {decomp(Gc)[2]:.4f} = sqrt(3/2)")
print(f"Lepton-Gram Eintraege (Diagonale / innerhalb Paar / zwischen Paaren): {Gl[0,0]:.4f} / {Gl[0,1]:.4f} / {Gl[0,2]:.4f} (= 1, 1/4, 5/8); Farb-Gram: {Gc[0,0]:.4f} / {Gc[0,1]:.4f} / {Gc[0,2]:.4f} (= 1, -1/2, 1/4)")
print("Erinnerung: Eigenvektor des Eigenwerts 0 ist c (Gram) bzw. in W: Omega hat keinen Eigenwert 0 (EW {3,-1,-1,-1}).")
print("""
| Merkmal | Kopien (H142/H146/H147, 9 Auswahlen, nur dort c) | W-Vierheit g(J4-1) auf (A,B,e0,e8) | gleich? |
|---|---|---|---|
| Zahl der Moden | 4 (HS(5)-Kopien) | 4 | ja (N = 4), nur als Zahl; Einbettung nicht geprueft |
| 2+2-Teilung | c = (+,+,-,-) bzw. (+,-,-,+) in 9 von 9; in den uebrigen 117 Auswahlen keine Linie c | Sondenpaar | Kerndublett | Struktur ja; Rolle (welches Paar = Sonden) nicht festgelegt (beide Zusammenlegungen gleich) |
| Symmetriegruppe der Kopplung | Gram: D4 = (S2xS2)xZ2, Ordnung 8 (vorzeichenbeh. 16), in allen 9 Auswahlen, alle Sektoren | S4 (Ordnung 24; vorzeichenbeh. 48) | nein: D4 ist echte Untergruppe von S4 |
| Tausch innerhalb eines Paares / der Paare | beides vorhanden (je Paar innen, Paare tauschend), Gram erhalten | in S4 enthalten | ja (als Elemente), Gruppe aber kleiner |
| Kopplung a*J4 + b*1 + Rest | Lepton: a = 1/2, b = 1/2, ||Rest|| = sqrt(3/8) = 0,612; Farbe: a = 0, b = 1, ||Rest|| = sqrt(3/2) | a = g, b = -g, Rest 0 | nein |
| Austauschteil vs a(J4-1) | Abstand 0,612 (Lepton, beste a = 1/2), 1,225 (Farbe, a = 0); relativ 1/3 bzw. 1; mit c-Anteil exakt (2 Parameter fuer 2 Werte, nicht aussagekraeftig) | 0 | nein |
| Spektrum | Lepton {5/2, 3/4, 3/4, 0}; Farbe {3/2, 3/2, 1, 0}; Null genau auf c | {3g, -g, -g, -g}, kein Nullwert | nein |
| Fuehrender Eigenvektor, Gewichte | Lepton: (1,1,1,1)/2, nach Paar-Zusammenlegen (1/4,1/4,1/2) exakt; Farbe: fuehrender EW zweifach entartet, Gewichte basisabhaengig, Abstand 0,03 bis 0,6 | (1,1,1,1)/2, nach Zusammenlegen (1/4,1/4,1/2) | Lepton ja (folgt aus D4-Triviale + Perron), Farbe nein |
| Skalardublett (c(x)e0, c(x)e7): Ladung | Q = 1/2 + sigma_y/2 -> exp(i phi Q) = Drehung um phi/2 (bis auf Phase e^{i phi/2}); phi = pi: Phase i * L_e7 | Kern: i*L8|Kern = sigma_y; L8|Kern = 90-Grad-Drehung | ja (Matrizen gleich, Basis e7 <-> e8) |
| Zeitumkehr / C | T1 = Oktonionkonjugation = diag(1,-1); K Q K = 1 - Q | C|Kern = diag(1,-1) | ja |
| Spiegelung J_B-Typ | L_e7*T1 = sigma_x aus Bestandsoperationen (Gruppe <T1, L_e7> = D4, Ordnung 8); Fixpunkt theta = pi/4 (+1), -pi/4 (-1) | J_B|Kern = sigma_x, Fixpunkt 45 Grad | ja als Matrix (Bestandsoperation; nicht als Symmetrie der Gram) |
| theta = pi/4 | Koide K = 1/(3 cos^2 theta) = 2/3 (H148c); Fixpunkt von sigma_x; entspricht phi = pi/2 Ladungsdrehung | Kern-45 Grad (H395): J_B-Eigenvektor (1,1)/sqrt2 | gleiche Struktur (sigma_x-Eigenvektor in zwei Basisvektoren e0, e7/e8); Einbettung ungeprueft |
""")
