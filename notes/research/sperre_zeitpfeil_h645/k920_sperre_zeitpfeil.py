# H645 (Vorab_H645_Sperre_Zeitpfeil.md): Sperre der Rückwirkung g = t/(λJ). Teile K (Kontrollen), b, c, d.
# Bausteine wie in H538 (k770): per exec aus ../erkundung_flache_frames_sonden_2026_12_06/rueckwirkung_a3/k_rueckwirkung.py.
# Aufruf: OMP_NUM_THREADS=1 python k920_sperre_zeitpfeil.py  (4 Prozesse; schreibt k920_out.txt, k920_daten.json)
import os, sys, json, time, numpy as np
from multiprocessing import Pool
from scipy.integrate import DOP853, solve_ivp

_me = os.path.abspath(__file__); HERE = os.path.dirname(_me); _H645 = HERE
_erk = os.path.join(os.path.dirname(HERE), 'erkundung_flache_frames_sonden_2026_12_06')
_base = os.path.join(_erk, 'rueckwirkung_a3', 'k_rueckwirkung.py')
_src = open(_base).read().rsplit('if __name__=="__main__":', 1)[0]
__file__ = _base; exec(_src); __file__ = _me; HERE = _H645
lines.clear()
# Original-Löser aus H538 (BDF, Boden 1e-9, Ereignis 1e-6, Rechenzeit-Grenze 300 s): unverändert aus k770 übernommen
_k770 = os.path.join(_erk, 'rueckwirkung_blind_h538', 'k770_rueckwirkung_blind_h538.py')
_s = open(_k770).read(); _s = _s[_s.index('import time\nWALL=300.0'):_s.index('back=backW\n')]
exec(_s); h538_back = backW

OUT = []
def pl(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s, flush=True)
    open(os.path.join(_H645, 'k920_out.txt'), 'w').write("\n".join(OUT) + "\n")

assert np.abs(Cp - np.diag(np.diag(Cp))).max() < 1e-14
cq = np.rint(4 * np.diag(Cp).real); assert np.abs(4 * np.diag(Cp) - cq).max() < 1e-13
cd = cq / 4.0; C = np.diag(cd).astype(complex)          # exakt ±1/4, 0
Sint = np.rint((M0 / 1j).real * np.sqrt(15)); assert np.abs(1j * Sint / np.sqrt(15) - M0).max() < 1e-13
M0x = 1j * Sint / np.sqrt(15)
COMM = M0x @ C - C @ M0x
EV = [-0.25, 0.0, 0.25]
PR = {c: np.diag((cd == c).astype(float)) for c in EV}
DS = [-0.5, -0.25, 0.25, 0.5]
X = np.array([sum(PR[a] @ COMM @ PR[b] for a in EV for b in EV if a - b == d) for d in DS])
NX = np.array([np.linalg.norm(x, 2) for x in X])
KAPPA_N = float(sum(n / abs(d) for n, d in zip(NX, DS)))
NM0 = float(np.linalg.norm(M0x, 2))
DSa = np.array(DS)
T0 = T0_
TP = [1.0, 2.0, 4.0, 8.0, 16.0]

def J_of(u): return float(np.real(np.vdot(u, cd[:, None] * u)))
def Jdot(u): return float(np.real(1j * np.vdot(u, COMM @ u)))   # J' = i Tr u†[M0,C]u
class Wall(Exception): pass

# ---------- (b) erweitertes System in t: u, θ, I ----------
def run_b(a):
    idx, u0, rtol, wall = a
    J0 = J_of(u0); lam = T0 ** 4 / J0; t_w = time.time(); N2 = float(np.vdot(u0, u0).real)
    def parts(s, u, th):
        ph = np.exp(1j * th * cd)[:, None]
        v = ph * u
        Mv = ph * (M0x @ u)
        Xv = X @ v; XMv = X @ Mv
        vc = v.conj()
        A = 1j * np.einsum('ij,dij->d', vc, Xv)
        Ad = np.einsum('ij,dij->d', vc, XMv) - np.einsum('ij,dij->d', Mv.conj(), Xv)
        return A, Ad
    def rhs(s, y):
        if time.time() - t_w > wall: raise Wall(s)
        u = y[:32].reshape(16, 2); th = y[32].real
        J = J_of(u); g = s / (lam * J)
        A, Ad = parts(s, u, th)
        e = np.exp(1j * DSa * th)
        dI = np.sum(e * lam / (1j * DSa) * (Ad / s - A / s ** 2))
        out = np.empty(34, complex)
        out[:32] = (-1j * (M0x @ u + g * cd[:, None] * u)).ravel()
        out[32] = g; out[33] = dI
        return out
    def Rterm(s, u, th):
        A, _ = parts(s, u, th)
        return A * np.exp(1j * DSa * th) * lam / (1j * DSa * s)
    y = np.zeros(34, complex); y[:32] = u0.ravel()
    R0 = Rterm(T0, u0, 0.0)
    t = T0; pts = []; Jmin = J0; tmin = T0; steps = 0; err = None
    try:
        for tp in TP:
            sol = DOP853(rhs, t, y, tp, rtol=rtol, atol=rtol * 1e-2)
            while sol.status == 'running':
                sol.step(); steps += 1
                if sol.status == 'failed': raise Wall(sol.t)
                J = J_of(sol.y[:32].reshape(16, 2))
                if J < Jmin: Jmin, tmin = J, sol.t
                if J <= 0: raise Wall(sol.t)
            t = tp; y = sol.y.copy()
            u = y[:32].reshape(16, 2); th = y[32].real
            L = float(np.log(J_of(u)) - np.log(J0))
            R = np.sum(Rterm(tp, u, th) - R0); I = y[33]
            dev = abs(L - (R - I)); scale = max(abs(R), abs(I))
            bound = lam * N2 * KAPPA_N * (2 / T0 + 2 * np.log(tp / T0))
            pts.append(dict(t=tp, J=J_of(u), L=L, R=float(R.real), I=float(I.real), imag=float(abs((R - I).imag)),
                            dev=float(dev), rel=float(dev / scale), bound=float(bound),
                            ok=bool(dev <= 1e-6 or dev / scale <= 1e-4), inb=bool(abs(L) <= bound), theta=float(th),
                            nrm=float(abs(np.vdot(u, u).real - N2))))
    except Wall as e:
        err = float(e.args[0])
    return dict(i=idx, J0=J0, lam=lam, pts=pts, Jmin=Jmin, tmin=tmin, abort=err, steps=steps, sec=time.time() - t_w)

# ---------- (c), (d): Variable θ, kein Nenner: du/dθ = -i (C + (λ J^p / t) M0) u, dt/dθ = λ J^p / t ----------
def run_theta(a):
    u0, lam, pexp, thr, tend, rtol, wall = a
    t_w = time.time()
    def rhs(x, y):
        if time.time() - t_w > wall: raise Wall(x)
        u = y[:32].reshape(16, 2); t = y[32].real
        J = J_of(u); w = lam * abs(J) ** pexp / t
        out = np.empty(33, complex)
        out[:32] = (-1j * (cd[:, None] * u + w * (M0x @ u))).ravel(); out[32] = w
        return out
    y0 = np.zeros(33, complex); y0[:32] = u0.ravel(); y0[32] = T0
    U_ = lambda y: y[:32].reshape(16, 2)
    J0 = J_of(u0); Jmin = J0; tmin = T0; hit = False; abort = False; tfin = T0; Jfin = J0; steps = 0
    def bis(den, a_, b_, f, fa):
        for _ in range(60):
            m = 0.5 * (a_ + b_); fm = f(den(m))
            if (fm > 0) == (fa > 0): a_, fa = m, fm
            else: b_ = m
        return b_
    try:
        sol = DOP853(rhs, 0.0, y0, 1e12, rtol=rtol, atol=rtol * 1e-3)
        while True:
            x_old = sol.t; y_old = sol.y.copy()
            sol.step(); steps += 1
            if sol.status == 'failed': abort = True; break
            den = sol.dense_output()
            xs = [x_old + (sol.t - x_old) * k / 4 for k in range(5)]
            ys = [y_old] + [den(x) for x in xs[1:4]] + [sol.y]
            done = False
            for k in range(4):
                xa, xb, ya, yb = xs[k], xs[k + 1], ys[k], ys[k + 1]
                if yb[32].real >= tend:
                    xb = bis(den, xa, xb, lambda y: tend - y[32].real, tend - ya[32].real); yb = den(xb); done = True
                cand = [(xb, yb)]
                da, db = Jdot(U_(ya)), Jdot(U_(yb))
                if da < 0 <= db:
                    xm = bis(den, xa, xb, lambda y: Jdot(U_(y)), da); cand.insert(0, (xm, den(xm)))
                for xc, yc in cand:
                    J = J_of(U_(yc))
                    if J <= thr:
                        xh = bis(den, xa, xc, lambda y: J_of(U_(y)) - thr, J_of(U_(ya)) - thr); yh = den(xh)
                        hit = True; done = True; Jmin = J_of(U_(yh)); tmin = yh[32].real; tfin = tmin; Jfin = Jmin
                        break
                    if J < Jmin: Jmin, tmin = J, yc[32].real
                if hit: break
                tfin = yb[32].real; Jfin = J_of(U_(yb))
                if done: break
            if done: break
    except Wall:
        abort = True
    return dict(hit=hit, abort=abort, Jmin=float(Jmin), tmin=float(tmin), tfin=float(tfin), Jfin=float(Jfin),
                steps=steps, sec=time.time() - t_w, nrm=float(abs(np.linalg.norm(sol.y[:32]) - np.linalg.norm(u0))))

def jorig(a):
    u, lam = a; t = time.time(); r = h538_back(u, lam, 32.0); r['sec'] = time.time() - t; return r

def free(u):
    fC, evC = make(Cp); sol = solve_ivp(fC, (T0, 32.0), u.ravel(), events=evC, rtol=1e-9, atol=1e-11, method="DOP853")
    return float(sol.t_events[0][0]) if sol.t_events[0].size else 32.0

if __name__ == "__main__":
    D = {}
    def save(): json.dump(D, open(os.path.join(_H645, 'k920_daten.json'), 'w'), indent=1)
    t_all = time.time()
    pl("H645 / k920: Sperre der Rückwirkung g = t/(λJ)")
    U = hitsC(645, Cp); U5 = hitsC(538, Cp)
    pl("\n== (K) Kontrollen ==")
    pl(f"Saat 645: {len(U)} Treffer (Klasse B, e8, Auswahl wie H538), Start t0 = {T0}")
    with Pool(4) as pool: tf = np.array(pool.map(free, U))
    pl(f"Saat 645 ohne Rückwirkung: J erreicht 0 bis 32 in {np.mean(tf < 32):.3f}, Median t0 {np.median(tf):.3f}")
    N2 = [float(np.vdot(u, u).real) for u in U]; J0s = [J_of(u) for u in U]
    pl(f"Normen N^2 der Starts: min {min(N2):.15f}, max {max(N2):.15f}")
    pl(f"J(1/2) der Starts: min {min(J0s):.3e}, Median {np.median(J0s):.3e}, max {max(J0s):.3e}")
    pl(f"Saat 538: {len(U5)} Treffer")
    args = [(U5[i], T0 ** 4 / J_of(U5[i])) for i in range(5)]
    with Pool(4) as pool: Ro = pool.map(jorig, args)
    pl(f"Saat 538, 5 Läufe c = 1 bis 32, Original-Löser H538 (BDF 1e-7): 1e-6 erreicht in {sum(r['hit'] for r in Ro)}, Abbrüche {sum(r['status'] < 0 for r in Ro)}; J(32) = " + ", ".join(f"{r['Jend']:.6e}" for r in Ro))
    with Pool(4) as pool: Rt = pool.map(run_theta, [(u, l, 1.0, 1e-6, 32.0, 1e-10, 600) for u, l in args])
    pl(f"Saat 538, dieselben 5 Läufe, DOP853 in θ (rtol 1e-10, ohne Boden): 1e-6 erreicht in {sum(r['hit'] for r in Rt)}, Abbrüche {sum(r['abort'] for r in Rt)}; J(32) = " + ", ".join(f"{r['Jfin']:.6e}" for r in Rt))
    D['K'] = dict(n645=len(U), n538=len(U5), free=tf.tolist(), h538_orig=Ro, h538_theta=Rt)
    u = U[0]
    pl("Gegenprobe-Daten: Saat 645, Treffer 0, J(1/2) = %.16g; u0 nicht null: " % J_of(u) + "; ".join(
        f"[{i+1},{j+1}] = ({u[i,j].real:.16g}, {u[i,j].imag:.16g})" for i in range(16) for j in range(2) if abs(u[i, j]) > 0))
    D['exakt'] = dict(Sint=Sint.astype(int).tolist(), C4=cq.astype(int).tolist(),
                      u0=[[i + 1, j + 1, u[i, j].real, u[i, j].imag] for i in range(16) for j in range(2) if abs(u[i, j]) > 0])
    save()

    pl("\n== (b) Konstanten ==")
    pl("M0 = i*S/sqrt(15) (S ganzzahlig, antisymmetrisch), C = diag(Eintraege -1/4, 0, 1/4); Vielfachheiten " + str([int((cd == c).sum()) for c in EV]))
    for d, n, x in zip(DS, NX, X): pl(f"||X_d|| (d = {d:+.2f}) = {n:.16f}")
    pl(f"||M0|| = {NM0:.16f}")
    pl(f"kappa/N^2 = Summe ||X_d||/|d| = {KAPPA_N:.16f}")
    pl(f"max |Summe_d X_d - [M0,C]| = {np.abs(X.sum(0) - COMM).max():.2e}")
    D['konst'] = dict(NX={str(d): float(n) for d, n in zip(DS, NX)}, kappa_N=KAPPA_N, NM0=NM0); save()

    U150 = U[:150]
    pl(f"\n== (b) Identität, Saat 645, {len(U150)} von {len(U)} Treffern, c = 1, bis 16; DOP853, rtol 1e-11, atol 1e-13, ohne Boden, Grenze 600 s ==")
    with Pool(4) as pool: B = pool.map(run_b, [(i, u, 1e-11, 600) for i, u in enumerate(U150)], chunksize=1)
    D['b'] = B; save()
    allp = [p_ for r in B for p_ in r['pts']]
    ab = sum(r['abort'] is not None for r in B)
    okr = sum(r['abort'] is None and all(p_['ok'] for p_ in r['pts']) for r in B)
    inb = sum(r['abort'] is None and all(p_['inb'] for p_ in r['pts']) for r in B)
    pl(f"Läufe: {len(B)}, Abbrüche (Zeit/Löser): {ab}; Laufzeit je Lauf Median {np.median([r['sec'] for r in B]):.1f} s, max {max(r['sec'] for r in B):.1f} s")
    pl(f"größte absolute Abweichung |L - (R - I)| = {max(p_['dev'] for p_ in allp):.3e}; größte relative (zu max(|R|,|I|)) = {max(p_['rel'] for p_ in allp):.3e}; größtes |Im(R - I)| = {max(p_['imag'] for p_ in allp):.3e}")
    pl(f"Läufe mit Kriterium (rel <= 1e-4 oder abs <= 1e-6) an allen 5 Zeitpunkten: {okr} von {len(B)}")
    pl(f"Läufe mit eingehaltener Schranke an allen 5 Zeitpunkten: {inb} von {len(B)}")
    pl(f"Normerhaltung: max |N^2(t) - N^2(1/2)| = {max(p_['nrm'] for p_ in allp):.2e}")
    for k, tp in enumerate(TP):
        q = [r['pts'][k] for r in B if len(r['pts']) > k]
        pl(f"  t = {tp:g}: Median |L| {np.median([abs(x['L']) for x in q]):.3f}, max |L| {max(abs(x['L']) for x in q):.3f}; Median |R| {np.median([abs(x['R']) for x in q]):.3f}, Median |I| {np.median([abs(x['I']) for x in q]):.3f}; Median lambda*kappa*B {np.median([x['bound'] for x in q]):.3e}; max |L|/(lambda*kappa*B) {max(abs(x['L'])/x['bound'] for x in q):.3e}")
    pl(f"min J/J0 entlang der Löserschritte (bis 16): Median {np.median([r['Jmin']/r['J0'] for r in B]):.4f}, kleinstes {min(r['Jmin']/r['J0'] for r in B):.4f}; min J kleinstes {min(r['Jmin'] for r in B):.3e}")
    pl(f"lambda = t0^4/J0: Median {np.median([r['lam'] for r in B]):.3f}, min {min(r['lam'] for r in B):.3f}, max {max(r['lam'] for r in B):.3e}")
    with Pool(4) as pool:
        B9 = pool.map(run_b, [(i, U[i], 1e-9, 600) for i in range(5)]); B7 = pool.map(run_b, [(i, U[i], 1e-7, 600) for i in range(5)])
    rd = max(abs(a['J'] - b['J']) / b['J'] for x, y in zip(B7, B9) for a, b in zip(x['pts'], y['pts']))
    rd2 = max(abs(a['J'] - b['J']) / b['J'] for x, y in zip(B9, B[:5]) for a, b in zip(x['pts'], y['pts']))
    pl(f"Toleranzkontrolle (5 Läufe, J an den 5 Punkten): rtol 1e-7 gegen 1e-9 max relativ {rd:.2e}; rtol 1e-9 gegen 1e-11 {rd2:.2e}")
    for p_ in B[0]['pts']:
        pl(f"Lauf 0: t = {p_['t']:g}: J = {p_['J']:.12e}, L = {p_['L']:.12f}, R = {p_['R']:.12f}, I = {p_['I']:.12f}")
    b_ok = ab == 0 and okr == len(B) and inb == len(B)

    pl("\n== (c) Die zwei Läufe der Saat 538 mit gemeinsamem λ ==")
    lam = T0 ** 4 / np.median([J_of(x) for x in U5])
    pl(f"gemeinsames λ = t0^4/Median J0 = {lam:.10g}; Suche mit Original-Einstellungen (BDF rtol 1e-7, Boden 1e-9, Ereignis 1e-6, 300 s), alle {len(U5)} Treffer, Pool(4)")
    t_s = time.time()
    with Pool(4) as pool: RF = pool.map(jorig, [(x, lam) for x in U5], chunksize=1)
    hits = [i for i, r in enumerate(RF) if r['hit']]
    pl(f"Suche: {time.time()-t_s:.0f} s; J -> 1e-6 in {len(hits)} Läufen (Indizes {hits}), Abbrüche {sum(r['status'] < 0 for r in RF)}, gehalten {np.mean([(not r['hit']) and r['status'] >= 0 for r in RF]):.3f}")
    for i in hits: pl(f"  Original: Index {i}: J = 1e-6 bei t = {RF[i]['t0']:.6f}, J0 = {J_of(U5[i]):.6e}")
    D['c_suche'] = dict(lam=lam, hits=hits, runs=RF); save()
    D['c'] = {}; verdict = []
    for n, i in enumerate(hits):
        u = U5[i]
        with Pool(3) as pool:
            r9, r7, r11 = pool.map(run_theta, [(u, lam, 1.0, 1e-10, 32.0, tol, 1800) for tol in (1e-9, 1e-7, 1e-11)], chunksize=1)
        for name, r in (("rtol 1e-9", r9), ("rtol 1e-7", r7), ("rtol 1e-11", r11)):
            pl(f"  Lauf {n+1} (Index {i}), DOP853 in θ, {name}, ohne Boden: 1e-10 erreicht: {'ja' if r['hit'] else 'nein'}; min J = {r['Jmin']:.6e} bei t = {r['tmin']:.6f}; Ende t = {r['tfin']:.4f}, J = {r['Jfin']:.6e}; Abbruch: {'ja' if r['abort'] else 'nein'}; {r['sec']:.1f} s, {r['steps']} Schritte, |Norm-Drift| {r['nrm']:.1e}")
        D['c'][str(i)] = dict(rtol1e9=r9, rtol1e7=r7, rtol1e11=r11); save()
        verdict.append("erreicht" if r9['hit'] else ("unentschieden" if r9['abort'] else "umgekehrt"))

    pl("\n== (d) p = 1/2 gegen p = 1, Saat 645, alle Treffer, bis 32, Ereignis J = 1e-10, ohne Boden, DOP853 in θ rtol 1e-9, Grenze 300 s ==")
    res_d = {}
    for pexp in (0.5, 1.0):
        with Pool(4) as pool: R = pool.map(run_theta, [(u, T0 ** 4 / J_of(u) ** pexp, pexp, 1e-10, 32.0, 1e-9, 300) for u in U], chunksize=1)
        th = [r['tmin'] for r in R if r['hit']]
        pl(f"p = {pexp:g}: 1e-10 erreicht in {len(th)} von {len(R)}" + (f"; Median der Zeit {np.median(th):.4f} (min {min(th):.4f}, max {max(th):.4f})" if th else "") +
           f"; Abbrüche {sum(r['abort'] for r in R)}; kleinstes min J der übrigen {min([r['Jmin'] for r in R if not r['hit']] or [float('nan')]):.3e}; max Laufzeit {max(r['sec'] for r in R):.1f} s")
        res_d[str(pexp)] = R
    D['d'] = res_d; save()
    # Bestätigung: alle Treffer von p = 1/2 bei strengerer Toleranz
    idx = [i for i, r in enumerate(res_d['0.5']) if r['hit']]
    if idx:
        with Pool(4) as pool: Rc = pool.map(run_theta, [(U[i], T0 ** 4 / J_of(U[i]) ** 0.5, 0.5, 1e-10, 32.0, 1e-11, 300) for i in idx], chunksize=1)
        pl(f"p = 0.5, Bestätigung rtol 1e-11 für die {len(idx)} Treffer: wieder 1e-10 in {sum(r['hit'] for r in Rc)}; max |Δt| = {max([abs(a['tmin']-res_d['0.5'][i]['tmin']) for a, i in zip(Rc, idx) if a['hit']] or [float('nan')]):.2e}")

    pl("\n== Kriterien ==")
    pl(f"b: {'PASS' if b_ok else 'FAIL'} (Identität {okr}/{len(B)}, Schranke {inb}/{len(B)}, Abbrüche {ab}; exakte ||X_d||, kappa: Abgleich in k920b_out.txt)")
    pl("c: " + (" / ".join(f"Lauf {n+1}: {v}" for n, v in enumerate(verdict)) if verdict else "kein Lauf gefunden") + f" (Zahl der gefundenen Läufe: {len(hits)})")
    n05 = sum(r['hit'] for r in res_d['0.5'])
    pl(f"d: {'PASS' if n05 >= 1 else 'FAIL'} (p = 1/2: {n05} Läufe erreichen 1e-10)")
    pl(f"Gesamtlaufzeit {time.time()-t_all:.0f} s")
