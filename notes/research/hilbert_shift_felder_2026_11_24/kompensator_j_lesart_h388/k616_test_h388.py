"""H388 k616 Teil B: Welche Lesart von J (J_B = L8.C oder J_L = L8^-1 R8) traegt die ueberpruefbaren Kompensator-Aussagen des Bestands?
Aufruf: python3 k616_test_h388.py > k616_out.txt
Konstruktion (Sedenionen, L8, R8, C, J_B = L8 C, G) wie ../z2_frame_tausch_h386/k614_test_h386.py:
(a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)); e8 = Einheit Nr. 8. i := L8 (Kern: e0 -> e8). T := C = diag(1^8,-1^8) (Konjugation des Faktors C).
Dritte Lesart (nur Zusatz, r42/r43): J_ch = i L_{e7} = L8 . LB[7].
Doppel-Traeger: (S) die 16-dim. Sedenionen = C (x) O; (D) das Frame-Doublet F=[E|B] (3x2) bzw. z=E+iB in C^3; (K) der Kern span{e0,e8} als Doublet-Ebene (r51.1(c): Frame-Ebene = Ebene des Photon-Kerns).
Fortsetzung von J_L auf (D): Einschraenkung auf den Kern (K) = Einheit (keine andere natuerliche Fortsetzung, siehe Ausgabe).
Urteil je Aussage: 'nur J_B', 'nur J_L', 'beide', 'keins' mit Restnormen (Schwelle 1e-9)."""
import numpy as np
nrm = np.linalg.norm
N = 16; KER = [0, 8]; DIR = [i for i in range(N) if i not in KER]
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N); I = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
G = -0.5 * L8 - R8
C16 = np.diag([1.0] * 8 + [-1.0] * 8)   # T (Zeitumkehr) = Konjugation des C-Faktors
JB = L8 @ C16
JL = np.linalg.inv(L8) @ R8
Jch = L8 @ LB[7]
TOL = 1e-9
print("Konstruktion: L8^2+1: %.1e; [L8,R8]: %.1e; J_B^2-1: %.1e; J_L^2-1: %.1e; J_B symmetrisch: %.1e; J_L symmetrisch: %.1e" % (
    nrm(L8 @ L8 + I), nrm(L8 @ R8 - R8 @ L8), nrm(JB @ JB - I), nrm(JL @ JL - I), nrm(JB - JB.T), nrm(JL - JL.T)))
print("Kernbloecke (Basis e0,e8): J_B =", np.round(JB[np.ix_(KER, KER)], 12).tolist(), "; J_L =", np.round(JL[np.ix_(KER, KER)], 12).tolist(), "; G =", np.round(G[np.ix_(KER, KER)], 12).tolist())
def eig_counts(M):
    w = np.linalg.eigvalsh((M + M.T) / 2); return int(np.sum(w > .5)), int(np.sum(w < -.5))
print("Eigenwerte (+1,-1) auf S: J_B", eig_counts(JB), " J_L", eig_counts(JL))

rows = []   # (Stelle, Aussage, Traeger, resB, resL, Urteil, Hinweis)
def verdict(rB, rL):
    b, l = rB < TOL, rL < TOL
    return "beide" if b and l else ("nur J_B" if b else ("nur J_L" if l else "keins"))
def rec(stelle, text, traeger, rB, rL, note=""):
    v = verdict(rB, rL)
    rows.append((stelle, text, traeger, rB, rL, v, note))
    print(f"[{stelle}] {text} | Traeger {traeger}\n      Rest J_B {rB:.2e} | Rest J_L {rL:.2e} -> {v}" + (f"  ({note})" if note else ""))
def na(stelle, text, traeger, note):
    rows.append((stelle, text, traeger, None, None, "nicht anwendbar", note))
    print(f"[{stelle}] {text} | Traeger {traeger}\n      nicht anwendbar: {note}")

rng = np.random.default_rng(616)
# ---------- Hilfsgroessen fuer das Doublet ----------
def Jc3(z):  return 1j * np.conj(z)                  # J_B z = i zbar (r02.3), z in C^3
def doublet(E_, B_): return np.column_stack([E_, B_])
sx = np.array([[0, 1], [1, 0.]]); sz = np.diag([1., -1.]); sy = np.array([[0, -1], [1, 0.]])  # sy: Drehung um 90 Grad R_{pi/2}
Rot = lambda a: np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
Kb = lambda M: M[np.ix_(KER, KER)]            # Kernblock (Doublet-Ebene (K)): Basis (e0, e8) ~ (1, i)
CBk, CLk = (np.eye(2) + Kb(JB)) / 2, (np.eye(2) + Kb(JL)) / 2
print("\nKern als Doublet-Ebene: C_B|Kern =", np.round(CBk, 12).tolist(), "(= C_HC = 1/2[[1,1],[1,1]]); C_L|Kern =", np.round(CLk, 12).tolist(), "(= Einheit)")
print("Verifikation Doublet-Abbildung: J_B|Kern = sigma_x:", nrm(Kb(JB) - sx) < 1e-12, "; T|Kern = sigma_z:", nrm(Kb(C16) - sz) < 1e-12, "; L8|Kern = R_{pi/2}-Drehung (i):", nrm(Kb(L8) - np.array([[0, -1], [1, 0.]])) < 1e-12)
print("\n=================== Teil B: Aussagen ===================")

# ---- A. Algebraische Eigenschaften von J (S) ----
rec("v480-r04.1", "J linear (komplex-linear bzgl. i := L8), unitaer, J^2 = 1, J* = J", "S",
    max(nrm(JB @ L8 - L8 @ JB), nrm(JB @ JB - I), nrm(JB - JB.T)), max(nrm(JL @ L8 - L8 @ JL), nrm(JL @ JL - I), nrm(JL - JL.T)),
    "J_B antikommutiert mit L8 (antilinear); v480-r04.1 setzt 'linear' ausdruecklich")
rec("v490-r02.3/r03.1/r04.1, v410, v4100-r16.1", "J antilinear: {J,i} = 0; J R_alpha J^-1 = R_{-alpha}", "S (i := L8)",
    nrm(JB @ L8 + L8 @ JB), nrm(JL @ L8 + L8 @ JL))
a = 0.7; Ra = np.cos(a) * I + np.sin(a) * L8
rec("v490-r04.1", "J_B R_alpha = R_{-alpha} J_B (Reflexion/Drehung in O(2))", "S (R_alpha = e^{alpha L8})",
    nrm(JB @ Ra @ np.linalg.inv(JB) - np.linalg.inv(Ra)), nrm(JL @ Ra @ np.linalg.inv(JL) - np.linalg.inv(Ra)))
CB, AB = (I + JB) / 2, (I - JB) / 2; CL, AL = (I + JL) / 2, (I - JL) / 2
rec("v490-r03.1 (a)", "C + A = 1, C^2 = C, CA = 0, |Cf|^2 + |Af|^2 = |f|^2, Re<Cf,Af> = 0", "S",
    max(nrm(CB @ CB - CB), nrm(CB @ AB), nrm(CB + AB - I), nrm(CB.T @ AB)), max(nrm(CL @ CL - CL), nrm(CL @ AL), nrm(CL + AL - I), nrm(CL.T @ AL)), "gilt fuer jede orthogonale symmetrische Involution")
rec("v490-r03.1 (b)", "A(f) = -i C(i f), ran A = i ran C (die Ports sind i-Bilder voneinander)", "S (i := L8)",
    nrm(AB - (-L8 @ CB @ L8)), nrm(AL - (-L8 @ CL @ L8)))
rec("v490-r28, r83.2(c); v4100-r70.1(d); r51(d)", "i (= z->iz, Tachyon-Abbildung D) tauscht die Ports: D C D^-1 = A; J_B laesst die Ports fest", "S",
    nrm(L8 @ CB @ np.linalg.inv(L8) - AB), nrm(L8 @ CL @ np.linalg.inv(L8) - AL), "r28: 'J_B fixes ports, z->iz exchanges'")
rec("v490-r51(d), r30 Register", "T = C16 tauscht Kompensator- und Partner-Port (T J T^-1 = -J; Ladungskonjugation)", "S",
    nrm(C16 @ JB @ C16 + JB), nrm(C16 @ JL @ C16 + JL), "r30: J_B = R_{pi/2} o T")
rec("v490-r51(d), r30 Register", "J_B = R o T mit R = i = L8, T = Konjugation (J_B = L8 C16)", "S", nrm(JB - L8 @ C16), nrm(JL - L8 @ C16))
# ---- B. Eigenstrahlen r16.1 ----
def ray_residual(M, trials=500):
    worst = 0.0
    for _ in range(trials):
        psi = rng.normal(size=16); psi[8:] = 0; psi[:8] = rng.normal(size=8); psi /= nrm(psi)   # T-reeller Zustand (C16 psi = psi)
        v = M @ psi; Pm = np.column_stack([psi, L8 @ psi]); coef = np.linalg.lstsq(Pm, v, rcond=None)[0]
        worst = max(worst, nrm(v - Pm @ coef))
    return worst
rec("v4100-r16.1", "T und J_B haben dieselben Eigenstrahlen (reelle Zustaende bis auf Phase, Ueberlapp 1) auf C (x) O", "S (T-reelle Zustaende; Strahl = span{psi, L8 psi})", ray_residual(JB), ray_residual(JL), "max Abstand von J psi zum Strahl, 500 Faelle")
# ---- C. Doublet-Aussagen ----
def stokes(F):
    Gm = F.T @ F; u = np.trace(Gm) / 2; s = Gm[0, 0] - Gm[1, 1] + 2j * Gm[0, 1]
    return Gm, u, s
res = {"CB_en": 0.0, "CL_en": 0.0, "pB": 0.0, "pL": 0.0, "axB": 0.0, "axL": 0.0, "reB": 0.0, "reL": 0.0, "b1B": 0.0, "b1L": 0.0, "prB": 0.0, "prL": 0.0, "zB": 0.0, "zL": 0.0, "sB": 0.0, "sL": 0.0}
for _ in range(2000):
    E_, B_ = rng.normal(size=3), rng.normal(size=3); F = doublet(E_, B_); Gm, u, s = stokes(F); z = E_ + 1j * B_
    # r04.3, r70.2(a): Energie im Kompensator-Port tr(G C) = u + E.B ; |F C|^2
    res["CB_en"] = max(res["CB_en"], abs(np.trace(Gm @ CBk) - (u + E_ @ B_))); res["CL_en"] = max(res["CL_en"], abs(np.trace(Gm @ CLk) - (u + E_ @ B_)))
    # r23.2/r70.2(b): Bild hat E' = B'
    FB, FL = F @ CBk, F @ CLk
    res["pB"] = max(res["pB"], nrm(FB[:, 0] - FB[:, 1])); res["pL"] = max(res["pL"], nrm(FL[:, 0] - FL[:, 1]))
    # r02.4/r03.2: Re s des Ausgangs = 0
    sB = stokes(FB)[2]; sL = stokes(FL)[2]; res["reB"] = max(res["reB"], abs(sB.real)); res["reL"] = max(res["reL"], abs(sL.real))
    # r04.2(b): J_B spiegelt b1 = Re s/2u (E<->B): b1 -> -b1
    FBs = F @ Kb(JB); s2 = stokes(FBs)[2]; u2 = stokes(FBs)[1]; FLs = F @ Kb(JL); s3 = stokes(FLs)[2]
    res["b1B"] = max(res["b1B"], abs(s2.real / (2 * u2) + s.real / (2 * u))); res["b1L"] = max(res["b1L"], abs(s3.real / (2 * u) + s.real / (2 * u)))
    # r03.4: z x J z = 2 E x B ; z . J z = 2 i u   (J_B z = i zbar; Fortsetzung J_L: z -> z)
    zB = Jc3(z); zL = z.copy()
    res["zB"] = max(res["zB"], nrm(np.cross(z, zB) - 2 * np.cross(E_, B_)), abs(z @ zB - 2j * u)); res["zL"] = max(res["zL"], nrm(np.cross(z, zL) - 2 * np.cross(E_, B_)), abs(z @ zL - 2j * u))
rec("v490-r04.3; v4100-r70.2(a)", "Energie im Kompensator-Port = tr(G C) = u + E.B", "D (Doublet; J_L fortgesetzt = Kern-Einschraenkung = Einheit)", res["CB_en"], res["CL_en"], "2000 Zufallsfelder")
rec("v4100-r23.2, r70.2(b), r24.(c)", "Bild unter C hat E' = B' (Kompensator-Achse, |b| = 1, auch fuer Nullfelder); richtet jeden Strang auf |c> aus", "D", res["pB"], res["pL"])
rec("v490-r02.4/r03.2(a)", "Re s des Kompensator-Bildes = 0 (kein Nullfeld; Dyon s = +-(i/2)|E0|^2)", "D", res["reB"], res["reL"])
rec("v490-r04.2(b), v4100-r16.2(a)", "J_B spiegelt b1 = Re s/2u (E <-> B)", "D", res["b1B"], res["b1L"], "J_L-Fortsetzung = Einheit spiegelt nichts")
rec("prop:compensator (10_sphaera:413), v490-r03.4", "z x J z = 2 E x B (orthogonal zu E und B), z . J z = 2 i u (Energiedichte)", "D (z = E + iB in C^3)", res["zB"], res["zL"], "J_B z = i zbar explizit in der Stelle; J_L-Fortsetzung: z x z = 0")
# Dyon (r03.2a)
E0 = rng.normal(size=3); FQ = doublet(E0, 0 * E0); FD = FQ @ CBk; sD = stokes(FD)[2]
print(f"   r03.2(a) Dyon: s(C f) fuer statisches E0: s = {np.round(sD, 12)}, erwartet i|E0|^2/2 = {np.round(1j * (E0 @ E0) / 2, 12)} (J_B); mit J_L (Einheit): s = {np.round(stokes(FQ @ CLk)[2], 6)}")
# r28.1 / r83.5(c): Messgeraet: Kohaerenzfaktor D = tr(rho_dev W), rho_dev = reines magnetisches Feld (b_S = -1) = |1><1|
rho_dev = np.diag([0., 1.])
rec("v490-r28.1(a), v4100-r83.5(c)", "Tachyon (rein magnetisch, b_S=-1) als Messgeraet: Kohaerenzfaktor D = tr(rho_dev W) = 0 wenn W = J", "K (Qubit der Ports)", abs(np.trace(rho_dev @ Kb(JB))), abs(np.trace(rho_dev @ Kb(JL))), "J_L|Kern = 1: D = 1, misst nicht")
# r10 / r27: ein Viertelturn, dann Kompensation leert den Port: C R_{pi/2} u = 0 (u im Bild von C); C_T R_a C_T = cos a C
u0 = np.array([1., 1.]) / np.sqrt(2)
rec("v490-r10, r83.2(b) (r27.1)", "C R_{pi/2} u = 0 fuer u im Bild von C (Viertelturn leert den Kompensator-Port); C R_a C = cos a C", "K",
    max(nrm(CBk @ Rot(np.pi / 2) @ u0), nrm(CBk @ Rot(0.7) @ CBk - np.cos(0.7) * CBk)), max(nrm(CLk @ Rot(np.pi / 2) @ u0), nrm(CLk @ Rot(0.7) @ CLk - np.cos(0.7) * CLk)), "(das C_T = (1+T)/2 von r83 ist J-unabhaengig)")
CT = (np.eye(2) + sz) / 2
print("   Kontrolle r83.2(b): C_T R_a C_T = cos a C_T mit C_T = (1+T)/2, T = sigma_z (kein J):", nrm(CT @ Rot(0.7) @ CT - np.cos(0.7) * CT) < 1e-12)
# r04.1 Matrixform
rec("v490-r04.1, v4100-r83 (setting), v410", "C_HC = 1/2 [[1,1],[1,1]] (Rang 1 auf der Doublet-Ebene), A = 1/2 [[1,-1],[-1,1]]", "K (Kern = Doublet-Ebene, r51.1(c))",
    nrm(CBk - 0.5 * np.ones((2, 2))), nrm(CLk - 0.5 * np.ones((2, 2))))
# ---- D. Kern-Projektion r79/H270/r82/H311 ----
Pker = np.zeros((N, N)); Pker[0, 0] = Pker[8, 8] = 1
rec("v4100-r79.1(b)", "J diagonal: +1 auf Kern span{1,e8}, -1 auf den 14 Richtungen, J^2 = 1", "S", nrm(JB - (2 * Pker - I)), nrm(JL - (2 * Pker - I)))
S_t = lambda t: __import__("scipy.linalg").linalg.expm(t * G)
rec("v4100-r79.1(b) (H247)", "[J,G] = [J,S(theta)] = [J,L(e8)] = 0", "S", max(nrm(JB @ G - G @ JB), nrm(JB @ S_t(0.9) - S_t(0.9) @ JB), nrm(JB @ L8 - L8 @ JB)), max(nrm(JL @ G - G @ JL), nrm(JL @ S_t(0.9) - S_t(0.9) @ JL), nrm(JL @ L8 - L8 @ JL)), "J_B G J_B = -G (H386)")
rk = lambda M: int(np.linalg.matrix_rank(M, tol=1e-9))
print(f"   Raenge: rank C_B = {rk(CB)}, rank A_B = {rk(AB)}; rank C_L = {rk(CL)}, rank A_L = {rk(AL)}")
rec("v4100-r79.1(c), v5-r04.2(c),(f) [H311]", "rank C = 2, rank A = 14; C = Projektion auf den Kern von H237 ('2:14')", "S", abs(rk(CB) - 2) + abs(rk(AB) - 14) + nrm(CB - Pker), abs(rk(CL) - 2) + abs(rk(AL) - 14) + nrm(CL - Pker))
rec("v4100-r82:12412 (u^2=0-Wand, nachtraeglich)", "-G^2 = 2C + 1/4 (Nachtrag: |G| = j + 1/2)", "S", nrm(-G @ G - (2 * CB + 0.25 * I)), nrm(-G @ G - (2 * CL + 0.25 * I)))
rec("12_structural_core:722 (cor:SM-spectral-realization (i)), v490-r51:6553", "Bild von C = Singlett C in O = Photon-Kern K3 (Ebene span(1,e8) bzw. span(1,e7)); C projiziert auf den Kern", "S",
    nrm(CB @ Pker - Pker) + nrm(Pker @ CB - CB @ Pker) + abs(rk(CB) - 2), nrm(CL @ Pker - Pker) + nrm(Pker @ CL - CL @ Pker) + abs(rk(CL) - 2), "J_B: Kern ist nicht Bild von C (Bild 8-dim, Kern nur zur Haelfte)")
# ---- E. Beltrami-Koeffizient (thm:hc-quasiconformal) ----
def beltrami(M):
    a_, b_, c_, d_ = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    al = (a_ + d_) / 2 + 1j * (c_ - b_) / 2; be = (a_ - d_) / 2 + 1j * (c_ + b_) / 2
    return be, al
bx = 0.5494056  # beta_sym (Zaehlpostulat)
mu_soll = bx ** 2
for nm, M in (("C_B|Kern", CBk), ("C_L|Kern", CLk)):
    be, al = beltrami(M); mu = abs(be / al) if abs(al) > 0 else float("inf"); Kd = (1 + mu) / (1 - mu) if mu < 1 else float("inf")
    print(f"   Beltrami {nm}: f = alpha z + beta zbar, |mu| = {mu:.6f}, Dilatation K = {Kd}")
muB = abs(beltrami(CBk)[0] / beltrami(CBk)[1]); muL = abs(beltrami(CLk)[0] / beltrami(CLk)[1])
rec("v470 20:65 (thm:hc-quasiconformal)", "C ist quasikonform mit Beltrami-Koeffizient mu = b_sym^2 = 0.30186 (K = gamma_L = 1.8644)", "K (Kern als C, i = L8)", abs(muB - mu_soll), abs(muL - mu_soll), "J_B: |mu| = 1 (K = unendlich); J_L: mu = 0 (K = 1)")
# ---- F. J-unabhaengige / reine Involutionsaussagen ----
f = rng.normal(size=16); fm = AB @ f
rec("12_structural_core (J^2=id, C(x)=1/2(x+Jx), C^2=C, HC-idempotence, Jf=-f => Cf=0), 15:3462 (prop:functional-hc-annihilation), 26:82 (frame-balancing tool)",
    "J^2 = 1; C idempotent; C(Jf = -f) = 0; C X = X^+ (J-gerader Anteil)", "S",
    max(nrm(JB @ JB - I), nrm(CB @ CB - CB), nrm(CB @ fm), nrm(CB @ f - (f + JB @ f) / 2)), max(nrm(JL @ JL - I), nrm(CL @ CL - CL), nrm(CL @ (AL @ f)), nrm(CL @ f - (f + JL @ f) / 2)), "nur Involution benoetigt")
# thm:lorentz: J: z^- -> -z^-  (linear, Vorzeichenumkehr der Rahmenkoordinate)
for nm, M in (("J_B", JB), ("J_L", JL)):
    blk = M[np.ix_([1, 9], [1, 9])]
    print(f"   thm:lorentz-Test {nm}: Block auf span(e1,e9) (z^- in den Richtungen) = {np.round(blk, 12).tolist()}")
rec("v470 10:240-270 (thm:lorentz), 10:1348 (light-equil)", "J: z^- -> -z^- (linear, -1 auf der z^--Ebene, +1 auf dem Photon-Kern z^- = 0)", "S (z^- ~ span(e1,e9) in den 14 Richtungen)",
    nrm(JB[np.ix_([1, 9], [1, 9])] + np.eye(2)) + nrm(Kb(JB) - np.eye(2)), nrm(JL[np.ix_([1, 9], [1, 9])] + np.eye(2)) + nrm(Kb(JL) - np.eye(2)), "Traegerzuordnung z^- <-> Richtungsebene ist eine Annahme")
# ---- G. dritte Lesart (r42/r43): J = i L_{e7} auf dem abstrakten C (x) O = O + iO (i kommutiert mit L_{e7}) ----
# In den Sedenionen kommutiert L8 nicht mit L_{e7} (L8 L7 ist dort keine Involution); die Stelle meint das skalare i des Faktors C.
O8 = LB[7][:8, :8]                      # Linksmultiplikation mit e7 auf O (erste 8 Koordinaten)
Ri = np.kron(np.array([[0, -1], [1, 0.]]), np.eye(8))      # i (skalar), x + i y = (x,y)
Tco = np.kron(sz, np.eye(8))                                 # T = Konjugation des C-Faktors
JBco = np.kron(sx, np.eye(8))                                # J_B = i . T = swap(x,y) auf C (x) O (r51: J_B = R o T)
Jch = Ri @ np.kron(np.eye(2), O8)                            # J = i L_{e7}
Pc = (np.eye(16) + Jch) / 2
print("   C(x)O abstrakt: i T = J_B:", nrm(Ri @ Tco - JBco) < 1e-12, "; J_B^2-1: %.1e; J_ch^2-1: %.1e; J_ch symmetrisch: %.1e; Eigenwerte (+1,-1) J_ch: %s; J_B: %s" % (nrm(JBco @ JBco - np.eye(16)), nrm(Jch @ Jch - np.eye(16)), nrm(Jch - Jch.T), eig_counts(Jch), eig_counts(JBco)))
print("   J_ch linear (kommutiert mit i): Rest %.1e; J_B antilinear: Rest %.1e; T J_ch T + J_ch: %.1e (T tauscht Bild und Kern); T J_B T + J_B: %.1e; rank C_ch = %d; J_ch == J_B: %s" % (
    nrm(Jch @ Ri - Ri @ Jch), nrm(JBco @ Ri + Ri @ JBco), nrm(Tco @ Jch @ Tco + Jch), nrm(Tco @ JBco @ Tco + JBco), rk(Pc), nrm(Jch - JBco) < 1e-9))
print("   Vergleich der drei Lesarten (Signatur): J_B: Involution, antilinear, Rang C = 8, T J T = -J | J_L: Involution, linear, Rang C = 2, T J T = %+d J | J_ch: Involution, linear, Rang C = 8, T J T = -J" % (1 if nrm(C16 @ JL @ C16 - JL) < 1e-9 else -1))
Vk = np.block([[np.eye(8), np.zeros((8, 8))], [np.zeros((8, 8)), np.diag([1.] + [-1.] * 7)]])
print("   Sedenion-Zusatz: J_B(S) = V J_B(CxO) V^-1 mit V = 1 (+) K (K = Konjugation von O):", nrm(JB - Vk @ JBco @ Vk.T) < 1e-9, "(J_B der Sedenionen und das abstrakte J_B auf C (x) O sind orthogonal aehnlich)")
rows.append(("v490-r42/r43/r51(d); v5/v490 r81:10166 (U(1)_J)", "J = i L_{e7} (aeusseres mal inneres Einheit), C_ch = 1/2(1 + J) Chiralitaetsprojektor, Rang 8, Bild = linkshaendige Zustaende", "C (x) O (abstrakt)", None, None, "dritte Lesart", "J_ch ist weder J_B (linear statt antilinear) noch L8^-1 R8 (Rang 8 statt 2, T J T = -J)"))
print("[v490-r42/r43/r51(d)] J = i L_{e7} -> eigene dritte Lesart J_ch (weder J_B noch J_L), siehe Signatur oben")
# ---- H. nicht anwendbar ----
na("v470 10:386 (thm:unitary-equiv)", "J (Boost) vermittelt K1 <-> K2; K3 = C(K1) im eindeutigen J-invarianten Unterraum", "Hardy-Raum / L^2(Q+\\A_1)", "unendlichdimensionaler Traeger, in der Stelle keine Matrix; weder J_B noch J_L dort definiert; eine natuerliche Fortsetzung wird nicht angegeben")
na("v4100-r30.10 (H115)", "J S = -S fuer die geschlossenen Zustaende der Generationskopplung, daher C S = 0; Rang 0", "Einbettung S der Generationskopplung (r30)", "Einbettung S ist nur in der Stelle beschrieben (Skript llm/k...), nicht im Repo-Skript rekonstruiert; J ist laut r30-Register J_B = R_{pi/2} o T")
na("v470 12:278 (prop:tensorial-intertwining-m), 12:614 (thm:hc-spectral-projector), 10:2038-2290 (M_16)", "M J = J M, M C = C M; C = spektraler Projektor von M", "M_16 (16x16 Kompensator-Matrix)", "M_16 ist nirgends explizit; die Aussagen benoetigen nur J^2 = 1; beide Lesarten erfuellen sie, wenn M mit J vertauscht (keine Rechnung moeglich)")
na("v470 13:1-298, 15:1163-2032 (lokaler HC, Bombe-Menue), 16:323", "C = 1/2(id + J) 'lokaler Phasen-Synchronisierer'/ 'minimaler lokaler Re-Phasierer'", "abstrakter Menue-Raum", "keine Matrix, keine Zahl; keine pruefbare Aussage")

# ---------------- Zusammenfassung ----------------
print("\n=== Zusammenfassung Teil B ===")
from collections import Counter
cnt = Counter(r[5] for r in rows)
print(dict(cnt))
for r in rows:
    print(f"{r[5]:15s} | {r[0]}")
print("\nFERTIG")
