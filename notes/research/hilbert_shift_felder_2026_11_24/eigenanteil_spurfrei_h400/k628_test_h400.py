"""H400 k628: Zieht eine Regel des Bestands den Eigenanteil ab (b = -a)?  Vorab: Vorab_H400.md, Katalog: k628_katalog.md.
Teil B: Regeln aus dem Katalog auf lambda*J4, Lepton-Gram (0,1,5,8) q=0/1, Drei-Sonden-Block.  Teil C: G-Route (Kern + 3 Generationsrichtungen).
Teil D: Verschiebungsinvarianz.  Teil E: Tabelle.  OHNE Urteil.
Aufruf: python3 k628_test_h400.py > k628_out.txt   (Pfade relativ zu diesem Skript; Sympy, numpy)."""
import os, io, contextlib, itertools, collections
import numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); H138 = os.path.join(HERE, '..', 'generationszahl_h138')
np.set_printoptions(linewidth=200, suppress=True)
R = sp.Rational

# ------------------------------------------------------------------ Kopien-Gram (wie k627)
os.chdir(H138)
with contextlib.redirect_stdout(io.StringIO()):
    src = open('k326_fuenf_kopien.py').read().split('TR = (1, 1, 1, 1, 1)')[0]
    exec(src)
os.chdir(HERE)
Q8 = B[0] @ Q[0] @ B[0].T
w_, U_ = np.linalg.eigh(Q8)
Y = {round(float(q), 6): U_[:, np.abs(w_ - q) < 1e-6][:, 0] for q in np.unique(np.round(w_, 6))}
def gramy(idx, y):
    X = np.array([B[k].T @ y for k in idx]); return X.conj() @ X.T
def rat(M): return sp.Matrix(M.shape[0], M.shape[1], lambda i, j: sp.nsimplify(float(M[i, j]), rational=True, tolerance=1e-9))
J4s = sp.ones(4, 4); I4s = sp.eye(4)

# ------------------------------------------------------------------ Teil B: Hilfsfunktionen
def decomp(M):
    """M ~ a*J_N + b*1 (kleinste Quadrate), Rest-Norm."""
    N = M.shape[0]
    Jn = sp.ones(N, N); In = sp.eye(N)
    # Normalgleichung exakt
    G = sp.Matrix([[ (Jn.T * Jn).trace(), (Jn.T * In).trace()], [(In.T * Jn).trace(), (In.T * In).trace()]])
    rhs = sp.Matrix([(Jn.T * M).trace(), (In.T * M).trace()])
    sol = G.LUsolve(rhs); a_, b_ = sp.nsimplify(sol[0]), sp.nsimplify(sol[1])
    rest = sp.sqrt(sp.simplify(((M - a_ * Jn - b_ * In).T * (M - a_ * Jn - b_ * In)).trace()))
    return a_, b_, rest
def _key(x):
    try: return float(x)
    except TypeError: return float(x.subs({lam: 1})) if 'lam' in globals() else 0.0
def spec(M):
    ev = M.eigenvals(); return sorted([(sp.nsimplify(sp.simplify(k)), v) for k, v in ev.items()], key=lambda t: _key(t[0]), reverse=True)
def fmt_spec(s): return '{' + ', '.join((f'{k}' + (f'^{v}' if v > 1 else '')) for k, v in s) + '}'
def is_w(s):
    """Spektrum = c*(N-1, -1, ..., -1), c != 0 ?  (N aus Gesamtvielfachheit)"""
    N = sum(v for _, v in s)
    if len(s) != 2: return False
    (e1, v1), (e2, v2) = s
    if v1 != 1 or v2 != N - 1: return False
    return sp.simplify(e1 + (N - 1) * e2) == 0 and sp.simplify(e2) != 0   # Spur null, e1 = -(N-1) e2
def w_signed(s):
    """3 : -1 mit Vorzeichen: max-Eigenwert (einfach) zu Rest (N-1 fach) = -(N-1), bis auf Skala"""
    return is_w(s)

def rules_for(M, has_realteil=False, lam=None):
    N = M.shape[0]; Id = sp.eye(N); out = []
    tr = M.trace()
    out.append(('R0 keine Aenderung (H147-Skalar, H344(b): Diagonale bleibt)', M))
    out.append(('R1 spurfreier Teil M - tr(M)/N (OP5-spurfrei, H190, H312, H223(iv), HC-Fluss)', M - tr / N * Id))
    out.append(('R2 Diagonale weg, nur Austauschteil (Normalordnung/Austausch, H396-B1-Lesart)', M - sp.diag(*[M[i, i] for i in range(N)])))
    out.append(('R3 Casimir-Abzug -1/4 (H288 -G^2 = 2C+1/4; H360 j(j+1)=(j+1/2)^2-1/4; H303)', M - R(1, 4) * Id))
    out.append(('R4 Offset -5/4 (H274 J = -G^2-5/4; H368/H369/H370)', M - R(5, 4) * Id))
    if has_realteil:
        Gr = M - R(1, 2) * sp.ones(N, N)
        out.append(('R5 Realteil abziehen (|y0|^2-Anteil, H399: Gram = 1/2 J4 + 1/2 V)', Gr))
        out.append(('R5b Realteil abziehen und Diagonale weg (Austauschteil von V)', Gr - sp.diag(*[Gr[i, i] for i in range(N)])))
    return out

TABLE = []     # (Objekt, Regel, a, b, b/a, Spektrum, W?)
def show(obj, M, has_realteil=False):
    print(f"\n--- {obj} ---")
    print("M =", M.tolist())
    for name, Mr in rules_for(M, has_realteil):
        a, b, rest = decomp(Mr); s = spec(Mr)
        ba = sp.nsimplify(b / a) if a != 0 else 'a=0'
        print(f"  {name}\n      a = {a}, b = {b}, b/a = {ba}, ||Rest|| = {sp.nsimplify(rest)} ({float(rest):.6f}); Spektrum {fmt_spec(s)}; Spur {Mr.trace()}; W-Form c*(3,-1,-1,-1): {'JA' if is_w(s) else 'nein'}; PSD (Triadic_Propagator |N12|^2<=N11 N22): {'ja' if all(float(k) >= -1e-12 for k, _ in s) else 'nein'}")
        TABLE.append((obj, name.split(' ')[0], a, b, ba, fmt_spec(s), is_w(s)))

print("=" * 110); print("H400 (k628): Eigenanteil-Abzug im Bestand; Python (Sympy exakt, numpy fuer die Kopien/Sedenionen)"); print("=" * 110)
print("\n##### TEIL B (blind: Anwendung jeder Regel aus A auf die drei Formen) #####")
lam = sp.symbols('lambda', positive=True)
# B1: lambda J4 mit lambda = 1 und symbolisch
show("B-1 lambda*J4 (H147-Skalaraustausch), lambda = 1", J4s)
print("\n  Symbolisch in lambda (a = lambda): Konstantenabzuege")
for nm, c in (("R3 (-1/4)", R(1, 4)), ("R4 (-5/4)", R(5, 4))):
    M = lam * J4s - c * I4s; a, b, rest = decomp(M); print(f"    {nm}: a = {a}, b = {b}, b/a = {sp.simplify(b / a)}; b/a = -1 genau bei lambda = {sp.solve(sp.Eq(b / a, -1), lam)}; Spektrum {fmt_spec(spec(M))}")
    print("      (lambda = Kopplungsstaerke; H147: Staerke offen, also ist lambda = c eine freie Wahl)")

ref = (0, 1, 5, 8)
for qq in (0.0, 1.0):
    Gq = rat(gramy(ref, Y[qq]).real)
    show(f"B-2 Lepton-Gram der H142-Auswahl {ref}, Sektor q = {qq:g}", Gq, has_realteil=True)
    a, b, rest = decomp(Gq); V = 2 * (Gq - R(1, 2) * J4s)
    print(f"  Kontrolle V = 2(G - J4/2): Diagonale {[V[i, i] for i in range(4)]}, Spektrum V {fmt_spec(spec(V))}")

# B-3: Drei-Sonden-Block
g, eps, z = sp.symbols('g epsilon z', real=True)
r2 = sp.sqrt(2)
def block(c3): return sp.Matrix([[0, g, c3 * g], [g, 0, c3 * g], [c3 * g, c3 * g, eps]])
print("\n--- B-3 Drei-Sonden-Block H = {{0,g,c g},{g,0,c g},{c g,c g,eps}} (Aufgabe: c = sqrt2; Erkundung W-Vermittler: c = 1) ---")
for cname, c3 in (("c = sqrt2 (Aufgabenblock)", r2), ("c = 1 (Erkundung W-Vermittler, gleich gekoppelt)", sp.Integer(1))):
    H = block(c3); print(f"\n  {cname}: Eigenwerte {[sp.simplify(k) for k in H.eigenvals()]}")
    odd = sp.Matrix([1, -1, 0]); print(f"    Ungerader Zweig: H(1,-1,0) = {list(sp.simplify(H * odd))} (Eigenwert -g)")
    ev = sp.Matrix([[g, sp.sqrt(2) * c3 * g], [sp.sqrt(2) * c3 * g, eps]])
    print(f"    Gerader Block auf (s=(1,1)/sqrt2, p): {ev.tolist()}, det = {sp.factor(ev.det())} -> Nullmode bei eps = {sp.solve(ev.det(), eps)}")
    for name, shift, desc in (
        ("R0", 0, "keine Aenderung, eps frei (Energie relativ zur gemeinsamen Energie der sichtbaren Sonden, H381)"),
        ("R1", eps / 3, "spurfrei: H - tr(H)/3 mit tr = eps"),
        ("R2", None, "Diagonale weg: eps -> 0 und Diagonale 0 (Austauschteil)"),
        ("R3", g / 4, "Konstantenabzug -g/4"),
        ("R4", R(5, 4) * g, "Konstantenabzug -5g/4")):
        if shift is None:
            Hr = H.subs(eps, 0); s = [sp.simplify(k) for k in Hr.eigenvals()]
            print(f"    {name} ({desc}): Eigenwerte {s}; enthaelt 3g? {any(sp.simplify(k - 3 * g) == 0 for k in s)}")
            continue
        Hr = H - shift * sp.eye(3)
        det3 = sp.factor((Hr - 3 * g * sp.eye(3)).det())      # Eigenwert 3g (Schur-Arbeitspunkt z = 3g)
        sol = sp.solve(det3, eps)
        print(f"    {name} ({desc}): det(H' - 3g) = {det3}; Eigenwert 3g bei eps = {sol};  Spur H' = {sp.simplify(Hr.trace())}")
        if name in ("R0", "R1"):
            for e0 in (0, 2, 4):
                Hs = Hr.subs({eps: e0 * g, g: 1}); print(f"        eps = {e0}g, g=1: Eigenwerte {[sp.nsimplify(sp.simplify(k)) for k in Hs.eigenvals()]}")
    TABLE.append(("B-3 Drei-Sonden-Block", "alle", "-", "-", f"eps frei ({cname})", "Eigenwert 3g nur bei eps=Bedingung, keine Regel setzt eps", False))

# ------------------------------------------------------------------ Teil C
print("\n\n##### TEIL C (blind: G-Route; Sedenion-Matrizen wie k512/H293/H295) #####")
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
E8 = basis(8); e = [basis(i) for i in range(16)]
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
def com(a, b): return mul(a, b) - mul(b, a)
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
dirs = [i for i in range(16) if i not in (0, 8)]
print(f"Vorpruefung: auf den 14 Richtungen max|L(e8) - 2G| = {np.abs((Lm - 2 * Gm)[np.ix_(dirs, dirs)]).max():.1e}, max|R(e8) + 2G| = {np.abs((Rm + 2 * Gm)[np.ix_(dirs, dirs)]).max():.1e}; Kern: L(e8)e0 = {Lm[:, 0][8]:+.0f} e8, R(e8)e0 = {Rm[:, 0][8]:+.0f} e8 (L = R auf dem Kern)")
print(f"G e0 = {Gm[:, 0][8]:+.2f} e8,  G e8 = {Gm[:, 8][0]:+.2f} e0;  G e_n = {Gm[:, 1][9]:+.2f} e_(n+8);  G = -3/2 L(e8) auf dem Kern, +1/2 L(e8) = -1/2 R(e8) auf den Richtungen (H267 T1, H247/H290)")
EDG = [(1, 2, 4)]
k12, s12 = idx(mul(e[1], e[2]))
LAGE = {"keine Gerade (N): e1,e2,e4": (1, 2, 4), f"Gerade (G): e1,e2,e{k12}": (1, 2, k12)}
def space(ns):
    ii = [0, 8] + [k for n in ns for k in (n, n + 8)]
    Bm = np.zeros((len(ii), 16))
    for r, i in enumerate(ii): Bm[r, i] = 1
    return Bm
def line_proj(Bm, k): return Bm[2 * k:2 * k + 2].T @ Bm[2 * k:2 * k + 2]
def Jmix(Bm, s):
    """komplexe Struktur: Kern L(=R); Ebene k: L wenn s_k = -1, R wenn s_k = +1 (s_0 fuer Kern irrelevant)"""
    J = np.zeros((16, 16))
    for k in range(Bm.shape[0] // 2):
        Pk = line_proj(Bm, k); Op = Lm if (k == 0 or s[k - 1] == -1) else Rm
        J += Pk @ Op @ Pk
    return J
def espec(H): return sorted(set(np.round(np.linalg.eigvalsh(H), 8)), reverse=True)
CROWS = []
for lname, ns in LAGE.items():
    Bm = space(ns); P = Bm.T @ Bm
    leck = np.linalg.norm((np.eye(16) - P) @ Gm @ P)
    print(f"\n--- Lage {lname}: Raum S = Kern (e0,e8) + 3 Richtungsebenen (e_n, e_(n+8)), reell 8-dim = 4 komplexe Geraden ---")
    print(f"  Leck ||(1-P) G P|| = {leck:.2e} (G-invariant: {leck < 1e-12}); G|_S Spektrum (Betrag) {[float(x) for x in sorted(set(np.round(np.abs(np.linalg.eigvals(Bm @ Gm @ Bm.T).imag), 8)), reverse=True)]}")
    def classify(Hs):
        w = np.linalg.eigvalsh(Hs)[::2]                       # komplexe Eigenwerte (reell doppelt)
        vals = sorted(set(np.round(w, 8)), reverse=True); mult = [int(np.sum(np.abs(w - x) < 1e-7)) for x in vals]
        single = [x for x, m in zip(vals, mult) if m == 1]; triple = [x for x, m in zip(vals, mult) if m == 3]
        tag = "kein (3,.,.,.)-Muster"
        if len(single) == 1 and len(triple) == 1 and abs(triple[0]) > 1e-9:
            q = single[0] / triple[0]
            tag = "∝ (3,-1,-1,-1)" if abs(q + 3) < 1e-7 else ("∝ (3,1,1,1)" if abs(q - 3) < 1e-7 else f"Verhaeltnis {q:+.4f}")
        return w, vals, mult, tag
    for s in itertools.product((-1, 1), repeat=3):
        J = Jmix(Bm, s); Js = Bm @ J @ Bm.T; Gs = Bm @ Gm @ Bm.T
        ok = np.allclose(Js @ Js, -np.eye(8)) and np.allclose(Js @ Gs, Gs @ Js)
        lab = "".join("L" if x == -1 else "R" for x in s)
        parts = []
        for sgn, nm in ((+1, "H = J G"), (-1, "H = -J G")):
            Hs = sgn * Js @ Gs; w, vals, mult, tag = classify(Hs)
            parts.append(f"{nm}: {[f'{x:+.4f}' for x in w]} -> {tag}")
            if sgn == +1:
                # Gewichte des einfachen Eigenvektors (Kern, E1, E2, E3)
                wv, V_ = np.linalg.eigh(Hs); single = [x for x, m in zip(vals, mult) if m == 1]
                wts = None
                if single:
                    Pi = V_[:, np.abs(wv - single[0]) < 1e-7]
                    wts = [float(np.trace(Pi.T @ (Bm @ line_proj(Bm, k) @ Bm.T) @ Pi) / 2.0) for k in range(4)]
                parts.append(f"Gewichte des Eigenvektors zum Einzel-Eigenwert {single[0]:+.4f} auf (Kern,E1,E2,E3): {None if wts is None else np.round(wts, 4).tolist()}")
            CROWS.append((lname, lab, nm, vals, mult, tag))
        print(f"  Ebenen {lab} [J^2=-1, [J,G]=0 auf S: {ok}]: " + "; ".join(parts))
    # Bestandsformen ohne J: -G^2 und H274-J
    Gs = Bm @ Gm @ Bm.T; mG2 = -Gs @ Gs
    print(f"  Bestandsformen (J-frei): -G^2 auf S: {[float(x) for x in espec(mG2)]} (H288, ×1/4: (9,1,1,1)); -G^2-1/4 = 2C: {[float(x) for x in espec(mG2 - 0.25 * np.eye(8))]}; J274 = -G^2-5/4: {[float(x) for x in espec(mG2 - 1.25 * np.eye(8))]} (Kern +1, Richtungen -1; Spur auf den 4 Geraden {1 - 3:+d}; kein 3:-1)")
    # reelle Varianten: nur ein realer Kernmode + reelle Richtungen
    for nm, ii in (("e0 + e_n1,e_n2,e_n3 (reeller Kernmode e0)", [0] + list(ns)), ("e8 + e_n(+8)... (Kernmode e8)", [8] + [n + 8 for n in ns]), ("e0 + e_n+8 (gemischt)", [0] + [n + 8 for n in ns])):
        Bq = np.zeros((4, 16))
        for r, i in enumerate(ii): Bq[r, i] = 1
        Pq = Bq.T @ Bq; lk = np.linalg.norm((np.eye(16) - Pq) @ Gm @ Pq)
        print(f"  reelle 4-dim-Variante {nm}: Leck ||(1-P) G P|| = {lk:.4f} (= sqrt({lk**2:.4f})), P G P = 0 (antisymmetrisch): {np.allclose(Bq @ Gm @ Bq.T, 0)} -> keine hermitesche Form ohne komplexe Struktur; G nicht invariant")
# vierte Komplementrichtung (H295 T4): Komplement der Strom-Geraden
print("\n--- Variante: vier Richtungsgeraden (drei Generationen + vierte Komplementrichtung n3 = (n0 n1) n2, H295 T4) statt Kern ---")
tN = (e[1], e[2], e[4]); n3 = mul(mul(tN[0], tN[1]), tN[2]); k3, s3 = idx(n3)
Bv = np.zeros((8, 16))
for r, i in enumerate([1, 9, 2, 10, 4, 12, k3, k3 + 8]): Bv[r, i] = 1
Pv = Bv.T @ Bv; print(f"  n3 = {'+' if s3 > 0 else '-'}e{k3}; Leck {np.linalg.norm((np.eye(16) - Pv) @ Gm @ Pv):.2e}")
for s in itertools.product((-1, 1), repeat=4):
    Jv = np.zeros((16, 16))
    for k in range(4):
        Pk = Bv[2 * k:2 * k + 2].T @ Bv[2 * k:2 * k + 2]; Jv += Pk @ (Lm if s[k] == -1 else Rm) @ Pk
    Hv = Bv @ Jv @ Gm @ Bv.T; ev_ = [float(x) for x in sorted(np.round(np.linalg.eigvalsh(Hv)[::2], 6))]
    print(f"  s = {''.join('L' if x == -1 else 'R' for x in s)}: H = J G Spektrum {ev_} (Muster (3,-1,-1,-1) bzw. (3,1,1,1): {'nein' if len(set(ev_)) != 2 or sorted(ev_.count(x) for x in set(ev_)) != [1, 3] or abs(abs(max(set(ev_), key=lambda x: ev_.count(x) == 1)) / 1 - 1.5) > 1e-6 else 'ja'}; nur +-1/2 vorhanden, nie 3/2)")

# ------------------------------------------------------------------ Orientierung: welche Wahl legt sie fest (T1-Erweiterung aus k512)
print("\n--- C-Orientierung: Pruefgleichung aus H293/H295 (k512 T1), je Ebene eigene Phasenstruktur I_k in {L,R}, Algebra-i global in {L,R} ---")
def algebra(n):
    edges = [(a, b) for a in range(n) for b in range(a + 1, n)]; Jg = []
    for a, b in edges: M = np.zeros((n, n), complex); M[a, b] = 1j; M[b, a] = -1j; Jg.append(M)
    CF = {}
    for x in range(len(Jg)):
        for y in range(len(Jg)):
            if x == y: continue
            Cm = Jg[x] @ Jg[y] - Jg[y] @ Jg[x]
            CF[(x, y)] = [np.real(np.trace((1j * Jg[g]).conj().T @ Cm)) / 2.0 for g in range(len(Jg))]
    return edges, CF
ALG3 = algebra(3)
def resid(Ufs, sigma, I2):
    edges, CF = ALG3; Yv = [0.5 * com(Ufs[a], Ufs[b]) for (a, b) in edges]; Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com(Yv[x], Yv[y])); Rs.append(sigma * sum(c * (I2 @ Yv[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs); lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def loes(Ufs, I2):
    out = []
    for sg in (1, -1):
        r, lm = resid(Ufs, sg, I2)
        if r < 1e-9 and lm > 0: out.append(sg)
    return out
D = np.pi / 12
LINES_T = (1, 2, k12)
def cases_of(trip):
    for perm in itertools.permutations(trip):
        for sg in itertools.product((1, -1), repeat=3):
            yield tuple(s * e[i] for s, i in zip(sg, perm))
OR = {}
for lab, trip in (("(N) keine Gerade", (1, 2, 4)), ("(G) Gerade", LINES_T)):
    for iph in itertools.product(("L", "R"), repeat=3):
        for ial in ("L", "R"):
            cnt = collections.Counter()
            for cs in cases_of(trip):
                U0 = [u(2 * np.pi * k / 3, cs[k]) for k in range(3)]
                U = [np.cos(D) * x + np.sin(D) * ((Lm if iph[k] == "L" else Rm) @ x) for k, x in enumerate(U0)]
                cnt[str(loes(U, Lm if ial == "L" else Rm))] += 1
            OR[(lab, iph, ial)] = dict(cnt)
for lab in ("(N) keine Gerade", "(G) Gerade"):
    print(f"  Lage {lab} (48 Faelle: 6 Reihenfolgen x 8 Vorzeichen; delta = pi/12):")
    for iph in itertools.product(("L", "R"), repeat=3):
        print(f"    Phase je Ebene {''.join(iph)}: Algebra-i L -> {OR[(lab, iph, 'L')]};  Algebra-i R -> {OR[(lab, iph, 'R')]}")
print("  Lesart: gleiche Struktur auf allen drei Ebenen und in der Algebra (LLL/L, RRR/R) = C-lineares Woerterbuch: sigma = +1 (N), -1 (G); gemischt = antilinear bzw. gemischt: sigma kippt oder kein Fall.")

# ------------------------------------------------------------------ Teil D
print("\n\n##### TEIL D (nicht blind): Verschiebungsinvarianz b -> b + s #####")
s_, g_ = sp.symbols('s g')
Wq = (3 * g_ + s_) / (-g_ + s_)
print(f"  W-Quotient q(s) = (3g+s)/(-g+s) = {sp.simplify(Wq)}; q(0) = {Wq.subs(s_, 0)}; q(g) = {sp.limit(Wq, s_, g_)} (Pol), q(g/2) = {sp.simplify(Wq.subs(s_, g_/2))}, q(-g) = {sp.simplify(Wq.subs(s_, -g_))}; dq/ds = {sp.simplify(sp.diff(Wq, s_))} != 0 -> NICHT invariant")
print(f"  W-Abstand der Eigenwerte (3g - (-g)) = 4g: invariant unter s: {sp.simplify((3*g_+s_) - (-g_+s_)) == 4*g_}")
Gq = (-3 + s_) / (1 + s_)    # G: -3/2 : +1/2 auf (Kern : Richtungen) mit Verschiebung der (reellen) Faktoren
print(f"  3:1 von G (Faktoren -3/2 : +1/2 von L(e8); Erzeuger, kein Energieoperator): q_G = -3. Mit Verschiebung der Faktoren um s: ({sp.simplify((-3*R(1,2)+s_))})/({R(1,2)+s_}) = {sp.simplify((-R(3,2)+s_)/(R(1,2)+s_))}; nicht invariant. Die Verschiebung um s*L(e8) aendert G nicht in einem Eigenwert-Nullpunkt, sondern den Erzeuger selbst; ein Nullpunkt ist hier die 0 von G (G erzeugt eine Drehung, G -> G + s*1 ist nicht antisymmetrisch).")
eta = sp.symbols('eta')
print(f"  Rapiditaet 1/2 ln 3 = artanh(1/2) = {sp.N(sp.atanh(R(1,2)), 12)} = {sp.N(sp.log(3)/2, 12)}: aus q = -3 bzw. 3:  (|q|-1)/(|q|+1) = 1/2 -> artanh. Unter Verschiebung: (|q(s)|-1)/(|q(s)|+1) mit q(s) = (3g+s)/(-g+s): s=0: {sp.simplify((3-1)/(3+1))}; s = g/2: {sp.simplify((abs(Wq.subs({s_: g_/2, g_: 1}))-1)/(abs(Wq.subs({s_: g_/2, g_: 1}))+1))}; s = 1: {sp.simplify((abs(Wq.subs({s_: 1, g_: 2}))-1)/(abs(Wq.subs({s_: 1, g_: 2}))+1))} (g=2) -> nicht invariant")
print("  Invariant unter b -> b + s ist: die Eigenvektoren (Gleichvektor), der Abstand 4g der beiden Eigenwerte, die Projektion Omega + g = 4g|v><v| nur als Operator MIT Nullpunkt (Omega+g ist die Verschiebung um s = g), nicht die Quotienten.")
print("  Welche Bestandsgroesse braucht den Nullpunkt: der signierte Quotient 3 : -1 von W und die daraus gelesene Rapiditaet; 3:-1 von G und artanh(1/2) haengen am Erzeuger G (Nullpunkt = 0 von G durch Antisymmetrie, keine Konvention).")

# ------------------------------------------------------------------ Teil E
print("\n\n##### TEIL E: Tabelle Regel x Form #####")
print("""| Regel (Katalog) | im Bestand? | wirkt auf Moden-Kopplung? | b/a bei lambda*J4 | b/a bei Lepton-Gram q=0 / q=1 | W-Punkt ohne Wahl? |
|---|---|---|---|---|---|""")
def row(k, objs):
    r = {o: [t for t in TABLE if t[0].startswith(o) and t[1] == k] for o in objs}
    return r
def f(o, k):
    t = [x for x in TABLE if x[0].startswith(o) and x[1] == k]
    return str(t[0][4]) if t else '-'
def wflag(k):
    ts = [x for x in TABLE if x[1] == k and x[0].startswith(("B-1", "B-2"))]
    return "ja" if ts and all(x[6] for x in ts) else ("teils" if any(x[6] for x in ts) else "nein")
names = {"R0": "R0 keine (H147/H344(b))", "R1": "R1 spurfrei (OP5/H190/H312/H223/HC)", "R2": "R2 Diagonale weg (Austausch/Normalordnung)", "R3": "R3 Casimir -1/4 (H288/H360/H303)", "R4": "R4 Offset -5/4 (H274/H369)", "R5": "R5 Realteil (H399)", "R5b": "R5b Realteil + Diagonale"}
for k in ("R0", "R1", "R2", "R3", "R4", "R5", "R5b"):
    print(f"| {names[k]} | {'ja' if k in ('R0','R1','R3','R4') else 'ja (nur Austausch-Lesart, kein Abzug im Bestand)' if k == 'R2' else 'Zerlegung aus H399, kein Abzug'} | siehe Katalog | {f('B-1', k)} | {f('B-2 Lepton-Gram der H142-Auswahl (0, 1, 5, 8), Sektor q = 0', k)} / {f('B-2 Lepton-Gram der H142-Auswahl (0, 1, 5, 8), Sektor q = 1', k)} | {wflag(k)} |")
print("| C: G-Erzeuger, Kern + 3 Generationsrichtungen | ja (G, H247/H267) | ja (Vierraum), Raum G-invariant | - | - | Spektrum 1/2 (3,-1,-1,-1) bei J = L(e8) (gleiches Hand-Vorzeichen wie H267 T1), 1/2 (3,1,1,1) bei J = R(e8); Orientierung = L/R-Wahl |")
print("Ende k628.")
