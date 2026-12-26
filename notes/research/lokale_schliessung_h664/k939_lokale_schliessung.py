#!/usr/bin/env python3
# H664 / k939: Lokale Schliessung fuer OP5 — gestörte Ausnahmelösungen (Satz 4 transversal, Satz 7 tangential)
# behalten J > 0? min J skaliert wie delta^{2/q}?
# Vorab: Vorab_H664_Lokale_Schliessung.md (Commit c4854eff, vor dieser Rechnung).
# Modi: all | S | mp
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_MODE = sys.argv[1] if len(sys.argv) > 1 else 'all'
K937 = os.path.join(HERE, '..', 'satz7_tangential_h662')
sys.path.insert(0, K937)
sys.argv = ['k937', 'none']
import k937_satz7 as k

OUT = os.environ.get('K939_OUT', os.path.join(HERE, 'k939_out.txt'))
DAT = os.path.join(HERE, 'k939_daten.json')

dop853, TimeUp = k.dop853, k.TimeUp
T_, LAM, MU, GAM, KAP = k.T_, k.LAM, k.MU, k.GAM, k.KAP

def pl(s):
    print(s)
    with open(OUT, 'a', encoding='utf-8') as f:
        f.write(s + '\n')

C2 = np.array([[1, 0], [0, -1]], complex)
M2 = -np.array([[0, 1], [1, 0]], complex)  # D_T = +4
UT_TRANS = np.array([[1.0], [1j]], complex) / np.sqrt(2)   # J=0, j_T=-2 (Satz 4, transversal)
UT_TANG = np.array([[1.0], [1.0]], complex) / np.sqrt(2)    # J=0, j_T=0, D_T=+4 (Satz 7)
V = np.array([[0.7], [0.3 + 0.2j]], complex)  # so dass J(u_T+delta*v) > 0 fuer beide u_T (trans: Re v0 = 0.7; tang: Re(v0-v1) = 0.4)
H0 = np.diag([0.3, -0.2]).astype(complex)
DELTAS = [0.3, 0.1, 0.03, 0.01, 3e-3, 1e-3]
TAUS = [0.02, 0.01, 3e-3, 1e-3, 3e-4, 1e-4]

def J_of(u):
    return float(np.real(np.vdot(u, C2 @ u)))

def run_S(s, family, delta, wall=60.0):
    q = 1 + 2*s/3
    sy = k.SysS7(M2, C2, q)
    uT = UT_TRANS if family == 'trans' else UT_TANG
    rho = uT @ uT.conj().T
    tau0 = 0.02
    u0 = uT + delta*V
    u0 = u0 / np.sqrt(np.real(np.vdot(u0, u0)))
    H = delta*H0
    P = delta*GAM*rho
    z0 = np.concatenate([u0.real.ravel(), u0.imag.ravel(), H.real.ravel(), H.imag.ravel(),
                         P.real.ravel(), P.imag.ravel()])
    t0 = T_ - tau0
    tpts = [T_ - tau for tau in TAUS]
    Js = {}
    try:
        W, ok, sec = k.lauf_pts(sy.S_rhs, t0, tpts, z0, rtol=1e-10, wall=wall)
        n = sy.n; a2 = n*1
        for tau, zz in zip(TAUS, [W[t] for t in tpts if t in W]):
            uS = (zz[:a2] + 1j*zz[a2:2*a2]).reshape(n, 1)
            Js[tau] = J_of(uS)
    except TimeUp:
        pass
    return Js

def main():
    mode = _MODE
    if mode == 'all':
        open(OUT, 'w', encoding='utf-8').close()
        pl('H664 / k939: lokale Schliessung OP5. Vorab c4854eff.')
    D = {}
    if os.path.exists(DAT) and mode != 'all':
        try: D = json.load(open(DAT, encoding='utf-8'))
        except Exception: D = {}

    if mode in ('all', 'S'):
        pl('\n##### H664a/b/c: (S) ab tau0=0.02 mit Stoerung delta, min J und gamma_fit #####')
        res = {}
        for family in ('trans', 'tang'):
            for s in (-1, 0, 1):
                q = 1 + 2*s/3
                mins = {}
                for delta in DELTAS:
                    Js = run_S(s, family, delta)
                    if not Js:
                        mins[delta] = None
                        pl(f'{family} s={s:+d} delta={delta:g}: TimeUp (keine Punkte)')
                        continue
                    mj = min(Js.values())
                    mins[delta] = mj
                    pl(f'{family} s={s:+d} delta={delta:g}: minJ={mj:.6e}  J=' +
                       ', '.join(f'tau={t:g}:{v:.3e}' for t, v in Js.items()))
                pos = [(d, m) for d, m in mins.items() if m is not None and m > 0]
                gamma = None
                if len(pos) >= 2:
                    ld = np.log([p[0] for p in pos]); lm = np.log([p[1] for p in pos])
                    gamma = float(np.polyfit(ld, lm, 1)[0])
                key = f'{family}_s{s:+d}'
                res[key] = dict(minJ={f'{d:g}': m for d, m in mins.items()}, gamma_fit=gamma,
                                all_pos=all((m is None) or (m > 0) for m in mins.values()), q=q)
                pl(f'{key}: gamma_fit={gamma if gamma is None else round(gamma, 4)} (2/q={2/q:.4f}), all minJ>0: {res[key]["all_pos"]}')
        D['S'] = res
        json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
                  default=lambda o: float(o) if isinstance(o, np.floating) else str(o))

    if mode in ('all', 'mp'):
        pl('\n##### Kontrolle: mpmath 30 Stellen, s=0, tangential, delta=0.01 #####')
        try:
            D['mp'] = mpmath_S_tang_s0(delta=0.01)
            pl('  mp_minJ_s0_tang_d001 = ' + str(D['mp'].get('minJ')))
        except Exception as e:
            pl(f'  mpmath fehlgeschlagen: {e}')
            D['mp'] = None

    json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
              default=lambda o: float(o) if isinstance(o, np.floating) else str(o))
    pl('Fertig (Modus ' + mode + ').')


def mpmath_S_tang_s0(delta):
    # (S) in t direkt, s=0 (q=1), tangential u_T=(1,1)/sqrt2, M=-sigma_x, delta gegeben
    import mpmath as mp
    mp.mp.dps = 30
    q = mp.mpf(1)
    sx = [[mp.mpc(0), mp.mpc(1)], [mp.mpc(1), mp.mpc(0)]]
    M = [[-sx[i][j] for j in range(2)] for i in range(2)]
    C = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(-1)]]
    uT = [[mp.mpc(1)/mp.sqrt(2)], [mp.mpc(1)/mp.sqrt(2)]]
    v = [[mp.mpc('0.7')], [mp.mpc('0.3') + mp.mpc('0.2')*1j]]
    d = mp.mpf(delta)
    u0 = [[uT[i][0] + d*v[i][0]] for i in range(2)]
    nrm = mp.sqrt(sum((u0[i][0]*mp.conj(u0[i][0])).real for i in range(2)))
    u0 = [[u0[i][0]/nrm] for i in range(2)]
    rho = [[uT[i][0]*mp.conj(uT[j][0]) for j in range(2)] for i in range(2)]
    H = [[mp.mpf('0.3')*d, mp.mpc(0)], [mp.mpc(0), -mp.mpf('0.2')*d]]
    P = [[d*rho[i][j] for j in range(2)] for i in range(2)]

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
        g = 1/t**3 - trP2/(2*t*sig**2) + mp.mpf('0.5')*trH2/t  # q=1, mu=1, kappa=1
        A = [[M[i][j] + H[i][j] for j in range(2)] for i in range(2)]
        du = [[-1j*(sum(A[i][l]*u[l][0] for l in range(2)) + g*sum(C[i][l]*u[l][0] for l in range(2)))] for i in range(2)]
        dH = [[P[i][j]/sig for j in range(2)] for i in range(2)]
        rho_ = [[u[i][0]*mp.conj(u[j][0]) for j in range(2)] for i in range(2)]
        dP = [[-sig*H[i][j] - rho_[i][j] for j in range(2)] for i in range(2)]  # 2*lambda=1
        return flat(du, dH, dP)
    Y0 = flat(u0, H, P)
    t = mp.mpf('0.98'); Y = Y0
    tend = mp.mpf('0.9999')
    minJ = None
    while t < tend:
        tn = min(t + mp.mpf('0.0005'), tend)
        F = mp.odefun(f, t, Y, tol=mp.mpf('1e-15'), degree=6)
        Y = F(tn); t = tn
        u, H, P = unflat(Y)
        J = sum((mp.conj(u[i][0])*sum(C[i][l]*u[l][0] for l in range(2))).real for i in range(2))
        if minJ is None or J < minJ:
            minJ = J
    return {'minJ': mp.nstr(minJ, 20), 't_end': mp.nstr(t, 10)}


if __name__ == '__main__':
    main()
