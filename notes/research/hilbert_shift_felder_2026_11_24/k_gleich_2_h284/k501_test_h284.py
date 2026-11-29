"""k501 (Test H284): Bindet etwas die Drehrate K der gekraeuselten Wand an die Spiegelstaerke m (K = 2m)?
Kandidaten A (Windung), B (Stationaritaet), C (Rand der Stabilitaet), D (Selbstkonsistenz mit G), E (zwei Routen aus r70.2(d)).
Vorab: Vorab_H284_Grund_fuer_K_gleich_2.md (Commit f4ab274). Aufruf ohne Argumente; Ausgabe nach stdout (k501_out.txt)."""
import itertools
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp
from scipy.linalg import expm, null_space
from scipy.optimize import brentq, minimize_scalar

mp.mp.dps = 30
rng = np.random.default_rng(284)
LO, HI = 0.549074, 0.549784          # 2-sigma-Fenster fuer beta_sym (H271)
KLO, KHI = 1.99579, 2.00862          # Fenster fuer K (H280)
P0 = float(mp.log(3) / 2)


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


def zaehl(g):
    return mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1


GL = float(mp.findroot(zaehl, 1.8647))
BS = float(mp.sqrt((mp.mpf(GL) - 1) / (mp.mpf(GL) + 1)))
GS = [+1, -1]
one, j, i = E(4, 0), E(4, 1), E(4, 2)
k = mul(j, i, GS)
m2 = lambda x, y: mul(x, y, GS)
Lj, Lk, Li = Lmat(j, GS), Lmat(k, GS), Lmat(i, GS)
print("H284 (k501)  Grund fuer K = 2m an der gekraeuselten Wand")
print(f"Zwei-Wand-Produkt (+1, -1): j^2 = {m2(j, j)[0]:+.0f}, i^2 = {m2(i, i)[0]:+.0f}, k = j i, k^2 = {m2(k, k)[0]:+.0f}")
print(f"Tiefe p0 = ln(3)/2 = {P0:.9f}; Zaehlpostulat gamma_L = {GL:.7f}, beta_sym = {BS:.7f}; Fenster beta [{LO}; {HI}], Fenster K [{KLO}; {KHI}]")
print()


def kettenbruch(x, n=8):
    out = []
    for _ in range(n):
        a = int(np.floor(x))
        out.append(a)
        x = 1 / (x - a)
    return out


def lesart(q2, p):
    """Verhaeltnis von P aus im mitgefuehrten Rahmen: tanh(q p)/q, p, tan(w p)/w (Spiegelstaerke 1)."""
    if q2 > 1e-14:
        q = np.sqrt(q2)
        return np.tanh(q * p) / q
    if q2 < -1e-14:
        w = np.sqrt(-q2)
        return np.tan(w * p) / w
    return p


def monodromie(K, theta=lambda s, K: K * s, mj=1.0, mk=1.0, T=None):
    """Monodromie im Laborsystem ueber eine Ganghoehe: psi' = (mj j cos(theta) + mk k sin(theta)) psi."""
    T = 2 * np.pi / K if T is None else T

    def rhs(s, y):
        th = theta(s, K)
        return ((mj * np.cos(th)) * Lj + (mk * np.sin(th)) * Lk) @ y.reshape(4, 4)

    sol = solve_ivp(lambda s, y: rhs(s, y).ravel(), [0, T], np.eye(4).ravel(), method="DOP853", rtol=1e-12, atol=1e-13)
    return sol.y[:, -1].reshape(4, 4), T


def ljapunow(K, **kw):
    M, T = monodromie(K, **kw)
    return np.log(np.abs(np.linalg.eigvals(M)).max()) / T


# ---------------------------------------------------------------------------------------------------------------------
print("Teil A: Windung")
print("  A1 fester Drehwinkel der Spiegelrichtung ueber die Tiefe p0 (m = 1):")
for name, Phi in (("pi/2", np.pi / 2), ("pi", np.pi), ("2 pi", 2 * np.pi)):
    K = Phi / P0
    q2 = 1 - K * K / 4
    b = lesart(q2, P0)
    print(f"     K p0 = {name:5s}: K = {K:.5f}, u_eff^2 = {q2:+.4f}, Lesart = {b:+.5f}, K im Fenster: {KLO <= K <= KHI}, Lesart im Fenster: {LO <= b <= HI}")
print(f"     Umgekehrt: K = 2 dreht ueber p0 um ln 3 = {2 * P0:.6f} rad = {np.degrees(2 * P0):.3f} Grad; ln(3)/pi = {2 * P0 / np.pi:.9f}, Kettenbruch {kettenbruch(2 * P0 / np.pi)} (kein einfacher Bruch)")
print("  A2 Floquet-Klasse ueber eine Ganghoehe (Laborsystem, DOP853), m = 1:")
print("     K      Multiplikatoren (Betrag, Phase/pi)                 min|mu - 1|   min|mu + 1|   Rang(M + 1)")
for K in (0.5, 1.0, 1.5, 1.9, 2.0, 2.1, 2.5, 3.0, 4.0, 8.0):
    M, T = monodromie(K)
    ev = np.linalg.eigvals(M)
    evs = sorted(ev, key=lambda z: (-abs(z), np.angle(z)))
    txt = ", ".join(f"({abs(z):.4f}, {np.angle(z) / np.pi:+.4f})" for z in (evs[0], evs[-1]))
    rk = np.linalg.matrix_rank(M + np.eye(4), tol=1e-7)
    print(f"     {K:4.1f}   {txt:50s} {np.abs(ev - 1).min():.3e}     {np.abs(ev + 1).min():.3e}     {rk}")
# Vergleich mit der Formel mu = -exp(+-q T)
r = 0
for K in rng.uniform(0.3, 6, 40):
    M, T = monodromie(K)
    q = np.sqrt(complex(1 - K * K / 4))
    soll = np.array([-np.exp(q * T), -np.exp(-q * T)])
    ev = np.linalg.eigvals(M)
    r = max(r, max(np.abs(ev - s).min() / max(1, abs(s)) for s in soll))
print(f"     Multiplikatoren = -exp(+-q T), q^2 = 1 - K^2/4: max. rel. Rest (40 Proben) = {r:.1e}")
print("     Periodische Loesung (mu = +1) gibt es fuer kein K mit m > 0; mu = -1 (antiperiodisch) genau bei K = 2, dort als Jordan-Block (Rang 2 statt 0).")
print("     Grenzfall K -> unendlich: mu -> -exp(+-i pi) = +1 nur fuer m/K -> 0 (kein Spiegel).")
print()

# ---------------------------------------------------------------------------------------------------------------------
print("Teil B: Stationaritaet im mitgefuehrten Rahmen (u_eff psi0 = 0), u_eff = m j + (K/2) i")
for K in (1.0, 1.9, 2.0, 2.1, 3.0):
    u = j + (K / 2) * i
    sv = np.linalg.svd(Lmat(u, GS), compute_uv=False)
    print(f"     K = {K:3.1f}: u_eff^2 = {m2(u, u)[0]:+.4f}, kleinste Singulaerwerte von L(u_eff) = {sv[-2]:.4f}, {sv[-1]:.4f}, dim Kern = {int((sv < 1e-12).sum())}")
u0 = j + i
ker = null_space(Lmat(u0, GS))
fm = (one - k) / 2
print(f"     K = 2: Kern von L(j + i) hat Dimension {ker.shape[1]}; enthaelt f- = (1 - k)/2: Rest {np.abs(m2(u0, fm)).max():.1e}; enthaelt u selbst: Rest {np.abs(m2(u0, u0)).max():.1e}")
print(f"            Kern = Rechtsideal f- A: Rang([f-, f- j, f- i, f- k]) = {np.linalg.matrix_rank(np.array([m2(fm, x) for x in (one, j, i, k)]))}, alle im Kern: {max(np.abs(m2(u0, m2(fm, x))).max() for x in (one, j, i, k)):.1e}")
print(f"            f-^2 = f-: {np.allclose(m2(fm, fm), fm)}; f- ist die Seite der dritten Einheit k (weder Spiegelrichtung j noch Drehachse i).")
r = 0
for _ in range(500):
    a, b, c = rng.normal(size=3)
    u = a * j + b * i + c * k
    u2 = m2(u, u)[0]
    smin = np.linalg.svd(Lmat(u, GS), compute_uv=False)[-1]
    r = max(r, abs(smin ** 2 * np.linalg.svd(Lmat(u, GS), compute_uv=False)[0] ** 2 - u2 ** 2))
print(f"     Zwei Waende, 500 Zufalls-Erzeuger: (kleinster x groesster Singulaerwert)^2 = (u^2)^2, max. Rest {r:.1e}  =>  Kern genau bei u^2 = 0")
print("     Drei Waende mit aeusserem Spiegel (blind): L(u)^2 = u^2 und Kern von L(u) fuer u = e_p + e_q (e_p^2 = +1, e_q^2 = -1)")
for g1, g2 in itertools.product((+1, -1), repeat=2):
    gs = [g1, g2, +1]
    mm = lambda x, y: mul(x, y, gs)
    es = [E(8, n) for n in range(8)]
    sq = [mm(e, e)[0] for e in es]
    rL = 0
    for _ in range(100):
        u = np.concatenate([[0.0], rng.normal(size=7)])
        L = Lmat(u, gs)
        rL = max(rL, np.abs(L @ L - mm(u, u)[0] * np.eye(8)).max())
    dims, nn = set(), 0
    for p in range(1, 8):
        for q in range(1, 8):
            if sq[p] > 0 and sq[q] < 0:
                u = es[p] + es[q]
                assert abs(mm(u, u)[0]) < 1e-12 and np.abs(mm(u, u)[1:]).max() < 1e-12
                dims.add(null_space(Lmat(u, gs)).shape[1])
                nn += 1
    full = min(np.linalg.svd(Lmat(np.concatenate([[0.0], rng.normal(size=7)]), gs), compute_uv=False)[-1] for _ in range(50))
    print(f"     Muster ({g1:+d}, {g2:+d}, +1): Quadrate der Einheiten {''.join('+' if s > 0 else '-' for s in sq[1:])}; L(u)^2 - u^2: {rL:.1e}; {nn} Null-Paare, dim Kern = {sorted(dims)}; Zufalls-u (u^2 != 0): kleinster Singulaerwert >= {full:.3f}")
print("     => Ein ruhender Zustand existiert genau bei u_eff^2 = 0, also K = 2m. Gleichwertig, keine zusaetzliche Bedingung.")
print()

# ---------------------------------------------------------------------------------------------------------------------
print("Teil C: Rand der Stabilitaet")
print("  C1 Kosten E(K) = a K^2 + b lambda(K), lambda aus der Monodromie im Laborsystem (m = 1, a = 1):")
Kgrid = np.concatenate([np.linspace(0.05, 1.9, 75), np.linspace(1.9, 2.1, 401), np.linspace(2.1, 6, 80)])
lam = np.array([ljapunow(K) for K in Kgrid])
r = np.abs(lam - np.sqrt(np.clip(1 - Kgrid ** 2 / 4, 0, None))).max()
print(f"     lambda(K) gegen Re sqrt(1 - K^2/4): max. Rest auf {len(Kgrid)} Punkten = {r:.1e}  (am Rand numerisch ~sqrt(Toleranz))")
lam_ex = lambda K: np.sqrt(max(1 - K * K / 4, 0.0))
print("     b/a     argmin K (Gitter, numerisches lambda)   argmin K (exakt, verfeinert)   E(2)      E(0+)     Art")
for ba in (1.0, 2.0, 3.0, 3.9, 4.1, 5.0, 10.0, 100.0):
    Eg = Kgrid ** 2 + ba * lam
    Kg = Kgrid[Eg.argmin()]
    cands = [(4.0, 2.0), (ba * lam_ex(1e-9) + 1e-18, 0.0)]
    res = minimize_scalar(lambda K: K * K + ba * lam_ex(K), bounds=(1e-6, 2.0), method="bounded", options={"xatol": 1e-12})
    cands.append((res.fun, res.x))
    Emin, Kex = min(cands)
    art = "Rand K = 2 (Knick)" if abs(Kex - 2) < 1e-6 else "K = 0 (keine Verdrehung)"
    print(f"     {ba:6.1f}  {Kg:10.5f}                              {Kex:10.6f}                   {4.0:7.3f}   {ba:7.3f}   {art}")
d = 1e-4
print(f"     Steigung von lambda links des Rands: (lambda(2) - lambda(2 - d))/d fuer d = 1e-2, 1e-4, 1e-6: " + ", ".join(f"{-lam_ex(2 - x) / x:.1f}" for x in (1e-2, 1e-4, 1e-6)) + "  (-> -unendlich: Knick)")
print("     Jede wachsende Kostenfunktion f(K) gibt bei K = 2m ein lokales Minimum; global fuer b > f(2m)/m, hier b/a > 4.")
print("     Andere Kostenformen (a = 1, b = 30 > f(2) fuer alle vier): argmin fuer f = K, K^2, K^4, cosh K - 1:", end=" ")
for f in (lambda K: K, lambda K: K ** 2, lambda K: K ** 4, lambda K: np.cosh(K) - 1):
    Kf = np.linspace(1e-3, 6, 600001)
    Ef = f(Kf) + 30 * np.sqrt(np.clip(1 - Kf ** 2 / 4, 0, None))
    print(f"{Kf[Ef.argmin()]:.5f}", end="  ")
print()

print("  C2 Robustheit (blind): andere Wendeln, Rand K* = groesstes K mit lambda > 0, Minimum von K^2 + 10 lambda")


def rand_und_minimum(label, **kw):
    lamf = lambda K: ljapunow(K, **kw)
    Ks = np.linspace(1.2, 4.0, 141)
    ls = np.array([lamf(K) for K in Ks])
    idx = np.where(ls > 1e-5)[0].max()
    Kstar = brentq(lambda K: lamf(K) - 1e-6, Ks[idx], Ks[idx + 1], xtol=1e-10)
    Kf = np.concatenate([Ks, np.linspace(Kstar - 0.05, Kstar + 0.05, 201)])
    Ef = Kf ** 2 + 10 * np.array([lamf(K) for K in Kf])
    Kmin = Kf[Ef.argmin()]
    M, T = monodromie(Kstar + 1e-9, **kw)
    ev = np.linalg.eigvals(M)
    rk = np.linalg.matrix_rank(M - np.sign(ev.real.mean()) * np.eye(4), tol=1e-3)
    # Lesart im mitgedrehten Rahmen bei K*, Tiefe p0
    th = kw.get("theta", lambda s, K: K * s)
    mj, mk = kw.get("mj", 1.0), kw.get("mk", 1.0)
    sol = solve_ivp(lambda s, y: ((mj * np.cos(th(s, Kstar))) * Lj + (mk * np.sin(th(s, Kstar))) * Lk) @ y, [0, P0], one, method="DOP853", rtol=1e-12, atol=1e-13)
    psi = sol.y[:, -1]
    chi = expm(Li * th(P0, Kstar) / 2) @ psi
    print(f"     {label:38s} K* = {Kstar:.6f}, argmin = {Kmin:.4f}, |argmin - K*| = {abs(Kmin - Kstar):.1e}, Multiplikatoren bei K*: {np.round(np.sort(ev.real), 4)}, Rang(M -/+ 1) = {rk} (Jordan), Lesart j/1 bei p0: {chi[1] / chi[0]:.6f}")
    return Kstar


rand_und_minimum("Kreis-Wendel (Kontrolle)")
rand_und_minimum("elliptisch m_j : m_k = 1 : 1,1", mk=1.1)
rand_und_minimum("elliptisch m_j : m_k = 1 : 1,5", mk=1.5)
rand_und_minimum("Zusatzwelle theta = K s + 0,3 sin K s", theta=lambda s, K: K * s + 0.3 * np.sin(K * s))
print("     Das Minimum liegt jeweils am Rand der Stabilitaet (Gitterabstand 5e-4), die Monodromie ist dort ein Jordan-Block; der Rand selbst und die")
print("     Lesart bei p0 haengen aber von der Form der Wendel ab. K* = 2m gilt nur fuer die Kreis-Wendel.")

print("  C3 endliche Tiefe (blind): E_p(K) = a K^2 p + b ln|psi(p)|, psi(0) = 1, euklidische Norm, a = 1")


def lnnorm(K, p):
    q2 = 1 - K * K / 4
    if abs(q2) < 1e-12:
        C, S = 1.0, p
    elif q2 > 0:
        q = np.sqrt(q2)
        C, S = np.cosh(q * p), np.sinh(q * p) / q
    else:
        w = np.sqrt(-q2)
        C, S = np.cos(w * p), np.sin(w * p) / w
    return 0.5 * np.log(C * C + (1 + K * K / 4) * S * S)


rr = 0
for _ in range(50):
    K, p = rng.uniform(0.2, 5), rng.uniform(0.1, 3)
    psi = expm(Lmat(j + (K / 2) * i, GS) * p) @ one
    rr = max(rr, abs(np.log(np.linalg.norm(psi)) - lnnorm(K, p)))
print(f"     geschlossene Form von ln|psi(p)| gegen expm: max. Rest {rr:.1e}")
for plabel, p in (("p0 = ln(3)/2", P0), ("10 pi", 10 * np.pi), ("100 pi", 100 * np.pi)):
    Kf = np.linspace(1e-3, 14 if p < 1 else 4, 1400001 if p < 1 else 4000001)
    q2 = 1 - Kf ** 2 / 4
    qq = np.sqrt(np.abs(q2)) + 1e-300
    C = np.where(q2 > 0, np.cosh(np.minimum(qq * p, 700)), np.cos(qq * p))
    S = np.where(q2 > 0, np.sinh(np.minimum(qq * p, 700)) / qq, np.sin(qq * p) / qq)
    LN = 0.5 * np.log(C * C + (1 + Kf ** 2 / 4) * S * S)
    out, inwin = [], []
    for ba in (0.1, 1.0, 10.0, 100.0, 1e3, 1e4, 1e6):
        Ef = Kf ** 2 * p + ba * LN
        Km = Kf[Ef.argmin()]
        out.append(f"{ba:g}: {Km:.5f}")
        inwin.append(bool(KLO <= Km <= KHI))
    Kres = 2 * np.sqrt(1 + (np.pi / p) ** 2)
    print(f"     p = {plabel:13s} argmin K je b/a: " + "; ".join(out))
    print(f"         im Fenster: {inwin}; erste Rueckkehr |psi| = 1 (w p = pi) bei K = {Kres:.5f}")
print("     Bei endlicher Tiefe ist ln|psi(p)| glatt in K; es gibt keinen Knick. Das Minimum wandert mit b/a. Fuer grosses b/a landet es bei der")
print("     ersten Rueckkehr K = 2 sqrt(1 + (pi/p)^2), also erst fuer p -> unendlich bei 2. Bei der Tiefe p0 liegt es fuer kein b/a im Fenster.")
print()

# ---------------------------------------------------------------------------------------------------------------------
print("Teil D: Selbstkonsistenz mit G_X = -1/2 L(X) - R(X)")
G = lambda X, gs: -0.5 * Lmat(X, gs) - Rmat(X, gs)
r1 = r2 = r3 = 0
for _ in range(200):
    a, b = rng.normal(size=2)
    X = a * i + b * j
    GX = G(X, GS)
    t = rng.uniform(0.1, 1.5)
    psi = expm(t * GX) @ one
    X2 = m2(X, X)[0]
    soll = expm(-1.5 * t * Lmat(X, GS)) @ one
    r1 = max(r1, np.abs(psi - soll).max())
    r2 = max(r2, np.abs(GX @ X + 1.5 * X2 * one).max())
    r3 = max(r3, abs(X2 - (b * b - a * a)))
print(f"  D1 X = a i + b j: exp(t G_X) 1 = exp(-3/2 t X), max. Rest {r1:.1e}; X^2 = b^2 - a^2, Rest {r3:.1e}")
X = i + j
GX = G(X, GS)
print(f"     |a| = |b|: X = i + j, exp(t G_X) 1 - (1 - 3/2 t X) bei t = 0.7: {np.abs(expm(0.7 * GX) @ one - (one - 1.05 * X)).max():.1e}  (linear, Steigung 3/2)")
print(f"     G_X nilpotent: |G_X^2| = {np.abs(GX @ GX).max():.3f}, |G_X^3| = {np.abs(GX @ GX @ GX).max():.1e}")
for a, b in ((1, 0.9), (1, 1), (1, 1.1), (0.5, 1), (1, 0)):
    X = a * i + b * j
    x2 = b * b - a * a
    print(f"     a = {a}, b = {b}: X^2 = {x2:+.3f}, Lesart von P bei Tiefe p0 (Einheit: die staerkere der beiden Staerken): {lesart(x2 / max(a, b) ** 2, P0):.6f}  im Fenster: {LO <= lesart(x2 / max(a, b) ** 2, P0) <= HI}")
print(f"  D2 Selbstbezug: G_X X = -(3/2) X^2 (skalar), max. Rest {r2:.1e}; also G_X X = 0 <=> X^2 = 0. G legt |a| : |b| nicht fest.")
print("  D3 drei Waende mit aeusserem Spiegel (blind): Null-Elemente X = e_p + e_q und Zufalls-Null-Elemente")
for g1, g2 in itertools.product((+1, -1), repeat=2):
    gs = [g1, g2, +1]
    mm = lambda x, y: mul(x, y, gs)
    es = [E(8, n) for n in range(8)]
    sq = [mm(e, e)[0] for e in es]
    pos = [n for n in range(1, 8) if sq[n] > 0]
    neg = [n for n in range(1, 8) if sq[n] < 0]
    rlin, rself, nil, cnt = 0, 0, set(), 0
    xs = [es[p] + es[q] for p in pos for q in neg]
    for _ in range(60):
        a = rng.normal(size=len(pos))
        b = rng.normal(size=len(neg))
        b *= np.linalg.norm(a) / np.linalg.norm(b)
        xs.append(sum(c * es[n] for c, n in zip(a, pos)) + sum(c * es[n] for c, n in zip(b, neg)))
    for X in xs:
        assert abs(mm(X, X)[0]) < 1e-10
        GX = G(X, gs)
        rlin = max(rlin, np.abs(expm(0.7 * GX) @ es[0] - (es[0] - 1.05 * X)).max())
        rself = max(rself, np.abs(GX @ X).max())
        P = np.eye(8)
        for n in range(1, 9):
            P = P @ GX
            if np.abs(P).max() < 1e-9:
                nil.add(n)
                break
        else:
            nil.add(99)
        cnt += 1
    print(f"     Muster ({g1:+d}, {g2:+d}, +1): {cnt} Null-Elemente; exp(t G_X) 1 = 1 - 3/2 t X: Rest {rlin:.1e}; G_X X = 0: Rest {rself:.1e}; Nilpotenzgrad von G_X: {sorted(nil)}")
print("  D4 Feldregel und G zusammen: psi' = (m L(j) + g G_i) psi; Linksanteil u = m j - (g/2) i, u^2 = m^2 - g^2/4")
for mm_, g in ((1.0, 1.0), (1.0, 2.0), (0.5, 1.0), (1.0, 3.0)):
    M = mm_ * Lj + g * G(i, GS)
    ev = np.linalg.eigvals(M)
    u = mm_ * j - (g / 2) * i
    print(f"     m = {mm_}, g = {g}: u^2 = {m2(u, u)[0]:+.4f}; groesster Realteil der Eigenwerte = {ev.real.max():+.4f}; Lesart bei Tiefe p0 (Einheit m): {lesart(m2(u, u)[0] / mm_ ** 2, P0):.6f}")
print("     Mit den Raten des Bestands (m = 1 aus der Feldregel, g = 1): u^2 = 3/4, Lesart 0,5113 (wie K = 1 in H280). Null nur bei g = 2m.")
print("     Nimmt man auch den Spiegel aus G (Linksgewicht 1/2 fuer j wie fuer i), so ist der Linksanteil -(i + j)/2 und null: das ist D1 mit a = b.")
print()

# ---------------------------------------------------------------------------------------------------------------------
print("Teil E: zwei Routen von R zur Hoehe von M (r70.2(d))")
r = 0
for _ in range(200):
    a, b = rng.normal(size=2)
    u = a * i + b * k
    r = max(r, abs(m2(u, u)[0] - (b * b - a * a)))
print(f"  E1 Wandalgebra: (a i + b k)^2 = b^2 - a^2, max. Rest {r:.1e}; i k + k i = {m2(i, k) + m2(k, i)}; null genau bei |a| = |b|.")
# E2: Felddublett (E, B) in R^6. Dualitaetsdrehung D: E' = B, B' = -E. Schub laengs n: E' = n x B, B' = -n x E.


def cross_mat(n):
    return np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])


Z3, I3 = np.zeros((3, 3)), np.eye(3)
D = np.block([[Z3, I3], [-I3, Z3]])
nz = np.array([0.0, 0.0, 1.0])
N = np.block([[Z3, cross_mat(nz)], [-cross_mat(nz), Z3]])


def b_vec(F):
    Ev, Bv = F[:3], F[3:]
    uu = (Ev @ Ev + Bv @ Bv) / 2
    return np.array([(Ev @ Ev - Bv @ Bv) / (2 * uu), Ev @ Bv / uu, np.linalg.norm(np.cross(Ev, Bv)) / uu])


F0 = np.array([1.0, 0, 0, 1.0, 0, 0])   # R: E = B, quer zu n
print(f"  E2 Darstellung von r70: Kommutator [Dualitaetsdrehung, Schub] = {np.abs(D @ N - N @ D).max():.1e} (auch fuer 100 Zufallsrichtungen: {max(np.abs(D @ (lambda n: np.block([[Z3, cross_mat(n)], [-cross_mat(n), Z3]]))(v) - (lambda n: np.block([[Z3, cross_mat(n)], [-cross_mat(n), Z3]]))(v) @ D).max() for v in rng.normal(size=(100, 3))):.1e})")
ev = np.linalg.eigvals(D + N)
print(f"     Eigenwerte von D + N: {np.round(np.sort_complex(ev), 6)}  (nicht nilpotent; (D+N)^2 != 0: {np.abs((D + N) @ (D + N)).max():.1f})")
rr = 0
for s in np.linspace(0.02, 1.2, 60):
    F = expm(s * (D + N)) @ F0
    bv = b_vec(F)
    rr = max(rr, abs(bv[1] - np.cos(2 * s) / np.cosh(2 * s)), abs(bv[2] - np.tanh(2 * s)))
print(f"     Bahn von R unter beiden Routen mit gleicher Rate s: b_C(s) = cos 2s / cosh 2s, b_3 = tanh 2s, max. Rest {rr:.1e}")
for s in (0.1, 0.3):
    bv = b_vec(expm(s * (D + N)) @ F0)
    print(f"       s = {s}: (b_S, b_C, b_3) = ({bv[0]:+.6f}, {bv[1]:.6f}, {bv[2]:.6f}); nur Schub: b_C = {1 / np.cosh(2 * s):.6f}; nur Drehung: b_C = {np.cos(2 * s):.6f}")
sstar = brentq(lambda s: np.cos(2 * s) / np.cosh(2 * s) - 1 / GL, 0.01, 0.7, xtol=1e-14)
eps, alp = np.arctanh(BS), np.arctan(BS)
print(f"     Hoehe von M (b_C = 1/gamma_L = {1 / GL:.6f}) erreicht bei s* = {sstar:.6f} (blind); im Fenster fuer beta: {LO <= sstar <= HI}")
print(f"     Vergleich: nur Schub eps = artanh beta = {eps:.6f}, nur Drehung alpha = arctan beta = {alp:.6f}, beta_sym = {BS:.6f}, p0 = {P0:.6f}")
print(f"     Naeherung kleiner s: 1 - b_C = 4 s^2 (Schub 2 s^2 + Drehung 2 s^2): die Routen addieren sich in der Hoehe, sie heben sich nicht auf.")
print("     In der Darstellung von r70 vertauschen die Routen; ihre Summe ist eine Schraube (Drehung mal Schub), kein Null-Element.")
print("     Das Null-Element i +- k der Wandalgebra braucht antikommutierende Routen; der Schub aus r70.2(d) ist nicht die Einheit k der Wand.")
print()
# Nebenfolge (nachtraeglich, nicht Teil des Urteils): Stabilitaet allein (K >= 2m) als einseitige Schranke
print("Nachtraeglich (nicht Teil des Urteils): Stabilitaet allein verlangt K >= 2m (H277 G1). Mit der Tiefe p0 heisst das Lesart >= p0:")
for K in (2.0, 2.0018, KHI):
    print(f"     K = {K}: Lesart = {lesart(1 - K * K / 4, P0):.6f}")
print(f"     Das Fenster der W-Masse fuer K schrumpft damit auf [2; {KHI}], fuer beta auf [{P0:.6f}; {HI}]. Einseitig, gesetzt bleiben Modell und Tiefe.")
print()
print("Urteil nach den festen Kriterien: K1 nein (kein Kandidat mit allen Zutaten im Bestand); K2 ja nur fuer C1 (Rand der Stabilitaet, unendliche")
print("Kreis-Wendel, neues Prinzip 'kleinste Verdrehung ohne exponentielles Wachstum'); K3 nein. => traegt teilweise.")
