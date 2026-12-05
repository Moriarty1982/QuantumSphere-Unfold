"""k706 (Test H476): Ist "groesste G-Ladung je Grad" der lichtartige Rand der Ebene (1, J)?
Vorab: Vorab_H476.md. Wandprodukt wie k704/k705 (alle Waende -1). Aufruf aus diesem Ordner:
python3 k706_lichtrand_h476.py > k706_out.txt"""
import os, sys
import numpy as np
import sympy as sp
# gleiche Bausteine wie H475: Definitionen aus k705 bis vor analyse() laden (k705 hat keinen main-Schutz)
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nur_kern_zaehlt_h475', 'k705_nur_kern_h475.py')).read()
exec(_src.split('def analyse(')[0])

TOL = 1e-8


def lie_fun(xs, A):
    Ax = [sum(A[i, j] * xs[j] for j in range(len(xs))) for i in range(len(xs))]
    return lambda f: sum(sp.diff(f, xs[i]) * Ax[i] for i in range(len(xs)))


def sub_fun(xs, A):
    Ax = [sum(A[i, j] * xs[j] for j in range(len(xs))) for i in range(len(xs))]
    rep = dict(zip(xs, Ax))
    return lambda f: f.xreplace(rep)


def restrict(Op, Hb):
    """Operator auf Monomen -> Matrix auf Basis Hb (Spalten)."""
    X, *_ = np.linalg.lstsq(Hb, Op @ Hb, rcond=None)
    assert np.abs(Hb @ X - Op @ Hb).max() < 1e-7, "H_k nicht invariant"
    return X


def eigspace(X, val):
    return nullspace(X - val * np.eye(X.shape[0]))


def same_space(A, B):
    if A.shape[1] != B.shape[1]:
        return False
    return np.linalg.matrix_rank(np.hstack([A, B]), tol=1e-7) == A.shape[1]


def analyse(n, kmax):
    L, R, Der, Stab = algebra(n)
    G = -0.5 * L - R; J = np.linalg.inv(L) @ R; Cm = np.diag([1.0] * (n // 2) + [-1.0] * (n // 2)); JB = L @ Cm
    e = n // 2
    kern = [0, e]
    print(f"\n=== n = {n}: J diagonal: {np.allclose(J, np.diag(np.diag(J)))}, diag J = {np.diag(J).astype(int).tolist()}, Kern-Indizes {kern}")
    print(f"  G = -L(e)(1/2 + J): {np.abs(G + L @ (0.5 * np.eye(n) + J)).max():.0e};  J_B J J_B^-1 = {'+J' if np.allclose(JB@J@np.linalg.inv(JB), J) else ('-J' if np.allclose(JB@J@np.linalg.inv(JB), -J) else 'weder')}"
          f";  J_B bildet Kern auf {'Kern' if np.allclose((JB[:, kern])[[i for i in range(n) if i not in kern]], 0) else 'nicht Kern'} ab")
    rows = []
    for k in range(1, kmax + 1):
        xs, mons = poly_space(n, k)
        xs2, mons2 = poly_space(n, k - 2) if k >= 2 else (xs, [])
        lap = (lambda f: sum(sp.diff(f, v, 2) for v in xs))
        Hb = nullspace(op_matrix(xs, mons, mons2, lap)) if k >= 2 else np.eye(len(mons))
        # D_J = (Euler Kern) - (Euler Richtungen) laesst H_k NICHT invariant (Abweichung von der Vorab-Notiz, siehe Ergebnis).
        # Stattdessen Zerlegung H_k = sum H_a(Kern) x H_b(Richtungen) x Radialfaktor ueber die Casimire von O(2) x O(n-2);
        # J-Grad lambda = a - b, Spur k.
        dirs = [i for i in range(n) if i not in kern]
        def rot(i, j):
            A = np.zeros((n, n)); A[i, j] = 1; A[j, i] = -1; return A
        CK = restrict(op_matrix(xs, mons, mons, (lambda f, F=lie_fun(xs, rot(*kern)): F(F(f)))), Hb)  # = -a^2
        CD = sum(restrict(op_matrix(xs, mons, mons, (lambda f, F=lie_fun(xs, rot(i, j)): F(F(f)))), Hb)
                 for ii, i in enumerate(dirs) for j in dirs[ii + 1:])  # = -b(b+n-4)
        ev_a = np.sqrt(np.maximum(-np.linalg.eigvals(CK).real, 0))
        CKd = -CK
        # gemeinsame Eigenbasis: CK und CD vertauschen; lambda-Operator ueber Eigenwerte
        w, V = np.linalg.eig(CKd + 1e-3 * np.pi * (-CD))
        Vi = np.linalg.inv(V)
        av = np.round(np.real(np.diag(Vi @ CKd @ V)), 6); bv = np.real(np.diag(Vi @ (-CD) @ V))
        a_ = np.round(np.sqrt(np.maximum(av, 0)), 6)
        b_ = np.round((-(n - 4) + np.sqrt((n - 4) ** 2 + 4 * np.maximum(bv, 0))) / 2, 6)
        DJ = np.real(V @ np.diag(a_ - b_) @ Vi)
        DG = restrict(op_matrix(xs, mons, mons, lie_fun(xs, G)), Hb)
        SJB = restrict(op_matrix(xs, mons, mons, sub_fun(xs, np.linalg.inv(JB))), Hb)
        lam = np.round(a_ - b_, 6)
        vals = sorted(set(lam.tolist()), reverse=True)
        dims = {int(v): int((lam == v).sum()) for v in vals}
        # Kern-Raum
        kmons = [j for j, m in enumerate(mons) if m.free_symbols <= {xs[i] for i in kern}]
        Kb = np.linalg.lstsq(Hb, np.eye(len(mons))[:, kmons], rcond=None)[0]
        Kb = Kb[:, np.abs(Hb @ Kb - np.eye(len(mons))[:, kmons]).max(axis=0) < 1e-7]
        Kb = Kb @ nullspace(np.zeros((0, Kb.shape[1]))) if Kb.size else Kb
        # harmonische Kern-Polynome: Schnitt Hb mit Kern-Monomen
        Mk = np.eye(len(mons))[:, kmons]
        inter = nullspace(np.hstack([Hb, -Mk]))[:Hb.shape[1]]
        Kspace = nullspace(np.zeros((0, 1))) if inter.size == 0 else inter
        Vp = eigspace(DJ, k); Vm = eigspace(DJ, -k)
        # |q|: DG antisymmetrisch reell, Eigenwerte i q
        qs = np.round(np.abs(np.linalg.eigvals(DG).imag), 6)
        qmax = qs.max()
        Q2 = DG @ DG
        Vq = eigspace(Q2, -qmax**2)
        # Ladungen auf der Richtungsseite
        qm = sorted(set(np.round(np.abs(np.linalg.eigvals(Vm.T @ DG @ Vm @ np.linalg.inv(Vm.T @ Vm)).imag), 6).tolist())) if Vm.shape[1] else []
        # J_B: bildet lambda=+k auf welchen Raum ab?
        img = SJB @ Vp
        jb_pp = same_space(img, Vp); jb_pm = Vm.shape[1] == Vp.shape[1] and same_space(img, Vm)
        Kmode = {int(v): 2 / 3 - (k * k - v * v) / (3 * k * k) for v in vals}
        # Ordnung: max |q| je lambda
        qmax_l = {}
        for v in vals:
            V = eigspace(DJ, v)
            M = np.linalg.lstsq(V, DG @ V, rcond=None)[0]
            qmax_l[int(v)] = float(np.round(np.abs(np.linalg.eigvals(M).imag).max(), 6))
        ab = {}
        for x, y in zip(a_, b_):
            ab[(int(round(x)), int(round(y)))] = ab.get((int(round(x)), int(round(y))), 0) + 1
        print(f"  k={k}: dim H_k={Hb.shape[1]}, (a,b):dim {dict(sorted(ab.items(), reverse=True))}, lambda:dim {dims}")
        print(f"       Rand +k: dim {Vp.shape[1]}, = Kern-Raum: {same_space(Vp, Kspace)};  Rand -k: dim {Vm.shape[1]}, |q| dort {qm}")
        print(f"       max|q| = {qmax} (= 3k/2: {abs(qmax-1.5*k)<1e-9}), Raum max|q| = Rand +k: {same_space(Vq, Vp)};  J_B: Rand +k -> +k {jb_pp}, -> -k {jb_pm}")
        print(f"       K(k,lambda) = 2/3 - N/(3k^2): {{{', '.join(f'{l}: {Kmode[l]:.4f}' for l in Kmode)}}};  max|q| je lambda: {qmax_l}")
        rows.append((k, Vp.shape[1], Vm.shape[1]))
    print(f"  (b) Gewicht konstant 2? Rand +k: {[r[1] for r in rows]}, Rand -k: {[r[2] for r in rows]}")
    return rows


if __name__ == '__main__':
    print('=' * 100)
    print('H476 (k706)  Hoechstgewicht je Grad als lichtartiger Rand der Ebene (1, J)')
    print('=' * 100)
    analyse(4, 5)
    analyse(8, 3)
    print('\nEnde k706.')
