"""k913 (Test H638): Nachrechnung c1 bis c6 zur Zaehlung der Kopien im Turm.
Vorab-Notiz: Vorab_H638_Kopien_Turm_Satz.md (nicht geaendert).
Aufruf: python3 k913_test_h638.py   (schreibt k913_out.txt und k913_loesungen_n7.csv in den Skriptordner)
Cayley-Dickson: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)). Eigene Umsetzung, k912 wird nicht importiert."""
import csv, itertools, math, random, sys, time, warnings
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
OUT = open(HERE / "k913_out.txt", "w", encoding="utf-8")
T0 = time.time()

def pr(s=""):
    print(s, flush=True); OUT.write(s + "\n"); OUT.flush()
def kv(k, v): pr(f"{k} = {v}")
def head(t): pr(""); pr("=" * 90); pr(t); pr("=" * 90)
def urteil(name, ok, info=""):
    pr(f"{name}: {'PASS' if ok else 'FAIL'}" + (f" ({info})" if info else ""))
    kv(f"{name}_laufzeit_s", round(time.time() - T0, 1))

# ------------------------------------------------------------------ Produkt (i) dicht, (ii) Vorzeichen
def conj(x):
    y = [-t for t in x]; y[0] = x[0]; return y

def dmul(x, y):
    n = len(x)
    if n == 1: return [x[0] * y[0]]
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return ([p - q for p, q in zip(dmul(a, c), dmul(conj(d), b))]
            + [p + q for p, q in zip(dmul(d, a), dmul(b, conj(c)))])

@lru_cache(maxsize=None)
def sgn(x, y, N):
    """e_x e_y = sgn(x,y,N) e_(x XOR y)."""
    if N == 1: return 1
    h = N // 2
    c = lambda k: 1 if k == 0 else -1
    if x < h and y < h: return sgn(x, y, h)
    if x < h: return sgn(y - h, x, h)                      # d a
    if y < h: return c(y) * sgn(x - h, y, h)               # b conj(c)
    return -c(y - h) * sgn(y - h, x - h, h)                # - conj(d) b

# ------------------------------------------------------------------ Rekursion M_n, K_n
def MK(v, w):
    """Rueckgabe (M, K) als Listen; v, w Listen der Laenge m = 2^(n-3)."""
    m = len(v)
    if m == 1: return [v[0] * w[0]], [v[0] * w[0]]
    h = m // 2
    v1, v2, w1, w2 = v[:h], v[h:], w[:h], w[h:]
    Mvw, Kvw = MK(v1, w1); Mw2v2, Kw2v2 = MK(w2, v2)
    Mw2v1, Kw2v1 = MK(w2, v1); Mv2w1, Kv2w1 = MK(v2, w1)
    M = [a - b for a, b in zip(Mvw, Mw2v2)] + [-a - b for a, b in zip(Mw2v1, Mv2w1)]
    K = [a + b for a, b in zip(Kvw, Kw2v2)] + [a - b for a, b in zip(Kw2v1, Kv2w1)]
    return M, K

def unit(m, a): return [1 if i == a else 0 for i in range(m)]
def pc(a): return bin(a).count("1")

@lru_cache(maxsize=None)
def Mtensor(n):
    m = 2 ** (n - 3)
    T = np.zeros((m, m, m), dtype=np.int64)
    for a in range(m):
        for b in range(m):
            T[a, b] = MK(unit(m, a), unit(m, b))[0]
    return T

# ------------------------------------------------------------------ Charaktere
def sigmas(n): return list(itertools.product([1, -1], repeat=n - 4))

@lru_cache(maxsize=None)
def chi_tab(n):
    """(Re, Im) als ganzzahlige Matrizen (R x m): chi_sigma(f_a)."""
    m = 2 ** (n - 3); S = sigmas(n)
    Re = np.zeros((len(S), m), dtype=np.int64); Im = Re.copy()
    for s, sig in enumerate(S):
        for a in range(m):
            sign = 1
            for j in range(1, n - 3):
                if (a >> j) & 1: sign *= sig[j - 1]        # sigma_(j+1)
            re, im = [(1, 0), (0, 1), (-1, 0), (0, -1)][pc(a) % 4]
            Re[s, a], Im[s, a] = sign * re, sign * im
    return Re, Im

# t-Code: 0 -> 0, 1 -> 1, 2 -> omega, 3 -> omega-quer; 2t = (T_re) + i*sqrt3*(T_im)
T_RE = np.array([0, 2, -1, -1]); T_IM = np.array([0, 0, 1, -1])

def tupel(n): return np.array(list(itertools.product(range(4), repeat=2 ** (n - 4))), dtype=np.int64)

def idem(n, codes):
    """u_a = (1/R) Summe Re(t_sigma conj chi_sigma(f_a)); Rueckgabe (P, Q) mit 2R u = P + Q sqrt3 (ganz)."""
    Re, Im = chi_tab(n)
    # Re(t conj c) = Re t * Re c + Im t * Im c
    return T_RE[codes] @ Re, T_IM[codes] @ Im

# ------------------------------------------------------------------ c1
def c1():
    head("c1: Rekursion fuer M_n, K_n gegen das wirkliche Produkt")
    # Kontrolle (ii) gegen (i)
    for n in range(0, 6):
        N = 2 ** n; bad = 0
        for x in range(N):
            for y in range(N):
                ref = [0] * N; ref[x ^ y] = sgn(x, y, N)
                if dmul(unit(N, x), unit(N, y)) != ref: bad += 1
        kv(f"c1_tafelkontrolle_abw_n{n}", bad)
    kv("c1_vorzeichen_e1e2_auf_e3", sgn(1, 2, 8))
    total = 0
    rng = np.random.default_rng(638)
    for n in range(4, 9):
        N = 2 ** n; m = N // 8
        dev = 0; devM = 0
        for a in range(m):
            for b in range(m):
                M, K = MK(unit(m, a), unit(m, b))
                Mba = MK(unit(m, b), unit(m, a))[0]
                want = [0] * m; want[a ^ b] = (-1) ** pc(a | b)
                if M != want or M != Mba: devM += 1
                for i in range(1, 8):
                    for j in range(1, 8):
                        lhs = [0] * N
                        lhs[(8 * a + i) ^ (8 * b + j)] += sgn(8 * a + i, 8 * b + j, N)
                        rhs = [0] * N
                        if i == j:
                            for c in range(m): rhs[8 * c] -= K[c]
                        else:
                            s8 = sgn(i, j, 8); k = i ^ j
                            for c in range(m): rhs[8 * c + k] += s8 * M[c]
                        if lhs != rhs: dev += 1
        devK = 0
        for _ in range(50):
            v = [int(t) for t in rng.integers(-9, 10, size=m)]
            K = MK(v, v)[1]
            if K != [sum(t * t for t in v)] + [0] * (m - 1): devK += 1
        kv(f"c1_abw_struktur_n{n}", dev)
        kv(f"c1_abw_M_formel_symmetrie_n{n}", devM)
        kv(f"c1_abw_Kvv_n{n}", devK)
        kv(f"c1_faelle_struktur_n{n}", m * m * 49)
        total += dev + devM + devK
    urteil("c1", total == 0, "" if total == 0 else f"Abweichungen {total}")

# ------------------------------------------------------------------ c2
def c2():
    head("c2: Charaktere (exakt, ganze Gausssche Zahlen)")
    total = 0
    for n in range(4, 9):
        m = 2 ** (n - 3); R = m // 2
        Re, Im = chi_tab(n); M = Mtensor(n)
        # chi(M(fa,fb)) = Summe_c M[a,b,c] chi(f_c)
        lre = np.einsum('abc,sc->sab', M, Re); lim = np.einsum('abc,sc->sab', M, Im)
        pre = Re[:, :, None] * Re[:, None, :] - Im[:, :, None] * Im[:, None, :]
        pim = Re[:, :, None] * Im[:, None, :] + Im[:, :, None] * Re[:, None, :]
        d_mult = int(((lre != pre) | (lim != -pim)).sum())
        sg = np.array([(-1) ** pc(a) for a in range(m)])
        d_dag = int(((Re * sg != Re) | (Im * sg != -Im)).sum())
        G = Re.T @ Re + Im.T @ Im
        d_gram = int((G != R * np.eye(m, dtype=np.int64)).sum())
        kv(f"c2_abw_mult_n{n}", d_mult); kv(f"c2_abw_dagger_n{n}", d_dag); kv(f"c2_abw_gram_n{n}", d_gram)
        total += d_mult + d_dag + d_gram
    urteil("c2", total == 0, "" if total == 0 else f"Abweichungen {total}")

# ------------------------------------------------------------------ c3 (sympy, n = 4, 5)
def standard_monomials(G, gens):
    lead = [sp.Poly(g, *gens).monoms(order='grevlex')[0] for g in G.exprs]
    seen = {(0,) * len(gens)}; stack = list(seen); count = []
    while stack:
        e = stack.pop()
        if any(all(x >= y for x, y in zip(e, l)) for l in lead): continue
        count.append(e)
        if len(count) > 5000: raise RuntimeError("Restklassenring nicht endlich")
        for i in range(len(e)):
            f = e[:i] + (e[i] + 1,) + e[i + 1:]
            if f not in seen: seen.add(f); stack.append(f)
    return len(count)

def c3():
    head("c3: M_n(u,u) = u exakt ueber C (Python/sympy, n = 4, 5; n = 6 in Wolfram, k913b)")
    ok = True
    for n in (4, 5):
        t = time.time()
        m = 2 ** (n - 3); R = m // 2
        u = sp.symbols(f"u0:{m}")
        M = Mtensor(n)
        eqs = [sp.expand(sum(int(M[a, b, c]) * u[a] * u[b] for a in range(m) for b in range(m)) - u[c])
               for c in range(m)]
        G = sp.groebner(eqs, *u, order='grevlex', domain=sp.QQ)
        dim = standard_monomials(G, u)
        sols = sp.solve_poly_system(eqs, *u)
        P, Q = idem(n, tupel(n))
        r3 = sp.sqrt(3)
        pred = [tuple((int(P[k, a]) + int(Q[k, a]) * r3) / (2 * R) for a in range(m)) for k in range(len(P))]
        key = lambda s: tuple(complex(sp.N(x, 40)) for x in s)
        num = lambda s: tuple((round(z.real, 25), round(z.imag, 25)) for z in key(s))
        real = sum(all(abs(z.imag) < 1e-30 for z in key(s)) for s in sols)
        # exakte Zuordnung: jede Loesung durch chi, jede Komponente in {0,1,w,wq}
        Re, Im = chi_tab(n)
        werte = [sp.Integer(0), sp.Integer(1), (-1 + sp.I * r3) / 2, (-1 - sp.I * r3) / 2]
        outside = 0; codes = set()
        for s in sols:
            code = []
            for k in range(R):
                z = sum((int(Re[k, a]) + sp.I * int(Im[k, a])) * s[a] for a in range(m))
                z = sp.expand(sp.radsimp(sp.expand(z)))
                hit = [c for c, w in enumerate(werte) if sp.simplify(z - w) == 0]
                if len(hit) != 1: outside += 1; code.append(-1)
                else: code.append(hit[0])
            codes.add(tuple(code))
        kv(f"c3_dim_n{n}", dim); kv(f"c3_loesungen_n{n}", len(sols))
        kv(f"c3_reell_n{n}", real); kv(f"c3_komponenten_ausserhalb_n{n}", outside)
        kv(f"c3_verschiedene_tupel_n{n}", len(codes))
        kv(f"c3_vorhergesagt_n{n}", len(pred))
        kv(f"c3_zeit_s_n{n}", round(time.time() - t, 1))
        ok &= dim == 4 ** R and len(sols) == 4 ** R and real == 4 ** R and outside == 0 and len(codes) == 4 ** R
    urteil("c3", ok, "nur Python-Teil n = 4, 5; n = 6 siehe k913b_out.txt")

# ------------------------------------------------------------------ c4
def c4():
    head("c4: Newton-Suche n = 7 (Gleitkomma)")
    n = 7; m = 16; R = 8
    T = Mtensor(n).astype(float)
    Re, Im = chi_tab(n); chi = Re + 1j * Im
    vals = np.array([0, 1, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3)])
    rng = np.random.default_rng(638)
    real_starts = rng.standard_normal((1000, m))
    cre = rng.standard_normal((1000, m)); cim = rng.standard_normal((1000, m))
    sols = []; nconv = {}
    for name, start in (("reell", real_starts), ("komplex", cre + 1j * cim)):
        U = start.copy(); done = np.zeros(len(U), bool); dead = np.zeros(len(U), bool)
        for it in range(201):
            act = np.where(~done & ~dead)[0]
            if len(act) == 0: break
            V = U[act]
            F = np.einsum('pa,pb,abc->pc', V, V, T, optimize=True) - V
            nf = np.linalg.norm(F, axis=1)
            dead[act[~np.isfinite(nf)]] = True
            conv = nf < 1e-12
            done[act[conv]] = True
            if it == 200: break
            go = np.isfinite(nf) & ~conv
            act, V, F = act[go], V[go], F[go]
            if len(act) == 0: continue
            J = 2 * np.einsum('pa,abc->pcb', V, T, optimize=True) - np.eye(m)
            try:
                D = np.linalg.solve(J, F[..., None])[..., 0]
            except np.linalg.LinAlgError:
                D = np.full_like(F, np.nan)
                for k in range(len(act)):
                    try: D[k] = np.linalg.solve(J[k], F[k])
                    except np.linalg.LinAlgError: pass
            U[act] = V - D
        nconv[name] = int(done.sum())
        sols.extend(U[done].astype(complex))
    S = np.array(sols)
    Z = S @ chi.T
    dist = np.abs(Z[..., None] - vals).min(-1)
    maxdist = float(dist.max())
    code = np.abs(Z[..., None] - vals).argmin(-1)
    key = lambda x: tuple((np.round(x.real, 8) + 0.0).tolist()) + tuple((np.round(x.imag, 8) + 0.0).tolist())
    distinct = {}
    for x, c in zip(S, code): distinct.setdefault(key(x), (x, c))
    nonreal = sum(np.abs(x.imag).max() > 1e-8 for x, c in distinct.values())
    split = {r: 0 for r in range(R + 1)}
    for x, c in distinct.values(): split[int((c != 0).sum())] += 1
    kv("c4_konvergiert_reell", nconv["reell"]); kv("c4_konvergiert_komplex", nconv["komplex"])
    kv("c4_verschiedene_loesungen", len(distinct))
    kv("c4_verschiedene_tupel", len({tuple(c) for x, c in distinct.values()}))
    kv("c4_groesster_abstand", f"{maxdist:.3e}")
    kv("c4_nicht_reelle_loesungen", int(nonreal))
    kv("c4_groesster_imaginaerteil", f"{max(np.abs(x.imag).max() for x, c in distinct.values()):.3e}")
    for r in range(R + 1): kv(f"c4_verteilung_r{r}", split[r])
    with open(HERE / "k913_loesungen_n7.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["r", "tupel(0=0,1=1,2=omega,3=omega_quer)"])
        for x, c in sorted(distinct.values(), key=lambda t: (int((t[1] != 0).sum()), t[1].tolist())):
            w.writerow([int((c != 0).sum()), "".join(map(str, c))])
    urteil("c4", maxdist < 1e-8 and nonreal == 0 and len(distinct) > 0)

# ------------------------------------------------------------------ c5
@lru_cache(maxsize=None)
def blocktensor(n, i, j):
    """T[a,b,x] = Koeffizient von e_x in e_(8a+i) e_(8b+j)."""
    N = 2 ** n; m = N // 8
    T = np.zeros((m, m, N), dtype=np.int64)
    for a in range(m):
        for b in range(m):
            x, y = 8 * a + i, 8 * b + j
            T[a, b, x ^ y] = sgn(x, y, N)
    return T

@lru_cache(maxsize=None)
def fulltable(N):
    S = np.array([[sgn(x, y, N) for y in range(N)] for x in range(N)], dtype=np.int64)
    X = np.array([[x ^ y for y in range(N)] for x in range(N)])
    T = np.zeros((N, N, N), dtype=np.int64)
    for x in range(N):
        for y in range(N): T[x, y, X[x, y]] = S[x, y]
    return T

@lru_cache(maxsize=None)
def signs(N):
    return np.array([[sgn(x, y, N) for y in range(N)] for x in range(N)], dtype=np.int64)

def smul(a, b, S):
    """Produkt zweier ganzzahliger Vektoren ueber die Vorzeichentafel (nur Eintraege ungleich 0)."""
    i = np.nonzero(a)[0]; j = np.nonzero(b)[0]
    out = np.zeros(len(a), dtype=np.int64)
    np.add.at(out, np.bitwise_xor.outer(i, j).ravel(), (np.outer(a[i], b[j]) * S[np.ix_(i, j)]).ravel())
    return out

def qmul(x, y, S):
    """Produkt von x = (xp + xq sqrt3), y = (yp + yq sqrt3); exakt ganzzahlig."""
    return (smul(x[0], y[0], S) + 3 * smul(x[1], y[1], S), smul(x[0], y[1], S) + smul(x[1], y[0], S))

def emb(n, i, P, Q):
    N = 2 ** n
    p = np.zeros(N, dtype=np.int64); q = p.copy()
    p[i::8] = P; q[i::8] = Q
    return (p, q)

def c5():
    head("c5: Typ (exakt in Z[sqrt3]); x = E_1, y = E_j, E_i = e_i tensor u")
    eps = {}
    for i in range(1, 8):
        for j in range(1, 8):
            if i != j: eps[i, j] = (i ^ j, sgn(i, j, 8))
    ok = True
    rnd = random.Random(638)
    for n in (4, 5, 6, 7):
        N = 2 ** n; R = 2 ** (n - 4); D = 2 * R
        allc = tupel(n)
        rs = (allc != 0).sum(1)
        if n < 7:
            sel = allc[1:]
        else:
            sel = []
            for r in range(1, R + 1):
                cls = [tuple(t) for t in allc[rs == r]]
                sel.extend(cls if len(cls) <= 200 else rnd.sample(cls, 200))
            sel = np.array(sel)
        P, Q = idem(n, sel)
        lines = {(tuple(P[k]), tuple(Q[k])) for k in range(len(P))}
        bad_tab = bad_sq = bad_xxy = bad_idem = 0
        alt_zero = alt_zero_wrong = oct_ok = 0
        cnt = {}; vals = {}
        T = signs(N)
        for k in range(len(sel)):
            r = int((sel[k] != 0).sum()); cnt[r] = cnt.get(r, 0) + 1
            E = [None] + [emb(n, i, P[k], Q[k]) for i in range(1, 8)]
            # E_i E_j, skaliert mit D^2
            Z = np.zeros((7, 7, 2, N), dtype=np.int64)
            for i in range(1, 8):
                for j in range(1, 8):
                    B = blocktensor(n, i, j)
                    pp = np.einsum('a,b,abx->x', P[k], P[k], B, optimize=False) + 3 * np.einsum('a,b,abx->x', Q[k], Q[k], B, optimize=False)
                    pq = np.einsum('a,b,abx->x', P[k], Q[k], B, optimize=False) + np.einsum('a,b,abx->x', Q[k], P[k], B, optimize=False)
                    Z[i - 1, j - 1, 0], Z[i - 1, j - 1, 1] = pp, pq
                    wp = np.zeros(N, dtype=np.int64); wq = wp.copy()
                    if i == j:
                        wp[0] = -D * D * r // R
                    else:
                        l, s = eps[i, j]; wp = D * s * E[l][0]; wq = D * s * E[l][1]
                    if not (np.array_equal(pp, wp) and np.array_equal(pq, wq)): bad_tab += 1
            xx = (Z[0, 0, 0], Z[0, 0, 1])
            if xx[1].any() or xx[0][1:].any(): bad_sq += 1
            c = Fraction(-int(xx[0][0]), D * D)              # x x = -c
            vals.setdefault(r, set()).add(1 / c)
            for j in range(2, 8):
                # x (x y), skaliert mit D^3 ; Soll: -D^2 E_j
                xy = (Z[0, j - 1, 0], Z[0, j - 1, 1])
                xp, xq = qmul(E[1], xy, T)
                if not (np.array_equal(xp, -D * D * E[j][0]) and np.array_equal(xq, -D * D * E[j][1])): bad_xxy += 1
            # Alternator (x x) y - x (x y), y = E_2
            a1 = qmul(xx, E[2], T); a2 = qmul(E[1], (Z[0, 1, 0], Z[0, 1, 1]), T)
            zero = not (a1[0] - a2[0]).any() and not (a1[1] - a2[1]).any()
            if zero: alt_zero += 1
            if zero != (r == R): alt_zero_wrong += 1
            if r == R:
                good = True
                for i in range(1, 8):
                    for j in range(1, 8):
                        if i == j:
                            w = np.zeros(N, dtype=np.int64); w[0] = -D * D
                            good &= np.array_equal(Z[i-1, j-1, 0], w) and not Z[i-1, j-1, 1].any()
                        else:
                            l, s = eps[i, j]
                            good &= np.array_equal(Z[i-1, j-1, 0], D * s * E[l][0]) and np.array_equal(Z[i-1, j-1, 1], D * s * E[l][1])
                oct_ok += int(good)
        kv(f"c5_idempotente_geprueft_n{n}", len(sel))
        kv(f"c5_verschiedene_n{n}", len(lines))
        kv(f"c5_abw_tafel_n{n}", bad_tab); kv(f"c5_abw_xx_n{n}", bad_sq); kv(f"c5_abw_x_xy_n{n}", bad_xxy)
        kv(f"c5_alternator_null_n{n}", alt_zero); kv(f"c5_alternator_falsch_n{n}", alt_zero_wrong)
        kv(f"c5_oktonionisch_n{n}", oct_ok)
        werte = sorted({v for s in vals.values() for v in s})
        soll = sorted({Fraction(R, r) for r in cnt})
        kv(f"c5_werte_Rr_n{n}", ", ".join(map(str, werte)))
        kv(f"c5_werte_Rr_vorhergesagt_n{n}", ", ".join(map(str, soll)))
        kv(f"c5_werte_Rr_anzahl_n{n}", len(werte))
        for r in sorted(cnt):
            kv(f"c5_Rr_n{n}_r{r}", ", ".join(map(str, sorted(vals[r]))))
            kv(f"c5_anzahl_geprueft_n{n}_r{r}", cnt[r])
            kv(f"c5_anzahl_formel_n{n}_r{r}", math.comb(R, r) * 3 ** r)
            if vals[r] != {Fraction(R, r)}: ok = False
            if n < 7 and cnt[r] != math.comb(R, r) * 3 ** r: ok = False
        total = len(sel) if n < 7 else sum(math.comb(R, r) * 3 ** r for r in range(1, R + 1))
        kv(f"c5_summe_geraden_n{n}", total)
        ok &= bad_tab == 0 and bad_sq == 0 and bad_xxy == 0 and alt_zero_wrong == 0 and total == 4 ** R - 1
        ok &= len(lines) == len(sel) and oct_ok == cnt[R]
        kv(f"c5_zeit_bis_n{n}_s", round(time.time() - T0, 1))
    # Produktregel
    head("c5: Produktregel fuer alle geordneten Paare von Idempotenten (ohne 0), n = 4, 5, 6")
    for n in (4, 5, 6):
        R = 2 ** (n - 4); D = 2 * R
        codes = tupel(n)[1:]; P, Q = idem(n, codes); M = Mtensor(n); Re, Im = chi_tab(n)
        f = lambda A, B: np.einsum('pa,qb,abc->pqc', A, B, M, optimize=True)
        wp = f(P, P) + 3 * f(Q, Q); wq = f(P, Q) + f(Q, P)           # D^2 M(u,u')
        # chi(D^2 M) = D^2 conj(t t'): mit 2t = T_RE + i sqrt3 T_IM
        lre = (wp @ Re.T, wq @ Re.T)                                  # (rational, sqrt3)
        lim = (wp @ Im.T, wq @ Im.T)
        a, b = T_RE[codes][:, None, :], T_IM[codes][:, None, :]
        c, d = T_RE[codes][None, :, :], T_IM[codes][None, :, :]
        # 4 t t' = (a c - 3 b d) + i sqrt3 (a d + b c)
        rre = D * D * (a * c - 3 * b * d); rim = -D * D * (a * d + b * c)
        bad = int(((4 * lre[0] != rre) | (lre[1] != 0) | (lim[0] != 0) | (4 * lim[1] != rim)).any(-1).sum())
        # M(u,u') Idempotent oder 0: exakt in der Liste (2R w = P + Q sqrt3 und D^2 w = wp + wq sqrt3)
        allP, allQ = idem(n, tupel(n))
        menge = {tuple((D * allP[k]).tolist() + (D * allQ[k]).tolist()) for k in range(len(allP))}
        both = np.concatenate([wp, wq], axis=2).reshape(-1, 4 * R)
        out = sum(tuple(row) not in menge for row in both.tolist())
        nullen = int((~both.any(1)).sum())
        kv(f"c5_paare_n{n}", len(codes) ** 2)
        kv(f"c5_produktregel_verletzt_n{n}", bad)
        kv(f"c5_produkt_ausserhalb_n{n}", out)
        kv(f"c5_produkt_null_n{n}", nullen)
        ok &= bad == 0 and out == 0
    urteil("c5", ok)

# ------------------------------------------------------------------ c6
def rank_exact(rows):
    """Rang einer duennen Matrix ueber Q; rows: Liste von dicts {spalte: wert}."""
    piv = {}
    for row in rows:
        row = {k: Fraction(v) for k, v in row.items() if v}
        while row:
            k = max(row)
            if k not in piv:
                inv = 1 / row[k]
                piv[k] = {a: b * inv for a, b in row.items()}
                break
            f = row[k]
            for a, b in piv[k].items():
                v = row.get(a, 0) - f * b
                if v: row[a] = v
                else: row.pop(a, None)
    return len(piv)

def c6():
    head("c6: Ableitungen von O, Kommutant, Kern von HS(6)")
    T8 = fulltable(8)
    L = [T8[a].T.copy() for a in range(8)]          # L_a[z,y] = Koeff. e_z in e_a e_y
    Rm = [T8[:, a].T.copy() for a in range(8)]      # R_a y = y e_a
    br = lambda A, B: A @ B - B @ A
    Ds = [br(L[i], L[j]) + br(L[i], Rm[j]) + br(Rm[i], Rm[j]) for i in range(1, 8) for j in range(i + 1, 8)]
    bad = 0
    for D in Ds:
        for x in range(8):
            for y in range(8):
                lhs = D @ T8[x, y]
                rhs = D[:, x] @ T8[:, y] + D[:, y] @ T8[x]
                bad += int((lhs != rhs).any())
    kv("c6_anzahl_ableitungen", len(Ds)); kv("c6_abw_ableitung_n3", bad)
    dim_g = rank_exact([{k: int(v) for k, v in enumerate(D.ravel()) if v} for D in Ds])
    kv("c6_dim_g2", dim_g)
    ok = bad == 0 and dim_g == 14
    # n = 4: D tensor 1 ist Ableitung des wirklichen Produkts
    T16 = fulltable(16); bad4 = 0
    for D in Ds:
        B = np.kron(np.eye(2, dtype=np.int64), D)
        for x in range(16):
            for y in range(16):
                bad4 += int((B @ T16[x, y] != B[:, x] @ T16[:, y] + B[:, y] @ T16[x]).any())
    kv("c6_abw_ableitung_n4", bad4); ok &= bad4 == 0
    for n in (3, 4, 5, 6):
        t = time.time()
        N = 2 ** n; m = N // 8
        Bs = [np.kron(np.eye(m, dtype=np.int64), D) for D in Ds]
        rows = []
        for B in Bs:
            # (X B - B X)_(p,q) als Linearform in X_(r,s), Spaltenindex r*N+s
            nz_col = [np.nonzero(B[:, q])[0] for q in range(N)]
            nz_row = [np.nonzero(B[p])[0] for p in range(N)]
            for p in range(N):
                for q in range(N):
                    row = {}
                    for s in nz_col[q]: row[p * N + int(s)] = row.get(p * N + int(s), 0) + int(B[s, q])
                    for r in nz_row[p]: row[int(r) * N + q] = row.get(int(r) * N + q, 0) - int(B[p, r])
                    row = {k: v for k, v in row.items() if v}
                    if row: rows.append(row)
        G = np.zeros((N * N, N * N))
        for row in rows:
            idx = np.fromiter(row.keys(), int); val = np.fromiter(row.values(), float)
            G[np.ix_(idx, idx)] += np.outer(val, val)
        ev = np.linalg.eigvalsh(G)
        nul_float = int((np.abs(ev) < 1e-8).sum())
        uniq = {tuple(sorted(r.items())) for r in rows}
        nul_exact = N * N - rank_exact([dict(r) for r in sorted(uniq)])
        kv(f"c6_kommutant_dim_n{n}", nul_exact)
        kv(f"c6_kommutant_dim_gleitkomma_n{n}", nul_float)
        kv(f"c6_kleinster_eigenwert_ueber_null_n{n}", f"{ev[ev > 1e-8].min():.6f}")
        kv(f"c6_zeit_s_n{n}", round(time.time() - t, 1))
        ok &= nul_exact == 2 * m * m and nul_float == 2 * m * m
    # Kern von HS(6)
    T64 = fulltable(64); core = [8 * a for a in range(8)]
    outside = [x for x in range(64) if x not in core]
    closed_bad = int(np.count_nonzero(T64[np.ix_(core, core, outside)]))
    C = T64[np.ix_(core, core, core)]
    assoc = np.einsum('xyk,kzl->xyzl', C, C) - np.einsum('yzk,xkl->xyzl', C, C)
    a1 = assoc + assoc.transpose(1, 0, 2, 3); a2 = assoc + assoc.transpose(0, 2, 1, 3)
    bad1 = int(a1.any(-1).sum()); bad2 = int(a2.any(-1).sum())
    nonassoc = int(assoc.any(-1).sum())
    ann = sum(int(np.count_nonzero(np.kron(np.eye(8, dtype=np.int64), D)[:, core])) for D in Ds)
    kv("c6_kern_dim", len(core))
    kv("c6_kern_abw_abschluss", closed_bad)
    kv("c6_kern_tripel", 512)
    kv("c6_kern_abw_alternativ_links", bad1)
    kv("c6_kern_abw_alternativ_rechts", bad2)
    kv("c6_kern_nicht_assoziative_tripel", nonassoc)
    kv("c6_kern_nicht_annulliert", ann)
    ok &= closed_bad == 0 and bad1 == 0 and bad2 == 0 and ann == 0
    urteil("c6", ok)

if __name__ == "__main__":
    pr(f"k913 (Test H638). Python {sys.version.split()[0]} numpy {np.__version__} sympy {sp.__version__}")
    which = sys.argv[1:] or ["c1", "c2", "c3", "c4", "c5", "c6"]
    for w in which: globals()[w]()
    head("Ende")
    kv("laufzeit_gesamt_s", round(time.time() - T0, 1))
