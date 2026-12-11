"""k827 (Test H558): Tiefe der Wandkette als dritte Querrichtung, omega frei. Vorab: Vorab_H558_Tiefe_der_Kette_als_Querrichtung.md (Kriterien fest).
Sedenionen-Kopf aus k825 (kopiert, nicht importiert). Aufruf aus diesem Ordner: python3 k827_test_h558.py > k827_out.txt
"""
import subprocess, time, itertools
import numpy as np
import sympy as sp
t_start = time.time()
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(16)
LB = np.array([np.array([mul(E[i], E[j]) for j in range(16)]).T for i in range(16)])
RB = np.array([np.array([mul(E[j], E[i]) for j in range(16)]).T for i in range(16)])
def Lm(a): return np.tensordot(a, LB, 1)
def Rm(a): return np.tensordot(a, RB, 1)
L8, R8 = Lm(E[8]), Rm(E[8])
G = -0.5 * L8 - R8
J = -L8 @ R8
A = 0.5 * (np.eye(16) - J); C = 0.5 * (np.eye(16) + J)
I16 = np.eye(16)
rng = np.random.default_rng(827)
def nvec(i):
    v = np.zeros(8); v[i] = 1.0; return v
bas = [nvec(i) for i in range(1, 8)]
def Lh(n): return Lm(np.concatenate([n, 0 * n]))
def nrm(X): return float(np.abs(X).max())
npass = nfail = 0
def chk(name, val, tol=1e-12, ok=None):
    global npass, nfail
    good = (val < tol) if ok is None else ok
    if good: npass += 1
    else: nfail += 1
    print(f"{'PASS' if good else 'FAIL'}  {name}: {val if not isinstance(val, float) else format(val, '.3e')}")
Jm = 1j * L8
def Mgen(w, Kr, K, Kp, nr, nl, nm):
    return L8 @ (1j * w * I16 + (Kr * Lh(nr) + K * Lh(nl) + Kp * Lh(nm)) @ G)
def kap3(Kr, K, Kp): return float(np.sqrt(Kr**2 + K**2 + Kp**2))
def expected(w, Kr, K, Kp):
    k = kap3(Kr, K, Kp); return w**2 - k**2/4, w**2 + 3*k**2/4
def spec_group(ev, tol=1e-6):
    out = []
    for e in sorted(ev, key=lambda z: (round(z.real, 5), round(z.imag, 5))):
        for g in out:
            if abs(g[0] - e) < tol: g[1] += 1; break
        else: out.append([e, 1])
    return [(complex(np.round(e, 8)), m) for e, m in out]
def spec_resid(w, Kr, K, Kp, M):
    m1, m2 = expected(w, Kr, K, Kp)
    exp = np.array([m1] * 12 + [m2] * 4, dtype=complex)
    ev = np.linalg.eigvals(M @ M)
    # Eigenwerte bei Jordan sind numerisch ungenau (~sqrt eps): Zuordnung per Sortierung
    key = lambda z: (round(z.real, 4), round(z.imag, 4))
    return float(np.abs(np.array(sorted(ev, key=key)) - np.array(sorted(exp, key=key))).max())
def kerdim(X, tol=1e-8):
    s = np.linalg.svd(X, compute_uv=False); return int((s < tol).sum())
def ker_seq(M, kmax=4, tol=1e-6):
    out = []; P = I16.astype(complex)
    for _ in range(kmax):
        P = P @ M; out.append(kerdim(P, tol))
    return out
def assoc_info(n1, n2, n3):
    a = lambda n: np.concatenate([n, 0*n]); x1, x2, x3 = a(n1), a(n2), a(n3)
    ass = mul(mul(x1, x2), x3) - mul(x1, mul(x2, x3))
    p = mul(x1, x2); par = abs(abs(p @ x3) - 1) < 1e-9
    return nrm(ass), par
def Pparts(w, Kr, K, Kp, nr, nl, nm):
    M = Mgen(w, Kr, K, Kp, nr, nl, nm); k = kap3(Kr, K, Kp)
    m1, m2 = expected(w, Kr, K, Kp)
    Rm_ = M - w * Jm
    PR = np.linalg.matrix_power((M @ M - m1 * I16) / (m2 - m1), 16)
    PU = I16 - PR
    return M, Rm_, PU, PR, m1, m2, k

print("=" * 100); print("k827 (Test H558): Tiefe als dritte Querrichtung, omega frei"); print("=" * 100)
try: print(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout)
except Exception as e: print("free nicht verfuegbar:", e)
chk("J^2 = 1", nrm(J @ J - I16)); chk("A,C Projektoren", max(nrm(A@A-A), nrm(C@C-C), nrm(A@C)))
chk("Jm^2 = 1 (Jm = i L8)", nrm(Jm @ Jm - I16))
# Kontrolle: Rueckfall auf k825 (K_rho = 0): M^2-Spektrum mit zwei Richtungen
Mk = Mgen(1.0, 0., 1.2, 1.6, bas[0], bas[0], bas[1])
chk("Kontrolle k825: K_rho=0 (nr=e1 egal), Spektrum M^2 = 12x(w^2-k^2/4), 4x(w^2+3k^2/4)", spec_resid(1.0, 0., 1.2, 1.6, Mk), 1e-6)

# ================= Teil a =================
print("\n--- Teil a: drei Querrichtungen, Spektrum von M^2, Wandalgebra auf U ---")
def idx(*ii): return [bas[i-1] for i in ii]
named = [("e1,e2,e3", (1,2,3)), ("e1,e2,e4", (1,2,4)), ("e1,e2,e5", (1,2,5)), ("e1,e3,e6", (1,3,6))]
tripels = [(nm, idx(*t)) for nm, t in named]
print("  Assoziativitaet der Basistripel (|(n1 n2) n3 - n1 (n2 n3)|, n3 = +-n1 n2?):")
for nm, (a, b, c) in tripels:
    r, par = assoc_info(a, b, c); print(f"    {nm}: Assoziator-Norm {r:.3f}, n3 = +-n1*n2: {par} -> {'assoziativ' if r < 1e-12 else 'NICHT assoziativ'}")
for _ in range(24):
    Q, _r = np.linalg.qr(rng.normal(size=(7, 3)))
    tripels.append((f"zufall{_+1}", [np.concatenate([[0.], Q[:, i]]) for i in range(3)]))
asr = [assoc_info(*t[1])[0] for t in tripels[4:]]
print(f"  zufaellige Tripel: Assoziator-Norm min {min(asr):.3f}, max {max(asr):.3f} (alle nicht assoziativ: {all(x>1e-6 for x in asr)})")
rates = [(1.0, 2., 2., 1.), (0.7, 2., 2., 1.), (1.3, 2., 2., 2.), (1.0, 2., 2., 2.), (1.0, 1.1, .4, 1.9), (0.8, 3., 1., 1.5)]
rates += [(rng.uniform(.5, 2), *rng.uniform(-3, 3, size=3)) for _ in range(3)]
# Spektrum-Ausdruck fuer ein generisches Beispiel
for nm, (a, b, c) in tripels[:4]:
    M = Mgen(1.0, 1.1, 0.4, 1.9, a, b, c)
    print(f"  Spektrum M^2 [{nm}] bei (w,Kr,K,Kp)=(1,1.1,.4,1.9): ", [(complex(np.round(e,6)), m) for e, m in spec_group(np.linalg.eigvals(M @ M), 1e-5)], " erwartet:", [round(x, 6) for x in expected(1.0, 1.1, .4, 1.9)])
res = {k: 0.0 for k in ["spec", "idemp", "PU_Jm", "PU_Rm", "Iw2", "anti", "Kw2", "tr12", "trace_dev"]}
worst = {}
tabl = {}
for nm, (a, b, c) in tripels:
    rs = 0.0
    for (w, Kr, K, Kp) in rates:
        k = kap3(Kr, K, Kp)
        if abs(k - 2*w) < 1e-3: continue
        M, Rm_, PU, PR, m1, m2, k = Pparts(w, Kr, K, Kp, a, b, c)
        s = spec_resid(w, Kr, K, Kp, M); res["spec"] = max(res["spec"], s); rs = max(rs, s)
        res["idemp"] = max(res["idemp"], nrm(PU @ PU - PU)); res["tr12"] = max(res["tr12"], abs(np.trace(PU).real - 12))
        res["PU_Jm"] = max(res["PU_Jm"], nrm(PU @ Jm - Jm @ PU)); res["PU_Rm"] = max(res["PU_Rm"], nrm(PU @ Rm_ - Rm_ @ PU))
        Iw = Rm_ / (k / 2)
        res["Iw2"] = max(res["Iw2"], nrm((Iw @ Iw + I16) @ PU)); res["anti"] = max(res["anti"], nrm((Jm @ Iw + Iw @ Jm) @ PU))
        res["Kw2"] = max(res["Kw2"], nrm(((Jm @ Iw) @ (Jm @ Iw) - I16) @ PU))
        tabl[(nm, w, Kr, K, Kp)] = (np.trace(PU).real, np.trace(PU @ C).real, np.trace(PU @ A).real, nrm(PU @ C))
    worst[nm] = rs
print("  Spektrum-Abweichung je Tripel (max ueber Ratensaetze; 4 Basistripel):", {k: f"{v:.2e}" for k, v in list(worst.items())[:4]})
print(f"  Spektrum-Abweichung zufaellige Tripel max: {max(list(worst.values())[4:]):.2e}")
chk("(a1) Spektrum M^2: 12x(w^2-k3^2/4), 4x(w^2+3k3^2/4), alle Tripel/Raten", res["spec"], 1e-7)
for nm in list(worst)[:4]: chk(f"     Tripel {nm} einzeln", worst[nm], 1e-7)
chk("(a2) P_U idempotent", res["idemp"], 1e-8); chk("(a2) tr P_U = 12", res["tr12"], 1e-8)
chk("(a3) [P_U, Jm] = 0", res["PU_Jm"], 1e-8); chk("(a3) [P_U, Rm] = 0", res["PU_Rm"], 1e-8)
chk("(a4) I_w^2 P_U = -P_U (I_w=Rm/(k3/2))", res["Iw2"], 1e-8); chk("(a4) {Jm, I_w} P_U = 0", res["anti"], 1e-8); chk("(a4) K_w^2 P_U = +P_U", res["Kw2"], 1e-8)
print("  Kern-/Richtungsanteil (tr P_U, tr P_U C, tr P_U A, max|P_U C|) fuer die 4 Basistripel:")
for key, v in tabl.items():
    if key[0] in dict(named) and key[1:] in [(1.0, 2., 2., 1.), (1.0, 2., 2., 2.), (1.0, 1.1, .4, 1.9)]:
        print(f"    {key[0]} (w,Kr,K,Kp)={key[1:]}: tr P_U={v[0]:.6f}, tr P_U C={v[1]:.6f}, tr P_U A={v[2]:.6f}, max|P_U C|={v[3]:.2e}")
allC = max(v[3] for v in tabl.values()); print(f"  max |P_U C| ueber alle Tripel/Raten: {allC:.3e}")
chk("(a5) U ganz in den Richtungen: P_U C = 0", allC, 1e-8)
# exakter Test mit sympy (rationale Werte)
print("  Exakt (sympy, rationale Werte): (M^2-mu1)(M^2-mu2) = 0 und det M")
def exactM(w, Kr, K, Kp, a, b, c):
    B = L8 @ (Kr * Lh(a) + K * Lh(b) + Kp * Lh(c)) @ G
    Bs = sp.Matrix(16, 16, lambda i, j: sp.Rational(int(round(2 * B[i, j] * 8)), 16))  # Vielfache von 1/16 abgesichert
    chkr = np.abs(np.array(Bs.tolist(), dtype=float) - B).max()
    L8s = sp.Matrix(16, 16, lambda i, j: sp.Integer(int(round(L8[i, j]))))
    return sp.I * w * L8s + Bs, chkr
for nm, (a, b, c) in tripels[:2]:
    for (w, Kr, K, Kp) in [(sp.Rational(1), 2, 2, 1), (sp.Rational(3, 2), 2, 2, 1), (sp.Rational(1), 2, 2, 2)]:
        t0 = time.time()
        Ms, cr = exactM(w, Kr, K, Kp, a, b, c)
        k2 = sp.Integer(Kr**2 + K**2 + Kp**2) / 4
        m1, m2 = w**2 - k2, w**2 + 3 * k2
        M2 = (Ms * Ms).applyfunc(sp.expand)
        Z = ((M2 - m1 * sp.eye(16)) * (M2 - m2 * sp.eye(16))).applyfunc(sp.expand)
        d = sp.factor(sp.expand(Ms.det(method="bareiss")))
        print(f"    {nm}, (w,K)=({w},{Kr},{K},{Kp}): Rundungsreste {cr:.1e}; (M^2-mu1)(M^2-mu2)=0: {Z == sp.zeros(16,16)}; det M = {d}; erwartet (mu1^6 mu2^2)^(1/2)-Form: det M^2 = mu1^12 mu2^4 = {sp.nsimplify(m1**12*m2**4)}; t={time.time()-t0:.1f}s")
        chk(f"    exakt {nm} (w,Kr,K,Kp)=({w},{Kr},{K},{Kp}): (M^2-mu1)(M^2-mu2) = 0", 0.0, ok=(Z == sp.zeros(16, 16)))
        chk(f"    exakt det(M)^2 = mu1^12 mu2^4", 0.0, ok=(sp.expand(d**2 - m1**12 * m2**4) == 0))

# ================= Teil b =================
print("\n--- Teil b: Nullpunkt kappa3 = 2 omega ---")
T4 = tripels[:4]
nullcases = [("(2,2,1) w=3/2", 1.5, 2., 2., 1.), ("(2,2,2) w=sqrt3", np.sqrt(3), 2., 2., 2.)]
for lab, w, Kr, K, Kp in nullcases:
    for nm, (a, b, c) in T4:
        M = Mgen(w, Kr, K, Kp, a, b, c); sv = np.linalg.svd(M, compute_uv=False)
        seq = ker_seq(M, 4, 1e-6); M2 = M @ M
        # Jordan-Laengen auf dem verallg. Eigenraum 0: dim ker M^k Folge
        print(f"    {lab} {nm}: sigma_min = {sv[-1]:.3e}, dim ker M^k (k=1..4) = {seq}, dim ker M^2 = {kerdim(M2,1e-6)}, Anzahl sigma<1e-6: {int((sv<1e-6).sum())}")
        chk(f"    {lab} {nm}: kerM nichtleer (sigma_min < 1e-8)", float(sv[-1]), 1e-8)
        chk(f"    {lab} {nm}: Jordan: dim ker M^2 > dim ker M (nicht diagonalisierbar)", 0.0, ok=(seq[1] > seq[0]))
print("  Vergleich bei omega = 1 (Kein Kern erwartet ausser (2,0,0) mit kappa3=2=2w):")
for lab, Kr, K, Kp in [("(2,2,1)", 2., 2., 1.), ("(2,2,2)", 2., 2., 2.), ("(2,0,0)", 2., 0., 0.)]:
    for nm, (a, b, c) in T4:
        M = Mgen(1.0, Kr, K, Kp, a, b, c); sv = np.linalg.svd(M, compute_uv=False)
        print(f"    w=1 {lab} {nm}: sigma_min = {sv[-1]:.6e}, |det M| = {abs(np.linalg.det(M)):.6e}, dim ker M^k = {ker_seq(M,4,1e-6)}")
    if lab != "(2,0,0)":
        M = Mgen(1.0, Kr, K, Kp, *T4[0][1]); chk(f"    w=1 {lab}: kein Kern (sigma_min > 1e-3)", 0.0, ok=(np.linalg.svd(M, compute_uv=False)[-1] > 1e-3))
    else:
        M = Mgen(1.0, Kr, K, Kp, *T4[0][1]); chk("    w=1 (2,0,0): Kern vorhanden (H554-Punkt)", float(np.linalg.svd(M, compute_uv=False)[-1]), 1e-8)

# ================= Teil c =================
print("\n--- Teil c ---")
print("  (c1) Eigenwerte von M, getrennt nach U (Eigenraum mu1) und Rest, an den Nullpunkten und bei generischem Punkt")
for lab, w, Kr, K, Kp in nullcases + [("generisch w=1.1,(1.1,.4,1.9)", 1.1, 1.1, .4, 1.9)]:
    for nm, (a, b, c) in T4[:2]:
        M, Rm_, PU, PR, m1, m2, k = Pparts(w, Kr, K, Kp, a, b, c)
        # Rest-Eigenwerte: Einschraenkung auf Bild von PR
        U_, s_, _ = np.linalg.svd(PR); r = int(round(np.trace(PR).real)); Bq = U_[:, :r]
        eR = np.linalg.eigvals(Bq.conj().T @ M @ Bq); resid = nrm(M @ Bq - Bq @ (Bq.conj().T @ M @ Bq))
        print(f"    {lab} {nm}: dim Rest = {r}, Eigenwerte von M auf Rest {[(complex(np.round(e,6)), m) for e, m in spec_group(eR,1e-5)]}, Invarianzrest {resid:.1e}, mu2 = {m2:.6f}")
        chk(f"    {lab} {nm}: Rest hat keinen Eigenwert 0 (min|ev| > 0.1)", 0.0, ok=(np.abs(eR).min() > 0.1))
print("   Rest-M^2-Eigenwert w^2+3k3^2/4 = 0 braeuchte w^2 = -3k3^2/4: fuer reelle w, Raten unmoeglich (nur w=k3=0).")
print("  (c2) feste Verhaeltnis k3/w = 2, Richtung d=(2,2,1)/3 bzw. (2,2,2)/sqrt12, w in {0.5,1,1.5,sqrt3,2,3}")
for dlab, d in [("(2,2,1)/3", np.array([2., 2., 1.]) / 3), ("(2,2,2)/sqrt12", np.array([2., 2., 2.]) / np.sqrt(12))]:
    for nm, (a, b, c) in T4[:2]:
        ref = None; rows = []
        for w in (0.5, 1.0, 1.5, np.sqrt(3), 2.0, 3.0):
            Kr, K, Kp = 2 * w * d
            M, Rm_, PU, PR, m1, m2, k = Pparts(w, Kr, K, Kp, a, b, c)
            if ref is None: ref = PU
            rows.append((w, nrm(PU - ref), np.trace(PU @ C).real, np.trace(PU @ A).real, ker_seq(M, 4, 1e-6), float(np.linalg.svd(M, compute_uv=False)[-1])))
        for r_ in rows: print(f"    {dlab} {nm}: w={r_[0]:.4f}: |P_U - P_U(w=0.5)|={r_[1]:.2e}, tr P_U C={r_[2]:.6f}, tr P_U A={r_[3]:.6f}, dim ker M^k={r_[4]}, sigma_min={r_[5]:.2e}")
        chk(f"    {dlab} {nm}: P_U unabhaengig von w bei festem k3/w", max(r_[1] for r_ in rows), 1e-8)
        chk(f"    {dlab} {nm}: Jordan-Folge unabhaengig von w", 0.0, ok=all(r_[4] == rows[0][4] for r_ in rows))
print("   zusaetzlich bei festen Raten (2,2,1) die Abhaengigkeit von w (generisch, k3/w variabel): P_U-Abstand zu w=3/2 -> zeigt nur die Abhaengigkeit vom Verhaeltnis:")
a, b, c = T4[0][1]; P0 = Pparts(1.5, 2., 2., 1., a, b, c)[2]
for w in (1.0, 1.2, 1.5, 2.0, 3.0): print(f"     w={w}: |P_U - P_U(3/2)| = {nrm(Pparts(w,2.,2.,1.,a,b,c)[2]-P0):.3e}, tr P_U C = {np.trace(Pparts(w,2.,2.,1.,a,b,c)[2]@C).real:.4f}")
print("  (c3) Skalierung M(lam w, lam K) = lam M(w, K)")
sc = 0.0
for nm, (a, b, c) in tripels[:8]:
    for (w, Kr, K, Kp) in rates[:4]:
        for lam in (0.3, 1.7, -2.0, 5.0):
            sc = max(sc, nrm(Mgen(lam*w, lam*Kr, lam*K, lam*Kp, a, b, c) - lam * Mgen(w, Kr, K, Kp, a, b, c)))
chk("(c3) M(lam w, lam K) = lam M(w,K)", sc, 1e-12)

# ================= Teil d =================
print("\n--- Teil d (Bericht) ---")
print("  omega = 1, K_rho = 2: det M und sigma_min")
for lab, Kr, K, Kp in [("(2,2,1)", 2., 2., 1.), ("(2,2,2)", 2., 2., 2.), ("(2,0,0)", 2., 0., 0.)]:
    for nm, (a, b, c) in T4[:2]:
        M = Mgen(1.0, Kr, K, Kp, a, b, c); sv = np.linalg.svd(M, compute_uv=False); m1, m2 = expected(1.0, Kr, K, Kp)
        print(f"    {lab} {nm}: det M = {np.linalg.det(M):.6e}, sigma_min = {sv[-1]:.6e}, mu1 = {m1:.4f}, mu2 = {m2:.4f}")
print("  omega = 3/2: 2x2-Wandalgebra u_eff = (3/2) j + (K_rho/2) i")
jj = np.diag([1., -1.]); ii = np.array([[0., 1.], [-1., 0.]])
for Kr in (2.0, 1.0, 3.0):
    ue = 1.5 * jj + (Kr / 2) * ii; sq = ue @ ue
    print(f"    K_rho={Kr}: u_eff^2 = {sq[0,0]:.6f} * 1 (Formel 9/4 - K_rho^2/4 = {9/4 - Kr**2/4:.6f}); Nebendiag {abs(sq[0,1])+abs(sq[1,0]):.1e}")
ue = 1.5 * jj + 1.0 * ii; chk("  u_eff^2 = 9/4 - K_rho^2/4 = 5/4 bei K_rho = 2 (ungleich 0)", 0.0, ok=abs((ue @ ue)[0, 0] - 1.25) < 1e-12)
print("  Bericht: bei omega=3/2 und (K_rho,K,K_perp)=(2,2,1) ist M nilpotent-artig auf U (Nullpunkt, Teil b), die 2x2-Wandalgebra mit Spiegel 3/2 ist aber NICHT entartet (u_eff^2=5/4):")
print("  die beiden Aussagen sind verschiedene Objekte (Feldgleichung quer zu x8 mit allen drei Raten vs. Wandalgebra mit nur K_rho); kein Treffer ohne weitere Setzung.")
print(f"\nLaufzeit {time.time()-t_start:.1f}s")
print(f"Zaehler: PASS = {npass}, FAIL = {nfail}")
