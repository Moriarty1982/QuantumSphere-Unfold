# H648 / k923: Folgt die Rückwirkung a^3 = lambda J/t (oder eine fallende Kopplung) aus der deklarierten Wirkung?
# Teil E: Euler-Lagrange-Gleichungen exakt (SymPy). Teil N: Läufe, Saat 648. Vorgabe: Vorab_H648_Grund_Rueckwirkung.md.
#
# Integrator: DOP853 (Koeffizienten aus scipy) in C (Quelltext unten, wird nach $TMPDIR übersetzt), weil die Läufe zu W(-1) und W(-1/2)
# extrem steif sind. Unabhängige Kontrolle gegen scipy.DOP853 in Python im Abschnitt "Kontrollen".
# Unabhängige Variable sigma mit dsigma = (1 + |g|) dt für alle Mitglieder. Für w < 0 wird statt ln J die gleichwertige Variable
# psi = Phi - Phi(t0), Phi = k J^(-1/k) (also ln J = -k ln(Phi/k)) mitintegriert: dpsi = -J^(-p) J' dt. J wird nur aus psi gebildet;
# |u^+Cu - J| ist als Kontrolle ausgewiesen.
# Zeitgrenze 300 s je Lauf (Vorab). Nur für W(-1), W(-1/2): Ein Lauf wird nach 20 s vorzeitig als "nicht fertig" beendet, wenn die
# Hochrechnung der Restzeit über 600 s liegt (doppelte Zeitgrenze); als Kontrolle laufen je 4 solche Starts die vollen 300 s.
# Aufruf: OMP_NUM_THREADS=1 python k923_grund_rueckwirkung.py [E|N|alles]   (schreibt k923_out.txt, k923_daten.json)
import os, sys, json, time, ctypes, subprocess, tempfile, numpy as np
from multiprocessing import Pool

_me = os.path.abspath(__file__); HERE = os.path.dirname(_me); _H648 = HERE
LOG = []
def pl(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print(s, flush=True)
    open(os.path.join(_H648, 'k923_out.txt'), 'w').write("\n".join(LOG) + "\n")
def PF(b): return 'PASS' if b else 'FAIL'

# ====================================================================================================== Teil E
def teil_E():
    import sympy as sp
    pl("\n################ Teil E (SymPy, exakt) ################")
    t = sp.Symbol('t', real=True)
    kap, rho, lam, w = sp.symbols('kappa rho lambda_H w')
    I = sp.I
    n, ncol = 3, 2
    c = sp.symbols('c1:4', real=True)
    C = sp.diag(*c)
    md = sp.symbols('m1:4', real=True); x12, y12, x13, y13, x23, y23 = sp.symbols('x12 y12 x13 y13 x23 y23', real=True)
    M = sp.Matrix([[md[0], x12 + I*y12, x13 + I*y13], [x12 - I*y12, md[1], x23 + I*y23], [x13 - I*y13, x23 - I*y23, md[2]]])
    Fn = lambda nm: sp.Function(nm)(t)
    N, a, b0, q, r, Z = (Fn(s) for s in ('N', 'a', 'b0', 'q', 'r', 'Z'))
    f = Fn('f')
    P  = sp.Matrix(n, ncol, lambda i, k: Fn(f'P{i}{k}'))
    Pc = sp.Matrix(n, ncol, lambda i, k: Fn(f'Pc{i}{k}'))
    U  = sp.Matrix(n, ncol, lambda i, k: Fn(f'U{i}{k}'))
    Uc = sp.Matrix(n, ncol, lambda i, k: Fn(f'Uc{i}{k}'))
    tr = lambda X: sum(X[i, i] for i in range(X.shape[0]))
    def lagr(W, mit_q=True, mit_r=True, Qk=None):
        X0 = tr(Pc.T * C * P)
        kin = I/2 * sum(Pc[i, k]*P[i, k].diff(t) - Pc[i, k].diff(t)*P[i, k] for i in range(n) for k in range(ncol))
        L = -3/kap*(a**2*b0.diff(t) + N*a*b0**2) - N*a**3*rho + a**(3*W)*(kin - N*tr(Pc.T*M*P))
        if mit_q: L += q*(N - X0.diff(t))
        if mit_r: L += 3*r*(a - b0*X0)
        if Qk is not None: L += -N*a**3*lam*tr(Pc.T*Qk*P)**2
        return L, X0
    def EL(L, y): return sp.diff(L, y) - sp.diff(sp.diff(L, y.diff(t)), t)
    def zero(e): return sp.simplify(sp.powsimp(sp.expand(sp.powsimp(sp.expand(e), force=False)), force=False)) == 0
    ok_all = []
    def check(name, cond):
        ok_all.append(bool(cond)); pl(f"  [{PF(cond)}] {name}")
    JU = tr(Uc.T*C*U); mU = tr(Uc.T*M*U)
    def sub_u(expr, W):              # Psi = a^(-3W/2) u
        d = {}
        for i in range(n):
            for k in range(ncol):
                d[P[i, k]] = a**(-3*W/2)*U[i, k]; d[Pc[i, k]] = a**(-3*W/2)*Uc[i, k]
        return expr.subs(d, simultaneous=True).doit()
    def udot(Hm):                    # i u' = H u  (H hermitesch), Ersetzungen für u' und u^+'
        d = {}
        V = -I*Hm*U; Vc = I*Hm.conjugate().subs({sp.conjugate(z): z for z in (N, a, f, lam)})*Uc
        for i in range(n):
            for k in range(ncol):
                d[U[i, k].diff(t)] = V[i, k]; d[Uc[i, k].diff(t)] = Vc[i, k]
        return d
    Mc = M.subs({y12: -y12, y13: -y13, y23: -y23})       # konjugierte Matrix (C ist reell, f, N reell)
    def udot_(sc_M, coefC, extra1=0):      # H = sc_M*M + coefC*C + extra1*1
        V = -I*(sc_M*M + coefC*C + extra1*sp.eye(n))*U; Vc = I*(sc_M*Mc + coefC*C + extra1*sp.eye(n))*Uc
        d = {}
        for i in range(n):
            for k in range(ncol):
                d[U[i, k].diff(t)] = V[i, k]; d[Uc[i, k].diff(t)] = Vc[i, k]
        return d

    def herleiten(W, tag):
        L, X0 = lagr(W)
        pl(f"\n-- {tag}: X0 = a^(-3w) J, Variation nach N, a, b0, q, r, Psi (N und X0 nicht vorab gesetzt) --")
        check("q-Gleichung: N - dX0/dt = 0  (also dX0/dt = N)", zero(EL(L, q) - (N - X0.diff(t))))
        check("r-Gleichung: 3(a - b0 X0) = 0  (also b0 = a/X0)", zero(EL(L, r) - 3*(a - b0*X0)))
        EN = EL(L, N)
        check("N-Gleichung: q = 3 a b0^2/kappa + a^3 rho + a^(3w) eps  (eps = tr Psi^+ M Psi)",
              zero(EN - (-3*a*b0**2/kap - a**3*rho + q - a**(3*W)*tr(Pc.T*M*P))))
        check("b0-Gleichung: -(6/kappa) N a b0 + (6/kappa) a a' - 3 r X0 = 0  (also r = 2a(a' - N b0)/(kappa X0))",
              zero(EL(L, b0) - (6*a*a.diff(t)/kap - 6*N*a*b0/kap - 3*r*X0)))
        res = []
        for i in range(n):
            for k in range(ncol):
                E = sub_u(EL(L, Pc[i, k]), W)
                soll = a**(3*W/2)*(I*U[i, k].diff(t) - N*(M*U)[i, k] + (q.diff(t) - 3*r*b0)/a**(3*W)*(C*U)[i, k])
                res.append(zero(E - soll))
        check("Psi-Gleichung: i u' = N M u - f C u mit f = (q' - 3 r b0)/a^(3w), alle 6 Komponenten", all(res))
        # a-Gleichung auf der Lösung
        Ea = sub_u(EL(L, a), W)
        Ea = Ea.subs({r: 2*a*(a.diff(t) - N*b0)/(kap*Z)}).subs(b0, a/Z).doit()
        Ea = Ea.subs(Z.diff(t), N).subs(udot_(N, -f)).doit()
        soll = -3*N*a**2*(rho + 1/(kap*Z**2)) - 3*W*f*JU/a
        check("a-Gleichung (b0, r, u' eingesetzt): E_a = -3 N a^2 (rho + 1/(kappa X0^2)) - 3 w f J/a", zero(Ea - soll))
        fsol = -N*a**(3 - 3*W)*(rho/Z + 1/(kap*Z**3))/W
        check("mit J = a^(3w) X0: E_a = 0  <=>  f = -N a^(3-3w) (rho/X0 + 1/(kappa X0^3))/w", zero(soll.subs(f, fsol).subs(JU, a**(3*W)*Z) if False else
              -3*N*a**2*(rho + 1/(kap*Z**2)) - 3*W*fsol*(a**(3*W)*Z)/a))
        # Konsistenz: q' - 3 r b0 aus den rekonstruierten q, r, b0
        J, Jd = sp.symbols('J Jd')
        qrec = 3*a**3/(kap*Z**2) + a**3*rho + mU
        rrec = 2*a*(a.diff(t) - N*a/Z)/(kap*Z)
        kons = qrec.diff(t) - 3*rrec*a/Z
        kons = kons.subs(Z.diff(t), N).subs(udot_(N, -fsol)).doit()
        # Zwang J = a^(3w) Z: a' = (J' - a^(3w) N)/(3 w a^(3w-1) Z),  J' aus der Sondengleichung
        Jdot = sp.expand(JU.diff(t).subs(udot_(N, -fsol)).doit())
        K = I*(M*C - C*M)
        check("J' = N tr u^+ i[M,C] u  (unabhängig von f)", zero(Jdot - N*tr(Uc.T*K*U)))
        rest = sp.expand(kons - a**(3*W)*fsol)
        # rest = tr u^+... : m' = -g J'
        mdot = sp.expand(mU.diff(t).subs(udot_(N, -fsol)).doit())
        check("m' = -g J' mit g = -f/N (m = tr u^+ M u)", zero(mdot - (fsol/N)*Jdot))
        adot = (Jdot - a**(3*W)*N)/(3*W*a**(3*W - 1)*Z)
        rest = rest.subs(a.diff(t), adot)
        # J = a^(3w) Z: eine Diagonalkomponente eliminieren
        eins = sp.solve(sp.Eq(JU, a**(3*W)*Z), Uc[0, 0])[0]
        num = sp.together(rest.subs(Uc[0, 0], eins))
        num = sp.numer(num)
        check("Konsistenz (System geschlossen): q' - 3 r b0 - a^(3w) f = 0 mit a' aus dem Zwang J = a^(3w) X0", zero(num))
        return fsol

    fs = herleiten(sp.Integer(1), "E1 (Bestand, w = 1)")
    g1 = sp.factor(-fs/N)
    pl(f"  E1: g = -f/N = {g1}   (Z = X0); a^3 = J/X0; i u' = N [M + g C] u")
    check("E1: g = rho/X0 + 1/(kappa X0^3)", sp.simplify(g1 - (rho/Z + 1/(kap*Z**3))) == 0)
    T = sp.Symbol('T', positive=True)
    at = Fn('a')
    q1 = (3*a*b0**2/kap + a**3*rho + a**3*sp.Symbol('eps')).subs(b0, a/t)
    r1 = 2*a*(a.diff(t) - a/t)/(kap*t)
    H = sp.Symbol('H')
    check("E1, N=1, X0=t: q = a^3 (rho + eps + 3/(kappa t^2)), r = 2 a^2 (H - 1/t)/(kappa t), f = -rho/t - 1/(kappa t^3)",
          sp.simplify(q1 - a**3*(rho + sp.Symbol('eps') + 3/(kap*t**2))) == 0 and
          sp.simplify(r1.subs(a.diff(t), H*a) - 2*a**2*(H - 1/t)/(kap*t)) == 0 and
          sp.simplify((fs.subs(N, 1).subs(Z, t)) - (-rho/t - 1/(kap*t**3))) == 0)

    fsw = herleiten(w, "E2 (Familie W(w), w symbolisch != 0)")
    gw = sp.simplify(-fsw/N)
    X, Jsym = sp.symbols('X J', positive=True)
    gwXJ = (1/w)*(Jsym/X)**((1 - w)/w)*(rho/X + 1/(kap*X**3))
    pl(f"  E2: g_w = -f/N = {gw}")
    a3 = (Jsym/X)**(1/w)
    check("E2: mit a^(3w) = J/X0: g_w = (1/w) (J/X0)^((1-w)/w) (rho/X0 + 1/(kappa X0^3))  (Vorzeichen und Vorfaktor der Handrechnung)",
          sp.simplify(sp.expand_power_base(sp.powsimp(gw.subs(Z, X).subs(a, a3**sp.Rational(1, 3)) - gwXJ, force=True), force=True).rewrite(sp.exp).subs({}) ) == 0
          or sp.simplify(sp.powdenest(gw.subs(Z, X).subs(a, sp.exp((sp.log(Jsym) - sp.log(X))/(3*w))) - gwXJ.subs(Jsym, Jsym), force=True).rewrite(sp.exp)) == 0
          or all(abs(complex((gw.subs(Z, X).subs(a, a3**sp.Rational(1, 3)) - gwXJ).subs({w: wv, X: 1.7, Jsym: 0.31, rho: 0.4, kap: 1.3}).evalf(30))) < 1e-20
                 for wv in (2, sp.Rational(1, 2), -1, -sp.Rational(1, 2), sp.Rational(7, 3))))
    for wv, soll in ((2, Jsym**-sp.Rational(1, 2)*X**-sp.Rational(5, 2)/2), (sp.Rational(1, 2), 2*Jsym/X**4), (-1, -X**-1*Jsym**-2), (-sp.Rational(1, 2), -2*Jsym**-3)):
        got = sp.powsimp(sp.powdenest(gwXJ.subs({w: wv, rho: 0, kap: 1}), force=True), force=True)
        pl(f"    w = {wv}, rho=0, kappa=1: g = {got}   [Diff zur Laufformel: {sp.simplify(got - soll)}]")

    pl("\n-- E3 (Mitglied Z: nur zeitlicher Zwang, r = 0, w = 1) --")
    L, X0 = lagr(sp.Integer(1), mit_r=False)
    check("b0-Gleichung: (6/kappa) a (a' - N b0) = 0  (also b0 = a'/N, torsionsfrei)", zero(EL(L, b0) - 6*a*(a.diff(t) - N*b0)/kap))
    check("q-Gleichung: dX0/dt = N", zero(EL(L, q) - (N - X0.diff(t))))
    check("N-Gleichung: q = 3 a b0^2/kappa + a^3 rho + u^+Mu", zero(EL(L, N) - (-3*a*b0**2/kap - a**3*rho + q - a**3*tr(Pc.T*M*P))))
    res = [zero(sub_u(EL(L, Pc[i, k]), 1) - a**sp.Rational(3, 2)*(I*U[i, k].diff(t) - N*(M*U)[i, k] + q.diff(t)/a**3*(C*U)[i, k])) for i in range(n) for k in range(ncol)]
    check("Psi-Gleichung: i u' = N M u - f C u mit f = q'/a^3", all(res))
    Ea = sub_u(EL(L, a), 1).subs(b0, a.diff(t)/N).doit().subs(N, 1).doit().subs(udot_(1, -f)).doit()
    soll = -6*a*a.diff(t, 2)/kap - 3*a.diff(t)**2/kap - 3*a**2*rho - 3*f*JU/a
    check("a-Gleichung (N=1): -(6/kappa) a a'' - (3/kappa) a'^2 - 3 a^2 rho - 3 f J/a = 0", zero(Ea - soll))
    g_a = (rho + (2*a.diff(t, 2)/a + (a.diff(t)/a)**2)/kap)/t
    check("mit J = a^3 t: g = -f = (rho + (2 a''/a + H^2)/kappa)/t", zero(sp.together(soll.subs(f, -g_a).subs(JU, a**3*t))))
    qrec = 3*a*a.diff(t)**2/kap + a**3*rho
    kons = qrec.diff(t) - g_a*(a**3*t).diff(t) - (-g_a*a**3)       # q' = (3aa'^2/k + a^3 rho)' + m', m' = -g J'
    check("Konsistenz: q' = a^3 f mit m' = -g J'", zero(sp.together(kons)))
    Jf = Fn('J'); Av, B, gv = sp.symbols('A B g')
    aJ = (Jf/t)**sp.Rational(1, 3)
    g_J = (rho + (2*aJ.diff(t, 2)/aJ + (aJ.diff(t)/aJ)**2)/kap)/t
    J0s, J1s, J2s = sp.symbols('J J1 J2')
    g_J = g_J.subs(Jf.diff(t, 2), J2s).subs(Jf.diff(t), J1s).subs(Jf, J0s)
    g_J = sp.simplify(sp.powsimp(g_J, force=True))
    pl(f"  g(J, J', J'') = {sp.factor(sp.together(g_J))}")
    loes = sp.solve(sp.Eq(gv, g_J.subs(J2s, Av + gv*B)), gv)
    gZ = (3*kap*rho*J0s**2*t**2 + 2*Av*J0s*t**2 - J1s**2*t**2 - 2*J0s*J1s*t + 3*J0s**2)/(J0s*t**2*(3*kap*J0s*t - 2*B))
    check("g für Z aufgelöst: g = (3 kappa rho J^2 t^2 + 2 A J t^2 - J'^2 t^2 - 2 J J' t + 3 J^2)/(J t^2 (3 kappa J t - 2 B))",
          len(loes) == 1 and sp.simplify(loes[0] - gZ) == 0)
    pl(f"  SymPy-Lösung: g = {sp.factor(loes[0])}")
    pl("  Konvention: K = i[M,C] = i(MC - CM); J' = tr u^+ K u; A = tr u^+ i[M,K] u; B = tr u^+ i[C,K] u; J'' = A + g B (für i u' = (M + g C) u)")

    pl("\n-- E4 (Mitglied R: nur räumlicher Zwang, q = 0, w = 1) --")
    L, X0 = lagr(sp.Integer(1), mit_q=False)
    check("N-Gleichung: 3 b0^2 a/kappa + a^3 rho + a^3 eps = 0 (Zwangsbedingung, q fehlt)", zero(EL(L, N) - (-3*a*b0**2/kap - a**3*rho - a**3*tr(Pc.T*M*P))))
    res = [zero(sub_u(EL(L, Pc[i, k]), 1) - a**sp.Rational(3, 2)*(I*U[i, k].diff(t) - N*(M*U)[i, k] - 3*r*b0/a**3*(C*U)[i, k])) for i in range(n) for k in range(ncol)]
    check("Psi-Gleichung: i u' = N M u - f C u mit f = -3 r b0/a^3; keine Gleichung dX0/dt = N", all(res))
    Ea = sub_u(EL(L, a), 1).subs({r: 2*a*(a.diff(t) - N*b0)/(kap*Z)}).subs(b0, a/Z).doit().subs(N, 1).doit().subs(udot_(1, -f)).doit()
    soll = 6*a**2*Z.diff(t)/(kap*Z**2) - 9*a**2/(kap*Z**2) - 3*a**2*rho - 3*f*JU/a
    check("a-Gleichung (N=1): -3a^2 [rho + (3 - 2 X0')/(kappa X0^2)] - 3 f J/a = 0", zero(Ea - soll))
    gR = (rho + (3 - 2*Z.diff(t))/(kap*Z**2))/Z
    check("mit J = a^3 X0: g = -f = (rho + (3 - 2 X0')/(kappa X0^2))/X0", zero(sp.together(soll.subs(f, -gR).subs(JU, a**3*Z))))
    # Zwangsbedingung F = a^3 rho + 3 a^3/(kappa X0^2) + m = 0 ableiten, m' = -g J'
    F_d = (a**3*rho + 3*a**3/(kap*Z**2)).diff(t) - gR*(a**3*Z).diff(t)
    klam = rho - 6*a.diff(t)/(a*kap*Z) + (9 - 2*Z.diff(t))/(kap*Z**2)
    check("d/dt der Zwangsbedingung = -(X0'/X0) a^3 [rho - 6H/(kappa X0) + (9 - 2 X0')/(kappa X0^2)]", zero(sp.together(F_d + Z.diff(t)/Z*a**3*klam)))
    pl("  Befund R: X0 ist nicht an t gebunden. Zwang a^3 rho + 3 a^3/(kappa X0^2) + m = 0 mit a = b0 X0, X0 = J/a^3, m = tr u^+Mu.")
    pl("  Für rho >= 0 und Sondenenergie m >= 0 ist er unerfüllbar (keine Lösung mit a > 0). Mit m < 0 und rho = 0: a^9 = -kappa m J^2/3 (algebraisch, a beschränkt: |m| <= 2, J <= 1/2),")
    pl("  g = (3 - 2 X0')/(kappa X0^3) = 6 (H - 1/X0)/(kappa X0^2). Zweig X0' = 0: H konstant > 0, J = X0 a^3 unbeschränkt, nur auf endlichem Intervall möglich.")

    pl("\n-- E5 (Mitglied K: Bestand plus -N a^3 lambda_H (tr Psi^+ Q Psi)^2) --")
    for nmQ, Qk in (('C', C), ('1', sp.eye(n))):
        L, X0 = lagr(sp.Integer(1), Qk=Qk)
        Y = tr(Uc.T*Qk*U)/a**3
        res = [zero(sub_u(EL(L, Pc[i, k]), 1) - a**sp.Rational(3, 2)*(I*U[i, k].diff(t) - N*(M*U)[i, k] - 2*lam*N*Y*(Qk*U)[i, k] + (q.diff(t) - 3*r*b0)/a**3*(C*U)[i, k])) for i in range(n) for k in range(ncol)]
        check(f"Q = {nmQ}: i u' = N (M + 2 lambda Y Q) u - f C u mit Y = u^+Qu/a^3", all(res))
        V = -I*(N*M + 2*lam*N*Y*Qk - f*C)*U; Vc = I*(N*Mc + 2*lam*N*Y*Qk - f*C)*Uc
        d = {}
        for i in range(n):
            for k in range(ncol): d[U[i, k].diff(t)] = V[i, k]; d[Uc[i, k].diff(t)] = Vc[i, k]
        Ea = sub_u(EL(L, a), 1).subs({r: 2*a*(a.diff(t) - N*b0)/(kap*Z)}).subs(b0, a/Z).doit().subs(Z.diff(t), N).subs(d).doit()
        soll = -3*N*a**2*(rho + 1/(kap*Z**2)) - 3*N*a**2*lam*Y**2 + 3*a**2*(2*N*lam*Y**2) - 3*f*JU/a
        check(f"Q = {nmQ}: E_a = -3 a^2 [N (rho + 1/(kappa X0^2) - lambda Y^2) + f J/a^3]", zero(sp.together(Ea - soll)))
    Yv = sp.Symbol('Y')
    gK = rho/X + 1/(kap*X**3) - lam*Yv**2/X
    gC = sp.simplify(gK.subs(Yv, X) + 2*lam*X)
    pl(f"  Q = C: Y = tr Psi^+ C Psi = X0 selbst. f-Anteil g = {gK.subs(Yv, X)}; gesamter Koeffizient von C: g + 2 lambda Y = {gC}  (kein J, keine a-Abhängigkeit)")
    Ns = sp.Symbol('Nn', positive=True)     # N^2 = u^+u
    g1K = sp.simplify(gK.subs(Yv, Ns*X/Jsym))
    pl(f"  Q = 1: Y = u^+u/a^3 = Nn X0/J (Nn = N^2 = u^+u). Koeffizient von C: g = {g1K}; der Term 2 lambda Y * 1 ist eine globale Phase. Bei Nn = 2: g = rho/X0 + 1/(kappa X0^3) - 4 lambda_H X0/J^2")
    pl("  Abweichung von der Handrechnung der Vorab-Notiz: dort 'Q = C: proportional +J' und 'Q = 1: Konstante'. Werkzeug: Q = C gibt +lambda X0, Q = 1 gibt -lambda N^4 X0/J^2.")

    pl("\n-- E6 (c1): g_w proportional X0/J (rho = 0)? --")
    e_J = (1 - w)/w; e_X = -(1 - w)/w - 3
    s1 = sp.solve(sp.Eq(e_J, -1), w); s2 = sp.solve(sp.Eq(e_X, 1), w)
    pl(f"  g_w ~ J^({e_J}) X0^({e_X}); Exponent J = -1: Lösungen {s1}; Exponent X0 = +1: Lösungen {s2}")
    check("c1: kein reelles w != 0 gibt g_w = const X0/J", s1 == [] )
    pl(f"Teil E: {sum(ok_all)} PASS, {len(ok_all) - sum(ok_all)} FAIL")
    return ok_all

# ====================================================================================================== Teil N
_erk = os.path.join(os.path.dirname(HERE), 'erkundung_flache_frames_sonden_2026_12_06')
_base = os.path.join(_erk, 'rueckwirkung_a3', 'k_rueckwirkung.py')
_src = open(_base).read().rsplit('if __name__=="__main__":', 1)[0]
__file__ = _base; exec(_src); __file__ = _me; HERE = _H648
lines.clear()
cq = np.rint(4*np.diag(Cp).real).astype(int); assert np.abs(4*np.diag(Cp) - cq).max() < 1e-13
assert np.abs(Cp - np.diag(np.diag(Cp))).max() < 1e-14
cd = cq/4.0; C16 = np.diag(cd).astype(complex)
Sint = np.rint((M0/1j).real*np.sqrt(15)).astype(int); M0x = 1j*Sint/np.sqrt(15); assert np.abs(M0x - M0).max() < 1e-13
KK = 1j*(M0x @ C16 - C16 @ M0x); AA = 1j*(M0x @ KK - KK @ M0x); BB = 1j*(C16 @ KK - KK @ C16)
T0 = T0_; TEND = 32.0
TS = np.unique(np.concatenate([np.geomspace(T0, TEND, 193), [0.6, 1.0, 2.0, 4.0, 16.0, 32.0]]))
WALL = 300.0
MEM = {'w1': 0, 'w2': 1, 'whalf': 2, 'wm1': 3, 'wmhalf': 4, 'Z': 5, 'KQ1': 6}
NAMES = {'w1': 'W(1)', 'w2': 'W(2)', 'whalf': 'W(1/2)', 'wm1': 'W(-1)', 'wmhalf': 'W(-1/2)', 'Z': 'Z', 'KQ1': 'K(Q=1, lambda_H=1)'}
WOF = {'w1': 1.0, 'w2': 2.0, 'whalf': 0.5, 'wm1': -1.0, 'wmhalf': -0.5, 'Z': 1.0, 'KQ1': 1.0}
END = {0: 'bis 32', 1: 'gefallen (J < 1e-8)', 2: 'Singularität (Nenner von g wechselt Vorzeichen)', 3: 'nicht fertig (300 s)', 4: 'nicht fertig (Hochrechnung > 600 s, nach 20 s beendet)', 5: 'Löserabbruch'}

CSRC = r'''
#include <math.h>
#include <string.h>
#include <time.h>
#include <float.h>
#include "coef.h"
#define NY 67
static double SM[16][16], CD[16], KR[16][16], AR[16][16], AI[16][16], BR[16][16], BI[16][16];
void setup(const double *s, const double *cd, const double *kre, const double *are, const double *aim, const double *bre, const double *bim){
  for(int i=0;i<16;i++){CD[i]=cd[i]; for(int j=0;j<16;j++){SM[i][j]=s[16*i+j]/sqrt(15.0); KR[i][j]=kre[16*i+j];
    AR[i][j]=are[16*i+j]; AI[i][j]=aim[16*i+j]; BR[i][j]=bre[16*i+j]; BI[i][j]=bim[16*i+j];}}
}
typedef struct { int mem; double phi0; } Par;
typedef struct { double J, Jd, m, g, p, gp, Dn, Nu; } Obs;
/* y[0..63]: u[16][2] (re,im); y[64]=t; y[65]=psi; y[66]=I */
static double herm(const double *y, double R[16][16], double Im[16][16]){
  double s=0; for(int i=0;i<16;i++) for(int k=0;k<2;k++){ double vr=0,vi=0;
    for(int j=0;j<16;j++){ double ur=y[4*j+2*k], ui=y[4*j+2*k+1];
      if(Im){vr+=R[i][j]*ur-Im[i][j]*ui; vi+=R[i][j]*ui+Im[i][j]*ur;} else {vr+=R[i][j]*ur; vi+=R[i][j]*ui;} }
    s+=y[4*i+2*k]*vr+y[4*i+2*k+1]*vi; } return s;
}
static void rhs(const Par *P, const double *y, double *d, Obs *o){
  double Su[64]; /* (S/sqrt15) u ; M0 u = i S u /sqrt15 */
  for(int i=0;i<16;i++){ double a0=0,a1=0,a2=0,a3=0;
    for(int j=0;j<16;j++){ double s=SM[i][j]; a0+=s*y[4*j]; a1+=s*y[4*j+1]; a2+=s*y[4*j+2]; a3+=s*y[4*j+3]; }
    Su[4*i]=a0; Su[4*i+1]=a1; Su[4*i+2]=a2; Su[4*i+3]=a3; }
  double Jc=0,m=0,Jd=0;
  double Ku[64];
  for(int i=0;i<16;i++){ double a0=0,a1=0,a2=0,a3=0;   /* K = i[M0,C] ist reell */
    for(int j=0;j<16;j++){ double s=KR[i][j]; a0+=s*y[4*j]; a1+=s*y[4*j+1]; a2+=s*y[4*j+2]; a3+=s*y[4*j+3]; }
    Ku[4*i]=a0; Ku[4*i+1]=a1; Ku[4*i+2]=a2; Ku[4*i+3]=a3; }
  for(int i=0;i<16;i++) for(int k=0;k<2;k++){ int x=4*i+2*k;
    Jc+=CD[i]*(y[x]*y[x]+y[x+1]*y[x+1]);
    m+=y[x]*(-Su[x+1])+y[x+1]*Su[x];
    Jd+=y[x]*Ku[x]+y[x+1]*Ku[x+1]; }
  double t=y[64], J=Jc, g=0, p, gp, Dn=1, Nu=0, F=0;
  int mem=P->mem;
  if(mem==0) g=1.0/(t*t*t);
  else if(mem==1) g=0.5/sqrt(Jc>1e-14?Jc:1e-14)/(t*t*sqrt(t));
  else if(mem==2) g=2.0*Jc/(t*t*t*t);
  else if(mem==3){ double Phi=P->phi0+y[65]; J=1.0/Phi; F=1.0/t; g=-F*Phi*Phi; }
  else if(mem==4){ double Phi=P->phi0+y[65]; J=sqrt(0.5/Phi); F=2.0; g=-F/(J*J*J); }
  else if(mem==6) g=1.0/(t*t*t)-4.0*t/(Jc*Jc);
  if(mem==5){
    double A=herm(y,AR,AI), B=herm(y,BR,BI);
    Nu=2*A*Jc*t*t-Jd*Jd*t*t-2*Jc*Jd*t+3*Jc*Jc;
    Dn=Jc*t*t*(3*Jc*t-2*B);
    double nn=fabs(Dn)+fabs(Nu); p=fabs(Dn)/nn; gp=(Dn>=0?Nu:-Nu)/nn; g=Nu/Dn;
    Dn=3*Jc*t-2*B; if(Jc<0) Dn=Dn;
  } else { p=1.0/(1.0+fabs(g)); gp=g*p; }
  if(d){
    for(int i=0;i<16;i++) for(int k=0;k<2;k++){ int x=4*i+2*k;
      /* -i (p M0 u + gp C u) ; M0 u = (-Su_im, Su_re) */
      double hr=-p*Su[x+1]+gp*CD[i]*y[x], hi=p*Su[x]+gp*CD[i]*y[x+1];
      d[x]=hi; d[x+1]=-hr; }
    d[64]=p;
    if(mem==3){ d[65]=-Jd*fabs(gp)/F; d[66]=-m*p; }
    else if(mem==4){ d[65]=-Jd*fabs(gp)/F; d[66]=0; }
    else { d[65]=0; d[66]=0; }
  }
  if(o){ o->J=J; o->Jd=Jd; o->m=m; o->g=g; o->p=p; o->gp=gp; o->Dn=Dn; o->Nu=Nu; }
}
/* Jc = u^+Cu getrennt */
static double Jcu(const double *y){ double J=0; for(int i=0;i<16;i++) for(int x=4*i;x<4*i+4;x++) J+=CD[i]*y[x]*y[x]; return J; }
static void rkstep(const Par *P, const double *y, const double *f, double h, double *yn, double K[13][NY]){
  double z[NY];
  memcpy(K[0],f,sizeof(double)*NY);
  for(int s=1;s<12;s++){
    for(int i=0;i<NY;i++) z[i]=0;
    for(int r=0;r<s;r++){ double a=RKA[s][r]; if(a!=0) for(int i=0;i<NY;i++) z[i]+=a*K[r][i]; }
    for(int i=0;i<NY;i++) z[i]=y[i]+h*z[i];
    rhs(P,z,K[s],0);
  }
  for(int i=0;i<NY;i++) z[i]=0;
  for(int r=0;r<12;r++){ double b=RKB[r]; if(b!=0) for(int i=0;i<NY;i++) z[i]+=b*K[r][i]; }
  for(int i=0;i<NY;i++) yn[i]=y[i]+h*z[i];
}
static double errnorm(double K[13][NY], double h, const double *y, const double *yn, double rtol, double atol){
  double e5[NY], e3[NY];
  for(int i=0;i<NY;i++){ e5[i]=0; e3[i]=0; }
  for(int r=0;r<13;r++){ double a=RKE5[r], b=RKE3[r]; if(a!=0) for(int i=0;i<NY;i++) e5[i]+=a*K[r][i]; if(b!=0) for(int i=0;i<NY;i++) e3[i]+=b*K[r][i]; }
  double s5=0,s3=0; int nc=0;
  for(int i=0;i<64;i+=2){ double sc=atol+rtol*fmax(hypot(y[i],y[i+1]),hypot(yn[i],yn[i+1]));
    s5+=(e5[i]*e5[i]+e5[i+1]*e5[i+1])/(sc*sc); s3+=(e3[i]*e3[i]+e3[i+1]*e3[i+1])/(sc*sc); nc++; }
  for(int i=64;i<NY;i++){ double sc=atol+rtol*fmax(fabs(y[i]),fabs(yn[i])); s5+=(e5[i]/sc)*(e5[i]/sc); s3+=(e3[i]/sc)*(e3[i]/sc); nc++; }
  if(s5==0 && s3==0) return 0;
  double den=s5+0.01*s3; return fabs(h)*s5/sqrt(den*nc);
}
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }

/* res: 0 ende,1 tfin,2 schritte,3 sec,4 J0,5 m0,6 normdrift,7 max|u+Cu-J|,8 max rel |u+Cu-J|/J,9 minJ,10 Punkte,
   11 max|R|/max(|Phi|,|Phi0|),12 Verl. (I) Hauptmass,13 max|R| abs,14 Zahl |R|>1e-6 abs,15 max |dPhi|/Schranke,16 Verl. (II),
   17 min a^3/(2t)^(1/k),18 Verl. (III),19 max rel |R|/max(|dPhi|,|rhs|),20 Zahl dieser >1e-6 */
void run(int mem, const double *u0, double tend, double rtol, double wall, int predict, int nts, const double *ts, double *Jg, double *mg, double *res){
  Par P; P.mem=mem; P.phi0=0;
  double y[NY], f[NY], yn[NY], fn[NY], ysub[NY], K[13][NY];
  memset(y,0,sizeof(y)); memcpy(y,u0,64*sizeof(double)); y[64]=0.5;
  double J0=Jcu(y); double k = mem==3?1.0:(mem==4?0.5:0.0);
  if(k>0) P.phi0=k*pow(J0,-1.0/k);
  Obs o,on,os; rhs(&P,y,f,&o);
  double m0=o.m, N0=0; for(int i=0;i<64;i++) N0+=y[i]*y[i];
  memset(res,0,21*sizeof(double)); res[9]=J0; res[17]=1e300;
  for(int i=0;i<nts;i++){ Jg[i]=NAN; mg[i]=NAN; }
  Jg[0]=o.J; mg[0]=o.m; int it=1;
  double h=1e-4, t0w=now(), atol=rtol*1e-3, sig=0, Dsign = o.Dn>=0?1:-1;
  long long steps=0; int code=-1;
  while(code<0){
    if(h>0.25) h=0.25;
    rkstep(&P,y,f,h,yn,K);
    rhs(&P,yn,fn,&on);
    memcpy(K[12],fn,sizeof(fn));
    double en=errnorm(K,h,y,yn,rtol,atol);
    if(!(en<1.0) || !isfinite(yn[64])){
      double fac = isfinite(en)? fmax(0.2,0.9*pow(en,-0.125)) : 0.2; h*=fac;
      if(h<1e-13){ code=5; break; }
      if((steps&255)==0 && now()-t0w>wall){ code=3; break; }
      continue;
    }
    steps++;
    double hn = h*(en==0?10.0:fmin(10.0,0.9*pow(en,-0.125)));
    /* Ereignisse */
    double hev=-1; int evcode=-1;
    if(mem==0||mem==1||mem==2||mem==5||mem==6){
      if(mem==5 && (on.Dn>=0?1:-1)!=Dsign){
        double lo=0,hi=h; for(int i=0;i<50;i++){ double md=0.5*(lo+hi); rkstep(&P,y,f,md,ysub,K); rhs(&P,ysub,0,&os); if((os.Dn>=0?1:-1)!=Dsign) hi=md; else lo=md; }
        hev=hi; evcode=2; }
      double Jlow=fmin(o.J,on.J) - fmax(fabs(o.Jd),fabs(on.Jd))*(yn[64]-y[64]);
      double hz=-1;
      if(on.J<1e-8) hz=h;
      else if(Jlow<1e-8 && o.Jd<0 && on.Jd>0){
        double lo=0,hi=h; for(int i=0;i<40;i++){ double md=0.5*(lo+hi); rkstep(&P,y,f,md,ysub,K); rhs(&P,ysub,0,&os); if(os.Jd<0) lo=md; else hi=md; if(os.J<1e-8) break; }
        rkstep(&P,y,f,hi,ysub,K); rhs(&P,ysub,0,&os); if(os.J<1e-8) hz=hi;
      }
      if(hz>0){
        double lo=0,hi=hz; for(int i=0;i<50;i++){ double md=0.5*(lo+hi); rkstep(&P,y,f,md,ysub,K); rhs(&P,ysub,0,&os); if(os.J<1e-8) hi=md; else lo=md; }
        if(evcode<0 || hi<hev){ hev=hi; evcode=1; }
      }
    }
    if(evcode>=0){ rkstep(&P,y,f,hev,yn,K); rhs(&P,yn,fn,&on); code=evcode; h=hev; }
    /* Stützstellen (und Ende bei tend) */
    while(it<nts && ts[it]<=tend+1e-12 && yn[64]>=ts[it]-1e-13){
      double lo=0,hi=h, tlo=y[64]-ts[it], thi=yn[64]-ts[it], x=h;
      for(int i=0;i<60;i++){
        x = lo - tlo*(hi-lo)/(thi-tlo);
        if(!(x>lo && x<hi)) x=0.5*(lo+hi);
        rkstep(&P,y,f,x,ysub,K); double e=ysub[64]-ts[it];
        if(fabs(e)<1e-12*ts[it]) break;
        if(e<0){lo=x;tlo=e; thi*=0.5;} else {hi=x;thi=e; tlo*=0.5;}
      }
      rhs(&P,ysub,0,&os); Jg[it]=os.J; mg[it]=os.m; it++;
      if(ts[it-1]>=tend-1e-12){ memcpy(yn,ysub,sizeof(yn)); rhs(&P,yn,fn,&on); code=0; }
      if(code==0) break;
    }
    /* Kontrollen am Schrittende */
    double nn=0; for(int i=0;i<64;i++) nn+=yn[i]*yn[i];
    if(fabs(nn-N0)>res[6]) res[6]=fabs(nn-N0);
    if(on.J<res[9]) res[9]=on.J;
    if(k>0){
      double Jc=Jcu(yn); double dj=fabs(Jc-on.J);
      if(dj>res[7]) res[7]=dj; if(dj/on.J>res[8]) res[8]=dj/on.J;
      double t=yn[64], F = mem==3?1.0/t:2.0, F0 = mem==3?2.0:2.0;
      double Phi=P.phi0+yn[65], dPhi=yn[65], rh = -(on.m/F - m0/F0 + yn[66]);
      double R=fabs(dPhi-rh);
      res[10]+=1;
      double sc=fmax(fabs(Phi),fabs(P.phi0));
      if(R/sc>res[11]) res[11]=R/sc; if(R>1e-6*sc) res[12]+=1;
      if(R>res[13]) res[13]=R; if(R>1e-6) res[14]+=1;
      double bnd=2*2.0*fmax(1.0/F,1.0/F0);
      double q=fabs(dPhi)/bnd; if(q>res[15]) res[15]=q; if(q>1+1e-6) res[16]+=1;
      double a3=pow(t,1.0/k)*Phi/k, q3=a3/pow(2*t,1.0/k); if(q3<res[17]) res[17]=q3; if(q3<1-1e-6) res[18]+=1;
      double s2=fmax(fabs(dPhi),fabs(rh)); double r2= s2>0? R/s2 : 0; if(r2>res[19]) res[19]=r2; if(r2>1e-6) res[20]+=1;
    }
    memcpy(y,yn,sizeof(y)); memcpy(f,fn,sizeof(f)); o=on; sig+=h; h=hn;
    if(code>=0) break;
    if((steps&255)==0){
      double el=now()-t0w;
      if(el>wall) code=3;
      else if(predict && el>20.0 && k>0){
        double t=y[64]; double need = mem==3 ? fabs(o.g)*t*log(tend/t) : fabs(o.g)*(tend-t);
        if(el*need/sig>600.0) code=4;
      }
    }
  }
  res[0]=code; res[1]=y[64]; res[2]=(double)steps; res[3]=now()-t0w; res[4]=J0; res[5]=m0;
}
'''

_LIB = None
def build():
    from scipy.integrate._ivp import dop853_coefficients as dc
    d = os.path.join(os.environ.get('TMPDIR', tempfile.gettempdir()), 'k923_c'); os.makedirs(d, exist_ok=True)
    arr = lambda nm, v: f"static const double {nm}[{len(v)}]={{" + ",".join(float(x).hex() for x in v) + "};\n"
    hdr = "static const double RKA[12][12]={" + ",".join("{" + ",".join(float(x).hex() for x in dc.A[i, :12]) + "}" for i in range(12)) + "};\n"
    hdr += arr('RKB', dc.B) + arr('RKE3', dc.E3) + arr('RKE5', dc.E5)
    open(os.path.join(d, 'coef.h'), 'w').write(hdr); open(os.path.join(d, 'k923.c'), 'w').write(CSRC)
    subprocess.run(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-o', os.path.join(d, 'k923.so'), os.path.join(d, 'k923.c'), '-lm'], check=True)
    return os.path.join(d, 'k923.so')

def load(so):
    global _LIB
    _LIB = ctypes.CDLL(so)
    dp = lambda x: np.ascontiguousarray(x, float)
    arrs = [dp(Sint), dp(cd), dp(KK.real), dp(AA.real), dp(AA.imag), dp(BB.real), dp(BB.imag)]
    assert np.abs(KK.imag).max() < 1e-14
    _LIB.setup(*[a.ctypes.data_as(ctypes.c_void_p) for a in arrs])

def cyrun(job):
    """job = (mem, u0, rtol, tend, wall, predict)"""
    mem, u0, rtol, tend, wall, predict = job
    u = np.ascontiguousarray(np.stack([u0.real, u0.imag], axis=-1).reshape(64), float)
    ts = np.ascontiguousarray(TS, float); Jg = np.empty(len(TS)); mg = np.empty(len(TS)); res = np.zeros(21)
    P = lambda a: a.ctypes.data_as(ctypes.c_void_p)
    _LIB.run(ctypes.c_int(MEM[mem]), P(u), ctypes.c_double(tend), ctypes.c_double(rtol), ctypes.c_double(wall), ctypes.c_int(predict),
             ctypes.c_int(len(ts)), P(ts), P(Jg), P(mg), P(res))
    keys = ('end', 'tfin', 'steps', 'sec', 'J0', 'm0', 'nrm', 'dJ', 'dJrel', 'minJ', 'npts', 'I_rel', 'I_viol', 'I_abs', 'I_absviol',
            'II_max', 'II_viol', 'III_min', 'III_viol', 'I_rel2', 'I_rel2viol')
    r = dict(zip(keys, res.tolist())); r['end'] = int(r['end']); r['mem'] = mem; r['Jg'] = Jg; r['mg'] = mg
    return r

def pooled(jobs, name):
    t = time.time()
    with Pool(4) as pool: R = pool.map(cyrun, jobs, chunksize=1)
    print(f"   [{name}: {len(jobs)} Läufe, {time.time()-t:.0f} s]", flush=True)
    return R

def JC_(u): return float(np.real(np.vdot(u, cd[:, None]*u)))
def mC_(u): return float(np.real(np.vdot(u, M0x @ u)))
def at(r, t):
    i = int(np.argmin(np.abs(TS - t))); assert abs(TS[i] - t) < 1e-12; return float(r['Jg'][i]), float(r['mg'][i])
def lna(r, idx=slice(None)):
    w = WOF[r['mem']]; J = r['Jg'][idx]
    return (np.log(np.where(J > 0, J, np.nan)/TS[idx]))/(3*w) - (np.log(r['J0']/T0))/(3*w)
def pct(v):
    v = np.asarray(v, float); v = v[np.isfinite(v)]
    return "-" if v.size == 0 else "/".join(f"{x:.4g}" for x in np.percentile(v, [10, 50, 90]))
def bericht(R, name):
    N = len(R)
    pl(f"\n{NAMES[name]}: {N} Läufe")
    for e, txt in END.items():
        s = [r for r in R if r['end'] == e]
        if s: pl(f"   {txt}: {len(s)} von {N}; t_Ende 10/50/90 % {pct([r['tfin'] for r in s])}, min {min(r['tfin'] for r in s):.6g}, max {max(r['tfin'] for r in s):.6g}")
    fert = [r for r in R if r['end'] == 0]
    if fert:
        a_ = [float(np.exp(lna(r)[-1])) for r in fert]
        ex = []
        for r in fert:
            m_ = TS >= 4; ex.append(np.polyfit(np.log(TS[m_]), lna(r, m_), 1)[0])
        pl(f"   a(32)/a(t0) 10/50/90 % {pct(a_)}, min {min(a_):.4g}, max {max(a_):.4g}; d ln a/d ln t auf [4, 32] (Fit) 10/50/90 % {pct(ex)}")
    for tp in (1, 4, 16, 32):
        i = int(np.argmin(np.abs(TS - tp)))
        v = [float(np.exp(lna(r, i))) for r in R if np.isfinite(r['Jg'][i]) and r['Jg'][i] > 0]
        if v: pl(f"   t = {tp}: {len(v)} Läufe dort; a(t)/a(t0) 10/50/90 % {pct(v)}; J(t)/J(t0) {pct([r['Jg'][i]/r['J0'] for r in R if np.isfinite(r['Jg'][i]) and r['Jg'][i] > 0])}")
    pl(f"   Schritte Median {np.median([r['steps'] for r in R]):.3g}, max {max(r['steps'] for r in R):.3g}; Laufzeit Median {np.median([r['sec'] for r in R]):.3g} s, max {max(r['sec'] for r in R):.3g} s; Normdrift max {max(r['nrm'] for r in R):.2e}; kleinstes J {min(r['minJ'] for r in R):.3e}")

def schranken(R, name):
    n = int(sum(r['npts'] for r in R))
    pl(f"   {NAMES[name]}: {n} geprüfte Punkte (jeder akzeptierte Schritt aller {len(R)} Läufe)")
    pl(f"     (I)   Verletzungen |R| > 1e-6 max(|Phi(t)|,|Phi(t0)|): {int(sum(r['I_viol'] for r in R))}; max |R|/max(|Phi|,|Phi0|) {max(r['I_rel'] for r in R):.2e}; max |R| absolut {max(r['I_abs'] for r in R):.2e}")
    pl(f"           strengere Maße (nur ausgewiesen): |R| > 1e-6 absolut an {int(sum(r['I_absviol'] for r in R))} Punkten; |R| > 1e-6 max(|linke|,|rechte Seite|) an {int(sum(r['I_rel2viol'] for r in R))} Punkten (max {max(r['I_rel2'] for r in R):.2e})")
    pl(f"     (II)  Verletzungen |Phi - Phi0| > 4 max(1/F, 1/F0): {int(sum(r['II_viol'] for r in R))}; größtes Verhältnis zur Schranke {max(r['II_max'] for r in R):.4g}")
    pl(f"     (III) Verletzungen a^3 < (2t)^(1/k): {int(sum(r['III_viol'] for r in R))}; kleinstes a^3/(2t)^(1/k) {min(r['III_min'] for r in R):.6g}")
    pl(f"     |u^+Cu - J| max {max(r['dJ'] for r in R):.2e}, relativ zu J max {max(r['dJrel'] for r in R):.2e}")

def py_ref(mem, u0, tend):
    """Unabhängige Kontrolle: scipy DOP853 in Python, direkt in t (ohne sigma, J = u^+Cu)."""
    from scipy.integrate import DOP853
    def g_of(t, u):
        J = np.vdot(u, cd[:, None]*u).real
        if mem == 'w1': return t**-3
        if mem == 'w2': return 0.5*J**-0.5*t**-2.5
        if mem == 'whalf': return 2*J/t**4
        if mem == 'wm1': return -J**-2/t
        if mem == 'wmhalf': return -2*J**-3
        Jd = np.vdot(u, KK @ u).real; A = np.vdot(u, AA @ u).real; B = np.vdot(u, BB @ u).real
        return (2*A*J*t*t - Jd**2*t*t - 2*J*Jd*t + 3*J*J)/(J*t*t*(3*J*t - 2*B))
    def f(t, y):
        u = y.reshape(16, 2)
        return (-1j*(M0x @ u + g_of(t, u)*(cd[:, None]*u))).ravel()
    s = DOP853(f, T0, u0.ravel().astype(complex), tend, rtol=1e-12, atol=1e-15); n = 0
    while s.status == 'running' and n < 100000: s.step(); n += 1
    u = s.y.reshape(16, 2)
    return s.status, s.t, JC_(u), mC_(u)

def teil_N():
    pl("\n################ Teil N (Läufe, Saat 648) ################")
    with open('/proc/meminfo') as fh:
        mi = {l.split(':')[0]: int(l.split()[1]) for l in fh}
    so = build(); load(so)
    pl(f"Freier Arbeitsspeicher vor dem Lauf: verfügbar {mi['MemAvailable']/1e6:.2f} GB; 4 Prozesse, OMP_NUM_THREADS = {os.environ.get('OMP_NUM_THREADS')}")
    pl("Integrator: DOP853 in C (Koeffizienten aus scipy), rtol 1e-9, atol 1e-12, Schritt in sigma <= 0,25; dsigma = (1+|g|) dt; bei w < 0 wird psi = Phi - Phi0 mitintegriert (gleichwertig zu ln J).")
    # Kontrolle der Vorzeichenkonvention K, A, B an finiten Differenzen
    from scipy.integrate import solve_ivp
    rng = np.random.default_rng(6480)
    v = rng.normal(size=(16, 2)) + 1j*rng.normal(size=(16, 2)); v, _ = np.linalg.qr(v)
    gt = 0.7
    fl = lambda t, y: (-1j*((M0x + gt*C16) @ y.reshape(16, 2))).ravel()
    e = 1e-3
    def adv(h): return solve_ivp(fl, (0, h), v.ravel().astype(complex), rtol=1e-13, atol=1e-15, method='DOP853').y[:, -1].reshape(16, 2)
    vp, vm = adv(e), adv(-e)
    Jd_fd = (JC_(vp) - JC_(vm))/(2*e); J2_fd = (JC_(vp) - 2*JC_(v) + JC_(vm))/e**2; md_fd = (mC_(vp) - mC_(vm))/(2*e)
    Jd_ = np.vdot(v, KK @ v).real; J2_ = np.vdot(v, AA @ v).real + gt*np.vdot(v, BB @ v).real
    pl(f"Kontrolle Konvention (g = 0,7, Zufalls-u, finite Differenzen h = {e}): J' = {Jd_:.10f} vs {Jd_fd:.10f}; J'' = A + gB = {J2_:.10f} vs {J2_fd:.10f}; m' = -g J' = {-gt*Jd_:.10f} vs {md_fd:.10f}")
    pl(f"   -> {PF(abs(Jd_-Jd_fd) < 1e-6 and abs(J2_-J2_fd) < 1e-5 and abs(md_fd + gt*Jd_) < 1e-6)} (K = i[M,C], A = u^+ i[M,K] u, B = u^+ i[C,K] u)")
    pl("Vorzeichen: sigma_g = -1 (g = -F J^(-p) für w < 0); Identität (I): Phi(t) - Phi(t0) = s (m/F - m0/F0 + int m F'/F^2 ds) mit s = -1.")

    S = hitsC(648, Cp); J0s = [JC_(u) for u in S]; N = len(S)
    pl(f"Saat 648, hitsC (Klasse B, e8, H > 0 und ä > 0 bei t0 in der Ablesung a^3 = J/t), {len(plus)*len(minus)*400} Ziehungen: {N} Treffer; J0 min {min(J0s):.3e}, Median {np.median(J0s):.3e}, max {max(J0s):.3e}")

    R = {}
    for k in ('w1', 'w2', 'whalf', 'Z'):
        R[k] = pooled([(k, u, 1e-9, TEND, WALL, 0) for u in S], k)
    pl("\n== N0: linearer Lauf W(1) ==")
    for tp in (0.6, 1.0, 2.0):
        i = int(np.argmin(np.abs(TS - tp)))
        v = [(r['Jg'][i]/r['J0'])/(tp/T0)**4 for r in R['w1'] if np.isfinite(r['Jg'][i])]
        pl(f"  t = {tp}: (J(t)/J(t0)) / (t/t0)^4, 10/50/90 % {pct(v)} ({len(v)} von {N} Läufen noch vor der Nullstelle); J(t)/J(t0) {pct([r['Jg'][i]/r['J0'] for r in R['w1'] if np.isfinite(r['Jg'][i])])}; (t/t0)^4 = {(tp/T0)**4:.4g}")
    fall = [r for r in R['w1'] if r['end'] == 1]
    pl(f"  J < 1e-8 bis t = 32: {len(fall)} von {N}; Median der Zeit {np.median([r['tfin'] for r in fall]) if fall else float('nan'):.6g}")
    pl("\n== N1 (c3): W(1), W(2), W(1/2), Z bis t = 32 ==")
    for k in ('w1', 'w2', 'whalf', 'Z'):
        bericht(R[k], k)
        nf = sum(r['end'] == 1 for r in R[k])
        pl(f"   J < 1e-8: {nf} von {N} = {100*nf/N:.1f} %")

    pl("\n== N2 (c2): W(-1/2), W(-1) bis t = 32 ==")
    for k in ('wm1', 'wmhalf'):
        R[k] = pooled([(k, u, 1e-9, TEND, WALL, 1) for u in S], k)
        bericht(R[k], k); schranken(R[k], k)
        if k == 'wmhalf':
            d = [abs((r['mg'][i] + r['Jg'][i]**-2) - (r['m0'] + r['J0']**-2)) for r in R[k] for i in range(len(TS)) if np.isfinite(r['Jg'][i])]
            drel = [abs((r['mg'][i] + r['Jg'][i]**-2) - (r['m0'] + r['J0']**-2))/(r['J0']**-2) for r in R[k] for i in range(len(TS)) if np.isfinite(r['Jg'][i])]
            pl(f"     Erhaltungsgröße E = J^(-2) + m (F konstant): max |E(t) - E(t0)| an {len(d)} Stützstellen {max(d):.2e}, relativ zu J0^(-2) {max(drel):.2e}")

    pl("\n-- Volle 300 s ohne Hochrechnung (Kontrolle des vorzeitigen Abbruchs; je 4 vorzeitig beendete Starts, größtes J0) --")
    full = {}
    for k in ('wm1', 'wmhalf'):
        idx = sorted([i for i, r in enumerate(R[k]) if r['end'] in (3, 4)], key=lambda i: -J0s[i])[:4]
        if not idx: pl(f"  {NAMES[k]}: kein Lauf vorzeitig beendet"); continue
        rf = pooled([(k, S[i], 1e-9, TEND, WALL, 0) for i in idx], 'voll ' + k)
        for i, r in zip(idx, rf):
            pl(f"  {NAMES[k]} Start {i} (J0 = {J0s[i]:.3e}): nach 20-s-Abbruch t = {R[k][i]['tfin']:.6g}; mit 300 s: {END[r['end']]}, t = {r['tfin']:.6g}, Punkte {int(r['npts'])}, Verletzungen I/II/III {int(r['I_viol'])}/{int(r['II_viol'])}/{int(r['III_viol'])}")
            full[(k, i)] = r

    pl("\n== Zusatzkontrolle (ausgewiesen, nicht Teil des Kriteriums): 20 zufällige Starts mit orthonormalen Spalten und J0 > 0,1 (Saat 6481) ==")
    rng = np.random.default_rng(6481); G = []
    while len(G) < 20:
        v = rng.normal(size=(16, 2)) + 1j*rng.normal(size=(16, 2))
        v = v*(1.0 + 3.0*(cd[:, None] > 0))
        v, _ = np.linalg.qr(v)
        if JC_(v) > 0.1: G.append(v)
    pl(f"  (Gauß-Matrix, Zeilen mit c = +1/4 um Faktor 4 verstärkt, dann QR) J0 min {min(map(JC_, G)):.3f}, max {max(map(JC_, G)):.3f}")
    RG = {}
    for k in ('w1', 'w2', 'whalf', 'Z', 'wm1', 'wmhalf', 'KQ1'):
        RG[k] = pooled([(k, u, 1e-9, TEND, WALL, 1 if k.startswith('wm') else 0) for u in G], 'G ' + k)
        bericht(RG[k], k)
        if k.startswith('wm'): schranken(RG[k], k)
    pl("  K(Q=1) (nur Kontrolle zu E5, lambda_H = 1): g = 1/t^3 - 4 t/J^2; J bleibt laut Gleichung von null weg, a^3 = J/t <= 1/(2t).")

    pl("\n== Kontrollen ==")
    pl("rtol 1e-11 gegen 1e-9, 10 Läufe je Mitglied (W(1), W(2), W(1/2), Z: erste 10 Starts; W(-1), W(-1/2): die 10 fertigen mit größtem J0 aus S, sonst größtes J0):")
    R11 = {}
    for k in ('w1', 'w2', 'whalf', 'Z', 'wm1', 'wmhalf'):
        if k.startswith('wm'):
            idx = sorted(range(N), key=lambda i: (R[k][i]['end'] != 0, -J0s[i]))[:10]
        else: idx = list(range(10))
        rs = pooled([(k, S[i], 1e-11, TEND, WALL, 1 if k.startswith('wm') else 0) for i in idx], 'rtol11 ' + k); R11[k] = rs
        same = sum(a['end'] == R[k][i]['end'] for a, i in zip(rs, idx))
        dJ = 0.0; dt = 0.0; npt = 0
        for a_, i in zip(rs, idx):
            b = R[k][i]; m_ = np.isfinite(a_['Jg']) & np.isfinite(b['Jg'])
            if m_.any(): dJ = max(dJ, float(np.max(np.abs(a_['Jg'][m_] - b['Jg'][m_])/np.abs(b['Jg'][m_])))); npt += int(m_.sum())
            if a_['end'] in (1, 2): dt = max(dt, abs(a_['tfin'] - b['tfin']))
        fertig = sum(R[k][i]['end'] == 0 for i in idx)
        pl(f"  {NAMES[k]}: gleiches Ende {same} von 10 (davon 1e-9 bis t = 32 fertig: {fertig}); max rel. Abw. J an {npt} gemeinsamen Stützstellen {dJ:.2e}; max |Delta t_Ende| bei Ereignissen {dt:.2e}")
        if k.startswith('wm'):
            pl(f"     1e-11: Verletzungen I/II/III {int(sum(r['I_viol'] for r in rs))}/{int(sum(r['II_viol'] for r in rs))}/{int(sum(r['III_viol'] for r in rs))}, |R| > 1e-6 absolut {int(sum(r['I_absviol'] for r in rs))}")
    pl("C-Integrator gegen scipy DOP853 in Python (direkt in t, rtol 1e-12), Starts S0, S1, S2 bei t = 0,6 (w<0: Zusatzstart G0 bei t = 0,6):")
    for k in ('w1', 'w2', 'whalf', 'Z', 'wm1', 'wmhalf'):
        lst = [(f"G{0}", G[0], RG[k][0])] if k.startswith('wm') else [(f"S{i}", S[i], R[k][i]) for i in range(3)]
        for nm, u, r in lst:
            Jc, mc = at(r, 0.6)
            if not np.isfinite(Jc): pl(f"  {NAMES[k]} {nm}: C-Lauf endet vor t = 0,6 (t = {r['tfin']:.4g}, {END[r['end']]})"); continue
            st, tt, Jp, mp = py_ref(k, u, 0.6)
            pl(f"  {NAMES[k]} {nm}: Python {st} t = {tt:.3f}: J = {Jp:.10e} (rel. Abw. {abs(Jp-Jc)/abs(Jp):.1e}), m = {mp:.10e} (abs. Abw. {abs(mp-mc):.1e})")

    # ---- Gegenprobe-Werte ----
    pl("\n== Gegenprobe-Starts ==")
    gg = []
    A_, B_ = plus[0], minus[0]
    for j, (A, B, th, ph) in enumerate([(plus[0], minus[0], 1.2, 0.7), (plus[2], minus[3], 1.3, 2.1), (plus[4], minus[5], 1.1, 4.0)]):
        u = np.zeros((16, 2), complex); u[A, 0] = 1; u[B, 1] = np.cos(th); u[e8, 1] = np.exp(1j*ph)*np.sin(th); gg.append(u)
    starts = [(f"S{i}", S[i]) for i in range(3)] + [(f"G{i}", gg[i]) for i in range(3)]
    par = {}
    for nm, u in starts:
        ent = [[a_, b_, float(u[a_, b_].real), float(u[a_, b_].imag)] for a_ in range(16) for b_ in range(2) if abs(u[a_, b_]) > 0]
        par[nm] = ent
        pl(f"{nm}: u0 " + "; ".join(f"[{a_+1},{b_+1}] = ({x:.17g}, {y:.17g})" for a_, b_, x, y in ent) + f"; J0 = {JC_(u):.6g}")
    mems = ('w1', 'w2', 'whalf', 'Z', 'wm1', 'wmhalf')
    jobs = [(k, u, 1e-12, 1.0, WALL, 1 if k.startswith('wm') else 0) for nm, u in starts for k in mems]
    RW = pooled(jobs, 'Gegenprobe'); it = iter(RW)
    for nm, u in starts:
        for k in mems:
            r = next(it)
            for tp, lab in ((0.6, '06'), (1.0, '1')):
                J, m = at(r, tp)
                if np.isfinite(J):
                    pl(f"{nm}_{k}_J{lab} = {J:.12e}"); pl(f"{nm}_{k}_m{lab} = {m:.12e}")
            if r['end'] != 0: pl(f"# {nm}_{k}: {END[r['end']]} bei t = {r['tfin']:.8g}")

    # ---- Daten ----
    def strip(r): return {kk: (None if kk in ('Jg', 'mg') else v) for kk, v in r.items() if kk not in ('Jg', 'mg')}
    D = dict(TS=TS.tolist(), starts=[[[int(a_), int(b_), float(u[a_, b_].real), float(u[a_, b_].imag)] for a_ in range(16) for b_ in range(2) if abs(u[a_, b_]) > 0] for u in S],
             gegen=par, Sint=Sint.tolist(), C4=cq.tolist(),
             runs={k: [strip(r) for r in R[k]] for k in R}, zusatz={k: [strip(r) for r in RG[k]] for k in RG}, rtol11={k: [strip(r) for r in R11[k]] for k in R11})
    bild = {}
    for tag, src in (('S', R), ('G', RG)):
        for k in src:
            Jm = np.array([np.where(r['Jg'] > 0, r['Jg'], np.nan) for r in src[k]])
            Am = np.array([np.exp(lna(r)) for r in src[k]])
            cnt = np.isfinite(Jm).sum(axis=0)
            def q(M, p): return [float(np.nanpercentile(M[:, i], p)) if cnt[i] >= 0.5*len(src[k]) else None for i in range(len(TS))]
            bild[f"{tag}_{k}"] = dict(J10=q(Jm, 10), J50=q(Jm, 50), J90=q(Jm, 90), a50=q(Am, 50), n=cnt.tolist(), N=len(src[k]))
    D['bild'] = bild
    json.dump(D, open(os.path.join(_H648, 'k923_daten.json'), 'w'))

def nachtrag():
    """Nachträglich (nach dem Hauptlauf): Die Kontrolle "Volle 300 s" wählte Läufe mit Ende 3 oder 4 nach größtem J0; bei W(-1) traf das
    nur Läufe, die schon im Hauptlauf die vollen 300 s hatten (Ende 3). Hier dieselbe Kontrolle für 4 wirklich vorzeitig beendete
    W(-1)-Läufe (Ende 4). Liest k923_daten.json, hängt an k923_out.txt an."""
    LOG.extend(open(os.path.join(_H648, 'k923_out.txt')).read().rstrip("\n").split("\n"))
    D = json.load(open(os.path.join(_H648, 'k923_daten.json'))); load(build()); S = hitsC(648, Cp)
    pl("\n== Nachtrag (nachträglich, ohne Kriterium) ==")
    pl("Zum Abschnitt 'Volle 300 s': Die Angabe 'nach 20-s-Abbruch' trifft nur auf die W(-1/2)-Starts 30, 20, 24 zu; die vier W(-1)-Starts und")
    pl("W(-1/2)-Start 32 hatten schon im Hauptlauf Ende 'nicht fertig (300 s)'. Im Abschnitt 'C-Integrator gegen scipy' ist 'G0' der erste dichte")
    pl("Zusatzstart (Saat 6481), nicht der dünn besetzte Gegenprobe-Start G0.")
    for k in ('wm1',):
        idx = sorted([i for i, r in enumerate(D['runs'][k]) if r['end'] == 4], key=lambda i: -D['runs'][k][i]['J0'])[:4]
        rf = pooled([(k, S[i], 1e-9, TEND, WALL, 0) for i in idx], 'nachtrag ' + k)
        for i, r in zip(idx, rf):
            a = D['runs'][k][i]
            pl(f"  {NAMES[k]} Start {i} (J0 = {a['J0']:.3e}): Hauptlauf nach {a['sec']:.0f} s beendet bei t = {a['tfin']:.6g}; mit 300 s: {END[r['end']]}, t = {r['tfin']:.6g}, Punkte {int(r['npts'])}, Verletzungen I/II/III {int(r['I_viol'])}/{int(r['II_viol'])}/{int(r['III_viol'])}")

if __name__ == "__main__":
    was = sys.argv[1] if len(sys.argv) > 1 else 'alles'
    if was == 'nachtrag': nachtrag(); sys.exit(0)
    t_all = time.time()
    pl("H648 / k923: Folgt die Rückwirkung aus der deklarierten Wirkung?")
    if was in ('E', 'alles'): teil_E()
    if was in ('N', 'alles'): teil_N()
    pl(f"\nGesamtlaufzeit {time.time()-t_all:.0f} s")
