"""k658 (H428): Legt die Massen-Zuordnung der Kopien den Zweig B2 fest? T1-T4 gemaess Vorab_H428.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k658_zweig_masse_h428.py > k658_out.txt
Wiederverwendet: Setup und S8-Ablesung aus k657c_b2_zweig.py (importiert k552, k656-Definitionen), Modell k525_modell.py,
Bijektionen/(0 2)-Fall aus k485_test_h268.py (Maschinerie k475/k482, nur fuer den (0 2)-Vergleich in T1), Kopien-Lesart aus k652 (amp).
Begriffe: ORT = Index 0,1,2 der 3x3-Matrizen (C, P, Nhat in k525; Ecke des Dreiecks, Kante gegenueber = Kopie, H263/H265).
          PLATZ = Rang des Eigenwerts von C+P nach |Eigenwert| aufsteigend (0 = e, 1 = mu, 2 = tau; so sortiert k525.eig_sorted).
          KOPIE k = U_k = u(2 pi k/3 - delta, n_k) der Kette, Kopien-Masse amp_k = 1 + sqrt2 cos(2 pi k/3 - delta) (H422).
"""
import contextlib, io, math, os, sys, itertools
import numpy as np
from scipy.optimize import least_squares
np.set_printoptions(linewidth=200, suppress=True, precision=5)
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(base, "delta_cp_vorzeichen_h325")); sys.path.insert(0, os.path.join(base, "..", "abhaengigkeiten_modellgroessen_k525"))
with contextlib.redirect_stdout(io.StringIO()):
    import k552_test_h325 as h
import k525_modell as km
src = open(os.path.join(base, "vorzeichen_c_h426", "k656_vorzeichen_c_h426.py")).read(); src = src[:src.index("WIN = {")]
ns = {"__name__": "k656defs"}; exec(compile(src, "k656_defs", "exec"), ns)
deg = np.degrees; rad = np.radians; uk = ns["u"]; Iop = h.Iop; NC = ns["NCASES"]; GC = ns["GCASES"]; fields_from = ns["fields_from"]
D15 = rad(15.0)
def phase_rel(M, x0, x1): return math.atan2(x1 @ (M @ x0), x1 @ x0)
CF0 = dict(h.CF)
P0 = dict(km.P0); X = P0["phi"]; MASSES = (P0["me"], P0["mmu"], P0["mtau"]); KK = P0["K"]
R2 = math.sqrt(2.0)
def sigma_of(U, Ialg):
    h.CF = CF0
    return h.loes(list(U), Ialg)
# ---------------------------------------------------------------- Modell mit herausgegebenen Matrizen (wie k525.full_model, aber V, Ue, Un sichtbar)
Rrefl = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float)          # Ort-Spiegelung 0 <-> 2
def Pmat(s, branch="base"):
    kap = P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(X / 2)
    a = math.radians(-P0["a0"]) + (-1) * X / 2
    if branch == "B2": a = math.pi - a
    return s * kap * (math.cos(a) * km.E1 + math.sin(a) * km.E2), deg(a)
def charged(sd, P):
    sq = np.sqrt(np.array(MASSES)); tgt = sq / sq[2]
    Cm = lambda rho, d: km.Cmat(rho, sd * d)
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(Cm(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, km.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    assert np.max(abs(r.fun)) < 1e-9
    rho, d = r.x; v, U = km.eig_sorted(Cm(rho, d) + P)
    return rho, sd * d, v, U
def Un_of(sb): return km.eig_sorted(km.Nhat(math.pi / 6 - X, sb, KK))[1]
def model(sd, s, sb, branch="base", K=False, Pover=None):
    P, a = Pmat(s, branch) if Pover is None else (Pover, float("nan"))
    rho, de, v, U = charged(sd, P)
    if K: U = km.eig_sorted(km.Cmat(rho, -de) + P.conj())[1]; de = -de      # Konjugation des Ladungssektors samt Stoerung (H268)
    V = U.conj().T @ Un_of(sb)
    return dict(rho=rho, de=de, v=v, U=U, V=V, ang=km.angles(V), a=a, P=P)
def jarl(V): return float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))
def rephase_dev(Vp, V):
    """Abweichung von Vp = diag(e^ia) conj(V) diag(e^ib): R_ij = Vp_ij / conj(V_ij) muss R_ij R_kl = R_il R_kj erfuellen."""
    Rr = Vp / np.conj(V); dev = 0.0
    for i, k in itertools.combinations(range(3), 2):
        for j, l in itertools.combinations(range(3), 2):
            dev = max(dev, abs(Rr[i, j] * Rr[k, l] - Rr[i, l] * Rr[k, j]))
    return dev
def line(f):
    a = f["ang"]; return f"s12={a['s12']:.5f} s23={a['s23']:.5f} s13={a['s13']:.5f} |Ue1|^2={a['Ue1']:.5f} sin dCP={a['sd']:+.6f} dCP={a['dcp']:.2f}"

print("=" * 110); print("H428 (k658)  Legt die Massen-Zuordnung der Kopien den Zweig B2 fest? T1-T4 gemaess Vorab_H428.md (ohne Urteil)"); print("=" * 110)
T = km.T; print(f"T^3 = 1: {np.allclose(np.linalg.matrix_power(T, 3), np.eye(3))}; T^2 = T^T: {np.allclose(T @ T, T.T)}; R T R = T^T: {np.allclose(Rrefl @ T @ Rrefl, T.T)}")
for nm, Mx in (("E1", km.E1), ("E2", km.E2)): print(f"Ort-Spiegelung R(0<->2): R {nm} R = {'+' if np.allclose(Rrefl@Mx@Rrefl, Mx) else ('-' if np.allclose(Rrefl@Mx@Rrefl, -Mx) else '?')}{nm}")
print(f"R Nhat(sb) R = Nhat(-sb): {np.allclose(Rrefl @ km.Nhat(math.pi/6 - X, 1, KK) @ Rrefl, km.Nhat(math.pi/6 - X, -1, KK))}; R C(rho,d) R = C(rho,-d): {np.allclose(Rrefl @ km.Cmat(0.9, 0.7) @ Rrefl, km.Cmat(0.9, -0.7))}")

# ---------------------------------------------------------------- S8-Ablesung der Kette (wie k657c): sigma und sign delta_e
TT = {+1: NC[0], -1: (NC[0][0], NC[0][2], NC[0][1])}; ST = {+1: fields_from(D15, NC[0]), -1: fields_from(-D15, TT[-1])}
S8 = {}
for sc in (+1, -1):
    for fi_lab, fi in (("fest I", +1), ("Zeit-Einheit", sc)):
        U = ST[sc]; sg = int(str(sigma_of(U, fi * Iop)).strip("[]")); dd = deg(phase_rel(fi * Iop, uk(0.0, TT[sc][0]), U[0])); S8[(sc, fi_lab)] = (sg, int(np.sign(dd)))
print("\nS8-Ablesung Kettenbaum (Lage (N), Konvention (i), wie k657/k657c): (sigma = s, sign delta_e)")
for k_, v_ in S8.items(): print(f"   c={k_[0]:+d}, Flavor-i = {k_[1]:13s}: s = {v_[0]:+d}, sign delta_e = {v_[1]:+d}")
SG, SD = S8[(+1, "fest I")]
print(f"Kanonischer Fall dieser Notiz: c > 0, delta_R = +15 Grad, Flavor-i = fest I: s = {SG:+d}, sign delta_e = {SD:+d}, s_b = +1, Zweig a (Basis).")

# ================================================================= T1
print("\n" + "=" * 110 + "\nT1  Was B2 ist (exakt)\n" + "=" * 110)
Fb = model(SD, SG, +1, "base"); F2 = model(SD, SG, -1, "B2"); FK = model(SD, SG, +1, "base", K=True)
print(f"Basis  (s_b +1, a = {Fb['a']:+.4f} Grad):   {line(Fb)};  J = {jarl(Fb['V']):+.6f}")
print(f"B2     (s_b -1, a -> 180-a = {F2['a']:+.4f}): {line(F2)};  J = {jarl(F2['V']):+.6f}")
print(f"K      (s_b +1, id, K an):               {line(FK)};  J = {jarl(FK['V']):+.6f}")
print(f"|V|^2 Basis gegen B2: max Differenz {np.abs(abs(Fb['V'])**2 - abs(F2['V'])**2).max():.2e}; Basis gegen K: {np.abs(abs(Fb['V'])**2 - abs(FK['V'])**2).max():.2e}; B2 gegen K: {np.abs(abs(F2['V'])**2 - abs(FK['V'])**2).max():.2e}")
print(f"Rephasierung  V_B2 = diag(e^ia) conj(V_Basis) diag(e^ib):  Abweichung {rephase_dev(F2['V'], Fb['V']):.2e};  V_K = diag conj(V_Basis) diag: {rephase_dev(FK['V'], Fb['V']):.2e};  V_B2 gegen V_K (gleiche Klasse, Phasen): {rephase_dev(F2['V'], np.conj(FK['V'])):.2e}")
print(f"Gegenprobe Basis selbst (muss ~O(1) sein, da V nicht reell): V_Basis = diag conj(V_Basis) diag?  {rephase_dev(Fb['V'], Fb['V']):.2e}")
print(f"Eigenwerte C+P (Basis): {Fb['v']}; (B2): {F2['v']}; Differenz {np.abs(Fb['v'] - F2['v']).max():.2e}; (K): {FK['v']}")
# Analytische Kette: (C(d)+P') = conj( R (C(d)+P) R ) mit P' = -R P R  (P' ist die a->180-a-Matrix)
Pb = Fb["P"]; P2 = F2["P"]
print(f"P_B2 = -R P_Basis R: {np.allclose(P2, -Rrefl @ Pb @ Rrefl)};   C(rho,d) + P_B2 = conj( R (C(rho,d) + P) R ): {np.allclose(km.Cmat(Fb['rho'], Fb['de']*SD) + P2, np.conj(Rrefl @ (km.Cmat(Fb['rho'], Fb['de']*SD) + Pb) @ Rrefl))}")
print(f"  -> Ue_B2 = R conj(Ue_Basis) D (Ort-Spiegelung und Konjugation), Un(s_b=-1) = R Un(s_b=+1) D' (R Nhat(sb) R = Nhat(-sb)): V_B2 = Ue^T Un = conj(V_Basis) bis auf Spaltenphasen/Vorzeichen")
Un_p, Un_m = Un_of(+1), Un_of(-1)
print(f"  Kontrolle: |Un(-1)| = |R Un(+1)|: {np.allclose(abs(Un_m), abs(Rrefl @ Un_p))}")
# (0 2)-Fall aus k485 (Maschinerie k475, andere Basis, daher nur Winkel und J vergleichbar)
src485 = open(os.path.join(base, "bit_suche_h268", "k485_test_h268.py")).read(); src485 = src485[:src485.index('print("=" * 110); print("H268')]
ns485 = {"__name__": "k485_import", "__file__": os.path.join(base, "bit_suche_h268", "k485_test_h268.py")}
cwd = os.getcwd(); os.chdir(os.path.join(base, "bit_suche_h268"))
with contextlib.redirect_stdout(io.StringIO()): exec(src485, ns485)
os.chdir(cwd)
c485 = ns485["case"]
print("\nk485 (Maschinerie k475, Basis dort anders; verglichen werden Winkel und J, s = +1):")
for lab, args in (("(s_b +1, id,   K aus)", (1, 1, "id", False)), ("(s_b -1, (0 2), K aus)", (1, -1, "(0 2)", False)), ("(s_b +1, id,   K an )", (1, 1, "id", True)), ("(s_b -1, (0 2), K an )", (1, -1, "(0 2)", True)), ("(s_b -1, id,   K aus)", (1, -1, "id", False))):
    r = c485(*args); print(f"   {lab}: Lage {r['a']:+8.3f}, delta_e {r['d']:+8.3f}, s12={r['S'][0]:.5f} s23={r['S'][1]:.5f} s13={r['S'][2]:.5f}, dCP {r['dcp']:+8.2f}, J {r['J']:+.5f}")
print("   (Dort delta_e = +132.638 und s = +1 aus der Datenablesung; hier S8: sign delta_e, s = " + f"{SD:+d}, {SG:+d}; Vergleich der Struktur, nicht der Vorzeichen.)")
print("   k525-Basis in der Datenwahl (sign delta_e = s = +1) zum direkten Vergleich:")
for lab, f in (("Basis", model(+1, +1, +1, "base")), ("B2", model(+1, +1, -1, "B2")), ("K", model(+1, +1, +1, "base", K=True))):
    print(f"   k525 {lab:5s}: delta_e {deg(f['de']):+8.3f}, {line(f)}, J {jarl(f['V']):+.5f}")

# ================================================================= T2
print("\n" + "=" * 110 + "\nT2  Massen-Abgleich Kopien gegen Plaetze\n" + "=" * 110)
def amp(k, dl): return 1 + math.sqrt(2) * math.cos(2 * math.pi * k / 3 - dl)
def kopien(dlR):
    a = [amp(k, rad(dlR)) for k in range(3)]; order = list(np.argsort(-np.abs(a)))        # Kopie-Indizes, schwer -> leicht
    return a, order
Tev = np.linalg.eig(T); wk = np.exp(2j * np.pi * np.arange(3) / 3)
Fj = []
for j in range(3):                       # T-Eigenvektor zum Eigenwert omega^j
    idx = int(np.argmin(abs(Tev[0] - wk[j]))); Fj.append(Tev[1][:, idx])
def platz_table(F, label):
    v, U, rho, de = F["v"], F["U"], F["rho"], F["de"]
    lam0 = [1 + R2 * rho * math.cos(de + 2 * math.pi * j / 3) for j in range(3)]
    print(f"  {label}: rho = {rho:.6f}, delta_e = {deg(de):+.4f} Grad; ungestoerte Brannen-Werte 1 + sqrt2 rho cos(delta_e + 2 pi j/3): j=0: {lam0[0]:+.5f}, j=1: {lam0[1]:+.5f}, j=2: {lam0[2]:+.5f}")
    rows = []
    for p in range(3):
        jB = int(np.argmin([abs(v[p] - l) for l in lam0]))
        ov = [abs(np.vdot(Fj[j], U[:, p])) ** 2 for j in range(3)]; jT = int(np.argmax(ov))
        w = abs(U[:, p]) ** 2
        rows.append(dict(p=p, lam=v[p], jB=jB, jT=jT, w=w))
        print(f"    Platz {p} ({['e','mu','tau'][p]:3s}): Eigenwert {v[p]:+.6f}, |Eigenwert|/max = {abs(v[p])/abs(v[2]):.6f}, Brannen-Index j(Eigenwert) = {jB}, j(T-Eigenvektor) = {jT} (Gewicht {max(ov):.4f}), Gewichte auf den Orten 0,1,2: {np.round(w, 4)}")
    return rows
def kopien_table(dlR, tag):
    a, order = kopien(dlR); print(f"  Kopien {tag} (delta_R = {dlR:+.1f} Grad): " + ", ".join(f"k={k}: amp {a[k]:+.5f} (amp^2 {a[k]**2:.5f})" for k in range(3)) + f";  Rang schwer->leicht: Kopien {[int(x) for x in order]}")
    return a, order
def bijections(rows, order, tag):
    """Platz->Kopie nach Rang (leichtester Platz 0 <-> leichteste Kopie order[2]); Ort->Platz ueber das dominante Ortsgewicht; Platz->Kopie nach Brannen-Index (j = k bzw. j(T) = k)."""
    pr = {r["p"]: order[2 - r["p"]] for r in rows}                       # Platz -> Kopie (Rang)
    dom = [int(np.argmax(r["w"])) for r in rows]                          # Platz -> Ort (dominant)
    wmat = np.array([r["w"] for r in rows])                               # [Platz, Ort]
    out = dict(rank=pr, dom=dom)
    bij = len(set(dom)) == 3
    if bij:
        pi = {dom[p]: pr[p] for p in range(3)}; out["pi_rank"] = tuple(pi[o] for o in range(3))
    else: out["pi_rank"] = None
    # Zuordnung Ort -> Platz durch Maximierung des Gesamtgewichts (bijektiv erzwungen)
    best = max(itertools.permutations(range(3)), key=lambda pp: sum(wmat[pp[o], o] for o in range(3)))          # pp[o] = Platz auf Ort o
    out["pi_rank_assign"] = tuple(int(pr[best[o]]) for o in range(3)); out["assign_platz"] = best
    tot = sorted(((sum(wmat[pp[o], o] for o in range(3)), pp) for pp in itertools.permutations(range(3))), reverse=True)
    out["margin"] = (float(tot[0][0]), float(tot[1][0]), float(tot[-1][0]))
    out["pi_index_jB"] = None; out["jB_map"] = {r["p"]: r["jB"] for r in rows}; out["jT_map"] = {r["p"]: r["jT"] for r in rows}
    # Brannen-Index j = Kopie-Index k: Platz mit jB = k  <-> Kopie k; Ort ueber best
    pj = {r["jB"]: r["p"] for r in rows}; pjT = {r["jT"]: r["p"] for r in rows}
    ort_of_platz = {best[o]: o for o in range(3)}
    out["pi_index_jB"] = tuple(None for _ in range(3)); 
    out["pi_idxB"] = tuple(int([k for k in range(3) if ort_of_platz[pj[k]] == o][0]) for o in range(3)) if len(pj) == 3 else None
    out["pi_idxT"] = tuple(int([k for k in range(3) if ort_of_platz[pjT[k]] == o][0]) for o in range(3)) if len(pjT) == 3 else None
    out["rank_platz_kopie"] = pr
    return out
def show_b(out, tag):
    print(f"    [{tag}] Platz -> Kopie nach Rang: { {int(a):int(b) for a,b in out['rank_platz_kopie'].items()} }; dominanter Ort je Platz: {out['dom']} ({'bijektiv' if out['pi_rank'] is not None else 'NICHT bijektiv'}); pi(Ort -> Kopie) Rang+dominanter Ort: {out['pi_rank']}; "
          f"Rang+Zuordnung maximales Gesamtgewicht (Ort->Platz {out['assign_platz']}; Gesamtgewicht bester/zweitbester/schlechtester Zuordnung {out['margin'][0]:.4f}/{out['margin'][1]:.4f}/{out['margin'][2]:.4f}, Gleichverteilung 1.0000): {out['pi_rank_assign']}; Brannen-Index j(Eigenwert)=k: {out['pi_idxB']}; j(T-Eigenvektor)=k: {out['pi_idxT']}")
res = {}
aK, ordK = kopien_table(15.0, "Kettenzustand c > 0, Lage (N)")
print(f"\nMatrixmodell, kanonischer Fall (sign delta_e = {SD:+d}, s = {SG:+d}, S8 aus der Kette):")
rb = platz_table(Fb, "Basis (s_b +1, a)"); r2 = platz_table(F2, "B2    (s_b -1, a -> 180-a)")
ob = bijections(rb, ordK, "Basis"); o2 = bijections(r2, ordK, "B2")
print("\n  Tabelle (Platz, Masse, Rang, Brannen-Index, Kopie gleichen Rangs):")
print("    Platz | |Eigenwert| (sqrt-Masse-Einheit) | Rang | j(Eigenwert) | j(T) | Kopie gleichen Rangs | amp der Kopie | amp (normiert auf schwerste)")
for r in rb:
    kk = ob["rank_platz_kopie"][r["p"]]
    print(f"    {r['p']} ({['e','mu','tau'][r['p']]:3s}) | {abs(r['lam']):.6f} | {r['p']} (0 = leicht) | {r['jB']} | {r['jT']} | {kk} | {aK[kk]:+.6f} | {abs(aK[kk])/abs(aK[ordK[0]]):.6f}   [Platz normiert: {abs(r['lam'])/abs(rb[2]['lam']):.6f}]")
show_b(ob, "Basis"); show_b(o2, "B2   ")
print(f"  Ortsgewichte Basis [Platz][Ort]:\n{np.array([r['w'] for r in rb])}\n  Ortsgewichte B2:\n{np.array([r['w'] for r in r2])}")
print(f"  Eigenwerte gleich in Basis und B2 (Massenplaetze selbst unterscheiden die Zweige nicht): {np.abs(Fb['v'] - F2['v']).max():.2e}; Ortsprofil B2 = Ort-Spiegelung (0 2) des Basisprofils: {np.allclose(np.array([r['w'] for r in r2]), np.array([r['w'] for r in rb])[:, ::-1], atol=1e-9)}")
res["base"] = ob; res["B2"] = o2

# ================================================================= T3
print("\n" + "=" * 110 + "\nT3  Spiegel (c, delta) -> (-c, -delta), k -> -k\n" + "=" * 110)
for fi_lab in ("fest I", "Zeit-Einheit"):
    sg, sd8 = S8[(-1, fi_lab)]
    print(f"\n  Spiegelzustand c < 0, delta_R = -15 Grad, Kette t' = (n0, n2, n1), Flavor-i = {fi_lab}: S8: s = {sg:+d}, sign delta_e = {sd8:+d}")
    aM, ordM = kopien_table(-15.0, "Spiegel")
    print(f"  Kopien des Spiegels: Rang schwer->leicht {ordM} = k -> -k von {ordK} ({[(-k) % 3 for k in ordK]}): {ordM == [(-k) % 3 for k in ordK]}; amp_k'(delta'=-delta) = amp_(-k)(delta): {all(abs(amp(k, rad(-15.0)) - amp((-k) % 3, rad(15.0))) < 1e-12 for k in range(3))}")
    Mb = model(sd8, sg, +1, "base"); M2 = model(sd8, sg, -1, "B2")
    print(f"  Matrix Basis: {line(Mb)};  B2: {line(M2)};  delta_e = {deg(Mb['de']):+.3f}")
    ph_rel = {"fest I": +1, "Zeit-Einheit": -1}[fi_lab] if False else None
    rbm = platz_table(Mb, "Spiegel Basis"); r2m = platz_table(M2, "Spiegel B2   ")
    show_b(bijections(rbm, ordM, "Sp"), "Spiegel Basis"); show_b(bijections(r2m, ordM, "Sp"), "Spiegel B2   ")
print("\n  sin dCP bezueglich der Zeit-Einheit des Zweigs (sign(c) I): Basis c>0: " + f"{(+1) * model(SD, SG, +1, 'base')['ang']['sd']:+.6f}; Spiegel (Flavor-i = fest I, c<0): {(-1) * model(*S8[(-1, 'fest I')][::-1], +1, 'base')['ang']['sd']:+.6f}; Spiegel (Flavor-i = Zeit-Einheit): {(+1) * model(*S8[(-1, 'Zeit-Einheit')][::-1], +1, 'base')['ang']['sd']:+.6f}")

# ================================================================= T4
print("\n" + "=" * 110 + "\nT4  Freie Wahlen beim Abgleich, einzeln umgedreht\n" + "=" * 110)
print("Regel zur Auswertung: Die Daten (Winkel) lassen nur zu: Basis mit pi = id ODER B2 mit pi = (0 2). Die Kette legt Kopie k auf Ort k (pi_Kette = id; Definition U_k = u(.., n_k), H265-Grundzuordnung).")
print("Fuer jede Lesart wird aus dem Ortsprofil der Eigenvektoren (dominanter Ort bzw. maximales Gesamtgewicht) die Bijektion pi(Ort -> Kopie) bestimmt; 'passt' = pi = id.")
def pi_str(p):
    p = None if p is None else tuple(int(x) for x in p)
    return "unbestimmt" if p is None else ("id" if p == (0, 1, 2) else "(0 2)" if p == (2, 1, 0) else "(0 1)" if p == (1, 0, 2) else "(1 2)" if p == (0, 2, 1) else str(p))
def reading_table(sd, s, sc, lab):
    dl = 15.0 if sc > 0 else -15.0
    a_, ordx = kopien(dl)
    out = {}
    for br, sb in (("base", +1), ("B2", -1)):
        F = model(sd, s, sb, br); rows = platz_table_quiet(F); o = bijections(rows, ordx, br)
        ang = F["ang"]; fit = abs(ang['s13'] - 0.0218) < 1e-4 and abs(ang['Ue1'] - 0.6808) < 1e-3
        out[br] = (o, fit, ang["sd"])
    return out
def platz_table_quiet(F):
    v, U, rho, de = F["v"], F["U"], F["rho"], F["de"]
    lam0 = [1 + R2 * rho * math.cos(de + 2 * math.pi * j / 3) for j in range(3)]
    rows = []
    for p in range(3):
        jB = int(np.argmin([abs(v[p] - l) for l in lam0])); ov = [abs(np.vdot(Fj[j], U[:, p])) ** 2 for j in range(3)]
        rows.append(dict(p=p, lam=v[p], jB=jB, jT=int(np.argmax(ov)), w=abs(U[:, p]) ** 2))
    return rows
print(f"\n{'Zustand (c, sign delta_e, s)':34s} | {'Zweig':5s} | Winkel passen | sin dCP | pi Rang+dom.Ort | pi Rang+max.Gewicht | pi j(Eigenwert)=k | pi j(T)=k")
combos = [("kanonisch c>0, S8 (sd,s) = (%+d,%+d)" % (SD, SG), SD, SG, +1), ("Spiegel c<0 (fest I) (%+d,%+d)" % S8[(-1, 'fest I')][::-1], S8[(-1, 'fest I')][1], S8[(-1, 'fest I')][0], -1),
          ("Lage (G)/(i) c>0: S8 sd, sigma anders (%+d,%+d)" % (-1, +1), -1, +1, +1), ("sign delta_e umgedreht allein (c>0) (%+d,%+d)" % (+1, SG), +1, SG, +1), ("s umgedreht allein (c>0) (%+d,%+d)" % (SD, -SG), SD, -SG, +1)]
for lab, sd, s, sc in combos:
    o = reading_table(sd, s, sc, lab)
    for br in ("base", "B2"):
        oo, fit, sdcp = o[br]
        print(f"{lab:46s} | {br:5s} | {str(fit):5s} | {sdcp:+.4f} | {pi_str(oo['pi_rank']):10s} | {pi_str(oo['pi_rank_assign']):10s} | {pi_str(oo['pi_idxB']):10s} | {pi_str(oo['pi_idxT']):10s}")
print("\nT4-Einzelumdrehungen (Basis = kanonisch, Lesart 'Rang + max. Gesamtgewicht'):")
ob_, o2_ = res["base"], res["B2"]
def flip_report(name, pb, p2):
    print(f"   {name:62s}: pi(Basis-Zweig) = {pi_str(pb):6s}, pi(B2-Zweig) = {pi_str(p2):6s}  -> der Zweig mit pi = id ist {'Basis' if pb == (0,1,2) else ('B2' if p2 == (0,1,2) else 'keiner')}")
flip_report("Rang (Basis-Lesart)", ob_["pi_rank_assign"], o2_["pi_rank_assign"])
flip_report("Rang statt Brannen-Index j(Eigenwert) = k", ob_["pi_idxB"], o2_["pi_idxB"])
flip_report("Plaetze nach T-Eigenvektor j(T) = k statt |Eigenwert|", ob_["pi_idxT"], o2_["pi_idxT"])
# Lage (G): Kette hat zweiten Treffer delta_R = 45 Grad: Kopien-Masse
a45, o45 = kopien(45.0)
print(f"   Lage (G) Kontrolle: Treffer delta_R = +15 (wie (N)) und +45 Grad: Kopien-amp bei 45: {np.round(a45, 5)}, Rang {o45} (|amp|); bei 15: Rang {ordK}")
for dl in (15.0, 45.0):
    a_, ordx = kopien(dl)
    for br, o in (("Basis", ob_), ("B2", o2_)):
        Fx = Fb if br == "Basis" else F2; rows = platz_table_quiet(Fx); oo = bijections(rows, ordx, br)
        print(f"      (G), delta_R = {dl:+.0f}: Zweig {br:5s}: pi(Rang+max.Gewicht) = {pi_str(oo['pi_rank_assign'])}, pi(Rang+dom.Ort) = {pi_str(oo['pi_rank'])}")
print("\nEnde k658.")
