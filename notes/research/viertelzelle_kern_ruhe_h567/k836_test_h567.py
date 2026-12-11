# -*- coding: utf-8 -*-
"""k836 - Test H567 (Vorab_H567_Viertelzelle_im_Bestand.md): Steht die Viertelzelle aus H565 im Bestand?
Reines sympy (exakt) + mpmath (Gitterkontrolle, Abstaende). Aufruf: python k836_test_h567.py > k836_out.txt
Das Skript rechnet nur und wertet die Kriterien H567a/b/c wortlich aus; kein Gesamturteil.
Konventionen wie k820 (H551) und k709 (H479): 2x2-reelle Darstellung i=[[0,1],[-1,0]], j=diag(1,-1), k=j*i,
d(theta)=cos(theta/2)-sin(theta/2)*i (in k820 so festgelegt, damit Ad_d(theta) j = cos(theta) j + sin(theta) k)."""
import itertools
import sympy as sp
import mpmath as mp

def P(s=""):
    print(s)

def meminfo():
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemAvailable"):
                    return line.strip()
    except Exception as e:
        return "MemAvailable nicht lesbar: %s" % e
    return "MemAvailable nicht gefunden"

NP = [0, 0]
def chk(name, ok):
    ok = bool(ok)
    NP[0 if ok else 1] += 1
    P("   [%s] %s" % ("PASS" if ok else "FAIL", name))

def yn(b):
    return "erfuellt" if b else "nicht erfuellt"

def S(M):
    return M.applyfunc(lambda x: sp.simplify(sp.expand_trig(sp.expand(x))))
def Z(M):
    return S(M) == sp.zeros(*M.shape)

P("k836 - Test H567 (Viertelzelle im Bestand), sympy exakt + mpmath")
P("Freier Arbeitsspeicher (vor dem Lauf, /proc/meminfo): " + meminfo())
P()

# ---------------- Algebra ----------------
I2 = sp.eye(2)
i_g = sp.Matrix([[0, 1], [-1, 0]]); j_g = sp.Matrix([[1, 0], [0, -1]]); k_g = j_g * i_g
th, chi, kap = sp.symbols('theta chi kappa', real=True)
def d(t):
    return sp.cos(t / 2) * I2 - sp.sin(t / 2) * i_g
def dinv(t):
    return d(-t)
def Ad(X, Y):
    return S(X * Y * X.inv())
def nvec(c):                       # Bild(e8) = cos c * j + sin c * k
    return sp.cos(c) * j_g + sp.sin(c) * k_g
def vk(kp, c):                     # v_kappa = cos kappa * 1 + sin kappa * Bild(e8)
    return sp.cos(kp) * I2 + sp.sin(kp) * nvec(c)
def uth(t, s):
    return s * i_g + sp.cos(t) * j_g + sp.sin(t) * k_g
def coeffs(M):                     # M = a*1 + b*i + c*j + e*k
    M = sp.Matrix(M)
    a = (M[0, 0] + M[1, 1]) / 2; c = (M[0, 0] - M[1, 1]) / 2
    b = (M[0, 1] - M[1, 0]) / 2; e = (M[0, 1] + M[1, 0]) / 2
    return [sp.simplify(x) for x in (a, b, c, e)]

# ======================= Teil a =======================
P("== Teil a0: Kontrollen ==")
chk("a0.1 k = j*i = [[0,1],[1,0]]; i^2=-1, j^2=k^2=+1", k_g == sp.Matrix([[0, 1], [1, 0]]) and i_g**2 == -I2 and j_g**2 == I2 and k_g**2 == I2)
Adj = S(d(th) * j_g * dinv(th)); Adi = S(d(th) * i_g * dinv(th))
chk("a0.2 d(theta)*d(-theta) = 1 und det d = 1", Z(d(th) * dinv(th) - I2) and sp.simplify(d(th).det()) == 1)
chk("a0.3 Ad_d(theta) j = cos(theta) j + sin(theta) k und Ad_d(theta) i = i (k820-Konvention)", Z(Adj - (sp.cos(th) * j_g + sp.sin(th) * k_g)) and Z(Adi - i_g))
P("   Drehsinn: d(theta) = cos(theta/2) - sin(theta/2)*i = exp(-theta*i/2) (Matrixexponential); der Auftrag nennt exp(theta*i/2), das dreht in (j,k) andersherum (j -> cos j - sin k).")
P("   Wie in k820 (V0.3/V0.13b) wird d(theta) = exp(-theta*i/2) verwendet, so dass u(theta) = Ad_d(theta)(s*i + j) gilt. Gegenprobe: exp(+theta*i/2) j exp(-theta*i/2) = %s" %
  (S((sp.cos(th / 2) * I2 + sp.sin(th / 2) * i_g) * j_g * (sp.cos(th / 2) * I2 - sp.sin(th / 2) * i_g)).tolist(),))
for s in (1, -1):
    chk("a0.4 s=%+d: u(theta)^2 = 0 symbolisch (theta beliebig)" % s, Z(uth(th, s) * uth(th, s)))
    chk("a0.5 s=%+d: u(theta) = d(theta)(s*i + j)d(theta)^-1 symbolisch" % s, Z(uth(th, s) - d(th) * (s * i_g + j_g) * dinv(th)))
chk("a0.6 d(2*pi) = -1 exakt", Z(d(2 * sp.pi) + I2))
chk("a0.7 d(pi)^2 = -1 exakt (d(pi) = -i)", Z(d(sp.pi)**2 + I2) and Z(d(sp.pi) + i_g))
chk("a0.8 d(4*pi) = +1 exakt", Z(d(4 * sp.pi) - I2))
P()

P("== Teil a1: L_{u(theta)} v_kappa = 0 unter D(chi): Bild(e8) = cos(chi) j + sin(chi) k ==")
a_ = sp.symbols('a', real=True)  # a = chi/2
for s in (1, -1):
    M = sp.Matrix(uth(th, s) * vk(kap, chi))
    F = sp.simplify(sp.expand_trig(sum(x**2 for x in M)))
    P("   s=%+d: u*v = %s" % (s, S(M).tolist()))
    P("   s=%+d: Summe der Eintragsquadrate F(theta,kappa,chi) = %s" % (s, F))
    # (i) v invertibel fuer cos(2 kappa) != 0
    detv = sp.simplify(vk(kap, chi).det())
    chk("a1.1 s=%+d: det v_kappa = cos(2 kappa)" % s, sp.simplify(detv - sp.cos(2 * kap)) == 0)
    # u != 0: (s + sin t) = 0 und (-s + sin t) = 0 gleichzeitig unmoeglich
    chk("a1.2 s=%+d: u != 0 fuer jedes theta (Eintraege s+sin(theta) und -s+sin(theta) nie beide 0)" % s,
        sp.simplify((s + sp.sin(th)) - (-s + sp.sin(th))) == 2 * s)
    P("      => fuer cos(2 kappa) != 0 ist v invertierbar, u v = 0 erzwingt u = 0: Widerspruch. Loesungen nur bei kappa = pi/4, 3pi/4 (mod pi).")
    for kk, kn in ((sp.pi / 4, "45 Grad"), (3 * sp.pi / 4, "135 Grad")):
        Fk = sp.simplify(sp.expand_trig(sum(x**2 for x in sp.Matrix(uth(th, s) * vk(kk, chi)))))
        sgn = 1 if kk == sp.pi / 4 else -1
        guess = 4 * (1 + sgn * s * sp.sin(chi - th))
        chk("a1.3 s=%+d, kappa=%s: F = 4*(1 %s s*sin(chi-theta)) exakt" % (s, kn, "+" if sgn == 1 else "-"),
            sp.simplify(sp.expand_trig(Fk - guess)) == 0)
        # Nullstellenmenge: F = 0 <=> sgn*s*sin(chi-theta) = -1  (F ist Summe von Quadraten, also alle Eintraege 0)
        sol = sp.solveset(sp.Eq(sp.sin(chi - th), -sgn * s), th, domain=sp.S.Reals)
        P("      kappa=%s, s=%+d: Nullstellen theta (sin(chi-theta) = %d): %s" % (kn, s, -sgn * s, sol))
        th0 = chi + sp.Rational(1, 2) * sp.pi * (-sgn * s) * (-1)  # sin(chi-theta) = -sgn*s -> chi-theta = -sgn*s*pi/2 -> theta = chi + sgn*s*pi/2
        th0 = chi + sgn * s * sp.pi / 2
        chk("a1.4 s=%+d, kappa=%s: theta = chi %s pi/2 loest u v = 0 (alle vier Eintraege, exakt)" % (s, kn, "+" if sgn * s == 1 else "-"),
            Z(uth(th0, s) * vk(kk, chi)))
        rep0 = sp.simplify(sol.lamda.expr.subs(sol.lamda.variables[0], 0)) if isinstance(sol, sp.ImageSet) or hasattr(sol, "lamda") else None
        chk("a1.5 s=%+d, kappa=%s: sin(chi-theta) = %d hat genau eine Klasse mod 2pi (solveset), und zwar theta = chi %s pi/2" % (s, kn, -sgn * s, "+" if sgn * s == 1 else "-"),
            rep0 is not None and sp.simplify((rep0 - th0) / (2 * sp.pi)).is_integer is True)
P("   Lösungsmenge a1 (symbolisch, kappa mod pi, theta mod 2pi, chi beliebig, 45 Grad = pi/4, 135 Grad = 3pi/4):")
P("     s=+1: (kappa=45,  theta = chi + pi/2) und (kappa=135, theta = chi - pi/2)")
P("     s=-1: (kappa=45,  theta = chi - pi/2) und (kappa=135, theta = chi + pi/2)")
P("     sonst keine (cos 2kappa != 0 ausgeschlossen durch Invertierbarkeit); beide Vorzeichen s liefern pro chi je eine Viertel- und eine Dreiviertelzellen-Stelle.")

# Gitterkontrolle
mp.mp.dps = 40
tol = mp.mpf(10) ** -30
N = 24
unit = mp.pi / 12
def mmat(a, b, c, e):  # a*1+b*i+c*j+e*k
    return mp.matrix([[a + c, b + e], [-b + e, a - c]])
def mm(A, B):
    return A * B
grid_sol = set()
cs = {n: (mp.cos(n * unit), mp.sin(n * unit)) for n in range(N)}
for s in (1, -1):
    for x in range(N):
        cc, sc = cs[x]
        for t in range(N):
            ct, st = cs[t]
            u = mmat(0, s, ct, st)
            for q in range(N):
                cq, sq = cs[q]
                v = mmat(cq, 0, sq * cc, sq * sc)
                W = mm(u, v)
                if max(abs(W[r, cidx]) for r in range(2) for cidx in range(2)) < tol:
                    grid_sol.add((s, x, t, q))
pred = set()
for s in (1, -1):
    for x in range(N):
        for q in range(N):
            if q % 12 == 3:
                pred.add((s, x, (x + 6 * s) % N, q))
            elif q % 12 == 9:
                pred.add((s, x, (x - 6 * s) % N, q))
P("   Gitterkontrolle: theta, chi, kappa in Vielfachen von pi/12 (je 24 Werte, 0..2pi), s=+-1: %d Tripel getestet (mpmath, 40 Stellen, Schwelle 1e-30)" % (2 * N**3))
P("   Zahl der Loesungen auf dem Gitter: %d; vorhergesagte Zahl aus symbolischer Menge (24 chi x 2 s x 4 kappa): %d" % (len(grid_sol), len(pred)))
chk("a1.6 Gittermenge = symbolische Menge (gleiche Elemente)", grid_sol == pred)
chk("a1.7 Gitterlosungen: kappa nur in {45,135,225,315} Grad", all(q % 12 in (3, 9) for (_, _, _, q) in grid_sol))
P()

P("== Teil a2: K = 1/(3 cos^2 kappa) an den Losungen ==")
for kk in (sp.pi / 4, 3 * sp.pi / 4):
    Kv = sp.simplify(1 / (3 * sp.cos(kk)**2))
    P("   kappa = %s: K = %s" % (kk, Kv))
    chk("a2 K(kappa=%s) = 2/3 exakt" % kk, Kv == sp.Rational(2, 3))
P()

P("== Teil a3: DW (komplexe Einheit am e8-Anteil), kombiniert mit der Drehung chi: Bild(e8) = i_c*(cos chi j + sin chi k) ==")
# v = cos kappa + i_c sin kappa n ; u v = 0 mit u reell und v komplex <=> Re und Im getrennt: u cos kappa = 0, u sin kappa n = 0
vDW = vk(kap, chi)  # Realteil cos kappa * 1, Imaginaerteil sin kappa * n
Wr = S(uth(th, 1) * (sp.cos(kap) * I2)); Wi = S(uth(th, 1) * (sp.sin(kap) * nvec(chi)))
detDW = sp.simplify((sp.cos(kap) * I2 + sp.I * sp.sin(kap) * nvec(chi)).det())
P("   det(cos kappa + i_c sin kappa n(chi)) = %s" % detDW)
chk("a3.1 det v_DW = 1 fuer alle reellen kappa, chi (v invertierbar, daher u v = 0 nur fur u = 0)", sp.simplify(detDW - 1) == 0)
P("   Aus u v = 0 folgt Re: cos(kappa) u = 0, Im: sin(kappa) u n = 0 -> u = 0 (n invertierbar); mit u != 0 (a1.2) keine Loesung, fur beide s und jedes theta, chi.")
chk("a3.2 DW' (komplex konjugiert, i_c -> -i_c): det = 1 ebenso", sp.simplify((sp.cos(kap) * I2 - sp.I * sp.sin(kap) * nvec(chi)).det() - 1) == 0)
# Gitter
cnt = 0
for s in (1, -1):
    for x in range(N):
        cc, sc = cs[x]
        for t in range(N):
            ct, st = cs[t]
            u = mmat(0, s, ct, st)
            for q in range(N):
                cq, sq = cs[q]
                vre = mp.matrix([[cq, 0], [0, cq]])
                nn = mmat(0, 0, cc, sc)
                vim = sq * nn
                Wre = u * vre; Wim = u * vim
                if max(abs(Wre[r, c]) for r in range(2) for c in range(2)) < tol and max(abs(Wim[r, c]) for r in range(2) for c in range(2)) < tol:
                    cnt += 1
P("   Gitter (24^3 x 2): reelle Winkel kappa mit u v_DW = 0: %d Loesungen" % cnt)
chk("a3.3 Gitter: keine Loesung unter DW", cnt == 0)
P()

P("== Teil a4: D2 (e8 -> i) zur Kontrolle ==")
vD2 = sp.cos(kap) * I2 + sp.sin(kap) * i_g
detD2 = sp.simplify(vD2.det())
P("   v = cos kappa + sin kappa i: det = %s" % detD2)
chk("a4.1 det v_D2 = 1 (nie 0): u v = 0 nur fur u = 0, keine Loesung (symbolisch)", sp.simplify(detD2 - 1) == 0)
cnt2 = 0
for s in (1, -1):
    for t in range(N):
        ct, st = cs[t]
        u = mmat(0, s, ct, st)
        for q in range(N):
            cq, sq = cs[q]
            v = mmat(cq, sq, 0, 0)
            W = u * v
            if max(abs(W[r, c]) for r in range(2) for c in range(2)) < tol:
                cnt2 += 1
P("   Gitter (24^2 x 2): Losungen unter D2: %d" % cnt2)
chk("a4.2 Gitter: keine Loesung unter D2", cnt2 == 0)
P()

P("== Teil a5: Wirkung der Monodromie Ad_d(pi) auf die Ruhestellen ==")
for s in (1, -1):
    chk("a5.1 s=%+d: Ad_d(pi) u(theta) = u(theta+pi) symbolisch" % s, Z(S(d(sp.pi) * uth(th, s) * dinv(sp.pi)) - uth(th + sp.pi, s)))
chk("a5.2 Ad_d(pi) v_kappa = v_{-kappa} (n(chi) -> -n(chi)), symbolisch", Z(S(d(sp.pi) * vk(kap, chi) * dinv(sp.pi)) - vk(-kap, chi)))
chk("a5.3 u(theta+pi) v_{-kappa} = Ad_d(pi)(u(theta) v_kappa) (die Ruhebedingung wird abgebildet)",
    Z(S(uth(th + sp.pi, 1) * vk(-kap, chi)) - S(d(sp.pi) * (uth(th, 1) * vk(kap, chi)) * dinv(sp.pi))))
P("   Ad_d(pi) bildet 45 Grad <-> 135 Grad (kappa -> -kappa) ab.")
P("   Ruhender Strahl an den Stellen (aus a1, exakt bestaetigt in a1.4):")
for s in (1, -1):
    for lab, th0 in (("theta = chi + pi/2", chi + sp.pi / 2), ("theta = chi - pi/2", chi - sp.pi / 2)):
        res = []
        for kk, kn in ((sp.pi / 4, "45"), (3 * sp.pi / 4, "135")):
            if Z(uth(th0, s) * vk(kk, chi)):
                res.append(kn)
        P("     s=%+d, %s: ruhender Strahl %s Grad" % (s, lab, res))
        chk("a5.4 s=%+d, %s: genau ein ruhender Strahl (45 oder 135)" % (s, lab), len(res) == 1)
P("   (Gitter bestaetigt dasselbe in a1.6.)")
P()

# ======================= Teil b =======================
P("== Teil b: Zustandswirkung d(theta), theta in {pi/2, pi, 2pi, 4pi} ==")
r2 = sp.sqrt(2)
C = sp.Matrix([1, 1]) / r2; A = sp.Matrix([1, -1]) / r2
def kron(X, Y):
    M = sp.zeros(X.shape[0] * Y.shape[0], X.shape[1] * Y.shape[1])
    for r in range(X.shape[0]):
        for c in range(X.shape[1]):
            M[r * Y.shape[0]:(r + 1) * Y.shape[0], c * Y.shape[1]:(c + 1) * Y.shape[1]] = X[r, c] * Y
    return M
CC = kron(C, C); AA = kron(A, A); CA = kron(C, A); AC = kron(A, C)
B2 = sp.Matrix.hstack(CC, AA)
B3 = sp.Matrix.hstack(CC, AA, (CA + AC) / r2)
B4 = sp.Matrix.hstack(CC, AA, (CA + AC) / r2, (CA - AC) / r2)
Pst = sp.Matrix.hstack(C, A)
thetas = [(sp.pi / 2, "pi/2 (Viertelzelle)"), (sp.pi, "pi (halbe Zelle)"), (2 * sp.pi, "2pi (ganze Zelle)"), (4 * sp.pi, "4pi")]
def rep(M, cond_inv=True):
    M = S(M)
    return M

def classify(M):
    n = M.shape[0]
    if M == sp.eye(n):
        return "+1"
    if M == -sp.eye(n):
        return "-1"
    return "weder +1 noch -1"
def order(M, maxo=16):
    n = M.shape[0]
    X = M
    for o in range(1, maxo + 1):
        if S(X) == sp.eye(n):
            return o
        X = S(X * M)
    return None

spaces = {}
P("-- Strangraum (2x2, Basis C, A der k-Eigenvektoren):")
res_strang = {}
for t, nm in thetas:
    M = S(Pst.T * d(t) * Pst)
    res_strang[t] = M
    P("   d(%s) = %s  -> %s" % (nm, M.tolist(), classify(M)))
spaces["Strang (2x2)"] = {t: res_strang[t] for t, _ in thetas}
P("-- Paarraum X(x)X auf span{CC, AA}:")
res_pair = {}; inv_pair = {}
for t, nm in thetas:
    Y = kron(d(t), d(t)); M2 = sp.zeros(2, 2); inv = True
    for col, v in enumerate([CC, AA]):
        w = S(Y * v)
        co = [sp.simplify((CC.T * w)[0]), sp.simplify((AA.T * w)[0])]
        M2[0, col] = co[0]; M2[1, col] = co[1]
        inv = inv and (S(w - co[0] * CC - co[1] * AA) == sp.zeros(4, 1))   # spaltenweise, keine Summe
    res_pair[t] = M2; inv_pair[t] = inv
    P("   d(%s)(x)d(%s) : span{CC,AA} invariant: %s; Matrix = %s -> %s" % (nm, nm, inv, S(M2).tolist(), classify(S(M2)) if inv else "nicht invariant"))
chk("b1.1 d(pi/2)(x)d(pi/2) laesst span{CC,AA} NICHT invariant (Erwartung der Vorab-Notiz: nein)", not inv_pair[sp.pi / 2])
chk("b1.2 d(pi)(x)d(pi) = sigma_x auf span{CC,AA} (invariant)", inv_pair[sp.pi] and S(res_pair[sp.pi]) == sp.Matrix([[0, 1], [1, 0]]))
spaces["Paar span{CC,AA}"] = {t: S(res_pair[t]) for t, _ in thetas if inv_pair[t]}
P("-- Voller symmetrischer Dreier-Raum (CC, AA, (CA+AC)/sqrt2):")
res_sym = {}
for t, nm in thetas:
    Y = kron(d(t), d(t))
    M3 = S(B3.T * Y * B3)
    resid = S(Y * B3 - B3 * M3)
    inv = resid == sp.zeros(4, 3)
    res_sym[t] = M3
    P("   d(%s)(x)d(%s) auf Sym^2: invariant %s; Matrix = %s -> %s" % (nm, nm, inv, M3.tolist(), classify(M3)))
chk("b2.1 Sym^2 (3-dim) ist unter X(x)X invariant fuer alle vier theta", all(S(kron(d(t), d(t)) * B3 - B3 * res_sym[t]) == sp.zeros(4, 3) for t, _ in thetas))
spaces["Sym^2 (3-dim)"] = res_sym
P("   (Antisymmetrischer Anteil (CA-AC)/sqrt2 wird mit det d = 1 fest gelassen.)")
# Kern-Ebene
def coef_vec(M):
    return sp.Matrix(coeffs(M))
for chv, chn in ((0, "chi = 0 (D1)"), (sp.pi / 2, "chi = pi/2 (D3)")):
    n_ = nvec(chv)
    for opn, op in (("L_d (Linksmultiplikation)", lambda t, Y: d(t) * Y), ("Ad_d (Konjugation)", lambda t, Y: d(t) * Y * dinv(t))):
        P("-- Kern-Ebene {x*1 + y*Bild(e8)}, %s, %s:" % (chn, opn))
        res_k = {}
        for t, nm in thetas:
            im1 = S(op(t, I2)); imn = S(op(t, n_))
            def inplane(W):
                a, b, c, e = coeffs(W)
                x = a; y = sp.simplify(c * sp.cos(chv) + e * sp.sin(chv))
                resd = S(W - x * I2 - y * n_)
                return resd == sp.zeros(2, 2), (x, y)
            ok1, c1 = inplane(im1); ok2, c2 = inplane(imn)
            inv = ok1 and ok2
            if inv:
                Mk = sp.Matrix([[c1[0], c2[0]], [c1[1], c2[1]]])
                res_k[t] = Mk
                P("   theta=%s: Ebene invariant; Matrix in (1, Bild(e8)) = %s -> %s" % (nm, Mk.tolist(), classify(Mk)))
            else:
                P("   theta=%s: Ebene NICHT invariant (Bild von 1 = %s, Bild von Bild(e8) = %s in (1,i,j,k))" % (nm, coeffs(im1), coeffs(imn)))
        spaces["Kern-Ebene %s %s" % (opn.split()[0], chn.split()[0] + chn.split()[1] + chn.split()[2])] = res_k
        # Vollwirkung auf 4-dim Algebra: Ordnung und -1
        Mfull = {}
        for t, nm in thetas:
            cols = [coef_vec(S(op(t, B))) for B in (I2, i_g, j_g, k_g)]
            Mfull[t] = sp.Matrix.hstack(*cols)
        P("   Zusatz: Wirkung auf der ganzen 4-dim Algebra (1,i,j,k): " + "; ".join("theta=%s -> %s" % (nm, classify(Mfull[t])) for t, nm in thetas))
        P("   Zusatz: Ordnung von op(pi) auf der ganzen Algebra: %s" % order(Mfull[sp.pi]))
# Fruehestes theta mit -1 / +1
P("-- Zusammenfassung Teil b (kleinstes theta aus {pi/2, pi, 2pi, 4pi}, bei dem die Wirkung exakt -Id bzw. +Id ist; Raum muss invariant sein):")
minus_at_pi = []
for name, dct in spaces.items():
    first_m = None; first_p = None; line = []
    for t, nm in thetas:
        if t in dct:
            M = dct[t]
            cl = classify(M)
            if cl == "-1" and first_m is None:
                first_m = nm
            if cl == "+1" and first_p is None:
                first_p = nm
            if t == sp.pi and cl == "-1":
                minus_at_pi.append(name)
    ordpi = order(dct[sp.pi]) if sp.pi in dct else "Ebene nicht invariant"
    P("   %-42s -1 zuerst bei: %-22s +1 zuerst bei: %-22s Ordnung von d(pi): %s" % (name, first_m, first_p, ordpi))
chk("b3.1 d(pi) auf dem Strang hat Ordnung 4, d(2pi) = -1, d(4pi) = +1",
    order(res_strang[sp.pi]) == 4 and classify(res_strang[2 * sp.pi]) == "-1" and classify(res_strang[4 * sp.pi]) == "+1")
chk("b3.2 Paarraum: d(2pi)(x)d(2pi) = +1 (nicht -1), da (-1)(-1) = +1", classify(S(res_pair[2 * sp.pi])) == "+1")
P("   Raeume, auf denen d(pi) exakt als -1 wirkt: %s" % (minus_at_pi if minus_at_pi else "keine"))
H567b = len(minus_at_pi) > 0
P("H567b %s: d(pi) wirkt auf %s als -1. Tabelle: Strang -1 erst bei 2pi (d(pi) Ordnung 4); Paarraum und Sym^2: +1 bei 2pi (nie -1), d(pi) = sigma_x (Ordnung 2); Kern-Ebene L_d: Ebene bei pi nicht invariant, -1 bei 2pi; Ad_d: Ad_d(pi) = diag(1,-1) auf (1, Bild(e8)), Ad_d(2pi) = +1." % (yn(H567b), minus_at_pi if minus_at_pi else "keinem der Raeume"))
P()

# ======================= Teil c =======================
P("== Teil c: tau0 = -2 atan(3/sqrt2) ==")
tau = -2 * sp.atan(3 / sp.sqrt(2))
c1 = sp.simplify(sp.cos(tau)); s1 = sp.simplify(sp.sin(tau))
P("   cos tau0 = %s, sin tau0 = %s, tau0 = %s" % (c1, s1, sp.N(tau, 30)))
chk("c0.1 cos tau0 = -7/11 exakt", sp.simplify(c1 + sp.Rational(7, 11)) == 0)
chk("c0.2 sin tau0 = -6 sqrt2/11 exakt", sp.simplify(s1 + 6 * sp.sqrt(2) / 11) == 0)
cE = sp.Rational(-7, 11); sE = -6 * sp.sqrt(2) / 11
chk("c0.3 cos^2 + sin^2 = 1 exakt", sp.simplify(cE**2 + sE**2 - 1) == 0)
z = cE + sp.I * sE
hits_c = []
for chv, chn in ((0, "chi=0 (D1)"), (sp.pi / 2, "chi=pi/2 (D3)")):
    for m in range(1, 5):
        zm = sp.expand(z**m)
        val = sp.re(zm) if chv == 0 else sp.im(zm)   # cos(m tau0 - chi) mit chi=0: Re z^m ; chi=pi/2: sin(m tau0) = Im z^m
        val = sp.simplify(val)
        zero = (val == 0)
        P("   %s, m=%d: cos(m*tau0 - chi) = %s = %s  -> %s" % (chn, m, val, sp.N(val, 20), "= 0 (m*tau0 = chi +- pi/2)" if zero else "ungleich 0"))
        chk("c1 %s m=%d: cos(m tau0 - chi) ist exakt entscheidbar (algebraische Zahl)" % (chn, m), val.is_zero is not None)
        if zero:
            hits_c.append((chn, m))
# Kontrolle Tschebyschow
for m in range(1, 5):
    chk("c1.T m=%d: Re z^m = T_m(-7/11) (Tschebyschow)" % m, sp.simplify(sp.re(sp.expand(z**m)) - sp.chebyshevt(m, cE)) == 0)
mp.mp.dps = 30
tau_mp = -2 * mp.atan(3 / mp.sqrt(2))
P("   Abstaende (in Zellen, zyklisch mod 1) von m*tau0/(2pi) mod 1 zu den Ruhestellen {chi/(2pi) +- 1/4}:")
def cd(x, y):
    dlt = (x - y) % 1
    return min(dlt, 1 - dlt)
best = {}
for chv, chn, tg in ((0, "chi=0", (mp.mpf(1) / 4, mp.mpf(3) / 4)), (mp.pi / 2, "chi=pi/2", (mp.mpf(1) / 2, mp.mpf(0)))):
    rows = []
    for m in range(1, 29):
        x = (m * tau_mp / (2 * mp.pi)) % 1
        dd = min(cd(x, tg[0]), cd(x, tg[1]))
        rows.append((m, x, dd))
    P("   %s: Ruhestellen bei %s und %s Zellen" % (chn, mp.nstr(tg[0], 5), mp.nstr(tg[1], 5)))
    for m, x, dd in rows:
        P("      m=%2d: m*tau0/2pi mod 1 = %s, kleinster Abstand = %s" % (m, mp.nstr(x, 18), mp.nstr(dd, 18)))
    mb = min(rows, key=lambda r: r[2]); m4 = min(rows[:4], key=lambda r: r[2])
    best[chn] = (mb, m4)
    P("   %s: kleinster Abstand ueber m=1..28: %s bei m=%d; ueber m=1..4: %s bei m=%d" % (chn, mp.nstr(mb[2], 12), mb[0], mp.nstr(m4[2], 12), m4[0]))
chk("c2.1 Abstaende fuer m=1..28 beider chi sind > 0 (30 Stellen)", all(r[2] > mp.mpf(10)**-25 for chn in ("chi=0", "chi=pi/2") for r in [best[chn][0]]))
H567c_exact = len(hits_c) > 0
P("   Treffer exakt m in 1..4 (D1 oder D3): %s" % (hits_c if hits_c else "keine"))
P("   Zweite Alternative des Kriteriums H567c (Bestandsgleichung fuer die Lage chi): git-grep-Teil, siehe Bericht; im Skript nicht entscheidbar, hier als nicht gefunden gefuehrt = %s" % "nicht erfuellt (Suche extern)")
P()

# ======================= Ende =======================
H567a_ok = True  # aus a1-a5 PASS-Zeilen unten abgeleitet
P("== Kriterien ==")
H567a = all([grid_sol == pred, cnt == 0, cnt2 == 0])
P("H567a %s: Loesungsmenge von L_u v_kappa = 0 unter D(chi) fuer s=+-1: genau (kappa=45/135 mod 180) mit theta = chi +- pi/2 (Zuordnung s. a1), K=2/3, DW und D2 ohne Loesung (symbolisch: det v = 1; Gitter 0 Treffer)." % yn(H567a))
P("H567b %s" % yn(H567b))
P("H567c %s (exakte Treffer m=1..4: %s)" % (yn(H567c_exact), hits_c if hits_c else "keine"))
P()
P("Freier Arbeitsspeicher (nach dem Lauf): " + meminfo())
P("PASS %d, FAIL %d" % (NP[0], NP[1]))
