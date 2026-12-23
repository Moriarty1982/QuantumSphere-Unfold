#!/usr/bin/env python3
"""Gegenlesen 2 (Angriff) zu H642 / v5-r159: numerische Suche nach Gegenbeispielen.
Eigene Verdopplung (a,b)(c,d) = (ac - conj(d) b, da + b conj(c)); nur numpy, Gleitkomma.
Aufruf: python gegenlesen_2_pruefung.py   (Ausgabe: gegenlesen_2_out.txt daneben)"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys, time
from multiprocessing import Pool
import numpy as np

SEED = 1592
NFAIL = 0
LINES = []


def say(s):
    print(s, flush=True)
    LINES.append(s)


def check(name, ok, info=""):
    global NFAIL
    NFAIL += (not ok)
    say(("PASS " if ok else "FAIL ") + name + ("  [" + info + "]" if info else ""))


def conj(x):
    y = -x
    y[..., 0] = x[..., 0]
    return y


def mul(x, y):
    n = x.shape[-1]
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[..., :h], x[..., h:], y[..., :h], y[..., h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))], axis=-1)


def table(n):
    N = 2 ** n
    E = np.eye(N)
    return mul(np.repeat(E[:, None], N, 1), np.repeat(E[None], N, 0))   # C[i,j,k]


C3, C4 = table(3), table(4)
S3H = np.sqrt(3) / 2


def eps(N):
    return np.diag([1.0] * (N // 2) + [-1.0] * (N // 2))


def psi(N):
    """Matrix (Spalten = Bilder) von Browns Abbildung."""
    h = N // 2
    M = np.eye(N)
    for i in range(1, h):
        M[i, i] = M[h + i, h + i] = -0.5
        M[i, h + i] = S3H
        M[h + i, i] = -S3H
    return M


def hom_err(M, C):
    """max |phi(e_i e_j) - phi(e_i)phi(e_j)|, Spaltenkonvention"""
    F = M.T
    return np.abs(C @ F - np.einsum('ia,jb,abk->ijk', F, F, C, optimize=True)).max()


def expm(A):
    s = max(0, int(np.ceil(np.log2(max(np.abs(A).sum(1).max(), 1e-9)))) + 4)
    A = A / 2 ** s
    R = T = np.eye(len(A))
    for k in range(1, 14):
        T = T @ A / k
        R = R + T
    for _ in range(s):
        R = R @ R
    return R


def derivations(C):
    """Nullraum von D(xy) - D(x)y - xD(y), D[k,i] = Koordinate k von D(e_i)."""
    N = len(C)
    G = np.zeros((N * N, N * N))
    I = np.eye(N)
    # Gleichung (i,j,k): sum_m C[i,j,m]D[k,m] - sum_p D[p,i]C[p,j,k] - sum_p D[p,j]C[i,p,k]
    for i in range(N):
        M = np.zeros((N, N, N, N))                       # j,k ; Unbekannte p,q von D[p,q]
        M += np.einsum('jq,kp->jkpq', C[i], I)
        M[:, :, :, i] -= np.einsum('pjk->jkp', C)
        M -= np.einsum('pk,jq->jkpq', C[i], I)
        M = M.reshape(N * N, N * N)
        G += M.T @ M
    w, V = np.linalg.eigh(G)
    dim = int((w < 1e-8).sum())
    return dim, w[dim], V[:, :dim].T.reshape(dim, N, N)


# ---------- Suche nach Automorphismen von A_4 (Levenberg-Marquardt) ----------
IDX = np.arange(16)


def residual(F, C=C4):
    FC = np.tensordot(F, C, axes=(1, 0))                 # i,b,k : e_i-Bild mal e_b
    P = np.einsum('jb,ibk->ijk', F, FC)
    return np.tensordot(C, F, axes=(2, 0)) - P, FC


def jac(F, FC, C=C4):
    CF = np.einsum('jb,qbk->jqk', F, C)                   # e_q * phi(e_j)
    N = 16
    J = np.einsum('ijp,kq->ijkpq', C, np.eye(N))
    for i in range(N):
        J[i, :, :, i, :] -= CF.transpose(0, 2, 1)         # j,k,q
        J[:, i, :, i, :] -= FC.transpose(0, 2, 1)         # i,k,q
    return J.reshape(N ** 3, N, N)


def lm(F, free, maxit=80, tol=1e-12):
    """free: Boolesche Maske 16x16 der freien Eintraege"""
    lam = 1e-2
    R, FC = residual(F)
    c = (R ** 2).sum()
    hist = 0
    for it in range(maxit):
        J = jac(F, FC)[:, free]
        A, g = J.T @ J, J.T @ R.ravel()
        moved = False
        for _ in range(10):
            d = np.linalg.solve(A + lam * np.eye(len(A)), -g)
            Fn = F.copy()
            Fn[free] += d
            Rn, FCn = residual(Fn)
            cn = (Rn ** 2).sum()
            if cn < c:
                rel = (c - cn) / c
                F, R, FC, c = Fn, Rn, FCn, cn
                lam = max(lam / 5, 1e-12)
                moved = True
                break
            lam *= 4
        if not moved or c < tol ** 2:
            break
        hist = hist + 1 if rel < 1e-4 else 0
        if hist >= 3 and c > 1e-3:
            break                                         # lokales Minimum mit Rest > 0
    return F, c


PAIRS = np.array([(i, j) for i in range(1, 16) for j in range(i + 1, 16)])


def lm_orth(F, maxit=150):
    """Dieselbe Zielfunktion auf O(15): F <- expm(S) F, S schief (Lemma .4: jeder Automorphismus ist Isometrie)"""
    lam = 1e-1
    R, FC = residual(F)
    c = (R ** 2).sum()
    a, b = PAIRS.T - 1
    for it in range(maxit):
        T = np.einsum('rpq,sq->rps', jac(F, FC)[:, 1:, 1:], F[1:, 1:], optimize=True)
        J = T[:, a, b] - T[:, b, a]
        A, g = J.T @ J, J.T @ R.ravel()
        moved = False
        for _ in range(8):
            d = np.linalg.solve(A + lam * np.eye(105), -g)
            S = np.zeros((16, 16))
            S[a + 1, b + 1] = d
            S[b + 1, a + 1] = -d
            Fn = expm(S) @ F
            Rn, FCn = residual(Fn)
            cn = (Rn ** 2).sum()
            if cn < c:
                rel = (c - cn) / c
                F, R, FC, c = Fn, Rn, FCn, cn
                lam = max(lam / 5, 1e-12)
                moved = True
                break
            lam *= 4
        if not moved or c < 1e-22 or rel < 1e-6:
            break
    return F, c


def classify(F):
    """Zerlegung gegen die Behauptung; Rueckgabe (e, k, Fehler)"""
    M = F.T
    s = M[8, 8]
    e = 0 if s > 0 else 1
    err = np.abs(M[:, 8] - s * np.eye(16)[8]).max() + abs(abs(s) - 1)
    M0 = np.linalg.matrix_power(eps(16), e) @ M
    best = (9e9, None)
    for k in range(3):
        G = np.linalg.matrix_power(psi(16), (3 - k) % 3) @ M0
        g = G[:8, :8]
        r = max(np.abs(G[:8, 8:]).max(), np.abs(G[8:, :8]).max(), np.abs(G[8:, 8:] - g).max(), hom_err(g, C3))
        if r < best[0]:
            best = (r, k)
    return e, best[1], err + best[0]


def haar(rng, m):
    Q, R = np.linalg.qr(rng.standard_normal((m, m)))
    return Q * np.sign(np.diag(R))


FREE_IM = np.zeros((16, 16), bool)
FREE_IM[1:, 1:] = True
FREE_ALL = np.zeros((16, 16), bool)
FREE_ALL[1:, :] = True                                    # phi(1)=1, Bilder duerfen Realteil haben


def job(a):
    kind, seed, budget = a
    rng = np.random.default_rng(seed)
    t0, out = time.time(), []
    while time.time() - t0 < budget:
        F = np.eye(16)
        free = FREE_IM
        if kind == 'haar':
            F[1:, 1:] = haar(rng, 15)
        elif kind == 'uperp':                             # Startbild von u senkrecht auf u
            Q = haar(rng, 15)
            v = rng.standard_normal(15)
            v[7] = 0
            v /= np.linalg.norm(v)
            w = Q[7] - v
            if np.linalg.norm(w) > 1e-9:
                w /= np.linalg.norm(w)
                Q = Q - 2 * np.outer(Q @ w, w)
            F[1:, 1:] = Q
        elif kind == 'stoer':                             # gestoerter Automorphismus, alles frei (auch Realteil)
            free = FREE_ALL
            M = np.linalg.matrix_power(eps(16), rng.integers(2)) @ np.linalg.matrix_power(psi(16), rng.integers(3)) \
                @ expm(np.tensordot(rng.standard_normal(14), DERS4, 1))
            F = M.T.copy()
            F[1:, :] += rng.uniform(0.05, 0.4) * rng.standard_normal((15, 16))
        elif kind == 'frei':                              # freie Matrix, Start Haar: faellt auf phi(Im)=0 (Rest 15)
            F[1:, 1:] = haar(rng, 15)
        F, c = lm_orth(F) if kind in ('haar', 'uperp') else lm(F, free)
        if c < 1e-18:
            orth = np.abs(F @ F.T - np.eye(16)).max()
            e, k, r = classify(F)
            out.append((1, e, k, r, orth, c))
        else:
            out.append((0, 0, 0, 0, 0, c))
    return kind, out


def job_u(a):
    """phi(u) = cos t u + sin t [p;1] FEST vorgegeben, alles andere frei: kleinster Rest"""
    t, seed, budget = a
    rng = np.random.default_rng(seed)
    t0, best, cnt = time.time(), 9e9, 0
    free = FREE_IM.copy()
    free[8] = False
    ds = DERS4
    while time.time() - t0 < budget:
        # Start: bekannter Automorphismus, gestoert, oder Haar
        F = np.eye(16)
        if cnt % 2:
            F[1:, 1:] = haar(rng, 15)
        else:
            F = expm(np.tensordot(rng.standard_normal(14), ds, 1)).T
            F[1:, 1:] += 0.1 * rng.standard_normal((15, 15))
        F[8] = 0
        F[8, 8] = np.cos(t)
        F[8, 1] = np.sin(t)
        F, c = lm(F, free, maxit=60)
        best = min(best, c)
        cnt += 1
    return t, best, cnt


DERS4 = derivations(C4)[2]


def main():
    T0 = time.time()
    rng = np.random.default_rng(SEED)
    say(f"Saat {SEED}, numpy {np.__version__}")
    say("== 0 Grundlagen ==")
    x, y = rng.standard_normal((2, 200, 8))
    check("F1 zweiseitig (Oktonionen alternativ)", max(np.abs(mul(mul(x, x), y) - mul(x, mul(x, y))).max(),
          np.abs(mul(mul(y, x), x) - mul(y, mul(x, x))).max()) < 1e-11)
    check("eps, psi Automorphismen von A_4", max(hom_err(eps(16), C4), hom_err(psi(16), C4)) < 1e-12)

    say("== 1 Derivationen ==")
    ders = {}
    for n in (3, 4, 5):
        C = table(n)
        d, gap, D = derivations(C)
        ders[n] = D
        N = 2 ** n
        ok = d == 14
        info = f"dim {d}, naechster Eigenwert {gap:.3f}"
        if n > 3:
            h = N // 2
            ku = np.abs(D[:, :, h]).max()
            bl = max(np.abs(D[:, :h, h:]).max(), np.abs(D[:, h:, :h]).max(), np.abs(D[:, :h, :h] - D[:, h:, h:]).max())
            ok &= ku < 1e-9 and bl < 1e-9
            info += f", |D(u)| {ku:.1e}, Abweichung von D+D {bl:.1e}"
        check(f"Derivationen von A_{n}", ok, info)

    say("== 2 Suche nach Automorphismen von A_4 ==")
    F = np.eye(16) + 0.1 * rng.standard_normal((16, 16))  # Jacobi-Kontrolle
    R0, FC = residual(F)
    dF = 1e-6 * rng.standard_normal((16, 16))
    num = (residual(F + dF)[0] - residual(F - dF)[0]).ravel() / 2
    check("Jacobi-Matrix gegen Differenzenquotient", np.abs(num - jac(F, FC).reshape(4096, 256) @ dF.ravel()).max() < 1e-12)
    jobs = [('haar', SEED + i, 90) for i in range(4)] + [('uperp', SEED + 10 + i, 40) for i in range(4)] + \
           [('stoer', SEED + 20 + i, 20) for i in range(4)] + \
           [('frei', SEED + 30 + i, 10) for i in range(4)]
    with Pool(4) as p:
        res = p.map(job, jobs, chunksize=1)
        ang = p.map(job_u, [(np.deg2rad(g), SEED + 40 + g, 6) for g in (0, 2, 5, 10, 20, 30, 45, 60, 75, 90, 120, 150)], chunksize=1)
    for kind in ('haar', 'uperp', 'stoer', 'frei'):
        o = [r for k, l in res if k == kind for r in l]
        if kind == 'frei':
            say(f"     ohne Isometriezwang aus Haar-Start: {len(o)} Starts, {sum(r[0] for r in o)} Loesungen, kleinster Rest "
                f"{min(r[5] for r in o):.4g} (15 = Nullabbildung auf Im); als Suche unbrauchbar, keine Pruefung")
            continue
        s = [r for r in o if r[0]]
        cls = {}
        for r in s:
            cls[(r[1], r[2])] = cls.get((r[1], r[2]), 0) + 1
        bad = [r for r in s if r[3] > 1e-6]
        nb = min([r[5] for r in o if not r[0]], default=float('nan'))
        check(f"Start '{kind}': alle Loesungen von der behaupteten Form", len(s) > 0 and not bad,
              f"{len(o)} Starts, {len(s)} Loesungen, Verletzungen {len(bad)}, groesste Abweichung "
              f"{max([r[3] for r in s], default=-1):.1e}, Isometriefehler {max([r[4] for r in s], default=-1):.1e}, "
              f"kleinster Rest der Nicht-Loesungen {nb:.3g}")
        say(f"     (e,k)-Verteilung: {dict(sorted(cls.items()))}")
    say("  phi(u) = cos t u + sin t e_1 fest vorgegeben, kleinster gefundener Rest:")
    for t, b, c in ang:
        say(f"     t = {np.rad2deg(t):5.0f} Grad: {b:.4g}  ({c} Starts)")
    check("Rest 0 nur bei t = 0", ang[0][1] < 1e-18 and min(b for t, b, c in ang[1:]) > 1e-6)

    say("== 3 Lemma .5: alternative Elemente ==")
    def alt(X, N):                                        # |L_X^2 + |X|^2|, X imaginaer
        E = np.eye(N)
        L = mul(np.broadcast_to(X, (N, N)), E)
        return np.abs(L @ L + (X @ X) * E).max()
    m = 0
    for n in (3, 4, 5):
        h = 2 ** n
        for _ in range(100):
            Y = rng.standard_normal(2 * h); Y[0] = Y[h] = 0
            b = rng.standard_normal()
            X = Y.copy(); X[h] = b
            z = rng.standard_normal(2 * h)
            aX = mul(X, mul(X, z)) - mul(mul(X, X), z)
            aY = mul(Y, mul(Y, z)) - mul(mul(Y, Y), z)
            m = max(m, np.abs(aX - aY).max())
    check("Lemma .5(a): Alternator unabhaengig von beta, n=3,4,5", m < 1e-9, f"{m:.1e}")
    # unabhaengig gesuchte alternative Elemente (Gauss-Newton), dann Form pruefen
    for n, tries in ((3, 200), (4, 200)):
        h = 2 ** n; N = 2 * h
        C = table(n + 1)
        found = viol = 0; wmax = 0; nob = 0
        for _ in range(tries):
            X = rng.standard_normal(N); X[0] = 0
            X /= np.linalg.norm(X)
            for it in range(60):
                L = np.tensordot(X, C, 1)                 # Zeile b: X e_b
                R = np.append((L @ L + (X @ X) * np.eye(N)).ravel(), X @ X - 1)
                if np.abs(R).max() < 1e-13:
                    break
                J = np.array([np.append((C[i] @ L + L @ C[i] + 2 * X[i] * np.eye(N)).ravel(), 2 * X[i]) for i in range(1, N)])
                # gedaempfter Schritt
                g = J @ R
                X[1:] -= np.linalg.solve(J @ J.T + 1e-3 * min(1, np.abs(R).max()) * np.eye(N - 1), g)
            if np.abs(R).max() < 1e-10:
                found += 1
                nob += abs(X[h]) > 1e-3
                U, s, V = np.linalg.svd(np.stack([X[1:h], X[h + 1:]]))
                p = np.append(0, V[0])
                w = s[1] + (alt(p, h) if s[0] > 1e-6 else 0)
                wmax = max(wmax, w)
                viol += w > 1e-5
        check(f"Lemma .5(b): gesuchte alternative Elemente von A_{n+1} haben die Form [p;z]+beta u, p alternativ",
              found > 20 and viol == 0, f"{found} gefunden (davon {nob} mit beta != 0), Verletzungen {viol}, max {wmax:.1e}")

    say("== 4 Lemma .6: Menge N ==")
    bad = 0; mn = 9e9
    for n in (3, 4, 5):
        h = 2 ** n
        for it in range(100):
            if n == 3:
                p = np.append(0, rng.standard_normal(7))
            else:                                         # alternatives p, rekursiv
                p = np.append(0, rng.standard_normal(7))
                for _ in range(n - 3):
                    z = rng.standard_normal(2); p = np.concatenate([z[0] * p, z[1] * p]); p[len(p) // 2] += rng.standard_normal()
            z = rng.standard_normal(2)
            if it % 4 == 0: z[1] = 0
            if it % 4 == 1: z[0] = 0
            if it % 8 == 2: p = np.eye(h)[1].copy()       # p parallel e_1
            X = np.concatenate([z[0] * p, z[1] * p]); X[h] = rng.standard_normal()
            q = np.eye(h)[1]
            if abs(p[1]) > 0.999 * np.linalg.norm(p): q = np.eye(h)[2]
            y = np.concatenate([q, 0 * q]) if z[1] else np.concatenate([0 * q, q])
            uu = np.zeros(2 * h); uu[h] = rng.standard_normal()
            bad += alt(X, 2 * h) > 1e-8 * (1 + X @ X) or alt(y, 2 * h) > 1e-9 or alt(X + uu, 2 * h) > 1e-8 * (1 + X @ X)
            mn = min(mn, alt(X + y, 2 * h) / (1 + X @ X))
    check("Lemma .6: x+y nie alternativ, x+beta u immer, n=3,4,5", bad == 0 and mn > 1e-6, f"kleinster Alternator {mn:.1e}")

    say("== 5 Lemma .8 ==")
    m = 0; nz = 9e9
    for _ in range(500):
        p1, p2 = rng.standard_normal((2, 7)); a = rng.uniform(0, np.pi)
        r1, r2 = rng.standard_normal(2)
        M = np.outer([r1 * np.cos(a), r1 * np.sin(a)], p1) + np.outer([r2 * np.cos(a), r2 * np.sin(a)], p2)
        m = max(m, np.linalg.svd(M)[1][1])                # reelles Verhaeltnis -> Rang 1
        z1, z2 = rng.standard_normal((2, 2))
        s = np.linalg.svd(np.outer(z1, p1) + np.outer(z2, p2))[1][1]
        det = abs(z1[0] * z2[1] - z1[1] * z2[0])
        gram = np.sqrt(max((p1 @ p1) * (p2 @ p2) - (p1 @ p2) ** 2, 0))
        s1 = np.linalg.svd(np.outer(z1, p1) + np.outer(z2, p2))[1][0]
        nz = min(nz, 1 - abs(s * s1 - det * gram) / (1 + det * gram))
    check("Claim: Produkt der Singulaerwerte = |det(z1,z2)| * Flaeche(p1,p2); Rang 1 <=> z1/z2 reell", m < 1e-12 and nz > 1 - 1e-10)
    # .8 fuer n = 3: u' = e_4 in O, p+u' immer alternativ, phi erhaelt {[p;z]}: Phase aus .8 direkt
    mm = 0
    for _ in range(200):
        k = rng.integers(3)
        g = expm(np.tensordot(rng.standard_normal(14), ders[3], 1))
        Phi = np.linalg.matrix_power(psi(16), k) @ np.kron(np.eye(2), g)
        p = np.append(0, rng.standard_normal(7)); up = np.eye(8)[4]
        for v in (p, up, p + up):
            im = Phi @ np.append(v, np.zeros(8))
            mm = max(mm, np.linalg.svd(im.reshape(2, 8))[1][1])
        A = (Phi @ np.append(p, np.zeros(8))).reshape(2, 8); B = (Phi @ np.append(up, np.zeros(8))).reshape(2, 8)
        zA, zB = np.linalg.svd(A)[0][:, 0], np.linalg.svd(B)[0][:, 0]
        mm = max(mm, abs(zA[0] * zB[1] - zA[1] * zB[0]))
        mm = max(mm, alt(np.append(p + up, np.zeros(8)), 16))
    check("Lemma .8 gilt woertlich auch fuer n=3 (u'=e_4, p+u' in A_3 = Im O)", mm < 1e-10, f"{mm:.1e}")
    # lineare Fassung: komplex-lineare M=A+Bu auf O_im x C_u, die Rang 1 erhalten => M = g z0 (Stichprobe: generisch verletzt)
    viol = 0
    for _ in range(200):
        A, B = haar(rng, 7), haar(rng, 7)
        p = rng.standard_normal(7)
        viol += np.linalg.svd(np.stack([A @ p, B @ p]))[1][1] > 1e-6
    say(f"     Kontrolle: allgemeine komplex-lineare Abbildung verletzt die Rang-1-Bedingung in {viol} von 200 Faellen")

    say("== 6 Lemma .9 (Oktonionen) ==")
    def im(k=300): return np.concatenate([np.zeros((k, 1)), rng.standard_normal((k, 7))], 1)
    ip = lambda a, b: (a * b).sum(-1, keepdims=True)
    wedge = lambda a, b: (mul(a, b) - mul(b, a)) / 2
    p, q, r = im(), im(), im()
    e1 = np.zeros((300, 8)); e1[:, 0] = 1
    qo = q - ip(p, q) / ip(p, p) * p
    er = [np.abs(mul(p, mul(p, q)) + ip(p, p) * q).max(), np.abs(mul(mul(q, p), p) + ip(p, p) * q).max(),
          np.abs(ip(mul(p, qo), mul(p, qo)) - ip(p, p) * ip(qo, qo)).max()]
    check("(a)", max(er) < 1e-10)
    v = mul(p, qo)
    check("(b)", max(np.abs(v[:, 0]).max(), np.abs(ip(v, p)).max(), np.abs(ip(v, qo)).max(), np.abs(v - wedge(p, qo)).max()) < 1e-10)
    check("(c)", np.abs(mul(p, mul(q, r)) + mul(q, mul(p, r)) + 2 * ip(p, q) * r).max() < 1e-10)
    check("(d)", np.abs(wedge(p, wedge(p, q)) + ip(p, p) * q - ip(p, q) * p).max() < 1e-10)
    nrm = lambda a: a / np.sqrt(ip(a, a))
    x = nrm(p); y = nrm(q - ip(q, x) * x); z = mul(x, y)
    w = r - ip(r, x) * x - ip(r, y) * y - ip(r, z) * z; w = nrm(w)
    xw, yw, zw = mul(x, w), mul(y, w), mul(z, w)
    B = np.stack([x, y, z, w, xw, yw, zw], 1)
    er = [np.abs(np.einsum('kia,kja->kij', B, B) - np.eye(7)).max(), np.abs(B[:, :, 0]).max(), np.abs(mul(y, z) - x).max(),
          np.abs(mul(z, x) - y).max(), np.abs(mul(xw, yw) + z).max(), np.abs(mul(yw, zw) + x).max(), np.abs(mul(zw, xw) + y).max()]
    check("(e)", max(er) < 1e-10)

    say("== 7 Lemma .10 ==")
    # Schritt 1-3: Phasenloesungen direkt: Diagonal-tau mit Winkeln a_i, Regel a_i+a_j+a_ij = 0 mod 2pi auf Im O
    # Gitter: Winkel in Vielfachen von 2pi/12 fuer x,y,w; Rest folgt aus (1); alle Loesungen haben lambda^2 = kappa
    sols = 0; bad = 0
    trip = [(i, j, i ^ j) for i in range(1, 8) for j in range(i + 1, 8)]
    for a in range(12):
        for b in range(12):
            for c in range(12):
                t = {1: a, 2: b, 4: c}
                t[3] = -a - b; t[5] = -a - c; t[6] = -b - c; t[7] = -t[3] - c
                if all((t[i] + t[j] + t[k]) % 12 == 0 for i, j, k in trip):
                    sols += 1
                    ks = {(2 * v) % 12 for v in t.values()}
                    bad += len(ks) != 1 or (3 * list(ks)[0]) % 12 != 0
    check("Schritt 3: alle Eigenwert-Muster (12. Einheitswurzeln) haben lambda^2 = kappa, kappa^3 = 1", bad == 0 and sols == 24, f"{sols} Muster = 3*8")
    mx = 0
    for _ in range(50):
        k = int(rng.integers(3))
        g = expm(np.tensordot(rng.standard_normal(14), ders[3], 1))
        Phi = np.linalg.matrix_power(psi(16), k) @ np.kron(np.eye(2), g)
        tau = eps(16) @ Phi @ eps(16) @ np.linalg.inv(Phi)
        mx = max(mx, np.abs(tau - np.linalg.matrix_power(psi(16), k)).max(), hom_err(Phi, C4))
    check("tau = eps phi eps phi^-1 fuer psi^k(g+g) ist psi^k (skalar)", mx < 1e-9)
    # Drei-mal-vier-Gradierung E+ = Im H, E- = H l, zufaellig gedreht
    Pp = np.diag([0, 1, 1, 1, 0, 0, 0, 0.]); Pm = np.diag([0, 0, 0, 0, 1, 1, 1, 1.])
    e2 = e5 = e6 = 0; nz = 9e9; e2b = 0
    for _ in range(20):
        g = expm(np.tensordot(rng.standard_normal(14), ders[3], 1))
        pp, pm = g @ Pp @ g.T, g @ Pm @ g.T
        X, Y = im(), im()
        Xp, Xm, Yp, Ym = X @ pp, X @ pm, Y @ pp, Y @ pm
        e2b = max(e2b, np.abs(wedge(Xp, Yp) @ pm).max(), np.abs(wedge(Xm, Ym) @ pm).max(), np.abs(wedge(Xp, Ym) @ pp).max())
        star = lambda A, B: (lambda Ap, Am, Bp, Bm: wedge(Ap, Bp) - wedge(Am, Bm) - wedge(Ap, Bm) - wedge(Am, Bp))(A @ pp, A @ pm, B @ pp, B @ pm)
        lift = lambda A: np.concatenate([A @ pp, A @ pm], 1)
        full = mul(lift(X), lift(Y))
        soll = lift(star(X, Y)); soll[:, 0] -= ip(X, Y)[:, 0]
        e5 = max(e5, np.abs(full - soll).max())
        d = star(X, star(X, Ym)) - wedge(X, wedge(X, Ym))
        e6 = max(e6, np.abs(d + 2 * wedge(Xp, wedge(Xm, Ym))).max())
        nz = min(nz, np.abs(wedge(Xp, wedge(Xm, Ym))).max())
    check("(2) fuer echte Gradierung Im H + H l", e2b < 1e-9)
    check("Schritt 5: Produktformel fuer star in A_4", e5 < 1e-9, f"{e5:.1e}")
    check("Schritt 5: X*(X*Y) - X^(X^Y) = -2 X+^(X-^Y) fuer Y in E-", e6 < 1e-8, f"{e6:.1e}")
    check("(6) ist fuer Im H + H l verletzt (Widerspruch echt)", nz > 1e-2, f"Groesse {nz:.2f}")
    # Existenz orthogonaler g mit (4) fuer diese Gradierung: Kleinste-Quadrate-Suche
    def res4(G):
        FX = np.eye(8)[1:] @ G.T
        a = np.repeat(FX[:, None], 7, 1); b = np.repeat(FX[None], 7, 0)
        E = np.eye(8)[1:]
        w0 = wedge(np.repeat(E[:, None], 7, 1), np.repeat(E[None], 7, 0)) @ G.T
        ap, am, bp, bm = a @ Pp, a @ Pm, b @ Pp, b @ Pm
        return (w0 - (wedge(ap, bp) - wedge(am, bm) - wedge(ap, bm) - wedge(am, bp))).ravel()
    best = 9e9
    for _ in range(40):
        G = np.zeros((8, 8)); G[1:, 1:] = haar(rng, 7); lam = 1e-1
        # auf SO(7)/O(7): G <- expm(S) G
        gen = []
        for i in range(1, 8):
            for j in range(i + 1, 8):
                S = np.zeros((8, 8)); S[i, j] = 1; S[j, i] = -1; gen.append(S)
        gen = np.array(gen)
        R = res4(G); c = R @ R
        for it in range(40):
            J = np.array([(res4(G + 1e-6 * S @ G) - res4(G - 1e-6 * S @ G)) / 2e-6 for S in gen])
            d = np.linalg.solve(J @ J.T + lam * np.eye(21), -J @ R)
            Gn = expm(np.tensordot(d, gen, 1)) @ G; Rn = res4(Gn); cn = Rn @ Rn
            if cn < c:
                done = c - cn < 1e-7 * c; G, R, c = Gn, Rn, cn; lam /= 5
                if done: break
            else:
                lam *= 5
                if lam > 1e6: break
        best = min(best, c)
    check("kein orthogonales g mit (4) fuer Im H + H l gefunden", best > 1e-3, f"kleinster Rest {best:.3f} aus 40 Starts")

    say("== 8 Lemma .7 und (A) ==")
    mx = 0; bad = 0
    for _ in range(100):
        e, k = int(rng.integers(2)), int(rng.integers(3))
        g = expm(np.tensordot(rng.standard_normal(14), ders[3], 1))
        L = np.kron(np.eye(2), g)
        E, Q = np.linalg.matrix_power(eps(16), e), np.linalg.matrix_power(psi(16), k)
        M = E @ Q @ L
        mx = max(mx, np.abs(E @ L - L @ E).max(), np.abs(Q @ L - L @ Q).max())
        ee, kk, r = classify(M.T)
        bad += (ee, kk) != (e, k); mx = max(mx, r)
    check("Zerlegung liefert (e,k,g) eindeutig zurueck, Hebungen vertauschen mit eps, psi", bad == 0 and mx < 1e-9, f"{mx:.1e}")
    say(f"Gesamt: {NFAIL} FAIL, Laufzeit {time.time() - T0:.0f} s")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gegenlesen_2_out.txt"), "w") as f:
        f.write("\n".join(LINES) + "\n")
    return NFAIL


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
