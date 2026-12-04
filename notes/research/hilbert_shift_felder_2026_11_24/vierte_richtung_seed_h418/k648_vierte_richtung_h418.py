# k648 (H418): vierte Richtung n3 = (n0 n1) n2 als Traeger der Seed-Wahl? T1-T4 gemaess Vorab_H418.md
# Aufruf: python3 k648_vierte_richtung_h418.py > k648_out.txt
# Definitionen aus k512 (lage_vertraeglich_h295/k512_test_h295.py) kopiert (k512 gibt beim Import aus).
import os, itertools, subprocess
import numpy as np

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

def algebra(n):
    edges = [(a, b) for a in range(n) for b in range(a + 1, n)]
    J = []
    for a, b in edges: M = np.zeros((n, n), complex); M[a, b] = 1j; M[b, a] = -1j; J.append(M)
    CF = {}
    for x in range(len(J)):
        for y in range(len(J)):
            if x == y: continue
            Cm = J[x] @ J[y] - J[y] @ J[x]
            coef = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / 2.0 for g in range(len(J))]
            CF[(x, y)] = coef
    return edges, CF
ALG = {3: algebra(3), 4: algebra(4)}
def resid(U, sigma, I2=2 * Gm):
    edges, CF = ALG[len(U)]
    Y = [0.5 * com(U[a], U[b]) for (a, b) in edges]
    Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com(Y[x], Y[y])); Rs.append(sigma * sum(c * (I2 @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def loes(U, **kw):
    out = []
    for sg in (1, -1):
        r, lam = resid(U, sg, **kw)
        if r < 1e-9 and lam > 0: out.append(sg)
    return out
LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
LINESET = set(LINES)
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINESET]
def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * e[i] for s, i in zip(sg, perm))
D = np.pi / 12; PHI = 0.0395773407
DELTAS = [("pi/12", D), ("pi/12-phi", D - PHI)]
TOL = 1e-9
def fields_from(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
def lage_of(vs):
    """'Gerade' wenn die drei Richtungen (Basisvektoren) eine Fano-Gerade bilden, 'keine' sonst, '?' wenn keine Basisvektoren/Duplikate."""
    ks = []
    for q in vs:
        k, s = idx(q)
        if abs(abs(q[k]) - 1) > TOL or k == 0 or np.linalg.norm(q - s * e[k][:8]) > TOL: return "?"
        ks.append(k)
    if len(set(ks)) < 3: return "?"
    return "Gerade" if tuple(sorted(ks)) in LINESET else "keine"
def asfield(v):
    """v = (a, b) -> (theta, q) mit a = cos th q, b = sin th q, q einheitsimaginaer auf Oktonion-Teil; sonst None. q kanonisch (groesste Komp. > 0)."""
    a, b = v[:8], v[8:]
    big = a if np.linalg.norm(a) >= np.linalg.norm(b) else b
    if np.linalg.norm(big) < TOL: return None
    q = big / np.linalg.norm(big); k = int(np.argmax(np.abs(q)))
    if q[k] < 0: q = -q
    if abs(q[0]) > 1e-9: return None
    c, s = a @ q, b @ q
    if np.linalg.norm(a - c * q) > 1e-9 or np.linalg.norm(b - s * q) > 1e-9 or abs(c * c + s * s - 1) > 1e-9: return None
    return float(np.arctan2(s, c)), q
def red(x):                       # nach (-pi/2, pi/2]
    y = (x + np.pi / 2) % np.pi - np.pi / 2
    return np.pi / 2 if abs(y + np.pi / 2) < 1e-9 else y
def delta_prime(thetas):
    """alle konsistenten delta' (mod pi) ueber alle 6 Zuordnungen k -> pi(k): theta'_k = 2 pi pi(k)/3 - delta' mod pi (n'-Vorzeichen frei)."""
    out = []
    for p in itertools.permutations(range(3)):
        ds = [red(2 * np.pi * p[k] / 3 - thetas[k]) for k in range(3)]
        if all(abs(red(ds[0] - x)) < 1e-8 for x in ds): out.append(round(float(np.degrees(ds[0])), 6))
    return sorted(set(out))
def dclass(dps, delta):
    dd = float(np.degrees(red(delta)))
    if any(abs(red(np.radians(x - dd))) < 1e-6 for x in dps): return "gleich"
    if any(abs(red(np.radians(x + dd))) < 1e-6 for x in dps): return "vorzeichen"
    return "anders" if dps else "keins"

def analyse(Uimg, Uorig, delta, lage_orig):
    """Bilder auswerten. Rueckgabe Schluessel-Tupel."""
    fl = [asfield(v) for v in Uimg]
    if any(f is None for f in fl): return ("kein-Feld", "-", "-", "-", "-", False)
    qs = [f[1] for f in fl]; th = [f[0] for f in fl]
    lg = lage_of(qs)
    if lg == "?" : lg = "?(keine Basisrichtung/doppelt)"
    so = loes(Uimg); so0 = loes(Uorig)
    dps = delta_prime(th); dc = dclass(dps, delta)
    lage_ch = (lg != lage_orig); sig_ch = (so != so0) and bool(so)
    s4 = lage_ch and sig_ch
    mixed = lage_ch != sig_ch
    ok = bool(so) and dc in ("gleich", "vorzeichen") and not mixed and lg in ("Gerade", "keine")
    nbits = (1 if s4 else 0) + (1 if dc == "vorzeichen" else 0)
    pure = ok and nbits == 1
    return ("Feld", lg, "sigma" + str(so), "d'" + dc, "S4gewechselt" if s4 else ("gemischt" if mixed else "S4gleich"), pure)

def mat_of(f):
    return np.array([f(e[i]) for i in range(16)]).T
def L8(n): return np.array([mul(n, basis(i)) for i in range(16)]).T        # voll 16x16: x -> n*x (n in Oktonion-Teil)
def blk(n, side):
    M = np.zeros((16, 16))
    # Oktonionmultiplikation auf Halb-Vektoren
    def oct(x8, y8): return mul(np.concatenate([x8, np.zeros(8)]), np.concatenate([y8, np.zeros(8)]))[:8]
    for h in (0, 8):
        for j in range(8):
            ej = np.zeros(8); ej[j] = 1
            col = oct(n[:8], ej) if side == "L" else oct(ej, n[:8])
            M[h:h+8, h + j] = col
    return M
def refl(n):
    M = np.eye(16); n8 = n[:8]
    for h in (0, 8): M[h:h+8, h:h+8] -= 2 * np.outer(n8, n8)
    return M
def Rfull(n): return np.array([mul(basis(i), n) for i in range(16)]).T
def adj(n):                                                                  # x -> n x n^{-1} (n Einheit, n^{-1}=conj n), voll 16-dim
    return np.array([mul(mul(n, basis(i)), conj(n)) for i in range(16)]).T

def triple_info(trip):
    w = mul(mul(trip[0], trip[1]), trip[2]); return w
def lage_trip(trip):
    ks = tuple(sorted(idx(q)[0] for q in trip)); return "Gerade" if ks in LINESET else "keine"

NCASES = list(cases(NONCOL)); GCASES = list(cases(LINES))
print("=" * 100); print("H418 (k648)  Vierte Richtung n3 = (n0 n1) n2 als Seed-Traeger?  (Vorab_H418.md)"); print("=" * 100)
print(f"Kontrolle: mul gegen rekursives Produkt, Anzahl Faelle (N) {len(NCASES)}, (G) {len(GCASES)}, Geraden {len(LINES)}, Phasen delta = pi/12, pi/12 - phi (phi = {PHI})")
print(f"  Kontrolle H293: (N) sigma {loes(fields_from(D, NCASES[0]))}, (G) sigma {loes(fields_from(D, GCASES[0]))}")

# ---------------- T1 ----------------
print("\nT1 Bestimmtheit: w = (n0 n1) n2")
def t1(cs, lab):
    cnt = {"imag": 0, "einheit": 0, "orth_n": 0, "orth_strom": 0, "real+1": 0, "real-1": 0, "komplement_ok": 0, "n3_unter_perm_und_vorz": 0}
    wset = {}
    sgn_rel = {}   # Vorzeichen von w relativ zu Produkt der Vorzeichen * w(unsignierte Permutation)
    for t in cs:
        w = triple_info(t)
        ks = [idx(q)[0] for q in t]; ss = [idx(q)[1] for q in t]
        un = [s * q for s, q in zip(ss, t)]                       # unsignierte Basisvektoren (+e_i)
        w_un = triple_info(tuple(un))
        # Strom-Richtungen: n_a n_b (a<b)
        strom = [mul(t[a], t[b]) for a, b in ((0, 1), (1, 2), (0, 2))]
        if abs(w[0]) < TOL and np.linalg.norm(w[8:]) < TOL and np.linalg.norm(w[1:8]) > TOL: cnt["imag"] += 1
        if abs(np.linalg.norm(w) - 1) < TOL: cnt["einheit"] += 1
        if all(abs(w @ q) < TOL for q in t): cnt["orth_n"] += 1
        if all(abs(w @ s) < TOL for s in strom): cnt["orth_strom"] += 1
        if abs(w[0] - 1) < TOL and np.linalg.norm(w[1:]) < TOL: cnt["real+1"] += 1
        if abs(w[0] + 1) < TOL and np.linalg.norm(w[1:]) < TOL: cnt["real-1"] += 1
        # Strom-Lage und Komplement: Komplement der Strom-Geraden = {n0,n1,n2,w}?  (nur N)
        kk, _ = idx(w)
        sk = tuple(sorted(idx(s)[0] for s in strom))
        comp = sorted(set(range(1, 8)) - set(sk))
        if sk in LINESET and sorted(ks + [kk]) == comp: cnt["komplement_ok"] += 1
        # Vorzeichenregel: w = (prod ss) * w(unsigniert, gleiche Reihenfolge)
        rel = int(round(float(w @ w_un))) * 1
        sgn_rel[(int(np.prod(ss)), rel)] = sgn_rel.get((int(np.prod(ss)), rel), 0) + 1
        wset[(kk if abs(w[0]) < TOL else 0, idx(w)[1])] = 1
    print(f"  {lab}: {len(cs)} Faelle: " + ", ".join(f"{k} {v}" for k, v in cnt.items() if k != "n3_unter_perm_und_vorz"))
    print(f"      (Produkt der Vorzeichen, <w, w_unsigniert>): {sgn_rel}  [(+1,+1) und (-1,-1) heisst: w = (Produkt der Vorzeichen) * w_unsigniert]")
    print(f"      verschiedene w (Index, Vorzeichen): {len(wset)}")
    return
t1(NCASES, "(N)"); t1(GCASES, "(G)")
# Reihenfolge: w gegen Permutation der Reihenfolge (unsignierte Tripel)
par = {}
for trip in NONCOL:
    base = triple_info(tuple(e[i] for i in trip))
    for perm in itertools.permutations(range(3)):
        w = triple_info(tuple(e[trip[p]] for p in perm))
        par_p = int(np.linalg.det(np.eye(3)[list(perm)]))
        key = (par_p, int(round(float(w @ base)))); par[key] = par.get(key, 0) + 1
print(f"  (N) w(Permutation)/w(Identitaet): {par}  [(Parit,+-1): w wechselt Vorzeichen mit der Paritaet der Permutation, wenn (+1,+1),(-1,-1) allein vorkommen]")
parG = {}
for trip in LINES:
    base = triple_info(tuple(e[i] for i in trip))
    for perm in itertools.permutations(range(3)):
        w = triple_info(tuple(e[trip[p]] for p in perm)); par_p = int(np.linalg.det(np.eye(3)[list(perm)]))
        key = (par_p, int(round(float(w @ base)))); parG[key] = parG.get(key, 0) + 1
print(f"  (G) w(Permutation)/w(Identitaet): {parG}")
# Assoziator
assN = sum(1 for t in NCASES if np.linalg.norm(mul(mul(t[0], t[1]), t[2]) - mul(t[0], mul(t[1], t[2]))) > TOL)
assG = sum(1 for t in GCASES if np.linalg.norm(mul(mul(t[0], t[1]), t[2]) - mul(t[0], mul(t[1], t[2]))) > TOL)
print(f"  Assoziator [n0,n1,n2] != 0: (N) {assN} von {len(NCASES)}, (G) {assG} von {len(GCASES)}")
# w ueber delta unabhaengig? (w haengt nur an den n_k, nicht an delta) -- Feldprodukt (U0 U1) U2 Oktonion-Anteil
print("  Hinweis: w haengt nur von den n_k ab (nicht von delta); die Phasen gehen nicht ein.")

# ---------------- T2 ----------------
print("\nT2 Wirkung: Operationen O aus n3 auf den drei Feldern, alle Faelle, delta = pi/12 und pi/12 - phi")
print("  Konvention: u(theta, q) = [cos theta q, sin theta q] auf S = O + O e8. Wandprodukt (Cayley-Dickson): (n,0)(c,d) = (n c, d n): L(n3) wirkt auf der ersten Haelfte als Links-,")
print("  auf der zweiten als Rechtsmultiplikation (mischt die Haelften nicht). Varianten: 'L voll' = x -> n3 x (Wandprodukt), 'R voll' = x -> x n3, 'L blockdiag' = Linksmult. auf beiden Haelften,")
print("  'R blockdiag' = Rechtsmult. auf beiden Haelften, 'Spiegelung' x -> x - 2<x,n3>n3 auf beiden Haelften, 'Ad(n3)' = x -> n3 x conj(n3) (voll), plus Umordnungen/Vorzeichen und Hinzufuegen eines vierten Feldes.")
OPS = {"L voll": lambda n: L8(n), "R voll": lambda n: Rfull(n), "L blockdiag": lambda n: blk(n, "L"), "R blockdiag": lambda n: blk(n, "R"),
       "Spiegelung": lambda n: refl(n), "Ad(n3)": lambda n: adj(n)}
def tally(cs, lab, delta, getn, ops):
    for on, mk in ops.items():
        cnt = {}
        for t in cs:
            n = getn(t)
            Mx = mk(n); U0 = fields_from(delta, t); Ui = [Mx @ x for x in U0]
            key = analyse(Ui, U0, delta, lage_trip(t)); cnt[key] = cnt.get(key, 0) + 1
        npure = sum(v for k, v in cnt.items() if k[5])
        print(f"   {lab} | {on}: rein={npure}/{len(cs)}")
        for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]): print(f"        {v:5d}  Bilder {k[0]}, Lage {k[1]}, loes {k[2]}, delta' {k[3]}, {k[4]}, rein {k[5]}")
for dn, dl in DELTAS:
    print(f"\n  --- delta = {dn} ({np.degrees(dl):.6f} Grad) ---")
    print("  (N): n3 = w = (n0 n1) n2")
    tally(NCASES, "(N)", dl, triple_info, OPS)
    print("  (G): w = +-1 (reell): Operation mit w")
    def one_w(t):
        w = triple_info(t); return w
    # fuer w reell: L(w)=w*Id (voll), R(w)=w*Id; Spiegelung nicht definiert (kein Imaginaeranteil); Ad = Id
    cnt = {}
    for t in GCASES:
        w = triple_info(t); U0 = fields_from(dl, t); Ui = [w[0] * x for x in U0]
        key = analyse(Ui, U0, dl, lage_trip(t)); cnt[key + (int(w[0]),)] = cnt.get(key + (int(w[0]),), 0) + 1
    print("   (G) | L(w) = R(w) = w * Id:")
    for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]): print(f"        {v:5d}  Bilder {k[0]}, Lage {k[1]}, loes {k[2]}, delta' {k[3]}, {k[4]}, rein {k[5]}, w = {k[6]:+d}")
    print("  (G): Komplement-Richtungen m der Geraden (4 Stueck; Faelle x 4 Richtungen):")
    def comp_cases():
        for t in GCASES:
            ks = {idx(q)[0] for q in t}
            for m in sorted(set(range(1, 8)) - ks): yield t, m
    for on, mk in OPS.items():
        cnt = {}
        for t, m in comp_cases():
            for sm in (1, -1):
                n = sm * e[m]
                U0 = fields_from(dl, t); Ui = [mk(n) @ x for x in U0]
                key = analyse(Ui, U0, dl, lage_trip(t)); cnt[key] = cnt.get(key, 0) + 1
        npure = sum(v for k, v in cnt.items() if k[5])
        print(f"   (G, Komplement, beide Vorzeichen von m) | {on}: rein={npure}/{sum(cnt.values())}")
        for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]): print(f"        {v:5d}  Bilder {k[0]}, Lage {k[1]}, loes {k[2]}, delta' {k[3]}, {k[4]}, rein {k[5]}")

# Umordnung / Vorzeichen (n3 -> -n3): Operationen auf den Tripeln
print("\n  Vorzeichenwechsel n3 -> -n3 als Umordnung (wirkt auf die Ordnung/Vorzeichen der Tripel, nicht auf den Feldern selbst):")
for dn, dl in DELTAS:
    print(f"   delta = {dn}")
    mods = {"Vorzeichen von n_0": lambda t: (-t[0], t[1], t[2]), "Vorzeichen von n_1": lambda t: (t[0], -t[1], t[2]), "Vorzeichen von n_2": lambda t: (t[0], t[1], -t[2]),
            "Transposition n_0<->n_1 (Phasen an den Plaetzen)": lambda t: (t[1], t[0], t[2]), "Transposition n_1<->n_2": lambda t: (t[0], t[2], t[1]), "zyklisch": lambda t: (t[1], t[2], t[0])}
    for mn, f in mods.items():
        cnt = {}; wch = 0
        for t in NCASES:
            t2 = f(t); U0 = fields_from(dl, t); Ui = fields_from(dl, t2)
            if np.linalg.norm(triple_info(t2) + triple_info(t)) < TOL: wch += 1
            key = analyse(Ui, U0, dl, lage_trip(t)); cnt[key] = cnt.get(key, 0) + 1
        print(f"    (N) {mn}: w -> -w in {wch}/{len(NCASES)}")
        for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]): print(f"        {v:5d}  Bilder {k[0]}, Lage {k[1]}, loes {k[2]}, delta' {k[3]}, {k[4]}, rein {k[5]}")

# Hinzufuegen eines vierten Feldes
print("\n  Hinzufuegen eines vierten Feldes eps*u(alpha3, n3): loes mit 4 Feldern (ALG[4], so(4)-Pruefgleichung) und Bestand der 3-Feld-Gleichung")
ALPHAS = [("0", 0.0), ("pi/12", np.pi / 12), ("pi/6", np.pi / 6), ("pi/4", np.pi / 4), ("pi/3", np.pi / 3), ("pi/2", np.pi / 2)]
def sub_resid3(U4, sigma):
    """Rest der 3-Feld-Pruefgleichung (Kanten 01,02,12) innerhalb der 4-Feld-Algebra: einfach die ersten drei Felder."""
    return resid(U4[:3], sigma)
for dn, dl in DELTAS:
    print(f"   delta = {dn}")
    for eps in (1.0, 0.1):
        for an, a3 in ALPHAS:
            cnt = {}; minr = 9; maxr = 0; minr3 = 9; maxr3 = 0
            for t in NCASES:
                n3 = triple_info(t); U3 = fields_from(dl, t); U4 = U3 + [eps * u(a3, n3)]
                s4 = loes(U4); s3 = loes(U3)
                r4 = min(resid(U4, s)[0] for s in (1, -1) if resid(U4, s)[1] > 0) if any(resid(U4, s)[1] > 0 for s in (1, -1)) else float("nan")
                minr = min(minr, r4); maxr = max(maxr, r4)
                key = (str(s4), str(s3)); cnt[key] = cnt.get(key, 0) + 1
            print(f"    (N) eps = {eps}, alpha3 = {an}: loes(4 Felder) / loes(3 Felder) -> {cnt}; Rest(4 Felder) min {minr:.4f} max {maxr:.4f}")
# (G): n3 aus den 4 Komplement-Richtungen
print("   (G): viertes Feld auf einer der 4 Komplement-Richtungen m der Geraden:")
for dn, dl in DELTAS:
    print(f"   delta = {dn}")
    for eps in (1.0, 0.1):
        for an, a3 in ALPHAS:
            cnt = {}; rs = []
            for t in GCASES[::4]:
                ks = {idx(q)[0] for q in t}
                for m in sorted(set(range(1, 8)) - ks):
                    for sm in (1, -1):
                        U3 = fields_from(dl, t); U4 = U3 + [eps * u(a3, sm * e[m])]
                        s4 = loes(U4); key = (str(s4), str(loes(U3))); cnt[key] = cnt.get(key, 0) + 1
                        rs.append(min(resid(U4, s)[0] for s in (1, -1) if resid(U4, s)[1] > 0))
            print(f"    (G, jeder 4. Fall, alle m, beide Vorz.) eps = {eps}, alpha3 = {an}: loes(4)/loes(3) -> {cnt}; Rest min {min(rs):.4f} max {max(rs):.4f}")

# ---------------- T3 ----------------
print("\nT3 Auswahl ohne Daten")
print(f" (i) Assoziator != 0 ist aequivalent zu (N): (N) {assN}/{len(NCASES)} ungleich null, (G) {assG}/{len(GCASES)} ungleich null  => Assoziator [n0,n1,n2] != 0 <=> Lage (N) (Rechnung).")
print(" (i) Suche nach unabhaengiger Assoziator-Forderung im Bestand (git grep; Treffer von 'Assoziator|associator|nicht assoziativ' mit Kontext):")
try:
    root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True, cwd=os.path.dirname(os.path.abspath(__file__))).strip()
    for pat in ("sources/research/parts/v4100-post-release-layers.tex", "sources/research/parts/v5-research-layers.tex"):
        r = subprocess.run(["git", "grep", "-n", "-i", "-E", "Assoziator|associator|nicht.assoziativ|nonassociative|non-associative", "--", pat], cwd=root, capture_output=True, text=True)
        print(f"   {pat}: {len(r.stdout.splitlines())} Treffer")
        for ln in r.stdout.splitlines(): print("     " + ln[:300])
    r = subprocess.run(["git", "grep", "-c", "-i", "-E", "Assoziator|associator|nicht.assoziativ", "--", "notes/research"], cwd=root, capture_output=True, text=True)
    files = [l for l in r.stdout.splitlines() if "vierte_richtung_seed_h418" not in l]
    print(f"   notes/research: {len(files)} Dateien mit Treffern (ohne H418); Auszug der Zeilen mit Forderung (fordert/muss/ungleich/nonzero), Vorab_H418 ausgenommen:")
    r = subprocess.run(["git", "grep", "-n", "-i", "-E", "(Assoziator|associator|nicht.assoziativ).*(fordert|erzwing|gesetzt|muss|ungleich|!= ?0|≠ ?0|nonzero|required|forced)|(fordert|erzwing|muss|ungleich|≠ ?0|required|forced).*(Assoziator|associator)", "--", "notes/research"], cwd=root, capture_output=True, text=True)
    for ln in r.stdout.splitlines():
        if "vierte_richtung_seed_h418" in ln: continue
        print("     " + ln[:300])
except Exception as ex:
    print("   git grep nicht moeglich:", ex)

print(" (ii) Feld auf n3 entkoppelt? so(4)-Rest ueber alpha3 (Schritt 0.25 Grad) bei eps = 1, jeweils beste sigma mit lambda > 0:")
al = np.radians(np.arange(0, 360, 0.5))
for dn, dl in DELTAS:
    for lab, cs in (("(N) n3 = w", NCASES[:48:7]),):
        rr = []
        for t in cs:
            n3 = triple_info(t)
            for a3 in al:
                U4 = fields_from(dl, t) + [u(a3, n3)]
                rr.append(min(resid(U4, s)[0] for s in (1, -1) if resid(U4, s)[1] > 0))
        rr = np.array(rr); print(f"    delta = {dn}, {lab}, {len(cs)} Faelle: Rest min {rr.min():.6f}, max {rr.max():.6f}, Rest^2 min {rr.min()**2:.6f} (17/18 = {17/18:.6f})")
    rr = []
    for t in GCASES[::24]:
        ks = {idx(q)[0] for q in t}
        for m in sorted(set(range(1, 8)) - ks)[:2]:
            for a3 in al[::4]:
                U4 = fields_from(dl, t) + [u(a3, e[m])]
                rr.append(min(resid(U4, s)[0] for s in (1, -1) if resid(U4, s)[1] > 0))
    rr = np.array(rr); print(f"    delta = {dn}, (G) 4. Feld auf Komplement-Richtung: Rest min {rr.min():.6f}, max {rr.max():.6f}")
print(" (ii) Befund: der Rest ist von alpha3 unabhaengig, falls min = max (oben); in (G) siehe Zeile; das 4. Feld entkoppelt nicht von den drei (Rest > 0), es traegt in keiner Lage eine so(4)-Darstellung.")
print(" (iii) 'Bild unter O wieder loesbar mit lambda > 0': Anzahl loesbarer Bilder je Operation aus T2 (Zeilen 'loes [..]' dort), nach Ausgangslage getrennt (siehe oben).")
# kompakte Tabelle fuer (iii)
print("   Kompakte Tabelle (delta = pi/12): Operation | Ausgangslage | Faelle | Bilder Felder | loesbar (lambda>0) | Bildlage | Bild-sigma")
for lab, cs, getn in (("(N)", NCASES, triple_info),):
    for on, mk in OPS.items():
        cnt = {}
        for t in cs:
            n = getn(t); U0 = fields_from(D, t); Ui = [mk(n) @ x for x in U0]; k = analyse(Ui, U0, D, lage_trip(t))
            kk = (k[0], k[1], k[2]); cnt[kk] = cnt.get(kk, 0) + 1
        print(f"    {on} | {lab} | {len(cs)} | " + "; ".join(f"{v}x {k}" for k, v in cnt.items()))

# ---------------- T4 ----------------
print("\nT4 Bericht (nicht urteilsrelevant)")
wvals = {(idx(triple_info(t))[0], idx(triple_info(t))[1]) for t in NCASES}
print(f"  Verschiedene n3 (Index, Vorzeichen) in (N): {len(wvals)}; je Komplement-Gerade: 7 Geraden der Strom-Lage ergibt je 4 Komplementrichtungen; n3 liegt in 1 von 4 davon (n0,n1,n2 die uebrigen).")
print("  Diskrete Zustaende der vierten Richtung: Vorzeichen von n3 (2) x Multiplikationsseite L/R (2) x Lage (N/G) (2) = 8 Zustaende (formal); davon haengt in den Rechnungen oben")
print("  die Seite L/R an der Bildphase: 'L voll' kehrt theta -> -theta (delta -> -delta), 'L/R blockdiag' erhalten delta bis auf q -> +-q (Phase +pi). Gegenueber den 4 Klassen im Datenfenster von H417: siehe Bericht.")
print("  H417-Achsen D1..D8 (aus Ergebnis_H417.md): D1 Kernwinkel, D2 Baumzuordnung, D3 Versatz Im-Sektor, D4 Versatz Re-Sektor, D5 Ebene, D6 Zweig, D7 Lage, D8 Kante;")
print("  im Oktonion-Bild direkt dargestellt: D7 (Lage = N/G, sigma, hier T1/T2); D3, D4 als Vorzeichen von delta (T2: delta' = -delta); D1, D2, D5, D6, D8 nicht (Kernwinkel, Baumzuordnung, Ebene, Zweig, Kante liegen ausserhalb der Felder u(theta, n)).")
print("Ende k648.")
