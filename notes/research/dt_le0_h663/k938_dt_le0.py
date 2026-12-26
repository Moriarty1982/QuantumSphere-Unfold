#!/usr/bin/env python3
# H663 / k938: Enden mit j_T = 0, D_T <= 0 (M = +sigma_x, D_T = -4) vs Kontrolle D_T = +4 (M = -sigma_x).
# Vorab: Vorab_H663_DT_le0.md (Commit 85bf1784, vor dieser Rechnung).
# Modi: all | xi | S | mp
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_MODE = sys.argv[1] if len(sys.argv) > 1 else 'all'
K937 = os.path.join(HERE, '..', 'satz7_tangential_h662')
sys.path.insert(0, K937)
sys.argv = ['k937', 'none']  # k937-main nicht ausfuehren
import k937_satz7 as k

OUT = os.environ.get('K938_OUT', os.path.join(HERE, 'k938_out.txt'))
DAT = os.path.join(HERE, 'k938_daten.json')

dop853, TimeUp = k.dop853, k.TimeUp
T_, LAM, MU, GAM, KAP = k.T_, k.LAM, k.MU, k.GAM, k.KAP

def pl(s):
    print(s)
    with open(OUT, 'a', encoding='utf-8') as f:
        f.write(s + '\n')

C2 = np.array([[1, 0], [0, -1]], complex)
SX = np.array([[0, 1], [1, 0]], complex)
uT = np.array([[1.0], [1.0]], complex) / np.sqrt(2)
HT = np.zeros((2, 2), complex)
RHO = uT @ uT.conj().T

def sys_for(s, sign):
    q = 1 + 2*s/3
    M = sign * (-SX) if sign > 0 else SX  # sign=+1 -> M=-sx (D_T=+4); sign=-1 -> M=+sx (D_T=-4)
    return k.SysS7(M, C2, q), q

def DT_of(M):
    return k.DT_of(M, C2, HT, uT)

def main():
    mode = _MODE
    if mode == 'all':
        open(OUT, 'w', encoding='utf-8').close()
        pl('H663 / k938: j_T = 0, D_T <= 0 vs D_T > 0. Vorab 85bf1784.')
    D = {}
    if os.path.exists(DAT) and mode != 'all':
        try: D = json.load(open(DAT, encoding='utf-8'))
        except Exception: D = {}

    if mode in ('all', 'xi'):
        pl('\n########## H663a: xi-System, y(ξ) für D_T = ±4, a0 ∈ {0.5,1,2} ##########')
        res = {}
        for s in (-1, 0, 1):
            for sign in (+1, -1):
                sy, q = sys_for(s, sign)
                DT = DT_of(sy.M)
                ximax = 0.05**(1.0/sy.N)
                pts_rel = [0.2, 0.4, 0.6, 0.8, 1.0]
                for a0 in (0.5, 1.0, 2.0):
                    Y0 = sy.pack(uT, HT, GAM*RHO, a0, sy.alpha*a0)
                    pts = sorted(set([1e-3] + [ximax*f for f in pts_rel] + [ximax]))
                    W, ok, sec = k.lauf_pts(sy.xi_rhs, 1e-3, pts, Y0, rtol=1e-10, wall=90.0)
                    ks = sorted(W, key=float)
                    y200 = sy.unpack(W[ks[1] if len(ks) > 1 else ks[0]])[3]
                    ymax = sy.unpack(W[ks[-1]])[3]
                    key = f's{s:+d}_DT{round(float(DT)):+d}_a0{a0:g}'
                    res[key] = dict(DT=float(DT), a0=a0, y_02=float(y200), y_max=float(ymax),
                                    rel_dev_02=float(abs(y200-a0)/a0), ok=ok, sec=sec)
                    ap = k.a_pred(q, DT, 1.0) if DT > 0 else None
                    pl(f'{key}: D_T={DT:+.0f}, y(0.2*ximax)={y200:.8g}, y(ximax)={ymax:.8g}, '
                       f'rel_dev(a0)={abs(y200-a0)/a0:.3e}' + (f', a_pred={ap:.8g}' if ap else ' (a_pred nicht reell)'))
        D['xi'] = res
        json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
                  default=lambda o: float(o) if isinstance(o, np.floating) else str(o))

    if mode in ('all', 'S'):
        pl('\n########## H663b: (S) vorwaerts ab tau0=0.02, J(t) fuer D_T = ±4 ##########')
        res = {}
        for s in (-1, 0, 1):
            for sign in (+1, -1):
                sy, q = sys_for(s, sign)
                DT = DT_of(sy.M)
                tau0 = 0.02
                t0 = T_ - tau0
                if DT > 0:
                    a0 = k.a_pred(q, DT, 1.0)
                    xi0 = tau0**(1.0/sy.N)
                    Y0 = sy.pack(uT, HT, GAM*RHO, a0, sy.alpha*a0)
                    try:
                        _, Y, _ = dop853(sy.xi_rhs, min(1e-4, xi0/10), xi0, Y0, rtol=1e-10, atol=1e-12, wall=60.0)
                    except TimeUp:
                        res[f's{s:+d}_DT{round(float(DT)):+d}'] = dict(DT=float(DT), error='TimeUp xi-start')
                        pl(f's{s:+d}_DT{round(float(DT)):+d}: TimeUp xi-start')
                        continue
                    u, H, R, y, z = sy.unpack(Y)
                    P = tau0*R
                else:
                    # D_T < 0: direkter Start (u_T, H_T, P = tau0*gamma*rho), kein xi-Start noetig
                    u, H, P = uT, HT, tau0*GAM*RHO
                z0 = np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(),
                                     P.real.ravel(), P.imag.ravel()])
                taus = [0.02, 0.01, 1e-3, 1e-4]
                Js = {}
                try:
                    for tau in taus:
                        t = T_ - tau
                        _, zz, _ = dop853(sy.S_rhs, t0, t, z0, rtol=1e-10, atol=1e-12, wall=60.0)
                        n = sy.n; a2 = n*1
                        uS = (zz[:a2] + 1j*zz[a2:2*a2]).reshape(n, 1)
                        Js[tau] = float(np.real(sy.J(uS)))
                except TimeUp:
                    pass
                pos = [(tau, J) for tau, J in Js.items() if J > 0]
                afit = None
                if len(pos) >= 2:
                    lts = np.log([p[0] for p in pos]); lJs = np.log([p[1] for p in pos])
                    afit = float(np.polyfit(lts, lJs, 1)[0])
                key = f's{s:+d}_DT{round(float(DT)):+d}'
                res[key] = dict(DT=float(DT), J={f'{t:g}': v for t, v in Js.items()}, alpha_fit=afit,
                                minJ=min(Js.values()), all_nonpos=all(J <= 0 for J in Js.values()))
                pl(f'{key}: J = ' + ', '.join(f'tau={t:g}: {v:.6e}' for t, v in Js.items()) +
                   f' | alpha_fit={afit if afit is None else round(afit, 6)}, minJ={min(Js.values()):.3e}, all_nonpos={all(J <= 0 for J in Js.values())}')
        D['S'] = res
        json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
                  default=lambda o: float(o) if isinstance(o, np.floating) else str(o))

    if mode in ('all', 'mp'):
        pl('\n########## Kontrolle: mpmath 30 Stellen, s=0, D_T=-4, a0=1 ##########')
        try:
            D['mp'] = mpmath_xi_dt_neg()
            pl('  mp_y_xi005 = ' + str(D['mp'].get('y')) + '  (xi=' + str(D['mp'].get('xi')) + ')')
        except Exception as e:
            pl(f'  mpmath fehlgeschlagen: {e}')
            D['mp'] = None

    json.dump(D, open(DAT, 'w', encoding='utf-8'), separators=(',', ':'),
              default=lambda o: float(o) if isinstance(o, np.floating) else str(o))
    pl('Fertig (Modus ' + mode + ').')


def mpmath_xi_dt_neg():
    # s=0 (q=1, alpha=4/3, N=3), M=+sigma_x (D_T=-4), a0=1, xi 1e-3 .. 0.05^(1/3)
    import mpmath as mp
    mp.mp.dps = 30
    q = mp.mpf(1); alpha = mp.mpf(4)/3; N = 3
    sx = [[mp.mpc(0), mp.mpc(1)], [mp.mpc(1), mp.mpc(0)]]
    M = sx  # +sigma_x
    C = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(-1)]]
    uT = [[mp.mpc(1)/mp.sqrt(2)], [mp.mpc(1)/mp.sqrt(2)]]
    H = [[mp.mpc(0), mp.mpc(0)], [mp.mpc(0), mp.mpc(0)]]
    rho = [[uT[i][0]*mp.conj(uT[j][0]) for j in range(2)] for i in range(2)]
    a0 = mp.mpf(1)

    def flat(u, H, R, y, z):
        return [u[0][0].real, u[1][0].real, u[0][0].imag, u[1][0].imag] + \
               [H[0][0].real, H[0][1].real, H[1][0].real, H[1][1].real, H[0][0].imag, H[0][1].imag, H[1][0].imag, H[1][1].imag] + \
               [R[0][0].real, R[0][1].real, R[1][0].real, R[1][1].real, R[0][0].imag, R[0][1].imag, R[1][0].imag, R[1][1].imag] + \
               [y, z]
    def unflat(Y):
        u = [[mp.mpc(Y[0], Y[2])], [mp.mpc(Y[1], Y[3])]]
        H = [[mp.mpc(Y[4], Y[8]), mp.mpc(Y[5], Y[9])], [mp.mpc(Y[6], Y[10]), mp.mpc(Y[7], Y[11])]]
        R = [[mp.mpc(Y[12], Y[16]), mp.mpc(Y[13], Y[17])], [mp.mpc(Y[14], Y[18]), mp.mpc(Y[15], Y[19])]]
        return u, H, R, Y[20], Y[21]
    def f(xi, Y):
        u, H, R, y, z = unflat(Y)
        tau = xi**N; t = 1 - tau
        A = [[M[i][j] + H[i][j] for j in range(2)] for i in range(2)]
        sig = tau**alpha * y / t
        trR2 = sum((R[i][j]*mp.conj(R[i][j])).real for i in range(2) for j in range(2))
        trH2 = sum((H[i][j]*mp.conj(H[i][j])).real for i in range(2) for j in range(2))
        g = 1/t**3 - trR2*tau**2/(2*t*sig**2) + mp.mpf('0.5')*trH2/t
        du = [[1j*(sum(A[i][l]*u[l][0] for l in range(2)) + g*sum(C[i][l]*u[l][0] for l in range(2)))] for i in range(2)]
        dH = [[-tau*R[i][j]/sig for j in range(2)] for i in range(2)]
        rho_ = [[sum(u[i][k]*mp.conj(u[j][k]) for k in range(1)) for j in range(2)] for i in range(2)]
        dR = [[(sig*H[i][j] + rho_[i][j] - R[i][j])/tau for j in range(2)] for i in range(2)]
        dy = (z - alpha*y)/tau
        AC = [[sum(A[i][l]*C[l][j] for l in range(2)) - sum(C[i][l]*A[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
        j = (1j*sum(mp.conj(u[i][0])*sum(AC[i][l]*u[l][0] for l in range(2)) for i in range(2))).real
        dA = [[dH[i][j] for j in range(2)] for i in range(2)]
        dAC = [[sum(dA[i][l]*C[l][j] for l in range(2)) - sum(C[i][l]*dA[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
        dj = (1j*(sum(mp.conj(du[i][0])*sum(AC[i][l]*u[l][0] for l in range(2)) for i in range(2))
                  + sum(mp.conj(u[i][0])*sum(dAC[i][l]*u[l][0] for l in range(2)) for i in range(2))
                  + sum(mp.conj(u[i][0])*sum(AC[i][l]*du[l][0] for l in range(2)) for i in range(2)))).real
        dz = -dj*tau**(1-alpha) - (alpha-1)*z/tau
        return flat(du, dH, dR, dy, dz)
    def f2(xi, Y):
        return [v*N*xi**(N-1) for v in f(xi, Y)]
    Y0 = flat(uT, H, rho, a0, alpha*a0)
    x = mp.mpf('1e-3'); Y = Y0
    xend = mp.mpf('0.01')
    while x < xend:
        xn = min(x*mp.mpf('1.3'), xend)
        F = mp.odefun(f2, x, Y, tol=mp.mpf('1e-18'), degree=6)
        Y = F(xn); x = xn
    u, H, R, y, z = unflat(Y)
    return {'xi': mp.nstr(x, 10), 'tau': mp.nstr(x**3, 10), 'y': mp.nstr(y, 20), 'a0': '1'}


if __name__ == '__main__':
    main()
