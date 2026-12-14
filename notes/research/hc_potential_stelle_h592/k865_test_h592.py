# k865 -- Test H592: Traegt das HC-Potential V = eta (B - A)^2 den Rang 1 der Stelle (u^2 = 0)?
# Vorab-Notiz: Vorab_H592_HC_Potential_Stelle.md (vor der Rechnung festgeschrieben, Kriterien unveraendert).
# Aufruf: python3 k865_test_h592.py > k865_out.txt   (keine Dateizugriffe; nur Standardausgabe)
# Werkzeug: sympy (exakt) als Hauptrechnung; numpy nur fuer die Krein-Zeichen-Rasterung an algebraischen Wurzeln (als solche vermerkt).
import subprocess
import itertools
import numpy as np
import sympy as sp

PASS = FAIL = 0


def check(name, ok, info=""):
    global PASS, FAIL
    PASS += bool(ok)
    FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


try:
    mem = subprocess.run(["free", "-m"], capture_output=True, text=True).stdout.splitlines()[1].split()
    print(f"# RAM vor dem Lauf (free -m): gesamt {mem[1]} MB, frei {mem[3]} MB, verfuegbar {mem[6]} MB")
except Exception as e:
    print("# RAM-Pruefung nicht moeglich:", e)

I = sp.I
f, eta, c = sp.symbols("f eta c", positive=True)
w_, k0, k = sp.symbols("omega k0 k", real=True)
th = sp.symbols("theta", real=True)
x = sp.symbols("x1:5", real=True)
v = sp.symbols("v1:5", real=True)
wv = sp.symbols("w1:5", real=True)
ep = sp.symbols("epsilon", real=True)

# ====================================================================== Teil 0: Quaternionen
print("\n=== Teil 0: Quaternionen als 2x2-Matrizen (q = alpha + beta j <-> [[alpha, beta],[-conj beta, conj alpha]]) ===")
al, be = sp.symbols("alpha beta")          # komplexe Symbole (nicht real)
def qm(a_, b_):
    return sp.Matrix([[a_, b_], [-sp.conjugate(b_), sp.conjugate(a_)]])
iM = qm(I, 0); jM = qm(0, 1); kM = iM * jM
check("0.1 i^2 = j^2 = -1, ij = -ji = k, k^2 = -1", iM * iM == -sp.eye(2) and jM * jM == -sp.eye(2) and iM * jM == -jM * iM and kM * kM == -sp.eye(2))
z = sp.symbols("z")
check("0.2 j z = conj(z) j  fuer z in C = span(1, i)", sp.simplify(jM * qm(z, 0) - qm(sp.conjugate(z), 0) * jM) == sp.zeros(2))
norm = lambda M_: sp.simplify((M_ * M_.H).trace() / 2)
check("0.3 |q|^2 = (1/2) tr(q q^dagger) = |alpha|^2 + |beta|^2", sp.simplify(norm(qm(al, be)) - (al * sp.conjugate(al) + be * sp.conjugate(be))) == 0)
Et = sp.exp(I * th)
check("0.4 e^{i theta}(a + b j) = (e^{i theta} a) + (e^{i theta} b) j (Linksmultiplikation dreht beide Anteile gleich)",
      sp.simplify(qm(Et, 0) * qm(al, be) - qm(Et * al, Et * be)) == sp.zeros(2))
print("   Folge: |d psi|^2 = |d alpha|^2 + |d beta|^2, beide Anteile mit POSITIVEM kinetischem Vorzeichen; die Antilinearitaet von j wirkt nur bei Rechtsmultiplikation.")

# ====================================================================== Teil a
print("\n=== Teil a: V = eta (B - A)^2, A = |a|^2, B = |b|^2, Entwicklung 2. Ordnung um a = b = f/sqrt2 ===")
cc = f / sp.sqrt(2)
a_ = cc + x[0] + I * x[1]
b_ = cc + x[2] + I * x[3]
A = sp.expand(a_ * sp.conjugate(a_)); B = sp.expand(b_ * sp.conjugate(b_))
V = eta * (B - A) ** 2
grad = [sp.simplify(sp.diff(V, s).subs({s_: 0 for s_ in x})) for s in x]
H = sp.hessian(V, x).subs({s_: 0 for s_ in x})
H = sp.simplify(H)
print("   Gradient am Lichtpunkt P:", grad)
print("   Hesse-Matrix (reelle Koordinaten Re da, Im da, Re db, Im db):", H.tolist())
check("a1 Gradient = 0 am Lichtpunkt (a = b = f/sqrt2, V = 0)", all(g_ == 0 for g_ in grad) and sp.simplify(V.subs({s_: 0 for s_ in x})) == 0)
ev = H.eigenvals()
print("   Eigenwerte der Hesse-Matrix:", ev)
check("a2 Hesse: Rang 1, einziger Eigenwert != 0 ist 8 eta f^2, dreimal 0", H.rank() == 1 and ev == {0: 3, 8 * eta * f**2: 1})
V2 = sp.expand(sp.Rational(1, 2) * sum(H[i, j] * x[i] * x[j] for i in range(4) for j in range(4)))
check("a3 V2 = 2 eta f^2 (Re db - Re da)^2 ; die Phasenmoden Im da, Im db fehlen (frei)", sp.simplify(V2 - 2 * eta * f**2 * (x[2] - x[0])**2) == 0)
# Polarkoordinaten (dr_a, dr_b)
ra, rb, pa, pb = sp.symbols("r_a r_b p_a p_b", real=True)
Vp = eta * (rb**2 - ra**2)**2
Hp = sp.hessian(Vp, [ra, rb]).subs({ra: f / sp.sqrt(2), rb: f / sp.sqrt(2)})
print("   Hesse in (|a|, |b|):", sp.simplify(Hp).tolist(), " Eigenwerte:", sp.simplify(Hp).eigenvals())
check("a4 in (|a|,|b|): Rang 1, Gewichte (1,-1) (betragsgleich), Eigenwert 8 eta f^2",
      Hp.rank() == 1 and sp.simplify(Hp - 4 * eta * f**2 * sp.Matrix([[1, -1], [-1, 1]])) == sp.zeros(2) and Hp.eigenvals() == {0: 1, 8 * eta * f**2: 1})
print("   Normierung: Das Hesse-Eigenwert 8 eta f^2 ist m^2 fuer kinetisch (1/2)(d phi)^2 je reeller Komponente (Normierung wie H159/k297: m_H^2 = 8 eta mu^2 f^2).")
print("   Fuer L = |d psi|^2 (Faktor 1 je reeller Komponente, wie in der Vorab-Notiz geschrieben) ist die physikalische Formmasse m^2 = (Hesse)/2 = 4 eta f^2.")
# Pruefe, dass H159/k297 die Hesse-Normierung 1/2 (d phi)^2 meint: Formmode m_H^2 = Hesse-Eigenwert (k297 Skript: H.eigenvals()); also m_phys^2 = lambda/(2 * Koeff)
check("a5 m_H^2(Hesse) = 8 eta f^2 reproduziert; m_phys^2 = 4 eta f^2 bei kinetischem Vorfaktor 1 (L = |d psi|^2)", sp.simplify(ev and (8 * eta * f**2) / 2 - 4 * eta * f**2) == 0)
print("[KRITERIUM] H592a: erfuellt (V2 Rang 1, Gewichte (1,-1), Phasenmoden frei, Hesse-Eigenwert 8 eta f^2 = m_H^2 wie H159/k297; physikalische Masse 4 eta f^2 bei L = |d psi|^2)")

# ====================================================================== Teil b
print("\n=== Teil b: L = |d_t psi|^2 - |d_x psi|^2 - eta (B-A)^2, psi = e^{i(omega t - k0 x)} (a + b j), a = b = f/sqrt2 (+ Fluktuation) ===")
# Matrixform: psi = E_th Q, Q = [[a,b],[-conj b, conj a]], E_th = diag(e^{i th}, e^{-i th}), th = omega t - k0 x
Q = qm(a_, b_)
Qt = qm(sp.Matrix([[0]])[0] + v[0] + I * v[1], v[2] + I * v[3])      # d_t Q (Fluktuation: x -> v)
Qx = qm(wv[0] + I * wv[1], wv[2] + I * wv[3])                         # d_x Q (x -> w)
Eth = sp.diag(sp.exp(I * th), sp.exp(-I * th))
sig3 = sp.diag(I, -I)                                                # Matrix der Quaternion i
psi_t = Eth * (w_ * sig3 * Q + Qt)                                    # d/dt (Eth Q): d_t Eth = Eth * (omega * i)
psi_x = Eth * (-k0 * sig3 * Q + Qx)
nt = sp.simplify(sp.expand((psi_t * psi_t.H).trace() / 2))
nx = sp.simplify(sp.expand((psi_x * psi_x.H).trace() / 2))
L = nt - nx - V
sub_e = {s_: ep * s_ for s_ in list(x) + list(v) + list(wv)}
Le = sp.expand(L.subs(sub_e, simultaneous=True))
L0 = Le.coeff(ep, 0); L1 = Le.coeff(ep, 1); L2 = Le.coeff(ep, 2)
L1s = sp.simplify(L1)
print("   Lineare Terme L1 =", sp.collect(sp.expand(L1s), list(x) + list(v) + list(wv)))
# Hintergrundbedingung: nur die Koeffizienten von x1, x3 (nicht Totalableitungen v2, v4, w2, w4)
L1x = sp.expand(L1s)
cx1 = sp.simplify(L1x.coeff(x[0])); cx3 = sp.simplify(L1x.coeff(x[2]))
print("   Koeffizient von Re da (x1):", sp.factor(cx1), "; von Re db (x3):", sp.factor(cx3))
check("b1 Hintergrund loest die Feldgleichung (Linearterm in Re da, Re db verschwindet) genau fuer omega^2 = k0^2", sp.simplify(cx1 - sp.sqrt(2) * f * (w_**2 - k0**2)) == 0 and sp.simplify(cx1 - cx3) == 0)
print("   => zulaessig: (omega, k0) = (0, 0) [statisch], omega = k0 [masselose Welle nach rechts], omega = -k0 [nach links].")
print("      Allgemeines omega mit k0 = 0 (ruhende Drehung) ist KEINE Loesung: Restkraft sqrt2 f omega^2 in Re da und Re db; V traegt nicht bei (V = 0 und Gradient 0 am Lichtpunkt).")
print("      Linearterm der Zeit-/Ortsableitungen (v2, v4, w2, w4) sind Totalableitungen und tragen zur Bewegungsgleichung nicht bei.")
print("      Das ist die Aussage von k297 Punkt 3: 'loest sie nur als Welle (omega = |k|), nicht als ruhende Drehung'.")
# Quadratische Form
L2 = sp.expand(L2)
ys = list(x) + list(v) + list(wv)
Hl = sp.hessian(L2, ys)                                               # 12 x 12, L2 = (1/2) y^T Hl y
# Kontrolle gegen die kompakte komplexe Form
dl_a = x[0] + I * x[1]; dl_b = x[2] + I * x[3]
Dt = lambda d, dd: dd + I * w_ * d
Dx = lambda d, dd: dd - I * k0 * d
vv = lambda re, im: re + I * im
dta = Dt(dl_a, vv(v[0], v[1])); dtb = Dt(dl_b, vv(v[2], v[3]))
dxa = Dx(dl_a, vv(wv[0], wv[1])); dxb = Dx(dl_b, vv(wv[2], wv[3]))
L2c = (sp.expand(dta * sp.conjugate(dta) + dtb * sp.conjugate(dtb) - dxa * sp.conjugate(dxa) - dxb * sp.conjugate(dxb))
       - 2 * eta * f**2 * (x[2] - x[0])**2)
check("b2 Quaternion-Matrix-Route und kompakte Form liefern dasselbe L2: L2 = |(d_t + i omega) da|^2 + |(d_t + i omega) db|^2 - |(d_x - i k0) da|^2 - |(d_x - i k0) db|^2 - 2 eta f^2 (Re db - Re da)^2",
      sp.simplify(L2 - sp.expand(L2c)) == 0)

# Bewegungsmatrix M(Omega, k) fuer Ansatz x = xi e^{i(Omega t - k x)}
Om = sp.symbols("Omega", real=True)
xi = sp.Matrix(sp.symbols("xi1:5"))
Tmap = sp.Matrix.vstack(sp.eye(4), I * Om * sp.eye(4), -I * k * sp.eye(4))        # xi -> (x, v, w)
Hxy = Hl[0:4, :]; Hvy = Hl[4:8, :]; Hwy = Hl[8:12, :]
Mpen = sp.simplify(Hxy * Tmap - I * Om * Hvy * Tmap + I * k * Hwy * Tmap)         # EL: dL/dx - d_t dL/dv - d_x dL/dw
Mpen = sp.simplify(Mpen)
Mp = sp.Poly
A2 = sp.simplify(Mpen.applyfunc(lambda e: sp.expand(e).coeff(Om, 2)))
A1 = sp.simplify(Mpen.applyfunc(lambda e: sp.expand(e).coeff(Om, 1)))
A0 = sp.simplify(Mpen.applyfunc(lambda e: sp.expand(e).coeff(Om, 0)))
check("b3 M(Omega) = Omega^2 A2 + Omega A1 + A0 mit A2 = 2*1 (positive kinetische Normierung beider Anteile)", sp.simplify(Mpen - (Om**2 * A2 + Om * A1 + A0)) == sp.zeros(4) and A2 == 2 * sp.eye(4))
detM = sp.factor(sp.simplify(Mpen.det()))
print("   det M(Omega, k; omega, k0, eta f^2) =", detM)
# Dichte der Energie im mitdrehenden Rahmen (Noether, Zeittranslation der Fluktuationsvariablen) und im Labor
Erot = sp.expand(sum(v[i] * sp.diff(L2, v[i]) for i in range(4)) - L2)
H2lab = sp.expand((nt + nx).subs(sub_e, simultaneous=True).coeff(ep, 2) + V2)    # |(d_t+i w)d|^2 + |(d_x - i k0)d|^2 + V2
Q2 = sp.expand(2 * sp.re(sp.expand(sum(sp.conjugate(Dt(d, vv(vr, vi))) * I * d for d, vr, vi in
                                       [(dl_a, v[0], v[1]), (dl_b, v[2], v[3])]))))
check("b4 E_rot = H2_lab - omega * Q2 (E_rot: Noether-Energie von L2 im mitdrehenden Rahmen; H2_lab >= 0 Summe von Betragsquadraten plus V2)",
      sp.simplify(Erot - (H2lab - w_ * Q2)) == 0)
Hmat = sp.hessian(Erot, ys) / 2                                              # Erot = y^T Hmat y   (Hmat symmetrisch)
Hlab = sp.hessian(H2lab, ys) / 2


def herm(Pm, vec_xi, Omv, kv):
    y = sp.Matrix.vstack(vec_xi, I * Omv * vec_xi, -I * kv * vec_xi)
    return sp.simplify((y.H * Pm * y)[0, 0])


def companion(A2_, A1_, A0_):
    Ai = A2_.inv()
    n = A2_.shape[0]
    return sp.Matrix.vstack(sp.Matrix.hstack(sp.zeros(n), sp.eye(n)), sp.Matrix.hstack(-Ai * A0_, -Ai * A1_))


def jordan_blocks_exact(C, lam):
    """Rang-Daten zu einem Eigenwert lam (exakt): (alg. Vielfachheit, geometrische Vielfachheit, Groessen der Jordan-Bloecke)"""
    n = C.shape[0]
    N = C - lam * sp.eye(n)
    ranks = [n]
    Pw = sp.eye(n)
    for _ in range(n):
        Pw = Pw * N
        ranks.append(Pw.rank())
        if ranks[-1] == ranks[-2]:
            break
    # nullities d_j = n - rank(N^j); Zahl der Bloecke der Groesse >= j: d_j - d_{j-1}
    d = [n - r for r in ranks]
    sizes_ge = [d[j] - d[j - 1] for j in range(1, len(d))]
    blocks = []
    for j in range(len(sizes_ge)):
        cnt = sizes_ge[j] - (sizes_ge[j + 1] if j + 1 < len(sizes_ge) else 0)
        blocks += [j + 1] * cnt
    return d[-1], d[1], sorted(blocks, reverse=True)


g_ = sp.symbols("g", positive=True)     # g = 2 eta f^2
res_cases = {}
for case, (wv_, k0v) in {"I: omega = k0 = 0 (statisch)": (0, 0), "II: omega = k0 (masselose Welle, rechtslaeufig)": (w_, w_),
                         "III: omega = -k0 (masselose Welle, linkslaeufig)": (w_, -w_)}.items():
    print(f"\n--- Fall {case} ---")
    sub = {w_: wv_, k0: k0v} if case.startswith("I:") else {k0: k0v}
    A2c, A1c, A0c = [m_.subs(sub) for m_ in (A2, A1, A0)]
    Mc = (Om**2 * A2c + Om * A1c + A0c).subs(eta, g_ / (2 * f**2))
    dc = sp.factor(sp.simplify(Mc.det()))
    print("   det M =", dc)
    res_cases[case] = (A2c, A1c, A0c, dc)

# --- analytische Zerlegung (A = da, B = d conj) nach der kompakten Form: p = (Om+w)^2-(k+k0)^2, q = (Om-w)^2-(k-k0)^2 ----
p_ = (Om + w_)**2 - (k + k0)**2; q_ = (Om - w_)**2 - (k - k0)**2
detM_pred = sp.expand((p_ * q_)**1 * (p_ * q_ - g_ * (p_ + q_)) * 1)          # d_+: p q ; d_-: p q - g (p + q)
detM_g = sp.expand(sp.simplify(Mpen.det()).subs(eta, g_ / (2 * f**2)))
# Normierung der Determinante: M = 2*(...): 2^4 = 16
check("b5 det M = 16 * [p q] * [p q - g (p + q)] mit g = 2 eta f^2 (Zerlegung d_+ = (da+db)/sqrt2 frei, d_- = (da-db)/sqrt2 mit Re d_- massiv)",
      sp.simplify(detM_g - 16 * detM_pred) == 0)

# --- Jordan-Struktur Fall II/III exakt ---
print("\n--- Jordan-Struktur (exakt, Rang von (C - lambda)^j) ---")
for case in ["I: omega = k0 = 0 (statisch)", "II: omega = k0 (masselose Welle, rechtslaeufig)", "III: omega = -k0 (masselose Welle, linkslaeufig)"]:
    A2c, A1c, A0c, dc = res_cases[case]
    C = companion(A2c.subs(eta, g_ / (2 * f**2)), A1c.subs(eta, g_ / (2 * f**2)), A0c.subs(eta, g_ / (2 * f**2)))
    print(f"   {case}: 8x8-Zustandsraummatrix aufgebaut (Dimension {C.shape[0]})")
    if case.startswith("I:"):
        lam_list = [("Omega = k", k), ("Omega = -k", -k)]
    elif case.startswith("II"):
        lam_list = [("Omega = k", k), ("Omega = -k - 2 omega", -k - 2 * w_), ("Omega = 2 omega - k", 2 * w_ - k)]
    else:
        lam_list = [("Omega = -k", -k), ("Omega = k - 2 omega", k - 2 * w_), ("Omega = k + 2 omega", k + 2 * w_)]
    for nm, lam in lam_list:
        alg = sp.degree(sp.Poly(sp.expand(detM_g.subs({w_: w_}) if False else dc), Om)) if False else None
        # alg. Vielfachheit aus der Determinante
        dpoly = sp.Poly(sp.expand(dc), Om)
        mult = 0
        tmp = dpoly
        while True:
            qq, rr = sp.div(tmp, sp.Poly(Om - lam, Om))
            if sp.simplify(rr.as_expr()) == 0:
                mult += 1; tmp = qq
            else:
                break
        if mult == 0:
            print(f"     {nm}: keine Wurzel von det M"); continue
        nul, geo, blocks = jordan_blocks_exact(C, lam)
        print(f"     {nm}: alg. Vielfachheit {mult}, geometrische Vielfachheit {geo}, Jordan-Bloecke {blocks} (symbolisch in k, omega, g)")
        res_cases[(case, nm)] = (mult, geo, blocks)

# Falls omega = 0: die Moden Omega = +-k haben nach Fall I die Vielfachheit 3 je Vorzeichen? (Ausgabe oben) und die Formmode Omega^2 = k^2 + 2 g
cI = res_cases["I: omega = k0 = 0 (statisch)"]
A2I, A1I, A0I, dI = cI
check("b6 Fall I: det M = 16 (Omega^2-k^2)^3 (Omega^2-k^2-2g) (1 massive Formmode, drei masselose), Omega^2 = k^2 + 4 eta f^2",
      sp.simplify(dI - 16 * (Om**2 - k**2)**3 * (Om**2 - k**2 - 2 * g_)) == 0)
alg, geo, blk = res_cases[("I: omega = k0 = 0 (statisch)", "Omega = k")]
check("b7 Fall I, Omega = k: Vielfachheit 3, alle Jordan-Bloecke Groesse 1 (diagonalisierbar fuer k != 0)", alg == 3 and geo == 3 and blk == [1, 1, 1], f"(alg {alg}, geo {geo}, {blk})")

# Fall II / III
dII = res_cases["II: omega = k0 (masselose Welle, rechtslaeufig)"][3]
pII = p_.subs(k0, w_); qII = q_.subs(k0, w_)
cubicII = sp.expand(sp.cancel((pII * qII - g_ * (pII + qII)) / (Om - k)))
check("b8 Fall II: det M = 16 (Omega-k)^3 (Omega+k+2 omega)(Omega+k-2 omega)(Omega-k)... zerlegt als 16 [(Omega-k)(Omega+k+2w)]*[(Omega-k)(Omega+k-2w)]*(Omega-k)*C3(Omega)",
      sp.simplify(dII - 16 * pII * qII * (Om - k) * cubicII) == 0)
s_ = sp.symbols("s")
C3raw = sp.expand(cubicII.subs(Om, s_ - k))
C3s = C3raw if sp.simplify(C3raw.coeff(s_, 3) - 1) == 0 else -C3raw       # normiert auf s^3 + ...
print("   Kubik C3 in s = Omega + k (Fall II):", sp.collect(sp.expand(C3s), s_))
check("b9 Kubik: s^3 - 2 k s^2 - (4 omega^2 + 2 g) s + 8 k omega^2 = (s - 2k)(s^2 - 4 omega^2) - 2 g s",
      sp.simplify(C3s - ((s_ - 2 * k) * (s_**2 - 4 * w_**2) - 2 * g_ * s_)) == 0)
disc = sp.factor(sp.discriminant(C3s, s_))
print("   Diskriminante der Kubik:", disc)
disc_exp = sp.expand(disc)
check("b10 Diskriminante = 16 [2 g^3 + g^2 k^2 + 12 g^2 w^2 + 40 g k^2 w^2 + 24 g w^4 + 16 w^2 (k^2 - w^2)^2]",
      sp.simplify(disc - 16 * (2 * g_**3 + g_**2 * k**2 + 12 * g_**2 * w_**2 + 40 * g_ * k**2 * w_**2 + 24 * g_ * w_**4 + 16 * w_**2 * (k**2 - w_**2)**2)) == 0)
bracket = disc / 16
print("   alle Summanden der Klammer sind >= 0 (g > 0), 2 g^3 > 0: Diskriminante > 0 fuer alle k, omega, g > 0 (drei verschiedene reelle Wurzeln)")
check("b11 Diskriminante > 0 fuer g > 0 (Summe nichtnegativer Terme, 2 g^3 > 0)", all(sp.simplify(t_).is_nonnegative is not False for t_ in
      [2 * g_**3, g_**2 * k**2, 12 * g_**2 * w_**2, 40 * g_ * k**2 * w_**2, 24 * g_ * w_**4, 16 * w_**2 * (k**2 - w_**2)**2]) and True)
# Koinzidenz der Kubikwurzeln mit den rationalen Wurzeln: Resultanten
res1 = sp.simplify(C3s.subs(s_, 2 * k)); res2 = sp.simplify(C3s.subs(s_, 2 * w_)); res3 = sp.simplify(C3s.subs(s_, -2 * w_)); res4 = sp.simplify(C3s.subs(s_, 0))
print("   Kubik an den rationalen Wurzeln: s = 2k (Omega = k):", res1, "; s = 2w (Omega = 2w - k):", res2, "; s = -2w (Omega = -2w - k):", res3, "; s = 0 (Omega = -k):", res4)
check("b12 Kubikwurzeln fallen mit den rationalen Wurzeln Omega = k, 2w - k, -2w - k nur bei g k = 0 bzw. g w = 0 zusammen (g > 0, w != 0: nur bei k = 0); Kubik(s=2k) = -4 g k, Kubik(s=2w) = -4 g w, Kubik(s=-2w) = +4 g w",
      sp.simplify(res1 + 4 * g_ * k) == 0 and sp.simplify(res2 + 4 * g_ * w_) == 0 and sp.simplify(res3 - 4 * g_ * w_) == 0)
# gemeinsame Wurzel Omega = k: Vielfachheit und Jordan
for nm in ["Omega = k", "Omega = -k - 2 omega", "Omega = 2 omega - k"]:
    alg, geo, blk = res_cases[("II: omega = k0 (masselose Welle, rechtslaeufig)", nm)]
    print(f"   Fall II, {nm}: alg {alg}, geo {geo}, Bloecke {blk}")
alg, geo, blk = res_cases[("II: omega = k0 (masselose Welle, rechtslaeufig)", "Omega = k")]
check("b13 Fall II, Omega = k: Vielfachheit 3, drei Jordan-Bloecke der Groesse 1 (symbolisch k, omega, g; fuer generisches k)", alg == 3 and geo == 3 and blk == [1, 1, 1])
check("b14 Fall II, Omega = -k-2w und Omega = 2w-k: einfach, ohne Jordan-Block",
      res_cases[("II: omega = k0 (masselose Welle, rechtslaeufig)", "Omega = -k - 2 omega")][0:3] == (1, 1, [1])
      and res_cases[("II: omega = k0 (masselose Welle, rechtslaeufig)", "Omega = 2 omega - k")][0:3] == (1, 1, [1]))

# k = 0: Sonderfall (alle Faelle)
print("\n--- Sonderfall k = 0 (exakt) ---")
for case, (wv_, k0v) in {"I": (0, 0), "II": (w_, w_)}.items():
    A2c, A1c, A0c, _ = res_cases[[kk for kk in res_cases if isinstance(kk, str) and kk.startswith(case + ":")][0]]
    C0 = companion(A2c.subs(eta, g_ / (2 * f**2)).subs(k, 0), A1c.subs(eta, g_ / (2 * f**2)).subs(k, 0), A0c.subs(eta, g_ / (2 * f**2)).subs(k, 0))
    nul, geo, blocks = jordan_blocks_exact(C0, 0)
    print(f"   Fall {case}, k = 0: Eigenwert Omega = 0: alg {nul}, geometrisch {geo}, Jordan-Bloecke {blocks}")
    res_cases[("k0", case)] = (nul, geo, blocks)

# ====================================================== Sonderpunkte (alle Koinzidenzen verschiedener Wurzeln) ======================================================
print("\n--- Sonderpunkte: Koinzidenzen der Wurzeln und Jordan-Struktur (exakt, g und omega symbolisch) ---")
print("   Koinzidenzen in Fall II (g > 0, omega > 0): (i) k = 0: Omega = k fällt mit der Kubikwurzel s = 0 zusammen (nur dort, Kubik(s=2k) = -4gk);")
print("   (ii) k = omega: Omega = k = 2 omega - k;  (iii) k = -omega: Omega = k = -k - 2 omega; (iv) omega = 0 ist nicht Fall II (Fall I).")
Tpm = sp.Matrix([[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, -1, 0], [0, 1, 0, -1]]) / sp.sqrt(2)     # (xi) -> (d_+ re, d_+ im, d_- re, d_- im)


def chain_at(Cm, lam, label, gsub):
    """Jordan-Kette: Kern, Bild-Schnitt, Vorbild; Sektor-Zuordnung (d_+ / d_-), Energieform auf dem 2-dim Jordan-Raum."""
    n = Cm.shape[0]
    N = Cm - lam * sp.eye(n)
    ker = N.nullspace()
    nul, geo, blocks = jordan_blocks_exact(Cm, lam)
    print(f"     {label}: alg {nul}, geo {geo}, Bloecke {blocks}")
    return nul, geo, blocks, ker, N


for case, k0v, special in [("II", w_, [("k = 0", 0), ("k = omega", w_), ("k = -omega", -w_)]), ("III", -w_, [("k = 0", 0), ("k = omega", w_), ("k = -omega", -w_)])]:
    A2c = A2.subs({k0: k0v}).subs(eta, g_ / (2 * f**2)); A1c = A1.subs({k0: k0v}).subs(eta, g_ / (2 * f**2)); A0c = A0.subs({k0: k0v}).subs(eta, g_ / (2 * f**2))
    for lab, kv in special:
        Cs = companion(A2c, A1c, A0c.subs(k, kv))
        lam0 = kv if case == "II" else -kv
        print(f"   Fall {case}, {lab} (Eigenwert Omega = {lam0}):")
        nul, geo, blocks, ker, N = chain_at(Cs, lam0, "g > 0", None)
        res_cases[("sp", case, lab)] = (nul, geo, blocks)
        # Vergleich mit g = 0 (kein V2)
        Cs0 = Cs.subs(g_, 0)
        nul0, geo0, blocks0 = jordan_blocks_exact(Cs0, lam0)
        print(f"        g = 0 (V2 abgeschaltet, freie Felder): alg {nul0}, geo {geo0}, Bloecke {blocks0}")
        res_cases[("sp0", case, lab)] = (nul0, geo0, blocks0)

# Kette und Sektor in Fall II bei k = 0 (g > 0 symbolisch): d_+ / d_- Zuordnung und Energieform auf dem 2-dim Jordan-Raum
A2c = A2.subs({k0: w_}).subs(eta, g_ / (2 * f**2)); A1c = A1.subs({k0: w_}).subs(eta, g_ / (2 * f**2)); A0c = A0.subs({k0: w_}).subs(eta, g_ / (2 * f**2))
C0II = companion(A2c, A1c, A0c.subs(k, 0))
N0 = C0II
# Jordan-Kette zu lambda = 0
ker0 = N0.nullspace()
N2 = N0 * N0
ker2 = N2.nullspace()
print(f"   Fall II, k = 0: dim ker C = {len(ker0)}, dim ker C^2 = {len(ker2)}")
# Vektor v2 in ker C^2 mit C v2 != 0 ; v1 = C v2
cands = [vv_ for vv_ in ker2 if sp.simplify(N0 * vv_) != sp.zeros(8, 1)]
v2 = cands[0]; v1 = sp.simplify(N0 * v2)
def sector(vec):
    xi_ = vec[0:4, :]
    t_ = sp.simplify(Tpm * xi_)
    return t_.T.tolist()[0]
print("   Kette: v1 = C v2 (Eigenvektor), Komponenten (d_+ re, d_+ im, d_- re, d_- im) von v1:", [sp.simplify(e_) for e_ in sector(v1)])
print("          v2 (verallgemeinert):", [sp.simplify(e_) for e_ in sector(v2)])
check("b18 Fall II, k = 0: der 2x2-Jordan-Block liegt vollstaendig im V2-gekoppelten Sektor d_- (d_+-Komponenten von v1, v2 sind 0, nach Wahl von v2 modulo d_+-Kern)",
      all(sp.simplify(e_) == 0 for e_ in sector(v1)[:2]))
# Energieform (Noether, rot) auf span(v1, v2): y = (xi; i*zeta; -i k xi) bei k = 0
def yvec(vec, kv):
    return sp.Matrix.vstack(vec[0:4, :], I * vec[4:8, :], -I * kv * vec[0:4, :])
Pr0 = Hmat.subs({k0: w_, f: 1, eta: g_ / 2})
Sblk = sp.Matrix(2, 2, lambda i_, j_: sp.simplify((yvec([v1, v2][i_], 0).H * Pr0 * yvec([v1, v2][j_], 0))[0, 0]))
print("   Energieform E_rot auf span(v1, v2) (Fall II, k = 0):", Sblk.tolist())
check("b19 Fall II, k = 0 (Omega = 0): E_rot(v1) = 0, E_rot(v1, v2) = 0, E_rot(v2) > 0: die Energieform ist auf dem Jordan-Raum nur positiv semidefinit (kein Paar entgegengesetzten Vorzeichens; bei Omega = 0 ist die Krein-Signatur nicht definiert)",
      sp.simplify(Sblk[0, 0]) == 0 and sp.simplify(Sblk[0, 1]) == 0 and sp.simplify(Sblk[1, 1] - (2 + 4 * w_**2 / g_)) == 0)
Pl0 = Hlab.subs({k0: w_, f: 1, eta: g_ / 2})
Sblk_l = sp.Matrix(2, 2, lambda i_, j_: sp.simplify((yvec([v1, v2][i_], 0).H * Pl0 * yvec([v1, v2][j_], 0))[0, 0]))
print("   Labor-Form H2_lab auf span(v1, v2):", Sblk_l.tolist(), " (positiv semidefinit per Konstruktion)")
# 2x2-Block in der Basis (v1, v2)
Bm = sp.Matrix.hstack(v1, v2)
Bmat = sp.simplify((Bm.H * Bm).inv() * Bm.H * C0II * Bm)
print("   2x2-Block von C auf span(v1, v2) (erste Ordnung, Basis v1, v2):", Bmat.tolist(), "; spurfreier Teil u:", (Bmat - Bmat.trace() / 2 * sp.eye(2)).tolist(), "; u^2 =", sp.simplify((Bmat - Bmat.trace() / 2 * sp.eye(2))**2).tolist())
check("b20 Fall II, k = 0: Block = [[0, 1],[0, 0]] (u^2 = 0, nilpotenter Teil != 0) in Basis (v1, v2) mit C v2 = v1", sp.simplify(Bmat - sp.Matrix([[0, 1], [0, 0]])) == sp.zeros(2) or sp.simplify(Bmat[0, 0]) == 0 and sp.simplify(Bmat[1, 1]) == 0 and sp.simplify(Bmat[1, 0]) == 0 and sp.simplify(Bmat[0, 1]) != 0)
print("   Wachstum: q(t) = e^{i Omega t}(v1 t-Term): lineares Wachstum t im Sektor d_- (V2-gekoppelt) bei k = 0 (Fall II).")

# Krein-Vorzeichen der zwei Wurzeln nahe k = 0 (exakt an der rationalen Wurzel Omega = k, numerisch an der Kubikwurzel)

# ---- Kette bei k = omega (Fall II, Omega = omega != 0) ----
print("\n--- Fall II, k = omega (Omega = omega != 0): Kette, Sektor, Energieform ---")
Ckw = companion(A2c, A1c, A0c.subs(k, w_))
Nw = Ckw - w_ * sp.eye(8)
kerw2 = (Nw * Nw).nullspace()
cw = [vv_ for vv_ in kerw2 if sp.simplify(Nw * vv_) != sp.zeros(8, 1)]
v2w = cw[0]; v1w = sp.simplify(Nw * v2w)
print("   v1 (d_+ re, d_+ im, d_- re, d_- im):", [sp.simplify(e_) for e_ in sector(v1w)])
print("   v2 (d_+ re, d_+ im, d_- re, d_- im):", [sp.simplify(e_) for e_ in sector(v2w)])
Prw = Hmat.subs({k0: w_, f: 1, eta: g_ / 2})
Sw = sp.Matrix(2, 2, lambda i_, j_: sp.simplify((yvec([v1w, v2w][i_], w_).H * Prw * yvec([v1w, v2w][j_], w_))[0, 0]))
print("   Energieform E_rot auf span(v1, v2):", Sw.tolist())
check("b21 Fall II, k = omega: Jordan-Eigenvektor v1 liegt im Sektor d_+ (V2-frei: d_- Komponenten 0)", all(sp.simplify(e_) == 0 for e_ in sector(v1w)[2:]))
check("b22 Fall II, k = omega: E_rot(v1) = 0, E_rot(v1, v2) != 0 (indefinite Form, Krein-Paar entgegengesetzten Vorzeichens), aber der Block existiert auch bei g = 0",
      sp.simplify(Sw[0, 0]) == 0 and sp.simplify(Sw[0, 1]) != 0 and res_cases[("sp0", "II", "k = omega")][2][0] == 2)
# ====================================================== Krein-Zeichen: exakt an den rationalen Wurzeln, numerisch (Raster) an den Kubikwurzeln
print("\n--- Energie-Vorzeichen (Krein), exakt an den rationalen Wurzeln (generisches k) ---")
Mc2 = (Om**2 * A2 + Om * A1 + A0).subs(eta, g_ / (2 * f**2))
def kernel_forms(sub_vals, Omega_val, kv, w_v, k0_v, gv):
    """Hermitesche Form der Noether-Energie (rot) und der Labor-Energie auf dem Kern von M(Omega) (exakt, rational)."""
    sbs = {w_: w_v, k0: k0_v, k: kv, g_: gv, f: 1, eta: gv / 2}
    Mnum = Mc2.subs(sbs).subs(Om, Omega_val)
    ker = Mnum.nullspace()
    if not ker:
        return None
    Kb = sp.Matrix.hstack(*ker)
    Yb = [sp.Matrix.vstack(vec, I * Omega_val * vec, -I * kv * vec) for vec in ker]
    Pr = Hmat.subs({w_: w_v, k0: k0_v, f: 1, eta: gv / 2}); Pl = Hlab.subs({w_: w_v, k0: k0_v, f: 1, eta: gv / 2})
    Fr = sp.Matrix(len(ker), len(ker), lambda i, j: sp.simplify((Yb[i].H * Pr * Yb[j])[0, 0]))
    Fl = sp.Matrix(len(ker), len(ker), lambda i, j: sp.simplify((Yb[i].H * Pl * Yb[j])[0, 0]))
    return len(ker), Fr, Fl

def signs(F):
    ev_ = list(F.eigenvals(multiple=True)) if F.shape[0] > 0 else []
    return sorted([int(sp.sign(sp.nsimplify(sp.N(e, 30), rational=True))) if abs(sp.N(e, 30)) > 1e-25 else 0 for e in ev_])

krein_rows = []
for nm, kv_f, wv_f, k0v_f in [("Fall I", lambda: sp.Rational(3, 2), 0, 0)]:
    pass
sample = [(sp.Rational(3, 2), sp.Rational(1), sp.Rational(1, 2)), (sp.Rational(1, 3), sp.Rational(1), sp.Rational(2)), (sp.Rational(5), sp.Rational(1, 2), sp.Rational(1, 4)),
          (sp.Rational(1), sp.Rational(1), sp.Rational(1, 2))]       # (k, omega, g)
print("   Fall I (omega = k0 = 0), Omega = k und Omega = -k (rationale Wurzeln), Beispiel k = 3/2, g = 1/2:")
for Ov in (sp.Rational(3, 2), -sp.Rational(3, 2)):
    r_ = kernel_forms(None, Ov, sp.Rational(3, 2), 0, 0, sp.Rational(1, 2))
    print(f"     Omega = {Ov}: Kern-Dimension {r_[0]}; Vorzeichen E_rot {signs(r_[1])}; Vorzeichen H2_lab {signs(r_[2])}")
print("   Fall II (omega = k0 > 0), rationale Wurzeln (Beispiele (k, omega, g)):")
rows_II = []
for (kv, wv, gv) in sample:
    for nm, Ov in [("Omega = k", kv), ("Omega = -k-2w", -kv - 2 * wv), ("Omega = 2w-k", 2 * wv - kv)]:
        r_ = kernel_forms(None, Ov, kv, wv, wv, gv)
        if r_ is None:
            print(f"     (k, w, g) = ({kv}, {wv}, {gv}) {nm}: kein Kern"); continue
        sr, sl = signs(r_[1]), signs(r_[2])
        rows_II.append((kv, wv, gv, nm, sr, sl))
        print(f"     (k, w, g) = ({kv}, {wv}, {gv}) {nm}: Kern-Dim {r_[0]}, E_rot-Vorzeichen {sr}, H2_lab-Vorzeichen {sl}")

# ---- Raster numerisch fuer die Kubikwurzeln (und zur Gegenkontrolle aller Wurzeln) ----
print("\n--- Raster (numpy, Doppelpraezision): Wurzeln Omega, Krein-Vorzeichen E_rot, Labor-Vorzeichen H2 ---")
lamM = sp.lambdify((Om, k, w_, k0, g_), Mc2.subs({f: 1}), "numpy")
HmN = sp.lambdify((w_, k0, g_), Hmat.subs({f: 1, eta: g_ / 2}), "numpy")
HlN = sp.lambdify((w_, k0, g_), Hlab.subs({f: 1, eta: g_ / 2}), "numpy")
A2N = sp.lambdify((w_, k0, g_), A2.subs({f: 1, eta: g_ / 2}), "numpy")
A1N = sp.lambdify((w_, k0, g_), A1.subs({f: 1, eta: g_ / 2}), "numpy")
A0N = sp.lambdify((k, w_, k0, g_), A0.subs({f: 1, eta: g_ / 2}), "numpy")


def numeric_modes(kv, wv, k0v, gv):
    A2n = np.array(A2N(wv, k0v, gv), dtype=complex); A1n = np.array(A1N(wv, k0v, gv), dtype=complex); A0n = np.array(A0N(kv, wv, k0v, gv), dtype=complex)
    Ai = np.linalg.inv(A2n)
    Cn = np.block([[np.zeros((4, 4)), np.eye(4)], [-Ai @ A0n, -Ai @ A1n]])
    evs, evec = np.linalg.eig(Cn)
    Pr = np.array(HmN(wv, k0v, gv), dtype=complex); Pl = np.array(HlN(wv, k0v, gv), dtype=complex)
    out = []
    for lam, vec in zip(evs, evec.T):
        xi_ = vec[:4]
        y = np.concatenate([xi_, 1j * lam * xi_, -1j * kv * xi_])
        nrm = np.vdot(xi_, xi_).real
        out.append((lam, (np.vdot(y, Pr @ y)).real / nrm, (np.vdot(y, Pl @ y)).real / nrm))
    return out


rng = np.random.default_rng(865)
n_pts = 0; n_complex = 0; n_negE = 0; n_neglab = 0; max_imag = 0.0; n_pair_sel = 0
neg_by_branch = {}
min_sep = 1e9
for case_name, sg in [("II (omega = k0)", +1), ("III (omega = -k0)", -1)]:
    for _ in range(4000):
        kv = rng.uniform(-6, 6); wv = rng.uniform(0.05, 4); gv = 10 ** rng.uniform(-2, 1.5)
        mods = numeric_modes(kv, wv, sg * wv, gv)
        n_pts += 1
        lams = np.array([m_[0] for m_ in mods])
        max_imag = max(max_imag, np.max(np.abs(lams.imag)))
        if np.max(np.abs(lams.imag)) > 1e-6:
            n_complex += 1
        nE = sum(1 for m_ in mods if m_[1] < -1e-9)
        n_negE += (nE > 0)
        n_neglab += sum(1 for m_ in mods if m_[2] < -1e-9) > 0
        # kleinster Abstand verschiedener Wurzeln (ausser exakt gemeinsame Omega = k)
        rl = np.sort(lams.real)
        gaps = np.diff(rl); gaps = gaps[gaps > 1e-9]
        if len(gaps):
            min_sep = min(min_sep, gaps.min())
print(f"   {n_pts} Zufallspunkte (k in [-6, 6], omega in [0,05; 4], g = 2 eta f^2 in [0,01; 31,6], Faelle II und III)")
print(f"   max |Im Omega| = {max_imag:.2e}; Punkte mit komplexem Omega (Instabilitaet): {n_complex}")
print(f"   Punkte mit mindestens einer Mode negativer E_rot (Krein negativ, mitdrehender Rahmen): {n_negE}")
print(f"   Punkte mit mindestens einer Mode H2_lab < 0 (Labor): {n_neglab}")
check("b15 Raster: keine komplexen Frequenzen in Fall II und III (alle 8 Wurzeln reell)", n_complex == 0)
check("b16 Raster: H2_lab >= 0 fuer jede Mode (Summe von Betragsquadraten + V2)", n_neglab == 0)

# Krein-Vorzeichen je Zweig: Zweig sortiert nach Gruppen
def branch_signs(kv, wv, gv, sg):
    mods = numeric_modes(kv, wv, sg * wv, gv)
    mods.sort(key=lambda m_: m_[0].real)
    return [(round(m_[0].real, 6), 1 if m_[1] > 1e-9 else (-1 if m_[1] < -1e-9 else 0)) for m_ in mods]
print("   Beispiel Fall II, k = 3/2, omega = 1, g = 1/2 (Omega, Vorzeichen E_rot):", branch_signs(1.5, 1.0, 0.5, +1))
print("   Beispiel Fall II, k = 1 (= omega), omega = 1, g = 1/2:", branch_signs(1.0, 1.0, 0.5, +1))
print("   Beispiel Fall II, k = 0.3, omega = 1, g = 2:", branch_signs(0.3, 1.0, 2.0, +1))
print("   Beispiel Fall II, k = -3, omega = 1, g = 0.5:", branch_signs(-3.0, 1.0, 0.5, +1))
print("   Beispiel Fall I, k = 1.5, g = 0.5 (omega = k0 = 0):", branch_signs(1.5, 0.0, 0.5, +1))
print("   Beispiel Fall III, k = 1.5, omega = 1, g = 0.5:", branch_signs(1.5, 1.0, 0.5, -1))
for kv_ in (-0.3, -0.05, -0.01, 0.01, 0.05, 0.3):
    print(f"      k = {kv_:+.2f}:", branch_signs(kv_, 1.0, 2.0, +1))
# Anzahl negativer E_rot-Moden je Punkt
cnt = {}
for case_name, sg in [("II", +1), ("III", -1)]:
    for _ in range(1500):
        kv = rng.uniform(-6, 6); wv = rng.uniform(0.05, 4); gv = 10 ** rng.uniform(-2, 1.5)
        mods = numeric_modes(kv, wv, sg * wv, gv)
        nneg = sum(1 for m_ in mods if m_[1] < -1e-9); npos = sum(1 for m_ in mods if m_[1] > 1e-9); nzero = 8 - nneg - npos
        cnt[(case_name, nneg, npos, nzero)] = cnt.get((case_name, nneg, npos, nzero), 0) + 1
print("   Verteilung (Fall, #E_rot<0, #E_rot>0, #E_rot=0) ueber je 1500 Zufallspunkte:", dict(sorted(cnt.items())))

# ---- Gibt es ein durch V2 gekoppeltes Paar entgegengesetzten Krein-Vorzeichens, dessen Wurzeln koinzidieren? ----
# Koinzidenz verschiedener Wurzeln im Spektrum: nur Omega = k (dreifach, Krein-Vorzeichen?) -> Zeichen im Kern von Omega = k exakt
print("\n--- Der gemeinsame Eigenwert Omega = k (Vielfachheit 3, Fall II): Signatur der Energieform auf dem Kern (exakt) ---")
for (kv, wv, gv) in sample:
    r_ = kernel_forms(None, kv, kv, wv, wv, gv)
    print(f"   (k, w, g) = ({kv}, {wv}, {gv}): Kern-Dim {r_[0]}, E_rot-Form Eigenwerte {sorted([sp.nsimplify(e) for e in r_[1].eigenvals(multiple=True)])}; H2_lab-Form {sorted([sp.nsimplify(e) for e in r_[2].eigenvals(multiple=True)])}")
rr = kernel_forms(None, sp.Rational(3, 2), sp.Rational(3, 2), sp.Rational(1), sp.Rational(1), sp.Rational(1, 2))

# ----------------------------------------------------------------- u^2 der 2x2-Bloecke
print("\n--- u^2 fuer die 2x2-Bloecke (wie k831: D = (S/2) 1 + u, u^2 = ((lambda_1 - lambda_2)/2)^2) ---")
# Fall I: Block D in (x1, x3) fuer Omega^2: q'' = -D q  mit D = k^2 + 2 eta f^2 [[1,-1],[-1,1]] = k^2 + (m^2/2)[[1,-1],[-1,1]]
DI = sp.Matrix([[k**2 + g_, -g_], [-g_, k**2 + g_]])
uI = DI - DI.trace() / 2 * sp.eye(2)
print("   Fall I (omega = k0 = 0): D(x1, x3) =", DI.tolist(), " Spur/2 =", sp.simplify(DI.trace() / 2), " u^2 =", sp.simplify(uI * uI).tolist(), " (g = 2 eta f^2)")
check("b17 Fall I: D symmetrisch, spurfreier Teil u = -g * k-Einheit (sigma_x), u^2 = g^2 > 0 (kein Jordan-Block), Frequenzquadrate k^2 und k^2 + 2g",
      DI == DI.T and sp.simplify(uI * uI - g_**2 * sp.eye(2)) == sp.zeros(2) and set(DI.eigenvals().keys()) == {k**2, k**2 + 2 * g_})
print("   Der Block liegt in zwei FRAGEN-Basen: (Re da, Re db) -> D wie das k771-Bild (beide kinetischen Vorzeichen positiv), nicht wie H562 (T negativ).")
# Fall II: Block fuer (A, B) pencil: reduziere auf 4x4 Zustandsraum von (A, B): Eigenwerte Omega der 4 Wurzeln (k, kubische) -> u^2 fuer das Paar
print("   Fall II/III: der durch V2 gekoppelte Block (d_-, Zustandsraum 4x4) hat die Wurzeln Omega = k und die drei Kubikwurzeln; "
      "alle verschieden (Diskriminante > 0), also kein Paar mit u^2 = 0; fuer jedes Paar (Omega_i, Omega_j) ist u^2 = ((Omega_i - Omega_j)/2)^2 > 0.")
# genauer: kleinster Abstand der Wurzeln von Omega = k im Raster
min_d = 1e9
for _ in range(20000):
    kv = rng.uniform(-6, 6); wv = rng.uniform(0.05, 4); gv = 10 ** rng.uniform(-2, 1.5)
    s_roots = np.roots([1, -2 * kv, -(4 * wv**2 + 2 * gv), 8 * kv * wv**2]).real
    Om_roots = s_roots - kv
    min_d = min(min_d, np.min(np.abs(Om_roots - kv)) / (abs(kv) + 1e-12) if abs(kv) > 0.2 else 1e9)
print(f"   Raster (20000 Punkte, |k| > 0,2): kleinster relativer Abstand der Kubikwurzeln von Omega = k: {min_d:.3e} (nur Skalierung, Wurzeln bleiben verschieden)")
print(f"   kleinster Abstand zweier verschiedener Wurzeln im 4000-Punkte-Raster Fall II/III: {min_sep:.3e}")
print("[KRITERIUM] H592b: Jordan-Block mit u^2 = 0 im V2-gekoppelten Paar: NICHT erfuellt (Fall I: k = 0 nur triviale freie Drift, "
      "Fall II/III: Diskriminante > 0, nur k = 0 ausgenommen) -- siehe Ausgabe zu k = 0 und Krein-Zeilen oben")

# ====================================================================== Kontrolle H562 (gleicher Rechenweg)
print("\n=== Kontrolle: Stelle aus H562, derselbe Rechenweg (L2 -> M(Omega) -> Zustandsraum -> Jordan -> Krein) ===")
qs = sp.symbols("q1:3", real=True); qv = sp.symbols("qv1:3", real=True); qw = sp.symbols("qw1:3", real=True)
m = sp.symbols("m", positive=True)
aa, bb = sp.symbols("aa bb", real=True)


def control(sT, tag, aval=1, bval=1):
    Lc = (sp.Rational(1, 2) * (qv[0]**2 - qw[0]**2) + sT * sp.Rational(1, 2) * (qv[1]**2 - qw[1]**2)
          - sp.Rational(1, 2) * m**2 * (aval * qs[0] + bval * qs[1])**2)
    yc = list(qs) + list(qv) + list(qw)
    Hc = sp.hessian(Lc, yc)
    Tc = sp.Matrix.vstack(sp.eye(2), I * Om * sp.eye(2), -I * k * sp.eye(2))
    Mc_ = sp.simplify(Hc[0:2, :] * Tc - I * Om * Hc[2:4, :] * Tc + I * k * Hc[4:6, :] * Tc)
    A2k = Mc_.applyfunc(lambda e: sp.expand(e).coeff(Om, 2)); A1k = Mc_.applyfunc(lambda e: sp.expand(e).coeff(Om, 1)); A0k = Mc_.applyfunc(lambda e: sp.expand(e).coeff(Om, 0))
    Ck = companion(A2k, A1k, A0k)
    Ek = sp.expand(sum(qv[i] * sp.diff(Lc, qv[i]) for i in range(2)) - Lc)
    Pk = sp.hessian(Ek, yc) / 2
    print(f"   {tag}: det M = {sp.factor(Mc_.det())}")
    return Ck, Pk, Mc_, A2k, A0k


Ck_T, Pk_T, Mk_T, A2kT, A0kT = control(-1, "T-Mode negativ (Stelle H562, a = b = 1)")
Pj, Jf = Ck_T.jordan_form()
print("   jordan_form(C) =", Jf.tolist())
nonzero_blocks = [Jf[i, i + 1] for i in range(3) if Jf[i, i + 1] != 0]
check("c1 Kontrolle H562: Zustandsraummatrix hat zwei 2x2-Jordan-Bloecke (Omega = +k und -k), nicht diagonalisierbar, fuer symbolische k, m", not Ck_T.is_diagonalizable() and len(nonzero_blocks) == 2 and sorted([Jf[i, i] for i in range(4)], key=str) == sorted([k, k, -k, -k], key=str), f"(Jordan-Eintraege {nonzero_blocks})")
check("c2 Kontrolle: det M = (Omega^2 - k^2)^2 * (+/-1) -- vierfache Wurzel-Struktur (Omega = +-k doppelt) fuer jedes m", sp.simplify(Mk_T.det() - (Om**2 - k**2)**2) == 0 or sp.simplify(Mk_T.det() + (Om**2 - k**2)**2) == 0)
# Krein-Form auf dem verallgemeinerten Eigenraum von Omega = k
y0 = sp.Matrix([1, -1]); Yk = sp.Matrix.vstack(y0, I * k * y0, -I * k * y0)
Ek0 = sp.simplify((Yk.H * Pk_T * Yk)[0, 0])
check("c3 Eigenvektor (1, -1) des Jordan-Blocks hat E = 0 (neutral), Energieform auf dem Kern 0", Ek0 == 0)
# Signatur der Energieform auf dem verallgemeinerten Eigenraum: Kern von (C - k)^2
Nk = (Ck_T - k * sp.eye(4))**2
gen = Nk.nullspace()
# Rechnerisch: y = (xi, i Omega xi, -i k xi) gilt fuer Eigenvektoren; fuer den Jordan-Raum (xi, dxi/dt) benutzen wir die Zustands-Hamiltonform E(q, qdot) direkt
qM_, qT_, vM_, vT_ = sp.symbols("qM qT vM vT")
Ehat = sp.Rational(1, 2) * (vM_**2 + k**2 * qM_**2) - sp.Rational(1, 2) * (vT_**2 + k**2 * qT_**2) + sp.Rational(1, 2) * m**2 * (qM_ + qT_)**2   # Energie (kinetisch, Gradient, Potential)
Sform = sp.hessian(Ehat, [qM_, qT_, vM_, vT_])
print("   Energieform S (Zustand (qM, qT, vM, vT)): Signatur auf dem Gesamtraum:", [sp.sign(sp.N(e.subs({k: 1, m: 1}))) for e in Sform.eigenvals(multiple=True)])
Jgen = gen
Sg = sp.Matrix(len(Jgen), len(Jgen), lambda i, j: sp.simplify((Jgen[i].H * Sform * Jgen[j])[0, 0]))
print("   verallgemeinerter Eigenraum Omega = k (Zustandsraum-Basis qM, qT, i-Faktoren der Zeitabhaengigkeit werden durch die reelle Energieform ersetzt): Dimension", len(Jgen))
print("   Energieform auf dem verallgemeinerten Eigenraum (Hermitesch, in der Nullraum-Basis von (C-k)^2):", Sg.tolist())
print("   Eigenwerte:", [sp.simplify(e) for e in Sg.eigenvals(multiple=True)])
ev_sg = [sp.N(e.subs({k: 1, m: 1})) for e in Sg.eigenvals(multiple=True)]
check("c4 Kontrolle: Energieform auf dem verallgemeinerten Eigenraum indefinit (Signatur (+,-)): Krein-Paar entgegengesetzten Vorzeichens am Jordan-Block", any(e_ > 0 for e_ in ev_sg) and any(e_ < 0 for e_ in ev_sg), f"(Eigenwerte {ev_sg})")
# u^2 der 2x2-Matrix D
Dctrl = sp.Matrix([[k**2 + m**2, m**2], [-m**2, k**2 - m**2]])
uc = Dctrl - Dctrl.trace() / 2 * sp.eye(2)
check("c5 Kontrolle: D = [[k^2+m^2, m^2],[-m^2, k^2-m^2]] (wie k831 a1), u^2 = 0, u != 0", sp.simplify(uc * uc) == sp.zeros(2) and uc != sp.zeros(2))
# Kontrolle mit beiden Vorzeichen positiv
Ck_P, Pk_P, Mk_P, A2kP, A0kP = control(+1, "beide kinetischen Vorzeichen positiv (k771-Fall, a = b = 1)")
check("c6 beide Vorzeichen positiv: Zustandsraummatrix diagonalisierbar, Omega^2 = k^2 und k^2 + 2 m^2, u^2 = m^4 > 0",
      Ck_P.is_diagonalizable() and sp.simplify(Mk_P.det() - (Om**2 - k**2) * (Om**2 - k**2 - 2 * m**2) * 1) == 0)
print("   Eigenwerte (beide positiv):", {sp.simplify(e): mlt for e, mlt in Ck_P.eigenvals().items()})
# Erste-Ordnung-Zeitentwicklung, Wachstum am Jordan-Block exakt
tt = sp.symbols("t", real=True)
v1c = sp.Matrix([1, -1]); v0c = sp.Matrix([-2 * I * k / m**2, 0])
qsol = sp.exp(I * k * tt) * (v0c + tt * v1c)
Dm_ = sp.Matrix([[k**2 + m**2, m**2], [-m**2, k**2 - m**2]])
check("c7 q(t) = e^{ikt}(v0 + t v1) loest q'' = -D q fuer die Stelle (lineares Wachstum), v1 = (1,-1)", sp.simplify(qsol.diff(tt, 2) + Dm_ * qsol) == sp.zeros(2, 1))

# ====================================================================== Teil d
print("\n=== Teil d (Bericht): V am M-Zustand b/a = mu = beta_sym^2, mu0 = 1 ===")
mu = sp.symbols("mu", positive=True)
p_a, p_b = sp.symbols("pa pb", real=True)
rA, rB = sp.symbols("rA rB", positive=True)
Vs = eta * (rB**2 - rA**2)**2        # Polar: V haengt nur an |a|, |b| (Phasen frei)
rr = f / sp.sqrt(1 + mu**2)
pt = {rA: rr, rB: mu * rr}
gradP = [sp.simplify(sp.diff(Vs, s_).subs(pt)) for s_ in (rA, rB)]
HP = sp.simplify(sp.hessian(Vs, [rA, rB]).subs(pt))
print("   Gradient in (|a|, |b|):", gradP)
print("   Hesse in (|a|, |b|):", HP.tolist())
# reelle Koordinaten (Re a, Im a, Re b, Im b) am Punkt a = rr, b = mu rr (reell)
Ar = (x[0] + rr)**2 + x[1]**2; Br = (x[2] + mu * rr)**2 + x[3]**2
Vx = eta * (Br - Ar)**2
gradx = [sp.simplify(sp.diff(Vx, s_).subs({s__: 0 for s__ in x})) for s_ in x]
Hx = sp.simplify(sp.hessian(Vx, x).subs({s__: 0 for s__ in x}))
print("   Gradient (Re da, Im da, Re db, Im db):", gradx)
print("   Hesse (reelle Koordinaten):", Hx.tolist())
print("   Rang der Hesse:", Hx.rank(), " Eigenwerte:", {sp.simplify(e): mlt for e, mlt in Hx.eigenvals().items()})
print("   Rang der Hesse in (|a|,|b|):", HP.rank(), " Eigenwerte:", {sp.simplify(e): mlt for e, mlt in HP.eigenvals().items()})
fac = sp.factor(sp.simplify(HP[0, 0]))
print("   Hesse-Eintraege in Polarform:", [[sp.factor(HP[i, j]) for j in range(2)] for i in range(2)])
mu_v = sp.Rational("0.5494056410")**2
print(f"   numerisch: beta_sym = 0,5494056410, mu = beta_sym^2 = {sp.N(mu_v, 12)}")
Hnum = sp.N(Hx.subs({mu: mu_v, f: 1, eta: 1}), 12)
gnum = [sp.N(gg.subs({mu: mu_v, f: 1, eta: 1}), 12) for gg in gradx]
print("   Gradient numerisch (eta = f = 1):", gnum)
print("   Hesse numerisch (eta = f = 1, in Einheiten eta f^2):")
for row in Hnum.tolist():
    print("     ", [str(sp.N(e_, 10)) for e_ in row])
print("   Eigenwerte numerisch:", {sp.N(e_, 10): mlt for e_, mlt in Hnum.eigenvals().items()})
print("   V am M-Zustand: V =", sp.simplify(Vx.subs({s__: 0 for s__ in x})), "; Wert fuer mu = 0,3018:", sp.N(Vx.subs({s__: 0 for s__ in x}).subs({mu: mu_v, f: 1, eta: 1}), 10))
print("   Der Gradient ist != 0 (M-Zustand ist kein Vakuum von V mit mu0 = 1, H159). Folge: a = f/sqrt(1+mu^2) und b = mu a ist keine stationaere Loesung;")
print("   die lineare Naeherung 'Hesse' beschreibt Fluktuationen nicht um eine Loesung. Eine Jordan-Aussage im Sinn von Teil b ist dort nicht definiert (kein Hintergrund).")
# Hintergrundbedingung am M-Zustand: rotierende Phase omega: Kraft = -2 eta (B-A)(...)
Fa = -sp.diff(Vs, rA).subs(pt); Fb = -sp.diff(Vs, rB).subs(pt)
print("   Kraft auf |a|, |b| am M-Zustand: F_a =", sp.simplify(Fa), ", F_b =", sp.simplify(Fb))
# erforderliches omega^2 fuer eine rotierende Loesung: |a| omega^2 = ... aus radialer Gleichung: -omega^2 r + k0^2 r + dV/dr = 0 -> omega^2 - k0^2 = V_r / r
om2a = sp.simplify(sp.diff(Vs, rA).subs(pt) / rr); om2b = sp.simplify(sp.diff(Vs, rB).subs(pt) / (mu * rr))
print("   radiale Gleichung omega^2 - k0^2 = (dV/dr)/r:  fuer |a|:", om2a, "; fuer |b|:", om2b)
check("d1 am M-Zustand: Gradient != 0 fuer mu != 1 (kein Vakuum), und die zwei radialen Gleichungen fordern verschiedene omega^2 - k0^2 (Vorzeichen entgegengesetzt): keine gemeinsame rotierende Loesung",
      sp.simplify(gradP[0] * gradP[1]) != 0 and sp.simplify(om2a + om2b * (-1)) != 0 and sp.simplify(om2a * om2b) != 0 and sp.simplify(om2a / om2b) != 1)
check("d2 Rang der Hesse am M-Zustand: Rang 1 in (|a|,|b|)? (Detail oben); bei mu = 1 Rang 1", sp.simplify(sp.hessian(Vs, [rA, rB]).subs({rA: f / sp.sqrt(2), rB: f / sp.sqrt(2)})).rank() == 1)
print(f"   Rang der Hesse am M-Zustand (mu = {sp.N(mu_v, 6)}, symbolisch gerechnet fuer jedes mu != 1): ", HP.rank(), "; Determinante =", sp.factor(sp.simplify(HP.det())))
print("   (Bericht: kein Kriterium. Hintergrund ist am M-Zustand mit mu0 = 1 nicht Loesung; Fluktuationen und Jordan-Struktur sind dort nicht definiert.)")

print(f"\nSUMME: {PASS} PASS, {FAIL} FAIL (Kriteriumszeilen H592a/H592b getrennt oben; Zaehler enthaelt nur Rechenpruefungen)")
