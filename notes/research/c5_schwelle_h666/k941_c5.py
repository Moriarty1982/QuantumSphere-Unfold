#!/usr/bin/env python3
# H666 / k941: C5 — Detektorschwelle vs exaktes Nullwerden.
# Vorab: Vorab_H666_C5.md (Commit 31c056c2, vor dieser Rechnung).
# Modi: all | mc | exc | mp
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_MODE = sys.argv[1] if len(sys.argv) > 1 else 'all'
K937 = os.path.join(HERE, '..', 'satz7_tangential_h662')
sys.path.insert(0, K937)
sys.argv = ['k937', 'none']
import k937_satz7 as k

OUT = os.environ.get('K941_OUT', os.path.join(HERE, 'k941_out.txt'))
DAT = os.path.join(HERE, 'k941_daten.json')

dop853, TimeUp = k.dop853, k.TimeUp
T_, LAM, MU, GAM, KAP = k.T_, k.LAM, k.MU, k.GAM, k.KAP

def pl(s):
    print(s)
    with open(OUT, 'a', encoding='utf-8') as f:
        f.write(s + '\n')

C2 = np.array([[1, 0], [0, -1]], complex)
M2 = -np.array([[0, 1], [1, 0]], complex)
UT_TRANS = np.array([[1.0], [1j]], complex) / np.sqrt(2)
UT_TANG = np.array([[1.0], [1.0]], complex) / np.sqrt(2)
V = np.array([[0.7], [0.3 + 0.2j]], complex)
H0 = np.diag([0.3, -0.2]).astype(complex)
DELTAS = [0.3, 0.1, 0.03, 0.01, 3e-3, 1e-3]
EPS = [1e-1, 1e-2, 1e-4, 1e-6, 1e-8]
N_STARTS = 64

def J_of(u):
    return float(np.real(np.vdot(u, C2 @ u)))

def rand_start(rng):
    while True:
        z = rng.standard_normal((2, 1)) + 1j*rng.standard_normal((2, 1))
        u = z / np.sqrt(np.real(np.vdot(z, z)))
        if J_of(u) > 0.05:
            break
    A = rng.standard_normal((2, 2)) + 1j*rng.standard_normal((2, 2))
    H = 0.1*(A + A.conj().T)/2
    B = rng.standard_normal((2, 2)) + 1j*rng.standard_normal((2, 2))
    P = 0.1*(B + B.conj().T)/2
    return u, H, P

def run_S(s, u, H, P, taus, wall=45.0):
    q = 1 + 2*s/3
    sy = k.SysS7(M2, C2, q)
    tau0 = taus[0]
    z0 = np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(),
                         P.real.ravel(), P.imag.ravel()])
    t0 = T_ - tau0
    tpts = [T_ - tau for tau in taus]
    Js = {}
    try:
        W, ok, sec = k.lauf_pts(sy.S_rhs, t0, tpts, z0, rtol=1e-9, wall=wall)
        n = sy.n; a2 = n*1
        for tau, t in zip(taus, tpts):
            if t in W:
                zz = W[t]
                uS = (zz[:a2] + 1j*zz[a2:2*a2]).reshape(n, 1)
                Js[tau] = J_of(uS)
    except TimeUp:
        pass
    return Js

def main():
    mode = _MODE
    if mode == 'all':
        open(OUT, 'w', encoding='utf-8').close()
        pl('H666 / k941: C5 Detektorschwelle vs exaktes Nullwerden. Vorab 31c056c2.')
    D = {}
    if os.path.exists(DAT) and mode != 'all':
        try: D = json.load(open(DAT, encoding='utf-8'))
        except Exception: D = {}

    if mode in ('all', 'mc'):
        pl('\n##### H666a: Monte-Carlo N=64 (Saat 666), min-J-Verteilung und Anteil je Schwelle #####')
        rng = np.random.default_rng(666)
        mins = []
        for i in range(N_STARTS):
            s = (-1, 0, 1)[i % 3]
            u, H, P = rand_start(rng)
            Js = run_S(s, u, H, P, [0.02, 0.01, 3e-3, 1e-3])
            mj = min(Js.values()) if Js else None
            mins.append(mj)
            if i < 8 or (mj is not None and mj < 0.1):
                pl(f'start {i:02d} s={s:+d}: minJ={mj if mj is None else format(mj, ".6e")}')
        vals = [m for m in mins if m is not None]
        anteile = {e: sum(1 for m in vals if m < e) for e in EPS}
        D['mc'] = dict(N=N_STARTS, n_reached=len(vals), minJ_min=min(vals), median=float(np.median(vals)),
                       anteil_je_eps={f'{e:g}': a for e, a in anteile.items()}, alle_minJ=[None if m is None else m for m in mins])
        pl(f'Monte-Carlo: N={N_STARTS}, erreicht={len(vals)}, min(minJ)={min(vals):.4e}, Median={np.median(vals):.4e}')
        pl('Anteil minJ < eps: ' + ', '.join(f'eps={e:g}: {a}/{len(vals)}' for e, a in anteile.items()))
        json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
                  default=lambda o: float(o) if isinstance(o, np.floating) else str(o))

    if mode in ('all', 'exc'):
        pl('\n##### H666b/c: gestörte Ausnahmen (trans/tang), min J(delta) bis tau=1e-4 #####')
        res = {}
        for family, uT in (('trans', UT_TRANS), ('tang', UT_TANG)):
            for s in (-1, 0, 1):
                mins = {}
                for delta in DELTAS:
                    u0 = uT + delta*V
                    u0 = u0 / np.sqrt(np.real(np.vdot(u0, u0)))
                    Js = run_S(s, u0, delta*H0, delta*GAM*(uT @ uT.conj().T), [0.02, 0.01, 3e-3, 1e-3, 3e-4, 1e-4], wall=60.0)
                    mins[delta] = min(Js.values()) if Js else None
                pos = [(d, m) for d, m in mins.items() if m is not None]
                unter = {e: [d for d, m in pos if m < e] for e in (1e-6, 1e-8)}
                key = f'{family}_s{s:+d}'
                res[key] = dict(minJ={f'{d:g}': m for d, m in mins.items()},
                                unter_eps={f'{e:g}': v for e, v in unter.items()})
                pl(f'{key}: minJ=' + ', '.join(f'{d:g}:{m:.3e}' if m is not None else f'{d:g}:--' for d, m in mins.items()) +
                   f' | unter eps 1e-6: {unter[1e-6]}, 1e-8: {unter[1e-8]}')
        D['exc'] = res
        json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
                  default=lambda o: float(o) if isinstance(o, np.floating) else str(o))

    if mode in ('all', 'mp'):
        pl('\n##### Kontrolle: mpmath 30 Stellen — 2 MC-Starts (i=0,1) + 1 trans delta=0.01 #####')
        try:
            rng = np.random.default_rng(666)
            starts = [rand_start(rng) for _ in range(N_STARTS)]
            out = {}
            for i in (0, 1):
                u, H, P = starts[i]
                out[f'mc{i}'] = mpmath_run(u, H, P, [0.02, 0.01, 3e-3, 1e-3])
            u0 = UT_TRANS + 0.01*V
            u0 = u0 / np.sqrt(np.real(np.vdot(u0, u0)))
            out['trans_d001'] = mpmath_run(u0, 0.01*H0, 0.01*GAM*(UT_TRANS @ UT_TRANS.conj().T), [0.02, 0.01, 3e-3, 1e-3, 3e-4, 1e-4])
            D['mp'] = out
            for kk, vv in out.items():
                pl(f'  mp {kk}: minJ = {vv}')
        except Exception as e:
            pl(f'  mpmath fehlgeschlagen: {e}')
            D['mp'] = None

    json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
              default=lambda o: float(o) if isinstance(o, np.floating) else str(o))
    pl('Fertig (Modus ' + mode + ').')


def mpmath_run(u, H, P, taus):
    import mpmath as mp
    mp.mp.dps = 30
    sx = [[mp.mpc(0), mp.mpc(1)], [mp.mpc(1), mp.mpc(0)]]
    M = [[-sx[i][j] for j in range(2)] for i in range(2)]
    C = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(-1)]]
    uu = [[mp.mpc(complex(u[i][0]))] for i in range(2)]
    HH = [[mp.mpc(complex(H[i][j])) for j in range(2)] for i in range(2)]
    PP = [[mp.mpc(complex(P[i][j])) for j in range(2)] for i in range(2)]

    def flat(u, H, P):
        return [u[0][0].real, u[1][0].real, u[0][0].imag, u[1][0].imag] + \
               [H[0][0].real, H[0][1].real, H[1][0].real, H[1][1].real, H[0][0].imag, H[0][1].imag, H[1][0].imag, H[1][1].imag] + \
               [P[0][0].real, P[0][1].real, P[1][0].real, P[1][1].real, P[0][0].imag, P[0][1].imag, P[1][0].imag, P[1][1].imag]
    def unflat(Y):
        u = [[mp.mpc(Y[0], Y[2])], [mp.mpc(Y[1], Y[3])]]
        H = [[mp.mpc(Y[4], Y[8]), mp.mpc(Y[5], Y[9])], [mp.mpc(Y[6], Y[10]), mp.mpc(Y[7], Y[11])]]
        P = [[mp.mpc(Y[12], Y[16]), mp.mpc(Y[13], Y[17])], [mp.mpc(Y[14], Y[18]), mp.mpc(Y[15], Y[19])]]
        return u, H, P
    def f(t, Y):
        u, H, P = unflat(Y)
        J = sum((mp.conj(u[i][0])*sum(C[i][l]*u[l][0] for l in range(2))).real for i in range(2))
        sig = J/t
        trP2 = sum((P[i][j]*mp.conj(P[i][j])).real for i in range(2) for j in range(2))
        trH2 = sum((H[i][j]*mp.conj(H[i][j])).real for i in range(2) for j in range(2))
        g = 1/t**3 - trP2/(2*t*sig**2) + mp.mpf('0.5')*trH2/t
        A = [[M[i][j] + H[i][j] for j in range(2)] for i in range(2)]
        du = [[-1j*(sum(A[i][l]*u[l][0] for l in range(2)) + g*sum(C[i][l]*u[l][0] for l in range(2)))] for i in range(2)]
        dH = [[P[i][j]/sig for j in range(2)] for i in range(2)]
        rho_ = [[u[i][0]*mp.conj(u[j][0]) for j in range(2)] for i in range(2)]
        dP = [[-sig*H[i][j] - rho_[i][j] for j in range(2)] for i in range(2)]
        return flat(du, dH, dP)
    Y = flat(uu, HH, PP)
    t = mp.mpf(str(1 - taus[0]))
    minJ = None
    for tau in taus:
        tn = mp.mpf(str(1 - tau))
        while t < tn:
            tstep = min(t + mp.mpf('0.0005'), tn)
            F = mp.odefun(f, t, Y, tol=mp.mpf('1e-15'), degree=6)
            Y = F(tstep); t = tstep
        u, H, P = unflat(Y)
        J = sum((mp.conj(u[i][0])*sum(C[i][l]*u[l][0] for l in range(2))).real for i in range(2))
        if minJ is None or J < minJ: minJ = J
    return mp.nstr(minJ, 20)


if __name__ == '__main__':
    main()
