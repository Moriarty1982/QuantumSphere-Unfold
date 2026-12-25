# H659 / k934: Lücken des Satzes zur Sperre mit Kompensator-Kinetik (Vorab_H659_Sperre_Luecken.md, Kriterien a und d).
# Teil a: Ausnahme für s = +1 (q = 5/3), sechs Fälle (n3, n16; je drei Datensätze), Start Y0 + eps Y'(0).
# Teil d: Integralformeln aus dem Beweis zu Satz 6 gegen die integrierte Lösung (Bericht ohne Wertung).
# Daten, System (R)/(S) und C-Fassung von DOP853 kommen aus ../sperre_kinetik_satz_h654/k929_sperre_kinetik_satz.py.
# Aufruf: OMP_NUM_THREADS=1 python k934_sperre_luecken.py {a|d|nach}   ('a' beginnt k934_out.txt und k934_daten.json neu, 'd' und 'nach' hängen an;
# 'nach' = nachträgliche Proben, nicht Teil des Urteils)
import os, sys, json, time, pickle, tempfile
sys.dont_write_bytecode = True
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(RES, 'sperre_kinetik_satz_h654'))
import k929_sperre_kinetik_satz as k929
T, LAM, MU, GAM = k929.T_, k929.LAMd, k929.MUd, k929.GAMd

OUT = os.path.join(HERE, 'k934_out.txt')
DAT = os.path.join(HERE, 'k934_daten.json')
def pl(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    with open(OUT, 'a') as fh: fh.write(s + "\n")

AUS = (0.01, 0.02, 0.05, 0.1)                                   # Ausgabepunkte |x|
A3 = tuple(float(v) for v in np.linspace(0.01, 0.05, 15))        # je Seite 15, zusammen 30 Punkte
X5 = float(np.cbrt(1e-5))                                       # |x| zu t - T = -1e-5
EPS = (1e-4, 1e-5)
WALL = 300.0
TMP = os.path.join(os.environ.get('TMPDIR', tempfile.gettempdir()), 'k934_zwischen')   # Zwischenstände der Integrationen

def yprime(sy, d):
    """Y'(0) nach der Vorab-Notiz (für q = 5/3; für q = 1/3 und q = 1 ist Y'(0) = 0)"""
    q, C = sy.q, sy.C
    u, H = d['u'], d['H']; s0 = d['jT']/T
    R0 = -GAM*(u @ u.conj().T)
    du = np.zeros_like(u); dH = np.zeros_like(H)
    if abs(q - 5/3) < 1e-12:
        G0 = -q*np.real(np.trace(R0 @ R0))/(2*MU*T*abs(s0)**(q + 1))
        du = -3j*G0*(C @ u)
        dH = 3*R0/(MU*np.sign(s0)*abs(s0)**q)
    A = sy.M + GAM*H
    com = A @ C - C @ A
    jp = 1j*(np.trace(du.conj().T @ com @ u) + np.trace(u.conj().T @ com @ du)) \
         + 1j*GAM*np.trace(u.conj().T @ (dH @ C - C @ dH) @ u)
    s1 = 0.75*float(np.real(jp))/T
    R1 = -0.75*GAM*(du @ u.conj().T + u @ du.conj().T)
    return du, dH, s1, R1

def start(sy, d, x):
    """Taylor-Start Y0 + x Y'(0) als gepackter Vektor"""
    du, dH, s1, R1 = yprime(sy, d)
    u, H = d['u'], d['H']
    return k929.cpack((u + x*du).astype(complex), (H + x*dH).astype(complex), d['jT']/T + x*s1,
                      (-GAM*(u @ u.conj().T) + x*R1).astype(complex))

def cR(sy, y0, z0, pts, rtol=1e-12, wall=WALL):
    out, res = k929.crun(sy, 0, y0, z0, pts, rtol, rtol*1e-2, wall)
    return out, res

def radau(sy, y0, z0, pts, wall=WALL, rtol=1e-10, atol=1e-14):
    from scipy.integrate import Radau
    so = Radau(sy.R_rhs, z0, y0, pts[-1], rtol=rtol, atol=atol)
    t0 = time.time(); W = {}; rest = list(pts); mins = np.inf; n = 0; code = 'fertig'
    while so.status == 'running' and rest:
        if time.time() - t0 > wall: code = 'Zeitgrenze'; break
        so.step(); n += 1
        if so.status == 'failed': code = 'Löserabbruch'; break
        mins = min(mins, abs(float(so.y[4*sy.n + 2*sy.n**2])))
        dense = None
        while rest and abs(so.t) >= abs(rest[0])*(1 - 1e-13):
            dense = dense or so.dense_output(); x = rest.pop(0); W[x] = dense(x)
    return W, dict(code=code, x=float(so.t), schritte=n, sec=time.time() - t0, min_s=float(mins))

def zust(sy, y):
    u, H, s, R = k929.cunpack(sy, y, 0)
    return u, H, s, R

def werte(sy, x, y):
    u, H, s, R = zust(sy, y)
    return dict(J=sy.J(u), s=s, R=float(np.linalg.norm(R)), Jtxs=(T + x**3)*x**3*s)

def rest_S(sy, x, y):
    """relativer Rest der Gleichungen (S) auf der regularisierten Lösung, analytisch über die Kettenregel"""
    u, H, s, R = zust(sy, y)
    soll = sy.rhs_S_teile(T + x**3, u, H, x**3*R)
    du, dH, xds, xdR = sy.teile(x, u, H, s, R)
    an = (du/(3*x*x), dH/(3*x*x), (3*x*x*R + x**2*xdR)/(3*x*x))
    return [float(np.linalg.norm(an[i] - soll[i])/np.linalg.norm(soll[i])) for i in range(3)]

def punkte(vz):
    b = set(AUS) | set(A3)
    if vz < 0: b |= {X5, 0.01}
    return [vz*v for v in sorted(b)]

def integration(job):
    """eine Integration (Fall, eps, Richtung): DOP853, bei nicht erreichtem Ausgabepunkt zusätzlich Radau"""
    var, M, C, d, eps, vz = job
    ck = os.path.join(TMP, f"int_{var}_{d['k']}_{eps:g}_{vz:+d}.pkl")
    if os.path.exists(ck):
        with open(ck, 'rb') as fh: return pickle.load(fh)
    sy = k929.Sys(M, C, 1 + 2*d['s']/3)
    pts = punkte(vz); y0 = start(sy, d, vz*eps)
    out, res = cR(sy, y0, vz*eps, pts)
    k = int(res[4])
    S = {x: (out[i].copy(), 'DOP853') for i, x in enumerate(pts) if i < k}
    lauf = dict(dop=dict(code={0: 'fertig', 3: 'Zeitgrenze', 5: 'Schrittweite zu klein'}[int(res[0])], x=float(res[1]),
                         schritte=int(res[2]), sec=float(res[3]), min_s=float(res[6])))
    print(f"  [fertig DOP853 {var}/{d['k']} eps {eps:g} {vz:+d}: {lauf['dop']}]", file=sys.stderr, flush=True)
    if any(vz*a not in S for a in AUS):
        W, info = radau(sy, y0, vz*eps, pts)
        lauf['radau'] = info
        for x, y in W.items():
            if x not in S: S[x] = (y, 'Radau')
        print(f"  [fertig Radau {var}/{d['k']} eps {eps:g} {vz:+d}: {info}]", file=sys.stderr, flush=True)
    with open(ck, 'wb') as fh: pickle.dump((S, lauf), fh)
    return S, lauf

def vorwaerts(job):
    """a4: (S) von x = -0,05 in t vorwärts"""
    var, M, C, d, y = job
    sy = k929.Sys(M, C, 1 + 2*d['s']/3)
    u, H, s, R = zust(sy, y)
    yS = k929.cpack(u.copy(), H.copy(), ((-0.05)**3*R).astype(complex))
    out, res = k929.crun(sy, 1, yS, T - 0.05**3, [T - 1e-5, T - 1e-6], 1e-12, 1e-16, WALL)
    return out, res

def auswerten(job, Z, lauf, S4):
    var, M, C, d = job
    sy = k929.Sys(M, C, 1 + 2*d['s']/3)
    r = dict(var=var, k=d['k'], jT=d['jT'], JuT=d['J'], lauf=lauf, werte={})
    # Ausgabepunkte
    for eps in EPS:
        for vz in (-1, 1):
            for a in AUS:
                x = vz*a
                if x in Z[eps, vz]:
                    y, wer = Z[eps, vz][x]; w = werte(sy, x, y); w['wer'] = wer
                    r['werte'][f'{eps:g}|{x:+g}'] = w
    W = r['werte']
    r['a1_verletzt'] = [k for k, w in W.items() if not (w['J']*(-np.sign(float(k.split('|')[1]))) > 0)]
    d2 = {}
    for x in [v*a for a in AUS for v in (-1, 1)]:
        A, B = W.get(f'0.0001|{x:+g}'), W.get(f'1e-05|{x:+g}')
        if A and B: d2[f'{x:+g}'] = abs(A['J'] - B['J'])/abs(B['J'])
    r['a2'] = d2
    r['erreicht05'] = all(f'{e:g}|{v*0.05:+g}' in W for e in EPS for v in (-1, 1))
    for eps in EPS:
        m = [0.0]*3; n = 0
        for vz in (-1, 1):
            for a in A3:
                if vz*a in Z[eps, vz]:
                    n += 1; m = [max(p, q) for p, q in zip(m, rest_S(sy, vz*a, Z[eps, vz][vz*a][0]))]
        r[f'a3_{eps:g}'] = dict(n=n, rest=m)
    for eps in EPS:
        S = Z[eps, -1]; a4 = dict(start=False, werte={})
        if eps in S4:
            out, res = S4[eps]
            a4.update(start=True, code=int(res[0]), t_T=float(res[1] - T), schritte=int(res[2]), sec=float(res[3]))
            for i, (dt, x) in enumerate(((1e-5, -X5), (1e-6, -0.01))):
                if i < int(res[4]) and x in S:
                    Js = sy.J(k929.cunpack(sy, out[i], 1)[0]); Jr = sy.J(zust(sy, S[x][0])[0])
                    a4['werte'][f'{dt:g}'] = [abs(Js - Jr)/abs(Jr), Js, Jr]
        r[f'a4_{eps:g}'] = a4
    return r

def urteil(r):
    a2 = max(r['a2'].values()) if r['a2'] else None
    a3 = max(max(r[f'a3_{e:g}']['rest']) for e in EPS)
    a3n = min(r[f'a3_{e:g}']['n'] for e in EPS)
    a4w = r['a4_1e-05']['werte'].get('1e-05')
    a4 = None if a4w is None else a4w[0]
    stat = dict(a1=not r['a1_verletzt'], a2=a2 is not None and a2 < 1e-5, a3=a3n == 30 and a3 < 1e-6, a4=a4 is not None and a4 < 1e-2)
    grob = bool(r['a1_verletzt']) or (a2 is not None and a2 > 1e-4) or (a3n > 0 and a3 > 1e-5) or (a4 is not None and a4 > 1e-1)
    u = 'erfüllt' if r['erreicht05'] and all(stat.values()) else ('nicht erfüllt' if grob else 'nicht entschieden')
    return u, stat, a2, a3, a3n, a4

def faelle():
    Ms = k929.matrizen(); J = []
    for var, (M, C) in Ms.items():
        for d in k929.daten(M, C):
            if d['s'] == 1: J.append((var, M, C, d))
    return Ms, J

def selbsttest(jobs):
    pl("\n-- Vorab-Selbsttest der Formeln für Y'(0) aus der Vorab-Notiz (q = 5/3) --")
    pl("   (A) rechte Seite von (R) am Punkt Y0 + x Y'(0) gegen Y'(0), x = +-1e-4, +-1e-5;  (B) (R) mit Start Y0 bei eps = 1e-7, Differenzenquotient (Y(+-1e-5) - Y(+-5e-6))/(+-5e-6) gegen Y'(0).")
    pl("   Relative Abweichung je Block (u, H, s, R), bezogen auf die Norm des Blocks von Y'(0).")
    ges = 0.0
    for var, M, C, d in jobs:
        sy = k929.Sys(M, C, 5/3)
        yp = yprime(sy, d)
        rel = lambda b: [float(np.linalg.norm(np.asarray(b[i]) - np.asarray(yp[i]))/np.linalg.norm(np.asarray(yp[i]))) for i in range(4)]
        zeile = []
        for x in (1e-4, -1e-4, 1e-5, -1e-5):
            v = sy.R_rhs(x, sy.pack(d['u'] + x*yp[0], d['H'] + x*yp[1], d['jT']/T + x*yp[2], -GAM*(d['u'] @ d['u'].conj().T) + x*yp[3]))
            zeile.append((x, rel(sy.unpack(v))))
        B = []
        u, H = d['u'], d['H']
        for vz in (-1, 1):
            y0 = k929.cpack(u.astype(complex), H.astype(complex), d['jT']/T, (-GAM*(u @ u.conj().T)).astype(complex))
            out, res = cR(sy, y0, vz*1e-7, [vz*5e-6, vz*1e-5], wall=60.0)
            if int(res[4]) == 2:
                a, b = zust(sy, out[0]), zust(sy, out[1])
                B.append((vz, rel([(b[i] - a[i])/(vz*5e-6) for i in range(4)])))
        ges = max(ges, max(max(v) for x, v in zeile if abs(x) < 2e-5), max((max(v) for _, v in B), default=np.inf))
        pl(f"   {var}, Datensatz {d['k']}: |Y'(0)| (u, H, s, R) = " + ", ".join(f"{np.linalg.norm(np.asarray(v)):.3g}" for v in yp))
        pl("       (A) " + "; ".join(f"x = {x:+g}: " + " ".join(f"{a:.1e}" for a in v) for x, v in zeile))
        pl("       (B) " + "; ".join(f"x {'<' if vz < 0 else '>'} 0: " + " ".join(f"{a:.1e}" for a in v) for vz, v in B))
    pl(f"   Größte Abweichung bei |x| <= 1e-5 (A und B): {ges:.2e}; sie ist von der Ordnung |x| (A: Abnahme um Faktor 10 von |x| = 1e-4 auf 1e-5).")
    return ges

def speichere(key, val):
    D = {}
    if os.path.exists(DAT):
        with open(DAT) as fh: D = json.load(fh)
    D[key] = val
    with open(DAT, 'w') as fh: json.dump(D, fh, separators=(',', ':'), default=lambda o: o.item())

def teil_a():
    t_all = time.time()
    open(OUT, 'w').close()
    if os.path.exists(DAT): os.remove(DAT)
    pl("H659 / k934: Lücken des Satzes zur Sperre mit Kompensator-Kinetik (Vorab_H659_Sperre_Luecken.md)")
    pl(k929.speicher())
    k929.build_d(); os.makedirs(TMP, exist_ok=True)
    Ms, jobs = faelle()
    selbst = selbsttest(jobs)
    pl("\n################ Teil a: Ausnahme für s = +1 (q = 5/3; T = 1, lambda_H = 1/2, mu = 1, gamma = 1, kappa = 1; Saat 654) ################")
    pl(f"(R) ab x = +-eps mit Y0 + eps Y'(0), eps = 1e-4 und 1e-5; DOP853 (C-Fassung aus k929) rtol 1e-12, atol 1e-14, Zeitgrenze {WALL:.0f} s je Integration;")
    pl("wird ein Ausgabepunkt so nicht erreicht: scipy Radau rtol 1e-10, atol 1e-14, ebenfalls ab dem Taylor-Start (Zeitgrenze 300 s, in der Vorab-Notiz nicht genannt).")
    pl("Festlegungen, die die Vorab-Notiz offen lässt: a3 je Seite 15 gleichabständige Punkte in 0,01 <= |x| <= 0,05, Urteil mit dem größeren Rest beider eps; a4 Urteil mit eps = 1e-5 (eps = 1e-4 nur Bericht), atol 1e-16.")
    ij = [j + (eps, vz) for eps in EPS for vz in (-1, 1) for j in jobs]
    with Pool(4) as pool:
        I = pool.map(integration, ij, chunksize=1)
        Z = [dict() for _ in jobs]; L = [dict() for _ in jobs]
        for n, (j, (S, lauf)) in enumerate(zip(ij, I)):
            i = n % len(jobs); eps, vz = j[4], j[5]
            Z[i][eps, vz] = S; L[i][f'{eps:g}_{vz:+d}'] = lauf
        vj = [(i, eps, jobs[i] + (Z[i][eps, -1][-0.05][0],)) for i in range(len(jobs)) for eps in EPS if -0.05 in Z[i][eps, -1]]
        V = pool.map(vorwaerts, [v[2] for v in vj], chunksize=1)
    S4 = [dict() for _ in jobs]
    for (i, eps, _), v in zip(vj, V): S4[i][eps] = v
    R = [auswerten(j, Z[i], L[i], S4[i]) for i, j in enumerate(jobs)]
    U = []
    for r in R:
        pl(f"\n-- {r['var']}, Datensatz {r['k']}: j_T = {r['jT']:.6g}, J(u_T) = {r['JuT']:.1e} --")
        for key, v in r['lauf'].items():
            o = v['dop']; z = f"   Lauf eps_{key}: DOP853 {o['code']}, bis x = {o['x']:.6g}, {o['schritte']} Schritte, {o['sec']:.1f} s, min |s| = {o['min_s']:.6g}"
            if 'radau' in v:
                o = v['radau']; z += f"; Radau {o['code']}, bis x = {o['x']:.6g}, {o['schritte']} Schritte, {o['sec']:.0f} s, min |s| = {o['min_s']:.6g}"
            pl(z)
        for key in sorted(r['werte'], key=lambda k: (float(k.split('|')[0]), float(k.split('|')[1]))):
            w = r['werte'][key]; e, x = key.split('|')
            pl(f"   eps {e}, x = {x}: J = {w['J']:.12e}, s = {w['s']:.12g}, ||R||_F = {w['R']:.12g}, t x^3 s = {w['Jtxs']:.12e} [{w['wer']}]")
        u, stat, a2, a3, a3n, a4 = urteil(r); U.append(u)
        f = lambda v: '-' if v is None else f"{v:.3e}"
        fehlt = [f'{e:g}|{v*a:+g}' for e in EPS for a in AUS for v in (-1, 1) if f'{e:g}|{v*a:+g}' not in r['werte']]
        pl(f"   nicht erreichte Ausgabepunkte: {fehlt or 'keine'}; |x| = 0,05 auf beiden Seiten: {r['erreicht05']}")
        pl(f"   a1 (Vorzeichen): {'PASS' if stat['a1'] else 'FAIL ' + str(r['a1_verletzt'])}")
        pl(f"   a2 (eps 1e-4 gegen 1e-5, Schwelle 1e-5): größter rel. Unterschied {f(a2)}; je x: " + ", ".join(f"{k}: {v:.2e}" for k, v in r['a2'].items()) + f" -> {'PASS' if stat['a2'] else 'FAIL'}")
        pl("   a3 (Rest von (S), Schwelle 1e-6): " + "; ".join(f"eps {e:g}: {r[f'a3_{e:g}']['n']} Punkte, (du/dt, dH/dt, dP/dt) = " + ", ".join(f"{v:.2e}" for v in r[f'a3_{e:g}']['rest']) for e in EPS) + f" -> {'PASS' if stat['a3'] else 'FAIL'}")
        for e in EPS:
            q = r[f'a4_{e:g}']
            if not q['start']: pl(f"   a4 eps {e:g}: x = -0,05 nicht erreicht"); continue
            pl(f"   a4 eps {e:g}: (S) {'fertig' if q['code'] == 0 else ('Zeitgrenze' if q['code'] == 3 else 'Schrittweite zu klein')} bis t - T = {q['t_T']:.3e}, {q['schritte']} Schritte; " +
               ", ".join(f"t - T = -{k}: rel. {v[0]:.3e} (J aus (S) {v[1]:.10e}, regularisiert {v[2]:.10e})" for k, v in q['werte'].items()) +
               (f" -> {'PASS' if stat['a4'] else 'FAIL'} (Schwelle 1e-2 bei -1e-5)" if e == 1e-5 else " [Bericht]"))
        pl(f"   Urteil Fall {r['var']}/{r['k']}: {u}")
    ges = 'erfüllt' if all(u == 'erfüllt' for u in U) else ('nicht erfüllt' if 'nicht erfüllt' in U else 'nicht entschieden')
    pl("\n-- Teil a Urteil: " + ", ".join(f"{r['var']}/{r['k']}: {u}" for r, u in zip(R, U)))
    pl(f"-- Kriterium a gesamt: {ges}")
    pl("\n-- Werte für die Wolfram-Gegenprobe (n3, Datensätze 1 bis 3; J = Tr u^+Cu, eps = 1e-5) --")
    Mm = Ms['n3'][0]
    pl("  M (n3) = " + "; ".join(f"[{i+1},{j+1}] = ({Mm[i, j].real:.17g}, {Mm[i, j].imag:.17g})" for i in range(3) for j in range(i, 3)))
    for r, (var, M, C, d) in zip(R, jobs):
        if var == 'n3':
            pl(f"  Datensatz {d['k']}: j_T = {d['jT']:.17g}")
            pl("    u_T = " + "; ".join(f"[{i+1},{k+1}] = ({d['u'][i, k].real:.17g}, {d['u'][i, k].imag:.17g})" for i in range(3) for k in range(2)))
            pl("    H_T = " + "; ".join(f"[{i+1},{j+1}] = ({d['H'][i, j].real:.17g}, {d['H'][i, j].imag:.17g})" for i in range(3) for j in range(i, 3)))
            for x in (0.01, 0.02, 0.05):
                for vz, c in ((-1, 'm'), (1, 'p')):
                    w = r['werte'].get(f'1e-05|{vz*x:+g}')
                    if w: pl(f"n3d{d['k']}_J_x{c}{str(x).replace('.', '')} = {w['J']:.15e}")
    speichere('a', dict(selbsttest=selbst, urteil=ges, faelle=R))
    pl(f"\nTeil a Laufzeit {time.time() - t_all:.0f} s Wanduhr")

# ------------------------------------------------------------------------------------------------ Teil d
WALL_D = 100.0
def knoten(vz, eps, teile, ord_):
    """zusammengesetzte Gauss-Legendre-Knoten in |x| von eps bis 0,05; Rückgabe Punkte (|x|), Gewichte je Teilstück"""
    gr = [eps, 1e-3, 0.005, 0.01, 0.02, 0.03, 0.04, 0.05]
    z, w = np.polynomial.legendre.leggauss(ord_)
    pts, gew = [], {}
    for a, b in zip(gr[:-1], gr[1:]):
        h = (b - a)/teile
        for k in range(teile):
            m = a + (k + 0.5)*h
            for zz, ww in zip(z, w): pts.append(float(m + 0.5*h*zz)); gew[pts[-1]] = 0.5*h*ww
    return pts, gew

def fall_d(job):
    var, M, C, d = job
    s = d['s']; q = 1 + 2*s/3; sy = k929.Sys(M, C, q); eps = 1e-5
    r = dict(var=var, s=s, k=d['k'], q=q, werte={})
    du, dH, s1, R1 = yprime(sy, d)
    s0 = d['jT']/T; R0 = -GAM*(d['u'] @ d['u'].conj().T)
    for vz in (-1, 1):
        K4, K2 = knoten(vz, eps, 4, 8), knoten(vz, eps, 2, 8)
        alle = sorted(set(K4[0]) | set(K2[0]) | {0.02, 0.05})
        out, res = cR(sy, start(sy, d, vz*eps), vz*eps, [vz*a for a in alle], wall=WALL_D)
        k = int(res[4])
        Y = {a: out[i] for i, a in enumerate(alle) if i < k}
        r[f'lauf_{vz:+d}'] = dict(code=int(res[0]), x=float(res[1]), sec=float(res[3]))
        for teile, gew in ((4, K4[1]), (2, K2[1])):
            # Anteil 0..eps aus dem Taylor-Start: int_0^eps xi^2 phi = x^3 (s0 + s1 x) bei x = vz eps (ebenso R)
            e = vz*eps
            Is = e**3*(s0 + s1*e); IR = e**3*(R0 + e*R1); I0s, I0R = Is, IR
            akk = 0
            for a in alle:
                if a not in Y: break
                x = vz*a; u, H, sv, R = zust(sy, Y[a])
                if a in gew:
                    t = T + x**3
                    j = float(np.real(1j*np.vdot(u, ((sy.M + GAM*H) @ C - C @ (sy.M + GAM*H)) @ u)))
                    phi = 3*j/t - 3*x**3*sv/t
                    psi = -3*GAM*(u @ u.conj().T) - 6*LAM*x**3*sv*H
                    Is = Is + vz*gew[a]*x*x*phi; IR = IR + vz*gew[a]*x*x*psi
                if a in (0.02, 0.05):
                    sf = Is/x**3; Rf = IR/x**3
                    r['werte'].setdefault(f'{x:+g}', {})[f'{teile}'] = dict(
                        s=float(sv), rel_s=float(abs(sf - sv)/abs(sv)), rel_R=float(np.linalg.norm(Rf - R)/np.linalg.norm(R)),
                        anteil0=float(abs(I0s/x**3)/abs(sv)))
    return r

def teil_d():
    t_all = time.time()
    k929.build_d()
    Ms, jobs = faelle()
    M, C = Ms['n3']
    jobs += [('n3', M, C, d) for d in k929.daten(M, C) if d['k'] == 1 and d['s'] in (-1, 0)]
    pl("\n################ Teil d: s = x^-3 int_0^x xi^2 phi dxi, R = x^-3 int_0^x xi^2 psi dxi gegen die integrierte Lösung (Bericht ohne Wertung) ################")
    pl(k929.speicher())
    pl("Lösung mit eps = 1e-5 (Taylor-Start; für q = 1/3 und q = 1 ist Y'(0) = 0). Integral: zusammengesetzte Gauss-Legendre-Quadratur (8 Knoten je Stück, 4 Stücke je Teilintervall; zum Vergleich 2)")
    pl("ab |x| = eps über die Zustände an den Knoten; je Richtung eine DOP853-Integration (Zeitgrenze 100 s); Anteil von 0 bis eps aus dem Taylor-Start, x^3 (s0 + s1 x) bzw. x^3 (R0 + x R1) bei |x| = eps.")
    with Pool(4) as pool: R = pool.map(fall_d, jobs, chunksize=1)
    mx = [0.0, 0.0]
    for r in R:
        pl(f"  {r['var']}, q = {r['q']:.4g}, Datensatz {r['k']}:")
        for x in sorted(r['werte'], key=float):
            a, b = r['werte'][x]['4'], r['werte'][x]['2']
            mx = [max(mx[0], a['rel_s']), max(mx[1], a['rel_R'])]
            pl(f"     x = {x}: s = {a['s']:.12g}; rel. Abweichung s {a['rel_s']:.2e}, R {a['rel_R']:.2e} (halbe Stückzahl: {b['rel_s']:.2e}, {b['rel_R']:.2e}); Anteil 0..eps relativ zu s: {a['anteil0']:.1e}")
        fehlt = [v*a for a in (0.02, 0.05) for v in (-1, 1) if f'{v*a:+g}' not in r['werte']]
        if fehlt: pl(f"     nicht erreicht: {fehlt}")
    pl(f"-- Teil d: größte rel. Abweichung an den erreichten Punkten: s {mx[0]:.2e}, R {mx[1]:.2e}")
    speichere('d', dict(max_s=mx[0], max_R=mx[1], faelle=R))
    pl(f"Teil d Laufzeit {time.time() - t_all:.0f} s Wanduhr")

# ------------------------------------------------------------------------------------------------ nachträglich
def lauf_nach(job):
    var, M, C, d, eps, vz = job
    sy = k929.Sys(M, C, 5/3)
    out, res = cR(sy, start(sy, d, vz*eps), vz*eps, [vz*0.01, vz*0.02], wall=60.0)
    W = {}
    for i, a in enumerate((0.01, 0.02)):
        if i < int(res[4]): W[a] = werte(sy, vz*a, out[i])
    return W

def teil_nach():
    """nachträglich (nicht Teil des Urteils): kleinere eps an |x| = 0,01 und 0,02; J aus u gegen t x^3 s an allen Punkten aus Teil a"""
    t_all = time.time(); k929.build_d(); _, jobs = faelle()
    pl("\n################ [NACHTRÄGLICH, nicht Teil des Urteils] ################")
    pl(k929.speicher())
    with open(DAT) as fh: A = json.load(fh)['a']
    pl("-- (N1) Zwangsbedingung J(u) = t x^3 s an den Ausgabepunkten aus Teil a: größter relativer Unterschied |J/(t x^3 s) - 1| je Integrator --")
    for r in A['faelle']:
        m = {}
        for w in r['werte'].values():
            m[w['wer']] = max(m.get(w['wer'], 0.0), abs(w['J']/w['Jtxs'] - 1))
        pl(f"   {r['var']}/{r['k']}: " + ", ".join(f"{k}: {v:.2e}" for k, v in m.items()))
    pl("-- (N2) J-Verletzungen (a1) nach Integrator --")
    for r in A['faelle']:
        if r['a1_verletzt']:
            pl(f"   {r['var']}/{r['k']}: " + ", ".join(f"{k} [{r['werte'][k]['wer']}, t x^3 s hat {'das richtige' if r['werte'][k]['Jtxs']*(-float(k.split('|')[1])) > 0 else 'das falsche'} Vorzeichen]" for k in r['a1_verletzt']))
    pl("-- (N3) a1 bis a4 nur mit DOP853-Punkten: größter a2-Unterschied, an dem beide eps mit DOP853 gerechnet sind --")
    for r in A['faelle']:
        d2 = []
        for k, v in r['a2'].items():
            if all(r['werte'][f'{e}|{k}']['wer'] == 'DOP853' for e in ('0.0001', '1e-05')): d2.append(v)
        pl(f"   {r['var']}/{r['k']}: {len(d2)} Punkte, größter rel. Unterschied {max(d2):.3e}")
    pl("-- (N4) dieselbe Startvorschrift mit eps = 1e-6, 1e-7, 1e-8 (DOP853 wie oben, Zeitgrenze 60 s): rel. Unterschied von J zwischen aufeinanderfolgenden eps an |x| = 0,01 / 0,02 --")
    eps = (1e-5, 1e-6, 1e-7, 1e-8)
    ij = [j + (e, vz) for e in eps for vz in (-1, 1) for j in jobs]
    with Pool(4) as pool: R = pool.map(lauf_nach, ij, chunksize=1)
    W = {(j[0], j[3]['k'], j[4], j[5]): w for j, w in zip(ij, R)}
    for var, M, C, d in jobs:
        for vz in (-1, 1):
            teile = []
            for a, b in zip(eps[:-1], eps[1:]):
                A_, B_ = W[var, d['k'], a, vz], W[var, d['k'], b, vz]
                z = []
                for x in (0.01, 0.02):
                    z.append(f"{abs(A_[x]['J'] - B_[x]['J'])/abs(B_[x]['J']):.2e}" if x in A_ and x in B_ else '-')
                teile.append(f"{a:g}/{b:g}: {z[0]} / {z[1]}")
            vorz = all(w['J']*(-vz) > 0 for e in eps for w in W[var, d['k'], e, vz].values())
            anz = sum(len(W[var, d['k'], e, vz]) for e in eps)
            pl(f"   {var}/{d['k']}, x {'<' if vz < 0 else '>'} 0: " + "; ".join(teile) + f"; Vorzeichen richtig an {anz} erreichten Werten: {vorz if anz else '-'}")
    pl("-- (N5) Teil d, wo die Quadratur nicht konvergiert: n3/1 bei x = +0,02 mit mehr Quadraturstücken je Teilintervall (rel. Abweichung s / R) --")
    var, M, C, d = jobs[0]; sy = k929.Sys(M, C, 5/3); eps = 1e-5
    du, dH, s1, R1 = yprime(sy, d); s0 = d['jT']/T; R0 = -GAM*(d['u'] @ d['u'].conj().T)
    for teile in (4, 64, 512, 2048):
        pts, gew = knoten(1, eps, teile, 8)
        pts = [a for a in pts if a < 0.02]; alle = sorted(set(pts) | {0.02})
        out, res = cR(sy, start(sy, d, eps), eps, alle, wall=100.0)
        if int(res[4]) < len(alle): pl(f"   {teile} Stücke: x = 0,02 nicht erreicht"); continue
        Is = eps**3*(s0 + s1*eps); IR = eps**3*(R0 + eps*R1)
        for a, y in zip(alle[:-1], out[:-1]):
            u, H, sv, R = zust(sy, y); t = T + a**3
            j = float(np.real(1j*np.vdot(u, ((M + GAM*H) @ C - C @ (M + GAM*H)) @ u)))
            Is += gew[a]*a*a*(3*j/t - 3*a**3*sv/t); IR = IR + gew[a]*a*a*(-3*GAM*(u @ u.conj().T) - 6*LAM*a**3*sv*H)
        u, H, sv, R = zust(sy, out[-1])
        pl(f"   {teile} Stücke: {abs(Is/0.02**3 - sv)/abs(sv):.2e} / {np.linalg.norm(IR/0.02**3 - R)/np.linalg.norm(R):.2e}")
    pl(f"Nachträglicher Teil Laufzeit {time.time() - t_all:.0f} s Wanduhr")

if __name__ == "__main__":
    m = sys.argv[1]
    if m == 'a': teil_a()
    elif m == 'd': teil_d()
    elif m == 'nach': teil_nach()
