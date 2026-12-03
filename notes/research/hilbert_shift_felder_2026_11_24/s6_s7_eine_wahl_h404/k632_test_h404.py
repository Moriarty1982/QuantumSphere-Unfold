"""H404 (k632): Sind S6 (Fluss von c*G = Zeit) und S7 (positive Frequenz) eine einzige Wahl?  Vorab: Vorab_H404.md.  Teile A, C, D.  OHNE Urteil.
Aufruf aus diesem Ordner: python3 k632_test_h404.py > k632_out.txt   (numpy, scipy; keine absoluten Pfade).
Sedenionen, L8 = L(e8), R8 = R(e8), G = -1/2 L8 - R8, S = Kern(e0,e8) + 3 Richtungsebenen (e_n,e_{n+8}), Lage N = (e1,e2,e4), Lage G = (e1,e2,e_k12),
aus k629_test_h401.py (l_statt_r_h401) bzw. k554_test_h327.py (zeitrichtung_dtheta_h327) uebernommen (Kopie, damit der Import nichts druckt).
Konventionen (beide werden gerechnet, weil Vorab_H404.md und H325 sich im Vorzeichen unterscheiden):
  Vorab-Konvention : J positiv  <=>  -J*(cG) positiv semidefinit   (J = sign(c) G/|G|, bei c>0 also -R8)
  Schroedinger     : dpsi/dt = c G psi = -i H psi,  H = i c G >= 0  <=>  +J*(cG) positiv semidefinit (J = -sign(c) G/|G| = sign(c) R8; = I aus H325 bei c>0)."""
import itertools
import numpy as np
from scipy.linalg import expm
np.set_printoptions(linewidth=200, suppress=True)
rng = np.random.default_rng(632)
N = 16
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N); I16 = np.eye(N)
Lm = np.array([mul(E[8], E[k]) for k in range(N)]).T; Rm = np.array([mul(E[k], E[8]) for k in range(N)]).T
G = -0.5 * Lm - Rm
T8 = -Lm @ Rm; A8 = Lm @ G
K0 = np.diag([1.0] + [-1.0] * 15); KGK = K0 @ G @ K0
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
k12, s12 = idx(mul(E[1], E[2]))
LAGE = {"N (e1,e2,e4)": (1, 2, 4), f"G (e1,e2,e{k12})": (1, 2, k12)}
def space(ns):
    ii = [0, 8] + [k for n in ns for k in (n, n + 8)]
    B = np.zeros((len(ii), N))
    for r, i in enumerate(ii): B[r, i] = 1
    return B
def nrm(M): return float(np.linalg.norm(M))
def sqrtm_sym(A, p):
    w, V = np.linalg.eigh(A); return V @ np.diag(w ** p) @ V.T
def absm(X): return sqrtm_sym(-X @ X, 0.5)                          # |X| = sqrt(-X^2) fuer antisymmetrisches X
def polar_part(X):
    w, V = np.linalg.eigh(-X @ X)
    if w.min() < 1e-9: return None
    return X @ V @ np.diag(w ** -0.5) @ V.T
def nullity(X, tol=1e-9): return int(np.sum(np.linalg.svd(X, compute_uv=False) < tol))
def psd(M, tol=1e-9):
    Ms = 0.5 * (M + M.T); return float(np.linalg.eigvalsh(Ms).min()) >= -tol, float(np.linalg.eigvalsh(Ms).min()), nrm(M - M.T)
def spec(M): 
    w = np.linalg.eigvalsh(0.5 * (M + M.T)); vals, cnt = np.unique(np.round(w, 9), return_counts=True); return dict(zip(vals.tolist(), cnt.tolist()))

print("=" * 110); print("H404 (k632): S6 = S7?  Python (numpy), Sedenionen 16-dim"); print("=" * 110)
print(f"Vorpruefung: [L8,R8] = {nrm(Lm@Rm-Rm@Lm):.1e}, [G,L8] = {nrm(G@Lm-Lm@G):.1e}, [G,R8] = {nrm(G@Rm-Rm@G):.1e}, L8^2 = -1: {np.allclose(Lm@Lm,-I16)}, R8^2 = -1: {np.allclose(Rm@Rm,-I16)}")
H = Rm @ G
print(f"H := R8 G; G = -R8 H: Rest {nrm(G + Rm@H):.1e}; H symmetrisch: {nrm(H-H.T):.1e}; Spektrum von H auf S16: {spec(H)}; Kern: {np.round(np.diag(H)[KERN],9).tolist()}, Richtungen: {sorted(set(np.round(np.diag(H)[DIRS],9).tolist()))}")
print(f"Richtungen: L8 = -R8: {np.allclose(Lm[np.ix_(DIRS,DIRS)], -Rm[np.ix_(DIRS,DIRS)])}; Kern: L8 = R8: {np.allclose(Lm[np.ix_(KERN,KERN)], Rm[np.ix_(KERN,KERN)])}; Kern/Richtungen entkoppelt unter L8,R8,G: {nrm(G[np.ix_(KERN,DIRS)])+nrm(G[np.ix_(DIRS,KERN)])+nrm(Lm[np.ix_(KERN,DIRS)])+nrm(Rm[np.ix_(KERN,DIRS)]):.1e}")

# ------------------------------------------------------------------------------------------- Teil A
print("\n##### TEIL A (exakt, nicht blind): Eindeutigkeit der Positive-Frequenz-Struktur J #####")
def commutant_J(Gs, signs_by_block, rng, U_override=None):
    """J mit J^2=-1, orthogonal, [J,G]=0:  J = J0 K,  J0 = G/|G|, K auf jedem G^2-Eigenraum (J0-adaptierte Basis) eine hermitesche Involution U diag(s) U^H.
    signs_by_block: Liste je Eigenraum (nach Eigenwert von -G^2 aufsteigend) mit Vorzeichenvektor der Laenge dim_C."""
    J0 = polar_part(Gs); w, V = np.linalg.eigh(-Gs @ Gs); out = np.zeros_like(Gs)
    groups = []; used = np.zeros(len(w), bool)
    for i in range(len(w)):
        if used[i]: continue
        m = np.abs(w - w[i]) < 1e-7; used |= m; groups.append(np.where(m)[0])
    for g, s in zip(groups, signs_by_block):
        Q = V[:, g]; d = Q.shape[1]; n = d // 2; Jb = Q.T @ J0 @ Q          # Jb antisymmetrisch, Jb^2 = -1
        bs = []; M = np.eye(d)
        for _ in range(n):
            v = rng.normal(size=d)
            for b in bs: v -= b * (b @ v)
            for b in bs: v -= (Jb @ b) * ((Jb @ b) @ v)
            v /= np.linalg.norm(v); bs.append(v)
        W = np.array(bs + [Jb @ b for b in bs]).T                              # Spalten [b1..bn, J b1..J bn]
        Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Uq, _ = np.linalg.qr(Z)
        Kc = Uq @ np.diag(s) @ Uq.conj().T; Mc = 1j * Kc
        Rr = np.block([[Mc.real, -Mc.imag], [Mc.imag, Mc.real]])
        out += Q @ (W @ Rr @ W.T) @ Q.T
    return out, groups, J0
def block_dims(Gs):
    w, V = np.linalg.eigh(-Gs @ Gs); vals, cnt = np.unique(np.round(w, 7), return_counts=True); return vals, cnt
def run_A(label, Gs, Rs, Ls, c=1.0, nsample=2000):
    print(f"\n--- {label}, Erzeuger c*G mit c = {c:+.0f} ---")
    X = c * Gs; d = X.shape[0]
    print(f"  Dimension {d}; Nullraum von cG: dim {nullity(X)}; Eigenwerte von -(cG)^2 (Wert: reelle Vielfachheit): {dict(zip(*[a.tolist() for a in block_dims(X)]))}")
    Jp = polar_part(X)
    if Jp is None: print("  Nullraum vorhanden: Polarteil nicht definiert"); return
    print(f"  Polarteil Jpol = cG/|cG|: J^2 = -1: {nrm(Jp@Jp+np.eye(d)):.1e}, [J,G]: {nrm(Jp@X-X@Jp):.1e}; |Jpol - sign(c)*G/|G|| = {nrm(Jp - np.sign(c)*polar_part(Gs)):.1e}")
    print(f"  Vergleich mit R8: |Jpol + sign(c) R8| = {nrm(Jp + np.sign(c)*Rs):.1e}, |Jpol - sign(c) R8| = {nrm(Jp - np.sign(c)*Rs):.1e}  (R8 auf diesem Raum; L8: |Jpol -+ sign(c) L8| = {nrm(Jp + np.sign(c)*Ls):.1e} / {nrm(Jp - np.sign(c)*Ls):.1e})")
    for conv, sg in (("Vorab (-J cG >= 0)", -1), ("Schroedinger (+J cG >= 0)", +1)):
        ok, mn, asy = psd(sg * Jp @ X); print(f"  Polarteil, {conv}: min Eig = {mn:+.6f}, psd {ok}, Spektrum {spec(sg*Jp@X)}")
        ok2, mn2, _ = psd(-sg * Jp @ X); print(f"      -Polarteil, {conv}: min Eig = {mn2:+.6f}, psd {ok2}")
    vals, cnt = block_dims(X); nb = [int(m // 2) for m in cnt]
    # (1) Strukturaufzaehlung: je Block ein Vorzeichenmuster, K = U diag(s) U^H mit p plus-Eintraegen, p = 0..n
    print("  Strukturaufzaehlung (Block = Eigenraum von G^2; p = Zahl der +1 in K auf dem Block, K=+1 ueberall <=> J = Polarteil):")
    tbl = []
    for ps in itertools.product(*[range(n + 1) for n in nb]):
        sb = [np.array([1] * p + [-1] * (n - p)) for p, n in zip(ps, nb)]
        J, groups, J0 = commutant_J(X, sb, rng)
        assert nrm(J @ J + np.eye(d)) < 1e-9 and nrm(J @ X - X @ J) < 1e-9 and nrm(J @ J.T - np.eye(d)) < 1e-9
        res = {}
        for tag, sg in (("-J cG", -1), ("+J cG", +1)):
            ok, mn, _ = psd(sg * J @ X); res[tag] = (ok, mn)
        tbl.append((ps, res["-J cG"], res["+J cG"], nrm(J - Jp), nrm(J + Jp)))
    nposV = [t for t in tbl if t[1][0]]; nposS = [t for t in tbl if t[2][0]]
    print(f"   Muster gesamt: {len(tbl)}; davon -J cG psd (Vorab-Konvention): {len(nposV)} -> Muster {[t[0] for t in nposV]}, |J-Jpol| = {[round(t[3],9) for t in nposV]}")
    print(f"                           davon +J cG psd (Schroedinger-Konvention): {len(nposS)} -> Muster {[t[0] for t in nposS]}, |J+Jpol| = {[round(t[4],9) for t in nposS]}")
    print("   kleinster Eigenwert von -J cG je Muster (alle):", {t[0]: round(t[1][1], 4) for t in tbl})
    # (2) Stichprobe
    cV = cS = tot = 0; hitsV = []; hitsS = []; mins = []
    for _ in range(nsample):
        sb = [rng.choice([-1, 1], size=n) for n in nb]
        J, _, _ = commutant_J(X, sb, rng); tot += 1
        okV, mnV, _ = psd(-J @ X); okS, mnS, _ = psd(J @ X)
        if okV: cV += 1; hitsV.append(nrm(J - Jp))
        if okS: cS += 1; hitsS.append(nrm(J + Jp))
        mins.append(mnV)
    print(f"  Stichprobe {tot} zufaellige J im Kommutanten (Vorzeichen je Block zufaellig, U Haar-zufaellig): -J cG psd bei {cV}; davon J = Jpol (max Abw. {max(hitsV) if hitsV else float('nan'):.1e}); "
          f"+J cG psd bei {cS}; davon J = -Jpol (max Abw. {max(hitsS) if hitsS else float('nan'):.1e}); Erwartung {tot}/2^(Zahl komplexer Dimensionen) = {tot/2**sum(nb):.1f}")
    # (3) Zusaetzlich: gleichverteilte J = Q J0 Q^T mit Q in Kommutant von G (gleicher J) und mit Q aus O(d) (J im Kommutanten? nein)
    nc = 0
    for _ in range(500):
        Q, _ = np.linalg.qr(rng.normal(size=(d, d))); Jr = Q @ Jp @ Q.T
        if nrm(Jr @ X - X @ Jr) < 1e-7: nc += 1
    print(f"  Kontrolle: von 500 zufaellig orthogonal gedrehten Jpol liegen {nc} im Kommutanten (das Aufzaehlen oben ist daher noetig).")
    return Jp

# A1: ganz S16
run_A("ganz S (16-dim)", G, Rm, Lm, +1.0)
run_A("ganz S (16-dim)", G, Rm, Lm, -1.0)
# A2: Unterraum S (8-dim), beide Lagen
for lname, ns in LAGE.items():
    Bm = space(ns); P = Bm.T @ Bm
    leak = nrm((I16 - P) @ G @ P) + nrm((I16 - P) @ Lm @ P) + nrm((I16 - P) @ Rm @ P)
    print(f"\n[Lage {lname}] S ist invariant unter G, L8, R8: Leck {leak:.1e}")
    Gs, Rs, Ls = Bm @ G @ Bm.T, Bm @ Rm @ Bm.T, Bm @ Lm @ Bm.T
    run_A(f"S (8-dim), Lage {lname}", Gs, Rs, Ls, +1.0)
    run_A(f"S (8-dim), Lage {lname}", Gs, Rs, Ls, -1.0)

# A3: die acht Erzeuger (H343) und die Familie aL + bR: Polarteil, Nullraum, Einheit
print("\n--- Polarteil der acht Erzeuger (H343) auf S16: Nullraum, Polarteil = +-R8 / +-L8 ?  (Spektrum von R8*X und L8*X) ---")
for nm, X in (("+G", G), ("-G", -G), ("+KGK", KGK), ("-KGK", -KGK), ("+L8", Lm), ("-L8", -Lm), ("+R8", Rm), ("-R8", -Rm)):
    Jp = polar_part(X)
    rel = {s: nrm(Jp - sg * M) for s, sg, M in (("+R8", 1, Rm), ("-R8", -1, Rm), ("+L8", 1, Lm), ("-L8", -1, Lm))}
    gem = min(rel, key=rel.get)
    print(f"  {nm:5s}: Nullraum {nullity(X)}, Polarteil = {gem} (Abw. {rel[gem]:.1e}); R8*X: {spec(Rm@X)}; L8*X: {spec(Lm@X)}; einheitlich (eine Uhr auf Kern und Richtungen: R8-Einheit gemeinsam): {len(spec(Rm@X))==1 or all(v>0 for v in spec(Rm@X)) or all(v<0 for v in spec(Rm@X))}")
print("\n--- Familie X(a,b) = aL8 + bR8: Polarteil; Positive-Frequenz-Einheit gleich R8 bzw. L8? (Stichproben, wie H345) ---")
cnt = {}
for _ in range(2000):
    a, b = rng.normal(size=2); X = a * Lm + b * Rm
    Jp = polar_part(X)
    if Jp is None: key = "Nullraum"
    else:
        key = ("Jpol=sign(b)R8" if nrm(Jp - np.sign(b) * Rm) < 1e-8 else "Jpol=sign(a)L8" if nrm(Jp - np.sign(a) * Lm) < 1e-8 else "anders"); key += f"; |b|>|a|: {abs(b)>abs(a)}"
    cnt[key] = cnt.get(key, 0) + 1
print("  ", cnt, "(Jpol = +-R8 genau fuer |b|>|a|, +-L8 sonst: die Einheit ist durch den Erzeuger festgelegt, nicht vorgegeben)")


# A5: Bezug zu H401: die L-Ablesung L8*G ist ein J im Kommutanten, aber nicht der Polarteil
J0 = polar_part(G)
print("\n--- A5 (Bezug H401): J = +-L8, +-R8 im Kommutanten von G; K := -J0 J (Involution), Ablesung J G ---")
for nm, J in (("+R8", Rm), ("-R8", -Rm), ("+L8", Lm), ("-L8", -Lm)):
    K = -J0 @ J; kd = np.round(np.diag(K), 9)
    print(f"  J = {nm}: J^2=-1 {nrm(J@J+I16)<1e-9}, [J,G]=0 {nrm(J@G-G@J)<1e-9}, K symm. Involution {nrm(K@K-I16)<1e-9 and nrm(K-K.T)<1e-9}; K auf Kern {sorted({float(x) for x in kd[KERN]})}, auf Richtungen {sorted({float(x) for x in kd[DIRS]})}; "
          f"Spektrum J G (Zeitentwicklung exp(tG) = exp(-t J (JG)) bis auf Konvention): {spec(J@G)}; Spektrum -J G: {spec(-J@G)}")
print("  -> L8 ist nicht der Polarteil: K hat auf Kern und Richtungen entgegengesetzte Vorzeichen; bei J = +-L8 haben JG und -JG gemischte Vorzeichen (Betraege 3/2 auf dem Kern, 1/2 auf den Richtungen, mit entgegengesetztem Vorzeichen): auf einem der beiden Teile negative Frequenz bezueglich der L-Einheit, auch wenn S6 (Fluss von G) gilt.")

# ------------------------------------------------------------------------------------------- Teil C
print("\n\n##### TEIL C (blind, rechnend): Minkowski-Fall, Frequenz bezueglich d_t gegen J+ = +i #####")
print("Gleichung D f = 0 mit d0 -> -i d_t (k554): -i d_t f + L8 d_8 f = 0 (homogen in x1..x7), Orientierung s der Tiefe: -i d_t f + s L8 d_8 f = 0.")
print("Familie f_{c,s} = S(c t) exp(-i c s x8 (1/2 + T8)) F0; A8 = L8 G = 1/2 + T8:", f"|A8 - (1/2+T8)| = {nrm(A8-(0.5*I16+T8)):.1e}")
def res_f(c, s, F0, t, x8, h=1e-5):
    f = lambda tt, xx: expm(c * tt * G) @ (expm(-1j * c * s * xx * A8) @ F0)
    dt = (f(t + h, x8) - f(t - h, x8)) / (2 * h); d8 = (f(t, x8 + h) - f(t, x8 - h)) / (2 * h)
    return nrm(-1j * dt + s * Lm @ d8) / max(1.0, nrm(f(t, x8)))
worst = 0
for c in (1.0, -1.0):
    for s in (1, -1):
        for _ in range(5):
            F0 = rng.normal(size=N) + 1j * rng.normal(size=N); worst = max(worst, res_f(c, s, F0, rng.normal(), rng.normal()))
print(f"Residuum der Gleichung fuer c = +-1, s = +-1 (numerische Ableitung h=1e-5, 20 Zufallsfelder): max {worst:.1e}  [Orientierung s' = s noetig, Gegenprobe s' = -s unten]")
# s' != s ist keine Loesung:
F0 = rng.normal(size=N) + 1j * rng.normal(size=N); c, s, sp = 1.0, 1, -1
f = lambda tt, xx: expm(c * tt * G) @ (expm(-1j * c * sp * xx * A8) @ F0); h = 1e-5
r = nrm(-1j * (f(0.3 + h, 0.2) - f(0.3 - h, 0.2)) / (2 * h) + s * Lm @ (f(0.3, 0.2 + h) - f(0.3, 0.2 - h)) / (2 * h)) / max(1, nrm(f(0.3, 0.2)))
print(f"  Gegenprobe: falsche Kopplung (Orientierung der Tiefe s = +1 in der Gleichung, aber Welle mit s' = -1): Residuum {r:.2e} (muss gross sein)")
# Projektoren
def Pi(J, sgn): return 0.5 * (I16 - sgn * 1j * J)              # Projektor auf J = sgn * i
def omega_decomp():
    """Eigenzerlegung von G (komplex): G v = -i w v, w in {+-3/2, +-1/2}; Projektoren auf die w-Eigenraeume."""
    out = {}
    for w in (1.5, -1.5, 0.5, -0.5):
        # G v = -i w v  <=>  v in ker(G + i w) ; Projektor ueber Polynom in G: Produkt (G - mu)/(lam - mu) ueber die anderen Eigenwerte
        lam = -1j * w; P = I16.astype(complex)
        for w2 in (1.5, -1.5, 0.5, -0.5):
            if w2 == w: continue
            mu = -1j * w2; P = P @ (G - mu * I16) / (lam - mu)
        out[w] = P
    return out
PW = omega_decomp()
print(f"Spektralprojektoren von G: Summe = 1: {nrm(sum(PW.values())-I16):.1e}; Rang je w: " + ", ".join(f"w={w:+.1f}: {int(round(np.trace(P).real))}" for w, P in PW.items()))
print("  I = R8: I = +i auf w = +3/2, +1/2 (G = -I H):", {w: nrm(Rm @ P - 1j * P) < 1e-9 for w, P in PW.items()})
def Ppos(c):
    """Anteil mit positiver d_t-Frequenz: Zeitabhaengigkeit e^{-i Omega t}, Omega = c w > 0  (G v = -i w v, S(ct) v = e^{-i c w t} v)."""
    return sum(P for w, P in PW.items() if c * w > 0)
def Pjplus(c, conv):
    if conv == "Vorab": J = np.sign(c) * polar_part(G)         # J+ = sign(c) G/|G|
    elif conv == "Schroedinger": J = -np.sign(c) * polar_part(G)  # J+ = sign(c) R8
    elif conv == "fest +R8": J = Rm
    elif conv == "fest -R8": J = -Rm
    elif conv == "fest +L8": J = Lm
    elif conv == "fest -L8": J = -Lm
    return Pi(J, +1)
print("\nC1 (gebunden, S6): Anteil positiver Frequenz bezueglich d_t (Omega = c w) gegen den Anteil J = +i, fuer verschiedene Definitionen von J+ (Abstand der Projektoren, Frobenius; 0 = gleich):")
print("   | c | J+ definiert als | |Ppos - P(J+=+i)| | Rang Ppos | Rang P(J+=+i) |")
tabC1 = []
for c in (1.0, -1.0):
    for conv in ("Schroedinger", "Vorab", "fest +R8", "fest -R8", "fest +L8", "fest -L8"):
        P1 = Ppos(c); P2 = Pjplus(c, conv); d = nrm(P1 - P2)
        tabC1.append((c, conv, d))
        print(f"   | {c:+.0f} | {conv:13s} | {d:.3e} | {int(round(np.trace(P1).real))} | {int(round(np.trace(P2).real))} |")
print("   Ppos(c) gegen Komplement (Negativfrequenz-Anteil): P(J+=+i) + P(J+=-i) = 1, also bedeutet |Ppos - P(J+=-i)| = 0 die vertauschte Lesart:")
for c in (1.0, -1.0):
    print(f"   c = {c:+.0f}: |Ppos - P(R8=-i)| = {nrm(Ppos(c)-Pi(Rm,-1)):.3e}, |Ppos - P(R8=+i)| = {nrm(Ppos(c)-Pi(Rm,+1)):.3e}")
print("\nC2 (numerische Fourier-Kontrolle): f_{c,s}(t, x8) auf t in [0, 4 pi) mit 64 Stuetzstellen, FFT (Konvention e^{-i Omega t}, Omega = (Tn-m)/2 fuer m > Tn/2); Anteil Omega>0 gegen P(J+=+i) f(0,x8):")
Tn = 64; ts = np.arange(Tn) * 4 * np.pi / Tn
for c in (1.0, -1.0):
    for s in (1, -1):
        F0 = rng.normal(size=N) + 1j * rng.normal(size=N); x8 = 0.7
        fs = np.array([expm(c * t * G) @ (expm(-1j * c * s * x8 * A8) @ F0) for t in ts])    # (Tn, 16)
        Fk = np.fft.fft(fs, axis=0) / Tn      # numpy: f(t_j) = sum_m Fk[m] e^{+2 pi i m j/Tn} = sum_m Fk[m] e^{+i (m/2) t_j}  -> e^{-i Omega t} mit Omega = -m/2 (Bin m >= Tn/2 steht fuer m - Tn)
        mpos = [m for m in range(Tn // 2 + 1, Tn)]; fpos = sum(Fk[m] for m in mpos)   # Omega = (Tn - m)/2 > 0
        f0 = fs[0]; sp = float(np.abs(Fk[mpos]).sum())
        out = []
        for conv in ("Schroedinger", "Vorab", "fest +R8"):
            out.append(f"{conv}: {nrm(fpos - Pjplus(c,conv) @ f0):.1e}")
        used = sorted({m for m in range(Tn) if np.abs(Fk[m]).max() > 1e-9})
        print(f"   c = {c:+.0f}, s = {s:+d}: genutzte Bins m (Omega = -m/2 bzw. (Tn-m)/2): {used}; |fpos - P(J+=+i) f0|: " + "; ".join(out))
print("\nC3 (Tiefe): Anteil und Laufrichtung in x8; positive d_t-Frequenz Omega = c w, Tiefenphase exp(-i c s a x8) mit a = 3/2 (Kern), -1/2 (Richtungen):")
print("   | c | s | Anteil (I = ?) | sector | Omega | k8 (Phase exp(-i Omega t + i k8 x8)) | Laufrichtung x8 | positive Frequenz (d_t)? | J+ (Schroedinger) = +i? |")
for c in (1.0, -1.0):
    for s in (1, -1):
        for sgn in (1, -1):
            for nm, w, a in (("Kern", 1.5, 1.5), ("Richtungen", 0.5, -0.5)):
                # I = sgn*i  ->  G v = -I H v = -sgn i w v  -> Omega = c * sgn * w ; Tiefenphase exp(-i c s a x8): k8 = -c s a   [exp(+i k8 x8)]
                Om = c * sgn * w; k8 = -c * s * a; vel = Om / k8
                Jplus_i = (np.sign(c) * sgn == 1)
                print(f"   | {c:+.0f} | {s:+d} | I={'+' if sgn>0 else '-'}i | {nm} | {Om:+.2f} | {k8:+.2f} | {'+x8' if vel>0 else '-x8'} | {'ja' if Om>0 else 'nein'} | {'ja' if Jplus_i else 'nein'} |")
print("   Probe: Omega > 0  <=>  J+ = +i in allen 32 Zeilen? ", all((c*sgn*w > 0) == (np.sign(c)*sgn == 1) for c in (1,-1) for sgn in (1,-1) for w in (1.5,0.5)))

print("\nC4 (nicht gebunden, ohne S6): homogene ebene Wellen der Gleichung -i d_t f + L8 d_8 f = 0 allein (G kommt nicht vor): f = e^{-i Om t + i k x8} v, (Om - i k L8)... also L8 v = -i (Om/k) v:")
print("   Om = |k| > 0 (positive d_t-Frequenz) verlangt L8 v = -+ i v je nach Vorzeichen von k. Anteil I = R8 = +i/-i in diesen Eigenraeumen:")
PLm, PLp = Pi(Lm, -1), Pi(Lm, +1)        # L8 = -i, L8 = +i
for kk in (+1.0, -1.0):
    # -Om + i k L8 = 0 -> L8 v = (Om/(i k)) v = -i (Om/k) v ; Om = 1 -> L8 v = -i/k v
    ev = -1.0 / kk                          # L8 v = i*ev v
    PL = Pi(Lm, int(np.sign(ev)))
    # Kontrolle: v im Bild von PL loest die Gleichung
    v = PL @ (rng.normal(size=N) + 1j * rng.normal(size=N))
    resid = nrm(-1.0 * v + 1j * kk * Lm @ v)       # f=e^{-i Om t + i k x}, Om = 1: (-i)(-i Om) = -Om;  L8 (i k) -> + i k L8
    for sec, idxs in (("Kern", KERN), ("Richtungen", DIRS)):
        Q = np.zeros((N, N)); Q[idxs, idxs] = 1
        vs = Q @ v
        fp = nrm(Pi(Rm, +1) @ vs) ** 2 / max(nrm(vs) ** 2, 1e-30)
        print(f"   Om = +1, k = {kk:+.0f}: {sec}: Residuum {resid:.1e}; Anteil I = +i: {fp:.3f}, I = -i: {1-fp:.3f}   (L8 v = {'+' if ev>0 else '-'}i v)")
print("   => Mit positiver d_t-Frequenz allein (ohne Bindung an den Fluss von G) enthaelt die Loesungsmenge Anteile mit I = +i UND I = -i in Kern und Richtungen: J+ = +i ist dann nicht dasselbe wie 'd_t-Frequenz positiv'.")

print("\nC5 (analytisch fortgesetzt): Die Loesung zu x0 reell, f = S(c x0) exp(c x8 A8) F0, bei x0 = i t:  S(i c t) hat Zeitabhaengigkeit exp(c w t) (reell), keine Phase:")
for c in (1.0,):
    print("   Eigenwerte von i c G (als Generator in t):", sorted(set(np.round(np.linalg.eigvals(1j * c * G).real, 9).tolist())), " (reell: Wachstum/Abfall, keine Frequenz bezueglich d_t)")
print("   Die Minkowski-Lesart von k554 nimmt theta = c*t (reell) und d0 = -i d_t, nicht theta = c*x0 mit x0 = i t.")


print("\nC6 (Bezug H343): Port-Groesse z = (a^2-b^2)/(a^2+b^2) des reellen Felds F = a S(ct) F0 + b S(-ct) F0 (F0 reell) gegen den Anteil positiver d_t-Frequenz (Omega = c w > 0):")
print("   | c | a | b | z | Anteil Omega>0 (Gesamtfeld) | |P(J+=+i) F(0)|^2/|F(0)|^2 | Kern allein | Richtungen allein |")
Qk = np.diag([1.0 if i in KERN else 0.0 for i in range(N)]); Qd = I16 - Qk
for c in (1.0, -1.0):
    for (a, b) in ((1.0, 0.0), (0.8, 0.6), (1.0, 1.0), (0.3, 0.9)):
        F0 = rng.normal(size=N); z = (a*a - b*b) / (a*a + b*b); res = []
        for Q in (I16, Qk, Qd):
            f0 = Q @ F0
            # F(t) = sum_w (a e^{-i c w t} + b e^{+i c w t}) P_w f0: Omega = c w (a-Term) bzw. Omega = -c w (b-Term)
            pos = sum(a * a * nrm(PW[w] @ f0) ** 2 for w in PW if c * w > 0) + sum(b * b * nrm(PW[w] @ f0) ** 2 for w in PW if -c * w > 0)
            tot = sum((a * a + b * b) * nrm(PW[w] @ f0) ** 2 for w in PW)
            res.append(pos / tot)
        F = lambda t: a * expm(c * t * G) @ F0 + b * expm(-c * t * G) @ F0
        pj = nrm(Pjplus(c, "Schroedinger") @ F(0.0)) ** 2 / nrm(F(0.0)) ** 2
        print(f"   | {c:+.0f} | {a:.1f} | {b:.1f} | {z:+.3f} | {res[0]:.6f} | {pj:.6f} | {res[1]:.6f} | {res[2]:.6f} |")
print("   => Fuer ein reelles Feld ist der Anteil positiver Frequenz 1/2 (die Konjugation tauscht die Vorzeichen von Omega), unabhaengig von z; z (Netto-Strom, H343) ist keine Frequenz-Groesse. Dasselbe gilt fuer den Anteil J+=+i bei t=0 (exakt 1/2, auch auf Kern und Richtungen einzeln).")

# ------------------------------------------------------------------------------------------- D
print("\n\n##### TEIL D (Rechnungsanteil): Verwendung x Eigenschaften, aus A und C #####")
print("| Verwendung | Erzeuger | Einheit J+ | haengt an sign(c)? | J+ = sign(c)*(Polarteil von G) bzw. Schroedinger sign(c)*R8 | braucht S7 ueber S6 hinaus? |")
print("|---|---|---|---|---|---|")
print("| A, 16-dim und S (beide Lagen): J+ eindeutig | cG | Polarteil | ja (c -> -c dreht J+) | ja, Rest 0 (siehe A) | nein (nur Spektralbedingung) |")
print("| C1: d_t-Frequenz > 0 gegen J+ = +i, gebunden (S(ct)) | cG | sign(c)*R8 (Schroedinger) | ja | Abstand 0 fuer c = +-1 | nein |")
print("| C1: dasselbe mit fester Einheit +R8 (nicht sign(c)-abhaengig) | cG | +R8 | nein | Abstand 0 fuer c = +1, >0 fuer c = -1 (siehe C1) | ja: ein Vorzeichen, das nicht an sign(c) haengt |")
print("| C1: dasselbe mit L8 als Einheit | cG | +-L8 | nein | Abstand >0 (spaltet Kern/Richtungen) | ja |")
print("| C4: Minkowski-Gleichung ohne Bindung an S(ct) | beliebig (Om frei) | -- | -- | nein: I = +-i beide auftretend | ja (S6 noetig) |")
print("Ende k632.")
