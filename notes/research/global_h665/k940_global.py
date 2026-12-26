#!/usr/bin/env python3
# H665 / k940: globaler Schluss OP5 — Monte-Carlo über zufällige Startdaten nahe T.
# Vorab: Vorab_H665_Global.md (Commit 0d884b60, vor dieser Rechnung).
# Modi: all | mc | mp
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_MODE = sys.argv[1] if len(sys.argv) > 1 else 'all'
K937 = os.path.join(HERE, '..', 'satz7_tangential_h662')
sys.path.insert(0, K937)
sys.argv = ['k937', 'none']
import k937_satz7 as k

OUT = os.environ.get('K940_OUT', os.path.join(HERE, 'k940_out.txt'))
DAT = os.path.join(HERE, 'k940_daten.json')

dop853, TimeUp = k.dop853, k.TimeUp
T_, LAM, MU, GAM, KAP = k.T_, k.LAM, k.MU, k.GAM, k.KAP

def pl(s):
    print(s)
    with open(OUT, 'a', encoding='utf-8') as f:
        f.write(s + '\n')

C2 = np.array([[1, 0], [0, -1]], complex)
M2 = -np.array([[0, 1], [1, 0]], complex)
N_STARTS = 48
TAUS = [0.02, 0.01, 3e-3, 1e-3]

def J_of(u):
    return float(np.real(np.vdot(u, C2 @ u)))

def rand_start(rng):
    while True:
        z = rng.standard_normal((2, 1)) + 1j*rng.standard_normal((2, 1))
        u = z / np.sqrt(np.real(np.vdot(z, z)))
        if J_of(u) > 0.05:  # Start im Gebiet J > 0 (Sperrgebiet)
            break
    A = rng.standard_normal((2, 2)) + 1j*rng.standard_normal((2, 2))
    H = 0.1*(A + A.conj().T)/2
    B = rng.standard_normal((2, 2)) + 1j*rng.standard_normal((2, 2))
    P = 0.1*(B + B.conj().T)/2
    return u, H, P

def run_mc(s, u, H, P, wall=45.0):
    q = 1 + 2*s/3
    sy = k.SysS7(M2, C2, q)
    tau0 = 0.02
    z0 = np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(),
                         P.real.ravel(), P.imag.ravel()])
    t0 = T_ - tau0
    tpts = [T_ - tau for tau in TAUS]
    Js = {}
    try:
        W, ok, sec = k.lauf_pts(sy.S_rhs, t0, tpts, z0, rtol=1e-9, wall=wall)
        n = sy.n; a2 = n*1
        for tau, t in zip(TAUS, tpts):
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
        pl('H665 / k940: globaler Schluss OP5 — Monte-Carlo. Vorab 0d884b60.')
    D = {}
    if os.path.exists(DAT) and mode != 'all':
        try: D = json.load(open(DAT, encoding='utf-8'))
        except Exception: D = {}

    if mode in ('all', 'mc'):
        pl('\n##### H665b: Monte-Carlo, N=48, je 16 pro s, t0=0.98 #####')
        rng = np.random.default_rng(665)
        res = []
        n_exc = 0
        for i in range(N_STARTS):
            s = (-1, 0, 1)[i % 3]
            u, H, P = rand_start(rng)
            Js = run_mc(s, u, H, P)
            if not Js:
                res.append(dict(i=i, s=s, minJ=None, note='TimeUp'))
                pl(f'start {i:02d} s={s:+d}: TimeUp (keine Punkte)')
                continue
            mj = min(Js.values())
            exc = (mj <= 1e-10) or (mj <= 0)
            if exc: n_exc += 1
            res.append(dict(i=i, s=s, minJ=mj, J={f'{t:g}': v for t, v in Js.items()}, exc=bool(exc)))
            pl(f'start {i:02d} s={s:+d}: minJ={mj:.6e} J=' +
               ', '.join(f'tau={t:g}:{v:.3e}' for t, v in Js.items()) + ('  AUSNAHME' if exc else ''))
        D['mc'] = dict(N=N_STARTS, n_exc=n_exc, res=res)
        pl(f'Monte-Carlo: {n_exc} von {N_STARTS} Ausnahmen (min J <= 1e-10 oder J <= 0)')
        json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
                  default=lambda o: float(o) if isinstance(o, np.floating) else str(o))

    if mode in ('all', 'mp'):
        pl('\n##### Kontrolle: mpmath 30 Stellen, 2 feste Starts (Saat 665, i=0 und i=1), s=0 #####')
        try:
            out = []
            for i in range(2):
                rng = np.random.default_rng(665)
                starts = [rand_start(rng) for _ in range(N_STARTS)]
                u, H, P = starts[i]
                out.append(mpmath_run(u, H, P))
                pl(f'  mp start {i}: minJ = ' + str(out[-1]))
            D['mp'] = out
        except Exception as e:
            pl(f'  mpmath fehlgeschlagen: {e}')
            D['mp'] = None

    json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
              default=lambda o: float(o) if isinstance(o, np.floating) else str(o))
    pl('Fertig (Modus ' + mode + ').')


def mpmath_run(u, H, P):
    import mpmath as mp
    mp.mp.dps = 30
    sx = [[mp.mpc(0), mp.mpc(1)], [mp.mpc(1), mp.mpc(0)]]
    M = [[-sx[i][j] for j in range(2)] for i in range(2)]
    C = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(-1)]]
    q = mp.mpf(1)  # s=0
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
    t = mp.mpf('0.98'); tend = mp.mpf('0.999')
    minJ = None
    while t < tend:
        tn = min(t + mp.mpf('0.001'), tend)
        F = mp.odefun(f, t, Y, tol=mp.mpf('1e-15'), degree=6)
        Y = F(tn); t = tn
        u, H, P = unflat(Y)
        J = sum((mp.conj(u[i][0])*sum(C[i][l]*u[l][0] for l in range(2))).real for i in range(2))
        if minJ is None or J < minJ: minJ = J
    return mp.nstr(minJ, 20)


if __name__ == '__main__':
    main()
