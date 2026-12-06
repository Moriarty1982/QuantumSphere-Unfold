"""k720 (Test H489): Folgt die Einbahn aus S6 (positive Frequenz der Uhr G)?  Vorab: Vorab_H489.md.
Aufruf aus diesem Ordner:  python3 k720_einbahn_s6_h489.py > k720_out.txt
Kein Urteil, nur Zahlen/Reste. Exakt (sympy) fuer Nullraeume, Eigenraeume, Basisprodukte; numpy (Saat 720) fuer Zufallsproben.
Cayley-Dickson und Wand-Algebra: Code aus k719 (relativ zum Skript geladen)."""
import os, time
import numpy as np
import sympy as sp

HIER = os.path.dirname(os.path.abspath(__file__))
_k719 = open(os.path.join(HIER, "..", "wand_kanal_h488", "k719_wand_kanal_h488.py")).read()
exec(_k719.split("# Muster")[0], globals())   # conj, mul, E, Alg, simp, is_zero, ...
T0 = time.time()
np.set_printoptions(precision=6, suppress=True, linewidth=170)
II = sp.I
rng = np.random.default_rng(720)


def sv(M):
    return np.linalg.svd(M, compute_uv=False)


def nrank(M, tol=1e-9):
    s = sv(M)
    return int((s > tol).sum()) if s.size else 0


def tonp(M):
    return np.array(M.evalf(30).tolist(), dtype=complex)


def sub_rank_equal(B1, B2):
    """Ranks: dim B1, dim B2, dim(B1+B2) -> gleicher Unterraum wenn alle drei gleich (exakt)."""
    r1, r2 = B1.rank(), B2.rank()
    r12 = sp.Matrix.hstack(B1, B2).rank()
    return r1, r2, r12, (r1 == r2 == r12)


def build(n):
    h = n // 2
    gs = [-1] * int(np.log2(n))
    Lb = [sp.Matrix(np.array([mul(E(n, k), E(n, q), gs) for q in range(n)]).T.tolist()) for k in range(n)]
    Rb = [sp.Matrix(np.array([mul(E(n, q), E(n, k), gs) for q in range(n)]).T.tolist()) for k in range(n)]
    return h, gs, Lb, Rb


def Lof(Lb, x):
    n = len(Lb)
    return sum((x[k] * Lb[k] for k in range(n)), sp.zeros(n, n))


def unit_vec(n, k):
    v = sp.zeros(n, 1); v[k] = 1
    return v


def fmt_vec(v):
    return [sp.nsimplify(sp.simplify(z)) for z in v]


print("=" * 100); print("H489 (k720)  Folgt die Einbahn aus S6?  (sympy exakt, numpy Saat 720)"); print("=" * 100)
print("Konvention: komplexe Algebra A_C = A (x) C, Produkt C-bilinear; e = e_{n/2}; Richtungen = Indizes ausser 0, n/2; Kern-Ebene = span{1, e}.")
print("G = -L(e)(1/2 + J_R) = -1/2 L(e) - R(e), J_R = L(e)^-1 R(e); I := R(e) (S6-Einheit nach Vorab, sign(c)=+1); 'aeusseres i' = sp.I.")

DATA = {}
for n in (8, 16):
    h, gs, Lb, Rb = build(n)
    Le, Re = Lb[h], Rb[h]
    dirs = [q for q in range(n) if q not in (0, h)]
    kern = [0, h]
    JR = Le.inv() * Re
    G = -Le * (sp.Rational(1, 2) * sp.eye(n) + JR)
    ev0, ee = unit_vec(n, 0), unit_vec(n, h)
    print("\n" + "#" * 100 + f"\n# n = {n}   e = e_{h}   Richtungen {len(dirs)} (dim)   gs = {gs}\n" + "#" * 100)
    print(f"  Kontrolle: e*e = {mul(E(n,h),E(n,h),gs)[0]:+d}; G == -1/2 L(e) - R(e): {is_zero(G + Le/2 + Re)}; R(e)^2 = -1 auf ganzer Algebra: {is_zero(Re*Re + sp.eye(n))}; L(e)^2 = -1: {is_zero(Le*Le + sp.eye(n))}")
    print(f"  G erhaelt Richtungsraum und Kern (Kopplung Richtungen<->Kern = 0): {is_zero(G.extract(kern, dirs)) and is_zero(G.extract(dirs, kern))}")
    print(f"  L(e)|Richtungen + R(e)|Richtungen = 0 (L = -R auf Richtungen): {is_zero((Le + Re).extract(dirs, dirs))};  G|Richtungen + 1/2 R(e)|Richtungen = 0: {is_zero((G + Re/2).extract(dirs, dirs))}")
    print(f"  G|Kern = {G.extract(kern, kern).tolist()}; G|Kern + 3/2 R(e)|Kern = 0: {is_zero((G + 3*Re/2).extract(kern, kern))}")

    # ------------------------------------------------------------------ Nullraeume N+-
    Nb = {}
    for s in (+1, -1):
        Mx = sp.Matrix.hstack(*[sp.Matrix(mul(E(n, q), E(n, 0), gs).tolist()) + s * II * sp.Matrix(mul(E(n, q), E(n, h), gs).tolist()) for q in dirs])
        ns_ = Mx.nullspace()
        B = sp.zeros(n, len(ns_))
        for t, v in enumerate(ns_):
            for tt, q in enumerate(dirs):
                B[q, t] = v[tt]
        Nb[s] = B
    Rrk = sp.Matrix.hstack(*[sp.Matrix(mul(E(n, q), E(n, 0), gs).tolist()) for q in dirs]).rank()
    # ================================================================== K1
    print("\n" + "=" * 100 + f"\nK1 (n={n}): N+- = {{x in Richtungen (x) C : x*(1 +- i e) = 0}}, Eigenraeume von G\n" + "=" * 100)
    for s in (+1, -1):
        B = Nb[s]
        print(f"  N{'+' if s>0 else '-'}: Dimension {B.shape[1]}; Gleichung x(1 {'+' if s>0 else '-'} i e)=0 <=> R(e) x = {'+' if s>0 else '-'}i x: Rest {sp.simplify((Re*B - s*II*B).norm()) if B.shape[1] else '-'}; G-Eigenwert-Rest je Basisvektor:", end=" ")
        outs = []
        for t in range(B.shape[1]):
            v = B[:, t]
            w = G * v
            idx = [q for q in range(n) if v[q] != 0][0]
            lam = sp.simplify(w[idx] / v[idx])
            outs.append((lam, sp.simplify((w - lam * v).norm())))
        print(outs)
    # Eigenraeume von G auf Richtungen (x) C
    Gd = G.extract(dirs, dirs)
    evs = Gd.eigenvals()
    print(f"  G|Richtungen: Eigenwerte (Vielfachheit) {evs}")
    Eg = {}
    for lam, mult in evs.items():
        ns_ = (Gd - lam * sp.eye(len(dirs))).nullspace()
        B = sp.zeros(n, len(ns_))
        for t, v in enumerate(ns_):
            for tt, q in enumerate(dirs):
                B[q, t] = v[tt]
        Eg[lam] = B
        print(f"     Eigenwert {lam}: algebraische Vielfachheit {mult}, Eigenraumdimension {len(ns_)}")
    for s in (+1, -1):
        for lam, B in Eg.items():
            r1, r2, r12, eq = sub_rank_equal(Nb[s], B)
            print(f"  Unterraumvergleich N{'+' if s>0 else '-'} (dim {r1}) gegen Eigenraum G={lam} (dim {r2}): dim(Summe) = {r12}; gleich: {eq}")
    # Kern: Eigenvektoren 1 -+ i e
    print("  G auf dem Kern (komplex):")
    for nm, v in (("1 - i e", ev0 - II * ee), ("1 + i e", ev0 + II * ee)):
        w = G * v
        lam = sp.simplify(w[0] / v[0])
        print(f"     G ({nm}) = {lam} * ({nm}); Rest {sp.simplify((w - lam * v).norm())}; R(e)({nm}) = {sp.simplify((Re*v)[0]/v[0])} * ({nm}) (Rest {sp.simplify((Re*v - sp.simplify((Re*v)[0]/v[0])*v).norm())})")
    # x*x symbolisch
    for s in (+1, -1):
        B = Nb[s]
        cs = sp.symbols(f'c1:{B.shape[1]+1}')
        x = sum((cs[t] * B[:, t] for t in range(B.shape[1])), sp.zeros(n, 1))
        xx = (Lof(Lb, x) * x).applyfunc(sp.expand)
        print(f"  N{'+' if s>0 else '-'}: allgemeines Element x = sum c_t b_t (c_t symbolisch, komplex): x*x = {'0 (exakt, alle Komponenten Null)' if all(z == 0 for z in xx) else xx.T.tolist()}")
        # Zufallsproben
        mx = 0.0
        Bn = tonp(B)
        Lbn = [np.array(m.tolist(), dtype=float) for m in Lb]
        for _ in range(200):
            c = rng.normal(size=B.shape[1]) + 1j * rng.normal(size=B.shape[1])
            xn = Bn @ c
            Lx = sum(xn[k] * Lbn[k] for k in range(n))
            mx = max(mx, np.abs(Lx @ xn).max() / np.linalg.norm(xn) ** 2)
        print(f"     200 Zufallsproben: max |x*x| / |x|^2 = {mx:.2e}")
    DATA[n] = dict(h=h, gs=gs, Lb=Lb, Rb=Rb, Le=Le, Re=Re, dirs=dirs, JR=JR, G=G, Nb=Nb, Rrk=Rrk)
    D = DATA[n]
    # numpy-Versionen
    Lbn = [np.array(m.tolist(), dtype=float) for m in Lb]
    Rbn = [np.array(m.tolist(), dtype=float) for m in Rb]
    Gn = np.array(G.tolist(), dtype=float)
    Nn = {s: tonp(Nb[s]) for s in (+1, -1)}
    iota = np.zeros((n, 2)); iota[0, 0] = 1; iota[h, 1] = 1
    iotas = sp.zeros(n, 2); iotas[0, 0] = 1; iotas[h, 1] = 1

    def Lx_(x):
        return sum(x[k] * Lbn[k] for k in range(n))

    def Rx_(x):
        return sum(x[k] * Rbn[k] for k in range(n))

    def rnd(s):
        c = rng.normal(size=Nn[s].shape[1]) + 1j * rng.normal(size=Nn[s].shape[1])
        return Nn[s] @ c

    # ================================================================== K2
    print("\n" + "=" * 100 + f"\nK2 (n={n}): x = a + b, a in N+, b in N-: Rang L_x|Kern-Ebene (x) C (n x 2-Abbildung L_x iota)\n" + "=" * 100)
    ranks = []; smin = []; sres = []
    for _ in range(200):
        a, b = rnd(+1), rnd(-1)
        x = a + b
        M = Lx_(x) @ iota
        s_ = sv(M)
        ranks.append(nrank(M, 1e-9)); smin.append(s_.min() / np.linalg.norm(x)); sres.append(s_.max() / np.linalg.norm(x))
    print(f"  200 Zufallsproben (komplexe Koeffizienten, a,b != 0): Rang-Verteilung {dict(zip(*np.unique(ranks, return_counts=True)))}; kleinster Singulaerwert (normiert |x|=1): min {min(smin):.4f}, Median {np.median(smin):.4f}, max {max(smin):.4f}; groesster Sing.-Wert min {min(sres):.4f}")
    print(f"  Ausnahmen (Rang < 2): {sum(1 for r in ranks if r < 2)} von 200")
    # Mit Betrags-Skalierung a,b unterschiedlich gross (Robustheit)
    rk2 = []
    for sc in (1e-3, 1e3):
        for _ in range(20):
            a, b = rnd(+1), sc * rnd(-1)
            M = Lx_(a + b) @ iota
            rk2.append(nrank(M / np.linalg.norm(M), 1e-9))
    print(f"  Robustheit (|b|/|a| ~ 1e-3 bzw. 1e3, je 20 Proben, relative Schwelle 1e-9): Raenge {dict(zip(*np.unique(rk2, return_counts=True)))}")
    # exakt: x = A a + B b symbolisch
    Asym, Bsym = sp.symbols('A B')
    a0 = Nb[+1][:, 0] + 2 * Nb[+1][:, 1] - Nb[+1][:, 2]
    b0 = 3 * Nb[-1][:, 0] - Nb[-1][:, 1] + Nb[-1][:, 2]
    xs = Asym * a0 + Bsym * b0
    Mk = (Lof(Lb, xs) * iotas).applyfunc(sp.expand)
    # 2x2-Minoren der n x 2 Matrix
    minors = set()
    for r1 in range(n):
        for r2 in range(r1 + 1, n):
            d = sp.factor(sp.expand(Mk[r1, 0] * Mk[r2, 1] - Mk[r1, 1] * Mk[r2, 0]))
            if d != 0:
                minors.add(d)
    print(f"  exakt, x = A a0 + B b0 (a0 = b1+2b2-b3 in N+, b0 = 3b1-b2+b3 in N-): verschiedene nichtverschwindende 2x2-Minoren von L_x iota: {sorted(map(str, minors))[:6]}{' ...' if len(minors) > 6 else ''}  (Anzahl {len(minors)})")
    gcd = sp.gcd_list(list(minors)) if minors else None
    print(f"     ggT aller Minoren (Rang < 2 genau dort, wo alle Minoren verschwinden): {gcd}")
    zs = sp.solve([sp.expand(m) for m in minors], [Asym, Bsym], dict=True) if minors else []
    print(f"     Loesungen A,B (alle Minoren = 0): {zs}")
    for s in (+1, -1):
        B_ = Nb[s]
        for lab, v in (("Basisvektor 1", B_[:, 0]), ("allgemeines Element (1,2,-1,...)", sum(((t % 3 + 1) * (-1) ** t * B_[:, t] for t in range(B_.shape[1])), sp.zeros(n, 1)))):
            M = Lof(Lb, v) * iotas
            ns_ = M.nullspace()
            nv = [list(sp.simplify(w / w[0])) for w in ns_] if ns_ else []
            rest_ok = [sp.simplify((M * w).norm()) for w in ns_]
            print(f"  reines {'a in N+' if s>0 else 'b in N-'} ({lab}): Rang L_x|Kern-Ebene = {M.rank()}; Kern (x0, xe) ~ {nv}; Rest {rest_ok}")
    # ================================================================== K3
    print("\n" + "=" * 100 + f"\nK3 (n={n}): ruhender Kern-Zustand, G-Eigenwert, Frequenzvorzeichen\n" + "=" * 100)
    print("  Definition: G v = lam v;  'Frequenz' omega := i*lam (lam = -i*omega, Faktor exp(lam t) = exp(-i omega t)); omega>0 'positive Frequenz'.")
    res = {}
    for s in (+1, -1):
        v = Nb[s][:, 0]
        M = Lof(Lb, v) * iotas
        nsv = M.nullspace()
        w = iotas * nsv[0]
        w = sp.simplify(w / w[0])
        Gw = G * w
        lam_w = sp.simplify(Gw[0] / w[0]); rest = sp.simplify((Gw - lam_w * w).norm())
        lam_m = sp.simplify((G * v)[[q for q in range(n) if v[q] != 0][0]] / v[[q for q in range(n) if v[q] != 0][0]])
        Iw = Re * w; mu_w = sp.simplify(Iw[0] / w[0]) if w[0] != 0 else None
        Iv = Re * v; idx = [q for q in range(n) if v[q] != 0][0]; mu_m = sp.simplify(Iv[idx] / v[idx])
        res[s] = (w, lam_w, lam_m)
        print(f"  Mode aus N{'+' if s>0 else '-'}: ruhender Kern-Vektor w = {list(w[kern, 0])} (Index 0, {h}); w ist G-Eigenvektor: Rest {rest}, Eigenwert lam_w = {lam_w};  Mode G-Eigenwert lam_m = {lam_m}")
        print(f"      aeusseres i:  omega_Mode = i*lam_m = {sp.simplify(II*lam_m)};  omega_ruhend = i*lam_w = {sp.simplify(II*lam_w)};  Vorzeichen gleich: {sp.sign(sp.re(sp.simplify(II*lam_m))) == sp.sign(sp.re(sp.simplify(II*lam_w)))}")
        print(f"      I = R(e):     I Mode = {mu_m} * Mode; I w = {mu_w} * w;  G = -omega I auf Kern: omega_ruhend = {sp.simplify(II*lam_w)} (mit I-Eigenwert {mu_w} der Zustand ist {'I-holomorph (+i)' if mu_w == II else 'I-antiholomorph (-i)'}; Mode ist {'I-holomorph (+i)' if mu_m == II else 'I-antiholomorph (-i)'})")
    # Vergleich beider N: ruhende Zustaende verschieden?
    print(f"  ruhende Zustaende: N+ -> {list(res[+1][0][kern,0])}, N- -> {list(res[-1][0][kern,0])}; verschieden: {sp.simplify(res[+1][0][h]) != sp.simplify(res[-1][0][h])}")
    # alle Moden eines Vorzeichens lassen denselben Zustand ruhen (200 Proben)
    for s in (+1, -1):
        dev = 0.0
        w0 = np.array(res[s][0].tolist(), dtype=complex).ravel()
        for _ in range(200):
            x = rnd(s)
            M = Lx_(x) @ iota
            u_, s_, vh = np.linalg.svd(M)
            nullvec = vh.conj().T[:, -1]
            # Nullvektor (x0,xe) ~ (1, c)
            cvec = nullvec / nullvec[0]
            dev = max(dev, abs(cvec[1] - w0[h]), s_[-1] / np.linalg.norm(x))
        print(f"  N{'+' if s>0 else '-'}: 200 Zufallsmoden, max(|ruhender Zustand - w|, kleinster Sing.-Wert) = {dev:.2e}")
    # I = R(e) als komplexe Struktur auf reeller Algebra
    print("  --- I = R(e) als komplexe Struktur auf der REELLEN Algebra ---")
    Gdir = Gn[np.ix_(dirs, dirs)]; Idir = np.array(Re.extract(dirs, dirs).tolist(), dtype=float)
    Gk = Gn[np.ix_(kern, kern)]; Ik = np.array(Re.extract(kern, kern).tolist(), dtype=float)
    for nm, Gm, Im in (("Richtungen", Gdir, Idir), ("Kern", Gk, Ik)):
        om = -np.trace(Im.T @ Gm) / np.trace(Im.T @ Im)
        print(f"     {nm}: Fit G = -omega I: omega = {om:.6f}, Rest ||G + omega I|| = {np.abs(Gm + om * Im).max():.2e}; I^2 = -1: {np.abs(Im @ Im + np.eye(len(Im))).max():.1e}")
    print("     => reelle Unterraeume mit G = -omega I, omega > 0: Richtungen (omega s.o.) und Kern; omega < 0: keiner (reell).")
    print("     Komplexifizierung: Projektoren P(+) = (1 - i I)/2 (I x = +i x), P(-) = (1 + i I)/2 (I x = -i x); Frequenz nach Faktor exp(-i omega t) bei G = -omega I.")
    Pp = (np.eye(n) - 1j * np.array(Re.tolist(), dtype=float)) / 2; Pm = (np.eye(n) + 1j * np.array(Re.tolist(), dtype=float)) / 2
    for s in (+1, -1):
        B = Nn[s]
        print(f"     N{'+' if s>0 else '-'}: |P(+)x - x| = {np.abs(Pp @ B - B).max():.1e}, |P(-)x - x| = {np.abs(Pm @ B - B).max():.1e}  (N{'+' if s>0 else '-'} liegt im I = {'+i' if s>0 else '-i'}-Raum: {np.abs((Pp if s>0 else Pm) @ B - B).max() < 1e-9})")
    wp = np.array((ev0 + II * ee).tolist(), dtype=complex).ravel(); wm = np.array((ev0 - II * ee).tolist(), dtype=complex).ravel()
    print(f"     Kern: 1 + i e: P(-)-Raum ({np.abs(Pm @ wp - wp).max() < 1e-9}), G-Eigenwert {np.round((Gn @ wp)[0] / wp[0], 6)}; 1 - i e: P(+)-Raum ({np.abs(Pp @ wm - wm).max() < 1e-9}), G-Eigenwert {np.round((Gn @ wm)[0] / wm[0], 6)}")
    # Positive-Frequenz-Vergleich: Mode N+ (I=+i) vs ruhend (1+ie, I=-i)
    print("     Vorzeichenvergleich (I-Lesart): Mode N+ hat I=+i, ruhender Zustand (1 + i e) hat I=-i  -> I-Eigenwerte entgegengesetzt; analog N- (I=-i) gegen 1 - i e (I=+i).")
    # ================================================================== K4
    print("\n" + "=" * 100 + f"\nK4 (n={n}): Produkte, Rang und Nilpotenz von L_x, R_x\n" + "=" * 100)
    # exakte Basisprodukte
    Bp, Bm = Nb[+1], Nb[-1]
    ke = sp.Matrix.hstack(ev0, ee)
    def classify(v):
        """Zerlegung v = kern + N+ + N- exakt (Basis ke, Bp, Bm); Rest."""
        Bas = sp.Matrix.hstack(ke, Bp, Bm)
        if Bas.shape[1] == n:
            c = Bas.LUsolve(v)
        else:
            c = (Bas.H * Bas).LUsolve(Bas.H * v)
        c = c.applyfunc(sp.simplify)
        kp = c[:2, :]; cp = c[2:2 + Bp.shape[1], :]; cm = c[2 + Bp.shape[1]:, :]
        res_ = sp.simplify((Bas * c - v).norm())
        return (not all(z == 0 for z in kp)), (not all(z == 0 for z in cp)), (not all(z == 0 for z in cm)), res_
    for nm, (Bs1, Bs2) in (("N+ x N+", (Bp, Bp)), ("N- x N-", (Bm, Bm)), ("N+ x N-", (Bp, Bm)), ("N- x N+", (Bm, Bp))):
        cnt = dict(null=0, kern=0, Np=0, Nm=0, mixed=0); maxres = 0
        tot = 0
        for s_ in range(Bs1.shape[1]):
            for t_ in range(Bs2.shape[1]):
                pr = (Lof(Lb, Bs1[:, s_]) * Bs2[:, t_]).applyfunc(sp.simplify)
                tot += 1
                if all(z == 0 for z in pr):
                    cnt['null'] += 1; continue
                k_, p_, m_, r_ = classify(pr)
                maxres = max(maxres, float(sp.N(r_)))
                key = ('kern' if k_ and not p_ and not m_ else 'Np' if p_ and not k_ and not m_ else 'Nm' if m_ and not k_ and not p_ else 'mixed')
                cnt[key] += 1
        print(f"  exakte Basisprodukte {nm}: {tot} Paare: Produkt = 0: {cnt['null']}; nur Kern-Anteil: {cnt['kern']}; nur N+-Anteil: {cnt['Np']}; nur N--Anteil: {cnt['Nm']}; gemischt: {cnt['mixed']}; max Zerlegungsrest {maxres:.1e}")
    # Zufallsproben: Normen der Anteile
    Basn = np.hstack([iota, Nn[+1], Nn[-1]])
    def decomp(v):
        c, *_ = np.linalg.lstsq(Basn, v, rcond=None)
        rest = np.linalg.norm(Basn @ c - v)
        kp = np.linalg.norm(c[:2] @ iota.T) if False else np.linalg.norm(iota @ c[:2])
        pp = np.linalg.norm(Nn[+1] @ c[2:2 + Nn[+1].shape[1]]); pm = np.linalg.norm(Nn[-1] @ c[2 + Nn[+1].shape[1]:])
        return kp, pp, pm, rest, np.linalg.norm(v)
    for nm, (s1, s2) in (("x,y in N+", (+1, +1)), ("x in N+, y in N-", (+1, -1)), ("x in N-, y in N+", (-1, +1)), ("x,y in N-", (-1, -1))):
        out = []
        for _ in range(200):
            x, y = rnd(s1), rnd(s2)
            out.append(decomp(Lx_(x) @ y) + (np.linalg.norm(x) * np.linalg.norm(y),))
        out = np.array(out)
        print(f"  {nm} (200 Proben): |xy|/(|x||y|) max {np.max(out[:,4]/out[:,5]):.2e}; Kern-Anteil max {out[:,0].max():.2e}; N+-Anteil max {out[:,1].max():.2e}; N--Anteil max {out[:,2].max():.2e}; Zerlegungsrest max {out[:,3].max():.1e}")
    # Rang / Nilpotenz von L_x und R_x auf ganz C^n
    for opn, Op in (("L_x", Lx_), ("R_x", Rx_)):
        for s in (+1, -1):
            rk1, rk2_, rk3, mx2, mx3 = [], [], [], 0.0, 0.0
            for _ in range(200):
                x = rnd(s)
                Mx = Op(x)
                sc = np.linalg.norm(Mx, 2)
                rk1.append(nrank(Mx / sc, 1e-9)); P2 = Mx @ Mx; rk2_.append(nrank(P2 / max(np.linalg.norm(P2, 2), 1e-300), 1e-9) if np.linalg.norm(P2, 2) > 1e-9 * sc ** 2 else 0)
                mx2 = max(mx2, np.abs(P2).max() / sc ** 2); P3 = P2 @ Mx; mx3 = max(mx3, np.abs(P3).max() / sc ** 3)
            print(f"  {opn}, x in N{'+' if s>0 else '-'} (200 Proben): Rang {dict(zip(*np.unique(rk1, return_counts=True)))}; Rang({opn}^2) {dict(zip(*np.unique(rk2_, return_counts=True)))}; max|{opn}^2|/|{opn}|^2 = {mx2:.2e}; max|{opn}^3|/|{opn}|^3 = {mx3:.2e}  -> {opn}^2 = 0: {mx2 < 1e-10}, {opn}^3 = 0: {mx3 < 1e-10}")
    # gemischtes x = a+b
    for opn, Op in (("L_x", Lx_), ("R_x", Rx_)):
        r1, mx2 = [], 0.0
        for _ in range(100):
            x = rnd(+1) + rnd(-1)
            Mx = Op(x); sc = np.linalg.norm(Mx, 2)
            r1.append(nrank(Mx / sc, 1e-9)); mx2 = max(mx2, np.abs(Mx @ Mx).max() / sc ** 2)
        print(f"  {opn}, x = a + b gemischt (100 Proben): Rang {dict(zip(*np.unique(r1, return_counts=True)))}; max|{opn}^2|/|{opn}|^2 = {mx2:.2e}")
    # exakt Rang L_x fuer allgemeines x in N+ (symbolisch, ein Beispiel)
    for s in (+1, -1):
        v = sum((((t % 3) + 1) * B_ for t, B_ in enumerate([Nb[s][:, t] for t in range(Nb[s].shape[1])])), sp.zeros(n, 1))
        Lv = Lof(Lb, v)
        print(f"  exakt (festes x in N{'+' if s>0 else '-'}, Koeffizienten 1,2,3,1,..): Rang L_x = {Lv.rank()}, Rang L_x^2 = {(Lv*Lv).rank()}, L_x^2 = 0: {is_zero(Lv*Lv)}; Rang R_x = {Lof(Rb, v).rank()}, R_x^2 = 0: {is_zero(Lof(Rb, v)**2)}")
    # ================================================================== K5
    print("\n" + "=" * 100 + f"\nK5 (n={n}): Viertelphase V_C = 1/2(1+C) + i 1/2(1-C), C = diag(1 | -1) auf den Haelften\n" + "=" * 100)
    Cd = np.diag([1.0] * h + [-1.0] * h); Vn = 0.5 * (np.eye(n) + Cd) + 1j * 0.5 * (np.eye(n) - Cd)
    print(f"  V_C = diag({[complex(z).real if abs(complex(z).imag) < 1e-12 else complex(z) for z in np.diag(Vn)]}); Kern (Indizes 0,{h}): diag(1, i)")
    def subspace_real(B):
        """B (n x d) spannt reellen Unterraum <=> Rang [B | conj B] = d."""
        return nrank(np.hstack([B, B.conj()]), 1e-9), B.shape[1]
    for s in (+1, -1):
        B = Nn[s]; VB = Vn @ B
        r, d = subspace_real(VB); r0, _ = subspace_real(B)
        print(f"  N{'+' if s>0 else '-'}: dim {d}; Rang[N | conj N] = {r0} (reell, wenn = {d}); Rang[V N | conj(V N)] = {r} (reell, wenn = {d})")
    wm_ = ev0 - II * ee; wp_ = ev0 + II * ee
    Vwm = Vn @ np.array(wm_.tolist(), dtype=complex).ravel(); Vwp = Vn @ np.array(wp_.tolist(), dtype=complex).ravel()
    print(f"  V_C(1 - i e) = {np.round(Vwm[[0, h]], 6).tolist()} (Index 0, {h}) ~ 1 + e: {np.allclose(Vwm[h], Vwm[0])}; V_C(1 + i e) = {np.round(Vwp[[0, h]], 6).tolist()} ~ 1 - e: {np.allclose(Vwp[h], -Vwp[0])}")
    print("  Gewoehnliches Produkt (V x)*(1 +- e): kleinster Singulaerwert der Abbildung x -> (V x)(1 + t e) auf N+ bzw. N- (Basis orthonormiert, Spaltenraum in C^n; 0 <=> Rest 0 fuer alle x):")
    for s in (+1, -1):
        Q, _ = np.linalg.qr(Nn[s])
        for t in (+1, -1):
            M = np.column_stack([Rx_(np.eye(n)[:, 0] + t * np.eye(n)[:, h]) @ (Vn @ Q[:, j]) for j in range(Q.shape[1])])
            ss = sv(M)
            print(f"     x in N{'+' if s>0 else '-'}, (V x)(1 {'+' if t>0 else '-'} e): kleinster Sing.-Wert {ss.min():.6f}, groesster {ss.max():.6f}; Rang {nrank(M)} von {Q.shape[1]}")
    # Zusatz: auch mit L-Variante (1+-e)*(Vx)
    print("  Gegenpruefung linkes Produkt (1 +- e)*(V x): kleinster/groesster Sing.-Wert")
    for s in (+1, -1):
        Q, _ = np.linalg.qr(Nn[s])
        for t in (+1, -1):
            M = np.column_stack([Lx_(np.eye(n)[:, 0] + t * np.eye(n)[:, h]) @ (Vn @ Q[:, j]) for j in range(Q.shape[1])])
            ss = sv(M)
            print(f"     x in N{'+' if s>0 else '-'}, (1 {'+' if t>0 else '-'} e)(V x): {ss.min():.6f} / {ss.max():.6f}")
    # ================================================================== K6
    print("\n" + "=" * 100 + f"\nK6 (n={n}): (1/2 + J_R) auf ruhendem Kern-Vektor und auf L_x(anderer Kern-Eigenvektor)\n" + "=" * 100)
    g = sp.Rational(1, 2) * sp.eye(n) + JR
    for s in (+1, -1):
        w, lam_w, _ = res[s]
        # ruhend fuer N+: 1 + i e ; anderer Eigenvektor 1 - i e (N-: umgekehrt)
        other = ev0 - s * II * ee
        v = Nb[s][:, 0] + 2 * Nb[s][:, 1] - Nb[s][:, 2]
        t_ = (Lof(Lb, v) * other).applyfunc(sp.simplify)
        gw = (g * w).applyfunc(sp.simplify)
        ew = sp.simplify(gw[0] / w[0])
        idx = [q for q in range(n) if t_[q] != 0][0]
        gt = (g * t_).applyfunc(sp.simplify)
        et = sp.simplify(gt[idx] / t_[idx])
        print(f"  x in N{'+' if s>0 else '-'}: ruhend w = {list(w[kern,0])}: (1/2+J_R) w = {ew} w (Rest {sp.simplify((gw - ew*w).norm())}); x*(anderer Kern-Vektor {list(other[kern,0])}) = t, |t|^2 = {sp.simplify(t_.dot(t_.conjugate()))}, t in Richtungen: {all(t_[q]==0 for q in kern)}: (1/2+J_R) t = {et} t (Rest {sp.simplify((gt - et*t_).norm())}); Verhaeltnis et/ew = {sp.simplify(et/ew)}")
    import mpmath as mp
    kk = sp.Symbol('kk', integer=True, positive=True)
    print(f"  Sum_(k>=1) 2*3^-k = {sp.summation(2 * sp.Rational(1, 3)**kk, (kk, 1, sp.oo))}; (1/2) ln 3 = {float(sp.log(3)/2):.7f}")

# ====================================================================== Kontrolle Wand-Algebra
print("\n" + "=" * 100 + "\nKontrolle Wand-Algebra (aus k719): Einbahn-Erzeuger = Eigenraeume von G_X (-1/2 bzw. +1/2); L_n^2 = 0\n" + "=" * 100)
import itertools
walls = [Alg("eine Wand (GS=[+1,-1], Spiegel j)", [+1, -1], 1)]
for g12 in itertools.product((+1, -1), repeat=2):
    walls.append(Alg(f"drei Waende, Muster {tuple(list(g12) + [+1])}, X = e4", list(g12) + [+1], 4))
for A in walls:
    A.LS, A.RS = A.L(A.S), A.R(A.S); A.JR = A.LS.inv() * A.RS
    A.G = -sp.Rational(1, 2) * A.LS - A.RS
    A.ep, A.em = (A.one + A.S) / 2, (A.one - A.S) / 2
A1 = walls[0]
iv, jv = sp.Matrix(E(4, 2).tolist()), sp.Matrix(E(4, 1).tolist())
npl = A1.L(A1.L(A1.em) * iv) * A1.ep
nmi = A1.L(A1.L(A1.ep) * iv) * A1.em
print(f"  {A1.name}: n+ = e- i e+ = {npl.T.tolist()}, n- = e+ i e- = {nmi.T.tolist()}")
for nm, u in (("n+", npl), ("n-", nmi)):
    Lu = A1.L(u)
    print(f"    {nm}: L_u^2 = 0: {is_zero(Lu*Lu)}; u*u = {sp.simplify((Lu*u).T)}; Rang L_u = {Lu.rank()}; G_X-Eigenvektor: {[sp.simplify((A1.G*u)[q]/u[q]) for q in range(4) if u[q]!=0][:1]}, Rest {sp.simplify((A1.G*u - sp.simplify((A1.G*u)[[q for q in range(4) if u[q]!=0][0]]/u[[q for q in range(4) if u[q]!=0][0]])*u).norm())}; annulliert {'e-' if nm=='n+' else 'e+'}: {is_zero(Lu*(A1.em if nm=='n+' else A1.ep))}")
for A in walls[1:]:
    print(f"  {A.name}:")
    for lam, lab in ((sp.Rational(-1, 2), "-1/2"), (sp.Rational(1, 2), "+1/2")):
        ns_ = (A.G - lam * sp.eye(A.n)).nullspace()
        # Einbahn-Test: L_v^2 = 0 fuer alle Basisvektoren und ein Zufallselement
        cs = [sp.Integer(c) for c in (1, 2, -1)]
        vgen = sum((cs[t] * ns_[t] for t in range(len(ns_))), sp.zeros(A.n, 1))
        ann = [is_zero(A.L(v) * A.ep) or is_zero(A.L(v) * A.em) for v in ns_]
        print(f"     Eigenraum G_X = {lab}: Dim {len(ns_)}; je Basisvektor L_v^2 = 0: {[is_zero(A.L(v)*A.L(v)) for v in ns_]}; L_v^2 = 0 fuer (1,2,-1)-Kombination: {is_zero(A.L(vgen)*A.L(vgen))}; v*v = 0: {is_zero(A.L(vgen)*vgen)}; annulliert e+ oder e- (ganze Basis): {ann}; Rang L_v: {A.L(vgen).rank()}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k720.")
