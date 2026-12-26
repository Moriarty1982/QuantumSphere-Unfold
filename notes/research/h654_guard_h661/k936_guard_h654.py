# H661 / k936: Guard von H654 klären (Vorab_H661_Guard_H654.md, Commit fe60e1aa, 26.12.2026).
# Teil a: s = 0, Datensatz 1 — Endpunkt- vs Interpolations-Methode; Vergleich mit k929b Block 3 (interpoliert)
#         und Block 5 (Endpunkt); mpmath-Referenz. Kriterium H661a.
# Teil b: s = +1 (q = 5/3), Datensätze 1..3 — korrigierter Start Y(+-eps) = Y0 +- eps*Y'(0) (Y1 per Richardson);
#         d1 (Vorzeichen, J/(t-T) -> j_T), d2 ((S) vorwärts ab x = -xmax), d3 (Rest). Kriterium H661b.
# Teil c: alte s=+1-Vorzeichenfälle mit korrigiertem Start (Bericht). Kriterium H661c.
# Daten: identisch zu k929 (Saat 654, Variante n3) — M, C des Laufs aus k_rueckwirkung.py (exec mit utf-8,
#         Umgehung des cp1252-Lesefehlers von k925.aufbau), dann matrizen()/daten()-Logik aus k929.
# Ausgabe: k936_out.txt, k936_daten.json.  Aufruf: python k936_guard_h654.py
import os, sys, json, time, contextlib, io
import numpy as np
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'k936_out.txt')
DAT = os.path.join(HERE, 'k936_daten.json')

T_, LAMd, MUd, GAMd, KAP = 1.0, 0.5, 1.0, 1.0, 1.0
WALL = 60.0  # Nachtrag 26.12.2026 (vor Teil b): 150 s -> 60 s je Lauf; s=+1 ist steif, sonst >2 h Gesamtlaufzeit

def pl(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    with open(OUT, 'a') as fh: fh.write(s + '\n')

# ---------- Daten wie k929 (Saat 654, Variante n3) ----------
def lade_lauf():
    base = os.path.join(RES, 'erkundung_flache_frames_sonden_2026_12_06', 'rueckwirkung_a3', 'k_rueckwirkung.py')
    src = open(base, encoding='utf-8').read().rsplit('if __name__=="__main__":', 1)[0]
    g = {'__name__': 'basis', '__file__': base}
    with contextlib.redirect_stdout(io.StringIO()): exec(src, g)
    Cp = g['Cp']; cd = np.rint(4*np.diag(Cp).real)/4.0
    M0 = 1j*np.rint((g['M0']/1j).real*np.sqrt(15)).astype(int)/np.sqrt(15)
    return M0, cd

def matrizen_n3(m0, cd):
    rng = np.random.default_rng(654)
    Q = np.zeros((16, 3), complex)
    for k, e in enumerate((-0.25, 0.0, 0.25)):
        v = (rng.standard_normal(16) + 1j*rng.standard_normal(16))*(cd == e)
        Q[:, k] = v/np.linalg.norm(v)
    M3 = Q.conj().T @ m0 @ Q; M3 = (M3 + M3.conj().T)/2
    return M3, np.diag([-0.25, 0.0, 0.25]).astype(complex)

def herm_zufall(rng, n):
    A = np.zeros((n, n), complex)
    for i in range(n):
        A[i, i] = 0.3*rng.standard_normal()
        for j in range(i + 1, n):
            A[i, j] = 0.3*(rng.standard_normal() + 1j*rng.standard_normal())/np.sqrt(2); A[j, i] = np.conj(A[i, j])
    return A

def daten(M, C):
    rng = np.random.default_rng(654); n = M.shape[0]; c = np.real(np.diag(C)); out = []
    for s in (-1, 0, 1):
        for k in range(3):
            H = herm_zufall(rng, n); verworfen = 0
            while True:
                u = (rng.standard_normal((n, 2)) + 1j*rng.standard_normal((n, 2)))
                wp = np.sum(c[:, None].clip(min=0)*np.abs(u)**2); wm = np.sum((-c[:, None]).clip(min=0)*np.abs(u)**2)
                u = np.where((c > 0)[:, None], u*np.sqrt(wm/wp), u)
                u = u*np.sqrt(2/np.real(np.vdot(u, u)))
                A = M + GAMd*H
                jT = np.real(1j*np.vdot(u, (A @ C - C @ A) @ u))
                if jT < 0: break
                verworfen += 1
            out.append(dict(s=s, k=k + 1, H=H, u=u, jT=float(jT)))
    return out

# ---------- System wie k929.Sys ----------
class Sys:
    def __init__(self, M, C, q):
        self.M, self.C, self.q, self.n = M, C, q, M.shape[0]
    def pack(self, u, H, s, R):
        return np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(), [s], R.real.ravel(), R.imag.ravel()])
    def unpack(self, y):
        n = self.n; b = 4*n
        u = (y[:2*n] + 1j*y[2*n:4*n]).reshape(n, 2)
        H = (y[b:b + n*n] + 1j*y[b + n*n:b + 2*n*n]).reshape(n, n); s = y[b + 2*n*n]
        o = b + 2*n*n + 1
        R = (y[o:o + n*n] + 1j*y[o + n*n:o + 2*n*n]).reshape(n, n)
        return u, H, s, R
    def teile(self, x, u, H, s, R):
        q, C = self.q, self.C; t = T_ + x**3; e = int(round(5 - 3*q))
        A = self.M + GAMd*H
        trR2 = np.real(np.vdot(R, R)); trH2 = np.real(np.vdot(H, H))
        G = x*x/(KAP*t**3) - q*x**e*trR2/(2*MUd*t*abs(s)**(q + 1)) + x*x*LAMd*trH2/t
        du = -3j*(x*x*(A @ u) + G*(C @ u))
        dH = 3*x**e*R/(MUd*np.sign(s)*abs(s)**q)
        j = np.real(1j*np.vdot(u, (A @ C - C @ A) @ u))
        xds = 3*j/t - 3*s - 3*x**3*s/t
        xdR = -3*R - 3*GAMd*(u @ u.conj().T) - 6*LAMd*x**3*s*H
        return du, dH, xds, xdR
    def R_rhs(self, x, y):
        u, H, s, R = self.unpack(y)
        du, dH, xds, xdR = self.teile(x, u, H, s, R)
        return self.pack(du, dH, xds/x, xdR/x)
    def J(self, u): return float(np.real(np.vdot(u, self.C @ u)))
    def rhs_S_teile(self, t, u, H, P):
        q = self.q; sig = self.J(u)/t; sq = np.sign(sig)*abs(sig)**q
        trP2 = np.real(np.vdot(P, P)); trH2 = np.real(np.vdot(H, H))
        g = 1/(KAP*t**3) - q*trP2/(2*MUd*t*abs(sig)**(q + 1)) + LAMd*trH2/t
        du = -1j*((self.M + GAMd*H) @ u + g*(self.C @ u))
        dH = P/(MUd*sq)
        dP = -2*LAMd*sig*H - GAMd*(u @ u.conj().T)
        return du, dH, dP
    def S_rhs(self, t, y):
        n = self.n
        u = y[:2*n].reshape(n, 2); H = y[2*n:2*n + n**2].reshape(n, n); P = y[2*n + n**2:].reshape(n, n)
        du, dH, dP = self.rhs_S_teile(t, u, H, P)
        return np.concatenate([du.ravel(), dH.ravel(), dP.ravel()])

def Y0_of(sys, d):
    u, H, jT = d['u'], d['H'], d['jT']
    return sys.pack(u, H, jT/T_, -GAMd*(u @ u.conj().T))

class TimeUp(Exception): pass

def lauf_R(sys, y0, x0, x1, rtol=1e-12, dense=False, wall=WALL, method='DOP853', max_step=0.02):
    t0 = time.time()
    def f(x, y):
        if time.time() - t0 > wall: raise TimeUp
        return sys.R_rhs(x, y)
    try:
        sol = solve_ivp(f, (x0, x1), y0, method=method, rtol=rtol, atol=1e-14,
                        dense_output=dense, max_step=max_step)
    except TimeUp:
        return None, False, time.time() - t0
    sec = time.time() - t0
    ok = sol.success and sol.t[-1] == x1
    return sol, ok, sec

def J_of(sys, y):
    u, H, s, R = sys.unpack(y)
    return sys.J(u)

def Y1_richardson(sys, y0, vz, e1=1e-4, e2=2e-4, x0=None):
    # Y'(0) per Richardson aus zwei Mikroläufen ab x0 = vz*1e-7
    if x0 is None: x0 = vz*1e-7
    ya, oka, _ = lauf_R(sys, y0, x0, vz*e1, rtol=1e-13, wall=30.0)
    yb, okb, _ = lauf_R(sys, y0, x0, vz*e2, rtol=1e-13, wall=30.0)
    if not (oka and okb): return None
    y1 = 2*(ya.y[:, -1] - y0)/e1 - (yb.y[:, -1] - y0)/e2
    return y1

# ---------- Teil a: s = 0, Datensatz 1 ----------
def teil_a(M, C, ds):
    d = [x for x in ds if x['s'] == 0 and x['k'] == 1][0]
    q = 1.0
    sys = Sys(M, C, q)
    y0 = Y0_of(sys, d)
    pl('\n################ Teil a (H661a): s = 0, Datensatz 1, Endpunkt vs Interpolation ################')
    pl(f'  j_T = {d["jT"]:.17g}, eps = 1e-4, rtol = 1e-12, DOP853')
    eps = 1e-4
    ergebnis = {'endpunkt': {}, 'interpoliert': {}}
    for vz in (-1, 1):
        for xa in (0.2, 0.4, 0.6):
            xziel = vz*xa
            sol, ok, sec = lauf_R(sys, y0, vz*eps, xziel, rtol=1e-12)
            if ok:
                J = J_of(sys, sol.y[:, -1])
                ergebnis['endpunkt'][f'{xziel:+.1f}'] = J
                pl(f'  Endpunkt x = {xziel:+.1f}: J = {J:.17g}  ({sec:.1f} s)')
            else:
                pl(f'  Endpunkt x = {xziel:+.1f}: nicht erreicht ({sec:.1f} s)')
        # ein Lauf bis vz*0.6 mit dichtem Ausgang -> Interpolation
        sol, ok, sec = lauf_R(sys, y0, vz*eps, vz*0.6, rtol=1e-12, dense=True)
        if ok:
            for xa in (0.2, 0.4, 0.6):
                y = sol.sol(vz*xa)
                ergebnis['interpoliert'][f'{vz*xa:+.1f}'] = J_of(sys, y)
            pl(f'  Interpoliert (dense, Lauf bis {vz*0.6:+.1f}): ' +
               ', '.join(f'x={k}: J={v:.17g}' for k, v in ergebnis['interpoliert'].items() if float(k)*np.sign(float(k)) > 0 and np.sign(float(k)) == vz))
    # Vergleiche
    wl_block3 = {'-0.4': 0.0003090111276713159, '+0.4': -0.010904614540402202}
    wl_block5 = {'-0.4': 0.00030901150634279895, '+0.4': -0.010904609822960515}
    k929_py = {'-0.4': 3.090115062846302e-04, '+0.4': -1.090460982295747e-02}
    pl('  -- Vergleiche bei x = -0.4 --')
    ep = ergebnis['endpunkt'].get('-0.4'); ip = ergebnis['interpoliert'].get('-0.4')
    if ep is not None:
        pl(f'  k936 Endpunkt  vs Wolfram Block 5 (Endpunkt):    rel = {abs(ep - wl_block5["-0.4"])/abs(wl_block5["-0.4"]):.3e}')
        pl(f'  k936 Endpunkt  vs Wolfram Block 3 (interpoliert):  rel = {abs(ep - wl_block3["-0.4"])/abs(wl_block3["-0.4"]):.3e}')
        pl(f'  k936 Endpunkt  vs k929 Python:                     rel = {abs(ep - k929_py["-0.4"])/abs(k929_py["-0.4"]):.3e}')
    if ip is not None and ep is not None:
        pl(f'  k936 Interpoliert vs k936 Endpunkt (FAIL-Reproduktion): rel = {abs(ip - ep)/abs(ep):.3e}')
        pl(f'  k936 Interpoliert vs Wolfram Block 3:                  rel = {abs(ip - wl_block3["-0.4"])/abs(wl_block3["-0.4"]):.3e}')
    return ergebnis

# ---------- mpmath-Referenz (dritte Stufe, optional, Zeitlimit) ----------
def mpmath_ref(M, C, d, xziel, dps=30):
    import mpmath as mp
    mp.mp.dps = dps
    n = M.shape[0]
    Mm = [[mp.mpc(M[i, j].real, M[i, j].imag) for j in range(n)] for i in range(n)]
    Cm = [[mp.mpc(C[i, j].real, C[i, j].imag) for j in range(n)] for i in range(n)]
    u0 = [[mp.mpc(d['u'][i, j].real, d['u'][i, j].imag) for j in range(2)] for i in range(n)]
    H0 = [[mp.mpc(d['H'][i, j].real, d['H'][i, j].imag) for j in range(n)] for i in range(n)]
    jT = mp.mpf(d['jT']); s0 = jT
    rho = [[sum(mp.conj(u0[i][k])*u0[l][k] for k in range(2)) for l in range(n)] for i in range(n)]
    R0 = [[-rho[i][j] for j in range(n)] for i in range(n)]
    def flat(u, H, s, R):
        v = [x for row in u for x in row]; vh = [x for row in H for x in row]; vr = [x for row in R for x in row]
        return [z.real for z in v] + [z.imag for z in v] + [z.real for z in vh] + [z.imag for z in vh] + [s] + [z.real for z in vr] + [z.imag for z in vr]
    def unflat(y):
        u = [[mp.mpc(y[2*(i*2+k)], y[4*n + 2*(i*2+k)]) for k in range(2)] for i in range(n)]
        b = 8*n
        H = [[mp.mpc(y[b + 2*(i*n+j)], y[b + 2*n*n + 2*(i*n+j)]) for j in range(n)] for i in range(n)]
        s = y[b + 4*n*n]
        o = b + 4*n*n + 1
        R = [[mp.mpc(y[o + 2*(i*n+j)], y[o + 2*n*n + 2*(i*n+j)]) for j in range(n)] for i in range(n)]
        return u, H, s, R
    def f(x, y):
        u, H, s, R = unflat(y)
        t = 1 + x**3
        A = [[Mm[i][j] + H[i][j] for j in range(n)] for i in range(n)]
        trR2 = sum((R[i][j]*mp.conj(R[i][j])).real for i in range(n) for j in range(n))
        trH2 = sum((H[i][j]*mp.conj(H[i][j])).real for i in range(n) for j in range(n))
        G = x*x/t**3 - trR2/(2*t*abs(s)**2) + x*x*mp.mpf('0.5')*trH2/t   # q = 1
        du = [[-3j*(x*x*sum(A[i][l]*u[l][k] for l in range(n)) + G*sum(Cm[i][l]*u[l][k] for l in range(n))) for k in range(2)] for i in range(n)]
        dH = [[3*x**2*R[i][j]/abs(s) for j in range(n)] for i in range(n)]  # e = 5-3q = 2
        j = (1j*sum(mp.conj(u[i][k])*(sum(A[i][l]*Cm[l][j] for l in range(n)) - sum(Cm[i][l]*A[l][j] for l in range(n)))*u[j][k] for i in range(n) for j in range(n) for k in range(2))).real
        xds = 3*j/t - 3*s - 3*x**3*s/t
        xdR = [[-3*R[i][j] - 3*sum(u[i][k]*mp.conj(u[j][k]) for k in range(2)) - 3*x**3*s*H[i][j] for j in range(n)] for i in range(n)]
        return flat(du, dH, xds/x, [[v/x for v in row] for row in xdR])
    y0 = flat(u0, H0, s0, R0)
    x0 = mp.mpf('-1e-6') if xziel < 0 else mp.mpf('1e-6')
    F = mp.odefun(f, x0, y0, tol=mp.mpf('1e-20'), degree=4)
    y = F(mp.mpf(xziel))
    u, H, s, R = unflat(y)
    J = sum((mp.conj(u[i][k])*sum(Cm[i][j]*u[j][k] for j in range(n))).real for i in range(n) for j in range(n) for k in range(2))
    return J

# ---------- Teil b: s = +1 ----------
def teil_b(M, C, ds):
    pl('\n################ Teil b (H661b): s = +1 (q = 5/3), Datensätze 1..3, korrigierter Start ################')
    q = 5/3
    sys = Sys(M, C, q)
    out = []
    for d in [x for x in ds if x['s'] == 1]:
        y0 = Y0_of(sys, d)
        pl(f'\n-- s = +1, Datensatz {d["k"]}: j_T = {d["jT"]:.17g} --')
        # Y1 pro vz
        res = {'k': d['k'], 'jT': d['jT'], 'eps': {}}
        for eps in (1e-3, 1e-4):
            werte = {}
            for vz in (-1, 1):
                y1 = Y1_richardson(sys, y0, vz)
                if y1 is None:
                    pl(f'  eps {eps:g}, vz {vz:+d}: Y1 nicht bestimmbar'); continue
                ystart = y0 + vz*eps*y1
                xas = (0.1, 0.2, 0.4, 0.6) if eps == 1e-4 else (0.1, 0.2, 0.4)  # Nachtrag: eps=1e-3 nur bis 0.4
                for xa in xas:
                    xziel = vz*xa
                    # Nachtrag 2: s=+1 ist steif; weite Läufe mit Radau rtol 1e-10 (DOP853 rtol 1e-12 braucht >60 s schon ab |x|=0.1)
                    sol, ok, sec = lauf_R(sys, ystart, vz*eps, xziel, rtol=1e-10, wall=WALL,
                                          method='Radau', max_step=0.05)
                    if ok:
                        werte[f'{xziel:+.1f}'] = J_of(sys, sol.y[:, -1])
                    else:
                        pl(f'  eps {eps:g}, Endpunkt x = {xziel:+.1f}: nicht erreicht ({sec:.0f} s)')
            res['eps'][f'{eps:g}'] = werte
            if werte:
                pl(f'  eps {eps:g}: ' + ', '.join(f'x={k}: J={v:.6e}' for k, v in sorted(werte.items(), key=lambda kv: float(kv[0]))))
        # d1: Vorzeichen und J/(t-T) gegen j_T am kleinsten |x|
        for eps in ('0.001', '0.0001'):
            werte = res['eps'].get(eps, {})
            neg = [k for k in werte if float(k) < 0]; pos = [k for k in werte if float(k) > 0]
            vz_ok = all(werte[k] > 0 for k in neg) and all(werte[k] < 0 for k in pos)
            jt_err = None
            if neg:
                k = max(neg, key=lambda k: abs(float(k)))
                x = float(k); t = T_ + x**3
                jt_err = abs(werte[k]/(x**3) - d['jT'])/abs(d['jT'])
            pl(f'  d1 eps {eps}: Vorzeichen ok = {vz_ok}, rel. |J/(t-T) - j_T|/|j_T| an x = {max(neg, key=lambda k: abs(float(k))) if neg else "-"} = {jt_err:.3e}' if neg else f'  d1 eps {eps}: keine negativen x erreicht')
            res.setdefault('d1', {})[eps] = {'vorzeichen_ok': vz_ok, 'jt_err': jt_err}
        # d2 + d3 am Datensatz mit eps = 1e-4, vom Zustand bei größtem erreichten negativen x
        werte = res['eps'].get('0.0001', {})
        neg = sorted([float(k) for k in werte if float(k) < 0])
        if neg:
            xmax = neg[-1]
            y1 = Y1_richardson(sys, y0, -1)
            ystart = y0 - 1e-4*y1
            sol, ok, sec = lauf_R(sys, ystart, -1e-4, xmax, rtol=1e-10, dense=True, wall=WALL, method='Radau', max_step=0.05)
            if ok:
                y = sol.sol(xmax)
                u, H, s, R = sys.unpack(y)
                P = xmax**3 * R
                t0 = T_ + xmax**3
                z0 = np.concatenate([u.ravel(), H.ravel(), P.ravel()])
                t0w = time.time()
                def fS(t, y):
                    if time.time() - t0w > WALL: raise TimeUp
                    return sys.S_rhs(t, y)
                try:
                    solS = solve_ivp(fS, (t0, T_ - 1e-6), z0, method='DOP853', rtol=1e-10, atol=1e-13,
                                     dense_output=True, max_step=1e-3)
                    okS = solS.success and solS.t[-1] == T_ - 1e-6
                except TimeUp:
                    solS, okS = None, False
                secS = time.time() - t0w
                d2 = {}
                if not okS:
                    pl(f'  d2: (S)-Lauf nicht fertig ({secS:.0f} s) — d2 für diesen Datensatz nicht ausgewertet')
                    res['d2'] = None
                for tt in (-1e-2, -1e-4, -1e-6):
                    t = T_ + tt
                    if not okS or t < solS.t[0] or t > solS.t[-1]: d2[f'{tt:g}'] = None; continue
                    z = solS.sol(t)
                    uS = z[:2*sys.n].reshape(sys.n, 2)
                    JS = sys.J(uS)
                    x = (t - T_)**(1/3)
                    yR = sol.sol(x)
                    JR = J_of(sys, yR)
                    d2[f'{tt:g}'] = abs(JS - JR)/abs(JR) if JR != 0 else None
                pl(f'  d2 ab x = {xmax:+.1f} (t0 = {t0:.6f}), (S) bis t-T = -1e-6 ({secS:.0f} s): ' +
                   ', '.join(f't-T={k}: rel J = {v:.3e}' for k, v in d2.items()))
                # d3: Rest auf 50 Punkten
                rests = []
                rng = np.random.default_rng(936)
                xs = -xmax*rng.random(50)
                for x in xs:
                    t = T_ + x**3
                    y = sol.sol(x)
                    u, H, s, R = sys.unpack(y)
                    P = x**3*R
                    z = np.concatenate([u.ravel(), H.ravel(), P.ravel()])
                    rS = sys.S_rhs(t, z)
                    rR = sys.R_rhs(x, y)/(3*x**2)
                    rests.append(float(np.max(np.abs(rS - rR))))
                pl(f'  d3: max Rest |S_rhs - (1/(3x^2)) R_rhs| auf 50 Punkten in (xmax, 0): {max(rests):.3e}')
                res['d2'] = d2; res['d3_max'] = max(rests)
        out.append(res)
    return out

def main():
    open(OUT, 'w').close()
    pl('H661 / k936: Guard von H654 klären (Vorab fe60e1aa). Teil a: s0 Endpunkt vs Interpolation. Teil b: s=+1 korrigierter Start. Teil c: alte Vorzeichenfälle.')
    m0, cd = lade_lauf()
    M, C = matrizen_n3(m0, cd)
    ds = daten(M, C)
    for d in ds:
        pl(f"Datensatz s = {d['s']:+d}, k = {d['k']}: j_T = {d['jT']:.17g}")
    D = {'a': teil_a(M, C, ds), 'b': teil_b(M, C, ds)}
    # mpmath-Referenz: s = 0, Datensatz 1, x = -0.4 (und +0.4 falls Zeit)
    pl('\n################ mpmath-Referenz (s = 0, Datensatz 1) ################')
    d0 = [x for x in ds if x['s'] == 0 and x['k'] == 1][0]
    try:
        t0 = time.time()
        Jm = mpmath_ref(M, C, d0, -0.4)
        pl(f'  mpmath (dps 30) s = 0, x = -0.4: J = {mp.nstr(Jm, 20)}  ({time.time()-t0:.0f} s)')
        D['mp_s0_xm04'] = mp.nstr(Jm, 25)
    except Exception as e:
        pl(f'  mpmath-Referenz fehlgeschlagen: {e}')
        D['mp_s0_xm04'] = None
    # Teil c: alte s=+1-Fälle mit korrigiertem Start — Vorzeichen für x > 0
    pl('\n################ Teil c (H661c): s = +1, Vorzeichen für x > 0 mit korrigiertem Start ################')
    q = 5/3; sys = Sys(M, C, q)
    c_out = []
    for d in [x for x in ds if x['s'] == 1]:
        y0 = Y0_of(sys, d)
        y1 = Y1_richardson(sys, y0, +1)
        ystart = y0 + 1e-4*y1
        erg = {}
        for xa in (0.1, 0.2, 0.4, 0.6):
            sol, ok, sec = lauf_R(sys, ystart, 1e-4, xa, rtol=1e-10, wall=WALL, method='Radau', max_step=0.05)
            erg[f'+{xa:.1f}'] = (J_of(sys, sol.y[:, -1]) if ok else None)
        pl(f'  Datensatz {d["k"]}: ' + ', '.join(f'x={k}: J={v:.6e}' if v is not None else f'x={k}: nicht erreicht' for k, v in erg.items()))
        c_out.append({'k': d['k'], 'pos': erg})
    D['c'] = c_out
    json.dump(D, open(DAT, 'w'), separators=(',', ':'), default=lambda o: float(o) if isinstance(o, (np.floating,)) else str(o))
    pl('\nFertig. Ausgabe: k936_out.txt, k936_daten.json')

if __name__ == '__main__':
    main()
