"""k495 (Test H278): Unterscheidet G = -1/2 L(X) - R(X) die Seiten der Wand, und erzwingt es B = 0?
Vorab: Vorab_H278_G_Asymmetrie_Einbahn.md (Commits ef9f1f8 und Nachtrag). Aufruf ohne Argumente; Ausgabe nach stdout (k495_out.txt)."""
import itertools
import numpy as np
import mpmath as mp
from scipy.linalg import expm, null_space

mp.mp.dps = 30
rng = np.random.default_rng(278)
LO, HI = mp.mpf("0.549074"), mp.mpf("0.549784")


def conj(x):
    n = len(x)
    if n == 1:
        return x.copy()
    h = n // 2
    return np.concatenate([conj(x[:h]), -x[h:]])


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g, rest = gs[-1], gs[:-1]
    return np.concatenate([mul(a, c, rest) + g * mul(conj(d), b, rest), mul(d, a, rest) + mul(b, conj(c), rest)])


def E(n, k):
    e = np.zeros(n)
    e[k] = 1.0
    return e


def Lmat(u, gs):
    n = len(u)
    return np.array([mul(u, E(n, k), gs) for k in range(n)]).T


def Rmat(u, gs):
    n = len(u)
    return np.array([mul(E(n, k), u, gs) for k in range(n)]).T


def Gmat(X, gs):
    return -0.5 * Lmat(X, gs) - Rmat(X, gs)


def spec(M):
    ev = np.linalg.eigvals(M)
    keys = sorted({(round(z.real, 6) + 0.0, round(z.imag, 6) + 0.0) for z in ev})
    return ", ".join(f"{re:+g}{im:+g}i x{sum(1 for z in ev if abs(z - complex(re, im)) < 1e-6)}" for re, im in keys)


def zaehl(g):
    return mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1


GL = mp.findroot(zaehl, 1.8647)
BS = mp.sqrt((GL - 1) / (GL + 1))
P0 = mp.log(3) / 2


def f(r):
    r = mp.mpf(r)
    if r > 0:
        return mp.tan(mp.sqrt(r) * P0) / mp.sqrt(r)
    if r < 0:
        return mp.tanh(mp.sqrt(-r) * P0) / mp.sqrt(-r)
    return P0


print("H278 (k495)  G = -1/2 L(X) - R(X): Seiten der Wand und Einbahn-Richtungen")

print("\nTeil A  Sedenionen, X = e8 (Verdrehung, e8^2 = -1)")
g4 = [-1, -1, -1, -1]
L8, R8 = Lmat(E(16, 8), g4), Rmat(E(16, 8), g4)
G = -0.5 * L8 - R8
J = -L8 @ R8
print(f"  max|G + G^T| = {np.abs(G + G.T).max():.1e};  Spektrum: {spec(G)}")
mp_res = np.abs((G @ G + 2.25 * np.eye(16)) @ (G @ G + 0.25 * np.eye(16))).max()
print(f"  Minimalpolynom (x^2+9/4)(x^2+1/4): Rest {mp_res:.1e} (quadratfrei => kein Jordan-Block, R[G] ohne nilpotentes Element);  Rang G = {np.linalg.matrix_rank(G)}, Rang G^2 = {np.linalg.matrix_rank(G @ G)}")
print(f"  J = -L8 R8 diagonal: {np.allclose(J, np.diag(np.diag(J)))}, +1 auf {int((np.diag(J) > 0).sum())}, -1 auf {int((np.diag(J) < 0).sum())} Richtungen;  J + G^2 + 5/4 = {np.abs(J + G @ G + 1.25 * np.eye(16)).max():.1e}")
K = np.kron(np.eye(16), G) - np.kron(G.T, np.eye(16))
NS = null_space(K, rcond=1e-10)
com = [NS[:, c].reshape(16, 16, order="F") for c in range(NS.shape[1])]
odd = np.array([((X - J @ X @ J) / 2).ravel() for X in com])
print(f"  Kommutant von G: Dimension {len(com)} (Rest max {max(np.abs(G @ X - X @ G).max() for X in com):.1e});  J-ungerader Teil (Kern <-> Richtungen): Rang {np.linalg.matrix_rank(odd, tol=1e-9)}")
N = rng.normal(size=(16, 16))
print(f"  ad_G vertauscht mit der Transposition: max|[G,N]^T - [G,N^T]| = {np.abs((G @ N - N @ G).T - (G @ N.T - N.T @ G)).max():.1e}")
C, A = (np.eye(16) + J) / 2, (np.eye(16) - J) / 2
fw, bw = A @ N @ C, C @ N @ A
adf = lambda X: G @ X - X @ G
nf = [np.linalg.norm(adf(adf(X)) + w * w * X) for X in (fw, bw) for w in (1.0, 2.0)]
quart = lambda X: np.linalg.norm(adf(adf(adf(adf(X)))) + 5 * adf(adf(X)) + 4 * X)
print(f"  Hinweg-Block A N C und Rueckweg-Block C N A unter ad_G: (ad^2+1)(ad^2+4) X = 0, Reste {quart(fw):.1e}, {quart(bw):.1e} (gleiche Frequenzen 1 und 2 fuer beide; keine Frequenz 0)")

print("\nTeil B  Zwei-Wand-Algebra (+1, -1), X = i (Verdrehung)")
GS = [+1, -1]
m = lambda x, y: mul(x, y, GS)
one, j, i = E(4, 0), E(4, 1), E(4, 2)
k = m(j, i)
ep, em = (one + j) / 2, (one - j) / 2
npl, nmi = m(m(em, i), ep), m(m(ep, i), em)
B4 = np.array([ep, em, npl, nmi]).T
co = lambda v: np.linalg.solve(B4, v)
Gi = Gmat(i, GS)
Li = Lmat(i, GS)
print(f"  j^2 = {m(j, j)[0]:+.0f}, i^2 = {m(i, i)[0]:+.0f}, k^2 = {m(k, k)[0]:+.0f};  n+ = e- i e+ = {npl}, n- = e+ i e- = {nmi} (Komponenten 1, j, i, k)")
for nm_, v in (("1", one), ("i", i), ("j", j), ("k", k)):
    c = (Gi @ v) @ (Li @ v) / ((Li @ v) @ (Li @ v))
    print(f"    G_i {nm_} = {c:+.2f} L(i) {nm_}  (Rest {np.abs(Gi @ v - c * Li @ v).max():.1e})")
Si = -Lmat(i, GS) @ Rmat(i, GS)
Sk = Lmat(k, GS) @ Rmat(k, GS)
print(f"  Seitentausch Ad(i): e+ -> e- Rest {np.abs(Si @ ep - em).max():.1e}, n+ -> n- Rest {np.abs(Si @ npl - nmi).max():.1e};  Ad(i) G_i Ad(i)^-1 - G_i = {np.abs(Si @ Gi @ np.linalg.inv(Si) - Gi).max():.1e}  => G_i bleibt fest")
print(f"  Seitentausch Ad(k): e+ -> e- Rest {np.abs(Sk @ ep - em).max():.1e};  Ad(k) G_i Ad(k)^-1 + G_i = {np.abs(Sk @ Gi @ np.linalg.inv(Sk) + Gi).max():.1e}")
print(f"  Spektrum G_i: {spec(Gi)}")
for t in (0.3, 0.7):
    c = co(expm(t * Gi) @ ep)
    print(f"    t = {t}: exp(tG_i) e+ in (e+, e-, n+, n-) = {np.round(c, 6)};  |n+/e+| - tan(t/2) = {abs(c[2] / c[0]) - np.tan(t / 2):+.1e},  |n-/e+| - tan(t) = {abs(c[3] / c[0]) - np.tan(t):+.1e}")

print("\nTeil C  Zwei-Wand-Algebra (+1, -1), X = j (Spiegel)")
Gj = Gmat(j, GS)
for nm_, v in (("e+", ep), ("e-", em), ("n+", npl), ("n-", nmi)):
    lam = (Gj @ v) @ v / (v @ v)
    print(f"    G_j {nm_} = {lam:+.2f} {nm_}  (Rest {np.abs(Gj @ v - lam * v).max():.1e})")
print(f"  Seitentausch Ad(i): Ad(i) G_j Ad(i)^-1 + G_j = {np.abs(Si @ Gj @ np.linalg.inv(Si) + Gj).max():.1e};  Ad(k): {np.abs(Sk @ Gj @ np.linalg.inv(Sk) + Gj).max():.1e}  => G_j ungerade unter jedem Seitentausch (j -> -j)")
res_u2, res_sc = 0.0, 0.0
for _ in range(200):
    a, b, t = rng.normal(), rng.normal(), rng.uniform(-3, 3)
    w = expm(t * Gj) @ (a * npl + b * nmi)
    c = co(w)
    res_u2 = max(res_u2, np.abs(m(w, w) + a * b * one).max() / (1 + abs(a * b)))
    res_sc = max(res_sc, abs(c[2] - a * np.exp(-t / 2)) + abs(c[3] - b * np.exp(t / 2)) + abs(c[0]) + abs(c[1]))
print(f"  exp(tG_j)(A n+ + B n-) = A e^(-t/2) n+ + B e^(t/2) n-: Rest {res_sc:.1e};  u^2 = -AB erhalten: Rest {res_u2:.1e}")
print("  => B/A -> e^t B/A; invariante Strahlen nur n+ (B = 0) und n- (A = 0); fuer t -> -inf zieht n+ an, fuer t -> +inf n-. u^2 = 0 wird aus u^2 != 0 nie erreicht.")

print("\nTeil D  Drei Waende, X = e4 (nicht assoziativ)")
for g3 in (+1, -1):
    for g12 in itertools.product((+1, -1), repeat=2):
        gs = list(g12) + [g3]
        X = E(8, 4)
        Gx = Gmat(X, gs)
        x2 = mul(X, X, gs)[0]
        Par = Lmat(X, gs) @ Rmat(X, gs) / x2
        d = np.diag(Par)
        ok_par = np.allclose(Par, np.diag(d)) and np.allclose(np.abs(d), 1)
        oddidx = [q for q in range(8) if d[q] < 0]
        P = np.eye(8)[:, oddidx]
        Godd = P.T @ Gx @ P
        leak = np.abs(Gx @ P - P @ Godd).max()
        line = f"  Muster {tuple(gs)}: X^2 = {x2:+.0f}, Spektrum G_X: {spec(Gx)};  J-ungerade Einheiten {oddidx} (Paritaet diagonal: {ok_par}, G_X bleibt im ungeraden Teil: Rest {leak:.1e})"
        print(line)
        sig = np.diag([-1.0 if q >= 4 else 1.0 for q in range(8)])
        aut = max(np.abs(sig @ mul(E(8, a), E(8, b), gs) - mul(sig @ E(8, a), sig @ E(8, b), gs)).max() for a in range(8) for b in range(8))
        print(f"      Graduierung (a,b) -> (a,-b): Automorphismus Rest {aut:.1e};  sig G sig + G = {np.abs(sig @ Gx @ sig + Gx).max():.1e}")
        res_u2 = 0.0
        for _ in range(100):
            u = P @ rng.normal(size=len(oddidx))
            w = expm(rng.uniform(-2, 2) * Gx) @ u
            res_u2 = max(res_u2, np.abs(mul(w, w, gs) - mul(u, u, gs)).max() / (1 + np.abs(mul(u, u, gs)).max()))
        if g3 == +1:
            epv, emv = (E(8, 0) + X) / 2, (E(8, 0) - X) / 2
            lp, lm_ = (Gx @ epv) @ epv / (epv @ epv), (Gx @ emv) @ emv / (emv @ emv)
            ev, V = np.linalg.eig(Godd)
            nul = 0.0
            for s in (+0.5, -0.5):
                Vs = P @ np.real(V[:, np.abs(ev - s) < 1e-8])
                for _ in range(50):
                    v = Vs @ rng.normal(size=Vs.shape[1])
                    nul = max(nul, np.abs(mul(v, v, gs)).max())
            dims = [int((np.abs(ev - s) < 1e-8).sum()) for s in (+0.5, -0.5)]
            print(f"      G e+ = {lp:+.2f} e+, G e- = {lm_:+.2f} e-;  ungerader Teil: Eigenraeume +1/2 und -1/2 mit Dimension {dims}; alle Elemente darin Null-Elemente: max|v^2| = {nul:.1e};  u^2 erhalten: Rest {res_u2:.1e}")
        else:
            print(f"      (aeussere Verdrehung: keine Idempotente aus X; u^2 auf dem ungeraden Teil erhalten: Rest {res_u2:.1e})")

print("\nTeil E  Zahlen bei Tiefe 1/2 ln 3, A = 1")
print(f"  Korridor beta in [{LO}, {HI}];  Zaehlpostulat beta = {mp.nstr(BS, 12)};  1/2 ln 3 = {mp.nstr(P0, 12)}")
for r in ("-1/3", "-3", "1/3", "3"):
    num, den = (r.split("/") + ["1"])[:2]
    v = f(mp.mpf(num) / mp.mpf(den))
    print(f"    woertlich B/A = {r}: beta = {mp.nstr(v, 10)}  im Korridor: {LO <= v <= HI}")
rlo = mp.findroot(lambda r: f(r) - LO, -0.004)
rhi = mp.findroot(lambda r: f(r) - HI, 0.008)
rz = mp.findroot(lambda r: f(r) - BS, 0.002)
print(f"  Fenster B/A in [{mp.nstr(rlo, 8)}, {mp.nstr(rhi, 8)}];  e-Falten von |B/A| = 1 bis ins Fenster: {mp.nstr(-mp.log(rhi), 6)} (B/A > 0) bzw. {mp.nstr(-mp.log(-rlo), 6)} (B/A < 0)")
print(f"  Zaehlpostulat: B/A = {mp.nstr(rz, 8)}, entspraeche t = {mp.nstr(-mp.log(rz), 8)}")
print("  Kontrollen der Trefferdichte, B/A = e^(-t):")
ctr = [("pi", mp.pi), ("2 pi", 2 * mp.pi), ("3", mp.mpf(3)), ("6", mp.mpf(6))] + [(f"{q} ln 3", q * mp.log(3)) for q in range(1, 7)]
for nm_, t in ctr:
    v = f(mp.e ** (-t))
    print(f"    t = {nm_:7s}: B/A = {mp.nstr(mp.e ** (-t), 6):>12s}, beta = {mp.nstr(v, 10)}, im Korridor: {str(LO <= v <= HI):5s}, beta - Zaehlpostulat = {mp.nstr(v - BS, 3):>10s}, Treffer (|d| < 1e-6): {abs(v - BS) < mp.mpf('1e-6')}")
