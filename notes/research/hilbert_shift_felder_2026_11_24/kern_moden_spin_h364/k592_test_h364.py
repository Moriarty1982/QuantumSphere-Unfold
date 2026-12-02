#!/usr/bin/env python3
"""k592 / H364: Tragen die Kern-Moden w0^k den Spin k/2 unter einer su(2) durch L(e) (oder R(e)), in Dimension 4, 8, 16?
Wandprodukt wie k589/k591. Vektorfeld zu einer Matrix M: (X_M f)(x) = (M x).grad f. Polynome als dict Exponent -> Koeffizient
(komplexe Gleitkommazahlen; alle Koeffizienten sind kleine Gauss-Zahlen mal Potenzen von 1/2, also exakt darstellbar).
Aufruf: python3 k592_test_h364.py > k592_out.txt"""
import itertools
from math import factorial
import numpy as np

TOL = 1e-9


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


def Lm(v, gs):
    E = np.eye(len(v))
    return np.array([mul(v, E[j], gs) for j in range(len(v))]).T


def Rm(v, gs):
    E = np.eye(len(v))
    return np.array([mul(E[j], v, gs) for j in range(len(v))]).T


def comm(A, B):
    return A @ B - B @ A


def X(M, f):
    out = {}
    N = len(M)
    for m, c in f.items():
        for i in range(N):
            if m[i] == 0:
                continue
            for l in np.nonzero(M[i])[0]:
                t = list(m); t[i] -= 1; t[l] += 1
                t = tuple(t)
                out[t] = out.get(t, 0) + c * m[i] * M[i, l]
    return {m: c for m, c in out.items() if abs(c) > TOL}


def add(f, g, s=1.0):
    out = dict(f)
    for m, c in g.items():
        out[m] = out.get(m, 0) + s * c
    return {m: c for m, c in out.items() if abs(c) > TOL}


def potenz(v, k):
    """(v.x)^k als Polynom."""
    N = len(v)
    f = {tuple([0] * N): 1.0 + 0j}
    for _ in range(k):
        g = {}
        for m, c in f.items():
            for i in np.nonzero(v)[0]:
                t = list(m); t[i] += 1; t = tuple(t)
                g[t] = g.get(t, 0) + c * v[i]
        f = g
    return f


def fischer(f, g):
    """Fischer-Skalarprodukt <f,g> = sum conj(f_m) g_m m! (drehinvariant)."""
    s = 0
    for m, c in f.items():
        if m in g:
            w = 1
            for e in m:
                w *= factorial(e)
            s += np.conj(c) * g[m] * w
    return s


def casimir(gens, f):
    out = {}
    for M in gens:
        out = add(out, X(M, X(M, f)), -1.0)
    return out


def su2_durch(A, B):
    """A, B Matrizen; C = [A,B]. Rest des Schlusses [B,C] = s A, [C,A] = s B (s = +1 su(2), -1 so(2,1))."""
    C = comm(A, B)
    best = None
    for s in (1.0, -1.0):
        r = max(np.max(np.abs(comm(B, C) - s * A)), np.max(np.abs(comm(C, A) - s * B)))
        if best is None or r < best[0]:
            best = (r, s, C)
    return best


def pruefe(f, gens, k):
    Cf = casimir(gens, f)
    lam = k * (k + 2) / 4
    rest = add(Cf, f, -lam)
    nf = abs(fischer(f, f))
    nr = abs(fischer(rest, rest))
    erw = (fischer(f, Cf) / fischer(f, f)).real
    return (nr / nf) ** 0.5, erw


def einheit(N, a):
    v = np.zeros(N); v[a] = 1.0
    return v


def lauf(gs, kmax, ausfuehrlich=True):
    N = 2 ** len(gs)
    h = N // 2
    e = einheit(N, h)
    Le, Re = Lm(e, gs), Rm(e, gs)
    G = -0.5 * Le - Re
    # Kern-Koordinate und eine Richtungs-Koordinate als Eigenfunktionen von X_G: v mit G^T v = i q v
    ev, V = np.linalg.eig(G.T)
    i0 = int(np.argmax(ev.imag))
    w0 = V[:, i0] / V[np.argmax(np.abs(V[:, i0])), i0]
    i1 = [i for i in range(N) if abs(ev[i].imag - 0.5) < 1e-9][0]
    w1 = V[:, i1] / V[np.argmax(np.abs(V[:, i1])), i1]
    w0 = np.round(w0.real, 9) + 1j * np.round(w0.imag, 9)
    w1 = np.round(w1.real, 9) + 1j * np.round(w1.imag, 9)
    erg = {"L": [], "R": []}
    for seite, Me, fn in (("L", Le, Lm), ("R", Re, Rm)):
        for a in range(1, N):
            if a == h:
                continue
            Mu = fn(einheit(N, a), gs)
            r, s, C = su2_durch(0.5 * Me, 0.5 * Mu)
            eu = mul(e, einheit(N, a), gs)
            Meu = fn(eu, gs)
            cgleich = min(np.max(np.abs(C - 0.5 * Meu)), np.max(np.abs(C + 0.5 * Meu)))
            zeile = {"u": a, "rest": r, "s": s, "C=+-M(eu)/2": cgleich < 1e-9}
            if r < 1e-9 and s > 0:
                gens = [0.5 * Me, 0.5 * Mu, C]
                zeile["kern"] = [pruefe(potenz(w0, k), gens, k) for k in range(1, kmax + 1)]
                zeile["richtung"] = [pruefe(potenz(w1, k), gens, k) for k in range(1, kmax + 1)]
            erg[seite].append(zeile)
    if ausfuehrlich:
        print(f"Muster {gs}, Dimension {N}: w0 = {w0}, Richtungs-Koordinate w1 = {w1}")
        for seite in ("L", "R"):
            for z in erg[seite]:
                t = f"  {seite}: u = e_{z['u']}: Rest Schluss = {z['rest']:.2e} (s = {z['s']:+.0f}), [.,.] = +-{seite}(eu)/2: {z['C=+-M(eu)/2']}"
                if "kern" in z:
                    t += "; Kern w0^k (Rest, <C>): " + ", ".join(f"k={k+1}: {r:.1e}, {c:.4f}" for k, (r, c) in enumerate(z["kern"]))
                    t += "; Richtung w1^k: " + ", ".join(f"k={k+1}: {r:.1e}, {c:.4f}" for k, (r, c) in enumerate(z["richtung"]))
                print(t)
    return erg


def zusammen(erg):
    out = {}
    for seite in ("L", "R"):
        zs = erg[seite]
        zu = [z for z in zs if "kern" in z]
        out[seite] = (len(zs), len(zu),
                      sum(all(r < 1e-7 for r, _ in z["kern"]) for z in zu),
                      sum(all(r < 1e-7 for r, _ in z["richtung"]) for z in zu))
    return out


def main():
    print("=== Teil A: Dimension 4 (S^3), Standardmuster ===")
    gs = (-1, -1)
    N = 4
    E = [einheit(N, a) for a in range(N)]
    JL = [0.5 * Lm(E[a], gs) for a in (1, 2, 3)]
    JR = [0.5 * Rm(E[a], gs) for a in (1, 2, 3)]
    print("su(2)_L schliesst:", su2_durch(JL[0], JL[1])[0] < 1e-12, "; su(2)_R schliesst:", su2_durch(JR[0], JR[1])[0] < 1e-12)
    # Test: Casimir_L = Casimir_R = -Laplace/4 auf harmonischen Polynomen: Stichprobe z1^a z2^b conj-Moden
    for k in range(1, 5):
        for v in (np.array([1, 1j, 0, 0]), np.array([1, 0, 1j, 0]), np.array([0, 1, 0, 1j]), np.array([1, 1j, 0, 0]) + 0.5 * np.array([0, 0, 1, 1j])):
            f = potenz(v.astype(complex), k)
            rl, cl = pruefe(f, JL, k); rr, cr = pruefe(f, JR, k)
            print(f"  k={k}, v={v}: Rest C_L - k(k+2)/4: {rl:.1e}, Rest C_R - k(k+2)/4: {rr:.1e}")
    erg4 = lauf((-1, -1), 4)
    print("Zusammenfassung Dimension 4 (Zahl u, davon su(2), davon Kern rein, davon Richtung rein):", zusammen(erg4))

    print()
    print("=== Teil B: Dimension 8, Standardmuster ===")
    erg8 = lauf((-1, -1, -1), 4)
    print("Zusammenfassung Dimension 8:", zusammen(erg8))
    print()
    print("=== Teil B: Dimension 16, Standardmuster ===")
    erg16 = lauf((-1, -1, -1, -1), 3)
    print("Zusammenfassung Dimension 16:", zusammen(erg16))

    print()
    print("=== Kontrolle K (a): alle Muster mit Verdrehung aussen ===")
    for n, kmax in ((3, 3), (4, 2)):
        for inner in itertools.product((-1, 1), repeat=n - 1):
            gs = inner + (-1,)
            z = zusammen(lauf(gs, kmax, ausfuehrlich=False))
            print(f"Muster {gs}: (Zahl u, davon su(2), Kern rein, Richtung rein) L: {z['L']}, R: {z['R']}")

    print()
    print("=== Kontrolle K (c): su(2) ohne e (innere Quaternionen e_1, e_2, e_3), Dimension 8 und 16, Standardmuster ===")
    for n in (3, 4):
        gs = (-1,) * n
        N = 2 ** n; h = N // 2
        G = -0.5 * Lm(einheit(N, h), gs) - Rm(einheit(N, h), gs)
        ev, V = np.linalg.eig(G.T)
        i0 = int(np.argmax(ev.imag)); w0 = V[:, i0] / V[np.argmax(np.abs(V[:, i0])), i0]
        w0 = np.round(w0.real, 9) + 1j * np.round(w0.imag, 9)
        for nm, fn in (("L", Lm), ("R", Rm)):
            A, B = 0.5 * fn(einheit(N, 1), gs), 0.5 * fn(einheit(N, 2), gs)
            r, s, C = su2_durch(A, B)
            t = f"Dimension {N}, {nm}(e_1), {nm}(e_2): Rest Schluss {r:.2e}"
            if r < 1e-9:
                t += "; Kern w0^k (Rest, <C>): " + ", ".join(f"k={k}: {a:.3f}, {c:.4f}" for k, (a, c) in ((k, pruefe(potenz(w0, k), [A, B, C], k)) for k in range(1, 4)))
            print(t)


if __name__ == "__main__":
    main()
