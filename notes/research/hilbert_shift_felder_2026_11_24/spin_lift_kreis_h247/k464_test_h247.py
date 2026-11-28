"""k464 (Test H247): Spin-Lift der Kreisdrehung der Richtungsraeume U_theta in den Sedenionen.
Vorab: Vorab_H247_Spin_Lift_Kreis.md (Commit 9e58ab2). Produkt wie k253/k453: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)).
Aufruf aus diesem Ordner: python3 k464_test_h247.py > k464_out.txt
"""
import numpy as np
from scipy.linalg import expm, null_space

rng = np.random.default_rng(464)
N = 16
X = 0.0395773          # gemeinsamer Versatz phi (Messzahl, H221)


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N)
I = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]   # L_{e_i}
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]   # R_{e_i}


def Lth(t, i):
    return np.cos(t) * LB[i] + np.sin(t) * LB[8 + i]


def u(t, p7):
    """u_t(p) fuer p in Im O (7 Komponenten)"""
    v = np.zeros(N); v[1:8] = np.cos(t) * p7; v[9:16] = np.sin(t) * p7; return v


def intertwiner(g0, g1):
    """alle S mit g1[a] S = S g0[a]"""
    M = np.vstack([np.kron(I, g1[a]) - np.kron(g0[a].T, I) for a in range(len(g0))])
    return null_space(M, rcond=1e-9)


def solve_generator(g, dg):
    """G mit [G, g_a] = dg_a (kleinste Quadrate); Rueckgabe spurfreies G und Rest"""
    M = np.vstack([np.kron(a.T, I) - np.kron(I, a) for a in g])
    b = np.concatenate([d.flatten(order="F") for d in dg])
    x = np.linalg.lstsq(M, b, rcond=None)[0]
    G = x.reshape(N, N, order="F"); G = G - np.trace(G) / N * I
    return G, np.abs(M @ x - b).max()


def aut_defect(S):
    return max(np.abs(S @ mul(E[i], E[j]) - mul(S @ E[i], S @ E[j])).max() for i in range(N) for j in range(N))


print("=" * 110)
print("H247 (k464)  Spin-Lift der Kreisdrehung: traegt das Feld den halben Winkel?")
print("=" * 110)

# ------------------------------------------------------------------ nicht blind
print("\nN1 (nicht blind): L(e8) u_t(p) = u_(t-pi/2)(p), R(e8) u_t(p) = u_(t+pi/2)(p)")
p = rng.normal(size=7); t = 0.37
print(f"  Rest L: {np.abs(LB[8] @ u(t, p) - u(t - np.pi / 2, p)).max():.1e}, Rest R: {np.abs(RB[8] @ u(t, p) - u(t + np.pi / 2, p)).max():.1e}")

# ------------------------------------------------------------------ Teil A
print("\nTeil A (blind): Spin-Lift S(theta) mit S gamma_a(0) S^T = gamma_a(theta), a = 1..7, und gamma_8 = L(e8) fest")
g0 = [Lth(0, i) for i in range(1, 8)] + [LB[8]]
print("  A1: Dimension des Intertwiner-Raums (1 = eindeutig bis auf Faktor)")
for deg in (10, 60, 90, 120, 180, 360):
    tt = np.deg2rad(deg)
    for s8 in (+1, -1):
        g1 = [Lth(tt, i) for i in range(1, 8)] + [s8 * LB[8]]
        ns = intertwiner(g0, g1)
        S = ns[:, 0].reshape(N, N, order="F"); S = S / np.sqrt((S * S).sum() / N)
        print(f"     theta = {deg:3d} Grad, gamma_8 -> {s8:+d} gamma_8: dim = {ns.shape[1]}, orthogonal: {np.abs(S @ S.T - I).max():.1e}, det = {np.linalg.det(S):+.3f}")

dg0 = [LB[8 + i] for i in range(1, 8)] + [np.zeros((N, N))]
G, res = solve_generator(g0, dg0)
print(f"  Erzeuger G bei theta = 0 aus [G, gamma_a] = gamma_a': Rest {res:.1e}, antisymmetrisch: {np.abs(G + G.T).max():.1e}")
A_ = np.stack([LB[8].flatten(), RB[8].flatten()], 1)
c = np.linalg.lstsq(A_, G.flatten(), rcond=None)[0]
print(f"  G = a L(e8) + b R(e8): a = {c[0]:+.6f}, b = {c[1]:+.6f}, Rest {np.abs(A_ @ c - G.flatten()).max():.1e}")
print("  Einparametergruppe: S(theta) = exp(theta G). Verflechtung max_a |S gamma_a(0) S^T - gamma_a(theta)|:")
for deg in (17, 60, 120, 240, 360, 720):
    tt = np.deg2rad(deg); S = expm(tt * G)
    chk = max(np.abs(S @ g0[i - 1] @ S.T - Lth(tt, i)).max() for i in range(1, 8))
    chk8 = np.abs(S @ LB[8] @ S.T - LB[8]).max()
    print(f"     theta = {deg:3d}: {chk:.1e} (gamma_8: {chk8:.1e})")
S2pi = expm(2 * np.pi * G)
print(f"  A2: Holonomie S(2 pi): |S - 1| = {np.abs(S2pi - I).max():.1e}, |S + 1| = {np.abs(S2pi + I).max():.1e}  ->  S(2 pi) = {'-1' if np.abs(S2pi + I).max() < 1e-9 else '+1' if np.abs(S2pi - I).max() < 1e-9 else '?'}")
ev = np.sort(np.linalg.eigvals(G).imag)
print("  A3: Ladungen (Eigenwerte von G/i):", np.round(ev, 6))
ker = np.zeros((N, 2)); ker[0, 0] = 1; ker[8, 1] = 1
Gk = ker.T @ G @ ker
print(f"      auf dem Kern span{{1, e8}}: G = {Gk[0,1]:+.4f} * (Drehung), auf jeder Ebene (e_i, e_(8+i)): " + ", ".join(f"{G[i, 8 + i]:+.2f}" for i in range(1, 8)))
print("  A4: Automorphismus-Defekt von S(theta) und -S(theta) (0 = Algebra-Automorphismus von S)")
for deg in (60, 120, 180, 240, 360, 480, 720):
    S = expm(np.deg2rad(deg) * G)
    print(f"     theta = {deg:3d}: S: {aut_defect(S):.2e}, -S: {aut_defect(-S):.2e}")
S120 = expm(2 * np.pi / 3 * G)
orders = [k for k in range(1, 13) if np.abs(np.linalg.matrix_power(S120, k) - I).max() < 1e-9]
print(f"     Ordnung von S(2 pi/3): {orders[0] if orders else '>12'};  S(2pi/3)^3 = -1: {np.abs(np.linalg.matrix_power(S120, 3) + I).max():.1e}")
S60 = expm(np.pi / 3 * G)
print(f"     S(pi/3) auf dem Kern: 1 -> {np.round(S60[[0, 8], 0], 6)}, e8 -> {np.round(S60[[0, 8], 8], 6)} (Vierteldrehung im Kern)")
for nm, M in (("L(e8)", LB[8]), ("R(e8)", RB[8])):
    print(f"     [G, {nm}] = {np.abs(G @ M - M @ G).max():.1e}")

# ------------------------------------------------------------------ Teil B
print("\nTeil B (blind): gemischte Relation K_ij = L_b(e_i) L_a(e_j) + L_b(e_j) L_a(e_i), a = 0.7, b = 0.2")
a_, b_ = 0.7, 0.2
K = lambda i, j: Lth(b_, i) @ Lth(a_, j) + Lth(b_, j) @ Lth(a_, i)
Es = [(K(i, i) / (-2) - np.cos(a_ - b_) * I) / np.sin(a_ - b_) for i in range(1, 8)]
print(f"  Diagonale: K_ii = -2[cos(a-b) + sin(a-b) E_i] mit E_i^2 = -1: {max(np.abs(e @ e + I).max() for e in Es):.1e}")
print(f"  E_i fuer alle i gleich? max |E_1 - E_i| = {max(np.abs(Es[0] - e).max() for e in Es):.3f}")
print(f"  E_i = -L(e_i) L(e_(8+i)): {max(np.abs(Es[i - 1] + LB[i] @ LB[8 + i]).max() for i in range(1, 8)):.1e}")
print(f"  Nebendiagonale max |K_ij|, i != j: {max(np.abs(K(i, j)).max() for i in range(1, 8) for j in range(1, 8) if i != j):.4f} (0 waere 'komplexe Zahl')")
print(f"  Summe E_i im Vergleich: |sum E_i - (-6 L8 ... )|: sum E_i = a L8 + b R8 mit ", end="")
Ssum = sum(Es); c2 = np.linalg.lstsq(A_, Ssum.flatten(), rcond=None)[0]
print(f"a = {c2[0]:+.4f}, b = {c2[1]:+.4f}, Rest {np.abs(A_ @ c2 - Ssum.flatten()).max():.1e}")
print(f"  alle E_i auf dem Kern gleich: 1 -> " + ", ".join(f"{(e @ E[0])[8]:+.0f}e8" for e in Es))
pq = rng.normal(size=(2, 7)); x0 = mul(u(b_, pq[0]), u(a_, pq[1]))
print(f"  Elementebene (H241): Skalarteil von u_b(p) u_a(q) = -(p.q)[cos(a-b) + sin(a-b) e8]: Rest "
      f"{abs(x0[0] + pq[0] @ pq[1] * np.cos(a_ - b_)) + abs(x0[8] + pq[0] @ pq[1] * np.sin(a_ - b_)):.1e}")

# ------------------------------------------------------------------ Teil C
print("\nTeil C (blind): Auslese der drei Kopien fuer das mitgedrehte Feld F(theta) = S(theta) F0")
th_k = [0.0, 2 * np.pi / 3, 4 * np.pi / 3]
pdir = np.zeros(7); pdir[0] = 1.0


def readout(F):
    """(Skalarteil, e8-Teil, Ueberlapp mit u_thk(p) fuer k = 1,2,3)"""
    return F[0], F[8], [F @ u(tk, pdir) for tk in th_k]


print("  C-Wortlaut: F0 = 1 (Kern). F(theta) = (Skalar, e8, Kopien-Ueberlappe)")
for deg in (0, 30, 60, 90, 180):
    s, e8, ov = readout(expm(np.deg2rad(deg) * G) @ E[0])
    print(f"     theta = {deg:3d}: Skalar {s:+.6f} (cos(3 theta/2) = {np.cos(1.5 * np.deg2rad(deg)):+.6f}), e8 {e8:+.6f}, Kopien {np.round(ov, 6)}")
print("  => Der Kern bleibt im Kern (Ladung 3/2); aus F0 im Kern entsteht keine k-abhaengige Auslese. Kriterium C nach Wortlaut: nicht erfuellt.")
print("  Abweichung von der Vorab-Notiz (nachtraeglich): F0 = 1 + u_0(p), Einheitsfeld der Kopie 1")
F0 = E[0] + u(0, pdir)
mx = 0
for tt in np.linspace(0, 4 * np.pi, 97):
    s, e8, ov = readout(expm(tt * G) @ F0)
    sg = [abs(ov[k] - np.cos(-tt / 2 - th_k[k])) for k in range(3)] + [abs(s - np.cos(1.5 * tt)), abs(e8 - np.sin(-1.5 * tt))]
    sg2 = [abs(ov[k] - np.cos(tt / 2 - th_k[k])) for k in range(3)] + [abs(s - np.cos(1.5 * tt)), abs(e8 - np.sin(1.5 * tt))]
    mx = max(mx, min(max(sg), max(sg2)))
print(f"     Skalar = cos(3 theta/2), e8-Teil = -+sin(3 theta/2), Kopien-Ueberlapp k = cos(theta/2 +- theta_k): Rest {mx:.1e}")
print("     => mit delta = theta/2: Auslese a_k = cos(3 delta) + cos(delta + 2 pi k/3)  (Halbwinkel fuer den Richtungsteil, dreifache Ladung fuer den Kern)")


def roots_rigid(d):
    return np.array([np.cos(3 * d) + np.cos(d + 2 * np.pi * k / 3) for k in range(3)])


def koide(r):
    return (r ** 2).sum() / r.sum() ** 2


print("     starre Familie a_k(delta), Koide K = sum a^2/(sum a)^2 = 1/3 + 1/(6 cos^2 3 delta):")
for nm, d in (("delta = pi/12 (Im-Baum)", np.pi / 12), ("delta = pi/12 - x", np.pi / 12 - X), ("delta = pi/6 (Re-Baum)", np.pi / 6 - 1e-9), ("delta = 0", 0.0)):
    r = roots_rigid(d)
    print(f"       {nm:26s}: a = {np.round(r, 6)}, K = {koide(r):.6f}")
r = roots_rigid(np.pi / 12) * np.sqrt(2)
br = np.array([1 + np.sqrt(2) * np.cos(np.pi / 12 + 2 * np.pi * k / 3) for k in range(3)])
print(f"     bei pi/12: sqrt2 * a_k = Brannen-Wurzeln 1 + sqrt2 cos(pi/12 + 2 pi k/3): Rest {np.abs(r - br).max():.1e}; kleinste Wurzel {np.abs(br).min():.1e}")
print("     Kern bei 45 Grad festgehalten, nur der Richtungsteil gedreht: a_k = 1/sqrt2 + cos(delta + 2 pi k/3) => K = 2/3 fuer jedes delta:")
for d in (np.pi / 12 - X, np.pi / 6 - X, 0.3):
    r = np.array([1 / np.sqrt(2) + np.cos(d + 2 * np.pi * k / 3) for k in range(3)])
    print(f"       delta = {d:.7f}: K = {koide(r):.12f}, Wurzeln*sqrt2 = {np.round(r * np.sqrt(2), 6)}")
Gv = (LB[8] - RB[8]) / 2
print(f"     Erzeuger der reinen Richtungsdrehung: (L8 - R8)/2; auf dem Kern null: {np.abs(Gv @ ker).max():.1e}; Ladungen {np.unique(np.round(np.linalg.eigvals(Gv).imag, 6))}")

# Leck-Energie als Funktion des Kernwinkels
print("  Leck-Energie (H238) in Kern-Sprache: 42 sin^2(3 theta) = 168 a^2 b^2 mit Kern a + b e8 = exp(3 theta/2): Rest ", end="")
tt = np.linspace(0, 2 * np.pi, 100)
print(f"{np.abs(42 * np.sin(3 * tt) ** 2 - 168 * np.cos(1.5 * tt) ** 2 * np.sin(1.5 * tt) ** 2).max():.1e}")
print("  Gueltigkeitsbereiche (H245) in Kern-Sprache, Kernwinkel chi = 3 delta: Im-Sektor delta in [0, pi/12] <=> chi in [0, 45 Grad]; Re-Sektor delta in [0, pi/6] <=> chi in [0, 90 Grad]")
print(f"  N3 (nicht blind): Leck beider Sektoren mit theta = 2 delta, Versatz phi: sin^2(pi/2 - 6 phi) + sin^2(pi - 6 phi) = 1: Rest {max(abs(np.sin(np.pi/2 - 6*f)**2 + np.sin(np.pi - 6*f)**2 - 1) for f in np.linspace(-1, 1, 50)):.1e}")

# ------------------------------------------------------------------ Teil D
print("\nTeil D (blind): parameterfreie ausgezeichnete Winkel gegen delta_Im = pi/12 - x und delta_Re = pi/6 - x (Fenster 1 % von x)")
tg = np.linspace(0, 2 * np.pi, 200001)
comps = {"Kern Re: cos(3t/2)": np.cos(1.5 * tg), "Kern e8: sin(3t/2)": np.sin(1.5 * tg)}
for k in range(3):
    comps[f"Kopie {k + 1}: cos(t/2 - th_k)"] = np.cos(tg / 2 - th_k[k])
    comps[f"starr a_{k + 1}: cos(3t/2) + cos(t/2 - th_k)"] = np.cos(1.5 * tg) + np.cos(tg / 2 - th_k[k])
names = list(comps)
cands = []
for nm in names:
    f = comps[nm]
    z = tg[:-1][np.sign(f[:-1]) != np.sign(f[1:])]; cands += [("Nullstelle " + nm, v) for v in z]
    df = np.gradient(f, tg); z = tg[:-1][np.sign(df[:-1]) != np.sign(df[1:])]; cands += [("Extremum " + nm, v) for v in z]
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        f = comps[names[i]] - comps[names[j]]
        z = tg[:-1][np.sign(f[:-1]) != np.sign(f[1:])]; cands += [(f"Kreuzung {names[i]} | {names[j]}", v) for v in z]
targets = {"delta_Im": np.pi / 12 - X, "delta_Re": np.pi / 6 - X}
win = 0.01 * X
hits = []
angles = []
for nm, v in cands:
    for lab, dl in (("delta = theta/2", v / 2), ("delta = theta", v)):
        angles.append(dl)
        for tn, tv in targets.items():
            dd = abs(((dl - tv) + np.pi / 3) % (2 * np.pi / 3) - np.pi / 3)
            if dd < win:
                hits.append((nm, lab, tn, dl))
ncand = len(angles)
expect = ncand * 2 * (2 * win) / (2 * np.pi / 3)
print(f"  Kandidatenwinkel: {ncand}; Zufallserwartung fuer Treffer: {expect:.2f}; Treffer: {len(hits)}")
for h in hits:
    print("    Treffer:", h)
trees = sum(1 for dl in angles if min(abs(((dl - tv) + np.pi / 3) % (2 * np.pi / 3) - np.pi / 3) for tv in (np.pi / 12, np.pi / 6)) < 2e-5)
print(f"  zum Vergleich: Kandidaten genau auf den Baumlagen pi/12 oder pi/6 (mod 2 pi/3): {trees}")

# ------------------------------------------------------------------ Zufallskontrolle
print("\nZufallskontrolle: andere Paarungen e_i -> s_i e_(8+sigma(i)) (vorzeichenbehaftete Permutationen) als Kreis von Richtungsraeumen")
nper = 3000; ncliff = 0; stats = {}
for it in range(nper):
    sig = rng.permutation(7); sg = rng.choice([-1, 1], size=7)
    part = [sg[i] * LB[9 + sig[i]] for i in range(7)]
    t0 = 0.61
    g = [np.cos(t0) * LB[i + 1] + np.sin(t0) * part[i] for i in range(7)] + [LB[8]]
    d = max(np.abs(g[a] @ g[b] + g[b] @ g[a] + 2 * (a == b) * I).max() for a in range(8) for b in range(a, 8))
    if d > 1e-9:
        continue
    ncliff += 1
    Gp, rs = solve_generator([LB[i + 1] for i in range(7)] + [LB[8]], part + [np.zeros((N, N))])
    Sp = expm(2 * np.pi * Gp)
    hol = "-1" if np.abs(Sp + I).max() < 1e-8 else "+1" if np.abs(Sp - I).max() < 1e-8 else "andere"
    key = (hol, tuple(np.round(np.unique(np.abs(np.linalg.eigvals(Gp).imag)), 3)), rs < 1e-9)
    stats[key] = stats.get(key, 0) + 1
print(f"  {nper} zufaellige Paarungen: {ncliff} erfuellen die Clifford-Bedingung fuer theta = 0,61 (mit e8)")
for k, v in sorted(stats.items(), key=lambda kv: -kv[1]):
    print(f"    Holonomie {k[0]}, |Ladungen| {k[1]}, Gruppe exakt: {k[2]}: {v} mal")
print("  Kontrolle 2: zufaellige Einheitsrichtung n in Im S statt e8 als feste achte Richtung, gleiche Rechnung fuer G")
cnt = 0
for it in range(200):
    n = rng.normal(size=15); n /= np.linalg.norm(n); Ln = sum(n[i] * LB[i + 1] for i in range(15))
    g = [Lth(0.61, i) for i in range(1, 8)] + [Ln]
    d = max(np.abs(g[a] @ g[b] + g[b] @ g[a] + 2 * (a == b) * I).max() for a in range(8) for b in range(a, 8))
    cnt += d < 1e-9
print(f"    Clifford-Menge mit zufaelliger achter Richtung: {cnt} von 200 (e8 ist ausgezeichnet)")
print("\nGesamturteil nach Vorab: A2 erfuellt (S(2 pi) = -1), C nach Wortlaut nicht erfuellt => traegt teilweise. D: kein Treffer.")
