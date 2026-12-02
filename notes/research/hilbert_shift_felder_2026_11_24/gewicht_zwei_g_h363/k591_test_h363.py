#!/usr/bin/env python3
"""k591 / H363: Waehlt G = -1/2 L(e) - R(e) auf der Einheitssphaere der Wandalgebra genau zwei Moden je Stufe aus?
Wandprodukt wie k589: (a,b)(c,d) = (ac + g conj(d) b, d a + b conj(c)). Aufruf: python3 k591_test_h363.py > k591_out.txt"""
import itertools
from math import comb
import numpy as np
import mpmath as mp

np.set_printoptions(linewidth=200, suppress=True)
mp.mp.dps = 40
LO2, HI2 = mp.mpf("0.549074"), mp.mpf("0.549784")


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


def LRe(gs):
    """L(e), R(e) fuer die aeusserste Verdopplungseinheit e = (0,1)."""
    dim = 2 ** len(gs)
    E = np.eye(dim)
    e = E[dim // 2]
    L = np.array([mul(e, E[j], gs) for j in range(dim)]).T
    R = np.array([mul(E[j], e, gs) for j in range(dim)]).T
    return L, R


def ladungen(M):
    """Fuer antisymmetrisches M: Betraege der Eigenwerte (je komplexe Koordinate einer), sortiert."""
    ev = np.linalg.eigvals(M)
    assert np.max(np.abs(ev.real)) < 1e-9
    q = sorted(np.round(np.abs(ev.imag), 9))
    return q[::2]


def ladungen_mit_vorzeichen(M, Lref):
    """Ladungen bezogen auf die komplexe Struktur von Lref (L(e)), falls M mit Lref vertauscht: Eigenwerte von -Lref*M... """
    # M = sum q_a * (Drehung in Ebene a); mit J = Lref (J^2 = -1, [J,M] = 0) ist -J M symmetrisch mit Eigenwerten q_a (doppelt)
    if np.max(np.abs(Lref @ M - M @ Lref)) > 1e-9 or np.max(np.abs(Lref @ Lref + np.eye(len(M)))) > 1e-9:
        return None
    S = -Lref @ M
    ev = np.linalg.eigvalsh((S + S.T) / 2)
    return sorted(np.round(ev, 9))[::2]


def zahl_extremal(q, k):
    """Moden der Stufe k (harmonische Polynome in w_a, conj(w_a)) mit maximalem Betrag der Ladung.
    Abzaehlung ueber Monome: Ladung = sum q_a (alpha_a - beta_a). Die Monome maximaler Ladung enthalten nur w (oder nur
    conj w) der Koordinaten mit groesstem |q_a| und sind harmonisch."""
    n = len(q)
    best, cnt = -1.0, 0
    # Exponenten (alpha, beta) mit Summe k
    for ex in itertools.combinations_with_replacement(range(2 * n), k):
        c = 0.0
        for i in ex:
            c += q[i] if i < n else -q[i - n]
        c = abs(c)
        if c > best + 1e-9:
            best, cnt = c, 1
        elif abs(c - best) < 1e-9:
            cnt += 1
    return best, cnt


def direkt(M, k):
    """Direkte Kontrolle: Vektorfeld (Mx).grad auf harmonischen Polynomen vom Grad k; Vielfachheit des groessten |Eigenwerts|."""
    N = len(M)
    mons = [m for m in itertools.product(range(k + 1), repeat=N) if sum(m) == k]
    idx = {m: i for i, m in enumerate(mons)}
    low = [m for m in itertools.product(range(k - 1), repeat=N) if sum(m) == k - 2] if k >= 2 else []
    lidx = {m: i for i, m in enumerate(low)}
    D = np.zeros((len(mons), len(mons)))
    Lap = np.zeros((len(low), len(mons)))
    for m, j in idx.items():
        for i in range(N):
            if m[i] == 0:
                continue
            # d/dx_i x^m = m_i x^(m - e_i); mal (Mx)_i = sum_l M[i,l] x_l
            for l in range(N):
                if M[i, l] != 0:
                    t = list(m); t[i] -= 1; t[l] += 1
                    D[idx[tuple(t)], j] += m[i] * M[i, l]
            if m[i] >= 2:
                t = list(m); t[i] -= 2
                Lap[lidx[tuple(t)], j] += m[i] * (m[i] - 1)
    if len(low):
        u, s, vt = np.linalg.svd(Lap)
        H = vt[np.sum(s > 1e-9):].T
    else:
        H = np.eye(len(mons))
    Dh = H.T @ D @ H
    ev = np.abs(np.linalg.eigvals(Dh).imag)
    mx = ev.max()
    return H.shape[1], mx, int(np.sum(np.abs(ev - mx) < 1e-7))


print("=== Teil A: G im Standardmuster (alle Verdrehungen, g = -1) ===")
for n in (2, 3, 4):
    gs = (-1,) * n
    L, R = LRe(gs)
    G = -0.5 * L - R
    anti = np.max(np.abs(G + G.T))
    q = ladungen(G)
    qs = ladungen_mit_vorzeichen(G, L)
    print(f"Dimension {2**n}: |G + G^T| = {anti:.1e}; Ladungen |q| = {q}; mit Vorzeichen (bezogen auf L(e)) = {qs}")
    for k in range(1, 6):
        mx, cnt = zahl_extremal(q, k)
        zeile = f"  k={k}: groesste Ladung {mx:.1f} (3k/2 = {1.5*k}), Zahl extremaler Moden = {cnt}"
        if 2 ** n == 4 and k <= 5 or 2 ** n == 8 and k <= 3:
            dimH, mxd, cd = direkt(G, k)
            zeile += f"; direkt auf {dimH} harmonischen Polynomen: {mxd:.4f}, Vielfachheit {cd}"
        print(zeile)

print()
print("=== Teil B: a L(e) + b R(e) im Standardmuster, Zahl extremaler Moden (k = 1..4) ===")
paare = [(1, 0), (0, 1), (0.5, 1), (1, 0.5), (1, 1), (0.5, -1), (1, -1)]
for n in (2, 3, 4):
    L, R = LRe((-1,) * n)
    for a, b in paare:
        M = a * L + b * R
        q = ladungen(M)
        cnts = [zahl_extremal(q, k)[1] for k in range(1, 5)]
        print(f"Dimension {2**n}, (a,b) = ({a},{b}): |q| = {q}; extremal je Stufe {cnts}; genau 2: {all(c == 2 for c in cnts)}; ab > 0: {a*b > 0}")

print()
print("=== Kontrolle K: alle Wandmuster ===")
ges = {}
for n in (2, 3, 4):
    na = nz = 0
    for gs in itertools.product((-1, 1), repeat=n):
        L, R = LRe(gs)
        G = -0.5 * L - R
        anti = np.max(np.abs(G + G.T)) < 1e-9
        if anti:
            na += 1
            q = ladungen(G)
            cnts = [zahl_extremal(q, k)[1] for k in range(1, 5)]
            ok = all(c == 2 for c in cnts)
            nz += ok
            print(f"Dimension {2**n}, Muster {gs}: antisymmetrisch, |q| = {q}, extremal {cnts}, genau 2: {ok}")
        else:
            ev = np.linalg.eigvals(G)
            print(f"Dimension {2**n}, Muster {gs}: nicht antisymmetrisch (|G+G^T| = {np.max(np.abs(G+G.T)):.2f}); "
                  f"Eigenwerte reell: {sorted(set(np.round(ev.real, 6)))}, imaginaer: {sorted(set(np.round(np.abs(ev.imag), 6)))}")
    ges[2 ** n] = (na, nz)
    print(f"Dimension {2**n}: {na} Muster mit antisymmetrischem G, davon {nz} mit genau 2 extremalen Moden je Stufe")
print("Zusammenfassung K:", ges)

print()
print("Lage des ausgewaehlten Paars (Standardmuster, Dimension 4): Eigenraum von G zum groessten |q|")
L, R = LRe((-1, -1))
G = -0.5 * L - R
ev, V = np.linalg.eig(G)
i0 = np.argmax(ev.imag)
print("  Eigenwert", np.round(ev[i0], 6), "Eigenvektor (Koordinaten 1, i, e, ie):", np.round(V[:, i0] / V[np.argmax(np.abs(V[:, i0])), i0], 6))
print("  Fluss von G = Hopf-Faserung (alle Ladungen betragsgleich)?", len(set(ladungen(G))) == 1, "; Ladungen", ladungen(G))
for nm, M in (("L(e)", L), ("R(e)", R)):
    print(f"  Ladungen von {nm}: {ladungen(M)} (Hopf-Faserung: {len(set(ladungen(M))) == 1})")
print("  Ladung des Paars unter L(e) und R(e): die Mode w0^k hat unter beiden die Ladung k (m_L = m_R = +-j);")
print("  die zwei Pol-Moden eines Faser-Sektors (Lesart H362: z1^k, z2^k) haben m_R = +j und -j (oder m_L): G-Ladungen 3k/2 und k/2.")

print()
print("=== Teil C: Zaehlung mit Gewicht 2 und der Laplace-Flaeche der Sphaere, auf der G wirkt ===")
def loese(c):
    f = lambda g: mp.fsum(2 * mp.power(2, -g * c(k)) for k in range(1, 801)) - 1
    lo, hi = mp.mpf("0.05"), mp.mpf(60)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return (lo + hi) / 2
for name, c in [("S^3  (Dimension 4), sqrt(k(k+2)/3), Register, nicht blind", lambda k: mp.sqrt(mp.mpf(k * (k + 2)) / 3)),
                ("S^7  (Dimension 8), sqrt(k(k+6)/7)", lambda k: mp.sqrt(mp.mpf(k * (k + 6)) / 7)),
                ("S^15 (Dimension 16), sqrt(k(k+14)/15)", lambda k: mp.sqrt(mp.mpf(k * (k + 14)) / 15)),
                ("G-Ladung bzw. S^1 der Kern-Ebene, c_k = k (bekannt)", lambda k: mp.mpf(k))]:
    g = loese(c)
    if g <= 1:
        print(f"{name}: gamma = {mp.nstr(g, 10)} <= 1, kein beta"); continue
    b = mp.sqrt((g - 1) / (g + 1))
    print(f"{name}: gamma = {mp.nstr(g, 10)}, beta = {mp.nstr(b, 10)}, im 2-sigma-Fenster: {LO2 <= b <= HI2}")
