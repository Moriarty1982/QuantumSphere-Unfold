# H662 / k937: Satz 7 (H659) numerisch belegen — tangentiale Ausnahmefamilie J = a*tau^alpha, alpha = 4/(q+2).
# Vorab: Vorab_H662_Satz7.md (Commit 784daa6f, 26.12.2026).  Regularisierung tau = xi^N (N = 7, 3, 11), P = tau*R,
# J = tau^alpha*y, z = -j/tau^(alpha-1).  Eigener DOP853 mit wall-Check (wie k936).
# Ausgabe: k937_out.txt, k937_daten.json.  Aufruf: python3 -X utf8 k937_satz7.py [all|mp]
import os, sys, json, time, contextlib, io
import numpy as np
from scipy.optimize import minimize
from scipy.integrate._ivp import dop853_coefficients as dc

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'k937_out.txt')
DAT = os.path.join(HERE, 'k937_daten.json')

T_, LAM, MU, GAM, KAP = 1.0, 0.5, 1.0, 1.0, 1.0
WALL = 60.0

A_ = np.asarray(dc.A[:12, :12]); B_ = np.asarray(dc.B[:12]); C_ = np.asarray(dc.C[:12])
E3_ = np.asarray(dc.E3)[:12]; E5_ = np.asarray(dc.E5)[:12]

def pl(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    with open(OUT, 'a') as fh: fh.write(s + '\n')

class TimeUp(Exception): pass

def dop853(f, x0, x1, y0, rtol=1e-10, atol=1e-12, wall=WALL):
    t0 = time.time()
    k = np.empty((12, len(y0)))
    def step(x, y, h):
        k[0] = f(x, y)
        for i in range(1, 12):
            k[i] = f(x + C_[i]*h, y + h*(A_[i, :i] @ k[:i]))
        y5 = y + h*(B_ @ k)
        err = h*((E5_ - E3_) @ k)
        return y5, err
    h = abs(x1 - x0)/100
    if x1 < x0: h = -h
    x, y = x0, np.asarray(y0, float).copy()
    while (x1 - x)*np.sign(x1 - x0) > 0:
        if time.time() - t0 > wall: raise TimeUp
        if abs(h) > abs(x1 - x): h = x1 - x
        y5, err = step(x, y, h)
        sc = atol + rtol*np.maximum(np.abs(y), np.abs(y5))
        e = np.sqrt(np.mean((err/sc)**2))
        if e <= 1 or abs(h) <= 1e-14*max(1.0, abs(x)):
            x += h; y = y5
            h *= 5.0 if e == 0 else min(5.0, 0.9*e**(-1/8))
        else:
            h *= max(0.1, 0.9*e**(-1/8))
    return x, y, time.time() - t0

def lauf_pts(f, x0, pts, y0, rtol=1e-10, wall=WALL):
    out = {}
    x = x0; y = np.asarray(y0, float).copy(); t0 = time.time(); sec = 0.0
    for p in pts:
        try:
            x, y, sec = dop853(f, x, p, y, rtol=rtol, wall=wall)
        except TimeUp:
            return out, False, time.time() - t0
        out[p] = y.copy()
    return out, True, sec

# ---------- System (S) und xi-Regularisierung ----------
class SysS7:
    def __init__(self, M, C, q):
        self.M, self.C, self.q, self.n = M, C, q, M.shape[0]
        self.alpha = 4.0/(q + 2.0)
        self.N = 7 if abs(q - 1/3) < 1e-9 else (3 if abs(q - 1) < 1e-9 else 11)
    def J(self, u): return float(np.real(np.vdot(u, self.C @ u)))
    def pack(self, u, H, R, y, z):
        return np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(),
                               R.real.ravel(), R.imag.ravel(), [y, z]])
    def unpack(self, Y):
        n = self.n
        m = (len(Y) - 4*n*n - 2)//(2*n)
        a = n*m
        u = (Y[:a] + 1j*Y[a:2*a]).reshape(n, m)
        b = 2*a
        H = (Y[b:b+n*n] + 1j*Y[b+n*n:b+2*n*n]).reshape(n, n)
        o = b + 2*n*n
        R = (Y[o:o+n*n] + 1j*Y[o+n*n:o+2*n*n]).reshape(n, n)
        return u, H, R, Y[o+2*n*n], Y[o+2*n*n+1]
    def teile_tau(self, tau, u, H, R, y, z):
        q, alpha = self.q, self.alpha
        t = T_ - tau
        A = self.M + GAM*H
        sig = tau**alpha * y / t
        sq = sig**q
        trR2 = np.real(np.vdot(R, R)); trH2 = np.real(np.vdot(H, H))
        g = 1/(KAP*t**3) - q*(tau*tau*trR2)/(2*MU*t*sig**(q+1)) + LAM*trH2/t
        du = 1j*(A @ u + g*(self.C @ u))
        dH = -tau*R/(MU*sq)
        rho = u @ u.conj().T
        dR = (2*LAM*sig*H + GAM*rho - R)/tau
        dy = (z - alpha*y)/tau
        # j und dj/dtau
        AC = A @ self.C - self.C @ A
        j = np.real(1j*np.vdot(u, AC @ u))
        dA = GAM*dH
        dAC = dA @ self.C - self.C @ dA
        dj = np.real(1j*(np.vdot(du, AC @ u) + np.vdot(u, dAC @ u) + np.vdot(u, AC @ du)))
        dz = -dj*tau**(1-alpha) - (alpha-1)*z/tau
        return du, dH, dR, dy, dz, j, sig, g
    def xi_rhs(self, xi, Y):
        n = self.N
        tau = xi**n
        u, H, R, y, z = self.unpack(Y)
        du, dH, dR, dy, dz, j, sig, g = self.teile_tau(tau, u, H, R, y, z)
        fac = n*xi**(n-1)
        return self.pack(du, dH, dR, dy, dz)*fac
    def S_rhs(self, t, z3):
        # z3 float-gepackt: u.real, u.imag, H.real, H.imag, P.real, P.imag
        n = self.n
        m = (len(z3) - 4*n*n)//(2*n)
        a = n*m
        u = (z3[:a] + 1j*z3[a:2*a]).reshape(n, m)
        b = 2*a
        H = (z3[b:b+n*n] + 1j*z3[b+n*n:b+2*n*n]).reshape(n, n)
        o = b + 2*n*n
        P = (z3[o:o+n*n] + 1j*z3[o+n*n:o+2*n*n]).reshape(n, n)
        q = self.q; sig = self.J(u)/t; sq = sig**q
        trP2 = np.real(np.vdot(P, P)); trH2 = np.real(np.vdot(H, H))
        g = 1/(KAP*t**3) - q*trP2/(2*MU*t*sig**(q+1)) + LAM*trH2/t
        du = -1j*((self.M + GAM*H) @ u + g*(self.C @ u))
        dH = P/(MU*sq)
        dP = -2*LAM*sig*H - GAM*(u @ u.conj().T)
        return np.concatenate([du.real.ravel(), du.imag.ravel(), dH.real.ravel(), dH.imag.ravel(),
                               dP.real.ravel(), dP.imag.ravel()])

def a_pred(q, DT, trRho2, T=T_):
    alpha = 4.0/(q+2.0)
    return (q * T**q * GAM**2 * trRho2 * DT / (2*MU*alpha*(alpha-1)))**(1.0/(q+2.0))

def DT_of(M, C, H, u):
    A = M + GAM*H
    return float(np.real(np.vdot(u, (C @ (A @ C - C @ A) - (A @ C - C @ A) @ C) @ u)))

def daten_n3():
    # n=3-Einbettung des n2-Beispiels: C = diag(-1, 1, 0), M = a*sigma_x im Block (0,1), u = ((1,1)/sqrt2, 0) -> J = j = 0, D = -a > 0
    sx = np.array([[0, 1], [1, 0]], complex)
    C = np.diag([-1.0, 1.0, 0.0]).astype(complex)
    H = np.zeros((3, 3), complex)
    out = []
    for a in (-1.0, -0.5, -2.0):
        M = np.zeros((3, 3), complex)
        M[:2, :2] = a*sx
        v = np.array([1/np.sqrt(2), 1/np.sqrt(2), 0.0], complex).reshape(3, 1)
        J = float(np.real(np.vdot(v, C @ v))); j = float(np.real(1j*np.vdot(v, (M @ C - C @ M) @ v)))
        D = float(DT_of(M, C, H, v))
        out.append(dict(u=v, H=H, J=J, j=j, D=D, a=a))
    return M, C, out

def daten_n2():
    sx = np.array([[0, 1], [1, 0]], complex)
    sz = np.array([[1, 0], [0, -1]], complex)
    out = []
    for a in (-1.0, -0.5, -2.0):
        M = a*sx; C = sz
        u = np.array([[1/np.sqrt(2)], [1/np.sqrt(2)]], complex)
        H = np.zeros((2, 2), complex)
        J = np.real(np.vdot(u, C @ u)); j = np.real(1j*np.vdot(u, (M @ C - C @ M) @ u))
        D = DT_of(M, C, H, u)
        out.append(dict(u=u, H=H, J=float(J), j=float(j), D=float(D), a=a))
    return out

def lauf_fall(sys, M, C, d, eps, ximax, pts_rel):
    n = sys.N; alpha = sys.alpha
    rho = d['u'] @ d['u'].conj().T
    trRho2 = float(np.real(np.vdot(rho, rho)))
    DT = d['D']
    a = a_pred(sys.q, DT, trRho2)
    Y0 = sys.pack(d['u'], d['H'], GAM*rho, a, alpha*a)
    pts = sorted(set([eps] + [ximax*f for f in pts_rel] + [ximax]))
    W, ok, sec = lauf_pts(sys.xi_rhs, eps, pts, Y0, rtol=1e-10, wall=WALL)
    res = {'a_pred': a, 'DT': DT, 'trRho2': trRho2, 'ok': ok, 'sec': sec, 'pts': {}}
    for p, Y in W.items():
        tau = p**n
        u, H, R, y, z = sys.unpack(Y)
        res['pts'][f'{p:.6g}'] = dict(tau=tau, J=tau**alpha*y, y=float(y), z=float(z),
                                      Hnorm=float(np.linalg.norm(H - d['H'])),
                                      Rdiff=float(np.linalg.norm(R - GAM*rho)/max(1e-30, np.linalg.norm(GAM*rho))))
    return res

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode == 'all':
        open(OUT, 'w').close()
        pl('H662 / k937: Satz 7 (H659) numerisch belegen — J = a*tau^alpha, alpha = 4/(q+2). Vorab 784daa6f.')
    D = {}
    if os.path.exists(DAT) and mode != 'all':
        try: D = json.load(open(DAT))
        except Exception: D = {}
    if mode in ('all', 'run'):
        M3, C3, ds3 = daten_n3()
        ds2 = daten_n2()
        pl('n3-Datensätze (Saat 662): ' + '; '.join(f"k={i+1}: J={d['J']:.2e}, j={d['j']:.2e}, D={d['D']:.4f}" for i, d in enumerate(ds3)))
        pl('n2-Datensätze: ' + '; '.join(f"a={d['a']}: J={d['J']:.2e}, j={d['j']:.2e}, D={d['D']:.4f}" for d in ds2))
        erg = {}
        for s in (-1, 0, 1):
            q = 1 + 2*s/3
            sy0 = SysS7(M3, C3, q)
            ximax = 0.05**(1.0/sy0.N)
            pts_rel = [0.2, 0.4, 0.6, 0.8, 1.0]
            for name, ds, M, C in [('n2', ds2, None, None), ('n3', ds3, None, C3)]:
                for k, d in enumerate(ds):
                    if name == 'n2':
                        Mm = d['a']*np.array([[0,1],[1,0]],complex); Cc = np.array([[1,0],[0,-1]],complex)
                    else:
                        Mm = np.zeros((3, 3), complex); Mm[:2, :2] = d['a']*np.array([[0,1],[1,0]],complex); Cc = C
                    sy = SysS7(Mm, Cc, q)
                    for eps in (1e-2, 1e-3):
                        r = lauf_fall(sy, None, None, d, eps, ximax, pts_rel)
                        key = f's{s:+d}_{name}_k{k+1}_eps{eps:g}'
                        erg[key] = r
                        ys = [v['y'] for k2, v in sorted(r['pts'].items(), key=lambda kv: float(kv[0]))]
                        pl(f'{key}: a_pred = {r["a_pred"]:.10g}, y(pts) = ' + ', '.join(f'{v:.8g}' for v in ys) +
                           f'  (ok={r["ok"]}, {r["sec"]:.1f} s)')
        D['lauf'] = erg
        # Auswertung: Richardson y(0) aus eps=1e-2/1e-3 am Punkt xi=ximax*1.0? nein: y gegen xi -> a fuer xi->0
        # werte y am kleinsten xi (eps) — y(eps) naehert a. Richardson ueber eps am selben xi-Verhaeltnis nicht moeglich;
        # stattdessen: y(ξ) fuer ξ -> 0: nutze y am Punkt p=ximax*0.2 etc. und fit log(y-a) ... einfach: y(eps) und Steigung
        aw = {}
        for s in (-1, 0, 1):
            q = 1 + 2*s/3; alpha = 4/(q+2)
            for name in ('n2', 'n3'):
                for k in (1, 2, 3):
                    e1 = D['lauf'].get(f's{s:+d}_{name}_k{k}_eps0.01'); e2 = D['lauf'].get(f's{s:+d}_{name}_k{k}_eps0.001')
                    if not (e1 and e2): continue
                    # y am kleinsten xi (eps selbst ist Start; naechster Punkt ximax*0.2)
                    def ymin(r):
                        ks = sorted(r['pts'], key=float)
                        return r['pts'][ks[1]]['y'] if len(ks) > 1 else r['pts'][ks[0]]['y']
                    y1, y2 = ymin(e1), ymin(e2)
                    a_r = (1e-3*y1 - 1e-2*y2)/(1e-3 - 1e-2)  # Richardson O(eps): y(eps) = a + c*eps
                    a_p = e1['a_pred']
                    # alpha-Fit: log J vs log tau ueber alle Punkte beider eps-Läufe
                    lts, lJs = [], []
                    for r in (e1, e2):
                        for k2, v in r['pts'].items():
                            if v['tau'] > 0 and v['J'] > 0:
                                lts.append(np.log(v['tau'])); lJs.append(np.log(v['J']))
                    afit = np.polyfit(lts, lJs, 1)[0] if len(lts) > 2 else float('nan')
                    aw[f's{s:+d}_{name}_k{k}'] = dict(a_pred=a_p, a_rich=a_r, rel=abs(a_r - a_p)/a_p,
                                                       alpha_pred=alpha, alpha_fit=afit)
                    pl(f'auswertung s{s:+d} {name} k{k}: a_pred={a_p:.8g}, a_rich={a_r:.8g}, rel={abs(a_r-a_p)/a_p:.3e}, '
                       f'alpha_pred={alpha:.6f}, alpha_fit={afit:.6f}')
        D['auswertung'] = aw
    if mode in ('all', 'cd'):
        pl('\n################ H662c/d: Rest und (S) vorwärts ab tau0 = 0,02 ################')
        cd = {}
        M2 = -np.array([[0,1],[1,0]],complex); C2 = np.array([[1,0],[0,-1]],complex)
        for s in (-1, 0, 1):
            q = 1 + 2*s/3
            sy = SysS7(M2, C2, q)
            d = daten_n2()[0]
            ximax = 0.05**(1.0/sy.N)
            r = lauf_fall(sy, None, None, d, 1e-3, ximax, [0.02**(1.0/sy.N)/ximax])
            # Zustand bei tau0 = 0.02: xi0 = 0.02^(1/N)
            xi0 = 0.02**(1.0/sy.N)
            Y0 = sy.pack(d['u'], d['H'], GAM*(d['u'] @ d['u'].conj().T), r['a_pred'], sy.alpha*r['a_pred'])
            W, ok, sec = lauf_pts(sy.xi_rhs, 1e-3, [xi0, 1e-4**(1.0/sy.N)*0+xi0], Y0, rtol=1e-10, wall=WALL) if False else (None, False, 0)
            # einfacher: eigener Lauf bis xi0
            try:
                x, Y, sec = dop853(sy.xi_rhs, 1e-3, xi0, Y0, rtol=1e-10, wall=WALL)
                u, H, R, y, z = sy.unpack(Y)
                tau0 = 0.02; t0 = T_ - tau0
                P = tau0*R
                z0 = np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(), P.real.ravel(), P.imag.ravel()])
                # (S) vorwärts in t bis t = T - 1e-4
                taus = [1e-2, 1e-3, 1e-4]
                erg = {}
                for tau in taus:
                    t = T_ - tau
                    _, zz, _ = dop853(sy.S_rhs, t0, t, z0, rtol=1e-9, atol=1e-11, wall=30.0)
                    n = sy.n; a2 = n*1
                    uS = (zz[:a2] + 1j*zz[a2:2*a2]).reshape(n, 1)
                    JS = sy.J(uS)
                    # Referenz aus xi-Lösung bei xi = tau^(1/N)
                    xi_r = tau**(1.0/sy.N)
                    _, Yr, _ = dop853(sy.xi_rhs, 1e-3, xi_r, Y0, rtol=1e-10, wall=30.0)
                    _, _, _, yr, _ = sy.unpack(Yr)
                    JR = tau**sy.alpha * yr
                    erg[f'tau={tau:g}'] = dict(J_S=JS, J_xi=JR, rel=abs(JS-JR)/abs(JR) if JR != 0 else None)
                # Rest c: auf xi-Lösung bei xi0: S_rhs(t0, z0) vs -d/dtau = -(xi_rhs/(N xi^(N-1)))
                Ydot_xi = sy.xi_rhs(xi0, Y)
                dYdtau = Ydot_xi/(sy.N*xi0**(sy.N-1))
                # d/dt = -d/dtau; S_rhs(t0, z0) muss gleich -d/dtau des (u,H,P)-Anteils sein
                rS = sy.S_rhs(t0, z0)
                # (u,H,P)-Anteil von dYdtau in gleicher Packung:
                du, dH, dR, dy, dz, j, sig, g = sy.teile_tau(tau0, u, H, R, y, z)
                Pdot_tau = 2*LAM*sig*H + GAM*(u @ u.conj().T) - 0  # dP/dtau
                dZ_tau = np.concatenate([du.real.ravel(), du.imag.ravel(), dH.real.ravel(), dH.imag.ravel(),
                                         Pdot_tau.real.ravel(), Pdot_tau.imag.ravel()])
                rest = float(np.max(np.abs(rS + dZ_tau)))  # S_rhs = d/dt = -d/dtau
                cd[f's{s:+d}'] = dict(erg=erg, rest=rest)
                pl(f's={s:+d}: d2 tau-Vergleich: ' + ', '.join(f'{k}: rel={v["rel"]:.2e}' for k, v in erg.items()) + f'; Rest c = {rest:.3e}')
            except TimeUp:
                pl(f's={s:+d}: TimeUp in c/d')
                cd[f's{s:+d}'] = None
        D['cd'] = cd
    if mode in ('all', 'cd2'):
        pl('\n################ H662c/d v2: Rest bei tau=1e-4, (S) ab tau0 in {0.02, 1e-3} ################')
        cd2 = {}
        M2 = -np.array([[0,1],[1,0]],complex); C2 = np.array([[1,0],[0,-1]],complex)
        for s in (-1, 0, 1):
            q = 1 + 2*s/3
            sy = SysS7(M2, C2, q)
            d = daten_n2()[0]
            Y0 = sy.pack(d['u'], d['H'], GAM*(d['u'] @ d['u'].conj().T), a_pred(q, d['D'], 1.0), sy.alpha*a_pred(q, d['D'], 1.0))
            erg = {}
            for tau0 in (0.02, 1e-3):
                xi0 = tau0**(1.0/sy.N)
                try:
                    x, Y, sec = dop853(sy.xi_rhs, min(1e-4, xi0/10), xi0, Y0, rtol=1e-12, atol=1e-14, wall=WALL)
                    u, H, R, y, z = sy.unpack(Y)
                    t0 = T_ - tau0
                    P = tau0*R
                    z0 = np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(), P.real.ravel(), P.imag.ravel()])
                    for tau in (1e-2, 1e-3, 1e-4, 1e-5):
                        if tau >= tau0: continue
                        t = T_ - tau
                        _, zz, _ = dop853(sy.S_rhs, t0, t, z0, rtol=1e-12, atol=1e-14, wall=60.0)
                        n = sy.n; a2 = n*1
                        uS = (zz[:a2] + 1j*zz[a2:2*a2]).reshape(n, 1)
                        JS = sy.J(uS)
                        xi_r = tau**(1.0/sy.N)
                        _, Yr, _ = dop853(sy.xi_rhs, min(1e-4, xi_r/10), xi_r, Y0, rtol=1e-12, atol=1e-14, wall=60.0)
                        ur, _, _, yr, _ = sy.unpack(Yr)
                        JR = float(np.real(sy.J(ur)))  # tatsaechliches J(u_xi), nicht tau^alpha*y
                        erg[f'tau0={tau0:g},tau={tau:g}'] = abs(JS-JR)/abs(JR) if JR != 0 else None
                except TimeUp:
                    erg[f'tau0={tau0:g}'] = 'TimeUp'
            # Rest bei tau = 1e-4
            try:
                xi_r = 1e-4**(1.0/sy.N)
                _, Y, _ = dop853(sy.xi_rhs, min(1e-4, xi_r/10), xi_r, Y0, rtol=1e-12, atol=1e-14, wall=60.0)
                u, H, R, y, z = sy.unpack(Y)
                tau = 1e-4; t0 = T_ - tau; P = tau*R
                z0 = np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(), P.real.ravel(), P.imag.ravel()])
                rS = sy.S_rhs(t0, z0)
                # Rest mit konsistentem sigma = J(u)/t (sonst mischt er die Korrektur
                # J(u)-tau^alpha*y ein, die durch sigma^{-(q+1)} in g verstaerkt wird)
                sig2 = float(np.real(sy.J(u)))/t0
                sq2 = sig2**q
                trR2 = np.real(np.vdot(R, R)); trH2 = np.real(np.vdot(H, H))
                g2 = 1/(KAP*t0**3) - q*(tau*tau*trR2)/(2*MU*t0*sig2**(q+1)) + LAM*trH2/t0
                A2 = sy.M + GAM*H
                du2 = 1j*(A2 @ u + g2*(sy.C @ u))
                dH2 = -tau*R/(MU*sq2)
                Pdot_tau = 2*LAM*sig2*H + GAM*(u @ u.conj().T)
                dZ_tau = np.concatenate([du2.real.ravel(), du2.imag.ravel(), dH2.real.ravel(), dH2.imag.ravel(),
                                         Pdot_tau.real.ravel(), Pdot_tau.imag.ravel()])
                rest = float(np.max(np.abs(rS + dZ_tau)))
                _, _, _, _, _, _, sig_t, _ = sy.teile_tau(tau, u, H, R, y, z)
                devJ = abs(float(np.real(sy.J(u))) - tau**sy.alpha*y)/abs(tau**sy.alpha*y)
            except TimeUp:
                rest = None
            cd2[f's{s:+d}'] = dict(d2=erg, rest_tau1e4=rest, devJ_tau1e4=devJ)
            pl(f's={s:+d}: rest(tau=1e-4, sig=J(u)/t) = {rest:.3e}, relDev(J,tau^a y) = {devJ:.3e}; d2: ' + ', '.join(f'{k}: {v:.2e}' if isinstance(v, float) else f'{k}: {v}' for k, v in erg.items()))
        D['cd2'] = cd2
    if mode in ('all', 'mp'):
        pl('\nmpmath-Referenz (s = 0, n2 a=-1, xi = 1e-3 bis 0.05):')
        try:
            D['mp'] = mpmath_xi()
            pl('  mp_y_xi005 = ' + str(D['mp'].get('y_xi005')))
            pl('  mp_y_ximax = ' + str(D['mp'].get('y')) + '  (xi=' + str(D['mp'].get('xi')) + ')')
            pl('  mp_a_pred = ' + str(D['mp'].get('a_pred')))
        except Exception as e:
            pl(f'  mpmath fehlgeschlagen: {e}')
            D['mp'] = None
    json.dump(D, open(DAT, 'w'), separators=(',', ':'), default=lambda o: float(o) if isinstance(o, np.floating) else str(o))
    pl('Fertig (Modus ' + mode + ').')

def mpmath_xi():
    import mpmath as mp
    mp.mp.dps = 30
    q = mp.mpf(1); alpha = mp.mpf(4)/3; N = 3
    sx = [[mp.mpc(0), mp.mpc(1)], [mp.mpc(1), mp.mpc(0)]]
    sz = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(-1)]]
    M = [[-sx[i][j] for j in range(2)] for i in range(2)]
    C = sz
    uT = [[mp.mpc(1)/mp.sqrt(2)], [mp.mpc(1)/mp.sqrt(2)]]
    H = [[mp.mpc(0), mp.mpc(0)], [mp.mpc(0), mp.mpc(0)]]
    rho = [[uT[i][0]*mp.conj(uT[j][0]) for j in range(2)] for i in range(2)]
    DT = 4; trRho2 = 1
    a = (q*GAM**2*trRho2*DT/(2*MU*alpha*(alpha-1)))**(mp.mpf(1)/(q+2))
    # Y = (u_re, u_im, H_re, H_im, R_re, R_im, y, z), n=2, m=1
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
        g = 1/t**3 - trR2*tau**2/(2*t*sig**2) + mp.mpf('0.5')*trH2/t   # q=1
        du = [[1j*(sum(A[i][l]*u[l][0] for l in range(2)) + g*sum(C[i][l]*u[l][0] for l in range(2))) ] for i in range(2)]
        dH = [[-tau*R[i][j]/sig for j in range(2)] for i in range(2)]
        rho_ = [[sum(u[i][k]*mp.conj(u[j][k]) for k in range(1)) for j in range(2)] for i in range(2)]
        dR = [[(sig*H[i][j] + rho_[i][j] - R[i][j])/tau for j in range(2)] for i in range(2)]  # 2λ=1
        dy = (z - alpha*y)/tau
        AC = [[sum(A[i][l]*C[l][j] for l in range(2)) - sum(C[i][l]*A[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
        j = (1j*sum(mp.conj(u[i][0])*sum(AC[i][l]*u[l][0] for l in range(2)) for i in range(2))).real
        dA = [[dH[i][j] for j in range(2)] for i in range(2)]
        dAC = [[sum(dA[i][l]*C[l][j] for l in range(2)) - sum(C[i][l]*dA[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
        dj = (1j*(sum(mp.conj(du[i][0])*sum(AC[i][l]*u[l][0] for l in range(2)) for i in range(2))
                  + sum(mp.conj(u[i][0])*sum(dAC[i][l]*u[l][0] for l in range(2)) for i in range(2))
                  + sum(mp.conj(u[i][0])*sum(AC[i][l]*du[l][0] for l in range(2)) for i in range(2)))).real
        dz = -dj*tau**(1-alpha) - (alpha-1)*z/tau
        fac = N*xi**(N-1)
        return flat(du, dH, dR, dy, dz)
    # f skaliert mit fac — im flat mitgeben
    def f2(xi, Y):
        return [v*N*xi**(N-1) for v in f(xi, Y)]
    Y0 = flat(uT, H, [[rho[i][j] for j in range(2)] for i in range(2)], a, alpha*a)
    x = mp.mpf('1e-3'); Y = Y0
    ximax = mp.mpf('0.05')**(mp.mpf(1)/3)
    y005 = None
    while x < ximax:
        xn = min(x*mp.mpf('1.3'), ximax)
        F = mp.odefun(f2, x, Y, tol=mp.mpf('1e-18'), degree=6)
        Y = F(xn); x = xn
        if y005 is None and x >= mp.mpf('0.05'):
            y005 = mp.nstr(unflat(Y)[3], 20)
    u, H, R, y, z = unflat(Y)
    return {'xi': mp.nstr(x, 10), 'tau': mp.nstr(x**3, 10), 'y': mp.nstr(y, 20),
            'y_xi005': y005, 'a_pred': mp.nstr(a, 20)}

if __name__ == '__main__':
    main()
