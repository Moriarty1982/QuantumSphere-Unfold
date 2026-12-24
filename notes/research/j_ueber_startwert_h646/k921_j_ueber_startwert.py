# H646 / k921: Warum fällt J unter der Rückwirkung nie unter den Startwert? Teile b, c1, c2, c3 und Kontrollen.
# Gleichung: i u' = [M0 + C f(t)/(lambda J)] u, lambda = t0^4/J0, gerechnet in theta: du/dtheta = -i (C + w M0) u,
# dt/dtheta = w = lambda J / f(t); mitintegriert Q = int (m - m0) f'/f^2 ds.  f = t0 + (t - t0)/tau (tau = 1: f = t; tau = inf: f = t0).
# Bausteine wie in H538/H645: per exec aus ../erkundung_flache_frames_sonden_2026_12_06/rueckwirkung_a3/k_rueckwirkung.py.
# Aufruf: OMP_NUM_THREADS=1 python k921_j_ueber_startwert.py  (4 Prozesse; schreibt k921_out.txt, k921_daten.json)
import os, sys, json, time, numpy as np
from multiprocessing import Pool
from scipy.integrate import DOP853

_me = os.path.abspath(__file__); HERE = os.path.dirname(_me); _H646 = HERE
_erk = os.path.join(os.path.dirname(HERE), 'erkundung_flache_frames_sonden_2026_12_06')
_base = os.path.join(_erk, 'rueckwirkung_a3', 'k_rueckwirkung.py')
_src = open(_base).read().rsplit('if __name__=="__main__":', 1)[0]
__file__ = _base; exec(_src); __file__ = _me; HERE = _H646
lines.clear()

OUT = []
def pl(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s, flush=True)
    open(os.path.join(_H646, 'k921_out.txt'), 'w').write("\n".join(OUT) + "\n")

assert np.abs(Cp - np.diag(np.diag(Cp))).max() < 1e-14
cq = np.rint(4 * np.diag(Cp).real); assert np.abs(4 * np.diag(Cp) - cq).max() < 1e-13
cd = cq / 4.0; C = np.diag(cd).astype(complex)
Sint = np.rint((M0 / 1j).real * np.sqrt(15)); assert np.abs(1j * Sint / np.sqrt(15) - M0).max() < 1e-13
M0x = 1j * Sint / np.sqrt(15)
COMM = M0x @ C - C @ M0x
EV = [-0.25, 0.0, 0.25]
PR = {c: np.diag((cd == c).astype(float)) for c in EV}
DS = [-0.5, -0.25, 0.25, 0.5]
KAPPA_N = float(sum(np.linalg.norm(sum(PR[a] @ COMM @ PR[b] for a in EV for b in EV if a - b == d), 2) / abs(d) for d in DS))
NM0 = float(np.linalg.norm(M0x, 2))
T0 = T0_
TP = [1.0, 2.0, 4.0, 8.0, 16.0, 32.0]
WALL_RUN = 300.0
UNTER = 1e-6

def J_of(u): return float(np.real(np.vdot(u, cd[:, None] * u)))
def Jdot(u): return float(np.real(1j * np.vdot(u, COMM @ u)))
def m_of(u): return float(np.real(np.vdot(u, M0x @ u)))
class Wall(Exception): pass

def run(a):
    u0, tau, rtol, tend = a
    inv = 0.0 if tau is None else 1.0 / tau          # tau = None: f fest = t0
    t_w = time.time()
    J0 = J_of(u0); lam = T0 ** 4 / J0; m0 = m_of(u0); N2 = float(np.vdot(u0, u0).real)
    thr = J0 * (1 - UNTER)
    bnd = 2 * lam * NM0 * N2 / T0
    def f_of(t): return T0 + (t - T0) * inv
    def rhs(x, y):
        if time.time() - t_w > WALL_RUN: raise Wall()
        u = y[:32].reshape(16, 2); t = y[32].real
        Cu = cd[:, None] * u; Mu = M0x @ u
        J = np.vdot(u, Cu).real; m = np.vdot(u, Mu).real
        ft = f_of(t); w = lam * J / ft
        out = np.empty(34, complex)
        out[:32] = (-1j * (Cu + w * Mu)).ravel(); out[32] = w; out[33] = w * (m - m0) * inv / ft ** 2
        return out
    U_ = lambda y: y[:32].reshape(16, 2)
    y0 = np.zeros(34, complex); y0[:32] = u0.ravel(); y0[32] = T0
    res = dict(J0=J0, lam=lam, m0=m0, H=None, pts=[], Jmin=None, tmin=None, under=False, t_under=None, abort=None,
               maxL=0.0, maxL_bnd=0.0, maxL_645=0.0, nrm=0.0, Edrift=0.0, steps=0, tfin=T0, Jfin=J0, wmin=None)
    E0 = m0 + (T0 / lam) * np.log(J0) if tau is None else None
    def bis(den, a_, b_, g):                        # g(a_) <= 0 < g(b_)
        for _ in range(60):
            mid = 0.5 * (a_ + b_)
            if mid <= a_ or mid >= b_: break
            if g(den(mid)) > 0: b_ = mid
            else: a_ = mid
        return b_
    def setmin(J, t):
        if res['Jmin'] is None or J < res['Jmin']: res['Jmin'], res['tmin'] = float(J), float(t)
    ip = 0; tps = [t for t in TP if t <= tend]
    x_prev = 0.0; J_prev = J0; done = False
    try:
        sol = DOP853(rhs, 0.0, y0, 1e12, rtol=rtol, atol=rtol * 1e-3)
        while not done:
            x_old = sol.t; y_old = sol.y.copy()
            sol.step(); res['steps'] += 1
            if sol.status == 'failed': res['abort'] = 'Loeser'; break
            den = sol.dense_output()
            xs = [x_old + (sol.t - x_old) * k / 4 for k in range(5)]
            ys = [y_old] + [den(x) for x in xs[1:4]] + [sol.y.copy()]
            cand = []                                # (x, y, art): art 0 Stützstelle, 1 lokales Minimum, 2 Prüfzeit
            for k in range(4):
                xa, xb, ya, yb = xs[k], xs[k + 1], ys[k], ys[k + 1]
                cand.append((xb, yb, 0))
                if Jdot(U_(ya)) < 0 <= Jdot(U_(yb)):
                    xm = bis(den, xa, xb, lambda y: Jdot(U_(y))); cand.append((xm, den(xm), 1))
            k = ip
            while k < len(tps) and ys[-1][32].real >= tps[k]:
                tp = tps[k]; xc = bis(den, x_old, sol.t, lambda y: y[32].real - tp); cand.append((xc, den(xc), 2)); k += 1
            cand.sort(key=lambda c: (c[0], c[2]))
            for x, y, art in cand:
                u = U_(y); t = y[32].real
                if t > tps[-1] + 1e-9: done = True; break
                J = J_of(u); m = m_of(u)
                if J <= 0: res['abort'] = 'J<=0'; done = True; break
                L = np.log(J / J0)
                res['maxL'] = max(res['maxL'], abs(L)); res['maxL_bnd'] = max(res['maxL_bnd'], abs(L) / bnd)
                if t > T0 * (1 + 1e-12):
                    res['maxL_645'] = max(res['maxL_645'], abs(L) / (lam * N2 * KAPPA_N * (2 / T0 + 2 * np.log(t / T0))))
                res['nrm'] = max(res['nrm'], abs(float(np.vdot(u, u).real) - N2))
                if tau is None: res['Edrift'] = max(res['Edrift'], abs(m + (T0 / lam) * np.log(J) - E0))
                if J < thr and not res['under']:
                    xh = x if J_prev < thr else bis(den, max(x_prev, x_old), x, lambda y: thr - J_of(U_(y)))
                    res['under'] = True; res['t_under'] = float(den(xh)[32].real)
                if art == 1: setmin(J, t)
                res['tfin'] = float(t); res['Jfin'] = float(J)
                if art == 2 and ip < len(tps) and abs(t - tps[ip]) < 1e-6:
                    tp = tps[ip]; ft = f_of(t); Q = y[33].real
                    A = lam * (m - m0) / ft; B = lam * Q; R = -(A + B); dev = abs(L - R); sc = max(abs(A), abs(B))
                    res['pts'].append(dict(t=tp, J=float(J), m=float(m), Q=float(Q), L=float(L), R=float(R), dev=float(dev),
                                           rel=float(dev / sc) if sc > 0 else 0.0, ok=bool(dev <= 1e-6 or (sc > 0 and dev / sc <= 1e-4)),
                                           bnd=float(bnd), bnd645=float(lam * N2 * KAPPA_N * (2 / T0 + 2 * np.log(tp / T0))),
                                           Jmin_bis=float(min(J, res['Jmin'] if res['Jmin'] is not None else J))))
                    ip += 1
                    if ip == len(tps): setmin(J, t); done = True; break
                x_prev, J_prev = x, J
    except Wall:
        res['abort'] = 'Zeit'
    res['sec'] = time.time() - t_w
    return res

def draws_646(seed):
    rng = np.random.default_rng(seed)
    d = [(A, B, rng.uniform(0, np.pi / 2), rng.uniform(0, 2 * np.pi)) for A in plus for B in minus for _ in range(400)]
    S, Ua, UH = [], [], []; cnt = dict(total=len(d), S=0, Ua=0, UH=0)
    for k, (A, B, th, ph) in enumerate(d):
        u = np.zeros((16, 2), complex); u[A, 0] = 1; u[B, 1] = np.cos(th); u[e8, 1] = np.exp(1j * ph) * np.sin(th)
        J, Jd, Jdd = jets(M0, Cp, u)
        ok, H, acc = crit(J, Jd, Jdd)
        if ok: S.append(u); cnt['S'] += 1
        if J > 0 and Jd > 0 and acc <= 0:
            cnt['Ua'] += 1
            if len(Ua) < 300: Ua.append(u)
        if J > 0 and Jd > 0 and acc > 0 and H <= 0:
            cnt['UH'] += 1
            if len(UH) < 300: UH.append(u)
    return S, Ua, UH, cnt

def pooled(args, name):
    t = time.time()
    with Pool(4) as pool: R = pool.map(run, args, chunksize=1)
    print(f"   [{name}: {len(args)} Läufe, {time.time()-t:.0f} s]", flush=True)
    return R

def share(R):
    n = len(R); u = sum(r['under'] for r in R); und = sum(r['abort'] is not None and not r['under'] for r in R)
    return u, n, und

def report(R, name):
    u, n, und = share(R)
    tu = [r['t_under'] for r in R if r['under']]
    ab = sum(r['abort'] is not None for r in R)
    pl(f"{name}: Unterschreitung in {u} von {n} Läufen = {100*u/n:.2f} %; unentschieden {und}; Abbrüche {ab}" +
       (f" ({', '.join(sorted(set(str(r['abort']) for r in R if r['abort'])))})" if ab else "") +
       (f"; erste Unterschreitung t: Median {np.median(tu):.4f}, min {min(tu):.4f}, max {max(tu):.4f}" if tu else ""))
    q = [r['Jmin'] / r['J0'] for r in R if r['Jmin'] is not None]
    pl(f"   kleinstes lokales Minimum bzw. Endwert J/J0 je Lauf: Median {np.median(q):.4f}, kleinstes {min(q):.4e}, größtes {max(q):.4f}; "
       f"Normdrift max {max(r['nrm'] for r in R):.1e}; größtes |L|/(8 lambda) {max(r['maxL_bnd'] for r in R):.4e}; "
       f"Laufzeit je Lauf Median {np.median([r['sec'] for r in R]):.1f} s, max {max(r['sec'] for r in R):.1f} s")

if __name__ == "__main__":
    t_all = time.time(); D = {}
    def save(): json.dump(D, open(os.path.join(_H646, 'k921_daten.json'), 'w'))
    pl("H646 / k921: J unter der Rückwirkung gegen den Startwert")
    with open('/proc/meminfo') as fh:
        mi = {l.split(':')[0]: int(l.split()[1]) for l in fh}
    pl(f"Freier Arbeitsspeicher vor dem Lauf: verfügbar {mi['MemAvailable']/1e6:.2f} GB, frei {mi['MemFree']/1e6:.2f} GB; 4 Prozesse, OMP_NUM_THREADS = {os.environ.get('OMP_NUM_THREADS')}")
    pl(f"||M0|| = {NM0:.16f}; kappa/N^2 (H645) = {KAPPA_N:.16f}; t0 = {T0}; rtol 1e-9, atol 1e-12, bis t = 32, Grenze {WALL_RUN:.0f} s je Lauf")
    S, Ua, UH, cnt = draws_646(646)
    H = hitsC(646, Cp)
    assert len(H) == len(S) and all(np.array_equal(a, b) for a, b in zip(H, S))
    pl(f"Saat 646: Ziehungen {cnt['total']}; Gruppe S (ausgewählt, identisch mit hitsC) {len(S)}; in der Ziehung U_a {cnt['Ua']} (gerechnet: erste {len(Ua)}), U_H {cnt['UH']} (gerechnet: erste {len(UH)})")
    for nm, G in (('S', S), ('U_a', Ua), ('U_H', UH)):
        J0s = [J_of(u) for u in G]
        pl(f"   {nm}: J0 min {min(J0s):.3e}, Median {np.median(J0s):.3e}, max {max(J0s):.3e}; N^2 in [{min(np.vdot(u,u).real for u in G):.14f}, {max(np.vdot(u,u).real for u in G):.14f}]")

    RS = pooled([(u, 1.0, 1e-9, 32.0) for u in S], 'S f=t'); D['S'] = RS; save()
    pl("\n== (b) Identität (3) und Schranke (4), Gruppe S, f = t ==")
    allp = [p_ for r in RS for p_ in r['pts']]
    okr = sum(r['abort'] is None and len(r['pts']) == len(TP) and all(p_['ok'] for p_ in r['pts']) for r in RS)
    inb = sum(r['abort'] is None and r['maxL_bnd'] <= 1 for r in RS)
    pl(f"Prüfpunkte: {len(allp)} (Soll {len(TP)*len(S)}); größte absolute Abweichung |L - R| = {max(p_['dev'] for p_ in allp):.3e}; größte relative = {max(p_['rel'] for p_ in allp):.3e}")
    pl(f"Läufe mit Identität an allen 6 Zeitpunkten (abs <= 1e-6 oder rel <= 1e-4): {okr} von {len(RS)}")
    pl(f"Läufe mit |L| <= 8 lambda entlang aller Auswertestellen: {inb} von {len(RS)}; größtes |L|/(8 lambda) = {max(r['maxL_bnd'] for r in RS):.6e}")
    pl(f"größtes |L|/Schranke H645 (lambda kappa [2/t0 + 2 ln(t/t0)]) = {max(r['maxL_645'] for r in RS):.6e}; an den 6 Zeitpunkten {max(abs(p_['L'])/p_['bnd645'] for p_ in allp):.6e}")
    for k, tp in enumerate(TP):
        q = [r['pts'][k] for r in RS if len(r['pts']) > k]
        pl(f"  t = {tp:g}: |L| Median {np.median([abs(x['L']) for x in q]):.4f}, max {max(abs(x['L']) for x in q):.4f}; max Abweichung {max(x['dev'] for x in q):.2e}; L Minimum {min(x['L'] for x in q):.4e}")
    b_ok = okr == len(RS) and inb == len(RS)

    pl("\n== (c1) Gruppe S, f = t ==")
    report(RS, 'S, f = t')
    u1, n1, und1 = share(RS)
    pl(f"J(32)/J0 in S: min {min(r['Jfin']/r['J0'] for r in RS):.4f}, Median {np.median([r['Jfin']/r['J0'] for r in RS]):.4f}, max {max(r['Jfin']/r['J0'] for r in RS):.4f}")

    pl("\n== (c2) Gruppe S, dieselben Starts und lambda, andere f ==")
    var = {}
    for nm, tau in (('fest', None), ('tau2', 2.0), ('tau4', 4.0), ('tau16', 16.0)):
        var[nm] = pooled([(u, tau, 1e-9, 32.0) for u in S], nm); D[nm] = var[nm]; save()
        report(var[nm], {'fest': 'S, f = t0 (fest)', 'tau2': 'S, tau = 2', 'tau4': 'S, tau = 4', 'tau16': 'S, tau = 16'}[nm])
        ap = [p_ for r in var[nm] for p_ in r['pts']]
        pl(f"   Identität (ohne Kriterium): max abs {max(p_['dev'] for p_ in ap):.2e}; in den 8-lambda-Schranken {sum(r['maxL_bnd'] <= 1 for r in var[nm])} von {len(var[nm])}")
    pl(f"f fest: Erhaltung von E = m + (t0/lambda) ln J: max Drift {max(r['Edrift'] for r in var['fest']):.3e}; Läufe mit Drift <= 1e-6: {sum(r['Edrift'] <= 1e-6 for r in var['fest'])} von {len(S)}")
    fr = {nm: share(var[nm])[0] / len(S) for nm in var}
    pl(f"Anteile: tau=1 (f=t) {100*u1/n1:.2f} %, tau=2 {100*fr['tau2']:.2f} %, tau=4 {100*fr['tau4']:.2f} %, tau=16 {100*fr['tau16']:.2f} %, fest {100*fr['fest']:.2f} %")

    pl("\n== (c3) nicht ausgewählte Starts, f = t ==")
    RA = pooled([(u, 1.0, 1e-9, 32.0) for u in Ua], 'U_a'); D['Ua'] = RA; save()
    RH = pooled([(u, 1.0, 1e-9, 32.0) for u in UH], 'U_H'); D['UH'] = RH; save()
    report(RA, 'U_a (J0>0, J\'0>0, acc<=0)')
    report(RH, 'U_H (J\'0>0, acc>0, H<=0), ohne Kriterium')
    uA, nA, undA = share(RA)

    pl("\n== Kontrollen ==")
    pl("rtol 1e-11 gegen 1e-9, die ersten 10 Läufe je Gruppe:")
    ctr = {}
    for nm, G, tau, R9 in (('S', S, 1.0, RS), ('S fest', S, None, var['fest']), ('S tau2', S, 2.0, var['tau2']), ('S tau4', S, 4.0, var['tau4']),
                           ('S tau16', S, 16.0, var['tau16']), ('U_a', Ua, 1.0, RA), ('U_H', UH, 1.0, RH)):
        R11 = pooled([(u, tau, 1e-11, 32.0) for u in G[:10]], 'rtol11 ' + nm); ctr[nm] = R11
        same = sum(a['under'] == b['under'] for a, b in zip(R11, R9))
        rj = max(abs(a['Jfin'] - b['Jfin']) / a['Jfin'] for a, b in zip(R11, R9))
        pl(f"  {nm}: gleiche Entscheidung {same} von {len(R11)} (mit Unterschreitung {sum(a['under'] for a in R11)}); max relative Abweichung J(32) {rj:.2e}; Abbrüche {sum(a['abort'] is not None for a in R11)}")
    D['rtol11'] = ctr; save()
    U5 = hitsC(645, Cp)
    R5 = pooled([(u, 1.0, 1e-9, 32.0) for u in U5], 'Saat 645'); D['S645'] = R5; save()
    report(R5, f"Saat 645, Gruppe S ({len(U5)} Läufe), f = t")
    nd = max(r['nrm'] for G in [RS, RA, RH, R5] + list(var.values()) for r in G)
    pl(f"Normdrift über alle Hauptläufe: max |N^2(t) - N^2(t0)| = {nd:.2e}")

    pl("\n== Gegenprobe-Starts (rtol 1e-13, bis t = 8, f = t) ==")
    ia = [i for i, r in enumerate(RA) if r['under']][:2]
    if len(ia) < 2: ia = [0, 1]
    pl(f"U_a-Indizes (erste zwei mit Unterschreitung bis 32): {ia}")
    G = [('S0', S[0]), ('S1', S[1]), ('S2', S[2]), ('A0', Ua[ia[0]]), ('A1', Ua[ia[1]])]
    # rtol 1e-13: im ersten Lauf (1e-11) wich Lauf A1 in L(8) um 3,5e-6 von der Wolfram-Rechnung ab; A1 konvergiert erst hier.
    RG = pooled([(u, 1.0, 1e-13, 8.0) for _, u in G], 'Gegenprobe')
    ex = []
    for (nm, u), r in zip(G, RG):
        ent = [[i, j, float(u[i, j].real), float(u[i, j].imag)] for i in range(16) for j in range(2) if abs(u[i, j]) > 0]
        ex.append(dict(name=nm, entries=ent))
        pl(f"{nm}: u0 " + "; ".join(f"[{i+1},{j+1}] = ({a:.17g}, {b:.17g})" for i, j, a, b in ent))
        pl(f"{nm}_J0 = {r['J0']:.15e}")
        for p_ in r['pts']:
            pl(f"{nm}_J{p_['t']:g} = {p_['J']:.12e}")
            pl(f"{nm}_m{p_['t']:g} = {p_['m']:.12e}")
        pl(f"{nm}_minq8 = {r['pts'][-1]['Jmin_bis']/r['J0']:.12e}")
        pl(f"{nm}_L8 = {r['pts'][-1]['L']:.12e}")
        pl(f"{nm}_R8 = {r['pts'][-1]['R']:.12e}")
    D['gegen'] = dict(runs=RG, u0=ex, Sint=Sint.astype(int).tolist(), C4=cq.astype(int).tolist()); save()

    pl("\n== Kriterien (Wortlaut Vorab) ==")
    pl(f"b:  {'PASS' if b_ok else 'FAIL'} (Identität {okr}/{len(RS)}, Schranke {inb}/{len(RS)})")
    c1 = (u1 + und1) / n1 <= 0.01
    pl(f"c1: {'PASS' if c1 else 'FAIL'} (Unterschreitung {u1}/{n1} = {100*u1/n1:.2f} %, unentschieden {und1}; Schwelle höchstens 1 %)")
    c2a = fr['fest'] >= 0.5
    pl(f"c2 Teil 1: {'PASS' if c2a else 'FAIL'} (f fest: {100*fr['fest']:.2f} %; Schwelle mindestens 50 %)")
    seq = [fr['tau2'], fr['tau4'], fr['tau16']]
    c2b = all(seq[k] >= max(seq[:k]) - 0.05 for k in (1, 2))
    pl(f"c2 Teil 2: {'PASS' if c2b else 'FAIL'} (tau 2, 4, 16: {', '.join(f'{100*x:.2f} %' for x in seq)}; nimmt nicht ab, Spielraum 5 Prozentpunkte)")
    pl(f"c3: {'PASS' if uA / nA >= 0.2 else 'FAIL'} (U_a {uA}/{nA} = {100*uA/nA:.2f} %, unentschieden {undA}; Schwelle mindestens 20 %)")
    pl(f"Gesamtlaufzeit {time.time()-t_all:.0f} s")
