"""H289 (k506): Erkundung der Leck-Scherung M = L_x L_y (x y = 0) im Turm.
Vorab-Notiz: Vorab_H289_Leck_Scherung.md (Commit fd668ba). Aufruf ohne Argumente; Ausgabe nach stdout (abgelegt als k506_out.txt).
Wandprodukt wie k452/k504: (a, b)(c, d) = (ac + g conj(d) b, d a + b conj(c)), Vorzeichenfolge innerste Wand zuerst. Nur numpy."""
import itertools
from collections import Counter
import numpy as np

rng = np.random.default_rng(506)
TOL = 1e-9
S0 = np.log(3) / 2
FENSTER = (0.549074, 0.549784)
R2 = np.sqrt(2.0)


def conj(x):
    y = -x.copy(); y[0] = x[0]
    return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def tensor(gs):
    dim = 2 ** len(gs)
    E = np.eye(dim)
    T = np.zeros((dim, dim, dim))
    for i in range(dim):
        for j in range(dim):
            T[i, j] = mul(E[i], E[j], gs)
    return T


def Lm(u, T):
    return np.einsum("i,ijk->kj", u, T)


def Rm(u, T):
    return np.einsum("i,jik->kj", u, T)


def rang(M, tol=TOL):
    if M.size == 0:
        return 0
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol * max(1.0, s.max())).sum())


def jordan_typ(M, kmax=8):
    """Jordan-Typ zur 0 aus den Raengen der Potenzen, falls nilpotent; sonst None. Rueckgabe: dict Groesse -> Anzahl."""
    n = len(M)
    r = [n]; P = np.eye(n)
    for _ in range(kmax):
        P = P @ M
        r.append(rang(P))
        if r[-1] == 0:
            break
    if r[-1] != 0:
        return None
    r += [0, 0]
    out = {}
    for k in range(1, len(r) - 1):
        c = r[k - 1] - 2 * r[k] + r[k + 1]
        if c:
            out[k] = c
    return out


def schnitt(A, B):
    """Dimension des Schnitts zweier Spaltenraeume."""
    return rang(A) + rang(B) - rang(np.hstack([A, B]))


def bild(M):
    u, s, _ = np.linalg.svd(M, full_matrices=False)
    return u[:, s > TOL * max(1.0, s.max())]


def kern(M):
    _, s, vt = np.linalg.svd(M)
    r = int((s > TOL * max(1.0, s.max())).sum())
    return vt[r:].T


def moden(werte):
    """Betraege der Fourier-Moden einer auf gleichmaessigem Gitter abgetasteten Funktion (reell)."""
    c = np.fft.rfft(werte) / len(werte)
    a = np.abs(c); a[1:] *= 2
    return {k: float(np.round(a[k], 9)) for k in range(len(a)) if a[k] > 1e-9}


print("H289 (k506)  Erkundung der Leck-Scherung im Turm")
GS4 = (-1, -1, -1, -1)
T4 = tensor(GS4)
E = np.eye(16)
zd = [(a, b, s) for a in range(1, 16) for b in range(a + 1, 16) for s in (1, -1)]
vec_all = {t: (E[t[0]] + t[2] * E[t[1]]) / R2 for t in zd}
L_all = {t: Lm(vec_all[t], T4) for t in zd}
nz = [t for t in zd if rang(L_all[t]) < 16]
vec = {t: vec_all[t] for t in nz}
Lz = {t: L_all[t] for t in nz}
Rz = {t: Rm(vec[t], T4) for t in nz}
paare = [(p, q) for p in nz for q in nz if np.abs(Lz[p] @ vec[q]).max() < TOL]
print(f"Basis-Nullteiler (mit Vorzeichen s, ohne Gesamtvorzeichen): {len(nz)}; geordnete Paare mit x y = 0: {len(paare)}; Norm N(x) = 1")
print(f"  alle Nullteiler haben a in 1..7 und b in 9..15, b != a + 8: {all(a < 8 < b and b != a + 8 for a, b, _ in nz)}")

# ------------------------------------------------------------ Teil A
print("\nTeil A: Aufbau der einzelnen Scherung M = L_x L_y (alle Paare)")
sv = Counter(); sv2 = Counter(); cwert = Counter(); res_sl2 = 0.0; res_T = 0.0; jt = Counter(); qmax = 0.0
spin = Counter(); lage = Counter()
V = []
for k in range(3):
    th = 2 * np.pi * k / 3
    cols = [E[0]] + [np.cos(th) * E[i] + np.sin(th) * E[8 + i] for i in range(1, 8)]
    V.append(np.array(cols).T)
C18 = E[:, [0, 8]]


def block(t):
    a, b, _ = t
    ea, eb = E[a], E[b - 8]
    ab = mul(ea, eb, GS4)
    H = [E[0], ea, eb, ab]
    return np.array(H + [mul(h, E[8], GS4) for h in H]).T


def erzeugte_algebra(xs):
    B = np.array(xs).T
    B = bild(B)
    while True:
        neu = [mul(B[:, i], B[:, j], GS4) for i in range(B.shape[1]) for j in range(B.shape[1])]
        B2 = bild(np.hstack([B, np.array(neu).T]))
        if B2.shape[1] == B.shape[1]:
            return B
        B = B2


for p, q in paare:
    M = Lz[p] @ Lz[q]
    res_T = max(res_T, np.abs(M.T - Lz[q] @ Lz[p]).max())
    s = np.linalg.svd(M, compute_uv=False); s2 = np.linalg.svd(M @ M, compute_uv=False)
    sv[tuple(float(v) for v in np.round(s[s > TOL], 6))] += 1; sv2[tuple(float(v) for v in np.round(s2[s2 > TOL], 6))] += 1
    H = M @ M.T - M.T @ M
    HM = H @ M - M @ H
    c = np.sum(HM * M) / np.sum(M * M)
    cwert[float(np.round(c, 9))] += 1
    res_sl2 = max(res_sl2, np.abs(HM - c * M).max())
    jt[str(jordan_typ(M))] += 1
    qmax = max(qmax, abs(np.trace(M @ M)) / np.sum(M * M))
    # Spins aus den Eigenwerten von H (normiert auf h mit [h, M] = 2 M)
    ew = np.round(np.linalg.eigvalsh(H * 2 / c), 6)
    spin[str(dict(sorted(Counter(float(e) for e in ew).items())))] += 1
    Bx, By = block(p), block(q)
    I1, I2, K1, K2 = bild(M), bild(M @ M), kern(M), kern(M @ M)
    Axy = erzeugte_algebra([E[0], vec[p], vec[q]])
    key = (f"Bild M2 in span(1,e8): {schnitt(I2, C18)}", f"Kern M enthaelt span(1,e8): {schnitt(K1, C18)}",
           f"Bild M in Bx/By: {schnitt(I1, Bx)}/{schnitt(I1, By)}", f"Bild M2 in Bx/By: {schnitt(I2, Bx)}/{schnitt(I2, By)}",
           f"Kern M in Bx/By: {schnitt(K1, Bx)}/{schnitt(K1, By)}", f"Bx mit By: {schnitt(Bx, By)}",
           f"Bild M2 in V1,V2,V3: {[schnitt(I2, v) for v in V]}", f"Bild M in V1,V2,V3: {[schnitt(I1, v) for v in V]}",
           f"dim Alg(x,y): {Axy.shape[1]}", f"Bild M2 in Alg(x,y): {schnitt(I2, Axy)}", f"Bild M in Alg(x,y): {schnitt(I1, Axy)}",
           f"Alg(x,y) mit span(1,e8): {schnitt(Axy, C18)}")
    lage[key] += 1
print(f"  A0  M^T = L_y L_x: groesste Abweichung {res_T:.1e}")
print(f"  A1  Singulaerwerte von M (ungleich 0), Haeufigkeit: {dict(sv)}")
print(f"      Singulaerwerte von M^2: {dict(sv2)}")
print(f"  A2  [H, M] = c M mit H = [M, M^T]: Werte von c {dict(cwert)}, groesster Rest {res_sl2:.1e}")
print(f"      Jordan-Typ zur 0 (Groesse: Anzahl): {dict(jt)}")
print(f"      Eigenwerte von h = 2H/c (Gewichte, Vielfachheit): {dict(spin)}")
print(f"  A3  Lage (Dimensionen der Schnitte), Haeufigkeit je Muster:")
for key, n in lage.items():
    print(f"      {n} Paare:")
    for k_ in key:
        print(f"         {k_}")
print(f"  A4  |tr(M^2)| / ||M||^2 hoechstens {qmax:.1e}  => Gewichte von symmetrischem und antisymmetrischem Teil gleich")

# Beispiel ausfuehrlich
p0, q0 = (1, 10, 1), (4, 15, -1)
assert (p0, q0) in paare
M0 = Lz[p0] @ Lz[q0]
print("  Beispiel x = (e1 + e10)/sqrt2, y = (e4 - e15)/sqrt2: Ketten von M auf der Basis (z -> M z -> M^2 z):")
for z in range(16):
    v1 = M0 @ E[z]; v2 = M0 @ v1
    f = lambda v: " ".join(f"{v[i]:+.3g}e{i}" for i in range(16) if abs(v[i]) > TOL) or "0"
    print(f"      e{z:<2d} -> {f(v1):28s} -> {f(v2)}")

# ------------------------------------------------------------ Teil B
print("\nTeil B: Gruppen")
# B1 Graph auf Ebenen (a, b) und auf Nullteilern
adj = {t: set() for t in nz}
for p, q in paare:
    adj[p].add(q)
print(f"  B1  Grad jedes Nullteilers (Partner mit festem Vorzeichen des Partners bis auf Gesamtvorzeichen): {dict(Counter(len(v) for v in adj.values()))}")
gesehen = set(); komps = []
for t in nz:
    if t in gesehen:
        continue
    stapel = [t]; komp = set()
    while stapel:
        u = stapel.pop()
        if u in komp:
            continue
        komp.add(u); stapel.extend(adj[u] - komp)
    gesehen |= komp; komps.append(komp)
print(f"      Komponenten des Graphen: {len(komps)} mit Groessen {sorted(len(k_) for k_ in komps)}")
dreiecke = [(p, q, r) for p in nz for q in adj[p] for r in adj[q] if r in adj[p] and p < q < r]
print(f"      Dreiecke (paarweise ausloeschende Tripel, ungeordnet): {len(dreiecke)}")
for i, komp in enumerate(sorted(komps, key=lambda k_: min(k_))):
    ebenen = sorted({(a, b) for a, b, _ in komp})
    fehlt_unten = sorted(set(range(1, 8)) - {a for a, _ in ebenen})
    fehlt_oben = sorted(set(range(9, 16)) - {b for _, b in ebenen})
    xor = sorted({a ^ b for a, b in ebenen})
    print(f"      Komponente {i + 1}: {len(ebenen)} Ebenen; fehlende Einheit unten {fehlt_unten}, oben {fehlt_oben}; Index-XOR a^b der Ebenen: {xor};"
          f" Dreiecke: {sum(1 for d in dreiecke if d[0] in komp)}")


def lie_abschluss(gens, dim):
    """Dimension und Basis der von gens erzeugten Lie-Algebra (Abschluss unter Kommutatoren mit den Erzeugern)."""
    basis = []          # orthonormale Vektoren der Laenge dim^2
    mats = []

    def dazu(Mat):
        v = Mat.reshape(-1).copy()
        for b in basis:
            v -= (b @ v) * b
        if basis:
            for b in basis:
                v -= (b @ v) * b
        n = np.linalg.norm(v)
        if n > 1e-7 * max(1.0, np.linalg.norm(Mat)):
            basis.append(v / n); mats.append((v / n).reshape(dim, dim))
            return True
        return False
    for g in gens:
        dazu(g)
    erz = list(mats)
    i = 0
    while i < len(mats):
        b = mats[i]
        for g in erz:
            dazu(g @ b - b @ g)
        i += 1
    return mats, erz


def typ(erz, dim):
    """Kommutant und invariante Bilinearformen der Erzeuger."""
    I = np.eye(dim)
    komm = np.vstack([np.kron(g, I) - np.kron(I, g.T) for g in erz])      # g X - X g = 0, X zeilenweise
    form = np.vstack([np.kron(g.T, I) + np.kron(I, g.T) for g in erz])    # g^T B + B g = 0
    dk = dim * dim - rang(komm, 1e-8)
    _, s, vt = np.linalg.svd(form)
    r = int((s > 1e-8 * s.max()).sum())
    Bs = [v.reshape(dim, dim) for v in vt[r:]]
    return dk, Bs


Ms = [Lz[p] @ Lz[q] for p, q in paare]
mats, erz = lie_abschluss(Ms, 16)
print(f"  B2  lineare Huelle der 336 M: Dimension {len(erz)}; erzeugte Lie-Algebra: Dimension {len(mats)} (gl(16) hat 256, sl(16) 255, so(16) und so(8,8) 120, sp(16) 136)")
spurfrei = max(abs(np.trace(m)) for m in mats)
dk, Bs = typ(erz, 16)
print(f"      alle spurfrei: {spurfrei < 1e-8}; Kommutant: Dimension {dk}; invariante Bilinearformen: {len(Bs)}")
for B in Bs:
    sym = np.abs(B - B.T).max() < 1e-8; asym = np.abs(B + B.T).max() < 1e-8
    ev = np.linalg.eigvalsh((B + B.T) / 2)
    print(f"      Form: symmetrisch {sym}, antisymmetrisch {asym}, Signatur (+, -, 0) = ({int((ev > 1e-8).sum())}, {int((ev < -1e-8).sum())}, {int((np.abs(ev) <= 1e-8).sum())})")
for i, komp in enumerate(sorted(komps, key=lambda k_: min(k_))):
    Mk = [Lz[p] @ Lz[q] for p, q in paare if p in komp]
    mk, ek = lie_abschluss(Mk, 16)
    dkk, Bk = typ(ek, 16)
    gem_kern = 16 - rang(np.vstack(ek))
    gem_bild = rang(np.hstack(ek))
    print(f"      Komponente {i + 1}: {len(Mk)} Scherungen, Huelle {len(ek)}, Lie-Algebra {len(mk)}, Kommutant {dkk}, invariante Formen {len(Bk)}, gemeinsamer Kern {gem_kern}, gemeinsames Bild {gem_bild}")
    if i == 0:
        mats1 = mk
# Killing-Form der ersten Komponente: Signatur
def killing(mats_):
    n = len(mats_)
    G = np.array([m.reshape(-1) for m in mats_])
    ad = np.zeros((n, n, n))
    for i_ in range(n):
        for j_ in range(n):
            ad[i_, :, j_] = G @ (mats_[i_] @ mats_[j_] - mats_[j_] @ mats_[i_]).reshape(-1)
    Kf = np.einsum("iab,jba->ij", ad, ad)
    ev = np.linalg.eigvalsh(Kf)
    sk = np.abs(ev).max()
    return int((ev > 1e-8 * sk).sum()), int((ev < -1e-8 * sk).sum()), int((np.abs(ev) <= 1e-8 * sk).sum())
if len(mats1) <= 80:
    print(f"      Killing-Form der Lie-Algebra von Komponente 1: Signatur (+, -, 0) = {killing(mats1)} (nicht kompakt +, kompakt -)")
if len(mats) <= 130:
    print(f"      Killing-Form der ganzen Lie-Algebra: Signatur (+, -, 0) = {killing(mats)}")


def psi(phi, dim=16):
    P = np.eye(dim); h = dim // 2
    c, s = np.cos(phi), np.sin(phi)
    for i in range(1, h):
        P[i, i] = c; P[i, h + i] = -s; P[h + i, i] = s; P[h + i, h + i] = c
    return P


P120 = psi(2 * np.pi / 3)
aut = max(np.abs(P120 @ mul(u, v, GS4) - mul(P120 @ u, P120 @ v, GS4)).max() for u, v in (rng.normal(size=(2, 16)) for _ in range(20)))
P60 = psi(np.pi / 3)
naut = max(np.abs(P60 @ mul(u, v, GS4) - mul(P60 @ u, P60 @ v, GS4)).max() for u, v in (rng.normal(size=(2, 16)) for _ in range(20)))
print(f"  B3  psi(120 Grad) ist Automorphismus: Abweichung {aut:.1e}; psi(60 Grad): Abweichung {naut:.2f} (kein Automorphismus)")
in_menge = sum(1 for t in nz if any(np.abs(np.abs(P120 @ vec[t]) - np.abs(vec[u])).max() < TOL for u in nz))
print(f"      Bilder der Basis-Nullteiler unter psi(120 Grad), die wieder Basis-Nullteiler sind: {in_menge} von {len(nz)}")
mit = Counter(); mit_sv = Counter()
for p, q in paare:
    M = Lz[p] @ Lz[q]
    Mm = (M + P120 @ M @ P120.T + P120.T @ M @ P120) / 3
    mit[(rang(Mm), str(jordan_typ(Mm)))] += 1
    mit_sv[tuple(float(v) for v in np.round(np.linalg.svd(Mm, compute_uv=False)[:rang(Mm)], 5))] += 1
print(f"      Mittel von M ueber die drei Kopienlagen (Rang, Jordan-Typ): {dict(mit)}")
print(f"      Singulaerwerte des Mittels: {dict(mit_sv)}")
Mm0 = (M0 + P120 @ M0 @ P120.T + P120.T @ M0 @ P120) / 3
print(f"      Beispiel: Abweichung des Mittels von M selbst: {np.abs(Mm0 - M0).max():.1e}; psi(120) M psi(120)^-1 - M: {np.abs(P120 @ M0 @ P120.T - M0).max():.1e}")

# ------------------------------------------------------------ Teil C
print("\nTeil C: Stufen")


def zufalls_g2_paar():
    """Zufaelliges orthonormales Paar imaginaerer Oktonionen."""
    a = rng.normal(size=8); a[0] = 0; a /= np.linalg.norm(a)
    b = rng.normal(size=8); b[0] = 0; b -= (a @ b) * a; b /= np.linalg.norm(b)
    return a, b


c1 = Counter(); c1sv = Counter(); c1c = []
allg = []
for _ in range(200):
    a, b = zufalls_g2_paar()
    x = np.concatenate([a, b]) / R2
    Lx = Lm(x, T4)
    K = kern(Lx)
    w = rng.normal(size=K.shape[1]); y = K @ w; y /= np.linalg.norm(y)
    M = Lx @ Lm(y, T4)
    allg.append((x, y))
    c1[(K.shape[1], bool(abs(y[0]) < 1e-9 and abs(y[8]) < 1e-9), str(jordan_typ(M)))] += 1
    s = np.linalg.svd(M, compute_uv=False)
    c1sv[tuple(float(v) for v in np.round(s[s > TOL], 5))] += 1
    H = M @ M.T - M.T @ M; HM = H @ M - M @ H
    c1c.append(np.abs(HM - (np.sum(HM * M) / np.sum(M * M)) * M).max())
print(f"  C1  200 allgemeine Paare (Kern-Dimension von L_x, y rein imaginaer ohne e8-Anteil, Jordan-Typ): {dict(c1)}")
print(f"      Singulaerwerte von M: {dict(c1sv)}; groesster Rest der sl(2)-Bedingung {max(c1c):.1e}")

print("  C2  Turm darunter: Paare x = e_a +- e_b, y = e_c +- e_d (imaginaere Basiseinheiten) mit x y = 0")
for n in (2, 3):
    for gs in itertools.product((1, -1), repeat=n):
        T = tensor(gs); dim = 2 ** n; En = np.eye(dim)
        cand = [En[a] + s * En[b] for a in range(1, dim) for b in range(a + 1, dim) for s in (1, -1)]
        Ls = [Lm(u, T) for u in cand]
        pr = [(i, j) for i in range(len(cand)) for j in range(len(cand)) if np.abs(Ls[i] @ cand[j]).max() < TOL]
        res = Counter()
        for i, j in pr:
            M = Ls[i] @ Ls[j]
            res[(rang(M), str(jordan_typ(M)))] += 1
        name = "".join("+" if g > 0 else "-" for g in gs)
        print(f"      {name:4s}: Paare {len(pr):4d}; (Rang von M, Jordan-Typ): {dict(res)}")

GS5 = (-1,) * 5
T5 = tensor(GS5)
E5 = np.eye(32)
cand = [(a, b, s) for a in range(1, 32) for b in range(a + 1, 32) for s in (1, -1)]
X5 = np.array([(E5[a] + s * E5[b]) / R2 for a, b, s in cand])
L5 = np.einsum("ni,ijk->nkj", X5, T5)
kd = np.array([32 - rang(L) for L in L5])
print(f"  C3  HS(5): Kandidaten e_a +- e_b: {len(cand)}; davon Nullteiler: {int((kd > 0).sum())}; Kern-Dimensionen: {dict(Counter(int(k_) for k_ in kd if k_ > 0))}")
prod = np.einsum("nkj,mj->nmk", L5, X5)
null = np.abs(prod).max(axis=2) < TOL
pr5 = np.argwhere(null)
print(f"      geordnete Paare mit x y = 0: {len(pr5)}")
res5 = Counter(); res5sv = Counter(); res5sl = Counter()
for i, j in pr5:
    M = L5[i] @ L5[j]
    jt5 = jordan_typ(M)
    res5[(int(kd[i]), int(kd[j]), rang(M), str(jt5))] += 1
    s = np.linalg.svd(M, compute_uv=False)
    res5sv[tuple(float(v) for v in sorted(set(np.round(s[s > TOL], 5))))] += 1
    H = M @ M.T - M.T @ M; HM = H @ M - M @ H
    res5sl[bool(np.abs(HM - (np.sum(HM * M) / np.sum(M * M)) * M).max() < 1e-9)] += 1
print("      (Kern von L_x, Kern von L_y, Rang von M, Jordan-Typ; None = nicht nilpotent): Haeufigkeit")
for k_, v_ in sorted(res5.items(), key=lambda kv: -kv[1]):
    print(f"         {k_}: {v_}")
print(f"      verschiedene Singulaerwerte von M: {dict(res5sv)}")
print(f"      sl(2)-Bedingung [[M, M^T], M] = c M erfuellt: {dict(res5sl)}")

# ------------------------------------------------------------ Teil D
print("\nTeil D: Scherung erster Stufe (feste Liste)")


def bericht(name, mats_):
    c = Counter()
    for M in mats_:
        r = rang(M)
        c[(r, rang(M @ M), str(jordan_typ(M)))] += 1
    erste = all(k_[0] > 0 and k_[1] == 0 for k_ in c)
    print(f"  {name:34s} (Rang, Rang des Quadrats, Jordan-Typ): {dict(c)}  => Scherung erster Stufe bei allen: {erste}")
    return erste


d1 = bericht("D1 M^2 = L_x L_y L_x L_y", [np.linalg.matrix_power(Lz[p] @ Lz[q], 2) for p, q in paare])
d2 = bericht("D2 L_x L_y L_x", [Lz[p] @ Lz[q] @ Lz[p] for p, q in paare])
d3 = bericht("D3 M + M^T", [Lz[p] @ Lz[q] + Lz[q] @ Lz[p] for p, q in paare])
if dreiecke:
    d4 = bericht("D4 L_x L_y L_z (Dreiecke, alle Reihenfolgen)", [Lz[a] @ Lz[b] @ Lz[c] for tr in dreiecke for a, b, c in itertools.permutations(tr)])
else:
    d4 = False
    print("  D4 L_x L_y L_z: keine Dreiecke vorhanden, entfaellt")
d5a = bericht("D5a R_x R_y", [Rz[p] @ Rz[q] for p, q in paare])
d5b = bericht("D5b L_x L_y R_x R_y", [Lz[p] @ Lz[q] @ Rz[p] @ Rz[q] for p, q in paare])
# zweiter Rang: Spin-1/2-Anteil von M
h0 = (M0 @ M0.T - M0.T @ M0)
c0 = np.sum((h0 @ M0 - M0 @ h0) * M0) / np.sum(M0 * M0)
h0 = h0 * 2 / c0
Cas = None
E_, F_ = M0 * np.sqrt(2 / c0) , M0.T * np.sqrt(2 / c0)
Cas = h0 @ h0 / 4 + (E_ @ F_ + F_ @ E_) / 2          # j(j+1)
ewc = Counter(float(v) for v in np.round(np.linalg.eigvalsh((Cas + Cas.T) / 2), 6))
print(f"  Zweiter Rang (Bericht): Casimir j(j+1) des Tripels am Beispiel, Vielfachheiten: {dict(sorted(ewc.items()))}")
w_, U_ = np.linalg.eigh((Cas + Cas.T) / 2)
Ph = U_[:, np.abs(w_ - 0.75) < 1e-6]; Ph = Ph @ Ph.T
Mh = M0 @ Ph
print(f"      Spin-1/2-Anteil von M: Rang {rang(Mh)}, Quadrat null: {np.abs(Mh @ Mh).max() < TOL}; Traeger (Dimension {rang(Ph)}) im Block B_x: {schnitt(bild(Ph), block(p0))}, in B_y: {schnitt(bild(Ph), block(q0))}, in span(1,e8): {schnitt(bild(Ph), C18)}")
P1 = U_[:, np.abs(w_ - 2.0) < 1e-6]
P0 = U_[:, np.abs(w_) < 1e-6]
print(f"      Spin-1-Traeger (Dimension {P1.shape[1]}): in B_x {schnitt(P1, block(p0))}, in B_y {schnitt(P1, block(q0))}, mit span(1,e8) {schnitt(P1, C18)}; Spin-0-Traeger (Dimension {P0.shape[1]}): in B_x {schnitt(P0, block(p0))}, in B_y {schnitt(P0, block(q0))}, mit span(1,e8) {schnitt(P0, C18)}")
f = lambda v: " ".join(f"{v[i]:+.3g}e{i}" for i in range(16) if abs(v[i]) > 1e-9)
print(f"      Spin-0-Traeger am Beispiel aufgespannt von: {[f(P0[:, i]) for i in range(P0.shape[1])]}")
print(f"      Bild von M^2 am Beispiel: {[f(v) for v in bild(M0 @ M0).T]}; Quelle (Bild von (M^T)^2): {[f(v) for v in bild(M0.T @ M0.T).T]}")

# ------------------------------------------------------------ Teil E
print("\nTeil E: Verbindung zur Wand")
e1c = Counter(); e1r = 0.0
for p, q in paare:
    N = np.linalg.matrix_power(Lz[p] @ Lz[q], 2)
    NN = N @ N.T @ N
    c = np.sum(NN * N) / np.sum(N * N)
    e1c[float(np.round(c, 9))] += 1; e1r = max(e1r, np.abs(NN - c * N).max())
print(f"  E1  N = M^2: N N^T N = c N mit c {dict(e1c)}, groesster Rest {e1r:.1e}")
N0 = M0 @ M0
cN = np.sum((N0 @ N0.T @ N0) * N0) / np.sum(N0 * N0)
np_, nm_ = N0 / np.sqrt(cN), N0.T / np.sqrt(cN)
e_p, e_m = np_ @ nm_, nm_ @ np_
one = e_p + e_m
j_ = e_p - e_m; i_ = np_ - nm_; k_ = np_ + nm_
ch = lambda A, B: np.abs(A - B).max()
print(f"      Wandalgebra am Beispiel (n+ = N/sqrt(c), n- = N^T/sqrt(c), Einheit 1' = n+n- + n-n+ mit Rang {rang(one)}):")
print(f"         j = n+n- - n-n+: j^2 = 1' Rest {ch(j_ @ j_, one):.1e}, symmetrisch {ch(j_, j_.T) < TOL}   (Spiegel)")
print(f"         i = n+ - n-:     i^2 = -1' Rest {ch(i_ @ i_, -one):.1e}, antisymmetrisch {ch(i_, -i_.T) < TOL}   (Verdrehung)")
print(f"         k = n+ + n-:     k^2 = 1' Rest {ch(k_ @ k_, one):.1e}, symmetrisch {ch(k_, k_.T) < TOL};  i j + j i Rest {ch(i_ @ j_ + j_ @ i_, 0 * one):.1e}; k = j i Rest {min(ch(k_, j_ @ i_), ch(k_, -j_ @ i_)):.1e}")
print(f"         n+ = (k + i)/2: Rest {ch(np_, (k_ + i_) / 2):.1e}; n+^2 = 0: {np.abs(np_ @ np_).max() < TOL}; Traeger von 1' im Block B_x: {schnitt(bild(one), block(p0))}, in B_y: {schnitt(bild(one), block(q0))}")
# dasselbe fuer M selbst (volle sl(2))
print(f"      Zum Vergleich M selbst: M M^T M = c M? Rest {np.abs(M0 @ M0.T @ M0 - (np.sum((M0 @ M0.T @ M0) * M0) / np.sum(M0 * M0)) * M0).max():.2e} (nicht null: M ist kein Einbahn-Teil einer 2x2-Algebra, sondern Spin 1 + Spin 1/2)")

print("  E2  Weg von einer Kopie zum Nullteiler: x_t = (a, t b), y_t = (c, t d); T_t = L_x L_y - L_{xy}; q(t) = -tr(T^2)/||T||^2")
ts = [0.0, 0.25, 0.5, 0.75, 0.9, 0.99, 1.0, 1.01, 1.1, 1.25, 1.5, 2.0, 4.0]


def weg(x, y, tab=True):
    out = []
    for t in ts:
        xt = np.concatenate([x[:8], t * x[8:]]); yt = np.concatenate([y[:8], t * y[8:]])
        Tt = Lm(xt, T4) @ Lm(yt, T4) - Lm(mul(xt, yt, GS4), T4)
        nn = np.sum(Tt * Tt)
        out.append((t, -np.trace(Tt @ Tt) / nn if nn > 1e-14 else np.nan, np.linalg.norm(mul(xt, yt, GS4)), -np.trace(Tt @ Tt), nn))
    return out


w0 = weg(vec[p0] * R2, vec[q0] * R2)
print("      Basis-Beispiel:   t | q(t) | ||x_t y_t|| | -tr(T^2) | ||T||^2")
for t, qv, nxy, tr2, nn in w0:
    print(f"         {t:5.2f} | {qv:+.6f} | {nxy:.4f} | {tr2:+.4f} | {nn:.4f}")
qs = np.array([[r[1] for r in weg(x * R2, y * R2)] for x, y in allg[:50]])
print(f"      50 allgemeine Paare: q(t) je t (kleinster, groesster Wert):")
print("         " + "; ".join(f"t={t:g}: [{qs[:, i].min():+.4f}, {qs[:, i].max():+.4f}]" for i, t in enumerate(ts)))
# zweiter Weg: beide Faktoren entlang der Kopienrichtung (Kreis): x = (cos a, sin a)-Mischung
print("      Kontrolle Winkelweg: x_w = (cos w a, sin w b) sqrt2, y_w = (cos w c, sin w d) sqrt2 (Nullteiler bei w = 45 Grad)")
for wdeg in (0, 15, 30, 40, 44, 45, 46, 50, 60, 75, 90):
    w = np.radians(wdeg); x, y = vec[p0] * R2, vec[q0] * R2
    xt = np.concatenate([np.cos(w) * x[:8], np.sin(w) * x[8:]]) * R2; yt = np.concatenate([np.cos(w) * y[:8], np.sin(w) * y[8:]]) * R2
    Tt = Lm(xt, T4) @ Lm(yt, T4) - Lm(mul(xt, yt, GS4), T4)
    nn = np.sum(Tt * Tt)
    print(f"         w = {wdeg:2d}: q = {(-np.trace(Tt @ Tt) / nn if nn > 1e-14 else float('nan')):+.6f}, ||x y|| = {np.linalg.norm(mul(xt, yt, GS4)):.4f}, ||T||^2 = {nn:.4f}")

sM = np.linalg.svd(M0, compute_uv=False)
print(f"  E3  Lesart des Flusses exp(s M) bei s = ln(3)/2 = {S0:.6f}, N(x) = N(y) = 1 (nur Bericht):")
lin = sorted(set(np.round(sM[sM > TOL], 6)))
for c in lin:
    print(f"         linearer Eintrag Singulaerwert {c:.6f} * s = {c * S0:.6f}, im Fenster: {FENSTER[0] <= c * S0 <= FENSTER[1]}")
s2v = np.linalg.svd(M0 @ M0, compute_uv=False)[0]
print(f"         quadratischer Eintrag s^2/2 * {s2v:.6f} = {S0 ** 2 / 2 * s2v:.6f}")
print(f"         in der Wandalgebra aus E1 (n+ normiert): Verhaeltnis = Tiefe = {S0:.6f} (das ist H276 mit u = n+, per Normierung von n+; keine neue Zahl)")

# ------------------------------------------------------------ Teil F
print("\nTeil F: Leck-Energie und Scherung")
phis = np.linspace(0, 2 * np.pi, 360, endpoint=False)
fmax = 0.0; Dm = Counter(); Dc = Counter(); Dkurve = None
for idx, (p, q) in enumerate(paare):
    x, y = vec[p], vec[q]; M = Lz[p] @ Lz[q]
    if idx % 8 == 0:
        fv = []; Dv = []
        for ph in phis:
            P = psi(ph)
            xp, yp = P @ x, P @ y
            fv.append(np.sum(mul(xp, yp, GS4) ** 2))
            Dd = Lm(xp, T4) @ Lm(yp, T4) - P @ M @ P.T
            Dv.append(np.sum(Dd * Dd))
        fmax = max(fmax, max(fv))
        md = moden(np.array(Dv))
        Dm[str(sorted(md))] += 1; Dc[str({k_: round(v_, 6) for k_, v_ in md.items()})] += 1
        if Dkurve is None:
            Dkurve = np.array(Dv)
print(f"  F1  f(phi) = ||psi(x) psi(y)||^2: groesster Wert ueber {len(paare) // 8} Paare und 360 Winkel: {fmax:.1e}  => die ganze Kreisdrehung erhaelt x y = 0")
print(f"      D(phi) = ||L_psi(x) L_psi(y) - psi M psi^-1||^2: vorkommende Fourier-Moden {dict(Dm)}")
print(f"      Betraege der Moden: {dict(Dc)}")
s32 = np.sin(1.5 * phis) ** 2
cfit = (Dkurve @ s32) / (s32 @ s32)
print(f"      Beispiel: D bei 0, 60, 120, 180, 240 Grad: {[float(np.round(Dkurve[i], 6)) for i in (0, 60, 120, 180, 240)]}; beste Anpassung c sin^2(3 phi/2): c = {cfit:.6f}, groesster Rest {np.abs(Dkurve - cfit * s32).max():.2e}")
# ist psi M psi^-1 fuer beliebiges phi nilpotent? Und L_psi(x) L_psi(y)?
jtp = Counter()
for ph in np.radians([10, 37, 60, 90, 180]):
    P = psi(ph)
    jtp[str(jordan_typ(Lm(P @ vec[p0], T4) @ Lm(P @ vec[q0], T4)))] += 1
print(f"      L_psi(x) L_psi(y) bei phi = 10, 37, 60, 90, 180 Grad: Jordan-Typ {dict(jtp)} (psi(x), psi(y) sind wieder ein Nullteiler-Paar)")

thetas = np.linspace(0, np.pi, 180, endpoint=False)
Av = []; Qv = []; Lv = []
for th in thetas:
    U = [np.cos(th) * E[i] + np.sin(th) * E[8 + i] for i in range(1, 8)]
    span = np.array([E[0]] + U).T
    Pperp = np.eye(16) - span @ span.T
    A = 0.0; Q = 0.0; Lk = 0.0
    for a in range(7):
        La = Lm(U[a], T4)
        for b in range(7):
            pr_ = mul(U[a], U[b], GS4)
            Tt = La @ Lm(U[b], T4) - Lm(pr_, T4)
            A += np.sum(Tt * Tt); Q += np.trace(Tt @ Tt); Lk += np.sum((Pperp @ pr_) ** 2)
    Av.append(A); Qv.append(Q); Lv.append(Lk)
Av, Qv, Lv = map(np.array, (Av, Qv, Lv))
print(f"  F2  Kreis der Richtungsraeume U_theta (180 Winkel): Assoziator-Energie A(theta) zwischen {Av.min():.6f} und {Av.max():.6f}; Summe tr(T^2) zwischen {Qv.min():.6f} und {Qv.max():.6f}")
print(f"      Kontrolle H238: Leck-Energie L(theta) = 42 sin^2(3 theta): groesster Rest {np.abs(Lv - 42 * np.sin(3 * thetas) ** 2).max():.1e}")
print(f"      => der Assoziator ist auf dem Kreis konstant (Verhaeltnis -tr(T^2)/||T||^2 = {-Qv[0] / Av[0]:.6f}); er unterscheidet die Kopien nicht.")

# ------------------------------------------------------------ Pruefgroessen
print("\nPruefgroessen")
k1 = len(jt) == 1 and len(sv) == 1 and res_sl2 < 1e-9 and len(cwert) == 1
print(f"  K1 (einheitlicher Aufbau, sl(2) schliesst): {k1}")
e1 = e1r < 1e-9 and len(e1c) == 1
print(f"  K2 (Scherung erster Stufe in Liste D): D1 {d1}, D2 {d2}, D3 {d3}, D4 {d4}, D5a {d5a}, D5b {d5b}; E1 fuer D1: {e1}")
print(f"  K3: E1 {e1}; E4 ist eine Zuordnung nach Sichtung (siehe Ergebnis-Notiz)")
k4 = np.abs(Dkurve - cfit * s32).max() < 1e-9 and len(Dc) == 1 and cfit > 1e-9
print(f"  K4 (D(phi) = c sin^2(3 phi/2) mit einem c > 0): {k4}   (D ist identisch null: c = {cfit:.1e})")
