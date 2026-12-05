"""k717 (Test H486): Ist der Tiefen-Erzeuger auf der Spiegel-Leiter der Fluss von J_B?  Vorab: Vorab_H486.md.
Aufruf aus diesem Ordner:  python3 k717_tiefe_fluss_jb_h486.py > k717_out.txt
Kein Urteil, nur Zahlen/Reste. Wiederverwendet (relativ zum Skript): Hilfsfunktionen aus k712, sk_space aus k713 (wie k716).

KONVENTION (durchgehend, ausdruecklich):
  rho(A) f = d/ds f(e^{-sA} x)|_{s=0};  Fluss e^{s rho(A)} f = f o e^{-sA}  ('Substitution').
  Kern-Ebene Koordinaten x = (x0, xe); S = [[0,1],[1,0]] = J_B auf dem Kern.
  Hoehenlinien-Koordinate t = xe/x0  (Strahl (1, t)).  Frame-Zustand zu t0:  F_{t0} = (xe - t0*x0)^k  (verschwindet auf dem Strahl t = t0).
  Wegen (f o g)(x) = 0 <=> f(g x) = 0 liegt die Nullstelle von f o g bei g^{-1}(Nullstelle von f):
  Substitution mit e^{-sS} fuehrt F_{t0} in ein Vielfaches von F_{t0'}, t0' = e^{+sS}.t0 = (t0 + tanh s)/(1 + t0 tanh s).
  (Bei t = -xe/x0 waeren alle Vorzeichen von t0 vertauscht.)"""
import os, time
import numpy as np
import mpmath as mp
import sympy as sp

HIER = os.path.dirname(os.path.abspath(__file__))
_k712 = open(os.path.join(HIER, "..", "seitentausch_frametausch_h481", "k712_seitentausch_frametausch_h481.py")).read()
exec(_k712.split("def run(")[0], globals())
_k713 = open(os.path.join(HIER, "..", "multiplett_enden_h482", "k713_multiplett_enden_h482.py")).read()
exec("def sk_space" + _k713.split("def sk_space", 1)[1].split("K3 = {}", 1)[0], globals())
T0 = time.time()
np.set_printoptions(precision=6, suppress=True, linewidth=160)
FENSTER = (0.549074, 0.549784)
x0, xe, t, s = sp.symbols('x0 xe t s')
Sh = sp.Matrix([[0, 1], [1, 0]])
mp.mp.dps = 30

print("=" * 100); print("H486 (k717)  Tiefen-Erzeuger = Fluss von J_B auf der Spiegel-Leiter?"); print("=" * 100)
print("KONVENTION: rho(A) f = d/ds f(e^{-sA}x); Fluss e^{s rho(A)} f = f o e^{-sA} (Substitution); S = [[0,1],[1,0]] = J_B auf dem Kern;")
print("  t = xe/x0 (Strahl (1,t)); Frame-Zustand zu t0: F_t0 = (xe - t0*x0)^k, verschwindet auf dem Strahl t = t0.")
print("  Nullstelle von f o g = g^{-1}(Nullstelle von f): Substitution mit e^{-sS} fuehrt F_t0 in ein Vielfaches von F_t0', t0' = e^{+sS}.t0 = (t0 + tanh s)/(1 + t0 tanh s).")
print("  (Bei t = -xe/x0 waeren alle Vorzeichen von t0 vertauscht.)")


# ---------------------------------------------------------------- beta_sym aus der Zaehlsumme (N=2, Casimir), gebraucht in K1/K2/K3/K5
def zaehl_mp(Nlist, dps=30):
    mp.mp.dps = dps
    fk = [mp.sqrt(mp.mpf(k) * (k + 2) / 3) for k in range(1, len(Nlist) + 1)]

    def Sx(x):
        lx = mp.log(x)
        return mp.fsum(Nlist[k] * mp.e ** (fk[k] * lx) for k in range(len(Nlist)) if Nlist[k] != 0) - 1
    lo, hi = mp.mpf('1e-6'), mp.mpf('0.999999')
    for _ in range(120):
        mid = (lo + hi) / 2
        if Sx(mid) > 0:
            hi = mid
        else:
            lo = mid
    x = (lo + hi) / 2
    gam = -mp.log(x, 2)
    q = (gam - 1) / (gam + 1)
    return x, gam, mp.sqrt(q)


xs, gam_s, BETA_mp = zaehl_mp([2] * 400)
BETA = float(BETA_mp)
SB = mp.atanh(BETA_mp)
print(f"\nbeta_sym aus Zaehlsumme (N=2, Casimir-Flaeche, 400 Terme): x = {mp.nstr(xs, 15)}, gamma = {mp.nstr(gam_s, 15)}, beta_sym = {mp.nstr(BETA_mp, 15)}, s_beta = artanh(beta_sym) = {mp.nstr(SB, 15)}")

# ============================================================ K1
print("\n" + "=" * 100 + "\nK1(a): Moebius-Wirkung von e^{+-sS} auf t = xe/x0 (sympy exakt)\n" + "=" * 100)
for sg in (+1, -1):
    g = sp.cosh(s) * sp.eye(2) + sg * sp.sinh(s) * Sh
    print(f"  e^{{{'+' if sg > 0 else '-'}sS}} = cosh s*1 {'+' if sg > 0 else '-'} sinh s*S = {g.tolist()}; exp-Kontrolle: Rest {sp.simplify((sg * s * Sh).exp() - g).rewrite(sp.exp).simplify().tolist()}")
    v = g * sp.Matrix([1, t])
    tp = sp.simplify(v[1] / v[0])
    soll = (t + sg * sp.tanh(s)) / (1 + sg * t * sp.tanh(s))
    print(f"    t' = (sinh s*(+-1) + t cosh s)/(cosh s + t (+-)sinh s) = {tp}")
    print(f"    Differenz zu (t {'+' if sg > 0 else '-'} tanh s)/(1 {'+' if sg > 0 else '-'} t tanh s): {sp.simplify((tp - soll).rewrite(sp.exp))}")
    bsym = sp.symbols('b', positive=True)
    img0 = sp.simplify(tp.subs(t, 0).subs(s, sp.atanh(bsym)))
    print(f"    Bild von t=0 bei s = artanh b: {img0};  numerisch bei b = beta_sym = {BETA:.10f}: {sg * BETA:+.10f}")
    fix = sp.solve(sp.Eq(soll, t), t)
    print(f"    Fixpunkte (t' = t): {fix}  [Eigenstrahlen von S: (1,+1) Eigenwert +1, (1,-1) Eigenwert -1]")
    print(f"    Bild von t=+1: {sp.simplify(soll.subs(t, 1))}, t=-1: {sp.simplify(soll.subs(t, -1))}; Bild von t=oo (xe-Achse, x0=0): {sp.simplify(sp.limit(soll, t, sp.oo))} = {'coth s' if True else ''}")
    _bi = sp.simplify(soll.subs(t, 1 / bsym).subs(s, sp.atanh(bsym)))
    print(f"    Bild von t=1/beta bei s=artanh(beta) (symbolisch): {_bi if _bi != sp.nan else 'oo (Nenner 1 - t*tanh s = 0; sympy-Ausgabe nan = Pol)'}")
print("  Erreichbarkeit von t = 1/beta_sym aus t = 0 (Moebius-Bahn von 0 unter e^{sS}: t = tanh s):")
print(f"    1/beta_sym = {1 / BETA:.10f} > 1; reelles s: |tanh s| < 1, also Bahn von 0 = offenes Intervall (-1,1): NICHT erreichbar. (t=0 und t=oo liegen fuer reelles s in verschiedenen Bahnen: t=oo -> coth s, |.|>1.)")
zc = mp.atanh(1 / BETA_mp)
print(f"    komplexes s: tanh s = 1/beta -> s = artanh(1/beta) = {mp.nstr(zc, 12)} (Realteil {mp.nstr(zc.real, 12)} = arcoth(beta) = artanh(beta)? Differenz zu s_beta: {mp.nstr(zc.real - SB, 6)}; Imaginaerteil/pi = {mp.nstr(zc.imag / mp.pi, 12)})")
print(f"    Gegenpol-Weg: t -> 1/t (Strahltausch x0 <-> xe, = S-Spiegel, nicht im Fluss e^{{sS}} zu reellem s): 1/(tanh s_beta) = {1 / BETA:.10f} = Bild von t=oo bei s = s_beta.")

print("\n" + "=" * 100 + "\nK1(b): D_w = E + w, d_e, K_e^{(w)} auf Sym^k (sympy exakt)\n" + "=" * 100)
w = sp.symbols('w')


def rho_op(F):
    return sp.expand(-(sp.diff(F, x0) * xe + sp.diff(F, xe) * x0))    # rho(S) = -(xe d0 + x0 de)


def E_op(F):
    return sp.expand(x0 * sp.diff(F, x0) + xe * sp.diff(F, xe))


def D_op(F, ww=w):
    return sp.expand(E_op(F) + ww * F)


def P_op(F):
    return sp.expand(sp.diff(F, xe))


def K_op(F, ww=w):
    return sp.expand(2 * xe * (E_op(F) + ww * F) - (x0 ** 2 + xe ** 2) * sp.diff(F, xe))


def hom_deg(F):
    F = sp.expand(F)
    if F == 0:
        return None
    ds = {sp.Poly(F, x0, xe).monoms()[i][0] + sp.Poly(F, x0, xe).monoms()[i][1] for i in range(len(sp.Poly(F, x0, xe).monoms()))}
    return ds


print("  rho(S) = -(xe d_0 + x0 d_e);  D_w = E + w (E = x0 d_0 + xe d_e);  P = d_e;  K_e^{(w)} = 2 xe (E + w) - (x0^2 + xe^2) d_e")
for k in range(1, 9):
    mons = [x0 ** (k - i) * xe ** i for i in range(k + 1)]
    Dm = [sp.simplify(D_op(m) / m - (k + w)) for m in mons]
    comm_D = [sp.simplify(rho_op(D_op(m)) - D_op(rho_op(m))) for m in mons]
    degP = set(); degK = set(); degR = set()
    for m in mons:
        for F, dd in ((P_op(m), degP), (K_op(m), degK), (rho_op(m), degR)):
            h = hom_deg(F)
            if h:
                dd |= h
    print(f"  k={k}: D_w m = (k+w) m fuer alle Monome: Rest {set(Dm)}; [rho(S), D_w] auf Basis: max|.| = {max(abs(sp.simplify(c)) if c != 0 else 0 for c in comm_D)}; "
          f"Grad von d_e f: {sorted(degP)} (soll {k-1}); Grad von K_e f: {sorted(degK)} (soll {k+1}); Grad von rho(S) f: {sorted(degR)}")
print("  Kommutatoren als Differentialoperatoren auf allgemeiner Funktion F(x0, xe) (sympy):")
F = sp.Function('F')(x0, xe)
c1 = sp.simplify(sp.expand(rho_op(P_op(F)) - P_op(rho_op(F))))
c2 = sp.simplify(sp.expand(rho_op(K_op(F)) - K_op(rho_op(F))))
c3 = sp.simplify(sp.expand(rho_op(D_op(F)) - D_op(rho_op(F))))
print(f"    [rho(S), d_e] F = {c1}   (= d_0 F, ungleich 0: {sp.simplify(c1 - sp.diff(F, x0)) == 0})")
print(f"    [rho(S), K_e] F = {c2}")
print(f"    [rho(S), D_w] F = {c3}")
print("    Zusatz: [rho(S), K_e] - (-2*(...)) siehe oben; Nichtverschwinden auf Monom x0^2: ", sp.expand(rho_op(K_op(x0 ** 2)) - K_op(rho_op(x0 ** 2))), "; auf x0: ", sp.expand(rho_op(K_op(x0)) - K_op(rho_op(x0))))
a, b, c = sp.symbols('a b c')
cf = sp.symbols('f0:15')
mons4 = [x0 ** (d - i) * xe ** i for d in range(0, 5) for i in range(d + 1)]
Fg = sum(cf[j] * mons4[j] for j in range(len(mons4)))
Xg = sp.expand(a * D_op(Fg) + b * P_op(Fg) + c * K_op(Fg) - rho_op(Fg))
eqs = sp.Poly(Xg, x0, xe).coeffs()
print(f"  Ansatz a*D_w + b*d_e + c*K_e^{{(w)}} = rho(S) auf allen Polynomen vom Grad <= 4 (a, b, c, w Unbekannte; Koeffizientenvergleich in f0..f14):")
eqs_f = []
for e_ in eqs:
    for j in range(len(mons4)):
        co = sp.expand(e_).coeff(cf[j])
        if co != 0:
            eqs_f.append(co)
eqs_f = list(set(eqs_f))
sol = sp.solve(eqs_f, [a, b, c], dict=True)
print(f"    Zahl der Gleichungen {len(eqs_f)}; Loesungen in (a, b, c) bei beliebigem w: {sol}  (leere Liste = keine Loesung)")
print("  Pro Sym^k (grad-erhaltender Anteil): a*D_w -> a*(k+w)*1 gegen rho_k(S): Eigenwerte rho_k(S):")
for k in range(1, 9):
    M = sp.zeros(k + 1, k + 1)
    for i in range(k + 1):
        r = rho_op(x0 ** (k - i) * xe ** i)
        for mon, co in zip(sp.Poly(r, x0, xe).monoms(), sp.Poly(r, x0, xe).coeffs()):
            M[mon[1], i] += co
    ev = sorted(M.eigenvals().items(), key=lambda kv: kv[0])
    print(f"    k={k}: Eigenwerte {[int(e) for e, m in ev]}; Vielfache der Eins? {all(M == M[0, 0] * sp.eye(k + 1) for _ in [0])}")

# ============================================================ K2 (Turm)
print("\n" + "=" * 100 + "\nK2: Turm n=4 (k<=5), n=8 (k<=3), numerisch. W_k = {f o V_C^-1 : f in S_k}\n" + "=" * 100)


def comp_c(A, n, Ms, idx):
    N = len(Ms); P = np.zeros((N, N), dtype=complex)
    lin = []
    for i in range(n):
        lin.append({tuple(1 if q == j else 0 for q in range(n)): A[i, j] for j in range(n) if A[i, j] != 0})
    one = {tuple([0] * n): 1.0 + 0j}
    for j, m in enumerate(Ms):
        p = one
        for i in range(n):
            for _ in range(m[i]):
                p = pmul(p, lin[i])
        for mon_, cc in p.items():
            if cc != 0:
                P[idx[mon_], j] += cc
    return P


def expm_h(M):
    nrm = np.abs(M).sum(axis=1).max()
    sq = max(0, int(np.ceil(np.log2(max(nrm, 1e-16)))) + 2)
    A = M / (2 ** sq)
    Ex = np.eye(M.shape[0], dtype=complex); term = np.eye(M.shape[0], dtype=complex)
    for q in range(1, 30):
        term = term @ A / q
        Ex = Ex + term
    for _ in range(sq):
        Ex = Ex @ Ex
    return Ex


def lin_coeffs(t0, k):
    """Koeffizienten von (xe - t0 x0)^k in der Basis x0^(k-i) xe^i."""
    p = sp.Poly(sp.expand((xe - t0 * x0) ** k), x0, xe)
    return np.array([complex(p.coeff_monomial(x0 ** (k - i) * xe ** i)) for i in range(k + 1)])


def restr_rows(n, Ms):
    rows = {}
    for j, m in enumerate(Ms):
        if all(m[a_] == 0 for a_ in range(n) if a_ not in (0, n // 2)):
            rows[j] = m[n // 2]
    return rows


def prop(img, ref):
    cfac = np.vdot(ref, img) / np.vdot(ref, ref)
    rest = np.linalg.norm(img - cfac * ref) / max(np.linalg.norm(img), 1e-300)
    return cfac, rest


CASES = ((4, range(1, 6)), (8, range(1, 4)))
S_B = float(SB)
res_a = []; res_b = []
for n_, ks in CASES:
    L_, R_ = LRe(n_); C_ = np.diag([1.0] * (n_ // 2) + [-1.0] * (n_ // 2)); JB = L_ @ C_
    h = n_ // 2
    d_ = np.ones(n_, dtype=complex); d_[h:] = 1j
    Vin = np.linalg.inv(np.diag(d_))
    ki = [0, h]; di = [q for q in range(n_) if q not in ki]
    print(f"\n n={n_}: J_B^2 = 1: Rest {np.abs(JB @ JB - np.eye(n_)).max():.1e}; Kernblock J_B = {JB[np.ix_(ki, ki)].tolist()}; Kopplung Kern<->Richtungen max|J_B| = {np.abs(JB[np.ix_(ki, di)]).max():.1e}, {np.abs(JB[np.ix_(di, ki)]).max():.1e}")
    for k in ks:
        d = sk_space(n_, k); Ms = d["Ms"]; idx = d["idx"]; Ck = d["Ck"].astype(complex)
        Wk = comp_c(Vin, n_, Ms, idx) @ Ck
        rows = restr_rows(n_, Ms)
        Pm = np.zeros((k + 1, len(Ms)), dtype=complex)
        for j, i in rows.items():
            Pm[i, j] = 1.0
        Pw = Pm @ Wk
        sv = np.linalg.svd(Pw, compute_uv=False)
        rk = int((sv > 1e-9).sum())
        print(f"  --- n={n_}, k={k}: dim W_k = {Wk.shape[1]}, Rang der Kern-Einschraenkung W_k -> Sym^k(x0,xe): {rk} (kleinster Singulaerwert {sv.min():.2e}) => Kern der Einschraenkung auf W_k: Dim {Wk.shape[1] - rk}")

        def frame(t0):
            tgt = lin_coeffs(t0, k)
            cvec, *_ = np.linalg.lstsq(Pw, tgt, rcond=None)
            ex = np.abs(Pw @ cvec - tgt).max()
            return Wk @ cvec, ex
        fr = {}
        for nm, t0 in (("R(t0=0)", 0.0), ("M(+beta)", BETA), ("M(-beta)", -BETA), ("P(+1)", 1.0), ("P(-1)", -1.0), ("M(+0.3-Bild)", float(np.tanh(0.3))), ("R-Bild s=0.3 (-tanh)", -float(np.tanh(0.3)))):
            fr[nm] = frame(t0)
        print("    Frame-Zustand-Existenz (max|Einschraenkung - Soll|): " + "; ".join(f"{nm}: {v[1]:.1e}" for nm, v in fr.items()))
        # (a)
        for sv_, svl in ((S_B, "s = artanh beta_sym"), (0.3, "s = 0.3")):
            for sg, flab in ((-1, "f o e^{-s J_B}"), (+1, "f o e^{+s J_B}")):
                g = np.cosh(sv_) * np.eye(n_) + sg * np.sinh(sv_) * JB    # e^{sg*s*J_B}; J_B^2 = 1
                Cg = comp_c(g, n_, Ms, idx)
                img = Cg @ fr["R(t0=0)"][0]
                inW = np.abs(img - Wk @ (np.linalg.pinv(Wk) @ img)).max()
                tp = float(np.tanh(sv_)); expo = float(np.cosh(sv_)) ** k * 1.0
                tgtp = BETA if svl.startswith("s = artanh") else tp
                lines = []
                for lab, tt_ in (("Frame(+tanh s)", tgtp), ("Frame(-tanh s)", -tgtp)):
                    ref = frame(tt_)[0]
                    cfac, rest = prop(img, ref)
                    lines.append(f"{lab}: Faktor {cfac.real:+.8f}{cfac.imag:+.1e}i, relativer Rest {rest:.2e}")
                print(f"    (a) R -> M, {svl}, {flab}: Bild in W_k (Rest {inW:.1e}); " + "; ".join(lines) + f"   [Erwartung Faktor cosh^k s = {expo:.8f} bei Frame({'+' if sg < 0 else '-'}tanh s)]")
                res_a.append((n_, k, svl, flab, lines))
        # (b)
        for sv_, svl in ((0.3, "s = 0.3"), (S_B, "s = artanh beta_sym")):
            for sg, flab in ((-1, "f o e^{-s J_B}"), (+1, "f o e^{+s J_B}")):
                g = np.cosh(sv_) * np.eye(n_) + sg * np.sinh(sv_) * JB
                Cg = comp_c(g, n_, Ms, idx)
                out = []
                for nm, sign_t in (("P(+1)", +1), ("P(-1)", -1)):
                    img = Cg @ fr[nm][0]
                    cfac, rest = prop(img, fr[nm][0])
                    # Erwartung: f o e^{-sS} auf F_{+1}: e^{+ks}; auf F_{-1}: e^{-ks}; f o e^{+sS}: umgekehrt
                    expv = np.exp(-sg * sign_t * k * sv_)
                    out.append(f"{nm}: Faktor {cfac.real:+.8f}{cfac.imag:+.1e}i (Erwartung e^({-sg * sign_t:+d}*k*s) = {expv:.8f}; Differenz {abs(cfac - expv):.1e}), Rest {rest:.2e}")
                print(f"    (b) {svl}, {flab}: " + "; ".join(out))
print("  Hinweis: Restwerte sind relative Normabweichungen im Monomkoeffizientenraum des Turms (komplex), Faktor = <ref,img>/<ref,ref>.")

# ============================================================ K3
print("\n" + "=" * 100 + "\nK3: Zaehlsummen  sum_{k>=1} N*g(k,eta) = 1,  eta > 0  (mpmath, 30 Stellen)\n" + "=" * 100)
mp.mp.dps = 30
exps = {
    "a=k": lambda k: mp.mpf(k), "a=k+1": lambda k: mp.mpf(k + 1), "a=sqrt(k(k+2))": lambda k: mp.sqrt(k * (k + 2)),
    "a=k/2": lambda k: mp.mpf(k) / 2, "a=(k+1)/2": lambda k: mp.mpf(k + 1) / 2, "a=sqrt(k(k+2))/2": lambda k: mp.sqrt(k * (k + 2)) / 2}
weights = {"Intensitaet e^{-2 a eta}": 2, "Amplitude e^{-a eta}": 1}


def total(eta, Nn, cexp, af):
    sm = mp.mpf(0); k = 1
    while True:
        term = Nn * mp.e ** (-cexp * af(k) * eta)
        sm += term
        if term < mp.mpf(10) ** -34 and k > 3:
            break
        k += 1
        if k > 2000000:
            break
    return sm


def solve_eta(Nn, cexp, af):
    lo, hi = mp.mpf('1e-4'), mp.mpf(60)
    for _ in range(200):
        mid = (lo + hi) / 2
        if total(mid, Nn, cexp, af) > 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


closed = {}
rows = []
for Nn in (2, 1):
    for wl, cexp in weights.items():
        for al, af in exps.items():
            eta = solve_eta(Nn, cexp, af)
            th = mp.tanh(eta)
            ine = FENSTER[0] <= float(eta) <= FENSTER[1]; inth = FENSTER[0] <= float(th) <= FENSTER[1]
            # geschlossene Form bei geometrischer Reihe
            cl = ""
            if al in ("a=k", "a=k/2"):
                q = mp.mpf(1) / (Nn + 1)       # q = e^{-c*eta*r}, r = 1 (a=k) bzw. 1/2 (a=k/2): N q/(1-q) = 1
                r = 1 if al == "a=k" else mp.mpf(1) / 2
                cl = f"geschlossen: q = 1/(N+1) = 1/{Nn + 1}, eta = ln({Nn + 1})/({cexp}*{mp.nstr(r, 3)}) = {mp.nstr(mp.log(Nn + 1) / (cexp * r), 15)}"
            elif al in ("a=k+1", "a=(k+1)/2"):
                q = (-1 + mp.sqrt(1 + 4 * Nn)) / (2 * Nn)      # N q^2/(1-q) = 1  <=>  N q^2 + q - 1 = 0
                r = 1 if al == "a=k+1" else mp.mpf(1) / 2
                cl = f"geschlossen: N q^2 + q - 1 = 0, q = (-1 + sqrt(1+4N))/(2N) = {mp.nstr(q, 15)}, eta = -ln(q)/({cexp}*{mp.nstr(r, 3)}) = {mp.nstr(-mp.log(q) / (cexp * r), 15)}"
            else:
                cl = "keine geschlossene Form (numerisch, Summe bis Term < 1e-34)"
            rows.append((Nn, wl, al, eta, th, ine, inth, cl))
print(f"  Fenster [{FENSTER[0]}, {FENSTER[1]}]")
print(f"  {'#':>2} {'N':>2} {'Gewicht':26s} {'Exponent':18s} {'eta':>18s} {'tanh eta':>18s} eta im Fenster  tanh eta im Fenster")
for i, (Nn, wl, al, eta, th, ine, inth, cl) in enumerate(rows, 1):
    print(f"  {i:>2} {Nn:>2} {wl:26s} {al:18s} {mp.nstr(eta, 13):>18s} {mp.nstr(th, 13):>18s} {'JA' if ine else 'nein':>14s} {'JA' if inth else 'nein':>18s}")
print("  Geschlossene Formen:")
for i, (Nn, wl, al, eta, th, ine, inth, cl) in enumerate(rows, 1):
    print(f"  {i:>2} N={Nn} {wl} {al}: {cl}")
hits_eta = [(i + 1, r) for i, r in enumerate(rows) if r[5]]
hits_th = [(i + 1, r) for i, r in enumerate(rows) if r[6]]
print(f"\n  Zahl der Kombinationen: {len(rows)}")
print(f"  Treffer mit Lesart beta = eta (Null-Fluss H276): {len(hits_eta)}: " + "; ".join(f"#{i} N={r[0]}, {r[1]}, {r[2]}, eta = {mp.nstr(r[3], 10)}" for i, r in hits_eta))
print(f"  Treffer mit Lesart beta = tanh eta (Rapiditaet H275): {len(hits_th)}: " + "; ".join(f"#{i} N={r[0]}, {r[1]}, {r[2]}, tanh eta = {mp.nstr(r[4], 10)}" for i, r in hits_th))
print(f"  Treffer insgesamt (eta oder tanh eta): {len(set(i for i, _ in hits_eta) | set(i for i, _ in hits_th))}")
hv = [r for r in rows if r[0] == 2 and r[1].startswith("Intens") and r[2] == "a=k"][0]
print(f"  Hauptvariante (N=2, Intensitaet, a=k): eta = {mp.nstr(hv[3], 15)}; e^(-2 eta) = {mp.nstr(mp.e ** (-2 * hv[3]), 15)} (1/3 = {mp.nstr(mp.mpf(1) / 3, 15)}); 1/2 ln 3 = {mp.nstr(mp.log(3) / 2, 15)}; tanh eta = {mp.nstr(hv[4], 15)}")
print(f"  Uebrige Kombinationen im Fenster (ohne Hauptvariante): beta=eta: {len([1 for i, r in hits_eta if not (r is hv)])}, beta=tanh eta: {len([1 for i, r in hits_th if not (r is hv)])}")
half_ln3 = mp.log(3) / 2
print(f"\n  1/2 ln 3 = {mp.nstr(half_ln3, 15)}; artanh(1/2) = {mp.nstr(mp.atanh(mp.mpf(1) / 2), 15)}; Differenz = {mp.nstr(half_ln3 - mp.atanh(mp.mpf(1) / 2), 5)}")
print(f"  beta_sym (Zaehlsumme) = {mp.nstr(BETA_mp, 12)}; beta_sym - 1/2 ln 3 = {mp.nstr(BETA_mp - half_ln3, 8)} (relativ {mp.nstr((BETA_mp - half_ln3) / BETA_mp, 5)}); Fenster-Mitte 0.549429, Halbbreite 0.000355")

# ============================================================ K5
print("\n" + "=" * 100 + "\nK5: Kontrolle\n" + "=" * 100)
print(f"  N=2, Casimir-Flaeche^2 = k(k+2)/3: beta = {float(BETA_mp):.7f}; |beta - 0.5494056| = {abs(BETA - 0.5494056):.2e}")
print(f"  1/2 ln 3 = {float(half_ln3):.7f}; artanh(1/2) = {float(mp.atanh(mp.mpf(1)/2)):.7f}; Differenz {mp.nstr(half_ln3 - mp.atanh(mp.mpf(1)/2), 5)}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k717.")
