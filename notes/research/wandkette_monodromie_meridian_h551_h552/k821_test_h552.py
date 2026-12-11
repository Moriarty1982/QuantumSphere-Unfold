# -*- coding: utf-8 -*-
"""k821 - Test H552: Welche Rate legt die Rang-1-Bedingung fest (Tiefe K_rho, Ring K, Meridian K_perp)?
sympy exakt + mpmath dps 30 (nur Zahlenwerte). Aufbau und Kriterien laut
Vorab_H552_Rang_1_und_die_Raten_der_Wand.md (nicht veraendert). Das Skript rechnet und sammelt Fundstellen,
das Urteil faellt der Autor. Ausgabe: k821_out.txt (im Ordner des Skripts)."""
import os
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
HERE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.path.dirname(HERE)
OUT = []
RES = []


def P(s=""):
    OUT.append(str(s))


def check(name, ok, detail=""):
    RES.append((name, bool(ok)))
    P(("[PASS] " if ok else "[FAIL] ") + name + ("  --  " + detail if detail else ""))


def zero(M):
    if sp.simplify(M) == sp.zeros(*M.shape):
        return True
    return all(sp.simplify(sp.expand_trig(x.rewrite(sp.exp))) == 0 for x in M)


# ---- Ressourcen
memav = "nicht lesbar"
try:
    with open("/proc/meminfo") as f:
        for ln in f:
            if ln.startswith("MemAvailable"):
                kb = int(ln.split()[1])
                memav = "%d kB = %.2f GB" % (kb, kb / 1048576.0)
except Exception as e:
    memav = "nicht lesbar: %s" % e
P("k821 - Test H552 (Rang 1 und die Raten der Wand: Tiefe, Ring, Meridian)")
P("Ressourcen-Check, freier Arbeitsspeicher vor dem Lauf (MemAvailable): %s" % memav)
P()

# ---- Konstanten und Konventionen (k776)
PI = mp.pi
tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c_ = tau0 / (2 * PI)
d_T = mp.log(3) / 2
WIN = (mp.mpf("0.54907"), mp.mpf("0.54978"))   # nur Information, kein Kriterium
i_m = sp.Matrix([[0, 1], [-1, 0]])
j_m = sp.diag(1, -1)
k_m = j_m * i_m
I2 = sp.eye(2)
Kr, K, Kp = sp.symbols("K_rho K K_perp", real=True)
rho, ell, mm, th = sp.symbols("rho ell m theta", real=True)


def dmat(t):
    return sp.cos(t / 2) * I2 - sp.sin(t / 2) * i_m      # exp(-t i/2)


def comm(A, B):
    return A * B - B * A


theta = Kr * rho + K * ell + Kp * mm
dth = dmat(theta)
dth_inv = dmat(-theta)
u_th = dmat(th) * j_m * dmat(-th)                          # u(theta) = d j d^-1
u_eff = j_m + (Kr / 2) * i_m

# ============================================================ V0
P("=" * 74); P("V0  Kontrollen"); P("=" * 74)
P("tau0 = %s,  c = %s,  d_T = %s" % (mp.nstr(tau0, 25), mp.nstr(c_, 25), mp.nstr(d_T, 25)))
beta0 = 2 / (4 + c_)
P("beta(K=2, r=1, w=1, k=4) = 2/(4+c) = %s" % mp.nstr(beta0, 20))
check("V0.a beta = 0,549417509080936 (15 Stellen)", abs(beta0 - mp.mpf("0.549417509080936")) < mp.mpf("5e-16"),
      "diff = %s" % mp.nstr(abs(beta0 - mp.mpf("0.549417509080936")), 5))
check("V0.b i^2 = -1, j^2 = 1, k = j*i = [[0,1],[1,0]]",
      i_m**2 == -I2 and j_m**2 == I2 and k_m == sp.Matrix([[0, 1], [1, 0]]))
u2 = sp.simplify(u_eff**2)
check("V0.c u_eff(K_rho=2)^2 = 0 exakt", zero(u2.subs(Kr, 2)))
check("V0.d u(theta) = cos(theta) j + sin(theta) k (expand_trig)",
      zero(sp.expand_trig(u_th - (sp.cos(th) * j_m + sp.sin(th) * k_m))))
check("V0.e d(theta) = Matrixexponential exp(-theta i/2) (Stuetzstelle 3/7, dps 30)",
      max(abs(complex(x)) for x in (dmat(sp.Rational(3, 7)) - (-sp.Rational(3, 7) * i_m / 2).exp()).evalf(30)) < 1e-25)
P()

# ============================================================ Teil a
P("=" * 74); P("Teil a  psi = d(theta) exp(rho u_eff) psi0,  theta = K_rho rho + K ell + K_perp m"); P("=" * 74)
P("u_eff = j + (K_rho/2) i = %s" % u_eff.tolist())
P("u_eff^2 = %s   (= (1 - K_rho^2/4) * 1)" % sp.simplify(u_eff**2).tolist())
check("a.1 u_eff^2 = (1 - K_rho^2/4) * 1 symbolisch", zero(u_eff**2 - (1 - Kr**2 / 4) * I2))
det_u = sp.simplify(u_eff.det())
P("det u_eff = %s ; tr u_eff = %s" % (det_u, sp.simplify(u_eff.trace())))
check("a.2 det u_eff = K_rho^2/4 - 1, unabhaengig von K und K_perp",
      sp.simplify(det_u - (Kr**2 / 4 - 1)) == 0 and not det_u.has(K) and not det_u.has(Kp))
sol = sp.solve(sp.Eq(det_u, 0), Kr)
P("Rang < 2  <=>  det = 0  <=>  K_rho in %s" % sol)
check("a.3 Rang 1 genau bei K_rho = +-2", set(sol) == {-2, 2})
rk = {v: u_eff.subs(Kr, v).rank() for v in [0, 1, sp.Rational(3, 2), 2, -2, 3]}
P("Rang u_eff(K_rho): %s" % rk)
check("a.4 Rang 1 bei +-2, sonst 2 (Stichproben 0, 1, 3/2, 3)",
      rk[2] == 1 and rk[-2] == 1 and all(rk[v] == 2 for v in [0, 1, sp.Rational(3, 2), 3]))

# exp(rho u_eff) in drei Regimen, jeweils mit eigener Parametrisierung
al, bt = sp.symbols("alpha beta_h", positive=True)
reg = {}
# K_rho < 2:  K_rho = 2 sin(alpha), q = cos(alpha), exp = cosh(rho q) + sinh(rho q)/q u
q = sp.cos(al)
reg["K_rho<2 (cosh)"] = (2 * sp.sin(al), sp.cosh(rho * q) * I2 + sp.sinh(rho * q) / q * u_eff)
# K_rho > 2:  K_rho = 2 cosh(b), q = sinh(b), exp = cos(rho q) + sin(rho q)/q u
qb = sp.sinh(bt)
reg["K_rho>2 (cos)"] = (2 * sp.cosh(bt), sp.cos(rho * qb) * I2 + sp.sin(rho * qb) / qb * u_eff)
for nm, (kr_expr, E) in reg.items():
    Es = E.subs(Kr, kr_expr)
    ue = u_eff.subs(Kr, kr_expr)
    r1 = sp.simplify((sp.diff(Es, rho) - ue * Es).applyfunc(lambda x: x.rewrite(sp.exp)))
    check("a.5 %s: dE/drho = u_eff E (symbolisch)" % nm, zero(r1) and zero(Es.subs(rho, 0) - I2))
E2 = I2 + rho * u_eff.subs(Kr, 2)
check("a.5 K_rho=2: E = 1 + rho u_eff, dE/drho = u_eff E, E(0)=1",
      zero(sp.diff(E2, rho) - u_eff.subs(Kr, 2) * E2) and zero(E2.subs(rho, 0) - I2))

# Kernschritt: d(theta) E loest d_rho psi = u(theta) psi fuer BELIEBIGE K, K_perp.
# d_rho d(theta) = K_rho d_theta d(theta) = -(K_rho/2) i d(theta); damit
#   d_rho psi = d [ -(K_rho/2) i + u_eff ] E psi0 = d j E psi0 = d j d^-1 psi
Ef = sp.Function("E_")(rho)               # beliebige Funktion, nur E' = u_eff E benutzt
Emat = sp.Matrix(2, 2, lambda a, b: sp.Function("e%d%d" % (a, b))(rho))
dpsi = sp.diff(dth, rho) * Emat + dth * sp.diff(Emat, rho)
subs_E = {sp.diff(Emat[a, b], rho): (u_eff * Emat)[a, b] for a in range(2) for b in range(2)}
dpsi_s = dpsi.subs(subs_E)
u_theta = dth * j_m * dth_inv
res = sp.simplify(dpsi_s - u_theta * dth * Emat)
P("psi' - u(theta) psi mit E' = u_eff E (E beliebige Loesung), K, K_perp, ell, m symbolisch: %s" % res.tolist())
check("a.6 d_rho psi = u(theta) psi fuer beliebige K, K_perp (symbolisch, theta = K_rho rho + K ell + K_perp m)", zero(res))
# explizit, K_rho = 2, voller psi
psi2 = (dth * E2).subs(Kr, 2)
u2th = (dth * j_m * dth_inv).subs(Kr, 2)
res2 = sp.simplify(sp.diff(psi2, rho) - u2th * psi2)
check("a.7 explizit K_rho = 2: psi = d(theta)(1 + rho u_eff), Rest 0 fuer beliebige K, K_perp", zero(res2))
# explizit, beide anderen Regimen, voller psi
for nm, (kr_expr, E) in reg.items():
    psi_x = (dth * E).subs(Kr, kr_expr)
    u_x = (dth * j_m * dth_inv).subs(Kr, kr_expr)
    rx = sp.simplify((sp.diff(psi_x, rho) - u_x * psi_x).applyfunc(lambda x: x.rewrite(sp.exp)))
    check("a.8 explizit %s: psi' - u psi = 0 (beliebige K, K_perp)" % nm, zero(rx))
# Unabhaengigkeit: die Rang-1-Bedingung haengt nur an K_rho
P("Rang-Aussage: u_eff = j + (K_rho/2) i enthaelt K und K_perp nicht (free_symbols = %s)" % sorted(map(str, u_eff.free_symbols)))
check("a.9 u_eff haengt nur von K_rho ab", u_eff.free_symbols == {Kr})
P()

# ============================================================ Teil b
P("=" * 74); P("Teil b  Zusammenhaenge, Kruemmungen, Erzeugerquadrat"); P("=" * 74)
psi_gen = dth * Emat
# A_ell, A_m aus psi (E unabhaengig von ell, m)
A_l = sp.simplify(sp.diff(dth, ell) * dth_inv)
A_m = sp.simplify(sp.diff(dth, mm) * dth_inv)
A_r = u_theta
P("A_rho = u(theta) = cos(theta) j + sin(theta) k = %s" % sp.simplify(A_r).tolist())
P("A_ell = (d_ell psi) psi^-1 = %s" % A_l.tolist())
P("A_m   = (d_m psi) psi^-1   = %s" % A_m.tolist())
check("b.1 A_ell = -(K/2) i, A_m = -(K_perp/2) i", zero(A_l + (K / 2) * i_m) and zero(A_m + (Kp / 2) * i_m))
# mitgedrehter Rahmen psi~ = d^-1 psi = E psi0
P("Mitgedrehter Rahmen psi~ = d(theta)^-1 psi = E(rho) psi0: A~_rho = u_eff, A~_ell = 0, A~_m = 0 (E haengt nicht von ell, m ab).")
At_r = sp.simplify(dth_inv * (A_r * dth - sp.diff(dth, rho)))
check("b.2 mitgedreht: A~_rho = d^-1 (A_rho d - d_rho d) = u_eff",
      zero(At_r - u_eff))
At_l = sp.simplify(dth_inv * (A_l * dth - sp.diff(dth, ell)))
At_m = sp.simplify(dth_inv * (A_m * dth - sp.diff(dth, mm)))
check("b.3 mitgedreht: A~_ell = A~_m = 0", zero(At_l) and zero(At_m))

# Kruemmungen (Konvention: d_a psi = A_a psi, Integrabilitaet d_a A_b - d_b A_a + [A_b, A_a] = 0)
def F(Aa, Ab, xa, xb):
    return sp.simplify(sp.diff(Ab, xa) - sp.diff(Aa, xb) + comm(Ab, Aa))


F_rl = F(A_r, A_l, rho, ell)
F_rm = F(A_r, A_m, rho, mm)
F_lm = F(A_l, A_m, ell, mm)
P("Kruemmungen (Hauptmodell, Transport = Drehung): F_rho,ell = %s ; F_rho,m = %s ; F_ell,m = %s"
  % (F_rl.tolist(), F_rm.tolist(), F_lm.tolist()))
check("b.4 F_rho,ell = F_rho,m = F_ell,m = 0 fuer beliebige K_rho, K, K_perp (flach)",
      zero(F_rl) and zero(F_rm) and zero(F_lm))
# Rueckwaerts: Transport in ell, m mit freier Staerke a_l, a_m (A = a i): welche Staerke ist integrabel?
a_l, a_m = sp.symbols("a_l a_m", real=True)
F_free = F(A_r, a_l * i_m, rho, ell)
ci_u = sp.simplify(comm(i_m, u_theta))
P("Rueckwaerts: A_ell = a_l i  ->  F_rho,ell = %s   ([i,u] = %s, ungleich 0)" % (F_free.tolist(), ci_u.tolist()))
cf2 = K / 2 + a_l
P("  F_rho,ell = (K/2 + a_l) [i,u]  ->  Integrabilitaet <=> a_l = -K/2")
check("b.5 F_rho,ell = (K/2 + a_l) [i,u], [i,u] != 0: Integrabilitaet erzwingt a_l = -K/2 (Transport-Staerke = Winkelrate, tautologisch), keine Beziehung K <-> K_rho",
      zero(F_free - cf2 * ci_u) and not zero(ci_u) and sp.solve(cf2, a_l) == [-K / 2])
F_free_m = F(A_r, a_m * i_m, rho, mm)
cm2 = Kp / 2 + a_m
check("b.6 analog Meridian: F_rho,m = (K_perp/2 + a_m) [i,u], a_m = -K_perp/2, keine Beziehung K_perp <-> K_rho oder K",
      zero(F_free_m - cm2 * ci_u) and sp.solve(cm2, a_m) == [-Kp / 2])

# Erzeugerquadrat laengs a d_rho + b d_ell + c d_m
a, b, c = sp.symbols("a b c", real=True)
G_lab = a * A_r + b * A_l + c * A_m
s_ = (b * K + c * Kp) / 2
sq_lab = sp.simplify(sp.expand_trig(G_lab * G_lab))
P("Erzeuger im Laborrahmen G = a u(theta) + b A_ell + c A_m = a u - s i, s = (bK + cK_perp)/2")
P("  G^2 = %s   (= (a^2 - s^2) * 1, da u und i antikommutieren)" % sq_lab.tolist())
check("b.7 Laborrahmen: G^2 = (a^2 - ((bK + cK_perp)/2)^2) * 1",
      zero(sp.expand_trig(G_lab * G_lab - (a**2 - s_**2) * I2)) and zero(sp.expand_trig(u_th * i_m + i_m * u_th)))
Dtheta = a * Kr + b * K + c * Kp
G_co = sp.simplify(dth_inv * G_lab * dth + (Dtheta / 2) * i_m)
P("Erzeuger im mitgedrehten Rahmen (Drehung mit der Rate D theta = a K_rho + b K + c K_perp laengs der Richtung):")
P("  G~ = d^-1 G d + (D theta/2) i = %s   (= a u_eff)" % G_co.tolist())
check("b.8 mitgedreht: G~ = a u_eff, G~^2 = a^2 (1 - K_rho^2/4) * 1, unabhaengig von b, c, K, K_perp",
      zero(G_co - a * u_eff) and zero(G_co * G_co - a**2 * (1 - Kr**2 / 4) * I2))
P("  -> Rang 1 laengs einer Richtung mit a != 0: nur bei K_rho = +-2. Rein laengs ell oder m (a = 0): G~ = 0 (Rang 0), Laborrahmen G^2 = -s^2 (Rang 2 fuer s != 0).")
P("  Laborrahmen Rang 1 <=> a = +-s, also 2a = +-(bK + cK_perp): eine Richtungsbedingung, keine Ratengleichung.")
check("b.9 Laborrahmen, a = 0: G^2 = -s^2 * 1 (nie nilpotent fuer s != 0)",
      zero(G_lab.subs(a, 0)**2 + s_.subs(a, 0)**2 * I2))

# Variante W: die Wandgleichung d psi = u(theta) psi (Wand-Generator u) wird laengs ell und m MIT Staerken lam, mu verlangt
P()
P("Variante W (NICHT Hauptmodell; zusaetzliche Annahme): die Wandgleichung gilt auch laengs ell und m:")
P("  d_ell psi = lam u(theta) psi,  d_m psi = mu u(theta) psi  (lam = mu = 1: Wandgleichung in allen Richtungen, 'Isotropie').")
lam, mu = sp.symbols("lam mu", real=True)
Aw_l, Aw_m = lam * u_theta, mu * u_theta
du = sp.diff(u_th, th)
Fw_rl = sp.simplify(sp.diff(Aw_l, rho) - sp.diff(A_r, ell) + comm(Aw_l, A_r))
# d/d rho bzw. d/d ell wirken auf u(theta(rho,ell,m)) ueber theta: d_rho u = K_rho du, d_ell u = K du
def Dd(M, var):
    return sp.simplify(sp.diff(M.subs(th, theta), var))
Fw_rl = sp.simplify(Dd(Aw_l, rho) - Dd(A_r, ell) + comm(Aw_l, A_r))
Fw_rm = sp.simplify(Dd(Aw_m, rho) - Dd(A_r, mm) + comm(Aw_m, A_r))
Fw_lm = sp.simplify(Dd(Aw_m, ell) - Dd(Aw_l, mm) + comm(Aw_m, Aw_l))
du_th = sp.simplify(du.subs(th, theta))
cond_rl = sp.simplify(Fw_rl - (lam * Kr - K) * du_th)
cond_rm = sp.simplify(Fw_rm - (mu * Kr - Kp) * du_th)
cond_lm = sp.simplify(Fw_lm - (mu * K - lam * Kp) * du_th)
P("  F_rho,ell = (lam K_rho - K) du/dtheta ;  F_rho,m = (mu K_rho - K_perp) du/dtheta ;  F_ell,m = (mu K - lam K_perp) du/dtheta")
check("b.10 Variante W: Kruemmungen = (lam K_rho - K), (mu K_rho - K_perp), (mu K - lam K_perp) mal du/dtheta",
      zero(cond_rl) and zero(cond_rm) and zero(cond_lm) and not zero(du_th))
solW = sp.solve([lam * Kr - K, mu * Kr - Kp], [K, Kp], dict=True)
P("  Integrabilitaet <=> K = lam K_rho, K_perp = mu K_rho (dritte Gleichung dann automatisch: mu*lam*K_rho - lam*mu*K_rho = 0): %s" % solW)
check("b.11 Variante W: lam = mu = 1 gibt K = K_perp = K_rho (Isotropie ist dann Integrabilitaet)",
      solW == [{K: lam * Kr, Kp: mu * Kr}] and sp.simplify((mu * K - lam * Kp).subs(solW[0])) == 0
      and solW[0][K].subs(lam, 1) == Kr and solW[0][Kp].subs(mu, 1) == Kr)
P("  Einordnung: die Gleichung K = lam K_rho entsteht NUR, wenn die Wandgleichung (Generator u, Rang-1-faehig) laengs ell und m verlangt wird;")
P("  das ist die Annahme 'eine Rate in allen Richtungen' selbst (lam = mu = 1), keine Folge von Rang 1 oder Integrabilitaet des Hauptmodells.")
P("  Fuer lam, mu != 1 (z.B. Wandgleichung nur mit halber Staerke laengs des Rings) bindet Integrabilitaet K nur an lam K_rho: eine Rate je Richtung bleibt frei, wenn lam frei ist.")
P()

# ============================================================ Teil d
P("=" * 74); P("Teil d  Folgen von K_rho = K = K_perp = 2 gegen K_perp = 1"); P("=" * 74)
P("d_T = 1/2 ln 3 = %s ; Formeln: z = ceil(d_T K_perp), r = z/K_perp, beta = K r w/(k + c), w = K r/2 (k795)" % mp.nstr(d_T, 20))
P("(A) Ring K = 2 und Tiefe K_rho = 2 fest, nur K_perp frei (k790/k793-Lesart):")
rowsA = []
for Kpv in range(1, 7):
    z = int(mp.ceil(d_T * Kpv))
    r = sp.Rational(z, Kpv)
    Kv = 2
    w = sp.Rational(Kv) * r / 2
    rowsA.append((Kpv, z, r, w))
    hits = []
    for k_ in range(1, 12):
        bv = Kv * mp.mpf(r.p) / r.q / (k_ + c_)
        if WIN[0] <= bv <= WIN[1]:
            hits.append((k_, mp.nstr(bv, 15)))
    P("  K_perp=%d: z=%d, r=%s, w=K r/2=%s (ganz: %s), beta(k) im Fenster fuer k in %s" %
      (Kpv, z, r, w, w.is_integer, hits if hits else "keinem k"))
check("d.1 (A) K_perp = 1: z = 1, r = 1, w = 1 ; K_perp = 2: z = 2, r = 1, w = 1",
      rowsA[0][1:] == (1, 1, 1) and rowsA[1][1:] == (2, 1, 1))
bA1 = 2 * mp.mpf(1) / (4 + c_)
bA2 = 2 * mp.mpf(2) / 2 / (4 + c_)
check("d.2 (A) beta(K_perp=1) = beta(K_perp=2) = 0,549417509080936 (gleiches r = 1)",
      abs(bA1 - bA2) < mp.mpf("1e-28") and abs(bA1 - mp.mpf("0.549417509080936")) < mp.mpf("5e-16"))
P("  K_perp = 3..6 in (A): z = %s, r = %s -> w = K r/2 = %s (nur K_perp mit w ganzzahlig und beta im Fenster tragen)" %
  ([x[1] for x in rowsA[2:]], [str(x[2]) for x in rowsA[2:]], [str(x[3]) for x in rowsA[2:]]))
P()
P("(B) EINE Rate in allen Richtungen: K_rho = K = K_perp = R (R ganzzahlig gelesen), z = ceil(d_T R), r = z/R, beta = R r/(k+c) = z/(k+c):")
rowsB = []
for R in range(1, 7):
    z = int(mp.ceil(d_T * R))
    r = sp.Rational(z, R)
    w = sp.Rational(R) * r / 2
    rk_ = u_eff.subs(Kr, R).rank()
    hits = []
    for k_ in range(1, 40):
        bv = mp.mpf(z) / (k_ + c_)
        if WIN[0] <= bv <= WIN[1]:
            hits.append((k_, mp.nstr(bv, 15)))
    rowsB.append((R, z, r, w, rk_, hits))
    P("  R=%d: z=%d, r=%s, w=R r/2=%s (ganz: %s), Rang u_eff=%d (u^2=%s*1), beta im Fenster fuer k in %s" %
      (R, z, r, w, w.is_integer, rk_, sp.simplify(1 - sp.Rational(R)**2 / 4), hits if hits else "keinem k<40"))
check("d.3 (B) R = 2: z = 2, r = 1, w = 1, Rang 1, k = 4, beta = 0,549417509080936",
      rowsB[1][1:5] == (2, 1, 1, 1) and rowsB[1][5] and rowsB[1][5][0][0] == 4
      and abs(mp.mpf(rowsB[1][5][0][1]) - mp.mpf("0.549417509080936")) < mp.mpf("5e-16"))
check("d.4 (B) R = 1: Rang 2 (u^2 = 3/4), z = 1, r = 1, w = 1/2 (nicht ganz), beta im Fenster fuer kein k < 40",
      rowsB[0][1] == 1 and rowsB[0][2] == 1 and rowsB[0][3] == sp.Rational(1, 2) and rowsB[0][4] == 2 and not rowsB[0][5])
check("d.5 (B) R = 3 ist ebenfalls ganzzahlig (w = 1) und im Fenster (k = 4, z = 2 gibt dasselbe beta), aber Rang 2, r = 2/3",
      rowsB[2][1:5] == (2, sp.Rational(2, 3), 1, 2) and rowsB[2][5] and rowsB[2][5][0][0] == 4)
P("  Befund (rechnerisch): unter (A) liefern K_perp = 1 und 2 beide r = 1 und dasselbe beta; unter (B) tragen Ganzzahligkeit (w) und Fenster R = 2 UND R = 3 (beta identisch, z = 2),")
P("  Rang 1 nur R = 2; R = 1 faellt an w = 1/2 und am Fenster (das Fenster ist hier nur Information, kein Kriterium der Vorab-Notiz).")
P()

# ============================================================ Teil c
P("=" * 74); P("Teil c  Fundstellen: Bindet der Bestand Ring-, Meridian- und Tiefenrate (hergeleitet)?"); P("=" * 74)
P("Zeilen werden zur Laufzeit per Textsuche bestimmt (Datei:Zeile = erste Zeile mit dem Wortlaut). Einordnung ist manuell (Lesart des Skripts).")
T = "op1_topologie_pruefung_2026_12_09/"
H280 = "hilbert_shift_felder_2026_11_24/kraeuselwand_h280/Ergebnis_H280_Gekraeuselte_Spiegelwand.md"
H283 = "hilbert_shift_felder_2026_11_24/ganghoehe_skala_h283/Ergebnis_H283_Ganghoehe_als_Skala.md"
H284 = "hilbert_shift_felder_2026_11_24/k_gleich_2_h284/Ergebnis_H284_Grund_fuer_K_gleich_2.md"
H354 = "gedankenexperiment_proben_2026_11_26/drehung_ring_h354/Ergebnis_H354_Drehung_um_den_Ring.md"
# (Datei, Suchtext, Einordnung, bindet Raten (hergeleitet)?, Kommentar)
cites = [
    (H280, "Für θ = K s ist ψ(s)", "hergeleitet (nur Tiefe)", False,
     "Modell M1: Drehwinkel θ = K s mit s = Wandtiefe; u_eff² = 1 − K²/4, Rang 1 bei K = 2 - Tiefenrate; kein Ring, kein Meridian."),
    (H280, "Bei K = 2 dreht sich die Spiegelrichtung über die Wandtiefe", "hergeleitet (nur Tiefe)", False,
     "K = 2 als Rate ueber die Wandtiefe; ln 3 rad ueber Tiefe 1/2 ln 3."),
    (H280, "Nichts im Bestand legt die Drehrate fest.", "gesetzt", False, "H280 selbst: Drehrate nicht festgelegt."),
    (H280, "die Setzung aus H276 in anderer Gestalt", "gesetzt", False, "K = 2 'Verdrehung so stark wie der Spiegel' = Setzung (H276)."),
    (H280, "den Treffer die Drehrate K = 2.", "gesetzt", False, "Aufzaehlung 'Gesetzt': Drehrate K = 2."),
    (H283, "L = π ist die Setzung K = 2 als Länge geschrieben", "gesetzt", False,
     "Ganghoehe pi = 2 pi/K ist K = 2 als Laenge; Einheit der Wand (1/m), keine eigene Laenge, keine Richtungsaussage."),
    (H284, "Kein Grund im Bestand für K = 2", "gesetzt", False,
     "Titel H284: kein Grund fuer K = 2 im Bestand; K = 2m nur mit neuem Prinzip (Rand der Stabilitaet)."),
    (H354, "Ohne Grund bleiben drei Annahmen: Sphärenradius = Wandeinheit, K = 2 längs der Ringachse", "gesetzt", False,
     "H354: 'K = 2 laengs der Ringachse' ausdruecklich ohne Grund."),
    (H354, "- **Gesetzt:** Sphärenradius = Wandeinheit, K = 2 längs des Weges", "gesetzt", False, "H354: K = 2 laengs des Weges gesetzt."),
    (T + "k777_drehsinn_monodromie.py", "Schließbedingung K·L = 2πk + τ₀ mit K = 2,", "gesetzt", False,
     "K = 2 in die Ring-/Lichtlinien-Schliessung eingesetzt (L = 2 pi w/beta); kein Bezug zur Tiefenrate begruendet."),
    (T + "k784_wandeinheit_gitter.py", "dreht die Spiegelrichtung mit K = 2 je Laengeneinheit (H276/H280)",
     "nur je Längeneinheit behauptet ohne Herleitung", False,
     "'je Laengeneinheit' ohne Richtung: uebertraegt die Tiefenrate (H280) auf Laengs-/Meridianrichtung, ohne Herleitung."),
    (T + "k785_lesart_a_abgeleitet.py", "die Kraeuselung dreht die Spiegelrichtung mit K = 2 je",
     "nur je Längeneinheit behauptet ohne Herleitung", False, "Eingabe 'H276/H280 ... K = 2 je Laengeneinheit' als Bestand zitiert."),
    (T + "k785_lesart_a_abgeleitet.py", "ist die Spiegelrichtung um den Crimp-Twist K*2*pi*r UND um die", "nur je Längeneinheit behauptet ohne Herleitung", False,
     "Theta-Formel Meridian mit K statt K_perp: stillschweigende Gleichsetzung (kein Satz, keine Herleitung)."),
    (T + "k787_letztes_bit.py", "DENSSELBEN Operator-Familie", "hergeleitet (Operator-Familie, keine Ratenbindung)", False,
     "Kraeuselung Ad_d(K l) und Monodromie Ad_d(pi) sind dieselbe Operator-Familie (Ad_d(theta)); sagt nichts ueber die Gleichheit der Raten in verschiedenen Richtungen."),
    (T + "k789_k581_rueckholung.py", "Kraeuselung laeuft laengs des Rings", "hergeleitet (Operator-Kern; Ort, nicht Rate)", False,
     "(ii) 'Kraeuselung laeuft laengs des Rings' <- k787 P1 'GELIEFERT': der Operator-Kern; die Ring-RATE = Tiefenrate steht nicht darin."),
    (T + "k790_schlauch_wandregion.py", "die k785-Theta-Formel setzt K_perp = K", "gesetzt", False, "k790 benennt die Gleichsetzung ausdruecklich als Setzung."),
    (T + "k790_schlauch_wandregion.py", "(SC) Meridianrate: die Kraeusel variiert um den Schlauch mit Rate K_perp je", "gesetzt", False,
     "(SC) Meridianrate: 'isotrop, ohne Bestands-Eingang'."),
    (T + "k790_schlauch_wandregion.py", "Die k785-Isotropie K_perp = K = 2 war gesetzt und ist jetzt", "gesetzt", False,
     "k790 Fazit: Isotropie gesetzt, nur 'gemessen' (Ausgang invariant fuer K_perp in {1,2})."),
    (T + "k793_rate_k_scan.py", "H280 spricht von EINER Rate", "gesetzt", False,
     "'eine Rate vs. zwei' bleibt offene Lesart: Isotropie ist Lesart, nicht Satz."),
    (T + "README.md", "Richtungsfrage (eine Rate vs. zwei", "gesetzt", False, "README: Richtungsfrage offene Lesart (k793 P3)."),
]
n_found = 0
n_binding = 0
for rel, needle, kind, binds, com in cites:
    path = os.path.join(RESEARCH, *rel.split("/"))
    line_no, text = None, None
    try:
        with open(path, encoding="utf-8") as f:
            for idx, ln in enumerate(f, 1):
                if needle in ln:
                    line_no, text = idx, ln.strip()
                    break
    except Exception as e:
        text = "Datei nicht lesbar: %s" % e
    ok = line_no is not None
    n_found += ok
    n_binding += (ok and binds and kind.startswith("hergeleitet"))
    P("- %s:%s" % (rel, line_no if ok else "?"))
    P("    Zitat:      \"%s\"" % (text[:230] if text else "-"))
    P("    Einordnung: %s" % kind)
    P("    Kommentar:  %s" % com)
check("c.1 alle %d Fundstellen im Bestand gefunden (Textsuche)" % len(cites), n_found == len(cites), "%d/%d" % (n_found, len(cites)))
P()
P("Nicht gefunden (Suchen ohne Treffer, grep ueber notes/research): kein Satz 'Ringrate = Meridianrate = Tiefenrate' mit Herleitung;")
P("  'Tiefenrate' kommt nur in H327 (andere Bedeutung, Zeitrichtung) vor; k795 enthaelt keine Aussage zur Gleichheit der Raten (nur K, K_perp als Scan-Parameter, w = K r/2);")
P("  H283 sagt: Ganghoehe = Einheit der Wand mal pi, keine eigene Laenge; H284 sagt: kein Grund im Bestand fuer K = 2.")
P("Zaehlung Fundstellen mit Einordnung 'hergeleitet' UND Ratenbindung: %d" % n_binding)
check("c.2 keine Fundstelle leitet die Gleichheit der drei Raten her (Zaehlung 0)", n_binding == 0)
P()

# ============================================================ Bilanz
P("=" * 74); P("Bilanz"); P("=" * 74)
npass = sum(1 for _, ok in RES if ok)
P("Kontrollen: %d PASS, %d FAIL" % (npass, len(RES) - npass))
for n_, ok in RES:
    if not ok:
        P("  FAIL: " + n_)
okA = all(ok for n_, ok in RES if n_.startswith(("a.", "V0")))
okB_main = all(ok for n_, ok in RES if n_.startswith(("b.1 ", "b.2", "b.3", "b.4", "b.5", "b.6", "b.7", "b.8", "b.9")))
P()
P("Kriterien (rein nach Wortlaut der Vorab-Notiz):")
P("H552a  Rang-1 legt nur die Tiefenrate fest (K_rho = +-2), fuer beliebige K und K_perp: %s" %
  ("erfuellt" if okA else "nicht erfuellt"))
P("        (a.2/a.3/a.9: u_eff und det haengen nur an K_rho; a.6-a.8: Loesung fuer beliebige K, K_perp; b.8: Erzeugerquadrat mitgedreht nur a^2 (1 - K_rho^2/4))")
P("H552b  Teil b (Hauptmodell, Transport = Drehung): Integrabilitaet/Rang 1 liefern KEINE Gleichung zwischen K, K_perp und K_rho: %s" %
  ("nicht erfuellt" if okB_main else "nicht entscheidbar (Kontrolle FAIL)"))
P("        Variante W (zusaetzliche Annahme, Wandgleichung laengs ell, m mit lam = mu = 1): Integrabilitaet gibt K = K_perp = K_rho - das IST die Isotropie-Annahme, keine Folge (b.10, b.11).")
P("        Teil von H552b, der an Fundstellen haengt (Satz des Bestands mit Herleitung): hängt an Teil c (Zaehlung hergeleitet + Ratenbindung = %d; Einordnung durch den Autor)." % n_binding)
txt = "\n".join(OUT) + "\n"
with open(os.path.join(HERE, "k821_out.txt"), "w", encoding="utf-8") as f:
    f.write(txt)
print(txt)
