"""k721 (Test H490): Ist das Paar „ruhend und getragen“ das Gewicht-2-Paar aus H474?  Vorab: Vorab_H490.md.
Aufruf aus diesem Ordner:  python3 k721_ruhend_getragen_h490.py > k721_out.txt
Kein Urteil, nur Zahlen/Reste. sympy exakt fuer Raeume, Eigenvektoren, Proportionalitaeten; numpy (Saat 721) fuer Zufallsproben.
Cayley-Dickson (alle g = -1), e = e_{n/2}, G = -1/2 L(e) - R(e) wie k720; J_B = L(e) C, C = diag(1|-1) auf den Haelften (k715/k718)."""
import time
import numpy as np
import sympy as sp
import mpmath as mp

T0 = time.time()
rng = np.random.default_rng(721)
II = sp.I
R2 = sp.Rational
np.set_printoptions(precision=6, suppress=True, linewidth=170)


def conj_(x):
    n = len(x)
    if n == 1:
        return x.copy()
    h = n // 2
    return np.concatenate([conj_(x[:h]), -x[h:]])


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g, rest = gs[-1], gs[:-1]
    return np.concatenate([mul(a, c, rest) + g * mul(conj_(d), b, rest), mul(d, a, rest) + mul(b, conj_(c), rest)])


def E(n, k):
    e = np.zeros(n, dtype=int)
    e[k] = 1
    return e


def Lof(Lb, x):
    return sum((x[k] * Lb[k] for k in range(len(Lb))), sp.zeros(len(Lb), len(Lb)))


def iszero(v):
    return all(sp.simplify(z) == 0 for z in v)


def prop_exact(w, ref):
    """Faktor c mit w = c*ref (exakt) oder None; 'Null' wenn w = 0."""
    if iszero(w):
        return "Null"
    idx = [q for q in range(len(ref)) if sp.simplify(ref[q]) != 0][0]
    c = sp.simplify(w[idx] / ref[idx])
    return c if iszero(w - c * ref) else None


def tonp(M):
    return np.array(M.evalf(30).tolist(), dtype=complex)


def nrank(M, tol=1e-9):
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol).sum()) if s.size else 0


def rank_cat(*Ms):
    return sp.Matrix.hstack(*Ms).rank()


def rel_space(B, Bp, Bm):
    """Bild-Basis B gegen N+ (Bp), N- (Bm): exakte Rangvergleiche."""
    r = B.rank() if B.shape[1] else 0
    d = Bp.shape[1]
    if r == 0:
        return "0"
    if r == rank_cat(B, Bp) == d == Bp.rank():
        return "= N+"
    if r == rank_cat(B, Bm) == d == Bm.rank():
        return "= N-"
    return f"weder N+ noch N- (dim Bild {r}; dim(Bild+N+) = {rank_cat(B, Bp)}, dim(Bild+N-) = {rank_cat(B, Bm)})"


def cmp_str(lhs, rhs):
    ln = [np.linalg.norm(a) for a in lhs]; rn = [np.linalg.norm(a) for a in rhs]
    if max(ln) < 1e-10 and max(rn) < 1e-10:
        return "0 = 0"
    idx = [i for i, r in enumerate(rn) if r > 1e-10]
    nz = sum(1 for i in range(len(lhs)) if rn[i] <= 1e-10 and ln[i] > 1e-10)
    if not idx:
        return f"rechts 0, links != 0 (max|links| = {max(ln):.3g})"
    cs = np.array([np.vdot(rhs[i], lhs[i]) / np.vdot(rhs[i], rhs[i]) for i in idx])
    cb = cs.mean()
    spread = np.abs(cs - cb).max()
    res = max(np.linalg.norm(lhs[i] - cb * rhs[i]) / (ln[i] + rn[i]) for i in range(len(lhs)))
    fest = spread < 1e-9 and res < 1e-9 and nz == 0
    cstr = f"{cb.real:+.5g}{cb.imag:+.5g}i"
    return f"c = {cstr}, Streuung {spread:.1e}, Rest {res:.1e}" + (f", {nz} Proben rechts 0/links !=0" if nz else "") + ("  [fest]" if fest else "  [nicht fest]")


def build(n):
    h = n // 2
    gs = [-1] * int(np.log2(n))
    Lb = [sp.Matrix(np.array([mul(E(n, k), E(n, q), gs) for q in range(n)]).T.tolist()) for k in range(n)]
    Rb = [sp.Matrix(np.array([mul(E(n, q), E(n, k), gs) for q in range(n)]).T.tolist()) for k in range(n)]
    return h, gs, Lb, Rb


def unit(n, k):
    v = sp.zeros(n, 1); v[k] = 1
    return v


print("=" * 100); print("H490 (k721)  Ruhend und getragen = Gewicht-2-Paar aus H474?  (sympy exakt, numpy Saat 721)"); print("=" * 100)
print("Konventionen: A_C = A (x) C, Produkt C-bilinear; e = e_{n/2}; N+ = {x in Richtungen: x(1 + i e) = 0} (R(e)x = +i x), N- mit 1 - i e (R(e)x = -i x).")
print("r+ := 1 + i e (ruht unter N+), r- := 1 - i e (ruht unter N-). 'ruhend' = Nullvektor von L_x auf Kern-Ebene, 'getragen' = x*(anderer Kern-Eigenvektor).")
print("Abbildungen A: J_B = L(e)C, X = R(e)C, C, kappa = diag(1,-1,...,-1), kappa J_B, J_L = L(e)^-1 R(e); 'lin' = A x, 'anti' = A conj(x) (komplexe Konjugation der Koeffizienten).")

for n in (8, 16):
    h, gs, Lb, Rb = build(n)
    Le, Re = Lb[h], Rb[h]
    Id = sp.eye(n)
    dirs = [q for q in range(n) if q not in (0, h)]
    kern = [0, h]
    JR = Le.inv() * Re
    G = -Le * (R2(1, 2) * Id + JR)
    Cm = sp.diag(*([1] * h + [-1] * h))
    kap = sp.diag(*([1] + [-1] * (n - 1)))
    JB = Le * Cm
    ops = {"J_B": JB, "X=R(e)C": Re * Cm, "C": Cm, "kappa": kap, "kappa.J_B": kap * JB, "J_L": JR}
    ev0, ee = unit(n, 0), unit(n, h)
    rp, rm = ev0 + II * ee, ev0 - II * ee
    Lbn = [np.array(m.tolist(), dtype=float) for m in Lb]
    Lx_ = lambda x: sum(x[k] * Lbn[k] for k in range(n))
    print("\n" + "#" * 100 + f"\n# n = {n}   e = e_{h}   Richtungen (dim) {len(dirs)}\n" + "#" * 100)
    print(f"  Kontrolle: G == -1/2 L(e) - R(e): {iszero((G + Le/2 + Re).reshape(n*n,1))}; J_B^2 = +1: {iszero((JB*JB - Id).reshape(n*n,1))}; J_L^2 = +1: {iszero((JR*JR - Id).reshape(n*n,1))}; J_B G J_B^-1 = -G: {iszero((JB*G*JB.inv() + G).reshape(n*n,1))}")
    Nb = {}
    for s in (+1, -1):
        Mx = sp.Matrix.hstack(*[sp.Matrix(mul(E(n, q), E(n, 0), gs).tolist()) + s * II * sp.Matrix(mul(E(n, q), E(n, h), gs).tolist()) for q in dirs])
        ns_ = Mx.nullspace()
        B = sp.zeros(n, len(ns_))
        for t, v in enumerate(ns_):
            for tt, q in enumerate(dirs):
                B[q, t] = v[tt]
        Nb[s] = B
    Bp, Bm = Nb[+1], Nb[-1]
    Nn = {s: tonp(Nb[s]) for s in (+1, -1)}
    print(f"  dim N+ = {Bp.shape[1]}, dim N- = {Bm.shape[1]}")

    def rnd(s):
        c = rng.normal(size=Nn[s].shape[1]) + 1j * rng.normal(size=Nn[s].shape[1])
        v = Nn[s] @ c
        return v / np.linalg.norm(v)

    def rndk():
        v = np.zeros(n, dtype=complex); v[0] = rng.normal() + 1j * rng.normal(); v[h] = rng.normal() + 1j * rng.normal()
        return v / np.linalg.norm(v)

    xfix = Bp[:, 0] + 2 * Bp[:, 1] - Bp[:, 2]
    # ================================================================== K1
    print("\n" + "=" * 100 + f"\nK1 (n={n}): J_B(N+) = N-?  J_B(1 - i e) ~ 1 + i e?\n" + "=" * 100)
    for s, B, Bo in ((+1, Bp, Bm), (-1, Bm, Bp)):
        img = JB * B
        print(f"  J_B(N{'+' if s>0 else '-'}): Rang {img.rank()}; Rang[Bild | N{'-' if s>0 else '+'}] = {rank_cat(img, Bo)} (dim N = {Bo.shape[1]}); Bild {rel_space(img, Bp, Bm)}")
    print(f"  J_B(1 - i e) = {list((JB*rm)[kern, 0])} (Index 0,{h}); Vielfaches von 1 + i e mit Faktor {prop_exact(JB*rm, rp)}")
    print(f"  J_B(1 + i e) = {list((JB*rp)[kern, 0])}; Vielfaches von 1 - i e mit Faktor {prop_exact(JB*rp, rm)}")
    print(f"  Eigenwerte G auf Kern: G(1 - i e) = {prop_exact(G*rm, rm)} (1 - i e); G(1 + i e) = {prop_exact(G*rp, rp)} (1 + i e); Richtungen: G N+ = {prop_exact(G*Bp[:,0], Bp[:,0])}, G N- = {prop_exact(G*Bm[:,0], Bm[:,0])}")

    # ================================================================== K2
    print("\n" + "=" * 100 + f"\nK2 (n={n}): Produktverträglichkeit von J_B (C-linear), x in N+\n" + "=" * 100)
    print("  Kombinationen: (a) (Jx)(Jv) ~ J(xv); (b) (Jx)(Jv) ~ J(vx); (c) (Jv)(Jx) ~ J(vx); (d) (Jv)(Jx) ~ J(xv)")
    # exakt symbolisch
    cs = sp.symbols(f'c1:{Bp.shape[1]+1}')
    xs = sum((cs[t] * Bp[:, t] for t in range(Bp.shape[1])), sp.zeros(n, 1))
    aa, bb = sp.symbols('a b')
    vset = {"v = 1 - i e (getragen)": rm, "v = 1 + i e (ruhend)": rp, "v = a + b e (allgemein)": aa * ev0 + bb * ee}
    Jx = JB * xs
    for vn, v in vset.items():
        Jv = JB * v
        xv = (Lof(Lb, xs) * v).applyfunc(sp.expand)
        vx = (Lof(Lb, v) * xs).applyfunc(sp.expand)
        res = []
        for lab, lhs, rhs in (("a", (Lof(Lb, Jx) * Jv), JB * xv), ("b", (Lof(Lb, Jx) * Jv), JB * vx), ("c", (Lof(Lb, Jv) * Jx), JB * vx), ("d", (Lof(Lb, Jv) * Jx), JB * xv)):
            lhs = lhs.applyfunc(sp.expand); rhs = rhs.applyfunc(sp.expand)
            if iszero(lhs) and iszero(rhs):
                res.append(f"({lab}) 0 = 0"); continue
            if iszero(rhs):
                res.append(f"({lab}) rechts 0, links != 0"); continue
            idx = [q for q in range(n) if sp.expand(rhs[q]) != 0][0]
            c = sp.simplify(sp.cancel(lhs[idx] / rhs[idx]))
            rest = [sp.simplify(sp.cancel(lhs[q] - c * rhs[q])) for q in range(n)]
            ok = all(r == 0 for r in rest)
            res.append(f"({lab}) c = {c}, Rest 0: {ok}")
        print(f"  exakt, x = sum c_t b_t symbolisch, {vn}: " + "; ".join(res))
    # numerisch
    print("  200 Zufallsproben x in N+ (|x| = 1), J_B C-linear:")
    for vn, vgen in (("v = 1 - i e", lambda: np.array(rm.tolist(), dtype=complex).ravel()), ("v = 1 + i e", lambda: np.array(rp.tolist(), dtype=complex).ravel()), ("v allgemein (Zufall)", rndk)):
        xsmp = [rnd(+1) for _ in range(200)]; vsmp = [vgen() for _ in range(200)]
        JBn = np.array(JB.tolist(), dtype=float)
        L1 = [Lx_(JBn @ x) @ (JBn @ v) for x, v in zip(xsmp, vsmp)]
        L2 = [Lx_(JBn @ v) @ (JBn @ x) for x, v in zip(xsmp, vsmp)]
        R1 = [JBn @ (Lx_(x) @ v) for x, v in zip(xsmp, vsmp)]
        R2_ = [JBn @ (Lx_(v) @ x) for x, v in zip(xsmp, vsmp)]
        print(f"     {vn}:\n        (a) {cmp_str(L1, R1)}\n        (b) {cmp_str(L1, R2_)}\n        (c) {cmp_str(L2, R2_)}\n        (d) {cmp_str(L2, R1)}")
    # direkter Zustandsvergleich
    print("  Direkt: ruhender und getragener Kern-Zustand unter x (fest, x = b1 + 2 b2 - b3 in N+) gegen J_B-Bilder, und unter J_B x")
    iota = sp.zeros(n, 2); iota[0, 0] = 1; iota[h, 1] = 1
    xJ = JB * xfix
    cl = "N-" if iszero(Lof(Lb, xJ) * rm) else ("N+" if iszero(Lof(Lb, xJ) * rp) else "weder")
    ns_x = (Lof(Lb, xfix) * iota).nullspace(); ns_Jx = (Lof(Lb, xJ) * iota).nullspace()
    r_x = iota * ns_x[0]; r_Jx = iota * ns_Jx[0]
    r_x = sp.simplify(r_x / r_x[0]); r_Jx = sp.simplify(r_Jx / r_Jx[0])
    car_x = rm                      # getragener Zustand unter x in N+ : 1 - i e
    t_x = (Lof(Lb, xfix) * car_x).applyfunc(sp.simplify)
    car_Jx = rp if cl == "N-" else rm
    t_Jx = (Lof(Lb, xJ) * car_Jx).applyfunc(sp.simplify)
    print(f"     J_B x liegt in {cl}; ruhend unter x: {list(r_x[kern,0])}; ruhend unter J_B x: {list(r_Jx[kern,0])}")
    print(f"     J_B(ruhend unter x) = Faktor {prop_exact(JB*r_x, r_Jx)} * (ruhend unter J_B x);  J_B(ruhend unter x) gegen (getragener Zustand unter J_B x = {list(car_Jx[kern,0])}): {prop_exact(JB*r_x, car_Jx)}")
    print(f"     J_B(getragener Zustand unter x = 1 - i e) = Faktor {prop_exact(JB*car_x, car_Jx)} * (getragener Zustand unter J_B x); gegen ruhend unter J_B x: {prop_exact(JB*car_x, r_Jx)}")
    print(f"     getragenes Bild t = x*(1 - i e): J_B t = Faktor {prop_exact(JB*t_x, t_Jx)} * t' mit t' = (J_B x)*(getragener Zustand unter J_B x); |t|^2 = {sp.simplify(t_x.dot(t_x.conjugate()))}, |t'|^2 = {sp.simplify(t_Jx.dot(t_Jx.conjugate()))}")

    # ================================================================== K3
    print("\n" + "=" * 100 + f"\nK3 (n={n}): Tabelle der Abbildungen (lin / anti)\n" + "=" * 100)
    JBn = np.array(JB.tolist(), dtype=float)
    for nm, A in ops.items():
        for anti in (False, True):
            tag = f"{nm} {'anti' if anti else 'lin'}"
            ap = (lambda M: A * M.applyfunc(sp.conjugate)) if anti else (lambda M: A * M)
            imgp, imgm = ap(Bp), ap(Bm)
            rel_p, rel_m = rel_space(imgp, Bp, Bm), rel_space(imgm, Bp, Bm)
            Ap, Am = ap(rp), ap(rm)
            def which(w):
                for lab, ref in (("1 + i e", rp), ("1 - i e", rm)):
                    f = prop_exact(w, ref)
                    if f is not None and f != "Null":
                        return f"{f} * ({lab})"
                return "weder 1 +- i e"
            xA = ap(xfix)
            cl = "N+" if iszero(Lof(Lb, xA) * rp) else ("N-" if iszero(Lof(Lb, xA) * rm) else "weder")
            if cl == "weder":
                role = "Bild von x nicht in N+- : Rollen nicht definiert"
            else:
                rest_img = rp if cl == "N+" else rm; car_img = rm if cl == "N+" else rp
                fr = prop_exact(ap(rp), rest_img); fc = prop_exact(ap(rm), car_img)
                fr2 = prop_exact(ap(rp), car_img); fc2 = prop_exact(ap(rm), rest_img)
                if fr is not None and fc is not None:
                    role = f"Rollen ERHALTEN (A(ruhend) ~ ruhend des Bildes, A(getragen) ~ getragen des Bildes; Faktoren {fr}, {fc})"
                elif fr2 is not None and fc2 is not None:
                    role = f"Rollen VERTAUSCHT (A(ruhend) ~ getragener Zustand des Bildes, A(getragen) ~ ruhender; Faktoren {fr2}, {fc2})"
                else:
                    role = "Rollen gemischt/nicht proportional"
            print(f"\n  [{tag}]  A(N+) {rel_p}; A(N-) {rel_m}; A(1 + i e) = {which(Ap)}; A(1 - i e) = {which(Am)}; x (fest, in N+) -> Bild in {cl}; {role}")
            # Produktverträglichkeit, 200 Proben, x in N+
            Aop = np.array(A.tolist(), dtype=float)
            apn = (lambda z: Aop @ np.conj(z)) if anti else (lambda z: Aop @ z)
            for vn, vgen in (("v=1-ie", lambda: np.array(rm.tolist(), dtype=complex).ravel()), ("v=1+ie", lambda: np.array(rp.tolist(), dtype=complex).ravel()), ("v allg.", rndk)):
                xsmp = [rnd(+1) for _ in range(200)]; vsmp = [vgen() for _ in range(200)]
                L1 = [Lx_(apn(x)) @ apn(v) for x, v in zip(xsmp, vsmp)]
                L2 = [Lx_(apn(v)) @ apn(x) for x, v in zip(xsmp, vsmp)]
                Rxv = [apn(Lx_(x) @ v) for x, v in zip(xsmp, vsmp)]
                Rvx = [apn(Lx_(v) @ x) for x, v in zip(xsmp, vsmp)]
                print(f"     Produkt {vn}: (a) {cmp_str(L1, Rxv)} | (b) {cmp_str(L1, Rvx)} | (c) {cmp_str(L2, Rvx)} | (d) {cmp_str(L2, Rxv)}")

    # ================================================================== K4
    print("\n" + "=" * 100 + f"\nK4 (n={n}): I = s R(e), Zeit = Fluss von s G (S6: i = sign(c) R(e)), zugelassen = positive Frequenz\n" + "=" * 100)
    print("  Lesart: Zeitentwicklung exp(t s G) mit s = sign(c); I = s R(e); G = -omega R(e) auf der reellen Algebra (omega = 1/2 Richtungen, 3/2 Kern), also s G = -omega I.")
    print("  Zugelassen = Eigenraum von s G zum Eigenwert -i omega (omega > 0), Phase exp(-i omega t); gleichwertig: Eigenraum I = +i.")
    for s in (+1, -1):
        Gc = s * G; Ic = s * Re
        print(f"\n  --- Konvention s = {s:+d}: I = {'+' if s>0 else '-'}R(e);  zugelassen = Eigenraum I = +i ---")
        core_adm = [w for w in (rp, rm) if prop_exact(Gc * w, w) is not None and sp.im(prop_exact(Gc * w, w)) < 0]
        core_non = [w for w in (rp, rm) if all(w is not c for c in core_adm)]
        nm_ = lambda w: "1 + i e" if w is rp else "1 - i e"
        lam_adm = prop_exact(Gc * core_adm[0], core_adm[0])
        print(f"   zugelassener Kern-Zustand: {nm_(core_adm[0])} (s G-Eigenwert {lam_adm}, omega = {sp.simplify(-sp.im(lam_adm))}); I-Eigenwert {prop_exact(Ic*core_adm[0], core_adm[0])}")
        print(f"   nicht zugelassener Kern-Zustand: {nm_(core_non[0])} (s G-Eigenwert {prop_exact(Gc*core_non[0], core_non[0])}); I-Eigenwert {prop_exact(Ic*core_non[0], core_non[0])}")
        Bad, Bnon = (Bp, Bm) if prop_exact(Gc * Bp[:, 0], Bp[:, 0]) is not None and sp.im(prop_exact(Gc * Bp[:, 0], Bp[:, 0])) < 0 else (Bm, Bp)
        nadm = "N+" if Bad is Bp else "N-"
        print(f"   zugelassene Richtungs-Moden: {nadm} (s G-Eigenwert {prop_exact(Gc*Bad[:,0], Bad[:,0])}, I-Eigenwert {prop_exact(Ic*Bad[:,0], Bad[:,0])}); nicht zugelassen: {'N-' if nadm=='N+' else 'N+'} (s G-Eigenwert {prop_exact(Gc*Bnon[:,0], Bnon[:,0])})")
        # ruhen / tragen exakt (allgemeines Element der zugelassenen Moden)
        cs2 = sp.symbols(f'd1:{Bad.shape[1]+1}')
        xg = sum((cs2[t] * Bad[:, t] for t in range(Bad.shape[1])), sp.zeros(n, 1))
        pa = (Lof(Lb, xg) * core_adm[0]).applyfunc(sp.expand); pn = (Lof(Lb, xg) * core_non[0]).applyfunc(sp.expand)
        print(f"   allgemeines Element x der zugelassenen Moden (symbolisch): x*(zugelassener Zustand) = {'0' if iszero(pa) else 'nicht 0 (getragen)'}; x*(nicht zugelassener Zustand) = {'0' if iszero(pn) else 'nicht 0 (getragen)'}")
        print(f"   => zugelassene Mode ruht: {nm_(core_non[0]) if iszero(pn) else nm_(core_adm[0])}; trägt: {nm_(core_adm[0]) if iszero(pn) else nm_(core_non[0])}; trägt die zugelassene Mode den zugelassenen Kern-Zustand: {not iszero(pa)}")
        mn = []
        for _ in range(200):
            x = Nn[+1 if Bad is Bp else -1] @ (rng.normal(size=Bad.shape[1]) + 1j * rng.normal(size=Bad.shape[1]))
            x /= np.linalg.norm(x)
            ca = np.array(core_adm[0].tolist(), dtype=complex).ravel(); cn = np.array(core_non[0].tolist(), dtype=complex).ravel()
            mn.append((np.linalg.norm(Lx_(x) @ ca) / np.linalg.norm(ca), np.linalg.norm(Lx_(x) @ cn) / np.linalg.norm(cn)))
        mn = np.array(mn)
        print(f"   200 Zufallsmoden: |x*(zugelassen)|/|v| in [{mn[:,0].min():.3f}, {mn[:,0].max():.3f}]; |x*(nicht zugelassen)|/|v| max {mn[:,1].max():.1e}")
        # Gegenstück: nicht zugelassene Moden
        cs3 = sp.symbols(f'f1:{Bnon.shape[1]+1}')
        xn = sum((cs3[t] * Bnon[:, t] for t in range(Bnon.shape[1])), sp.zeros(n, 1))
        qa = (Lof(Lb, xn) * core_adm[0]).applyfunc(sp.expand)
        print(f"   zum Vergleich: nicht zugelassene Moden ({'N-' if nadm=='N+' else 'N+'}): x*(zugelassener Zustand) = {'0 (ruht)' if iszero(qa) else 'nicht 0 (getragen)'}")

    # ================================================================== K5
    if n == 8:
        print("\n" + "=" * 100 + "\nK5 (nicht n-abhängig, einmal): Zählvarianten, q = 1/3\n" + "=" * 100)
        kk = sp.Symbol('kk', integer=True, positive=True)
        N_, q_ = sp.symbols('N q', positive=True)
        qsol = sp.solve(sp.Eq(N_ * q_ / (1 - q_), 1), q_)[0]
        print(f"  Sum_(k>=1) N q^k = N q/(1-q) = 1  ->  q = {qsol};  q = e^(-2 eta), tanh eta = (1-q)/(1+q) = {sp.simplify((1-qsol)/(1+qsol))}; eta = -(1/2) ln q = {sp.simplify(-sp.log(qsol)/2)}")
        W0, W1 = mp.mpf('0.549074'), mp.mpf('0.549784')
        mp.mp.dps = 30
        def fen(eta):
            return f"{mp.nstr(eta, 12)}  Fenster [0,549074; 0,549784]: {'IM FENSTER' if W0 <= eta <= W1 else 'ausserhalb'}"
        s1 = sp.summation(R2(1, 3) ** kk, (kk, 1, sp.oo))
        print(f"  (i)  eine Reihe getragener Zustaende, Gewicht 3^-k: Summe = {s1}; schliessendes q = {sp.solve(sp.Eq(q_/(1-q_),1),q_)[0]}, tanh eta = {sp.simplify((1-R2(1,2))/(1+R2(1,2)))}, eta = artanh(1/3) = (1/2) ln 2 = {fen(mp.atanh(mp.mpf(1)/3))}")
        s2 = sp.summation(2 * R2(1, 3) ** kk, (kk, 1, sp.oo))
        print(f"  (ii) zwei Reihen (S6 + J_B-Partner), 2*3^-k: Summe = {s2}; schliessendes q = 1/3, tanh eta = 1/2, eta = artanh(1/2) = (1/2) ln 3 = {fen(mp.atanh(mp.mpf(1)/2))}")
        print("  (iii) ruhend (Gewicht 1) und getragen (3^-k) je Stufe: Teilsummen Sum_{k=1..K} (1 + 3^-k):")
        for K in (1, 2, 5, 10, 100, 1000):
            ps = sum(1 + R2(1, 3) ** k for k in range(1, K + 1))
            print(f"        K = {K}: {float(ps):.10g}")
        print("        Sum_{k>=1}(1 + 3^-k) = divergent (Sum_k 1 = unendlich); ein schliessendes q existiert nicht (Sum q^k + Sum 1 > 1 fuer jedes q > 0), also kein eta.")
        print("  (iii') gleiche Stufen mit ruhend 1 nur bei k = 0: Sum_{k>=0} 1 * 1 + ... entfaellt (nicht vorab festgelegt).")
        # (iv) Register aus der Zaehlregel mit Casimir (wie k718)
        def zaehl(Nn_, kmax=400, dps=30):
            mp.mp.dps = dps
            fk = [mp.sqrt(mp.mpf(k) * (k + 2) / 3) for k in range(1, kmax + 1)]
            Sx = lambda x: mp.fsum(Nn_ * mp.e ** (fk[k] * mp.log(x)) for k in range(kmax)) - 1
            lo, hi = mp.mpf('1e-6'), mp.mpf('0.999999')
            for _ in range(120):
                mid = (lo + hi) / 2
                if Sx(mid) > 0:
                    hi = mid
                else:
                    lo = mid
            x = (lo + hi) / 2
            gam = -mp.log(x, 2)
            return x, gam, mp.sqrt((gam - 1) / (gam + 1))
        for Nn_, lab in ((2, "(iv)  N = 2"), (1, "      N = 1 (nur zum Vergleich)"), (3, "      N = 3 (nur zum Vergleich)")):
            x, gam, beta = zaehl(Nn_)
            print(f"  {lab}, Casimir-Flaeche^2 = k(k+2)/3, Summe = 1: x = {mp.nstr(x, 15)}, gamma_L = {mp.nstr(gam, 15)}, beta = sqrt((gamma-1)/(gamma+1)) = {fen(beta)}")
        print("  Referenz: Registerwert 0,5494056 (H487/k718); (1/2) ln 3 = " + mp.nstr(mp.log(3) / 2, 15) + ", artanh(1/2) = " + mp.nstr(mp.atanh(mp.mpf(1) / 2), 15))

    # ================================================================== K6
    print("\n" + "=" * 100 + f"\nK6 (n={n}): k-te Potenzen, G-Ladung (Derivation auf Sym^k)\n" + "=" * 100)
    ys = sp.symbols(f'y0:{n}')
    def D_G(P):
        return sp.expand(sum(sum(ys[a] * G[a, b] for a in range(n)) * sp.diff(P, ys[b]) for b in range(n)))
    def lform(v):
        return sum(v[a] * ys[a] for a in range(n))
    t_vec = (Lof(Lb, xfix) * rm).applyfunc(sp.simplify)     # getragenes Bild t = x*(1 - i e), x in N+
    r_vec = rp                                              # ruhend unter x
    lam_t = prop_exact(G * t_vec, t_vec); lam_r = prop_exact(G * r_vec, r_vec); lam_c = prop_exact(G * rm, rm)
    print(f"  x = b1 + 2 b2 - b3 in N+; ruhend r = 1 + i e: G r = {lam_r} r; getragener Zustand 1 - i e: G = {lam_c}; getragenes Bild t = x*(1 - i e) (Richtungsvektor, nur Richtungs-Koordinaten != 0: {all(t_vec[q]==0 for q in kern)}): G t = {lam_t} t")
    kmax = 4 if n == 8 else 3
    for k in range(1, kmax + 1):
        out = []
        for lab, v, lam in (("ruhend r^k", r_vec, lam_r), ("getragen t^k", t_vec, lam_t), ("getragener Zustand (1-ie)^k", rm, lam_c)):
            P = sp.expand(lform(v) ** k)
            DP = D_G(P)
            rest = sp.expand(DP - k * lam * P)
            out.append(f"{lab}: Ladung {sp.simplify(k*lam)} (|Ladung| = {sp.simplify(abs(k*lam))}), Rest D(P) - k lam P = {'0' if rest == 0 else rest}")
        print(f"  k = {k}: " + "; ".join(out))
    # J_B(w0^k) ~ conj(w0)^k, Lie-Ladungen der Kern-Polynome (wie k704)
    xs_ = sp.symbols(f'x0:{n}', real=True); X = sp.Matrix(xs_)
    w0 = xs_[0] + II * xs_[h]
    Ji = JB.inv()
    sub = dict(zip(xs_, list(Ji * X)))
    lieP = lambda f: sp.expand(sum(sp.diff(f, xs_[a]) * (G * X)[a] for a in range(n)))
    for k in range(1, kmax + 1):
        f = sp.expand(w0 ** k); fb = sp.expand(sp.conjugate(w0) ** k)
        q = sp.simplify(lieP(f) / f); qb = sp.simplify(lieP(fb) / fb)
        Jf = sp.expand(f.subs(sub, simultaneous=True))
        print(f"  k = {k}: Polynome in den Kern-Koordinaten: Ladung w0^k: {q}, conj(w0)^k: {qb}; J_B w0^k / conj(w0)^k = {sp.simplify(Jf / fb)}")

print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k721.")
