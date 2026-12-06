"""k739 (Test H508): Gibt es im Modell einen Grund fuer die Stromrichtung n_a x n_b (Winkel theta_ab) des Symbols L(u_theta(k))?
Rechenteil K0-K2 gemaess Vorab_H508.md, OHNE Urteil.  Aufruf aus diesem Ordner: python3 k739_stromrichtung_h508.py > k739_out.txt 2> k739_err.txt
Bausteine (relative Pfade, per exec, Ausgabe unterdrueckt): k737 (ganze Datei: Sedenionen, U_k, Lagen (N),(G+),(G-), delta, Lmat/Rmat, compress, transfer, Zerlegung S/T/C/Zirkulanten).
Konventionen: Gamma_mu(theta) = L(u_theta(e_mu)), mu = 1..7, u(th,q) = (cos th q, sin th q); Gamma_8 = L(e8).  Kompression <U_a, Op U_b> reell 3x3, Uebertragung A -> iA (S8).
Produkt U_aU_b = u(theta_ab, n_a n_b) mit theta_ab = 2 pi c/3 + 2 delta (c = dritte Kopie), n_a n_b = (n_a x n_b) mit dem Vorzeichen aus dem Sedenionenprodukt.
Kopien-Umlauf Pi e_j = e_(j+1) (zyklische Permutation ohne Vorzeichen, k738).
"""
import io, os, sys, math, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
np.set_printoptions(linewidth=200, precision=6, suppress=False)
deg = np.degrees
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
def pr(*a, **k): print(*a, **k, flush=True)
def run_part(path, marker=None, name="part"):
    src = open(path, encoding="utf-8").read()
    if marker is not None: src = src[:src.index(marker)]
    ns = {"__file__": os.path.abspath(path), "__name__": name}
    cwd = os.getcwd(); os.chdir(os.path.dirname(os.path.abspath(path)))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src, path, "exec"), ns)
    finally: os.chdir(cwd)
    return ns
N = run_part(os.path.join(HERE, "..", "c1_feldgleichung_h506", "k737_c1_feldgleichung_h506.py"), None, "k737")
mul, u, Lmat, Rmat, Ufield, compress, transfer = (N[k] for k in ("mul", "u", "Lmat", "Rmat", "Ufield", "compress", "transfer"))
LAGEN, CIRC, LBAS, HS, const_analysis, vec = (N[k] for k in ("LAGEN", "CIRC", "LBAS", "HS", "const_analysis", "vec"))
E = np.eye(16); PHI0 = 0.0395773407; TOL = 1e-12
DEL = {"pi/12": math.pi / 12, "pi/12-phi": math.pi / 12 - PHI0}
PP = np.roll(np.eye(3), 1, axis=0)
conjx = lambda x: np.concatenate([[x[0]], -x[1:]])
PAIRS = [(0, 1), (1, 2), (2, 0), (1, 0), (2, 1), (0, 2)]

def thab(a, b, dv): c = 3 - a - b; return 2 * math.pi * c / 3 + 2 * dv
def nab(trip, a, b): return mul(trip[a], trip[b])[:8]            # n_a x n_b (Vorzeichen aus dem Produkt; n_a perp n_b imaginaer)
def gam_AB(side):
    """J^mu_ab(theta) = cos(theta) A_mu,ab + sin(theta) B_mu,ab (mu = 1..7: u_theta(e_mu) = cos e_mu + sin e_(mu+8)); mu = 8 theta-unabhaengig. Rueckgabe op-Listen (A, B, C8)."""
    f = Lmat if side == "L" else Rmat
    A = [f(E[m]) for m in range(1, 8)]; B = [f(E[m + 8]) for m in range(1, 8)]; C8 = f(E[8])
    return A, B, C8
OPS = {s: gam_AB(s) for s in "LR"}
def Jvec(U, a, b, th, side):
    A, B, C8 = OPS[side]
    return np.array([np.cos(th) * (U[a] @ A[m] @ U[b]) + np.sin(th) * (U[a] @ B[m] @ U[b]) for m in range(7)] + [U[a] @ C8 @ U[b]])
def Jfit(U, a, b, side):
    """J(theta) = cos th P + sin th Q (P, Q in R^8, mu=1..7), J_8 konstant."""
    A, B, C8 = OPS[side]
    P = np.array([U[a] @ A[m] @ U[b] for m in range(7)]); Q = np.array([U[a] @ B[m] @ U[b] for m in range(7)]); j8 = U[a] @ C8 @ U[b]
    return P, Q, j8

# ================================================================== K0
banner("K0  Kontrolle: U_aU_b = u(theta_ab, n_a x n_b); Kompression von L(u_theta_ab(n_a x n_b)) gleich der von L(U_aU_b)")
k0max = 0.0; k0vec = 0.0
for ln, trip in LAGEN.items():
    for dn, dv in DEL.items():
        U = Ufield(dv, trip); wk = 0.0; wv = 0.0
        for (a, b) in PAIRS:
            v = u(thab(a, b, dv), nab(trip, a, b)); wv = max(wv, np.abs(mul(U[a], U[b]) - v).max())
            M1 = compress(Lmat(v), U); M2 = compress(Lmat(mul(U[a], U[b])), U); wk = max(wk, np.abs(M1 - M2).max())
        pr(f"  {ln}, delta {dn}: max|U_aU_b - u(theta_ab, n_a x n_b)| = {wv:.1e}; max|Kompr. L(u_theta_ab(n_a x n_b)) - Kompr. L(U_aU_b)| (6 geordnete Paare, alle Eintraege) = {wk:.1e}")
        k0max = max(k0max, wk, wv)
pr(f"  Rest K0 insgesamt (Schwelle 1e-12): {k0max:.1e}")

# ================================================================== K1
banner("K1  Noether-Strom J^mu_ab(theta) = <U_a, Gamma_mu(theta) U_b>, Gamma_mu = L(u_theta(e_mu)) (mu=1..7), Gamma_8 = L(e8); und Variante R")
pr("  Aufbau: J = cos th * P + sin th * Q (P, Q in R^7), J_8 konstant.  (i) Anteil von (J_1..7) senkrecht zu n_a x n_b: max ueber theta (Gitter 3600 + exakt aus P, Q); relativ = senkrecht/|J_7|, absolut.")
pr("  (ii) |J_ab|(theta) = A |cos(theta - theta0)| (Fit); (iii) theta* = theta0 (Maximum von |J|) mod pi, Abweichung theta* - theta_ab mod pi.")
ths = np.linspace(0, 2 * math.pi, 3600, endpoint=False)
K1 = {}
for side in "LR":
    pr(f"\n----- Variante {side}(.) -----")
    for ln, trip in LAGEN.items():
        for dn, dv in DEL.items():
            U = Ufield(dv, trip)
            for (a, b) in PAIRS:
                n7 = nab(trip, a, b)[1:8]; nn = n7 / np.linalg.norm(n7)
                P, Q, j8 = Jfit(U, a, b, side)
                # senkrecht: exakt: max_theta |perp(cos P + sin Q)| = Wurzel des groessten Eigenwerts der 2x2-Matrix
                Pp = P - (P @ nn) * nn; Qp = Q - (Q @ nn) * nn
                G2 = np.array([[Pp @ Pp, Pp @ Qp], [Pp @ Qp, Qp @ Qp]]); perp_max = math.sqrt(max(np.linalg.eigvalsh(G2)[-1], 0))
                Jg = np.cos(ths)[:, None] * P + np.sin(ths)[:, None] * Q
                perp_grid = np.linalg.norm(Jg - np.outer(Jg @ nn, nn), axis=1).max()
                par = Jg @ nn; amp_max = np.abs(par).max(); rel = perp_grid / amp_max if amp_max > 0 else float("nan")
                p, q = P @ nn, Q @ nn; A = math.hypot(p, q); th0 = math.atan2(q, p)            # J_par = A cos(theta - th0)
                fit_res = np.abs(par - A * np.cos(ths - th0)).max()
                # |J| Maximum numerisch (Feinsuche um das Gitter-Maximum)
                i0 = np.argmax(np.linalg.norm(Jg, axis=1)); fine = np.linspace(ths[i0] - 0.002, ths[i0] + 0.002, 40001)
                Jf = np.cos(fine)[:, None] * P + np.sin(fine)[:, None] * Q; thstar = fine[np.argmax(np.linalg.norm(Jf, axis=1))]
                tab = thab(a, b, dv); dev_fit = ((th0 - tab + math.pi / 2) % math.pi) - math.pi / 2
                dev_num = ((thstar - tab + math.pi / 2) % math.pi) - math.pi / 2
                sgn = "+" if (P @ nn) * math.cos(tab) + (Q @ nn) * math.sin(tab) > 0 else "-"
                pr(f"  {ln}, delta {dn}, ({a},{b}) {side}: perp_max abs {max(perp_max, perp_grid):.1e}, rel {rel:.1e}; |J_8| = {abs(j8):.1e}; |J_par|(th) = {A:.9f}|cos(th - {deg(th0)%180:.6f} grad)| (Fit-Rest {fit_res:.1e}); "
                   f"theta_ab = {deg(tab)%180:.6f} grad mod 180; theta* (Fit) - theta_ab mod pi = {deg(dev_fit):+.2e} grad; theta* (Feinsuche |J|-Max) - theta_ab = {deg(dev_num):+.2e} grad; J(theta_ab) = {sgn}A n_ab")
                K1[(side, ln, dn, a, b)] = dict(perp=max(perp_max, perp_grid), rel=rel, A=A, dev=dev_fit, devn=dev_num, j8=abs(j8), fit=fit_res)
pr("\n  Zusammenfassung K1 (max ueber Lagen, delta, Paare):")
for side in "LR":
    ks = [v for k, v in K1.items() if k[0] == side]
    pr(f"   {side}: max perp abs {max(v['perp'] for v in ks):.1e}, max perp rel {max(v['rel'] for v in ks):.1e}, max |J_8| {max(v['j8'] for v in ks):.1e}, A in [{min(v['A'] for v in ks):.9f}, {max(v['A'] for v in ks):.9f}], "
       f"max Fit-Rest {max(v['fit'] for v in ks):.1e}, max |theta*-theta_ab| (Fit) {deg(max(abs(v['dev']) for v in ks)):.2e} Grad, (Feinsuche) {deg(max(abs(v['devn']) for v in ks)):.2e} Grad")
# analytische Ursache: <U_a, x U_b> = <x, U_a conj(U_b)> ?
rng = np.random.default_rng(739); w = 0.0
for ln, trip in LAGEN.items():
    U = Ufield(math.pi / 12, trip)
    for (a, b) in PAIRS:
        for _ in range(5):
            x = rng.normal(size=16); w = max(w, abs(U[a] @ Lmat(x) @ U[b] - x @ mul(U[a], conjx(U[b]))))
pr(f"  Kontrolle: <U_a, L(x) U_b> = <x, U_a conj(U_b)> fuer Zufalls-x in R^16 (alle Lagen, delta pi/12, 6 Paare): max Abweichung {w:.1e}")

# ================================================================== K2
banner("K2  Kompression von L(u_theta(k)), k = sum_mu k_mu e_mu (mu=1..7) + k_8 e8: Unterraum, Menge S-allein, Aequivarianz; Zufallspunkte")
# lineare Abbildung k -> M(theta,k) (3x3 reell); H = transfer(M); Zerlegung wie const_analysis (feste Basis, vektorisiert)
cols = []
for z in "STC":
    for k in range(2): cols.append(LBAS[z][k])
for m in CIRC: cols.append(m)
Bm = np.array([vec(m) for m in cols]).T; Bp = np.linalg.pinv(Bm, rcond=1e-12)
def split(H):
    n2 = float(np.sum(np.abs(H) ** 2))
    if n2 < 1e-24: return None
    y = vec(H); co = Bp @ y; part = lambda a, b: Bm[:, a:b] @ co[a:b]; sh = lambda v: float(v @ v / n2)
    return dict(n2=n2, S=sh(part(0, 2)), T=sh(part(2, 4)), C=sh(part(4, 6)), Z=sh(part(6, 9)), rest=sh(y - Bm @ co))
def edge_share(H, a, b):
    c = 3 - a - b; w = np.abs(H) ** 2; n2 = w.sum()
    return float((w[a, b] + w[b, a]) / n2) if n2 > 1e-24 else float("nan")
def Mmat(U, th, k, side="L"):
    A, B, C8 = OPS[side]
    Op = sum(k[m] * (np.cos(th) * A[m] + np.sin(th) * B[m]) for m in range(7)) + k[7] * C8
    return compress(Op, U)
# Kontrolle gegen const_analysis
rr = np.random.default_rng(7390); dchk = 0.0
for ln, trip in LAGEN.items():
    U = Ufield(math.pi / 12, trip)
    for _ in range(5):
        th = rr.uniform(0, 2 * math.pi); k = rr.normal(size=8); H = transfer(Mmat(U, th, k))[0]
        with contextlib.redirect_stdout(io.StringIO()): ref = const_analysis("x", H)
        mine = split(H)
        for kk in ("S", "T", "C", "Z", "rest"): dchk = max(dchk, abs(ref[kk] - mine[kk]))
        # Kompression von L(u_th(k)) direkt gegen Op = L(u_th(k_7)) + k8 L(e8)
        Op = Lmat(u(th, np.concatenate([[0], k[:7], [0] * 8])[:16])) + k[7] * Lmat(E[8]); dchk = max(dchk, np.abs(compress(Op, U) - Mmat(U, th, k)).max())
pr(f"  Kontrolle der vektorisierten Zerlegung und der Operator-Summe gegen const_analysis / Direktbau (3 Lagen, je 5 Zufallspunkte): max Abweichung {dchk:.1e}")

K2R = {}
for ln, trip in LAGEN.items():
    for dn, dv in DEL.items():
        U = Ufield(dv, trip)
        pr(f"\n--- Lage {ln}, delta = {dn} ---")
        vs = {(a, b): nab(trip, a, b) for (a, b) in [(0, 1), (1, 2), (2, 0)]}
        # (a) Rang und Unterraum bei festem theta: Matrix R(theta) (8 x 9): Zeile mu = vec(M_mu(theta))
        def Rmat_(th):
            A, B, C8 = OPS["L"]
            rows = [compress(np.cos(th) * A[m] + np.sin(th) * B[m], U).ravel() for m in range(7)] + [compress(C8, U).ravel()]
            return np.array(rows)
        ranks = []; thr = np.linspace(0, 2 * math.pi, 3600, endpoint=False)
        for th in thr:
            s = np.linalg.svd(Rmat_(th), compute_uv=False); ranks.append(int(np.sum(s > 1e-10)))
        # Feinsuche: Nullstellen von cos(theta - theta_e): Rang faellt
        ths_sing = sorted({round(((thab(a, b, dv) + math.pi / 2) % math.pi), 12) for (a, b) in vs})
        dropped = [(round(deg(t), 4), int(np.sum(np.linalg.svd(Rmat_(t), compute_uv=False) > 1e-10))) for t in ths_sing]
        from collections import Counter
        pr(f"  Rang von k -> Kompression (theta-Gitter 3600): {dict(Counter(ranks))}; bei theta = theta_e + 90 Grad (mod 180) (Feinpunkte, Grad): Rang {dropped} (theta_e = {[round(deg(thab(a, b, dv)) % 180, 4) for (a, b) in vs]} Grad)")
        R0 = Rmat_(0.3); U_, s_, Vt = np.linalg.svd(R0); rk = int(np.sum(s_ > 1e-10)); rowsp = U_[:, :rk]            # k-Raum: Bild-Zeilenraum = span{n_e} ?
        Vm = np.array([vs[e][1:8] for e in vs]); Vm8 = np.hstack([Vm, np.zeros((3, 1))])
        # Abstand des k-Unterraums (nicht-triviale Kompression) vom span{n_a x n_b: 3 Kanten}
        Pn = np.linalg.pinv(Vm8) @ Vm8; Ps = rowsp @ rowsp.T
        pr(f"  Unterraum der k (R^7 + e8) mit Kompression != 0: Dimension {rk}; Abstand zu span{{n_0 x n_1, n_1 x n_2, n_2 x n_0}}: ||P_Raum - P_span|| = {np.linalg.norm(Ps - Pn):.1e}; Kern (Kompression = 0): Dimension {8 - rk} = (R^7 senkrecht zu den 3 Stromrichtungen) + e8")
        pr("    Basis (Zeilen, mu = 1..7, 8): " + "; ".join(f"n_{a}x n_{b} = {np.round(v[1:8], 6).tolist()}" for (a, b), v in vs.items()) + "; e8-Komponente der Kompression: " + f"{np.abs(compress(OPS['L'][2], U)).max():.1e}")
        # (b) Zerlegung der drei Kanten-Stroeme einzeln; Menge S allein
        for (a, b) in [(0, 1), (1, 2), (2, 0)]:
            c = 3 - a - b; th_ab = thab(a, b, dv); k = nab(trip, a, b)[:8].copy(); k = k[:8]; kk = np.concatenate([k[1:8], [0.0]])
            H = transfer(Mmat(U, th_ab, kk))[0]; s = split(H)
            pr(f"   Kante ({a},{b}), theta = theta_ab, k = n_a x n_b: ||H||^2 = {s['n2']:.6f}, S {s['S']:.6f}, T {s['T']:.1e}, C {s['C']:.1e}, Zirk. {s['Z']:.6f}, Rest {s['rest']:.1e}, Anteil auf Kante {{a,b}}: {edge_share(H, a, b):.6f}")
        # (c) Zufallspunkte: theta ~ U[0,2pi), k auf S^6 plus k8 ~ N(0,1)
        rng = np.random.default_rng(739000 + len(K2R)); NS = 12000
        cnt = dict(n=0, S_T_C=0, S_only_edge=0, Sgt=0, edge_ab_only=0, edge_any=0)
        stats = {"S": [], "T": [], "C": [], "Z": []}; tcmax = 0.0; ok_pts = []
        for _ in range(NS):
            th = rng.uniform(0, 2 * math.pi); k7 = rng.normal(size=7); k7 /= np.linalg.norm(k7); k = np.concatenate([k7, [rng.normal()]])
            H = transfer(Mmat(U, th, k))[0]; s = split(H)
            if s is None: continue
            cnt["n"] += 1; tcmax = max(tcmax, s["T"], s["C"])
            ok = s["S"] > 0.1 and s["T"] < 1e-12 and s["C"] < 1e-12
            if ok: cnt["S_T_C"] += 1
            stats["S"].append(s["S"]); stats["T"].append(s["T"]); stats["C"].append(s["C"]); stats["Z"].append(s["Z"])
        pr(f"  Zufall {NS} Punkte (theta gleichverteilt, k auf S^6 + k8): Kompression != 0 in {cnt['n']}; S>0,1 und T,C<1e-12: {cnt['S_T_C']}; max T-Anteil {max(stats['T']):.1e}, max C-Anteil {max(stats['C']):.1e}; S-Anteil min/mittel/max = {min(stats['S']):.4f}/{np.mean(stats['S']):.4f}/{max(stats['S']):.4f}; Zirk.-Anteil min/max {min(stats['Z']):.4f}/{max(stats['Z']):.4f}")
        # Zufall nur mit k = Kombination der drei Stromrichtungen, Kante {a,b}-Traeger: nur Kante (0,1)
        # (d) Traeger auf EINER Kante: k = sum kappa_e v_e + kernel; Kompression Eintrag e: cos(th - th_e) kappa_e. Test: theta-Familie bei k = n_0 x n_1
        fam = []
        for th in np.linspace(0, math.pi, 361):
            k = np.concatenate([nab(trip, 0, 1)[1:8], [0.0]]); H = transfer(Mmat(U, th, k))[0]; s = split(H)
            fam.append((th, s["n2"] if s else 0.0, (s["S"], s["T"], s["C"], s["Z"]) if s else None, edge_share(H, 0, 1) if s else float("nan")))
        nz = [f for f in fam if f[2] is not None and f[1] > 1e-20]
        pr(f"  theta-Familie bei k = n_0 x n_1 (theta in [0,pi], 361 Punkte): ||H||^2 = cos^2(theta - theta_01); {len(nz)} Punkte mit H != 0; dort S in [{min(f[2][0] for f in nz):.6f}, {max(f[2][0] for f in nz):.6f}], T max {max(f[2][1] for f in nz):.1e}, C max {max(f[2][2] for f in nz):.1e}, Zirk. in [{min(f[2][3] for f in nz):.6f}, {max(f[2][3] for f in nz):.6f}], Anteil auf Kante (0,1) in [{min(f[3] for f in nz):.6f}, {max(f[3] for f in nz):.6f}]  -> jede theta ausser theta_01 + 90 Grad liefert dieselbe Kopplung bis auf Skala cos(theta - theta_01)")
        K2R[(ln, dn)] = dict(rank=rk, cnt=cnt, stats=stats)
        # (e) Aequivarianz der Familie ueber c: k_c = sum kappa_e v_e, theta -> theta + 2 pi/3, kappa zyklisch; Pi zyklisch
        def Hof(th, kap):
            ve = [nab(trip, a, b)[1:8] for (a, b) in [(1, 2), (2, 0), (0, 1)]]                    # Kante c = (c+1, c+2)
            k = np.concatenate([sum(kap[c] * ve[c] for c in range(3)), [0.0]]); return transfer(Mmat(U, th, k))[0]
        worst = 0.0; worst_same = 0.0; worst_off = {}
        for _ in range(300):
            th = rng.uniform(0, 2 * math.pi); kap = rng.normal(size=3)
            H0 = Hof(th, kap); H1 = Hof(th + 2 * math.pi / 3, np.roll(kap, 1))
            worst = max(worst, np.abs(H1 - PP @ H0 @ PP.T).max())
            H2 = Hof(th, np.roll(kap, 1)); worst_same = max(worst_same, np.abs(H2 - PP @ H0 @ PP.T).max())
        pr(f"  Aequivarianz der Familie ueber c: H(theta + 2pi/3, kappa zyklisch) = Pi H(theta, kappa) Pi^T (300 Zufallspunkte): max Rest {worst:.1e}; mit festem theta (kein Schritt 2pi/3) und nur kappa zyklisch: max Rest {worst_same:.2f} (nicht aequivariant)")
        # theta-Offset-Familie: theta_c = theta_c(delta) + Dlt, k_c = n_a x n_b  (gleicher Offset fuer alle c)
        offs = {}
        for Dl in (0.0, 0.3, math.pi / 4, 1.0, math.pi / 2 - 0.1):
            wr = 0.0
            for c in range(3):
                a, b = (c + 1) % 3, (c + 2) % 3; a2, b2 = (a + 1) % 3, (b + 1) % 3
                H0 = transfer(Mmat(U, thab(a, b, dv) + Dl, np.concatenate([nab(trip, a, b)[1:8], [0.0]])))[0]
                H1 = transfer(Mmat(U, thab(a2, b2, dv) + Dl, np.concatenate([nab(trip, a2, b2)[1:8], [0.0]])))[0]
                wr = max(wr, np.abs(H1 - PP @ H0 @ PP.T).max())
            offs[round(Dl, 4)] = wr
        pr(f"  Offset-Familie theta_c = theta_ab(c) + D, k = n_a x n_b: Aequivarianz-Rest je D: {{" + ", ".join(f'{k}: {v:.1e}' for k, v in offs.items()) + "}}  -> Aequivarianz legt D nicht fest")
        # (f) Menge mit Traeger nur auf Kante {a,b}: Bedingung kappa_c cos(theta - theta_c) = 0 fuer c = die zwei anderen Kanten; Stichprobe: Zufalls-(theta,kappa) mit Kante-(0,1)-Anteil > 1-1e-12
        e01 = 0; ex = []; rng2 = np.random.default_rng(7391)
        for _ in range(NS):
            th = rng2.uniform(0, 2 * math.pi); k7 = rng2.normal(size=7); k7 /= np.linalg.norm(k7); k = np.concatenate([k7, [rng2.normal()]])
            H = transfer(Mmat(U, th, k))[0]
            if np.sum(np.abs(H) ** 2) > 1e-24 and edge_share(H, 0, 1) > 1 - 1e-12: e01 += 1; ex.append((th, k))
        pr(f"  Zufallspunkte (theta, k) mit Traeger genau auf Kante {{0,1}} (Anteil > 1-1e-12): {e01} von {NS} (erwartet 0 im Zufall: erst durch k in span(n_0 x n_1) + Kern oder theta = theta_e + 90 Grad)")
        # gezielt: k = n_0 x n_1 + kernel + k8 e8 (beliebig), theta beliebig
        okk = 0; tot = 0
        for _ in range(2000):
            th = rng2.uniform(0, 2 * math.pi)
            ker = rng2.normal(size=8)                                                      # Kernanteil: senkrecht zu allen 3 Stromrichtungen
            for e in vs: v = np.concatenate([vs[e][1:8], [0.0]]); ker -= (ker @ v) * v
            k = rng2.uniform(0.2, 1.0) * np.concatenate([nab(trip, 0, 1)[1:8], [0.0]]) + ker; H = transfer(Mmat(U, th, k))[0]; s = split(H); tot += 1
            if s and edge_share(H, 0, 1) > 1 - 1e-12 and s["T"] < 1e-12 and s["C"] < 1e-12 and s["S"] > 0.1: okk += 1
        pr(f"  gezielt k = r n_0 x n_1 + (Kern, inkl. k8), theta zufaellig: Traeger {{0,1}}, T,C < 1e-12, S>0,1 in {okk} von {tot}")
        # (g) Zerlegung fuer verschiedene Gewichte: Kante (0,1) allein -> S 2/3, Zirk. 1/3; alle drei Kanten gleich (theta = Mitte) -> ?
        for lab, kap, th in (("kappa=(0,0,1) = Kante (0,1), beliebiges theta", (0, 0, 1.0), 0.3), ("kappa=(1,1,1), theta=theta_0", (1.0, 1.0, 1.0), thab(1, 2, dv)), ("kappa=(1,-1,0), theta=0.3", (1.0, -1.0, 0.0), 0.3)):
            H = Hof(th, np.array(kap)); s = split(H)
            pr(f"   {lab}: S {s['S']:.6f}, T {s['T']:.1e}, C {s['C']:.1e}, Zirk. {s['Z']:.6f}, Rest {s['rest']:.1e}")
banner("Benutzte Eingaben")
pr("""  Aus dem Bestand: Sedenionen, U_k, Lagen (N),(G+),(G-), delta (k737/k736/H505), Gamma_mu(theta) = L(u_theta(e_mu)), Gamma_8 = L(e8) (k487/H270), Kompression <U_a, Op U_b>, Uebertragung A -> iA (S8),
  Zerlegung S, T, C, Zirkulanten (k732/k737), Kopien-Umlauf Pi (k738).  Neu fuer den Test: Noether-Strom J^mu_ab(theta) = <U_a, Gamma_mu(theta) U_b> (Lesart H258), Familie ueber c als
  (theta + 2pi/3, kappa zyklisch) bzw. theta_ab(c) + D.  Schwellen: 1e-12 (Rest, T, C), S-Anteil > 0,1; keine Schwelle geaendert.""")
pr("Fertig.")
