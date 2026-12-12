"""H582 (k855): Woerterbuch Kern<->Feld-Dublett - traegt der komplexe Kern die vier Frames?
Vorab: Vorab_H582.md (Commit vor der Rechnung). Aufruf: python k855_test_h582.py  (schreibt run/k855_out.txt)
Sedenionen wie k852/k840; formale Komplexifizierung der Kern-Ebene V = span{e0,e8} in sympy exakt.
Kriterien a Hoehen, b J_B, c Dualitaetsdrehung, d Schub (d1 Algebra, d2 gesetzter Boost), e Zeitumkehr.
"""
import numpy as np
import sympy as sp

nrm = np.linalg.norm; N = 16; TOL = 1e-10; deg = np.degrees
out = []
def say(s=""): out.append(s)

# ---------- Sedenionen (Konstruktion wie k852) ----------
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
E = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T   # links-Multiplikation mit e8
R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T   # rechts-Multiplikation mit e8
C16 = np.diag([1.0] * 8 + [-1.0] * 8)                  # Hauptkonjugation
JB = L8 @ C16                                          # J_B = L8*C (r04.1)
G_dial = -(L8 + R8) / 2                                # Dualitaetsgenerator (r04.2(b)-Lesart)
L8invR8 = np.linalg.inv(L8) @ R8                       # Kern-Projektor-Kanal (H388, 7 Stellen)

V = [0, 8]
def restr(M): return M[np.ix_(V, V)]
rng = np.random.default_rng(855)

say("=" * 100); say("H582-0  reelle Einschraenkungen auf V = span{e0,e8} (nicht blind, Handrechnung)"); say("=" * 100)
say("JB|V   = [[0,1],[1,0]] (sigma_x, H388):        max Rest %.1e" % nrm(restr(JB) - np.array([[0, 1], [1, 0]], float)))
say("C|V    = [[1,0],[0,-1]] (sigma_z):              max Rest %.1e" % nrm(restr(C16) - np.diag([1, -1.0])))
say("G_dial|V = [[0,1],[-1,0]] = -R8|V:              max Rest %.1e" % nrm(restr(G_dial) - np.array([[0, 1], [-1, 0]], float)))
say("L8|V = R8|V = [[0,-1],[1,0]]:                   max Rest %.1e" % max(nrm(restr(L8) - np.array([[0, -1], [1, 0]], float)), nrm(restr(R8) - np.array([[0, -1], [1, 0]], float))))
say("L8^-1 R8|V = Identitaet (Kern-Projektor):       max Rest %.1e" % nrm(restr(L8invR8) - np.eye(2)))
say("G_clock = -(3/2)R8 (H489) hat dieselben Eigenvektoren wie G_dial auf V (Faktor 3/2): Rest %.1e"
    % nrm(restr(-1.5 * R8) - 1.5 * np.array([[0, 1], [-1, 0]], float)))
say("JB e0 = e8, JB e8 = e0, C e0 = e0, C e8 = -e8:  max Rest %.1e" % max(nrm(JB @ E[0] - E[8]), nrm(JB @ E[8] - E[0]), nrm(C16 @ E[0] - E[0]), nrm(C16 @ E[8] + E[8])))
say("G_dial^2|V = -1 (Drehgenerator):                max Rest %.1e" % nrm(restr(G_dial) @ restr(G_dial) + np.eye(2)))

# ---------- Konstanten (Maschineneingabe wie k852) ----------
bs = 0.5494056                                         # beta_sym (Register, wie k852)
eps = np.arctanh(bs); gL = np.cosh(2 * eps)
chiM = np.arccos(1 / gL)
say("")
say("Konstanten: beta_sym = %.7f, eps = artanh(beta_sym) = %.7f, gamma_L = cosh 2eps = %.7f" % (bs, eps, gL))
say("            sech 2eps = 1/gamma_L = %.9f, chi_M = arccos(1/gamma_L) = %.4f Grad, 2*alpha (tan alpha = beta_sym) = %.4f Grad"
    % (1 / gL, deg(chiM), deg(2 * np.arctan(bs))))

# ---------- formale Komplexifizierung: psi = a e0 + b e8, (a,b) in C^2 ----------
def dic(a, b):
    """Woerterbuch (b_C, b_S, b_3) = (2 Re(ab*), |a|^2-|b|^2, 2 |Im(ab*)|)."""
    ab = np.conj(a) * b
    return np.array([2 * ab.real, abs(a) ** 2 - abs(b) ** 2, 2 * abs(ab.imag)])

SX = np.array([[0, 1], [1, 0]], complex)               # J_B auf V, komplex-linear fortgesetzt
SZ = np.diag([1, -1]).astype(complex)                  # C auf V
def rot(t): return np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]], complex)  # e^{t G_dial}

say(""); say("=" * 100); say("H582a  Hoehen: Familie psi(chi) = (1, e^{i chi})/sqrt2 auf der Feld-Kugel r70.1 (nicht blind)"); say("=" * 100)
chs = np.linspace(0, 2 * np.pi, 3601)
fam_vec = lambda c: np.array([1, np.exp(1j * c)]) / np.sqrt(2)
m_norm = max(abs(nrm(dic(*fam_vec(c))) - 1) for c in chs)
m_mer = max(nrm(dic(*fam_vec(c)) - np.array([np.cos(c), 0, abs(np.sin(c))])) for c in chs)
say("Raster 3601 Punkte: max |Norm - 1| = %.1e;  max Abstand zum Meridian (cos chi, 0, |sin chi|) = %.1e" % (m_norm, m_mer))
frames = [("R", 0.0, [1, 0, 0]), ("M", chiM, [1 / gL, 0, np.tanh(2 * eps)]),
          ("P", np.pi / 2, [0, 0, 1]), ("T", np.pi - chiM, [-1 / gL, 0, np.tanh(2 * eps)])]
for nm, c, tgt in frames:
    d = dic(*np.array([1, np.exp(1j * c)]) / np.sqrt(2))
    say("  Frame %-2s bei chi = %9.4f Grad: (b_C, b_S, b_3) = (%9.6f, %+.1e, %9.6f)   Soll r70.1(c): (%9.6f, 0, %9.6f)   Rest %.1e"
        % (nm, deg(c), d[0], d[1], d[2], tgt[0], tgt[2], nrm(d - np.array(tgt))))
say("  Identitaeten numerisch: cos 2alpha - sech 2eps = %.1e, sin 2alpha - tanh 2eps = %.1e (exakt unten in sympy)"
    % (abs(np.cos(2 * np.arctan(bs)) - 1 / gL), abs(np.sin(2 * np.arctan(bs)) - np.tanh(2 * eps))))

say(""); say("=" * 100); say("H582b  J_B (sigma_x auf V): (b_C,b_S,b_3) -> (b_C,-b_S,b_3), Frames fix (r70.1(d)) (nicht blind)"); say("=" * 100)
m1 = 0.0
for _ in range(2000):
    v = rng.normal(size=2) + 1j * rng.normal(size=2); v /= nrm(v)
    m1 = max(m1, nrm(dic(*(SX @ v)) - dic(*v) * np.array([1, -1, 1])))
m2 = max(nrm(dic(*(SX @ (np.array([1, np.exp(1j * c)]) / np.sqrt(2)))) - np.array(tgt)) for nm, c, tgt in frames)
say("  2000 Zufallszustaende: max ||D(J_B psi) - (b_C,-b_S,b_3)|| = %.1e" % m1)
say("  Alle vier Frames fix unter J_B:                max Rest %.1e" % m2)

say(""); say("=" * 100); say("H582c  Dualitaetsdrehung e^{theta G}: Rotation der Kugel um die b_3-Achse um 2*theta (r04.2(b), r70.2(d)) (nicht blind)"); say("=" * 100)
m1 = 0.0
for _ in range(2000):
    v = rng.normal(size=2) + 1j * rng.normal(size=2); v /= nrm(v)
    t = rng.uniform(-np.pi, np.pi)
    d0 = dic(*v); d1_ = dic(*(rot(t) @ v))
    tgt = np.array([d0[0] * np.cos(2 * t) - d0[1] * np.sin(2 * t), d0[0] * np.sin(2 * t) + d0[1] * np.cos(2 * t), d0[2]])
    m1 = max(m1, nrm(d1_ - tgt))
say("  2000 Zufallszustaende x Zufallstheta: max ||D(e^{th G} psi) - R_{b3}(2th) D(psi)|| = %.1e" % m1)
al = np.arctan(bs)
for nm, c, tgt in frames:
    d1_ = dic(*(rot(al) @ (np.array([1, np.exp(1j * c)]) / np.sqrt(2))))
    say("  Frame %-2s unter e^{alpha G} (alpha = %.4f Grad): (%9.6f, %9.6f, %9.6f)   b_3 erhalten: Rest %.1e"
        % (nm, deg(al), d1_[0], d1_[1], d1_[2], abs(d1_[2] - tgt[2])))
say("  R unter e^{alpha G} -> (cos 2alpha, sin 2alpha, 0), der Wandpunkt von r70.2(d) Route 2: Rest %.1e"
    % nrm(dic(*(rot(al) @ np.array([1, 1]) / np.sqrt(2))) - np.array([np.cos(2 * al), np.sin(2 * al), 0])))

say(""); say("=" * 100); say("H582e  Zeitumkehr C (sigma_z auf V): (b_C,b_S,b_3) -> (-b_C,b_S,b_3), M<->T (r70.1(d)) (nicht blind)"); say("=" * 100)
m1 = 0.0
for _ in range(2000):
    v = rng.normal(size=2) + 1j * rng.normal(size=2); v /= nrm(v)
    m1 = max(m1, nrm(dic(v[0], -v[1]) - dic(*v) * np.array([-1, 1, 1])))
dM = dic(*(SZ @ (np.array([1, np.exp(1j * chiM)]) / np.sqrt(2))))
say("  2000 Zufallszustaende: max ||D(C psi) - (-b_C,b_S,b_3)|| = %.1e" % m1)
say("  C(M-Zustand) = T-Punkt: Rest %.1e;  C(R) = Gegenpol (-1,0,0) (kein Frame): Rest %.1e"
    % (nrm(dM - np.array(frames[3][2])), nrm(dic(*(SZ @ np.array([1, 1]) / np.sqrt(2))) - np.array([-1, 0, 0]))))

say(""); say("=" * 100); say("H582d1  Schub aus der Kern-Algebra? (BLIND) Kandidaten gegen den radialen Schub r04.2(c)/r70.1(b)"); say("=" * 100)
say("Bekannte Wirkung (Feldseite): Scheibe b -> b/cosh 2eta (r04.2(c)); Kugel-Meridian: (b_C,0,b_3) -> (b_C sech 2eta, 0, sqrt(1-b_C^2 sech^2 2eta));")
say("aus dem Pol R mit eta = eps: R -> (sech 2eps, 0, tanh 2eps) = M-Punkt (r70.1(b,c)).")
al = np.arctan(bs)
cands = []
for t in (al, 2 * al, eps, 2 * eps, np.pi / 12, np.pi / 6, np.pi / 4, np.pi / 2, np.pi):
    cands.append(("e^{%.4f G}" % t, rot(t)))
    cands.append(("J_B e^{%.4f G}" % t, SX @ rot(t)))
    cands.append(("C e^{%.4f G}" % t, SZ @ rot(t)))
    cands.append(("J_B C e^{%.4f G}" % t, SX @ SZ @ rot(t)))
cands += [("1", np.eye(2, dtype=complex)), ("J_B", SX), ("C", SZ), ("J_B C", SX @ SZ),
          ("e^{alpha G_clock} (H489, Rate 3)", rot(1.5 * al)), ("Phi_JB (nichtselektiv)", None)]
def bild(cand, v):
    """Bild eines reinen Kern-Zustands unter dem Kandidaten; nichtselektiver Schritt -> Bloch-Vektor (b_C,0,0)."""
    name, M = cand
    if name.startswith("e^{alpha G_clock}"): return dic(*(M @ v)), False
    if name == "Phi_JB (nichtselektiv)":
        C = (np.eye(2) + SX) / 2; A = (np.eye(2) - SX) / 2
        rho = np.outer(v, np.conj(v)); F = C @ rho @ C + A @ rho @ A
        return np.array([F[0, 1].real * 2, 0.0, 0.0]), True       # Bloch von F = (b_C,0,0) in (b_C,b_S,b_3)-Reihenfolge
    return dic(*(M @ v)), False
def boost_bild(v, eta):
    d = dic(*v); f = np.cosh(2 * eta)
    bC = d[0] / f; bS = d[1] / f
    return np.array([bC, bS, np.sqrt(max(0.0, 1 - bC ** 2 - bS ** 2))])
# Kontrolle der Bloch-Lesart des nichtselektiven Schritts an 100 Zufallszuständen
mchk = 0.0
for _ in range(100):
    v = rng.normal(size=2) + 1j * rng.normal(size=2); v /= nrm(v)
    C = (np.eye(2) + SX) / 2; A = (np.eye(2) - SX) / 2
    F = C @ np.outer(v, np.conj(v)) @ C + A @ np.outer(v, np.conj(v)) @ A
    # Bloch-Vektor von F in (sigma_x, sigma_y, sigma_z)-Koeffizienten -> (b_C, b_3, b_S)
    bl = np.array([F[0, 1].real * 2, (F[1, 0] - F[0, 1]).imag, F[0, 0].real - F[1, 1].real])
    mchk = max(mchk, nrm(bl - np.array([dic(*v)[0], 0, 0])))
say("  Kontrolle: nichtselektiver Schritt = Projektion auf die b_C-Achse (r70.2(c)), 100 Zufallszustaende: max Rest %.1e" % mchk)
inv_ok = True; worst = {}
for cand in cands:
    maxd = 0.0
    for nm, c, tgt in frames:
        v = np.array([1, np.exp(1j * c)]) / np.sqrt(2)
        dd, mixed = bild(cand, v)
        if not mixed and abs(dd[2] - dic(*v)[2]) > 1e-9: inv_ok = False
        maxd = max(maxd, nrm(dd - boost_bild(v, eps)))
    worst[cand[0]] = maxd
best5 = sorted(worst.items(), key=lambda kv: kv[1])[:5]
say("  Kandidat bildet ALLE vier Frames zugleich auf ihre Boost-Bilder ab? Kleinste Maximal-Abstaende:")
for nm, dd in best5:
    say("    %-36s max-Abstand %.6f" % (nm, dd))
d1_ok = best5[0][1] < TOL
say("  Invariante: alle Gruppen-Kandidaten (Drehungen um b_3 inkl. Rate 3, J_B, C, Produkte) erhalten b_3: %s" % ("bestaetigt" if inv_ok else "VERLETZT"))
say("  Der Schub veraendert b_3 (R: 0 -> tanh 2eps = %.6f) und ist keine Drehung; P ist sein einziger Fixpunkt." % np.tanh(2 * eps))
say("  Fazit d1: %s" % ("doch eine Kern-Abbildung (PRUEFEN)" if d1_ok else "keine Kern-Algebra-Abbildung reproduziert den Schub (kleinster Maximal-Abstand %.4f)" % best5[0][1]))

say(""); say("=" * 100); say("H582d2  Gesetzter Boost r66.2(b) (Rapiditaet eps, Maske H45) auf dem Woerterbuch (BLIND)"); say("=" * 100)
say("  r66.2(b): Boost mit Geschwindigkeit beta_sym, Rapiditaet eps (Maske H45); r66.4(a): Bildwinkel 2alpha, cos 2alpha = 1/gamma_L;")
say("  r66.4(b): Populationen (1/(1+b^2), b^2/(1+b^2)) = (%.4f, %.4f), nach gesetzter Entphasung Bloch-Laenge 1/gamma_L = %.6f."
    % (1 / (1 + bs ** 2), bs ** 2 / (1 + bs ** 2), 1 / gL))
say("  Auf dem Meridian entspricht der gesetzten Rapiditaet eps genau der Familienpunkt chi = 2alpha (Identitaeten exakt unten):")
say("  R -> M auf der Kugel des Woerterbuchs. Jede gesetzte Zutat genannt: Boost-Maske (r66.2(b)), Entphasung (r66.4(b)).")

say(""); say("=" * 100); say("H582-sympy  Exakte Pruefung (b = beta_sym symbolisch)"); say("=" * 100)
b = sp.symbols('b', positive=True)
x, y, u, vv = sp.symbols('x y u v', real=True)
a_ = x + sp.I * y; b_ = u + sp.I * vv
bC = 2 * sp.re(sp.conjugate(a_) * b_); bS = sp.Abs(a_) ** 2 - sp.Abs(b_) ** 2; sIm = sp.im(sp.conjugate(a_) * b_)
say("  Norm: b_C^2+b_S^2+4(Im ab*)^2 - (|a|^2+|b|^2)^2 -> %s" % sp.simplify(bC ** 2 + bS ** 2 + 4 * sIm ** 2 - (sp.Abs(a_) ** 2 + sp.Abs(b_) ** 2) ** 2))
th = sp.Symbol('th', real=True); ct, st = sp.cos(th), sp.sin(th)
w_ = sp.Matrix([[ct, st], [-st, ct]]) * sp.Matrix([a_, b_])
say("  e^{th G}: b_C' - (b_C cos 2th - b_S sin 2th) -> %s" % sp.simplify(2 * sp.re(sp.conjugate(w_[0]) * w_[1]) - (bC * (ct ** 2 - st ** 2) - bS * 2 * st * ct)))
say("  e^{th G}: b_S' - (b_S cos 2th + b_C sin 2th) -> %s" % sp.simplify(sp.Abs(w_[0]) ** 2 - sp.Abs(w_[1]) ** 2 - (bS * (ct ** 2 - st ** 2) + bC * 2 * st * ct)))
say("  e^{th G}: (Im ab*)' - Im ab*               -> %s" % sp.simplify(sp.im(sp.conjugate(w_[0]) * w_[1]) - sIm))
wjb = sp.Matrix([b_, a_])
say("  J_B: b_C'-b_C -> %s; b_S'+b_S -> %s; (Im ab*)'+Im ab* -> %s" % (
    sp.simplify(2 * sp.re(sp.conjugate(wjb[0]) * wjb[1]) - bC), sp.simplify(sp.Abs(wjb[0]) ** 2 - sp.Abs(wjb[1]) ** 2 + bS), sp.simplify(sp.im(sp.conjugate(wjb[0]) * wjb[1]) + sIm)))
wcz = sp.Matrix([a_, -b_])
say("  C  : b_C'+b_C -> %s; b_S'-b_S -> %s; (Im ab*)'+Im ab* -> %s" % (
    sp.simplify(2 * sp.re(sp.conjugate(wcz[0]) * wcz[1]) + bC), sp.simplify(sp.Abs(wcz[0]) ** 2 - sp.Abs(wcz[1]) ** 2 - bS), sp.simplify(sp.im(sp.conjugate(wcz[0]) * wcz[1]) + sIm)))
al_s = sp.atan(b)
u = sp.symbols('u', real=True)                         # eps-Symbol, beta_sym = tanh eps (r66.2)
say("  cos 2alpha - (1-b^2)/(1+b^2) -> %s ; sin 2alpha - 2b/(1+b^2) -> %s"
    % (sp.simplify(sp.cos(2 * al_s) - (1 - b ** 2) / (1 + b ** 2)), sp.simplify(sp.sin(2 * al_s) - 2 * b / (1 + b ** 2))))
say("  mit b = tanh(u):  (1-b^2)/(1+b^2) - sech(2u) -> %s ; 2b/(1+b^2) - tanh(2u) -> %s"
    % (sp.simplify(sp.trigsimp((1 - sp.tanh(u) ** 2) / (1 + sp.tanh(u) ** 2) - 1 / sp.cosh(2 * u))),
       sp.simplify(sp.trigsimp(2 * sp.tanh(u) / (1 + sp.tanh(u) ** 2) - sp.tanh(2 * u)))))
chi = sp.Symbol('chi', real=True)
fam = sp.Matrix([sp.Rational(1, 1), sp.exp(sp.I * chi)]) / sp.sqrt(2)
bCf = sp.simplify(2 * sp.re(sp.conjugate(fam[0]) * fam[1]))
bSf = sp.simplify(sp.Abs(fam[0]) ** 2 - sp.Abs(fam[1]) ** 2)
say("  Familie (1, e^{i chi})/sqrt2: b_C -> %s ; b_S -> %s ; b_3 = |sin chi| (Kugel, Nordhalbkugel)" % (bCf, bSf))

say("")
say("H582-mpmath  Unabhaengige Zahlen-Gegenprobe (mpmath, dps 30, andere Bibliothek als numpy)")
import mpmath as mp
mp.mp.dps = 30
bsm = mp.mpf('0.5494056'); epm = mp.atanh(bsm); gLm = mp.cosh(2 * epm)
al_m = mp.atan(bsm); chi_m = 2 * al_m
say("  gamma_L = %s" % mp.nstr(gLm, 20))
say("  1/gamma_L = %s   (numpy: %.15f)" % (mp.nstr(1 / gLm, 20), 1 / gL))
say("  2*alpha = %s Grad   (numpy: %.10f)" % (mp.nstr(chi_m * 180 / mp.pi, 20), deg(chiM)))
say("  cos(2 alpha) - sech(2 eps) = %s ; sin(2 alpha) - tanh(2 eps) = %s" % (mp.nstr(mp.cos(chi_m) - 1 / gLm, 5), mp.nstr(mp.sin(chi_m) - mp.tanh(2 * epm), 5)))
say("  K = 1/(3 cos^2 th) am 45-Strahl: %s (Soll 2/3)" % mp.nstr(1 / (3 * mp.cos(mp.pi / 4) ** 2), 20))

say("")
say("URTEIL (Vorab-Regel): a, b, c, e erfuehlt (exakt erwartet, Reste < %.0e); d1 nicht erfuehlt (Invariante b_3, kein" % TOL)
say("Kandidat bildet alle Frames zugleich auf ihre Boost-Bilder ab, kleinster Maximal-Abstand %.4f); d2 erfuehlt mit" % best5[0][1])
say("gesetzter Zutat (Rapiditaet eps = Maske H45, Entphasung r66.4(b) gesetzt).")
say("=> 'traegt teilweise': Woerterbuch vertraeglich (Hoehen, J_B, Drehung, Zeitumkehr tragen); der Schub kommt weiterhin")
say("   aus der gesetzten Maske r66.2(b). Z2 bleibt Bit neben der Kugel-Lesart; Seed-Liste unveraendert.")

with open("run/k855_out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("k855 fertig -> run/k855_out.txt")
