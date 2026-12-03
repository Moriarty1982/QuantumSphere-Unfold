"""H387 k615: Legt der Heisenberg-Kompensator der Feldwirkung das Vorzeichen beta > 0 fest (Z2 als Kondensat)? Vorab: Vorab_H387.md.
Aufruf aus diesem Ordner: python3 k615_test_h387.py > k615_out.txt
Teil A  Hubbard-Stratonovich exakt (SymPy) mit V(Psi,H) = gamma Psi^T H Psi + lam_H ||H - Lambda||_HS^2, H in span{X_k} (HS-orthonormal), Kanaltabelle.
Teil B1 Fundstellen und beide J-Lesarten (J_B = L8.C, J = L8^-1 R8), B2 Vorzeichen/Lambda, B3 Gesamtpotential und r63-Kopplungen.
Konvention wie k614: Kern = span{e0, e8}, z = (phi, chi) reell, C = diag(1,-1), L8|Kern = [[0,-1],[1,0]], J_B = L8.C = [[0,1],[1,0]].
Basis der Quartiken in r^4: |z|^4, |z|^2<C>, |z|^2<J_B>, <C>^2, <C><J_B>  (<M> = z^T M z; <C> = r^2 cos2t, <J_B> = r^2 sin2t).
(alpha, beta) = Koeffizienten von |z|^4 und <C>^2 (J_B- und C-symmetrischer Teil); Rest = Koeffizienten der drei uebrigen Basiselemente.
r63-Schreibweise: V = lamA A^2 + kappa A B + lamB B^2, A = phi^2, B = chi^2 (a = lamA, b = kappa, c = lamB); 2a - b = 2 lam - kappa.
"""
import os, re, itertools
import numpy as np
import sympy as sp

R = sp.Rational
ph, ch = sp.symbols('phi chi', real=True)
g_, lam, gam, mu2, a0 = sp.symbols('g lambda_H gamma mu2 alpha0', real=True)
gp = sp.symbols('g_pos', positive=True)      # g = gamma^2/(4 lambda_H) > 0
t = sp.symbols('t', real=True)
z = sp.Matrix([ph, ch])
One = sp.eye(2); Cm = sp.diag(1, -1); L8k = sp.Matrix([[0, -1], [1, 0]]); JB = L8k * Cm
Pp = (One + JB) / 2; Pm = (One - JB) / 2
q = lambda M: sp.expand((z.T * M * z)[0])
hs = lambda A, B: sp.simplify((A.T * B).trace())
N2 = ph**2 + ch**2
print("Konvention: C =", Cm.tolist(), "; L8|Kern =", L8k.tolist(), "; J_B = L8.C =", JB.tolist(), "; J_B symmetrisch:", JB == JB.T, "; L8 antisymmetrisch:", L8k == -L8k.T)
print("<C> = ", q(Cm), "; <J_B> = ", q(JB), "; <L8> = ", q(L8k), "; <C>^2 + <J_B>^2 - |z|^4 =", sp.expand(q(Cm)**2 + q(JB)**2 - N2**2))

def orthonormalize(mats):
    out = []
    for M in mats:
        for X in out: M = M - hs(X, M) * X
        n = sp.sqrt(hs(M, M))
        if sp.simplify(n) != 0: out.append(sp.simplify(M / n))
    return out

def decompose(V):
    """V (Polynom Grad 4 in phi, chi) -> Koeffizienten in der Basis |z|^4, |z|^2<C>, |z|^2<J>, <C>^2, <C><J>"""
    cs = sp.symbols('k0:5')
    basis = [N2**2, N2 * q(Cm), N2 * q(JB), q(Cm)**2, q(Cm) * q(JB)]
    eq = sp.Poly(sp.expand(V - sum(c * b for c, b in zip(cs, basis))), ph, ch).coeffs()
    s = sp.solve(eq, cs, dict=True)[0]
    return [sp.simplify(s[c]) for c in cs]

def monos(V):
    P = sp.Poly(sp.expand(V), ph, ch)
    return [sp.simplify(P.coeff_monomial(m)) for m in (ph**4, ph**3 * ch, ph**2 * ch**2, ph * ch**3, ch**4)]

def theta_min(Vt, name, tol=1e-9):
    """Minima von V(cos t, sin t) auf t in [0, 2pi): exakt fuer Kritikpunkte ueber Gitter + Verfeinerung (numerisch)"""
    f = sp.lambdify(t, Vt, 'numpy'); ts = np.linspace(0, 2 * np.pi, 72001)[:-1]; vals = f(ts) * np.ones_like(ts)
    vmin = vals.min(); idx = np.where(vals < vmin + tol)[0]
    # Gruppen zusammenhaengender Indizes
    groups = []; cur = [idx[0]]
    for i in idx[1:]:
        if i - cur[-1] <= 1: cur.append(i)
        else: groups.append(cur); cur = [i]
    groups.append(cur)
    if (groups[0][0] == 0 and groups[-1][-1] == len(ts) - 1 and len(groups) > 1): groups[0] = groups[-1] + groups[0]; groups.pop()
    if len(idx) > 0.9 * len(ts): return vmin, "flach", []
    return vmin, "isoliert", [float(np.degrees(ts[gr[len(gr) // 2]])) for gr in groups]

# ============================================================ Teil A
print("\n=== Teil A: Hubbard-Stratonovich exakt, Kanaltabelle auf dem Kern (g = gamma^2/(4 lambda_H)) ===")
print("Normierung: ||X||_HS^2 = tr(X^T X) = 1 (Orthonormalbasis, Gram-Schmidt in der Reihenfolge der Kanalangabe). ||1||_HS = sqrt2, ||C|| = ||J_B|| = ||L8|| = sqrt2, ||P+-|| = 1.")
channels = [("{1}", [One]), ("{C}", [Cm]), ("{J_B}", [JB]), ("{L8}", [L8k]), ("{1, J_B}", [One, JB]), ("{1, C}", [One, Cm]),
            ("{1, C, J_B}", [One, Cm, JB]), ("{1, C, J_B, L8}", [One, Cm, JB, L8k]),
            ("{P+ = (1+J_B)/2} (C_HC aus r83, ein Rang-1-Projektor)", [Pp]), ("{P- = (1-J_B)/2}", [Pm])]
Vind = {}
for nm, mats in channels:
    X = orthonormalize(mats); n = len(X)
    qs = [q(Xk) for Xk in X]
    hh = sp.symbols('h0:%d' % n, real=True)
    Vh = gam * sum(h * qk for h, qk in zip(hh, qs)) + lam * sum(h**2 for h in hh)          # Lambda = 0
    sol = sp.solve([sp.diff(Vh, h) for h in hh], hh, dict=True)[0]
    Vmin = sp.simplify(Vh.subs(sol))
    closed = -gam**2 / (4 * lam) * sum(qk**2 for qk in qs)
    hess_ok = sp.Matrix([[sp.diff(Vh, a_, b_) for a_ in hh] for b_ in hh]) == 2 * lam * sp.eye(n)
    ok = sp.simplify(Vmin - closed) == 0
    Vq = sp.expand(sp.simplify(sum(qk**2 for qk in qs)))      # Sum q_k^2
    V = sp.expand(-g_ * Vq)                                   # g = gamma^2/(4 lam)
    Vind[nm] = V
    k = decompose(V)
    al, be = k[0], k[3]; rest = (k[1], k[2], k[4])
    c40, c31, c22, c13, c04 = monos(V)
    Vt = V.subs({ph: sp.cos(t), ch: sp.sin(t)}).subs(g_, 1)
    Vt = sp.simplify(Vt)
    d1 = sp.simplify(sp.diff(Vt, t).subs(t, sp.pi / 4)); d2 = sp.simplify(sp.diff(Vt, t, 2).subs(t, sp.pi / 4))
    vmin, kind, locs = theta_min(Vt, nm)
    if kind == "flach": lage, Kv = "flach (kein Winkel ausgezeichnet)", "-"
    else:
        lage = "Minimum bei " + ", ".join("%.2f" % x for x in locs) + " Grad"
        Kl = []
        for x in locs:
            c2 = np.cos(np.radians(x))**2
            Kl.append("%.6f" % (1 / (3 * c2)) if c2 > 1e-9 else "inf")
        Kv = ", ".join(Kl)
    kap = sp.simplify(2 * al - 2 * be)  # kappa = b nur wenn Rest = 0
    print(f"[{nm}] n = {n}; HS-Stationaritaet h = -gamma q/(2 lam): Rest {sp.simplify(Vmin - closed)}, Hesse = 2 lam (Minimum ueber H fuer lam > 0): {hess_ok}; V_ind = -g sum q^2: {ok}")
    print(f"     sum q^2 = {sp.factor(Vq)}  ->  V_ind = {sp.factor(V)}")
    print(f"     (alpha, beta) = ({al}, {be}); Rest (|z|^2<C>, |z|^2<J>, <C><J>) = {rest}; Monome (a, c31, b, c13, c) = ({c40}, {c31}, {c22}, {c13}, {c04})")
    print(f"     2a - b = {sp.simplify(2*c40 - c22)}; V''(pi/4)|_(g=1) = {d2}; V'(pi/4) = {d1}; => {lage}; K = 1/(3cos^2 t) dort: {Kv}")
    print(f"     r63: lam = a = {c40}, kappa = b = {c22} ; Vorzeichen von beta (Quartik-Teil <C>^2): {'0 (flach)' if be == 0 else ('+ (Minimum bei 45)' if sp.simplify(be.subs(g_, 1)) > 0 else '- (Maximum bei 45)')}")
print("\nVollstaendigkeit: Summe ueber eine HS-Orthonormalbasis des Raums aller reellen symmetrischen 2x2: sum q^2 = |z|^4 (isotrop); Zusatz L8 (antisymmetrisch) traegt fuer reelles z nichts bei.")
# Hermitesche Variante: komplexes Psi in C^2, Hermitesche Basis 1, sx, sy, sz (HS-orthonormal mit 1/sqrt2)
p = sp.symbols('p0:4', real=True); psi = sp.Matrix([p[0] + sp.I * p[1], p[2] + sp.I * p[3]])
sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.diag(1, -1)
Sq = sum(sp.expand(((psi.H * M * psi)[0] / sp.sqrt(2))**2) for M in (sp.eye(2), sx, sy, sz))
print("Komplexe Kontrolle (Psi in C^2, H hermitesch, alle vier Basismatrizen): sum q^2 - (Psi^dagger Psi)^2 =", sp.simplify(sp.expand(Sq - (psi.H * psi)[0]**2)))
Sq3 = sum(sp.expand(((psi.H * M * psi)[0] / sp.sqrt(2))**2) for M in (sp.eye(2), sx, sz))
print("   nur {1, sx, sz} (ohne sy): sum q^2 - (Psi^dagger Psi)^2 =", sp.simplify(sp.expand(Sq3 - (psi.H * psi)[0]**2)), "(= -(Im-Teil sy)^2/2)")

# Vorzeichen von lambda_H: g < 0 kehrt jede V_ind um
print("\nlambda_H < 0 (Stationaritaet ist dann Maximum ueber H, V_ind = +|g| sum q^2): Kanal {J_B}: V_ind =", sp.factor(sp.expand(sp.simplify(+gp * (q(JB)**2 / 2)))), "-> beta < 0, Maximum bei 45; Kanal {C}: +|g|<C>^2/2 -> Minimum bei 45 nur wegen beta > 0 im Kanal C")

# ============================================================ Teil B1
print("\n=== Teil B1: J-Lesarten ===")
N = 16; KER = [0, 8]
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N)
LB8 = np.array([mul(E[8], E[k]) for k in range(N)]).T; RB8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
Cn = np.diag([1.0] * 8 + [-1.0] * 8); Jn = np.linalg.inv(LB8) @ RB8; JBn = LB8 @ Cn
blk = lambda M: M[np.ix_(KER, KER)]
print("J = L8^-1 R8: J^2 = 1:", np.linalg.norm(Jn @ Jn - np.eye(N)) < 1e-12, "; symmetrisch:", np.linalg.norm(Jn - Jn.T) < 1e-12, "; diagonal:", np.linalg.norm(Jn - np.diag(np.diag(Jn))) < 1e-12,
      "; Spur", round(np.trace(Jn), 12), "(+1 auf Kern: Kernblock", blk(Jn).tolist(), ")")
Cc = (np.eye(N) + Jn) / 2
print("C(f) = (1 + J)/2 mit J = L8^-1 R8: Rang", np.linalg.matrix_rank(Cc), "(= 2 = Kern, r79.1(c)); Kernblock", blk(Cc).tolist(), " -> auf dem Kern die Identitaet; Quadratform <z,C z> = |z|^2")
print("   Kanal span{1, J} auf dem Kern = span{1}: V_ind = -(g/2)|z|^4 (Zeile [{1}] oben): alpha = -g/2, beta = 0, flach.")
Cb = (np.eye(N) + JBn) / 2
print("C_HC = (1 + J_B)/2 mit J_B = L8.C: Rang", np.linalg.matrix_rank(Cb), "; J_B symmetrisch:", np.linalg.norm(JBn - JBn.T) < 1e-12, "; Kernblock", np.round(blk(Cb), 12).tolist(), "= P+ (Rang-1-Projektor auf die 45-Grad-Achse)")
print("   zwei Lesarten von 'Kanal span{1, J_B}': (i) Operatorraum der zwei Matrizen {1, J_B} (zweidimensional, Zeile [{1, J_B}]): beta = +g/2 > 0 und 45 Grad Minimum;")
print("   (ii) nur die eine Matrix C_HC = P+ (eindimensional, Zeile [{P+}]): V_ind = -g (phi + chi)^4/4, Minimum bei 45 Grad (J_B-fester Strahl), aber C-ungerade Reste (c31 != 0).")
print("   Der Feldterm in U_HC ist  lam_H ||H_C - Lambda||^2 mit H_C Matrixfeld; der Raum, in dem H_C variiert, ist im Bestand NICHT auf span{1,J_B} oder {C_HC} eingeschraenkt (siehe Fundstellen unten).")
Xf = lambda M: np.array([[M[i, j] for j in KER] for i in KER])
print("   Kontrolle: Kernblock von J_B und von L8.C auf S gleich:", np.linalg.norm(blk(JBn) - np.array([[0, 1], [1, 0]])) < 1e-12, "; Kern invariant unter J_B:", max(np.linalg.norm(JBn[np.ix_([i for i in range(N) if i not in KER], KER)]), 0) < 1e-12)

root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *([".."] * 4)))
def show(path, pats, width=210):
    fp = os.path.join(root, path)
    try: L = open(fp, encoding="utf-8", errors="ignore").read().splitlines()
    except Exception as e: print("   (nicht lesbar)", path); return
    for i, l in enumerate(L):
        if any(re.search(p, l) for p in pats): print(f"   {path}:{i+1}: {l.strip()[:width]}")
SR = "sources/research/parts/"
print("\nFundstellen (Datei:Zeile) -- Definition des Feldes H_C und sein Operatorraum:")
show(SR + "v470/10_sphaera_and_physics.tex", [r"\\mathcal H_C\(x\)", r"Heisenberg compensator field", r"Probe--closure field content", r"septonic probe spinor", r"\\bar\\Psi\\Omega\\Psi", r"U_\{HC\}$", r"\\lambda_H,$", r"ho,\\sigma\\ge 0", r"in\\mathbb R", r"Theorem.*Variational form|\\label\{thm:variational-form\}", r"positive semidefinite measure", r"\\kappa\\,\\mathcal H_C\\,n_\\mu", r"Vanishing compensator"])
show(SR + "v470/12_structural_core.tex", [r"photon frame; cf", r"\\mathcal\{H\}_C = 0\$ in the", r"is the Heisenberg compensator\. Equivalently", r"C = \\Pi\^\{\(\\mathcal\{M\}\)\}_\{\\mathrm\{spec\}\}", r"visible defect shadow", r"Let \$\\mathcal\{H\}_C\$ denote the Heisenberg compensator"])
show(SR + "hc-dynamics-and-geometry.tex", [r"penalty \$\\lambda_H", r"\$-2\\lambda_H\(H-\\Lambda\)-\\gamma S", r"E_H&=", r"ordinary Hermitian internal", r"Hermitian matching target", r"-2\\lambda_H\(H-\\Lambda\)-\\gamma S"])
show(SR + "v470/20_frame_and_teichmueller.tex", [r"Heisenberg compensator \$C\(f\)"])
show(SR + "v470/10_sphaera_and_physics.tex", [r"label\{prop:compensator\}", r"Compensator as near-collision"])
show(SR + "v470/26_inherited_technical_appendices.tex", [r"Global Heisenberg-compensator matrix", r"C=\\tfrac12\(\\mathrm\{id\}\+J\)"])
show(SR + "v4100-post-release-layers.tex", [r"\(c\) \\\(\\operatorname\{rank\}C=2", r"C_\{\\rm HC\}=\\tfrac12\(\\mathbf 1\+\\sigma_x\)=\\tfrac12\(\\mathbf 1\+J_B\)", r"compensator forms the \\\(J_B\\\)-even part", r"The compensator under V1"])
print("Gefundene Dateien mit 'mathcal H_C' / 'H_C' in J-Naehe (Zeilen, in denen H_C und J_B oder J gemeinsam auftreten):")
cnt = 0
for dp, dn, fn in os.walk(os.path.join(root, "sources/research")):
    for f in fn:
        if not f.endswith(".tex"): continue
        fp = os.path.join(dp, f)
        for i, l in enumerate(open(fp, encoding="utf-8", errors="ignore").read().splitlines()):
            if re.search(r"(mathcal ?\{?H\}?_C|H_C)", l) and re.search(r"J_B|\\Pi|1\+J|\+ ?J\)|\{1 ?\+ ?J", l):
                cnt += 1; print(f"   {fp.replace(root + '/', '')}:{i+1}: {l.strip()[:200]}")
print("   Zahl solcher Zeilen:", cnt)

# ============================================================ Teil B2
print("\n=== Teil B2: Vorzeichen von lambda_H, gamma, kappa; Lambda auf dem Kern ===")
print("Fundstellen (Vorzeichenangaben):")
show(SR + "v470/10_sphaera_and_physics.tex", [r"are effective couplings", r"are effective coefficients", r"\\lambda_C\s*$|\\lambda_C,", r"lambda_C|lambda_H"])
show(SR + "hc-dynamics-and-geometry.tex", [r"lambda_H"])
print("Ergebnis: im Bestand steht gamma, kappa, eta in R (10_sphaera:Master-Gleichung/Definition der kovarianten Ableitung); rho, sigma >= 0 fuer Lambda (Definition der expliziten Schliessungsfunktion);")
print("   fuer lambda_H steht KEINE Vorzeichen- oder Positivitaetsangabe (nur als Strafkoeffizient 'penalty' in der Wirkung -U_HC und als Faktor in J^(HC)). 'lambda_H > 0' ist Lesart von 'Strafe', nicht Satz.")
print("   V_ind geht mit gamma^2 (Vorzeichen von gamma, ebenso Vorzeichen der Dirac-Metrik eta_D in Psi-bar = Psi^dagger eta_D, faellt heraus: q -> -q); mit 1/lambda_H nur dessen Vorzeichen.")
print("   kappa (Kopplung H_C n_mu in D_mu) geht fuer homogene H nicht ins Potential ein: X_{mu nu} = n_nu D_mu H - n_mu D_nu H = 0 fuer konstantes H und A = 0 (hc-dynamics, Realitaetsabschnitt); kappa^2 Tr(XX) ist Gradiententerm von H.")
print("   Lambda = (rho + sigma) R_C^dagger R_C >= 0 (PSD; die zwei Summanden von Lambda gleich, da [M,Q] und R_C dieselben Bloecke mit anderem Vorzeichen haben, Kreuzterme Q M^T Q_perp Q M Q_perp = 0); Lambda = 0 bei exaktem Abschluss R_C = 0, 'H_C = 0 im Photon-Frame' (Rem. HC shadow vs kernel).")
print("   Eine Bestandsform fuer Lambda[M16, P_C7] eingeschraenkt auf den Kern gibt es nicht (M16 und P_C7 auf dem Kern sind nirgends angegeben); der Kern wird in H319/v5-r04 als Lichtpunkt gesetzt, wo H_C^(P) = 0 laut Rem.")
# Lambda allgemein
l1, lC, lJ = sp.symbols('l1 lC lJ', real=True)
Lam = (l1 * One + lC * Cm + lJ * JB) / sp.sqrt(2)      # allgemeine symmetrische 2x2, HS-Komponenten (l1, lC, lJ) in der Orthonormalbasis {1,C,J_B}/sqrt2
print("Lambda = (l1 1 + lC C + lJ J_B)/sqrt2 =", Lam.applyfunc(sp.simplify).tolist(), "; Eigenwerte", [sp.simplify(e) for e in Lam.eigenvals().keys()], "-> PSD <=> l1 >= sqrt(lC^2 + lJ^2)")
print("J_B-symmetrisch (J_B Lambda J_B = Lambda) <=> lC = 0:", sp.simplify(JB * Lam * JB - Lam).subs(lC, 0) == sp.zeros(2, 2), "; allgemein J_B Lambda J_B - Lambda =", sp.simplify(JB * Lam * JB - Lam).tolist())
# Potential mit Lambda in Kanal {1, J_B, (C)}: V(Psi,H) = gamma q.h + lam ||h - l||^2 ; h = l - gamma q/(2 lam)
def Vlam(mats, lv):
    X = orthonormalize(mats); qs = [q(Xk) for Xk in X]
    ls = [sp.simplify(hs(Xk, Lam)) for Xk in X]          # Komponenten von Lambda im Kanal
    # Anteil von Lambda ausserhalb des Kanals bleibt konstante Strafe lam ||Lambda_perp||^2 (z-unabhaengig)
    return sp.expand(gam * sum(l_ * qk for l_, qk in zip(ls, qs)) - g_ * sum(qk**2 for qk in qs)), ls
for nm, mats in [("{1, J_B}", [One, JB]), ("{1, C, J_B}", [One, Cm, JB]), ("{J_B}", [JB]), ("{C}", [Cm]), ("{1, C}", [One, Cm])]:
    V, ls = Vlam(mats, None)
    print(f"[Kanal {nm}] Komponenten von Lambda im Kanal: {ls}; V(z) = {sp.factor(V)}")
# J_B-symmetrisches Lambda im Kanal {1, J_B}: Winkel
V, ls = Vlam([One, JB], None)
r = sp.symbols('r', positive=True)
Vr = sp.simplify(V.subs({ph: r * sp.cos(t), ch: r * sp.sin(t)}))
print("Kanal {1, J_B}, J_B-symmetrisches Lambda (lC = 0): V(r, t) =", sp.simplify(sp.expand(Vr)))
dV = sp.simplify(sp.diff(Vr, t))
print("   dV/dt =", sp.factor(dV), "; bei t = pi/4:", sp.simplify(dV.subs(t, sp.pi / 4)), "; bei t = 3pi/4:", sp.simplify(dV.subs(t, 3 * sp.pi / 4)), "-> 45 und 135 Grad bleiben stationaer fuer jedes lJ, gamma (cos 2t = 0).")
print("   Zweite Ableitung bei pi/4:", sp.simplify(sp.diff(Vr, t, 2).subs(t, sp.pi / 4)), " ; bei 3pi/4:", sp.simplify(sp.diff(Vr, t, 2).subs(t, 3 * sp.pi / 4)), " (g>0: Minimum bei 45 fuer gamma lJ < 0, sonst bei 135 Grad; beide K = 2/3)")
# numerisch: Lage bei zufaelligen J_B-symmetrischen und allgemeinen Lambda
rng = np.random.default_rng(615)
def theta_star(mats, vals):
    V, _ = Vlam(mats, None); Vs = V.subs({gam: vals['gam'], g_: vals['g'], l1: vals['l1'], lC: vals['lC'], lJ: vals['lJ']})
    Vt = sp.lambdify(t, Vs.subs({ph: sp.cos(t), ch: sp.sin(t)}), 'numpy'); ts = np.linspace(0, 2 * np.pi, 72001)[:-1]; v = Vt(ts) * np.ones_like(ts)
    return np.degrees(ts[int(np.argmin(v))])
print("Lage des Minimums (Kanal {1, J_B}, r = 1, g = 1) bei zufaelligem Lambda:")
for lcv in (0.0, 0.0, 0.0, 0.3, 1.0):
    vals = dict(gam=float(rng.uniform(-2, 2)), g=1.0, l1=float(rng.uniform(0, 2)), lC=lcv, lJ=float(rng.uniform(-2, 2)))
    th = theta_star([One, JB], vals)
    print(f"   lC = {lcv:4.1f}, gamma = {vals['gam']:+.3f}, lJ = {vals['lJ']:+.3f}: t_min = {th:8.3f} Grad  (K = {1/(3*np.cos(np.radians(th))**2):.6f})")
print("   -> J_B-symmetrisches Lambda (lC = 0) aendert die Lage nicht (45 oder 135 Grad, K = 2/3); ein C-Anteil lC verschiebt sie. {1, J_B}-Kanal nimmt nur lJ, l1 auf; lC liegt ausserhalb des Kanals (konstante Strafe).")
print("   Dasselbe mit lC im Kanal {1, C, J_B} (der flache Kanal): V = gamma (l1 |z|^2 + lC <C> + lJ <J_B>)/sqrt2 - g|z|^4 : lC verschiebt den Winkel (rein quadratische Ausrichtung).")

# ============================================================ Teil B3
print("\n=== Teil B3: Gesamtpotential am Kern ===")
rr = sp.symbols('r', positive=True)
def total(Vi, extra=0):
    return sp.expand(mu2 * N2 + a0 * N2**2 + Vi + extra)
print("V_tot = mu2 |z|^2 + alpha0 |z|^4 + V_ind  (alpha0: J_B- und C-symmetrische Quartik aus anderen Termen; mu2: J_B-symmetrischer Massenterm).")
for nm in ("{1, J_B}", "{J_B}", "{1}", "{C}", "{P+ = (1+J_B)/2} (C_HC aus r83, ein Rang-1-Projektor)"):
    Vt_ = total(Vind[nm]); c40, c31, c22, c13, c04 = monos(Vt_ - mu2 * N2)
    k = decompose(Vt_ - mu2 * N2)
    print(f"[{nm}] V_tot quartisch: (a, c31, b, c13, c) = ({c40}, {c31}, {c22}, {c13}, {c04}); (alpha, beta, Rest) = ({k[0]}, {k[3]}, {(k[1], k[2], k[4])}); 2a - b = {sp.simplify(2*c40 - c22)}; r63: lambda = {c40}, kappa = {c22}")
    kappa_ = sp.simplify(c22); lam_ = sp.simplify(c40)
    if nm == "{1, J_B}":
        print("   Beschraenktheit (A,B >= 0): lambda > 0 und kappa > -2 lambda  <=>  alpha > 0 und alpha + beta > 0 mit alpha = alpha0 - g, beta = g/2:  alpha0 > g.")
        print("   Klasse kappa < 0  <=>  alpha < beta  <=>  alpha0 < 3g/2.  Fenster g < alpha0 < 3g/2 (x = alpha0/g in (1, 3/2)); kappa/lambda = (2x - 3)/(x - 1/2) laeuft dort von -2 bis 0.")
        x_ = sp.symbols('x', positive=True)
        print("   kappa/lambda(x) =", sp.simplify(((2 * x_ - 3) / (x_ - R(1, 2)))), "; bei x = 1:", ((2 * 1 - 3) / (1 - R(1, 2))), "; bei x = 3/2:", ((2 * R(3, 2) - 3) / (R(3, 2) - R(1, 2))))
        r0s = sp.symbols('r0s', real=True)
        xr = sp.solve(sp.Eq((2 * x_ - 3) / (x_ - R(1, 2)), r0s), x_)[0]
        print("   x(r0) =", sp.simplify(xr), "; r0 = -1.9 ->", float(xr.subs(r0s, -1.9)), ", r0 = -0.1 ->", float(xr.subs(r0s, -0.1)), "; k333/H386-Startfenster r0 in (-1.9, -0.1) <=> alpha0/g in (1.0128, 1.4524) (K = 2/3 exakt bei 1 gegen 1, Klasse (iv)); ganzes Fenster 1 < x < 3/2 hat kappa in (-2 lam, 0).")
# Minimierung von V_tot in (r, t), Kanal {1, J_B}
Vt_ = total(Vind["{1, J_B}"]).subs({ph: rr * sp.cos(t), ch: rr * sp.sin(t)}).subs(g_, gp)
Vt_ = sp.simplify(Vt_)
print("V_tot(r, t) Kanal {1, J_B} =", sp.simplify(Vt_), "= mu2 r^2 + (alpha0 - g) r^4 + (g/2) r^4 cos^2(2t)")
print("   dV/dt =", sp.factor(sp.simplify(sp.diff(Vt_, t))), "; d2V/dt2 bei pi/4 =", sp.simplify(sp.diff(Vt_, t, 2).subs(t, sp.pi / 4)), "(> 0 fuer g > 0, r > 0: Minimum in t unabhaengig von mu2, alpha0)")
rstar = sp.solve(sp.diff(Vt_.subs(t, sp.pi / 4), rr), rr)
print("   Radial bei t = pi/4: dV/dr = 0 ->", rstar, " (nichttrivial fuer mu2 < 0, alpha0 > g); V_min =", sp.simplify(Vt_.subs(t, sp.pi / 4).subs(rr, [s for s in rstar if s != 0][0]) if [s for s in rstar if s != 0] else 0))
print("   Hesse in (r, t) bei (r*, pi/4): ", end="")
try:
    rs_ = [s for s in rstar if s != 0][0]
    Hm = sp.Matrix([[sp.diff(Vt_, rr, rr), sp.diff(Vt_, rr, t)], [sp.diff(Vt_, rr, t), sp.diff(Vt_, t, t)]]).subs(t, sp.pi / 4)
    print(sp.simplify(Hm.subs(rr, rs_)).tolist())
except Exception as e: print("n/a", e)
print("   K am Minimum = 1/(3 cos^2(pi/4)) =", sp.simplify(1 / (3 * sp.cos(sp.pi / 4)**2)), "exakt (unabhaengig von mu2, alpha0, g, solange alpha0 > g und g > 0)")
# nur V_ind ohne alpha0
print("   Nur V_ind (alpha0 = 0, mu2 beliebig): V = mu2 r^2 - g r^4 + (g/2) r^4 cos^2(2t): bei t = pi/4 gilt V = mu2 r^2 - g r^4 -> nach unten unbeschraenkt (jede Kanalsumme -g sum q^2 <= 0). Es gibt kein Gleichgewicht ohne einen positiven alpha0 > g.")
mx = max(float(sp.limit(0, t, 0)) if False else 0, 0)
# V_ind <= 0 fuer alle Kanaele
print("   Allgemein: V_ind = -g sum q^2 <= 0 in jedem Kanal; die obere Schranke von sum q^2/|z|^4 je Kanal (numerisch, 3600 Winkel):")
for nm, V in Vind.items():
    Vt2 = sp.lambdify(t, (-V / g_).subs({ph: sp.cos(t), ch: sp.sin(t)}), 'numpy'); ts = np.linspace(0, 2 * np.pi, 3600)
    vv = Vt2(ts) * np.ones_like(ts)
    print(f"      {nm}: max sum q^2/|z|^4 = {vv.max():.6f}; min = {vv.min():.6f}")
# P+ Kanal
Vt3 = total(Vind["{P+ = (1+J_B)/2} (C_HC aus r83, ein Rang-1-Projektor)"]).subs({ph: rr * sp.cos(t), ch: rr * sp.sin(t)}).subs(g_, gp)
Vt3 = sp.simplify(Vt3)
print("Kanal {P+}: V_tot(r,t) =", sp.simplify(Vt3), "; dV/dt bei pi/4:", sp.simplify(sp.diff(Vt3, t).subs(t, sp.pi / 4)), "; d2V/dt2 bei pi/4:", sp.simplify(sp.diff(Vt3, t, 2).subs(t, sp.pi / 4)), " (> 0: Minimum; 2(2a - b - c31) = 2g... siehe oben)")
# Lambda J_B-symmetrisch addiert Massenterm in {1,J_B}: Gesamtminimum
V_L, ls = Vlam([One, JB], None)
VL = sp.simplify((V_L + mu2 * N2 + a0 * N2**2).subs({ph: rr * sp.cos(t), ch: rr * sp.sin(t)}))
print("Mit J_B-symmetrischem Lambda (lC = 0) in {1, J_B}: V_tot(r,t) =", VL)
print("   dV/dt =", sp.factor(sp.simplify(sp.diff(VL, t))), "-> Stationaritaet in t bei cos 2t = 0 (45 und 135 Grad); K = 2/3 in beiden Faellen.")
print("\nFERTIG")
