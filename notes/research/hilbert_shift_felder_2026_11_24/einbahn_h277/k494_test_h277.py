"""k494 (Test H277): Grund fuer u^2 = 0 an der Wand zum Materie-Frame; Einbahn-Zerlegung und Kandidaten G1-G5.
Vorab: Vorab_H277_Grund_fuer_Null_Einheit.md (Commit 23d4452). Aufruf ohne Argumente; Ausgabe nach stdout (k494_out.txt)."""
import itertools
import numpy as np
import mpmath as mp
from scipy.linalg import expm

mp.mp.dps = 30
rng = np.random.default_rng(277)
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


def zaehl(g):
    return mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1


GL = mp.findroot(zaehl, 1.8647)
BS = mp.sqrt((GL - 1) / (GL + 1))
P0 = mp.log(3) / 2
GS = [+1, -1]
one, j, i, k = E(4, 0), E(4, 1), E(4, 2), mul(E(4, 1), E(4, 2), GS)
m = lambda x, y: mul(x, y, GS)
ep, em = (one + j) / 2, (one - j) / 2
print("H277 (k494)  Grund fuer u^2 = 0: Einbahn-Zerlegung")
print(f"Zwei-Wand-Produkt (+1, -1): j^2 = {m(j, j)[0]:+.0f}, i^2 = {m(i, i)[0]:+.0f}, k = j i, k^2 = {m(k, k)[0]:+.0f}; e+ = (1+j)/2, e- = (1-j)/2")
# Einbahn-Anteile: n+ mit n+ e+ = n+ (wirkt nur auf Port +) und e- n+ = n+ (landet in Port -)
cands = [(i + k) / 2, (i - k) / 2]
npl = next(c for c in cands if np.allclose(m(c, ep), c))
nmi = next(c for c in cands if np.allclose(m(c, em), c))
print(f"n+ = {npl}, n- = {nmi}  (Komponenten 1, j, i, k)")
print(f"  n+ e+ - n+ = {np.abs(m(npl, ep) - npl).max():.1e}, e- n+ - n+ = {np.abs(m(em, npl) - npl).max():.1e}, n+ e- = {np.abs(m(npl, em)).max():.1e}, n+^2 = {np.abs(m(npl, npl)).max():.1e}, n-^2 = {np.abs(m(nmi, nmi)).max():.1e}")
print(f"  n+ n- + n- n+ = {m(npl, nmi) + m(nmi, npl)},  n- n+ = {m(nmi, npl)} (= -e+),  n+ n- = {m(npl, nmi)} (= -e-)")
print()


def beta_flow(A, B, s):
    u = A * npl + B * nmi
    psi = expm(Lmat(u, GS) * s) @ ep
    return np.linalg.norm(m(em, psi)) / np.linalg.norm(m(ep, psi))


def beta_formel(A, B, s):
    w2 = A * B
    if w2 > 1e-14:
        w = np.sqrt(w2)
        return abs(A * np.tan(w * s) / w)
    if w2 < -1e-14:
        w = np.sqrt(-w2)
        return abs(A * np.tanh(w * s) / w)
    return abs(A * s)


print("Teil A: Satz")
r1 = r2 = 0
for _ in range(300):
    A, B = rng.uniform(-1.5, 1.5, 2)
    u = A * npl + B * nmi
    r1 = max(r1, np.abs(m(u, u) - (-A * B) * one).max())
    s = rng.uniform(0.05, 0.6)
    r2 = max(r2, abs(beta_flow(A, B, s) - beta_formel(A, B, s)))
r3 = max(abs(beta_flow(A, 0.0, s) - abs(A) * s) for A, s in rng.uniform(0.1, 2, (100, 2)))
print(f"  u = A n+ + B n-: u^2 = -A B, max. Rest = {r1:.1e}")
print(f"  Fluss von R: beta(s) = A tan(sqrt(AB) s)/sqrt(AB) bzw. tanh fuer AB < 0, max. Rest (300 Proben) = {r2:.1e}")
print(f"  B = 0: beta = A s exakt, max. Rest (100 Proben) = {r3:.1e}")
print(f"  Sonderfaelle: B = A: u = A i (Dualitaetsdrehung), B = -A: u = A k (Schub): {np.allclose(npl + nmi, i)}, {np.allclose(npl - nmi, k) or np.allclose(npl - nmi, -k)}")
# u = e- u e+  <=>  B = 0
r4 = 0
for _ in range(100):
    A, B = rng.uniform(-1.5, 1.5, 2)
    u = A * npl + B * nmi
    r4 = max(r4, np.abs(m(m(em, u), ep) - A * npl).max(), np.abs(m(m(ep, u), em) - B * nmi).max())
print(f"  e- u e+ = A n+ und e+ u e- = B n-, max. Rest = {r4:.1e}  (u^2 = 0 <=> u = e- u e+ oder u = e+ u e-)")
print()

print("Teil B: Kandidaten fuer den Grund")
# G1
print("  G1 Stabilitaet (Wachstum der euklidischen Norm von psi(s), Start R, s = 0 .. 20, A = 1):")
for B in (1.0, 0.1, 0.0, -0.1, -1.0):
    u = npl + B * nmi
    vals = [np.linalg.norm(expm(Lmat(u, GS) * s) @ ep) / np.linalg.norm(ep) for s in (5, 10, 20)]
    art = "beschraenkt" if B > 0 else ("linear" if B == 0 else "exponentiell")
    print(f"     B = {B:+.1f} (u^2 = {-B:+.1f}): |psi|/|psi0| bei s = 5, 10, 20: {vals[0]:.4g}, {vals[1]:.4g}, {vals[2]:.4g}  -> {art}")
print("     Beschraenkt nur fuer A B > 0 (u^2 < 0). u^2 = 0 ist der Rand, dort waechst der Fluss linear. Ergebnis: Ungleichung, kein B = 0.")


# G2
def coeffs(u):
    # u = A n+ + B n- + (Rest in 1, j)
    M = np.array([npl, nmi, one, j]).T
    return np.linalg.solve(M, u)


for name, g, ginv in (("(a) Konjugation mit j (Ports fest)", j, j), ("(b) Konjugation mit k (Ports getauscht)", k, k), ("(b') Konjugation mit i (Ports getauscht)", i, -i)):
    cp = coeffs(m(m(g, npl), ginv))
    cm = coeffs(m(m(g, nmi), ginv))
    swap = np.abs(m(m(g, ep), ginv) - em).max() < 1e-12
    print(f"  G2 {name}: n+ -> {cp[0]:+.0f} n+ {cp[1]:+.0f} n-,  n- -> {cm[0]:+.0f} n+ {cm[1]:+.0f} n-;  e+ <-> e-: {swap}")
print("     (a) laesst jedes (A, B) bis aufs Gesamtvorzeichen fest: keine Bedingung. (b), (b') vertauschen Hin- und Rueckweg:")
print("     invariant bis aufs Vorzeichen nur |A| = |B|, also u^2 = -+A^2 (reine Drehung oder reiner Schub). B = 0 ist nicht invariant.")
# G3
print("  G3 Intensitaetserhaltung: L_u + L_u^T fuer u = A n+ + B n- (A = 1):")
for B in (1.0, 0.0, -1.0):
    L = Lmat(npl + B * nmi, GS)
    print(f"     B = {B:+.0f}: max|L + L^T| = {np.abs(L + L.T).max():.2f}")
print("     Antisymmetrisch (Norm erhalten) nur fuer B = A, die reine Dualitaetsdrehung.")
# G4
bsd = mp.e ** (-mp.asinh(1))
print(f"  G4 Selbstdualer Punkt 2 eps = eta_b: sinh^2 = 1, eta_b = arsinh 1 = {mp.nstr(mp.asinh(1), 10)}, beta = exp(-eta_b) = {mp.nstr(bsd, 10)} (= sqrt2 - 1), im Korridor: {'ja' if LO <= bsd <= HI else 'nein'}")
# G5
for name, X in (("i", i), ("k", k)):
    N = Lmat(X, GS) @ Lmat(ep, GS)
    print(f"  G5 (i) Erzeuger X C mit X = {name}, C = e+: max|(X C)^2| = {np.abs(N @ N).max():.1e}; X e+ = {m(X, ep)} = {coeffs(m(X, ep))[0]:+.0f} n+ {coeffs(m(X, ep))[1]:+.0f} n-")
print("     Jede J-ungerade Einheit, hinter den Kompensator geschaltet, ist eine reine Einbahn (nilpotent). Das ist B = 0, aber als Annahme ueber die Regel (psi' = w X C psi).")
print("  G5 (ii) HC als Dephasierung nach jedem Drehschritt delta (Tiefe s = n delta = (1/2)ln3):")
for d in (0.1, 0.01, 0.001):
    n = int(round(float(P0) / d))
    bC = np.cos(2 * d) ** n
    print(f"     delta = {d}: n = {n}, Hoehe b_C = cos(2 delta)^n = {bC:.6f}, beta = sqrt((1-b_C)/(1+b_C)) = {np.sqrt((1 - bC) / (1 + bC)):.6f}")
print("     Mit feinerem Schritt friert der Zustand bei R ein (Zeno); kein linearer Fluss. Die Messlesart gibt B = 0 nicht.")
print()

print("Teil C: Lecks des Divisionsturms (Sedenionen, vier Waende, alle -1)")
G4s = [-1, -1, -1, -1]
u = E(16, 1) + E(16, 10)
v = E(16, 4) - E(16, 15)
L = Lmat(u, G4s)
ev = np.linalg.eigvals(L)
print(f"  (e1 + e10)(e4 - e15) = max {np.abs(mul(u, v, G4s)).max():.1e}  (Nullteiler)")
print(f"  L_u: max|L + L^T| = {np.abs(L + L.T).max():.1e} (antisymmetrisch), Rang = {np.linalg.matrix_rank(L)}, Kern-Dimension = {16 - np.linalg.matrix_rank(L)}")
vals = sorted(set(np.round(np.abs(ev.imag), 10)))
print(f"  Eigenwerte: rein imaginaer, Betraege {vals}, max|Re| = {np.abs(ev.real).max():.1e}")
print(f"  Rang(L^2) = {np.linalg.matrix_rank(L @ L)} = Rang(L): keine Jordan-Kette, kein linearer Fluss. Ein Leck des Divisionsturms friert Richtungen ein (Kern), es schiebt nichts einseitig.")
print()

print("Teil D: drei Waende mit aeusserer Spiegelwand; J = e4, C = e+ = (1 + e4)/2; N = L_X L_e+ fuer jede J-ungerade Einheit X")
for gs in itertools.product((+1, -1), repeat=2):
    g3 = list(gs) + [+1]
    Jv = E(8, 4)
    epv = (E(8, 0) + Jv) / 2
    res, odd = 0, []
    for kk in range(1, 8):
        X = E(8, kk)
        if np.abs(mul(X, Jv, g3) + mul(Jv, X, g3)).max() < 1e-12:
            odd.append(kk)
            N = Lmat(X, g3) @ Lmat(epv, g3)
            res = max(res, np.abs(N @ N).max())
    # linearer Fluss fuer X = e1
    N = Lmat(E(8, odd[0]), g3) @ Lmat(epv, g3)
    lin = max(np.abs(expm(N * s) - (np.eye(8) + N * s)).max() for s in (0.3, 1.0, 2.5))
    print(f"  Muster ({gs[0]:+d}, {gs[1]:+d}, +1): J-ungerade Einheiten e{odd}; max|N^2| = {res:.1e}; exp(N s) - (1 + N s): {lin:.1e}")
print()

print("Teil E: Zahlen")
f = lambda r: P0 * (mp.tan(mp.sqrt(r) * P0) / (mp.sqrt(r) * P0) if r > 0 else (mp.tanh(mp.sqrt(-r) * P0) / (mp.sqrt(-r) * P0) if r < 0 else 1))
rlo = mp.findroot(lambda r: f(r) - LO, -0.004)
rhi = mp.findroot(lambda r: f(r) - HI, 0.008)
rz = mp.findroot(lambda r: f(r) - BS, 0.002)
print(f"  Tiefe A s = (1/2)ln3: beta im 2-sigma-Korridor fuer Rueckweg B/A in [{mp.nstr(rlo, 5)}; {mp.nstr(rhi, 5)}]; Zaehlpostulat: B/A = {mp.nstr(rz, 5)}")
print(f"  B/A = +1 (Dualitaetsdrehung): beta = {mp.nstr(f(mp.mpf(1)), 10)};  B/A = -1 (Schub): beta = {mp.nstr(f(mp.mpf(-1)), 10)};  B/A = 0: {mp.nstr(P0, 10)}")
print(f"  Bestand, Frame M von R aus: Schub eps = {mp.nstr(mp.atanh(BS), 10)}, Dualitaetsdrehung alpha = {mp.nstr(mp.atan(BS), 10)}, Einbahn-Tiefe = beta_sym = {mp.nstr(BS, 10)}")
