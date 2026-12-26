# H661 / k936: Guard von H654 klären (Vorab_H661_Guard_H654.md, Commit fe60e1aa, 26.12.2026).
# Teil a: s = 0, Datensatz 1 — Endpunkt- vs Interpolation; Vergleich mit k929b Block 3/5. (scipy DOP853, fertig)
# Teil b: s = +1 (q = 5/3), Datensätze 1..3 — korrigierter Start Y(+-eps) = Y0 +- eps*Y1 (Y1 per Richardson aus
#         Mikroläufen); d1 (Vorzeichen, J/(t-T) -> j_T), d2 ((S) vorwärts ab x = -xmax), d3 (Rest).
# Teil c: alte s=+1-Vorzeichenfälle mit korrigiertem Start.
# Integrator: eigener DOP853 (Tafel aus scipy), wall-Check pro Schritt — scipy solve_ivp hängt an dem steifen
#             s=+1-System (>60 s schon ab |x| = 0.1), gcc für den k929-C-Integrator fehlt in diesem PATH.
# Daten: identisch zu k929 (Saat 654, Variante n3) — M, C des Laufs aus k_rueckwirkung.py (exec mit utf-8).
# Ausgabe: k936_out.txt, k936_daten.json.  Aufruf: python3 -X utf8 k936_guard_h654.py
import os, sys, json, time, contextlib, io
import numpy as np
from scipy.integrate._ivp import dop853_coefficients as dc
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'k936_out.txt')
DAT = os.path.join(HERE, 'k936_daten.json')

T_, LAMd, MUd, GAMd, KAP = 1.0, 0.5, 1.0, 1.0, 1.0
WALL = 60.0

A = np.asarray(dc.A[:12, :12]); B = np.asarray(dc.B[:12]); C = np.asarray(dc.C[:12])
E3 = np.asarray(dc.E3)[:12]; E5 = np.asarray(dc.E5)[:12]

def pl(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    with open(OUT, 'a') as fh: fh.write(s + '\n')

# ---------- Daten wie k929 (Saat 654, Variante n3) ----------
def lade_lauf():
    base = os.path.join(RES, 'erkundung_flache_frames_sonden_2026_12_06', 'rueckwirkung_a3', 'k_rueckwicklung.py'.replace('k_rueckwicklung', 'k_rueckwirkung'))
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

def J_of(sys, y):
    u, H, s, R = sys.unpack(y)
    return sys.J(u)

# ---------- eigener DOP853 mit wall-Check ----------
class TimeUp(Exception): pass

def dop853(f, x0, x1, y0, rtol=1e-10, atol=1e-12, wall=WALL, h0=None):
    t0 = time.time()
    n = len(y0)
    k = np.empty((12, n))
    def step(x, y, h):
        k[0] = f(x, y)
        for i in range(1, 12):
            k[i] = f(x + C[i]*h, y + h*(A[i, :i] @ k[:i]))
        y5 = y + h*(B @ k)
        err = h*((E5 - E3) @ k)
        return y5, err
    h = h0 if h0 else abs(x1 - x0)/100
    if x1 < x0: h = -h
    x, y = x0, y0.copy()
    steps = 0
    while (x1 - x)*np.sign(x1 - x0) > 0:
        if time.time() - t0 > wall: raise TimeUp
        if abs(h) > abs(x1 - x): h = x1 - x
        y5, err = step(x, y, h)
        sc = atol + rtol*np.maximum(np.abs(y), np.abs(y5))
        e = np.sqrt(np.mean((err/sc)**2))
        if e <= 1 or abs(h) <= 1e-14*max(1.0, abs(x)):
            x = x + h; y = y5; steps += 1
            fac = 5.0 if e == 0 else min(5.0, 0.9*e**(-1/8))
            h = h*fac
        else:
            h = h*max(0.1, 0.9*e**(-1/8))
    return x, y, steps, time.time() - t0

def lauf_R_pts(sys, y0, x0, pts, rtol=1e-10, atol=1e-12, wall=WALL):
    """(R) von x0 bis zu jedem Zielpunkt in pts (sortiert in Laufrichtung); Rückgabe {x: (y, J)} für erreichte."""
    out = {}
    x = x0; y = y0.copy()
    t0 = time.time()
    sec = 0.0
    for p in pts:
        try:
            x, y, steps, sec = dop853(sys.R_rhs, x, p, y, rtol=rtol, atol=atol, wall=wall)
        except TimeUp:
            return out, False, time.time() - t0
        out[p] = (y.copy(), J_of(sys, y))
    return out, True, sec

def Y1_richardson(sys, y0, vz, e1=1e-4, e2=2e-4):
    ya, oka, _ = lauf_R_pts(sys, y0, vz*1e-7, [vz*e1], rtol=1e-12, wall=30.0)
    yb, okb, _ = lauf_R_pts(sys, y0, vz*1e-7, [vz*e2], rtol=1e-12, wall=30.0)
    if not (oka and okb): return None
    return 2*(ya[vz*e1][0] - y0)/e1 - (yb[vz*e2][0] - y0)/e2

# ---------- Teil a: s = 0, Datensatz 1 (scipy, wie gehabt) ----------
def teil_a(M, C, ds):
    d = [x for x in ds if x['s'] == 0 and x['k'] == 1][0]
    sys = Sys(M, C, 1.0)
    y0 = Y0_of(sys, d)
    pl('\n################ Teil a (H661a): s = 0, Datensatz 1, Endpunkt vs Interpolation ################')
    pl(f'  j_T = {d["jT"]:.17g}, eps = 1e-4, rtol = 1e-12, DOP853 (scipy)')
    eps = 1e-4
    ergebnis = {'endpunkt': {}, 'interpoliert': {}}
    for vz in (-1, 1):
        for xa in (0.2, 0.4, 0.6):
            xziel = vz*xa
            sol = solve_ivp(sys.R_rhs, (vz*eps, xziel), y0, method='DOP853', rtol=1e-12, atol=1e-14, max_step=0.02)
            ok = sol.success and sol.t[-1] == xziel
            sec = 0.0
            if ok:
                J = J_of(sys, sol.y[:, -1])
                ergebnis['endpunkt'][f'{xziel:+.1f}'] = J
                pl(f'  Endpunkt x = {xziel:+.1f}: J = {J:.17g}')
            else:
                pl(f'  Endpunkt x = {xziel:+.1f}: nicht erreicht')
        sol = solve_ivp(sys.R_rhs, (vz*eps, vz*0.6), y0, method='DOP853', rtol=1e-12, atol=1e-14, dense_output=True, max_step=0.02)
        if sol.success:
            for xa in (0.2, 0.4, 0.6):
                ergebnis['interpoliert'][f'{vz*xa:+.1f}'] = J_of(sys, sol.sol(vz*xa))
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
        pl(f'  k936 Interpoliert vs k936 Endpunkt: rel = {abs(ip - ep)/abs(ep):.3e}')
        pl(f'  k936 Interpoliert vs Wolfram Block 3:  rel = {abs(ip - wl_block3["-0.4"])/abs(wl_block3["-0.4"]):.3e}')
    return ergebnis

# ---------- Teil b: s = +1 ----------
XAS = (0.005, 0.01, 0.02, 0.05, 0.1)  # Nachtrag 3: bis 0.1; weiter ist TimeUp (k929 kam selbst nur bis 0.01-0.6 nicht)

def teil_b(M, C, ds):
    pl('\n################ Teil b (H661b): s = +1 (q = 5/3), Datensätze 1..3, Start Y0 (wie k929), eigener DOP853 ################')
    sys = Sys(M, C, 5/3)
    out = []
    for d in [x for x in ds if x['s'] == 1]:
        y0 = Y0_of(sys, d)
        pl(f'\n-- s = +1, Datensatz {d["k"]}: j_T = {d["jT"]:.17g} --')
        y1m = Y1_richardson(sys, y0, -1)
        pl(f'  Y1 (Richardson, Bericht): norm = {None if y1m is None else float(np.linalg.norm(y1m)):.6g} (numerisch instabil, Start bleibt Y0 wie in k929)')
        res = {'k': d['k'], 'jT': d['jT'], 'eps': {}, 'd1': {}}
        for eps in (1e-3, 1e-4):
            werte = {}; svals = {}
            for vz in (-1, 1):
                ystart = y0  # Nachtrag 3: unkorrigierter Start wie k929 (dort gegen Wolfram geprüft)
                pts = sorted([vz*b for b in XAS], reverse=(vz < 0))
                W, ok, sec = lauf_R_pts(sys, ystart, vz*eps, pts, rtol=1e-10, wall=WALL)
                for p, v in W.items():
                    werte[f'{p:+.4g}'] = v[1]
                    svals[f'{p:+.4g}'] = float(sys.unpack(v[0])[2])
                pl(f'  eps {eps:g}, vz {vz:+d}: {len(W)}/{len(pts)} Punkte erreicht ({sec:.1f} s)')
            res['eps'][f'{eps:g}'] = werte
            if werte:
                pl('    ' + ', '.join(f'x={k}: J={v:.6e}' for k, v in sorted(werte.items(), key=lambda kv: float(kv[0]))))
            # d1 (Nachtrag 3): Vorzeichenwechsel + J gegen t*x^3*s (s aus dem Zustand), rel < 1e-6
            neg = [k for k in werte if float(k) < 0]; pos = [k for k in werte if float(k) > 0]
            vz_ok = bool(neg and pos) and all(werte[k] > 0 for k in neg) and all(werte[k] < 0 for k in pos)
            jt_err = None
            if neg:
                k = max(neg, key=lambda k: abs(float(k)))
                x = float(k); t = T_ + x**3; s = svals[k]
                jt_err = abs(werte[k] - t*x**3*s)/abs(t*x**3*s)
            res['d1'][f'{eps:g}'] = {'vorzeichen_ok': vz_ok, 'J_vs_txs_err': jt_err}
            pl(f'  d1 eps {eps:g}: Vorzeichen ok = {vz_ok}' + (f', rel. |J - t x^3 s|/|t x^3 s| bei groesstem |x|<0 = {jt_err:.3e}' if jt_err is not None else ''))
        # d2 + d3 mit eps = 1e-4, ab groesstem erreichten negativen x
        werte = res['eps'].get('0.0001', {})
        neg = sorted([float(k) for k in werte if float(k) < 0])
        if neg:
            xmax = neg[-1]
            ystart = y0
            W, ok, sec = lauf_R_pts(sys, ystart, -1e-4, [xmax], rtol=1e-10, wall=WALL)
            if ok and xmax in W:
                y = W[xmax][0]
                u, H, s, R = sys.unpack(y)
                P = xmax**3 * R
                t0 = T_ + xmax**3
                z0 = np.concatenate([u.ravel(), H.ravel(), P.ravel()])
                # (S) vorwärts ab t0; Vergleichspunkte als x-Werte zwischen xmax und 0 (Nachtrag 4)
                try:
                    xs2 = [xmax*0.8, xmax*0.4, xmax*0.2]
                    d2 = {}
                    for x2 in xs2:
                        t = T_ + x2**3
                        _, zz, _, _ = dop853(sys.S_rhs, t0, t, z0, rtol=1e-9, atol=1e-11, wall=30.0)
                        uS = zz[:2*sys.n].reshape(sys.n, 2)
                        JS = sys.J(uS)
                        _, yR, _, _ = dop853(sys.R_rhs, -1e-4, x2, ystart, rtol=1e-10, atol=1e-12, wall=30.0)
                        JR = J_of(sys, yR)
                        d2[f'x={x2:.2e}'] = abs(JS - JR)/abs(JR) if JR != 0 else None
                    pl(f'  d2 ab x = {xmax:+.4g} (t0 = {t0:.9f}): ' + ', '.join(f'{k}: rel J = {v:.3e}' if v is not None else f'{k}: -' for k, v in d2.items()))
                    res['d2'] = d2
                except TimeUp:
                    pl(f'  d2: (S)-Lauf ab x = {xmax:+.4g} nicht fertig'); res['d2'] = None
                # d3: Rest auf 50 Punkten
                rests = []
                rng = np.random.default_rng(936)
                try:
                    for x in -xmax*rng.random(50):
                        if x == 0 or x > -1e-4: continue
                        t = T_ + x**3
                        _, y, _, _ = dop853(sys.R_rhs, -1e-4, x, ystart, rtol=1e-10, atol=1e-12, wall=30.0)
                        u, H, s, R = sys.unpack(y)
                        P = x**3*R
                        z = np.concatenate([u.ravel(), H.ravel(), P.ravel()])
                        rS = sys.S_rhs(t, z)
                        rR = sys.R_rhs(x, y)/(3*x**2)
                        rests.append(float(np.max(np.abs(rS - rR))))
                except TimeUp:
                    pl(f'  d3: TimeUp nach {len(rests)} Punkten')
                if rests:
                    pl(f'  d3: max Rest |S_rhs - (1/(3x^2)) R_rhs| auf {len(rests)} Punkten in ({xmax:+.4g}, -1e-4): {max(rests):.3e}')
                    res['d3_max'] = max(rests)
        out.append(res)
    return out

# ---------- Teil c ----------
def teil_c(M, C, ds):
    pl('\n################ Teil c (H661c): s = +1, Vorzeichen für x > 0 mit korrigiertem Start ################')
    sys = Sys(M, C, 5/3)
    c_out = []
    for d in [x for x in ds if x['s'] == 1]:
        y0 = Y0_of(sys, d)
        ystart = y0
        pts = sorted([b for b in XAS])
        W, ok, sec = lauf_R_pts(sys, ystart, 1e-4, pts, rtol=1e-10, wall=WALL)
        erg = {f'+{p:.4g}': (W[p][1] if p in W else None) for p in pts}
        pl(f'  Datensatz {d["k"]}: ' + ', '.join(f'x={k}: J={v:.6e}' if v is not None else f'x={k}: -' for k, v in erg.items()))
        c_out.append({'k': d['k'], 'pos': erg})
    return c_out

# ---------- mpmath-Referenz ----------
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
        u = [[mp.mpc(y[2*(i*2+k)], y[2*n + 2*(i*2+k)]) for k in range(2)] for i in range(n)]
        b = 4*n
        H = [[mp.mpc(y[b + (i*n+j)], y[b + n*n + (i*n+j)]) for j in range(n)] for i in range(n)]
        s = y[b + 2*n*n]
        o = b + 2*n*n + 1
        R = [[mp.mpc(y[o + (i*n+j)], y[o + n*n + (i*n+j)]) for j in range(n)] for i in range(n)]
        return u, H, s, R
    def f(x, y):
        u, H, s, R = unflat(y)
        t = 1 + x**3
        A = [[Mm[i][j] + H[i][j] for j in range(n)] for i in range(n)]
        trR2 = sum((R[i][j]*mp.conj(R[i][j])).real for i in range(n) for j in range(n))
        trH2 = sum((H[i][j]*mp.conj(H[i][j])).real for i in range(n) for j in range(n))
        G = x*x/t**3 - trR2/(2*t*abs(s)**2) + x*x*mp.mpf('0.5')*trH2/t   # q = 1
        du = [[-3j*(x*x*sum(A[i][l]*u[l][k] for l in range(n)) + G*sum(Cm[i][l]*u[l][k] for l in range(n))) for k in range(2)] for i in range(n)]
        dH = [[3*x**2*R[i][j]/abs(s) for j in range(n)] for i in range(n)]  # e = 2
        j = (1j*sum(mp.conj(u[i][k])*(sum(A[i][l]*Cm[l][j] for l in range(n)) - sum(Cm[i][l]*A[l][j] for l in range(n)))*u[j][k] for i in range(n) for j in range(n) for k in range(2))).real
        xds = 3*j/t - 3*s - 3*x**3*s/t
        xdR = [[-3*R[i][j] - 3*sum(u[i][k]*mp.conj(u[j][k]) for k in range(2)) - 3*x**3*s*H[i][j] for j in range(n)] for i in range(n)]
        return flat(du, dH, xds/x, [[v/x for v in row] for row in xdR])
    y0 = flat(u0, H0, s0, R0)
    x0 = mp.mpf('-1e-6') if xziel < 0 else mp.mpf('1e-6')
    x = x0; y = y0
    # Taylor-Reihe (odefun) stückeln: jeweils neues odefun ab dem letzten Punkt
    while (xziel - x)*mp.sign(xziel - x0) > 0:
        xn = x*mp.mpf('1.4') if abs(x) < mp.mpf('0.05') else x + (xziel - x)*mp.mpf('0.2')
        if (xziel - xn)*mp.sign(xziel - x0) > 0: xn = xziel
        F = mp.odefun(f, x, y, tol=mp.mpf('1e-18'), degree=6)
        y = F(xn)
        x = xn
    y = F(x) if False else y
    u, H, s, R = unflat(y)
    J = sum((mp.conj(u[i][k])*sum(Cm[i][j]*u[j][k] for j in range(n))).real for i in range(n) for j in range(n) for k in range(2))
    return J

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode == 'all':
        open(OUT, 'w').close()
        pl('H661 / k936 v2: Guard von H654 klären (Vorab fe60e1aa + Nachträge). Eigener DOP853 mit wall-Check.')
    m0, cd = lade_lauf()
    M, C = matrizen_n3(m0, cd)
    ds = daten(M, C)
    D = {}
    if os.path.exists(DAT) and mode != 'all':
        try: D = json.load(open(DAT))
        except Exception: D = {}
    if mode == 'all':
        for d in ds:
            pl(f"Datensatz s = {d['s']:+d}, k = {d['k']}: j_T = {d['jT']:.17g}")
        D['a'] = teil_a(M, C, ds)
        D['b'] = teil_b(M, C, ds)
        D['c'] = teil_c(M, C, ds)
    elif mode == 'c':
        D['c'] = teil_c(M, C, ds)
    if mode in ('all', 'mp'):
        pl('\n################ mpmath-Referenz (s = 0, Datensatz 1, x = -0.4) ################')
        d0 = [x for x in ds if x['s'] == 0 and x['k'] == 1][0]
        try:
            t0 = time.time()
            import mpmath as mp
            Jm = mpmath_ref(M, C, d0, -0.4)
            pl(f'  mpmath (dps 30) s = 0, x = -0.4: J = {mp.nstr(Jm, 20)}  ({time.time()-t0:.0f} s)')
            D['mp_s0_xm04'] = mp.nstr(Jm, 25)
        except Exception as e:
            pl(f'  mpmath-Referenz fehlgeschlagen: {e}')
            D['mp_s0_xm04'] = None
    json.dump(D, open(DAT, 'w'), separators=(',', ':'), default=lambda o: float(o) if isinstance(o, np.floating) else str(o))
    pl('\nFertig (Modus ' + mode + '). Ausgabe: k936_out.txt, k936_daten.json')

if __name__ == '__main__':
    main()
