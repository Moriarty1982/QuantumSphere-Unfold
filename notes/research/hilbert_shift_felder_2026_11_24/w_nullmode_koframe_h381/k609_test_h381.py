"""k609 (H381): Legt die OP5-Sonden-Koframe die Nullmode eps = 2g des W-Vermittlers fest?

System (g=1, kappa=1): i u' = [M + F(t) C] u,  F = rho/t + 1/(kappa t^3),  u^dag u = I_2.
Basis (s, d, p): C = diag(1/4, -1/4, 0), M = {{g,0,r2 g},{0,-g,0},{r2 g,0,eps}}.
d entkoppelt. Gerader Block (s,p): B(t) = {{g+F/4, r2 g},{r2 g, eps}}.

Reduktion: Die Menge der Anfangsdaten u(t0) (3x2, orthonormale Spalten) ist durch den Einheitsvektor n
(orthogonales Komplement) bestimmt; J = (P_s - P_d)/4 = (|n_d|^2 - |n_s|^2)/4. Da die Dynamik linear ist, wird
der gerade Propagator U(t,t0) (2x2) einmal je (eps, rho, t0) integriert und auf alle Anfangsdaten angewendet.
Eine Vollintegration (3x2, Sondenbasis) dient als Kontrolle.

Aufruf: python3 k609_test_h381.py [--fast]   (--fast: Raster 0.1, 50 Daten)
Ausgabe: k609_out.txt neben dieser Datei.
"""
import sys, os, time, warnings
from pathlib import Path
from multiprocessing import Pool
import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp

HERE = Path(__file__).resolve().parent
FAST = "--fast" in sys.argv
G = 1.0
R2 = np.sqrt(2.0)
KAPPA = 1.0
TMAX = 200.0
DT = 0.01
RTOL, ATOL = 1e-10, 1e-12
EPS_STEP = 0.1 if FAST else 0.05
NDATA = 50 if FAST else 200
RHOS = (0.0, -1.0, 1.0)
T0S = (0.5, 1.0, 2.0)

OUT = []
NULLRESTE = []
WARN = []


def P(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s, flush=True)


def Fq(t, rho):
    return rho / t + 1.0 / (KAPPA * t ** 3)


# ---------------------------------------------------------------- Propagator
def propagate(eps, rho, t0, dt=DT):
    tg = np.arange(t0, TMAX + 0.5 * dt, dt)
    tg = np.minimum(tg, TMAX)

    def rhs(t, y):
        F = rho / t + 1.0 / (KAPPA * t ** 3)
        a = G + F / 4.0
        y0, y1, y2, y3 = y  # Y = [[y0,y1],[y2,y3]] zeilenweise
        return np.array([-1j * (a * y0 + R2 * G * y2), -1j * (a * y1 + R2 * G * y3),
                         -1j * (R2 * G * y0 + eps * y2), -1j * (R2 * G * y1 + eps * y3)])

    sol = solve_ivp(rhs, (t0, TMAX), np.array([1, 0, 0, 1], dtype=complex), method="DOP853",
                    t_eval=tg, rtol=RTOL, atol=ATOL)
    U = sol.y.T.reshape(-1, 2, 2)
    return sol.t, U, sol.success


# ---------------------------------------------------------------- Daten
def sample_data(t0, n, seed):
    rng = np.random.default_rng(seed)
    out = []
    while len(out) < n:
        Z = rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2))
        Q, _ = np.linalg.qr(Z)  # Spalten orthonormal, Basis (s,d,p)
        Ps = np.sum(abs(Q[0]) ** 2)
        Pd = np.sum(abs(Q[1]) ** 2)
        if Ps - Pd > 0:
            out.append(Q)
    return np.array(out)


DATA = {}
BLOCH = None


def bloch_dirs(nth=24, nph=24):
    th = np.linspace(0, np.pi, nth)
    ph = np.linspace(0, 2 * np.pi, nph, endpoint=False)
    w = []
    for a in th:
        for b in ph:
            w.append([np.cos(a / 2), np.sin(a / 2) * np.exp(1j * b)])
    return np.array(w)


def task_A(args):
    eps, rho, t0 = args
    t, U, ok = propagate(eps, rho, t0)
    Q = DATA[t0]  # N x 3 x 2, (s,d,p)
    Pd = np.sum(abs(Q[:, 1, :]) ** 2, axis=1)
    ue0 = Q[:, [0, 2], :]  # N x 2 x 2 (s,p)
    srow = np.einsum("tc,ncj->ntj", U[:, 0, :], ue0)
    Ps = np.sum(abs(srow) ** 2, axis=2)
    J = 0.25 * (Ps - Pd[:, None])
    good = np.all(J > 0, axis=1)
    minJ = J.min(axis=1)
    # worst-case-Maß m = min_w max_t |(U w)_s|^2 ueber Bloch-Richtungen
    sub = U[::2, 0, :]
    v = sub @ BLOCH.T  # T x ndir
    m = float(np.min(np.max(abs(v) ** 2, axis=0)))
    return (eps, rho, t0, good.mean(), int(good.sum()), float(minJ.mean()), m, m / (1 + m), ok)


def main():
    t_start = time.time()
    with warnings.catch_warnings(record=True) as wl:
        warnings.simplefilter("always")
        run()
        for w in wl:
            WARN.append(f"{w.category.__name__}: {w.message}")
    P("")
    P("=== Warnungen (Python) ===")
    if WARN:
        for w in WARN:
            P(w)
    else:
        P("keine Warnungen; alle solve_ivp-Laeufe success=True" if not any("success=False" in x for x in WARN) else "")
    P(f"Laufzeit {time.time() - t_start:.0f} s; FAST={FAST}; Raster-Schritt {EPS_STEP}; Daten {NDATA}")
    (HERE / "k609_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")


def run():
    global BLOCH
    P("k609 (H381) Hauptrechnung Python.  g=1, kappa=1, rtol 1e-10, atol 1e-12, Ausgabe-Zeitschritt", DT)
    if FAST:
        P("HINWEIS: --fast: Raster 0.1, 50 Daten (Abweichung vom Auftrag).")
    # ===================== 1. Kontrollen: symbolisch =====================
    P("\n=== 1. Kontrollen (symbolisch, Nullreste) ===")
    g, e = sp.symbols("g epsilon", positive=True)
    Hg = sp.Matrix([[0, g, g], [g, 0, g], [g, g, e]])
    ev0 = Hg.subs(e, 0).eigenvals()
    ev2 = Hg.subs(e, 2 * g).eigenvals()
    P("Eigenwerte H_g bei eps=0:", {sp.simplify(k): v for k, v in ev0.items()})
    P("Eigenwerte H_g bei eps=2g:", {sp.simplify(k): v for k, v in ev2.items()})
    P("det(3g I - H_g) =", sp.factor((3 * g * sp.eye(3) - Hg).det()))
    # Basiswechsel Sonde -> (s,d,p)
    r = sp.sqrt(2)
    Pm = sp.Matrix([[1 / r, 1 / r, 0], [1 / r, -1 / r, 0], [0, 0, 1]])  # Spalten s,d,p
    Hsdp = sp.simplify(Pm.T * Hg * Pm)
    Hexp = sp.Matrix([[g, 0, r * g], [0, -g, 0], [r * g, 0, e]])
    res_H = sp.simplify(Hsdp - Hexp)
    Csonde = sp.diag(sp.Matrix([[0, sp.Rational(1, 4)], [sp.Rational(1, 4), 0]]), 0)
    Csdp = sp.simplify(Pm.T * Csonde * Pm)
    res_C = sp.simplify(Csdp - sp.diag(sp.Rational(1, 4), -sp.Rational(1, 4), 0))
    P("Nullrest P^T H P - {{g,0,r2 g},{0,-g,0},{r2 g,0,eps}}:", res_H.tolist())
    P("Nullrest P^T C P - diag(1/4,-1/4,0):", res_C.tolist())
    Fs = sp.symbols("F", real=True)
    Pd = sp.Matrix([1, -1, 0]) * sp.Matrix([1, -1, 0]).T / 2  # Projektor auf d in Sondenbasis
    comm = sp.simplify(Pd * (Hg + Fs * Csonde) - (Hg + Fs * Csonde) * Pd)
    P("Nullrest [P_d, H_g + F C] (Sondenbasis):", comm.tolist())
    Be = sp.Matrix([[g + Fs / 4, r * g], [r * g, e]])
    P("det B = ", sp.expand(Be.det()), "; Bedingung det B=0 <=> eps(g+F/4) = 2 g^2:",
      sp.simplify(Be.det() - (e * (g + Fs / 4) - 2 * g ** 2)))
    P("det(Be) bei F=0, eps=2g:", sp.simplify(Be.subs({Fs: 0, e: 2 * g}).det()),
      " Eigenwerte:", Be.subs({Fs: 0, e: 2 * g}).eigenvals())
    # Beispiel #628
    sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    sz = sp.Matrix([[1, 0], [0, -1]])
    probe = sp.Matrix([2, -1 + sp.I]) / sp.sqrt(6)
    Cc = sz / 4
    Mm = sy
    t = sp.Rational(1, 2)
    F0 = 1 / (1 * t ** 3)  # rho=0, kappa=1
    Ht = Mm + F0 * Cc
    A1 = sp.I * (Mm * Cc - Cc * Mm)
    A2 = sp.I * (Ht * A1 - A1 * Ht)
    J0 = sp.simplify((probe.H * Cc * probe)[0])
    J1 = sp.simplify((probe.H * A1 * probe)[0])
    J2 = sp.simplify((probe.H * A2 * probe)[0])
    Hub = (J1 / J0 - 1 / t) / 3
    acc = (J2 / J0 - (J1 / J0) ** 2 + 1 / t ** 2) / 3 + Hub ** 2
    P("Beispiel #628 (M=sigma_y, C=sigma_z/4, F(1/2)=8): (J,J',J'') =", (J0, J1, J2), " H =", Hub, " a''/a =", acc)
    P("Nullreste gegen (1/12,1/3,1), 2/3, 4/9:", (J0 - sp.Rational(1, 12), J1 - sp.Rational(1, 3), J2 - 1,
                                                  Hub - sp.Rational(2, 3), acc - sp.Rational(4, 9)))
    # numerisch dieselbe Formel
    pn = np.array([2, -1 + 1j]) / np.sqrt(6)
    syn = np.array([[0, -1j], [1j, 0]]); szn = np.diag([1.0, -1.0]) / 4
    Htn = syn + 8 * szn
    a1 = 1j * (syn @ szn - szn @ syn); a2 = 1j * (Htn @ a1 - a1 @ Htn)
    nj = [np.real(pn.conj() @ X @ pn) for X in (szn, a1, a2)]
    P("numerisch (J,J',J'') =", nj)

    # ===================== Kontrolle: Vollintegration 3x2 =====================
    P("\n=== Kontrolle: Vollintegration (3x2, Sondenbasis) gegen Propagator-Methode ===")
    Msonde = np.array([[0, G, G], [G, 0, G], [G, G, 2.0]])
    Cs = np.zeros((3, 3)); Cs[0, 1] = Cs[1, 0] = 0.25
    Pm_n = np.array([[1 / R2, 1 / R2, 0], [1 / R2, -1 / R2, 0], [0, 0, 1]])
    d_vec = Pm_n[:, 1]
    rng = np.random.default_rng(1)
    for rho, t0 in ((-1.0, 1.0), (0.0, 0.5)):
        # zulaessiges Datum
        while True:
            Z = rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2))
            Q, _ = np.linalg.qr(Z)
            if (np.sum(abs(Q[0]) ** 2) - np.sum(abs(Q[1]) ** 2)) > 0:
                break
        u0 = Pm_n @ Q  # Sondenbasis
        tg = np.arange(t0, TMAX + 1e-9, 0.01); tg = np.minimum(tg, TMAX)

        def rhs(tt, y):
            Hh = Msonde + Fq(tt, rho) * Cs
            return (-1j * (Hh @ y.reshape(3, 2))).ravel()
        sol = solve_ivp(rhs, (t0, TMAX), u0.ravel().astype(complex), method="DOP853", t_eval=tg, rtol=RTOL, atol=ATOL)
        Uf = sol.y.T.reshape(-1, 3, 2)
        Jf = np.real(np.einsum("tij,ik,tkj->t", Uf.conj(), Cs, Uf))
        t_, U, ok = propagate(2.0, rho, t0)
        ue0 = Q[[0, 2], :]
        ue = np.einsum("tab,bj->taj", U, ue0)
        Pd0 = np.sum(abs(Q[1]) ** 2)
        Jp = 0.25 * (np.sum(abs(ue[:, 0, :]) ** 2, axis=1) - Pd0)
        gram = np.einsum("tij,tik->tjk", Uf.conj(), Uf) - np.eye(2)
        Pdf = np.sum(abs(np.einsum("i,tij->tj", d_vec, Uf)) ** 2, axis=1)
        P(f"rho={rho}, t0={t0}: max|J_voll - J_Propagator| = {np.max(abs(Jf - Jp)):.2e}; max|u^dag u - I| = "
          f"{np.max(abs(gram)):.2e}; max|P_d - P_d(t0)| = {np.max(abs(Pdf - Pd0)):.2e}; success={sol.success}, {ok}")

    # ===================== Teil A =====================
    P("\n=== Teil A: Zulaessigkeit J(t) > 0 auf [t0, 200] ===")
    P("Analytik: P_d erhalten; mit n = Einheitsvektor im Komplement von span(u): J = (|n_d|^2 - |n_s(t)|^2)/4, n(t) = V n(t0).")
    P("Fuer jedes eps existiert ein zulaessiges Datum mit J>0 stets: n = e_d (J = 1/4 konstant). Nicht fuer alle: n_d -> 0 mit")
    P("n_s(t0)=0, n_p ~ 1 liefert wegen der Kopplung sqrt2 g != 0 stets |n_s(t)|^2 > |n_d|^2 zu spaeterer Zeit (siehe m(eps) unten).")
    BLOCH = bloch_dirs()
    eps_grid = np.round(np.arange(-4.0, 6.0 + 1e-9, EPS_STEP), 10)
    eps_grid = np.unique(np.concatenate([eps_grid, [0.0, 1.0, 2.0, 3.0]]))
    for t0 in T0S:
        DATA[t0] = sample_data(t0, NDATA, seed=int(609000 + 10 * t0))
    tasks = [(float(ee), rho, t0) for rho in RHOS for t0 in T0S for ee in eps_grid]
    t1 = time.time()
    with Pool(os.cpu_count()) as pool:
        res = pool.map(task_A, tasks, chunksize=4)
    P(f"Teil A: {len(tasks)} Propagator-Integrationen in {time.time() - t1:.0f} s, {NDATA} Daten je t0, success alle:",
      all(r_[-1] for r_ in res))
    for r_ in res:
        if not r_[-1]:
            WARN.append(f"solve_ivp success=False bei eps={r_[0]}, rho={r_[1]}, t0={r_[2]}")
    R = {}
    for (ee, rho, t0, fr, nk, mj, m, dc, ok) in res:
        R[(rho, t0, round(ee, 10))] = (fr, nk, mj, m, dc)
    show = [-4, -3, -2, -1, 0, 0.5, 1, 1.5, 1.8, 1.9, 1.95, 2, 2.05, 2.1, 2.2, 2.5, 3, 4, 5, 6]
    for rho in RHOS:
        for t0 in T0S:
            P(f"\n-- rho_vac={rho}, t0={t0}: Anteil der Daten mit J>0 auf ganzem Intervall (N={NDATA}); m(eps); delta_c=m/(1+m)")
            P("   eps   Anteil   n_gut   <min J>    m(eps)   delta_c")
            for ee in show:
                k = (rho, t0, round(float(ee), 10))
                if k in R:
                    fr, nk, mj, m, dc = R[k]
                    P(f"  {ee:5.2f}  {fr:6.3f}  {nk:5d}  {mj:+.4f}  {m:8.4f}  {dc:7.4f}")
            fr_all = np.array([R[(rho, t0, round(float(x), 10))][0] for x in eps_grid])
            m_all = np.array([R[(rho, t0, round(float(x), 10))][3] for x in eps_grid])
            P(f"   Anteil: min {fr_all.min():.3f} bei eps={eps_grid[fr_all.argmin()]:.2f}, max {fr_all.max():.3f} bei eps={eps_grid[fr_all.argmax()]:.2f}; "
              f"alle Anteile==1: {bool(np.all(fr_all == 1))}; Anteil>0 fuer alle eps: {bool(np.all(fr_all > 0))}")
            P(f"   m(eps): min {m_all.min():.4f} bei eps={eps_grid[m_all.argmin()]:.2f}, max {m_all.max():.4f} bei eps={eps_grid[m_all.argmax()]:.2f}; "
              f"m>=1 (kein Zwang): {int(np.sum(m_all >= 1 - 1e-9))} Punkte")
            # Auszeichnung bei eps=2: lokale Extrema und Knickmass
            i2 = int(np.argmin(abs(eps_grid - 2.0)))
            d2 = np.abs(fr_all[2:] - 2 * fr_all[1:-1] + fr_all[:-2])
            rank = int(np.sum(d2 > abs(fr_all[i2 + 1] - 2 * fr_all[i2] + fr_all[i2 - 1]))) + 1
            loc = [float(eps_grid[i]) for i in range(1, len(eps_grid) - 1)
                   if (fr_all[i] > fr_all[i - 1] and fr_all[i] >= fr_all[i + 1]) or
                   (fr_all[i] < fr_all[i - 1] and fr_all[i] <= fr_all[i + 1])]
            P(f"   Anteil bei 2 / Nachbarn 1.95, 2.05: {fr_all[i2]:.3f} / {fr_all[i2-1]:.3f}, {fr_all[i2+1]:.3f}; "
              f"Rang der 2. Differenz bei eps=2 unter {len(d2)}: {rank}")
            P(f"   lokale Extrema des Anteils (Stichprobenrauschen ~ {1/np.sqrt(NDATA):.2f}): {loc[:12]}{' ...' if len(loc) > 12 else ''}")
            mloc = [float(eps_grid[i]) for i in range(1, len(eps_grid) - 1)
                    if (m_all[i] > m_all[i - 1] and m_all[i] >= m_all[i + 1]) or
                    (m_all[i] < m_all[i - 1] and m_all[i] <= m_all[i + 1])]
            P(f"   lokale Extrema von m(eps): {mloc[:12]}{' ...' if len(mloc) > 12 else ''}")
    # globales Fazit A
    allfr = np.array([[R[(rho, t0, round(float(x), 10))][0] for x in eps_grid] for rho in RHOS for t0 in T0S])
    P("\nFazit A (Zahlen): Anteil==1 (J>0 fuer alle Daten) kommt vor bei:", int(np.sum(allfr == 1)), "von", allfr.size, "Rasterpunkten;")
    P("   kleinster Anteil ueber alles:", allfr.min(), "; groesster:", allfr.max())

    # ===================== Teil B =====================
    P("\n=== Teil B: Bedingung eps(g+F/4) = 2 g^2 ===")
    P("Fuer eps=2, g=1: eps(g+F/4) - 2 g^2 = F/2. F = rho/t + 1/t^3 = 0 <=> rho t^2 = -1.")
    for rho in RHOS:
        if rho < 0:
            P(f"  rho={rho}: F(t*)=0 bei t* = {np.sqrt(-1 / rho):.6f} (exakt, loesungsunabhaengig); F>0 fuer t<t*, F<0 danach; F->0- fuer t->inf")
        else:
            P(f"  rho={rho}: kein endliches t* mit F=0 (F>0 fuer alle t); F->0+ nur fuer t->inf")
    P("t*_eps aus c t^3 - rho t^2 - 1 = 0, c = 4(2g/eps - 1), positive reelle Wurzeln:")
    for rho in RHOS:
        for ee in (1.0, 1.5, 1.9, 2.0, 2.1, 2.5, 3.0, 4.0):
            c = 4 * (2 / ee - 1)
            if abs(c) < 1e-14:
                roots = [np.sqrt(-1 / rho)] if rho < 0 else []
            else:
                rr = np.roots([c, -rho, 0, -1])
                roots = sorted(float(x.real) for x in rr if abs(x.imag) < 1e-9 and x.real > 0)
            P(f"   rho={rho:+.0f} eps={ee:.2f}: t* = {[round(x, 6) for x in roots]}")
    P("Selbstkonsistente Ereigniszeiten fuer ausgewaehlte Loesungen aus A (eps=2): V_t=0, a''=0, J-Maximum; Wert eps(g+F/4)-2g^2 = F/2 dort.")
    P("V_t = 1/t - H, 3H = J'/J - 1/t,  a''/a = (J''/J - (J'/J)^2 + 1/t^2)/3 + H^2.")
    Cev = np.diag([0.25, 0.0])
    Mev = np.array([[G, R2 * G], [R2 * G, 2.0]])
    A1m = 1j * (Mev @ Cev - Cev @ Mev)
    for rho in RHOS:
        for t0 in T0S:
            t_, U, ok = propagate(2.0, rho, t0)
            Q = DATA[t0]
            Pd = np.sum(abs(Q[:, 1, :]) ** 2, axis=1)
            ue0 = Q[:, [0, 2], :]
            ue = np.einsum("tab,nbj->ntaj", U, ue0)
            Ps = np.sum(abs(ue[:, :, 0, :]) ** 2, axis=2)
            Jn = 0.25 * (Ps - Pd[:, None])
            good = np.where(np.all(Jn > 0, axis=1))[0]
            P(f"\n  rho={rho}, t0={t0}: Daten mit J>0 stets: {len(good)} von {NDATA}")
            F = Fq(t_, rho)
            for n in good[:3]:
                un = ue[n]  # T x 2 x 2
                # J, J', J'' (gerader Block; d-Block liefert konstanten Beitrag zu J, keine zu J', J'')
                J = Jn[n]
                J1 = np.real(np.einsum("taj,ab,tbj->t", un.conj(), A1m, un))
                A2 = 1j * ((Mev[None] + F[:, None, None] * Cev[None]) @ A1m[None] - A1m[None] @ (Mev[None] + F[:, None, None] * Cev[None]))
                J2 = np.real(np.einsum("taj,tab,tbj->t", un.conj(), A2, un))
                H = (J1 / J - 1 / t_) / 3
                Vt = 1 / t_ - H
                acc = (J2 / J - (J1 / J) ** 2 + 1 / t_ ** 2) / 3 + H ** 2

                def zc(f, tt, kind="any"):
                    s = np.sign(f)
                    idx = np.where(s[:-1] * s[1:] < 0)[0]
                    out = []
                    for i in idx:
                        x = tt[i] - f[i] * (tt[i + 1] - tt[i]) / (f[i + 1] - f[i])
                        out.append(x)
                    return np.array(out)
                tV = zc(Vt, t_); tA = zc(acc, t_)
                # Maximum von J: J' von + nach -
                idxM = np.where((J1[:-1] > 0) & (J1[1:] < 0))[0]
                tMax = np.array([t_[i] - J1[i] * DT / (J1[i + 1] - J1[i]) for i in idxM])
                Jchk = np.max(abs(J1 - np.gradient(J, t_)))  # grobe Kontrolle J' analytisch vs numerisch
                P(f"   Loesung #{n}: J(t0)={J[0]:.4f}, min J={J.min():.4f}, max J={J.max():.4f}; "
                  f"|J'_ana - gradient|max = {Jchk:.1e}")
                for name, tt in (("V_t=0", tV), ("a''=0", tA), ("Max J", tMax)):
                    if len(tt) == 0:
                        P(f"     {name}: keine Zeitpunkte in [{t0},200]")
                        continue
                    val = 2 * (G + Fq(tt, rho) / 4) - 2 * G ** 2
                    P(f"     {name}: {len(tt)} Zeitpunkte; erste 3: {np.round(tt[:3], 4).tolist()}; "
                      f"Wert eps(g+F/4)-2g^2 dort (erste 3): {np.round(val[:3], 5).tolist()}; min|Wert| = {np.abs(val).min():.2e} bei t={tt[np.abs(val).argmin()]:.3f}")
                    if rho < 0:
                        P(f"       naechster Zeitpunkt zu t*=1: {tt[np.abs(tt - 1).argmin()]:.4f} (|Abstand| {np.abs(tt - 1).min():.2e})")

    # ===================== Teil C =====================
    P("\n=== Teil C: Mitfuehrung in der momentanen Nullmode des geraden Blocks B(t) = {{g+F/4, r2 g},{r2 g, eps}} ===")
    P("Mode = Eigenvektor des Eigenwerts kleinsten |lambda| bei t0 (exakte Nullmode nur bei eps0 = 2g/(1+F(t0)/4)); gleicher Zweig (aufsteigende Ordnung) wird verfolgt.")
    P("leck(t) = 1 - |<v(t)| U(t,t0) v(t0)>|^2 ; max ueber t in [t0,200] und Endwert.")
    c_eps = list(np.round(np.arange(0.0, 4.0 + 1e-9, 0.1), 10)) + [1.95, 2.05]
    c_eps = sorted(set(c_eps))
    t0c = T0S + (20.0,)
    best = {}
    for rho in RHOS:
        for t0 in t0c:
            eps0 = 2 * G / (1 + Fq(t0, rho) / 4)
            P(f"\n-- rho={rho}, t0={t0}: exakte Nullmode bei t0 fuer eps0 = {eps0:.6f}")
            P("   eps    max leck    Endleck   lambda(t0)   lambda(200)")
            rows = []
            for ee in sorted(set(c_eps + [round(eps0, 6)])):
                t_, U, ok = propagate(ee, rho, t0)
                F = Fq(t_, rho)
                B = np.zeros((len(t_), 2, 2))
                B[:, 0, 0] = G + F / 4; B[:, 0, 1] = B[:, 1, 0] = R2 * G; B[:, 1, 1] = ee
                lam, vec = np.linalg.eigh(B)
                br = int(np.argmin(abs(lam[0])))
                vv = vec[:, :, br]
                # Phasenfixierung nicht noetig: nur Betrag
                w = U @ vv[0]
                ov = np.abs(np.einsum("ta,ta->t", vv.conj(), w)) ** 2
                leck = 1 - ov
                rows.append((ee, leck.max(), leck[-1], lam[0, br], lam[-1, br]))
                if abs(ee - round(ee, 1)) < 1e-9 or abs(ee - 1.95) < 1e-9 or abs(ee - 2.05) < 1e-9 or abs(ee - round(eps0, 6)) < 1e-9:
                    if ee in (0.0, 0.5, 1.0, 1.5, 1.8, 1.9, 1.95, 2.0, 2.05, 2.1, 2.2, 2.5, 3.0, 4.0) or abs(ee - round(eps0, 6)) < 1e-9:
                        P(f"  {ee:6.3f}  {leck.max():.3e}  {leck[-1]:.3e}  {lam[0, br]:+.4f}   {lam[-1, br]:+.5f}" + ("   <- eps0" if abs(ee - round(eps0, 6)) < 1e-9 else ""))
            arr = np.array(rows)
            im = int(arr[:, 1].argmin())
            P(f"   kleinstes max leck: {arr[im, 1]:.3e} bei eps={arr[im, 0]:.3f}; Anzahl eps mit max leck < 1e-6: {int(np.sum(arr[:, 1] < 1e-6))} von {len(arr)}")
            best[(rho, t0)] = (arr[im, 0], arr[im, 1], int(np.sum(arr[:, 1] < 1e-6)))
    P("\nFazit C (Zahlen): (rho, t0): (eps mit kleinstem max leck, Wert, Anzahl eps mit < 1e-6)")
    for k, v in best.items():
        P("  ", k, v)


if __name__ == "__main__":
    main()
