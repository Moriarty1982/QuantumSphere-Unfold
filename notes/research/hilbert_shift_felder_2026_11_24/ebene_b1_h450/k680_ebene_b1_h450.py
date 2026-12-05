"""k680 (Test H450): Folgt das Bit B1 (Ebene) aus Z5 (Woerterbuch H263) und der Versatz-Lesart von Z4 (H261)?
Vorab: Vorab_H450.md (Commit f7eba153). Maschinerie: k475 (12 Zuordnungen, ganzes Skript, Ausgabe unterdrueckt) und k525 (full_model).
Aufruf aus diesem Ordner: python3 k680_ebene_b1_h450.py > k680_out.txt
"""
import os, sys, io, contextlib, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
K475 = os.path.join(HERE, "..", "kopien_freiheitsgrad_h258", "k475_test_h258.py")
ns = {"__name__": "k475_import", "__file__": K475}
cwd = os.getcwd(); os.chdir(os.path.dirname(K475))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K475).read(), ns)
os.chdir(cwd)
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as k5

rows, pairs, X, ganti, ip, JB, UML, D, do_exact, ocopies = (ns[k] for k in ("rows", "pairs", "X", "ganti", "ip", "JB", "UML", "D", "do_exact", "ocopies"))
e1, e2, run, angles, z, act = (ns[k] for k in ("e1", "e2", "run", "angles", "z", "act"))
j01, j12, j02 = JB
ok_rows = [r for r in rows if r]
TOL = 1e-10
res = {}                                                         # Kriterien

print("=" * 110)
print("H450 (k680)  Bit B1 (Ebene) aus Z5 (Woerterbuch H263) und Z4 (Versatz-Lesart H261)?")
print("=" * 110)

# ------------------------------------------------------------------ Konventionsprüfung k475/k471 gegen k525
print("\nKonvention: e1, e2 (k471) = E1, E2 (k525); K1 = j02; K2/sqrt2 = E1")
print(f"  ||e1 - E1||_F = {np.linalg.norm(e1 - k5.E1):.1e}, ||e2 - E2||_F = {np.linalg.norm(e2 - k5.E2):.1e}, "
      f"||K1 - j02|| = {np.linalg.norm(k5.K1 - j02):.1e}, ||K2 - (-j01 + j12)/sqrt2|| = {np.linalg.norm(k5.K2 - (-j01 + j12)/np.sqrt(2)):.1e}")
print(f"  Orthonormalitaet bei Frobenius: <E1,E1> = {ip(k5.E1,k5.E1):.12f}, <E2,E2> = {ip(k5.E2,k5.E2):.12f}, <E1,E2> = {ip(k5.E1,k5.E2):.1e}, "
      f"<UML,E1> = {ip(UML,k5.E1):.1e}, <UML,E2> = {ip(UML,k5.E2):.1e}")
conv_ok = max(np.linalg.norm(e1 - k5.E1), np.linalg.norm(e2 - k5.E2)) < TOL
print(f"  Gleiche Basis in k475 und k525: {conv_ok}")
print(f"  X (k466) = {X!r}, phi (k525) = {k5.P0['phi']!r}")
# Winkelkonvention: P = cos a E1 + sin a E2 <-> ganti = arctan2(<e2,P>, <e1,P>)
for a_t in (-0.3, 0.7, 2.0):
    Pt = 0.05 * (np.cos(a_t) * k5.E1 + np.sin(a_t) * k5.E2)
    ag, kg = ganti(Pt)[:2]
    print(f"  Rundreise a = {np.degrees(a_t):+7.2f} -> ganti: a = {np.degrees(ag):+7.2f}, kappa = {kg:.6f} (soll 0.050000)")

# ------------------------------------------------------------------ Teil A
print("\n" + "=" * 110); print("Teil A: S3-Zerlegung von G_anti = span(j01, j12, j02); Projektor auf Dublett gegen Projektor auf span{E1, E2}"); print("=" * 110)
def coef_rep(Pm, Kc=False):
    """Wirkung A -> Pm A Pm^T (ggf. mit K) auf (j01, j12, j02), reelle 3x3 in den Koeffizienten"""
    Mx = np.zeros((3, 3))
    for j, Jb in enumerate(JB):
        Y = act(Pm, Kc, Jb)
        sol = np.linalg.lstsq(np.array([Jx.imag.ravel() for Jx in JB]).T, Y.imag.ravel(), rcond=None)[0]
        assert np.abs(sum(c * Jx for c, Jx in zip(sol, JB)) - Y).max() < 1e-12
        Mx[:, j] = sol
    return Mx
cE = np.array([[ip(Jb, e) for Jb in JB] for e in (e1, e2)])         # Zeilen: Koeffizienten (Frobenius, <j,j> = 2)
cE = cE / 2                                                          # Koeffizienten bzgl. j-Basis
def proj_from_rows(Rw):                                              # Projektor auf Zeilenraum, Koeffizientenraum mit j-Gram = 2*I (Vielfaches von I)
    Q, _ = np.linalg.qr(Rw.T); return Q @ Q.T
PE = proj_from_rows(cE)
cU = np.array([[1.0, 1.0, 1.0]]); PU = proj_from_rows(cU)
print(f"  Projektor auf span{{E1,E2}} (Koeffizientenraum), Rang {np.linalg.matrix_rank(PE)}; PE + P_Umlauf = 1: {np.allclose(PE + PU, np.eye(3))}")

def classes(Mt, Ms):                                                 # Gruppenwoerter e, t, t^2, s, s t, s t^2
    I = np.eye(3)
    return dict(e=I, t=Mt, t2=Mt @ Mt, s=Ms, st=Ms @ Mt, st2=Ms @ Mt @ Mt)
CHI = {"triv": dict(e=1, t=1, t2=1, s=1, st=1, st2=1), "sign": dict(e=1, t=1, t2=1, s=-1, st=-1, st2=-1),
       "dub": dict(e=2, t=-1, t2=-1, s=0, st=0, st2=0)}
def decompose(Mt, Ms):
    W = classes(Mt, Ms); out = {}; Pj = {}
    for nm, chi in CHI.items():
        d = chi["e"]
        Pj[nm] = (d / 6.0) * sum(chi[w] * W[w] for w in W)           # Isotypische Projektoren
        out[nm] = round(sum(chi[w] * np.trace(W[w]) for w in W) / 6.0, 9)
    return out, Pj

# A0: wörtlich: reine Permutationsmatrizen, Konjugation P j P^T (ohne Vorzeichen, ohne K)
print("\nA0 (wörtliche Aufgabe): Orts-S3 = reine Permutationsmatrizen, A -> P A P^T")
perm_reps = {}
for perm in itertools.permutations(range(3)):
    Pm = np.zeros((3, 3))
    for i, p_ in enumerate(perm): Pm[p_, i] = 1
    perm_reps[perm] = coef_rep(Pm)
t0 = perm_reps[(1, 2, 0)]; s0 = perm_reps[(2, 1, 0)]                 # Zyklus 0->1->2->0, Spiegelung 0<->2
dec0, Pj0 = decompose(t0, s0)
print(f"  Vielfachheiten (triv, sign, Dublett): {dec0}")
print(f"  Spur 3-Zyklus {np.trace(t0):.1f}, Spur Transposition {np.trace(s0):.1f}")
Psign0 = Pj0["sign"]; v0 = Psign0 @ np.array([1., 1., 1.]) / np.linalg.norm(Psign0 @ np.array([1., 1., 1.]))
sv0 = np.linalg.svd(Psign0)[0][:, 0]
print(f"  Vorzeichen-Vektor (Koeffizienten bzgl. j01, j12, j02) = {np.round(sv0 * np.sign(sv0[0]), 6).tolist()}; "
      f"Umlauf der Aufgabe (1,1,1)/sqrt3: Betrag des Skalarprodukts {abs(sv0 @ np.ones(3) / np.sqrt(3)):.6f}")
print(f"  ||P_Dublett - P_span(E1,E2)||_F = {np.linalg.norm(Pj0['dub'] - PE):.6f}  (0 hiesse gleich)")
A0_equal = np.linalg.norm(Pj0['dub'] - PE) < TOL
print(f"  A0: Dublett = Ebene bei reiner Permutation: {A0_equal}")
Tm = ns["T"]; fam = [Tm, Tm @ Tm, -Tm, -Tm @ Tm]
pl = [perm for perm in itertools.permutations(range(3)) if any(np.allclose(np.eye(3)[:, list(perm)] @ Tm @ np.eye(3)[:, list(perm)].T, F) for F in fam)]
print(f"  Reine Permutationen, die die Familie C(rho, .) (T, T^2, -T, -T^2) erhalten: {len(pl)} von 6 (nur diese gehoeren zur Orts-Symmetrie): {pl}")

# A1: die 12 Zuordnungen der Kopien-S3 (H258) auf den Kantenraum
print("\nA1: die 12 Zuordnungen (Bilder von Verschiebung t und Spiegelung s der Kopien, H258) als S3-Darstellung auf G_anti")
A1 = []
for n, ((gt, Kt, Mt), (gs, Ks, Ms)) in enumerate(pairs):
    dec, Pj = decompose(Mt, Ms)
    W = classes(Mt, Ms); hom = np.allclose(Ms @ Mt @ Ms, Mt @ Mt) and np.allclose(Mt @ Mt @ Mt, np.eye(3)) and np.allclose(Ms @ Ms, np.eye(3))
    dd = np.linalg.norm(Pj['dub'] - PE)
    sgn_vec = np.linalg.svd(Pj['sign'])[0][:, 0] if dec['sign'] > 0.5 else None
    triv_vec = np.linalg.svd(Pj['triv'])[0][:, 0] if dec['triv'] > 0.5 else None
    # Umlauf (1,1,1): in welcher isotypischen Komponente liegt er?
    u = np.ones(3) / np.sqrt(3)
    inU = {nm: np.linalg.norm(Pj[nm] @ u) ** 2 for nm in Pj}
    A1.append(dict(n=n, dec=dec, dd=dd, inU=inU, hom=hom))
    print(f"  Z{n:02d}: Homomorphismus {hom}; Vielfachheiten {dec}; ||P_Dub - P_Ebene|| = {dd:.2e}; "
          f"Umlauf-Gewicht in triv/sign/Dublett = {inU['triv']:.3f}/{inU['sign']:.3f}/{inU['dub']:.3f}")
K1_all = all(a['dd'] < TOL and a['dec']['dub'] > 0.99 and (a['dec']['sign'] + a['dec']['triv']) > 0.99 for a in A1)   # Dublett + 1-dim. Rest (Vorzeichen ODER trivial)
K1_n = sum(1 for a in A1 if a['dd'] < TOL)
print(f"  A1: Zuordnungen mit Dublett-Projektor = Ebenen-Projektor (exakt): {K1_n} von {len(A1)}; Zerlegung Dublett + Vorzeichen: {sum(1 for a in A1 if a['dec']['sign']>0.99)} Zuordnungen, Dublett + trivial: {sum(1 for a in A1 if a['dec']['triv']>0.99)} Zuordnungen")
print("  Hinweis: die Orts-S3 der Zuordnungen wirkt durch vorzeichenbehaftete Permutationen (teils mit K), nicht durch reine Permutationsmatrizen: T = Verschiebung mit Vorzeichen, nur 2 von 6 reinen Permutationen erhalten die Familie C(rho, .) (siehe A0).")
print(f"  Umlauf ganz in Vorzeichen-Komponente fuer: {[a['n'] for a in A1 if a['inU']['sign'] > 1 - TOL]}")
res["K1"] = K1_all

# ------------------------------------------------------------------ Teil B
print("\n" + "=" * 110); print("Teil B: Summe der Komponenten von Delta o(x) = o(pi/6 - x) - o(pi/6)"); print("=" * 110)
rng = np.random.default_rng(680)
xs = [X, 0.0, 0.1, 0.5, 1.0, np.pi / 3, 2.0, 3.0] + list(rng.uniform(-np.pi, np.pi, 8))
mx = max(abs((ocopies(np.pi / 6 - x) - ocopies(np.pi / 6)).sum()) for x in xs)
print(f"  max |Summe der Komponenten| ueber {len(xs)} Werte von x (inkl. x = phi, Zufallswerte): {mx:.2e}")
print("  Analytisch: sum_k cos(d + 2 pi k/3) = 0 fuer jedes d, also auch fuer die Differenz (siehe k680b, Wolfram).")
one = np.ones(3) / np.sqrt(3)
sing_comp = max(abs(one @ (ocopies(np.pi / 6 - x) - ocopies(np.pi / 6))) for x in xs)
print(f"  Singulett-Anteil <1/sqrt3, Delta o>: max {sing_comp:.2e}; auch o selbst und o_Baum haben Summe 0 (Dublett).")
print(f"  Dublett-Basis D: Spaltensumme {np.abs(D.sum(axis=0)).max():.1e}")
B_ok = mx < TOL
# Schur: gaebe es eine aequivariante Kopplung vom Singulett der Kopien nach G_anti?
print("  Schur-Pruefung (auch ohne Notwendigkeit): Singulett-Eingang. Kopien-Singulett ist trivial unter t, s; G_anti enthaelt (A1) keine triviale Komponente:")
print(f"    triviale Vielfachheit in G_anti je Zuordnung: {sorted(set(a['dec']['triv'] for a in A1))}; also wird ein Singulett-Anteil von jeder aequivarianten Kopplung vernichtet.")
n_sing_killed = sum(1 for a in A1 if a['dec']['triv'] < 0.01)
print(f"    Singulett von jeder aequivarianten Kopplung vernichtet (Schur): {n_sing_killed} von 12 Zuordnungen (die uebrigen 6 haben den Umlauf als triviale Komponente; dort waere Singulett -> Umlauf erlaubt, aber Delta o hat kein Singulett).")
res["K2"] = B_ok   # erster Zweig von K2: Delta o liegt fuer alle x im Dublett (Summe 0 exakt)

# ------------------------------------------------------------------ Teil C
print("\n" + "=" * 110); print("Teil C: Umlauf-Anteil und Lage a (k525-Konvention, mod 180) der 12 aequivarianten Kopplungen"); print("=" * 110)
print(f"  Konventions-Kontrolle: Z01 gibt a = {ns['rows'][1]['a_ex']:+.4f} Grad bei x = {X} (H263: -31,1338)")
Cdat = []
xsU = [X, 0.2, 0.7, -0.4]
for r in ok_rows:
    n = r["n"]
    U_all = max(abs(ip(UML, r["toP"](ocopies(np.pi / 6 - x) - ocopies(np.pi / 6)))) for x in xsU)
    U_dub = max(abs(ip(UML, r["toP"](D[:, i]))) for i in range(2))
    a_ex = np.degrees(ganti(r["toP"](do_exact))[0]); a_lin = r["a_lin"]
    kap = ganti(r["toP"](do_exact))[1]
    m180 = lambda a: ((a + 90) % 180) - 90
    # exakte Lage als Funktion von x: a(x) - a_lin vs +-x/2
    offs = []
    for x in (0.01, 0.0395773407, 0.1, 0.3):
        dox = ocopies(np.pi / 6 - x) - ocopies(np.pi / 6)
        offs.append(((np.degrees(ganti(r["toP"](dox))[0]) - a_lin + 90) % 180 - 90) / np.degrees(x / 2))
    Cdat.append(dict(n=n, U=U_all, a_ex=a_ex, a_lin=a_lin, kap=kap, offs=offs))
    print(f"  Z{n:02d}: Umlauf-Anteil {U_all:.1e} (Dublett-Eingang {U_dub:.1e}); a_lin = {m180(a_lin):+8.3f}, a(x=phi) = {a_ex:+9.4f} -> mod 180: {m180(a_ex):+9.4f}; "
          f"(a - a_lin)/(x/2) = {np.round(offs, 6).tolist()}; kappa(Delta o) = {kap:.6f}")
res["K3"] = all(c["U"] < TOL for c in Cdat) and len(Cdat) == 12
print(f"  C: alle {len(Cdat)} Zuordnungen umlauffrei (exakt, < 1e-10): {res['K3']}")
print(f"  Geraden (mod 180, 1. Ordnung): {sorted(set(round(((c['a_lin'] + 90) % 180) - 90, 3) for c in Cdat))}; "
      f"Staerke kappa(Delta o) fuer alle gleich: {np.ptp([c['kap'] for c in Cdat]):.1e} (Spannweite)")
print(f"  Soll-Staerke (Anteil 2/3, H261): kappa = 4 sqrt(2/3) sin(x/2) = {4*np.sqrt(2/3)*np.sin(X/2):.6f}; (2/3)*kappa(Delta o) = {2/3*Cdat[0]['kap']:.6f}")

# ------------------------------------------------------------------ Teil D
print("\n" + "=" * 110); print("Teil D: welche Zuordnung gibt a = 0 (mod 180)? Vergleich mit full_model(plane=False)"); print("=" * 110)
kap_plane = 4 * np.sqrt(2 / 3) * np.sin(X / 2)
zero_exact = [c['n'] for c in Cdat if abs(((c['a_ex'] + 90) % 180) - 90) < 1e-9]
zero_lin = [c['n'] for c in Cdat if abs(((c['a_lin'] + 90) % 180) - 90) < 1e-9]
print(f"  Zuordnungen mit a(x = phi) = 0 mod 180 exakt: {zero_exact if zero_exact else 'keine'}")
print(f"  Zuordnungen mit a = 0 mod 180 nur in erster Ordnung in x: {zero_lin}; ihr exaktes a = {[round(c['a_ex'],6) for c in Cdat if c['n'] in zero_lin]} Grad "
      f"(x/2 = {np.degrees(X/2):.6f} Grad)")
pr = {k: v for k, v in k5.P0.items()}
def mixrow(lab, V):
    S12, S23, S13, J, dl, a21, a31 = angles(V); zz = z(S12, S23, S13)
    print(f"    {lab}: th13 {S13:.5f} ({zz[0]:+.2f}s), th12 {S12:.5f} ({zz[1]:+.2f}s), th23 {S23:.5f} ({zz[2]:+.2f}s), dCP {np.degrees(dl):+.2f}")
def k5row(lab, pp=None, **kw):
    o = k5.full_model(pp if pp is not None else pr, **kw); zz = z(o["s12"], o["s23"], o["s13"])
    print(f"    {lab}: sin2 th12 {o['s12']:.5f} ({zz[1]:+.2f}s), th23 {o['s23']:.5f} ({zz[2]:+.2f}s), th13 {o['s13']:.5f} ({zz[0]:+.2f}s), dCP {o['dcp']:.2f}")
    return o
print(f"  k525 plane=False (a = 0 exakt): P = s*kappa*E1, kappa = {kap_plane:.6f}")
for s_ in (+1, -1):
    k5row(f"k525 plane=False, s = {s_:+d}", s=s_, plane=False)
for n in zero_lin:
    r = rows[n]
    for lam in (+1, -1):
        P = lam * (2 / 3) * r["toP"](do_exact); a, kk = ganti(P)[:2]
        a_k = np.degrees(a)
        cosang = ip(P, kap_plane * k5.E1) / (np.linalg.norm(P) * kap_plane)
        print(f"  Z{n:02d}, Vorzeichen {lam:+d}: Lage {a_k:+9.4f} Grad, kappa {kk:.6f} (plane=False: {kap_plane:.6f}, Verhaeltnis {kk/kap_plane:.6f}), "
              f"cos(Winkel zu kappa E1) = {cosang:+.8f}, Winkel {np.degrees(np.arccos(np.clip(cosang,-1,1))):.4f} Grad")
        rr = run(P)
        if rr is None: print("    kein Massenfit"); continue
        mixrow(f"Z{n:02d} Zuordnung ({lam:+d}) (k475-Maschinerie)", rr[1])
# k525 Vergleich: a0 = 0, edge = -+1 geben a = -+x/2
for edge in (-1, +1):
    p2 = dict(pr); p2["a0"] = 0.0
    k5row(f"k525 a0 = 0, edge = {edge:+d} (a = {edge}*x/2)", pp=p2, edge=edge, s=1)
D_ok = len(zero_exact) == 0
print(f"  D: keine der 12 Zuordnungen gibt a = 0 mod 180 exakt: {D_ok}")

# ------------------------------------------------------------------ Teil E und K4
print("\n" + "=" * 110); print("Teil E: Kontrolle full_model(a0 = 30, edge = -1) gegen P aus H263 (Z01); K4: Z5 gibt keine Kopplung a = 0"); print("=" * 110)
x = pr["phi"]
kap = pr["lam"] * 6 * np.sqrt(2 / 3) * np.sin(x / 2)
a = np.radians(-30.0) + (-1) * x / 2
P_k525 = kap * (np.cos(a) * k5.E1 + np.sin(a) * k5.E2)
P_H263 = (2 / 3) * rows[1]["toP"](do_exact)
dP = np.linalg.norm(P_k525 - P_H263)
dir_k = P_k525 / np.linalg.norm(P_k525); dir_h = P_H263 / np.linalg.norm(P_H263)
print(f"  k525-Konvention: P = kappa (cos a E1 + sin a E2), a = {np.degrees(a):+.8f} Grad, kappa = {kap:.8f}")
print(f"  P(H263, Z01) = (2/3) toP(Delta o): Lage {np.degrees(ganti(P_H263)[0]):+.8f} Grad, kappa {ganti(P_H263)[1]:.8f}")
print(f"  ||P_k525 - P_H263||_F = {dP:.2e};  Richtungen: ||dir_k - dir_h|| = {np.linalg.norm(dir_k - dir_h):.2e}")
E_ok = dP < TOL
print(f"  E: gleiche Richtung (und Staerke) auf 1e-10: {E_ok}")
o_k = k5.full_model(pr)
rr = run(P_H263); S12, S23, S13, J, dl, _, _ = angles(rr[1])
print(f"  Mischung: k525 full_model: s12 {o_k['s12']:.8f}, s23 {o_k['s23']:.8f}, s13 {o_k['s13']:.8f}, dCP {o_k['dcp']:.5f};  k475-Maschinerie mit P(H263): "
      f"{S12:.8f}, {S23:.8f}, {S13:.8f}, {np.degrees(dl) % 360:.5f}")
print(f"  Differenzen: {abs(o_k['s12']-S12):.1e}, {abs(o_k['s23']-S23):.1e}, {abs(o_k['s13']-S13):.1e}, {abs(o_k['dcp']-np.degrees(dl)%360):.1e} Grad")
# K4: unter Z5 (nur Z01 und -Z01)
print("  K4: Z5 (H263) trifft nur die Vorzeichenklassen (+,+,+) und (-,-,-) = +Z01 und -Z01 (k480):")
for sg in (+1, -1):
    aa = np.degrees(ganti(sg * P_H263)[0]); 
    print(f"    Vorzeichen {sg:+d}: a = {aa:+9.4f} Grad, mod 180 = {((aa + 90) % 180) - 90:+9.4f}; Abstand zu 0 mod 180: {abs(((aa + 90) % 180) - 90):.4f} Grad")
res["K4"] = E_ok and all(abs(((np.degrees(ganti(sg * P_H263)[0]) + 90) % 180) - 90) > 1.0 for sg in (1, -1)) and D_ok
# Wörterbuch-Klassen aus H263: alle 8 Vorzeichenklassen, Umlauf
print("  Zusatz: Vorzeichenklassen des Woerterbuchs (s01, s12, s02), Umlauf-Anteil von P(Delta o):")
def Wmat(s01, s12, s02):
    W = np.zeros((3, 3)); W[0, 2] = s01; W[1, 0] = s12; W[2, 1] = s02; return W
for s_ in itertools.product((1, -1), repeat=3):
    W = Wmat(*s_); P = sum(c * Jb for c, Jb in zip(W @ do_exact, JB))
    print(f"    {s_}: Umlauf {abs(ip(UML, P)):.2e}, a = {np.degrees(ganti(P)[0]):+9.4f}")

# ------------------------------------------------------------------ Kriterien
print("\n" + "=" * 110); print("Kriterien (Vorab_H450)"); print("=" * 110)
print(f"  K1 Ebene = Dublett exakt (Projektoren gleich, 12 Zuordnungen H258): {res['K1']}   [wörtliche Permutations-Konjugation A0: {A0_equal}]")
print(f"  K2 Delta o im Dublett fuer alle x (Summe 0 exakt; Zweig 'Singulett vernichtet' nur bei 6 von 12 Zuordnungen noetig/gegeben): {res['K2']}")
print(f"  K3 alle 12 Kopplungen umlauffrei: {res['K3']}")
print(f"  K4 unter Z5 kein a = 0 mod 180, Kontrolle E auf 1e-10: {res['K4']}")
print("  K5 (Z4/H261, Seed-Liste, Textpruefung): siehe Ergebnis_H450.md")
print("Ende k680.")
