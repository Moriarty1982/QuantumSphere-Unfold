# H647 / k922: Hält die Expansion unter der Rückwirkung an? Teile b, c und Kontrollen.
# Gleichung: i u' = [M0 + C g] u, g = f/(lambda J), f_q(t) = t0^(1+q) t^(-q), lambda = t0^4/J0, a^3 = lambda J/f.
# q = -1 (f = t) in theta: du/dtheta = -i (C + w M0) u, dt/dtheta = w = lambda J/f = a^3; q = 0 und ohne Rückwirkung direkt in t (DOP853).
# q = 1, 3: direkt in t scheitert der Löser (J wird winzig, g riesig; J aus u^+Cu ist dann nicht mehr auflösbar). Dort regularisiert:
# dsigma = (1 + g) dt, p = w/(1+w): du/dsigma = -i ((1-p) C + p M0) u, dt/dsigma = p, und s = ln J wird selbst integriert:
# ds/dsigma = J' (lambda/f) (1-p). J = e^s; die Abweichung |u^+Cu - e^s| wird als Kontrolle ausgewiesen.
# Schrittweite in sigma höchstens 0,5. Versuchsschritte mit t <= 0 (NaN) verwirft der Löser (RuntimeWarning).
# Ohne Rückwirkung (b4): i u' = [M0 + C/t^3] u, a^3 = lambda J/t, bis zur ersten Nullstelle von H.
# H = (J'/J + q/t)/3 mit J' = i Tr u^+[M0,C]u; Vorzeichen von H = Vorzeichen von h = J' + q J/t (J > 0).
# Mitintegriert Q = int (m - m0) f'/f^2 ds (Identität H646 Punkt 3).
# Bausteine wie in H646: per exec aus ../erkundung_flache_frames_sonden_2026_12_06/rueckwirkung_a3/k_rueckwirkung.py.
# Aufruf: OMP_NUM_THREADS=1 python k922_expansion_rueckwirkung.py  (schreibt k922_out.txt, k922_daten.json)
import os, sys, json, time, numpy as np
from multiprocessing import Pool
from scipy.integrate import DOP853

_me = os.path.abspath(__file__); HERE = os.path.dirname(_me); _H647 = HERE
_erk = os.path.join(os.path.dirname(HERE), 'erkundung_flache_frames_sonden_2026_12_06')
_base = os.path.join(_erk, 'rueckwirkung_a3', 'k_rueckwirkung.py')
_src = open(_base).read().rsplit('if __name__=="__main__":', 1)[0]
__file__ = _base; exec(_src); __file__ = _me; HERE = _H647
lines.clear()

OUT = []
def pl(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s, flush=True)
    open(os.path.join(_H647, 'k922_out.txt'), 'w').write("\n".join(OUT) + "\n")

assert np.abs(Cp - np.diag(np.diag(Cp))).max() < 1e-14
cq = np.rint(4 * np.diag(Cp).real); assert np.abs(4 * np.diag(Cp) - cq).max() < 1e-13
cd = cq / 4.0; C = np.diag(cd).astype(complex)
Sint = np.rint((M0 / 1j).real * np.sqrt(15)); assert np.abs(1j * Sint / np.sqrt(15) - M0).max() < 1e-13
M0x = 1j * Sint / np.sqrt(15)
COMM = M0x @ C - C @ M0x
T0 = T0_
TEND = 64.0
DT = 0.002
WALL_RUN = 300.0
TP = [1.0, 4.0, 16.0, 64.0]
TS = np.geomspace(T0, TEND, 1500)          # Stützstellen für das Bild
UNTER = 1e-6

def J_of(u): return float(np.real(np.vdot(u, cd[:, None] * u)))
class Wall(Exception): pass

def run(a):
    """a = (u0, q, rtol, tend, frei). frei=True: ohne Rückwirkung (Kopplung C/t^3), Abbruch bei erster Nullstelle von H."""
    u0, q, rtol, tend, frei = a
    t_w = time.time()
    J0 = J_of(u0); lam = T0 ** 4 / J0; m0 = float(np.vdot(u0, M0x @ u0).real); N2 = float(np.vdot(u0, u0).real)
    qa = -1 if frei else q                   # Ablesung: f = t0^(1+qa) t^(-qa)
    theta = (q == -1) and not frei
    sig = q in (1, 3) and not frei
    ll = np.log(lam)
    def lnf(t): return (1 + qa) * np.log(T0) - qa * np.log(t)
    def f_of(t): return T0 ** (1 + qa) * t ** (-qa)
    def rhs_theta(x, y):
        if time.time() - t_w > WALL_RUN: raise Wall()
        u = y[:32].reshape(16, 2); t = y[32].real
        Cu = cd[:, None] * u; Mu = M0x @ u
        J = np.vdot(u, Cu).real; m = np.vdot(u, Mu).real
        w = lam * J / t
        out = np.empty(34, complex)
        out[:32] = (-1j * (Cu + w * Mu)).ravel(); out[32] = w; out[33] = w * (m - m0) / t ** 2     # f = t: f'/f^2 = 1/t^2
        return out
    def rhs_t(t, y):
        if time.time() - t_w > WALL_RUN: raise Wall()
        u = y[:32].reshape(16, 2)
        Cu = cd[:, None] * u; Mu = M0x @ u
        m = np.vdot(u, Mu).real
        g = 1.0 / t ** 3 if frei else f_of(t) / (lam * np.vdot(u, Cu).real)
        out = np.empty(34, complex)
        out[:32] = (-1j * (Mu + g * Cu)).ravel(); out[32] = 1.0
        out[33] = -qa * t ** (qa - 1) / T0 ** (1 + qa) * (m - m0)
        return out
    res = dict(J0=J0, lam=lam, m0=m0, q=q, frei=frei, abort=None, steps=0, tfin=T0, tE=None, nsign=0, tpos=0.0,
               maxL=0.0, dJ=0.0, minlJ=0.0, mode=('sigma' if sig else 'theta' if theta else 't'), a0=T0, aend=None, a3min=None, a3max=None, bmin=1.0, bmax=1.0, pts=[], nrm=0.0,
               under=False, dtmax=0.0, tlow=0.0)
    def rhs_sig(x, y):
        if time.time() - t_w > WALL_RUN: raise Wall()
        u = y[:32].reshape(16, 2); t = y[32].real
        Cu = cd[:, None] * u; Mu = M0x @ u
        m = np.vdot(u, Mu).real
        Jd = np.real(1j * np.vdot(u, COMM @ u))
        lf = lnf(t); lw = ll + y[34].real - lf
        p = 1.0 / (1.0 + np.exp(-lw)) if lw > -700 else np.exp(lw)
        om = 1.0 / (1.0 + np.exp(lw)) if lw < 700 else np.exp(-lw)        # 1 - p
        out = np.empty(35, complex)
        out[:32] = (-1j * (om * Cu + p * Mu)).ravel(); out[32] = p
        out[33] = -q * t ** (q - 1) / T0 ** (1 + q) * (m - m0) * p
        out[34] = Jd * np.exp(ll - lf) * om
        return out
    y0 = np.zeros(35 if sig else 34, complex); y0[:32] = u0.ravel(); y0[32] = T0
    if sig: y0[34] = np.log(J0)
    Lser = np.full(len(TS), np.nan); Lser[0] = 0.0
    def quant(ys):                           # ys: (34 oder 35, n); liefert t, J, J', u, ln J
        U = ys[:32].T.reshape(-1, 16, 2)
        t = ys[32].real
        J = np.einsum('nij,i,nij->n', U.conj(), cd, U).real
        Jd = np.real(1j * np.einsum('nij,nij->n', U.conj(), np.matmul(COMM, U)))
        if sig:
            lJ = ys[34].real
            res['dJ'] = max(res['dJ'], float(np.max(np.abs(J - np.exp(lJ)))))
            J = np.exp(lJ)
        else:
            lJ = np.log(np.where(J > 0, J, np.nan))
        return t, J, Jd, U, lJ
    t_, J_, Jd_, _, _ = quant(y0[:, None]) if False else (np.array([T0]), np.array([J0]),
        np.array([float(np.real(1j * np.vdot(u0, COMM @ u0)))]), None, None)
    h_prev = float(Jd_[0] + qa * J_[0] / T0); res['h0'] = h_prev
    sgn_prev = 1 if h_prev > 0 else -1
    t_prev = T0; L_prev = 0.0
    tps = [t for t in TP if t <= tend]; ip = 0; done = False
    try:
        if theta: sol = DOP853(rhs_theta, 0.0, y0, 1e12, rtol=rtol, atol=rtol * 1e-3)
        elif sig: sol = DOP853(rhs_sig, 0.0, y0, 1e12, rtol=rtol, atol=rtol * 1e-3, max_step=0.5)
        else: sol = DOP853(rhs_t, T0, y0, tend, rtol=rtol, atol=rtol * 1e-3)
        while not done:
            x_old = sol.t; t_old = sol.y[32].real
            sol.step(); res['steps'] += 1
            if sol.status == 'failed': res['abort'] = 'Loeser'; break
            den = sol.dense_output()
            t_new = sol.y[32].real
            n = max(4, int(np.ceil((t_new - t_old) / DT * 1.25)))
            if sig: n = max(n, int(np.ceil((sol.t - x_old) / 0.2)))
            xs = x_old + (sol.t - x_old) * np.arange(1, n + 1) / n
            ys = den(xs); ys[:, -1] = sol.y
            t, J, Jd, U, lJ = quant(ys)
            def bis(xa, xb, fun):            # fun wechselt auf [xa, xb] das Vorzeichen
                sa = fun(den(xa)) > 0
                for _ in range(60):
                    mid = 0.5 * (xa + xb)
                    if mid <= xa or mid >= xb: break
                    if (fun(den(mid)) > 0) == sa: xa = mid
                    else: xb = mid
                return xb
            if t[-1] >= tend - 1e-12:        # auf tend abschneiden
                if theta or sig:
                    xe = bis(x_old, sol.t, lambda y: y[32].real - tend)
                    keep = xs < xe
                    xs = np.append(xs[keep], xe)
                    ys = np.column_stack([ys[:, keep], den(xe)])
                    t, J, Jd, U, lJ = quant(ys); t[-1] = tend
                done = True
            if not sig and np.any(J <= 0): res['abort'] = 'J<=0'; break
            h = Jd + qa * J / t
            L = (lJ + ll - lnf(t) - 3 * np.log(T0)) / 3.0      # ln(a/a0)
            res['maxL'] = max(res['maxL'], float(L.max()))
            tt = np.concatenate(([t_prev], t)); hh = np.concatenate(([h_prev], h))
            d = np.diff(tt); res['dtmax'] = max(res['dtmax'], float(d.max()))
            # Zeit mit H > 0 (lineare Interpolation an den Vorzeichenwechseln)
            ha, hb = hh[:-1], hh[1:]
            fr = np.where((ha > 0) & (hb > 0), 1.0, 0.0)
            mix = (ha > 0) != (hb > 0)
            fr[mix] = np.maximum(ha[mix], hb[mix]) / (np.abs(ha[mix]) + np.abs(hb[mix]))
            res['tpos'] += float(np.sum(fr * d))
            sg = np.where(h > 0, 1, -1)
            full = np.concatenate(([sgn_prev], sg))
            ch = np.nonzero(full[1:] != full[:-1])[0]
            res['nsign'] += int(len(ch))
            if len(ch) and res['tE'] is None:
                k = ch[0]; xa = x_old if k == 0 else xs[k - 1]; xb = xs[k]
                def hfun(y):
                    tv, Jv, Jdv, _, _ = quant(y[:, None]); return float(Jdv[0] + qa * Jv[0] / tv[0])
                res['tE'] = float(den(bis(xa, xb, hfun))[32].real)
                if frei: done = True
            res['minlJ'] = min(res['minlJ'], float(lJ.min() - np.log(J0)))
            if lJ.min() - np.log(J0) < np.log1p(-UNTER): res['under'] = True
            res['nrm'] = max(res['nrm'], float(np.abs(np.einsum('nij,nij->n', U.conj(), U).real - N2).max()))
            res['bmin'] = min(res['bmin'], float(np.exp(L.min()))); res['bmax'] = max(res['bmax'], float(np.exp(L.max())))
            late = t >= 32.0
            if late.any():
                r_ = 3 * L[late]                  # ln(a^3/a0^3)
                res['tlow'] += float(np.sum(d[late & (L < 0)]))     # nachträglich: t-Dauer mit a < a0 auf [32, 64]
                res['a3min'] = float(r_.min()) if res['a3min'] is None else min(res['a3min'], float(r_.min()))
                res['a3max'] = float(r_.max()) if res['a3max'] is None else max(res['a3max'], float(r_.max()))
            m_ = (TS > t_prev) & (TS <= t[-1])
            if m_.any(): Lser[m_] = np.interp(TS[m_], tt, np.concatenate(([L_prev], L)))
            while ip < len(tps) and t[-1] >= tps[ip] - 1e-12:
                tp = tps[ip]
                if theta or sig: y = den(bis(x_old, sol.t, lambda y: y[32].real - tp)) if tp < t_new else ys[:, -1]
                else: y = den(tp) if tp < t_new else sol.y
                u = y[:32].reshape(16, 2)
                Jp = J_of(u); mp = float(np.vdot(u, M0x @ u).real); Q = float(y[33].real); ft = f_of(tp)
                if sig: Jp = float(np.exp(y[34].real)); Lp = float(y[34].real - np.log(J0))
                else: Lp = float(np.log(Jp / J0))
                A = lam * (mp - m0) / ft; B = lam * Q; R = -(A + B); sc = max(abs(A), abs(B))
                res['pts'].append(dict(t=tp, J=Jp, m=mp, a3=lam * Jp / ft, L=Lp, R=R, dev=abs(Lp - R),
                                       rel=abs(Lp - R) / sc if sc > 0 else 0.0))
                ip += 1
            res['tfin'] = float(t[-1]); res['aend'] = float(T0 * np.exp(L[-1])); res['Jfin'] = float(J[-1]); res['Laend'] = float(L[-1])
            t_prev, h_prev, sgn_prev, L_prev = float(t[-1]), float(h[-1]), int(sg[-1]), float(L[-1])
            if sol.status == 'finished': done = True
    except Wall:
        res['abort'] = 'Zeit'
    res['sec'] = time.time() - t_w
    res['Lser'] = Lser
    return res

def pooled(args, name):
    t = time.time()
    with Pool(4) as pool: R = pool.map(run, args, chunksize=1)
    print(f"   [{name}: {len(args)} Läufe, {time.time()-t:.0f} s]", flush=True)
    return R

def pct(v): return "/".join(f"{x:.4g}" for x in np.percentile(v, [10, 50, 90]))
def PF(b): return 'PASS' if b else 'FAIL'
def done_ok(r): return r['abort'] is None and r['tfin'] >= TEND - 1e-9
def decisions(r):
    if r['frei']: return (r['tE'] is not None and r['tE'] < 64,)
    return (r['tE'] is not None and r['tE'] < 64, r['aend'] < r['a0'], r['maxL'] < 1, r['aend'] > r['a0'],
            r['nsign'] >= 3, r['a3min'] < np.log(1e3), r['a3max'] > np.log(1e4))

if __name__ == "__main__":
    t_all = time.time()
    pl("H647 / k922: Expansion unter der Rückwirkung")
    with open('/proc/meminfo') as fh:
        mi = {l.split(':')[0]: int(l.split()[1]) for l in fh}
    pl(f"Freier Arbeitsspeicher vor dem Lauf: verfügbar {mi['MemAvailable']/1e6:.2f} GB, frei {mi['MemFree']/1e6:.2f} GB; 4 Prozesse, OMP_NUM_THREADS = {os.environ.get('OMP_NUM_THREADS')}")
    pl(f"t0 = {T0}; bis t = {TEND:g}; rtol 1e-9, atol 1e-12; DOP853; q = -1 in theta, q = 0 und ohne Rückwirkung in t, q = 1, 3 in sigma mit s = ln J (t-Löser scheiterte dort, s. Kopf); Abtastung dt <= {DT}; Grenze {WALL_RUN:.0f} s je Lauf")
    S = hitsC(647, Cp)
    J0s = [J_of(u) for u in S]
    pl(f"Saat 647, Gruppe S (hitsC, Klasse B, e8): {len(S)} Starts; J0 min {min(J0s):.3e}, Median {np.median(J0s):.3e}, max {max(J0s):.3e}")
    N = len(S)
    MODES = [(-1, False), (0, False), (1, False), (3, False), (-1, True)]
    NAME = {(-1, False): 'q=-1 (f=t)', (0, False): 'q=0', (1, False): 'q=1', (3, False): 'q=3', (-1, True): 'ohne Rückwirkung'}
    R = {}
    for q, fr in MODES:
        R[(q, fr)] = pooled([(u, q, 1e-9, TEND, fr) for u in S], NAME[(q, fr)])

    pl("\n== Abschluss der Läufe ==")
    for k in MODES:
        rs = R[k]
        ab = [(i, r['abort'], r['tfin']) for i, r in enumerate(rs) if r['abort'] is not None]
        if k[1]:
            okn = sum(r['tE'] is not None for r in rs)
            pl(f"{NAME[k]}: erste Nullstelle von H gefunden in {okn} von {N}; Abbrüche {len(ab)}")
        else:
            pl(f"{NAME[k]}: bis t = 64 fertig {sum(done_ok(r) for r in rs)} von {N}; Abbrüche {len(ab)}")
        for i, why, tf in ab: pl(f"   Abbruch Lauf {i}: {why} bei t = {tf:.4f}")
        pl(f"   Schritte Median {np.median([r['steps'] for r in rs]):.0f}, max {max(r['steps'] for r in rs)}; Laufzeit Median {np.median([r['sec'] for r in rs]):.1f} s, max {max(r['sec'] for r in rs):.1f} s; "
           f"größter Abtastabstand {max(r['dtmax'] for r in rs):.4g}; kleinstes ln(J/J0) {min(r['minlJ'] for r in rs):.4g}; max |u^+Cu - e^s| {max(r['dJ'] for r in rs):.1e}")

    A = R[(-1, False)]; F = R[(-1, True)]; Z = R[(0, False)]; W1 = R[(1, False)]; W3 = R[(3, False)]
    pl("\n== Kriterien (Wortlaut Vorab) ==")
    # b1
    nb1 = sum(r['tE'] is not None and r['tE'] < 64 for r in A)
    tE = [r['tE'] for r in A if r['tE'] is not None]
    pl(f"b1: {PF(nb1 == N)}  (f = t: t_E < 64 in {nb1} von {N} Läufen; t_E min {min(tE):.4f}, max {max(tE):.4f}; Schwelle: alle)")
    nb2 = sum(done_ok(r) and r['aend'] < r['a0'] for r in A)
    pl(f"b2: {PF(nb2 >= 0.8 * N)}  (f = t: a(64) < a(t0) in {nb2} von {N} = {100*nb2/N:.2f} %; a(64)/a0 min {min(r['aend']/r['a0'] for r in A):.4f}, max {max(r['aend']/r['a0'] for r in A):.4f}; Schwelle mindestens 80 %)")
    mL = [r['maxL'] for r in A]
    pl(f"b3: {PF(np.median(mL) < 1)}  (f = t: Median max ln(a/a0) = {np.median(mL):.4f} e-Falten; min {min(mL):.4f}, max {max(mL):.4f}; Schwelle Median < 1)")
    tF = [r['tE'] for r in F if r['tE'] is not None]
    mA, mF = np.median(tE), np.median(tF)
    pl(f"b4: ohne Kriterium: Median t_E mit Rückwirkung {mA:.4f} ({len(tE)} Läufe), ohne Rückwirkung {mF:.4f} ({len(tF)} Läufe); Verhältnis {mA/mF:.4f} ('verlängert' ab 1,5: {'ja' if mA/mF >= 1.5 else 'nein'})")
    pl(f"    Verhältnis t_E(mit)/t_E(ohne) je Start 10/50/90 %: {pct([a['tE']/b['tE'] for a, b in zip(A, F) if a['tE'] and b['tE']])}")
    n1 = sum(done_ok(r) and r['aend'] > r['a0'] for r in W1); n3 = sum(done_ok(r) and r['aend'] > r['a0'] for r in W3)
    pl(f"c1: {PF(n1 >= 0.9 * N and n3 >= 0.9 * N)}  (a(64) > a(t0): q = 1 {n1} von {N} = {100*n1/N:.2f} %, q = 3 {n3} von {N} = {100*n3/N:.2f} %; Schwelle je mindestens 90 %)")
    n2 = sum(r['nsign'] >= 3 for r in W3)
    pl(f"c2: {PF(n2 >= 0.9 * N)}  (q = 3: mindestens 3 Vorzeichenwechsel von H auf (t0, 64] in {n2} von {N} = {100*n2/N:.2f} %; Zahl min {min(r['nsign'] for r in W3)}, Median {np.median([r['nsign'] for r in W3]):g}, max {max(r['nsign'] for r in W3)}; Schwelle mindestens 90 %)")
    lo = np.median([r['a3min'] for r in W3]); hi = np.median([r['a3max'] for r in W3]); l10 = np.log(10)
    pl(f"c3: {PF(lo < np.log(1e3) and hi > np.log(1e4))}  (q = 3 auf [32, 64]: Median min a^3/a0^3 = 10^({lo/l10:.5g}) (Schwelle < 1e3: {PF(lo < np.log(1e3))}), Median max a^3/a0^3 = 10^({hi/l10:.5g}) = {np.exp(hi):.4g} (Schwelle > 1e4: {PF(hi > np.log(1e4))}))")
    pl(f"    q = 3: log10 min a^3/a0^3 10/50/90 % {pct([r['a3min']/l10 for r in W3])}; max a^3/a0^3 10/50/90 % {pct([np.exp(r['a3max']) for r in W3])}; a(64)/a0 {pct([r['aend']/r['a0'] for r in W3])}; ln(a(64)/a0) {pct([r['Laend'] for r in W3])}")
    pl(f"    q = 3: Läufe mit min a^3/a0^3 < 1e3: {sum(r['a3min'] < np.log(1e3) for r in W3)}, mit max > 1e4: {sum(r['a3max'] > np.log(1e4) for r in W3)} von {N}")
    pl(f"    q = 1: a(64)/a0 10/50/90 % {pct([r['aend']/r['a0'] for r in W1])}")
    pl(f"q = 0 (ohne Kriterium): min a(t)/a0 je Lauf: Median {np.median([r['bmin'] for r in Z]):.4f}, kleinstes {min(r['bmin'] for r in Z):.4f}; "
       f"max a(t)/a0 je Lauf: Median {np.median([r['bmax'] for r in Z]):.4f}, größtes {max(r['bmax'] for r in Z):.4f}; a(64)/a0 {pct([r['aend']/r['a0'] for r in Z])}")

    pl("\n== Zusatzgrößen (ohne Kriterium) ==")
    for k in MODES[:4]:
        rs = R[k]
        t_ = [r['tE'] for r in rs if r['tE'] is not None]
        ntp = [r['tpos'] / (r['tfin'] - T0) for r in rs]
        pl(f"{NAME[k]}: t_E 10/50/90 % {pct(t_)} ({len(t_)} von {N}); Zeitanteil H > 0 auf [t0, 64] 10/50/90 % {pct(ntp)}; Vorzeichenwechsel von H: Median {np.median([r['nsign'] for r in rs]):g}, min {min(r['nsign'] for r in rs)}, max {max(r['nsign'] for r in rs)}")
    pl(f"ohne Rückwirkung: t_E 10/50/90 % {pct(tF)}")
    for k in ((1, False), (3, False)):
        v = [abs(p_['L']) / (4 * r['lam'] * (2 / (T0 ** (1 + k[0]) * p_['t'] ** (-k[0])) - 1 / T0)) for r in R[k] for p_ in r['pts']]
        pl(f"{NAME[k]}: |ln J - ln J0| / [4 lambda (2/f(t) - 1/f(t0))] an den Prüfpunkten, größtes {max(v):.4e}")
    rat = [r['aend'] ** 3 * r['tfin'] / (r['a0'] ** 3 * T0) for r in A]
    pl(f"f = t: a^3(64)*64/(a^3(t0)*t0) = J(64)/J0, 10/50/90 % {pct(rat)}; min {min(rat):.4f}, max {max(rat):.4f}")
    bound = [r['maxL'] / (8 * r['lam'] / 3) for r in A]
    pl(f"f = t: max ln(a/a0)/(8 lambda/3) größtes {max(bound):.4e}; lambda 10/50/90 % {pct([r['lam'] for r in A])}")

    pl("\n== Kontrollen ==")
    for k in MODES:
        nd = max(r['nrm'] for r in R[k])
        pl(f"Normdrift {NAME[k]}: max |N^2(t) - N^2(t0)| = {nd:.2e}")
    pl("rtol 1e-11 gegen 1e-9, 10 Läufe (die ersten 10 aus S) je Modus:")
    R11 = {}
    for k in MODES:
        rs = pooled([(u, k[0], 1e-11, TEND, k[1]) for u in S[:10]], 'rtol11 ' + NAME[k]); R11[k] = rs
        same = sum(decisions(a) == decisions(b) for a, b in zip(rs, R[k][:10]))
        dtE = max(abs(a['tE'] - b['tE']) for a, b in zip(rs, R[k][:10]) if a['tE'] and b['tE'])
        s = f"  {NAME[k]}: gleiche Entscheidungen {same} von 10; max |Delta t_E| {dtE:.2e}; Abbrüche {sum(a['abort'] is not None for a in rs)}"
        if not k[1]:
            s += (f"; max rel. Abw. J(64) {max(abs(a['Jfin']-b['Jfin'])/a['Jfin'] for a, b in zip(rs, R[k][:10])):.2e}"
                  f"; gleiche Zahl der H-Wechsel {sum(a['nsign']==b['nsign'] for a, b in zip(rs, R[k][:10]))} von 10")
        pl(s)
    pl("Identität H646 Punkt 3 an t = 1, 4, 16, 64 (alle Läufe aus S):")
    for k in MODES[:4]:
        ap = [p_ for r in R[k] for p_ in r['pts']]
        ok = sum(p_['dev'] <= 1e-6 or p_['rel'] <= 1e-4 for p_ in ap)
        pl(f"  {NAME[k]}: {len(ap)} Punkte; abs <= 1e-6 oder rel <= 1e-4 (Maß wie k921): {ok}; max abs {max(p_['dev'] for p_ in ap):.2e}; max rel {max(p_['rel'] for p_ in ap):.2e}")
    S6 = hitsC(646, Cp)
    R6 = pooled([(u, -1, 1e-9, 32.0, False) for u in S6], 'Saat 646')
    pl(f"Saat 646, f = t, bis t = 32: {len(S6)} Läufe, Unterschreitungen von J0 (J < J0(1 - 1e-6)): {sum(r['under'] for r in R6)}; Abbrüche {sum(r['abort'] is not None for r in R6)}; "
       f"fertig {sum(r['tfin'] >= 32 - 1e-9 for r in R6)}; kleinstes J/J0 {np.exp(min(r['minlJ'] for r in R6)):.6f}")

    pl("\n== Gegenprobe-Starts (Hauptlauf rtol 1e-9) ==")
    ex = []
    for i in range(3):
        u = S[i]
        ent = [[a_, b_, float(u[a_, b_].real), float(u[a_, b_].imag)] for a_ in range(16) for b_ in range(2) if abs(u[a_, b_]) > 0]
        ex.append(dict(name=f"S{i}", entries=ent))
        pl(f"S{i}: u0 " + "; ".join(f"[{a_+1},{b_+1}] = ({x:.17g}, {y:.17g})" for a_, b_, x, y in ent))
        for q, nm in ((-1, 'qm1'), (1, 'q1'), (3, 'q3')):
            r = R[(q, False)][i]
            for p_ in r['pts']:
                pl(f"S{i}_{nm}_J{p_['t']:g} = {p_['J']:.12e}")
                pl(f"S{i}_{nm}_A{p_['t']:g} = {p_['a3']:.12e}")
            if q == -1: pl(f"S{i}_{nm}_tE = {r['tE']:.12e}")

    pl("\n== Nachkontrollen (nachträglich, ohne Kriterium) ==")
    for k in MODES[:4]:
        v = [r['tlow'] / 32.0 for r in R[k]]
        pl(f"{NAME[k]}: Anteil der t-Zeit auf [32, 64] mit a < a0, 10/50/90 % {pct(v)}")
    pl("Konvergenz an den Gegenprobe-Starts: rtol 1e-13 (Werte *_fein) gegen 1e-9:")
    fargs = [(S[i], q, 1e-13, TEND, False) for i in range(3) for q in (-1, 1, 3)]
    RF = pooled(fargs, 'fein')
    k_ = 0
    for i in range(3):
        for q, nm in ((-1, 'qm1'), (1, 'q1'), (3, 'q3')):
            r = RF[k_]; k_ += 1
            for p_ in r['pts']:
                pl(f"S{i}_{nm}_J{p_['t']:g}_fein = {p_['J']:.12e}")
                pl(f"S{i}_{nm}_A{p_['t']:g}_fein = {p_['a3']:.12e}")
            if q == -1: pl(f"S{i}_{nm}_tE_fein = {r['tE']:.12e}")
            pl(f"S{i}_{nm}: max rel. Abw. J (1e-9 gegen 1e-13) = {max(abs(a['J'] - b['J']) / b['J'] for a, b in zip(R[(q, False)][i]['pts'], r['pts'])):.2e}")
    pl("q = 1, 3: direkt in t mit J = u^+Cu (ohne sigma, ohne s = ln J) bis t = 1, rtol 1e-12, gegen den Hauptlauf:")
    for i in range(3):
        for q in (1, 3):
            u0 = S[i]; lam = T0 ** 4 / J_of(u0)
            def f(t, y):
                u = y.reshape(16, 2)
                g = T0 ** (1 + q) * t ** (-q) / (lam * J_of(u))
                return (-1j * (M0x @ u + g * (cd[:, None] * u))).ravel()
            sol = DOP853(f, T0, u0.ravel().astype(complex), 1.0, rtol=1e-12, atol=1e-15)
            while sol.status == 'running': sol.step()
            Jd_ = J_of(sol.y.reshape(16, 2)); Jm = R[(q, False)][i]['pts'][0]['J']
            pl(f"  S{i} q = {q}: Status {sol.status}, J(1) = {Jd_:.12e}, rel. Abw. zum Hauptlauf {abs(Jd_ - Jm) / Jm:.2e}")
    keys = ('J0', 'lam', 'm0', 'tE', 'nsign', 'tpos', 'tfin', 'maxL', 'aend', 'a3min', 'a3max', 'bmin', 'bmax', 'abort', 'steps', 'sec', 'nrm', 'minlJ', 'dJ', 'mode', 'pts', 'under', 'tlow')
    strip = lambda rs: [{k: r[k] for k in keys} for r in rs]
    D = dict(runs={NAME[k]: strip(R[k]) for k in MODES}, rtol11={NAME[k]: strip(R11[k]) for k in MODES}, S646=strip(R6),
             starts=[[[int(a_), int(b_), float(u[a_, b_].real), float(u[a_, b_].imag)] for a_ in range(16) for b_ in range(2) if abs(u[a_, b_]) > 0] for u in S],
             gegen=ex, Sint=Sint.astype(int).tolist(), C4=cq.astype(int).tolist())
    D['bild'] = dict(t=TS.tolist())
    for k, nm in (((-1, False), 'qm1'), ((3, False), 'q3')):
        M = np.array([r['Lser'] for r in R[k]])
        D['bild'][nm] = dict(median=np.median(M, axis=0).tolist(), linien=M[:30].tolist(), nan=int(np.isnan(M).sum()))
    json.dump(D, open(os.path.join(_H647, 'k922_daten.json'), 'w'))
    pl(f"Gesamtlaufzeit {time.time()-t_all:.0f} s")
