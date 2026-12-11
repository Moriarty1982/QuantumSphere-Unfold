# -*- coding: utf-8 -*-
"""k817 - Test H548: Ist die Ganzzahligkeit der Ringrate K entbehrlich?
sympy exakt + mpmath dps 30. Aufbau und Kontrollen laut Vorab_H548_Ganzzahligkeit_der_Ringrate.md.
Das Skript rechnet nur; das Urteil faellt der Autor. Ausgabe: k817_out.txt (im Ordner des Skripts)."""
import os, subprocess, math
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def P(s=""):
    OUT.append(str(s))
RES = []
def check(name, ok, detail=""):
    RES.append((name, bool(ok)))
    P(("[PASS] " if ok else "[FAIL] ") + name + ("  --  " + detail if detail else ""))

# ---- Ressourcen
try:
    mem = subprocess.run(["free", "-g"], capture_output=True, text=True).stdout
except Exception as e:
    mem = "free -g nicht verfuegbar: %s" % e
P("k817 - Test H548 (Ganzzahligkeit der Ringrate K)")
P("Ressourcen-Check (free -g), vor dem Lauf:")
P(mem.rstrip())
P()

# ---- Konstanten
PI = mp.pi
tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * PI)
d_T = mp.log(3) / 2

# ============================================================ V0
P("=" * 74); P("V0  Kontrollen"); P("=" * 74)
beta0 = 2 / (4 + c)          # K=2, r=1, w=1, k=4
beta0_gen = lambda K, r, w, k: K * r * w / (k + c)
P("tau0 = %s,  c = %s,  d_T = %s" % (mp.nstr(tau0, 25), mp.nstr(c, 25), mp.nstr(d_T, 25)))
P("beta(K=2,r=1,w=1,k=4) = %s" % mp.nstr(beta0, 20))
check("V0.a beta = 0,549417509080936 (15 Stellen)", abs(beta0 - mp.mpf("0.549417509080936")) < mp.mpf("5e-16"),
      "diff = %s" % mp.nstr(abs(beta0 - mp.mpf("0.549417509080936")), 5))
check("V0.b allgemeine Formel K r w/(k+c) = 2/(4+c) bei (2,1,1,4)", abs(beta0_gen(2, 1, 1, 4) - beta0) < mp.mpf("1e-25"))

i_m = sp.Matrix([[0, 1], [-1, 0]])
j_m = sp.diag(1, -1)
k_m = j_m * i_m
I2 = sp.eye(2)
K, s = sp.symbols("K s", real=True)
check("V0.c i^2=-1, j^2=1, k=j*i = [[0,1],[1,0]]", i_m**2 == -I2 and j_m**2 == I2 and k_m == sp.Matrix([[0, 1], [1, 0]]))
u_eff = j_m + (K / 2) * i_m
u2 = sp.simplify(u_eff**2)
check("V0.d u_eff(2)^2 = 0 exakt", sp.simplify(u2.subs(K, 2)) == sp.zeros(2))
check("V0.e Rest bei dps 30: |u_eff(2)^2| numerisch <= 1e-25",
      max(abs(float(x)) for x in u2.subs(K, 2)) <= 1e-25)
P()

# ============================================================ Teil a
P("=" * 74); P("Teil a  u_eff(K) = j + (K/2) i : Rang-Signatur, Kern, ODE"); P("=" * 74)
P("u_eff(K) = %s" % u_eff.tolist())
P("u_eff^2  = %s   (= (1 - K^2/4) * 1)" % sp.simplify(u2).tolist())
check("a.1 u_eff^2 = (1-K^2/4)*1 symbolisch", sp.simplify(u2 - (1 - K**2 / 4) * I2) == sp.zeros(2))
det_u = sp.simplify(u_eff.det())
P("det u_eff = %s" % det_u)
check("a.2 det = K^2/4 - 1", sp.simplify(det_u - (K**2 / 4 - 1)) == 0)
P("tr u_eff = %s" % sp.simplify(u_eff.trace()))
sol = sp.solve(sp.Eq(det_u, 0), K)
P("Rang < 2  <=>  det = 0  <=>  K in %s" % sol)
check("a.3 Rang 1 genau bei K = +-2 (reell)", set(sol) == {-2, 2})
for Kv in [sp.Integer(0), sp.Integer(1), sp.Rational(3, 2), sp.Integer(2), sp.Integer(-2), sp.Integer(3)]:
    M = u_eff.subs(K, Kv)
    P("  K = %s: Rang = %d, u^2 = %s * 1, Kern = %s" % (Kv, M.rank(), sp.simplify(1 - Kv**2 / 4),
                                                       [list(v) for v in M.nullspace()]))
check("a.4 Rang(K=2) = Rang(K=-2) = 1, sonst 2 (Stichproben 0,1,3/2,3)",
      u_eff.subs(K, 2).rank() == 1 and u_eff.subs(K, -2).rank() == 1 and
      all(u_eff.subs(K, v).rank() == 2 for v in [0, 1, sp.Rational(3, 2), 3]))
P("Kern K=2: %s ; Bild K=2: %s" % ([list(v) for v in u_eff.subs(K, 2).nullspace()],
                                     [list(v) for v in u_eff.subs(K, 2).columnspace()]))
N2 = u_eff.subs(K, 2)
check("a.5 K=2: Kern = Bild (nilpotent, u^2=0, Rang 1)", N2.nullspace()[0].rank() == 1 and
      sp.Matrix.hstack(N2.nullspace()[0], N2.columnspace()[0]).rank() == 1)

# Vergleich mit k776 P1
P()
P("Vergleich mit k776 P1 (Datei k776_monodromie_dualitaet.py):")
P("  k776 Z.31-33: i_g=[[0,1],[-1,0]], j_g=diag(1,-1), k_g=[[0,1],[1,0]] -> dieselben Matrizen wie hier.")
P("  k776 Z.45-49: n_p = e_m*i*e_p, n_m = e_p*i*e_m, u = A*n_p + B*n_m  (Z.49), u^2 = -A*B*1 (Z.53), Rang 2 fuer AB!=0, Rang<=1 fuer AB=0 (Z.54-58).")
A_, B_ = sp.symbols("A B", real=True)
e_p = (I2 + j_m) / 2; e_m = (I2 - j_m) / 2
n_p = e_m * i_m * e_p; n_m = e_p * i_m * e_m
u776 = A_ * n_p + B_ * n_m
P("  u_k776(A,B) = %s ; u^2 = %s" % (u776.tolist(), sp.simplify(u776**2).tolist()))
P("  k776 benutzt also die Off-Diagonalform u = [[0,B],[-A,0]] (n_p, n_m in der e_+-/e_--Basis); u_eff(K) = j + (K/2) i hat Diagonalanteil j.")
# Basiswechsel: u_eff(2) ~ Jordanblock
Pm, J = N2.jordan_form()
P("  Jordan-Form von u_eff(2): J = %s, Basiswechsel P = %s" % (J.tolist(), Pm.tolist()))
J776 = u776.subs({A_: 0, B_: 1})
P("  k776 Rang-1-Fall (A=0,B=1): %s" % J776.tolist())
# Aehnlichkeit: gleicher Typ (nilpotent, Rang 1) <=> aehnlich
check("a.6 u_eff(2) und k776-Rang-1-Fall (A=0,B=1) sind beide nilpotent vom Rang 1 -> aehnlich (Jordan-Form gleich)",
      (J[0, 0] == 0 and J[1, 1] == 0 and J.rank() == 1) and J776.rank() == 1 and sp.simplify(J776**2) == sp.zeros(2))
# explizite Konjugation
S = sp.Matrix([[1, 0], [1, 1]])
# suche S mit S^-1 u S = [[0,1],[0,0]]
x1, x2, x3, x4 = sp.symbols("x1:5")
Sg = sp.Matrix([[x1, x2], [x3, x4]])
eqs = list(Sg * J776 - N2 * Sg)
sol_s = sp.solve(eqs, [x1, x3], dict=True)
P("  Konjugation S*J776 = u_eff(2)*S loesbar (x1,x3 in x2,x4): %s" % sol_s)
Ssol = Sg.subs(sol_s[0]).subs({x2: 1, x4: 1}) if sol_s else None
if Ssol is not None:
    P("  Beispiel S = %s, det S = %s" % (Ssol.tolist(), Ssol.det()))
    check("a.7 explizite Basiswechsel-Matrix S: S^-1 u_eff(2) S = [[0,1],[0,0]]-Form (k776 A=0,B=1), det S != 0",
          Ssol.det() != 0 and sp.simplify(Ssol.inv() * N2 * Ssol - J776) == sp.zeros(2))
P("  Hinweis: die Rangsignatur (P1) ist basisunabhaengig; Aehnlichkeit ist fuer K=2 gezeigt, nicht dieselbe Matrix.")
P("  u_eff(K) fuer K != 2 hat Spur 0, det = K^2/4-1 != 0, ist also vom Typ u^2 = (1-K^2/4)*1 -> k776-Form mit -A*B = 1-K^2/4 ('AB != 0').")

# ODE
P()
P("ODE psi' = u(s) psi, u(s) = d(Ks) j d(Ks)^-1, d(th) = exp(-th i/2), psi(s) = exp(-K s i/2) exp(s u_eff):")
def dmat(th):
    return sp.cos(th / 2) * I2 - sp.sin(th / 2) * i_m      # exp(-th i/2), i^2=-1
check("a.8 dmat(th) = exp(-th*i/2) (Matrixexponential, Kontrolle bei th=3/7)",
      sp.simplify(dmat(sp.Rational(3, 7)) - sp.exp(-sp.Rational(3, 7) * i_m / 2)) == sp.zeros(2) or
      max(abs(float(x)) for x in (dmat(sp.Rational(3, 7)) - (-sp.Rational(3, 7) * i_m / 2).exp()).evalf(30)) < 1e-25)
dKs = dmat(K * s)
us = sp.simplify(dKs * j_m * dKs.inv())
w2 = sp.symbols("m", real=True)   # m = 1 - K^2/4, u_eff^2 = m*1
# allgemein: exp(s u) = cosh(s sqrt(m)) 1 + sinh(s sqrt(m))/sqrt(m) u ; verwende Funktion
Mfun = sp.Function("E")  # Platzhalter nicht noetig
m_expr = 1 - K**2 / 4
sq = sp.sqrt(m_expr)
Eexp = sp.cosh(s * sq) * I2 + sp.sinh(s * sq) / sq * u_eff
psi = dKs * Eexp
res = sp.simplify(sp.diff(psi, s) - us * psi)
P("  psi' - u psi (symbolisch, K allgemein) = %s" % res.tolist())
ok_sym = res == sp.zeros(2)
if not ok_sym:
    # numerisch an Stuetzstellen K,s (dps 30)
    vals = []
    for Kv, sv in [(sp.Rational(1, 3), sp.Rational(7, 5)), (sp.Rational(3, 2), sp.Rational(2, 3)), (3, sp.Rational(1, 2)), (sp.Rational(5, 2), 2)]:
        vals.append(max(abs(complex(x.subs({K: Kv, s: sv}).evalf(30))) for x in res))
    P("  (nicht vollstaendig auf 0 vereinfacht; numerisch an 4 Stuetzstellen max |Rest| = %s)" % max(vals))
    ok_sym = max(vals) < 1e-25
check("a.9 psi' - u(s) psi = 0 (K allgemein)", ok_sym)
# K=2 exakt (nilpotent): exp(s u) = 1 + s u
psi2 = dmat(2 * s) * (I2 + s * N2)
us2 = sp.simplify(dmat(2 * s) * j_m * dmat(2 * s).inv())
res2 = sp.simplify(sp.diff(psi2, s) - us2 * psi2)
P("  K=2: psi = d(2s)(1 + s u_eff(2)); psi' - u psi = %s" % res2.tolist())
check("a.10 K=2 exakt symbolisch: psi' - u psi = 0 mit exp(s u) = 1 + s u", res2 == sp.zeros(2))
check("a.11 psi(0) = 1", sp.simplify(psi.subs(s, 0)) == I2)
P("  Hinweis: u(s) = Ad_d(Ks) j = cos(Ks) j + sin(Ks) k (k776 P3 / k787 P1).")
dKs_inv = dmat(-K * s)   # d(th)^-1 = d(-th) (Drehung)
check("a.12a d(th) d(-th) = 1 symbolisch", sp.simplify(sp.expand_trig(dKs * dKs_inv - I2)) == sp.zeros(2))
chk_u = sp.simplify(sp.expand_trig(dKs * j_m * dKs_inv - (sp.cos(K * s) * j_m + sp.sin(K * s) * k_m)))
check("a.12 u(s) = d j d^-1 = cos(Ks) j + sin(Ks) k (symbolisch, nach expand_trig)", chk_u == sp.zeros(2))
P()

# ============================================================ Teil b
P("=" * 74); P("Teil b  Blatt-Schliessung K-allgemein"); P("=" * 74)
P("Fundstellen (wortlich):")
P("  k777_drehsinn_monodromie.py:18-23: 'P7 ... Die Schliessbedingung K*L = 2*pi*k + tau_0 mit K = 2, L = 2*pi*w/beta (w = toroidale Windung der (w,1)-Kurve) ...' (K = 2 eingesetzt, L = 2 pi w/beta, kein r).")
P("  k781_lift_halbverschiebung.py:6-8: 'k581 - Schliessbedingung K*L = tau_0 mod 2*pi (K = 2 rad je Einheit, H280 ...)'; :74-75: 'Blatt: 2*K*L = 2*tau_0 (mod 2*pi) <=> K*L = tau_0 (mod pi)' (K symbolisch, Zeile 70 K,L,tau0 = Symbole).")
P("  k782_blatt_schliessung_eindeutigkeit.py:5-8: 'seine Schliessbedingung ist 8*pi*w/beta = 2*tau_0 (mod 2*pi) <=> 4*pi*w/beta = tau_0 (mod pi). Der k777-P7-Scan lief hingegen auf der BASIS-Bedingung 4*pi*w/beta = 2*pi*k + tau_0 (mod 2*pi).' Die 4 pi = K*2*pi mit K = 2 und L = 2*pi*w/beta.")
P("      k782:12-13 (P1): 'das Blatt-Gitter ist beta = 4w/(n + tau_0/pi)'; Code k782:55 'beta = sp.N(4 * w / (n + tau0 / sp.pi), 30)' - die 4 ist hartkodiert, K kommt als Variable nicht vor.")
P("  k793_rate_k_scan.py:20-26: 'Schicht-Anker (h354 (i-a)): r = beta*R mit R = L/2*pi -> R = 1/beta, L = 2*pi/beta; Ring-Schliessung (k581): K*L = 2*pi*k + tau_0 -> beta = K/(k+c)' (r = 1, w nicht vorhanden); :26 'Die Blatt-Zeile (k784 P7) ist K-verallgemeinert EXAKT n = 2k'; Code :120-124 n_expr = (K*L - tau0)/pi mit L = 2 pi/beta -> n = 2k.")
P("  k795_exoten_audit.py:158-159: 'beta_ring = K_s*r_s/(k_s+c_s)  # k581 + h354 (k793 P1, r general)'; 'beta_blatt = 4*w_s/(2*k_s + 2*c_s)  # k782 mit tau0/pi = 2c (n = 2k)'; :160-163 'w_expr = solve(Eq(beta_ring, beta_blatt), w_s)... w = K*r/2'.")
P("  -> Die Ringformel in k795 traegt K und r (L = 2 pi r/beta), die Blattformel traegt w (L = 2 pi w/beta) und K = 2 hartkodiert (4 = 2K), ohne r.")
P()
K_, r_, w_, k_, c_, n_, bt = sp.symbols("K r w k c n beta", positive=True)
tau_s = 2 * sp.pi * c_
# Variante 1: K-allgemein, L = 2 pi r w / beta
L_gen = 2 * sp.pi * r_ * w_ / bt
beta_basis = sp.solve(sp.Eq(K_ * L_gen, 2 * sp.pi * k_ + tau_s), bt)[0]
beta_blatt1 = sp.solve(sp.Eq(K_ * L_gen, n_ * sp.pi + tau_s), bt)[0]
P("Variante 1 (K frei, L = 2 pi r w / beta):")
P("  Basis: K*L = 2 pi k + tau0     ->  beta = %s" % beta_basis)
P("  Blatt: K*L = n pi + tau0 (mod pi, n in Z; aequivalent K*L = tau0 mod pi)  ->  beta = %s" % beta_blatt1)
diff1 = sp.simplify(beta_basis - beta_blatt1.subs(n_, 2 * k_))
P("  Gleichsetzen bei n = 2k: Differenz = %s" % diff1)
check("b.1 Variante 1: Blatt(n=2k) == Basis identisch, KEINE Bedingung an K, r, w", diff1 == 0)
cond1 = sp.simplify(sp.Eq(beta_basis, beta_blatt1.subs(n_, 2 * k_)))
P("  Eq(beta_basis, beta_blatt) vereinfacht zu: %s" % cond1)
P("  Blatt-Zeile: n = (K*L - tau0)/pi = %s" % sp.simplify((K_ * L_gen - tau_s) / sp.pi).subs(bt, beta_basis).simplify())
check("b.2 Variante 1: n = 2k aus der Basis-Schliessung (K,r,w allgemein)",
      sp.simplify(((K_ * L_gen - tau_s) / sp.pi).subs(bt, beta_basis) - 2 * k_) == 0)
# Variante 2: k795 wie codiert
P()
P("Variante 2 (k795 wie codiert): Ring beta = K r/(k+c)   [L = 2 pi r / beta, kein w]")
P("                                 Blatt beta = 4 w/(2k + 2c) [L = 2 pi w / beta, K = 2 fest, kein r]")
ring2 = K_ * r_ / (k_ + c_)
blatt2 = 4 * w_ / (2 * k_ + 2 * c_)
w2sol = sp.solve(sp.Eq(ring2, blatt2), w_)[0]
P("  Gleichsetzen -> w = %s" % w2sol)
check("b.3 Variante 2 reproduziert k795: w = K*r/2", sp.simplify(w2sol - K_ * r_ / 2) == 0)
# Variante 3: Blatt K-allgemein im gleichen L wie die Ring (r) -> Rolle der 4
blatt3 = sp.solve(sp.Eq(K_ * 2 * sp.pi * r_ / bt, 2 * k_ * sp.pi + tau_s), bt)[0]
P("Variante 3 (beide Formeln mit L = 2 pi r/beta, w=1, K frei): Ring = %s, Blatt n=2k: %s" %
  (ring2, sp.solve(sp.Eq(K_ * 2 * sp.pi * r_ / bt, 2 * k_ * sp.pi + tau_s), bt)[0]))
P("  Differenz = %s -> keine Bedingung" % sp.simplify(ring2 - blatt3))
check("b.4 Variante 3: identisch, keine Bedingung", sp.simplify(ring2 - blatt3) == 0)
# Variante 4: Blatt mit K=2 fest, aber L = 2 pi r w/beta, Ring K frei
blatt4 = sp.solve(sp.Eq(2 * 2 * sp.pi * r_ * w_ / bt, 2 * k_ * sp.pi + tau_s), bt)[0]
ring4 = K_ * r_ * w_ / (k_ + c_)
cond4 = sp.solve(sp.Eq(ring4, blatt4), K_)
P("Variante 4 (gemischt: Ring K frei, Blatt mit eingesetztem K=2, beide mit L = 2 pi r w/beta): Gleichsetzen -> K = %s" % cond4)
check("b.5 Variante 4: Gemischtes Gleichsetzen liefert K = 2 (nicht K*r = 2w)", cond4 == [2])
P("  Zusatz: Blatt mit eingesetztem K=2 UND L = 2 pi w/beta gegen Ring K r/(k+c) (= k795): w = K r/2 (Var. 2).")
P("  Wo K*r = 2w entsteht: genau dann, wenn die Blattformel K=2 und w (ohne r) enthaelt, die Ringformel K frei und r (ohne w).")
P("  Konsistenz: Variante 1 mit K=2: beta = 2 r w/(k+c); k795-Variante 2 mit r=1 gibt K = 2w -> w=1 <-> K=2: dieselbe Einsetzung.")
P()

# ============================================================ Teil c
P("=" * 74); P("Teil c  Meridianrate K_perp"); P("=" * 74)
P("Wortlaut-Fundstellen (Datei:Zeile):")
cites = [
 ("k790_schlauch_wandregion.py:13", "die k785-Theta-Formel setzt K_perp = K (die Kraeusel variiert um den Schlauch mit derselben Rate wie laengs der Wand)"),
 ("k790_schlauch_wandregion.py:22-23", "(SC) Meridianrate: die Kraeusel variiert um den Schlauch mit Rate K_perp je Wandeinheit (k785 setzte K_perp = K = 2 - isotrop, ohne Bestands-Eingang)."),
 ("k790_schlauch_wandregion.py:28-31", "Die Meridian-Schliessbedingung Theta = pi (mod 2*pi) selbst ist KEIN Teil der Annahme (erzwungene Ueberlagerungsstruktur ...). Exakt geprueft: Theta = K_perp*2*pi*r + pi = pi (mod 2*pi) <=> K_perp*r in Z"),
 ("k790_schlauch_wandregion.py:61-62", "(a) K_perp = 0: Bedingung leer -> r frei >= d -> beta fit-bar, keine Auswahlregel (die Quantisierung haengt an K_perp != 0)."),
 ("k790_schlauch_wandregion.py:139", "k785 Theta-Formel  Theta = K*2*pi*r + pi <- (SC) Meridianrate (K_perp = K gesetzt)"),
 ("k790_schlauch_wandregion.py:405-406", "Die k785-Isotropie K_perp = K = 2 war gesetzt und ist jetzt gemessen: ihr Wert beruehrt den Ausgang unter ganzzahligen Raten nicht."),
 ("k785_lesart_a_abgeleitet.py:50-55", "Gesamt-Winkel Theta(r) = K*2*pi*r + pi ... Mit K = 2: 2*pi*r = z*pi, z ganz -> r in 1/2*Z. (hier steht K, nicht K_perp; die Gleichsetzung der Meridian- mit der Laengsrate ist dort stillschweigend)"),
 ("k785_lesart_a_abgeleitet.py:17-18", "H276/H280: die Kraeuselung dreht die Spiegelrichtung mit K = 2 je Laengeneinheit; Ganghoehe p = 2*pi/K = pi (H283 Teil A)."),
 ("k787_letztes_bit.py:36-45 (P1)", "Kraeuselung (Ad_d(K*l)) und Monodromie (Ad_d(pi)) sind DENSSELBEN Operator-Familie - der Identifikations-Kern von 'Spiegelrichtung = Faserphase' ist damit Wandalgebra-Eigenschaft ... keine selbststaendige Annahme. (Keine Aussage ueber K_perp; Rang 1 wird nicht verlangt.)"),
 ("k794_meridian_windung.py:248-250", "H542: Die Meridian-Windung (Crimp-Windungszahl, z = K_perp in {1,2}). (Rate K = 2 fest nach k793, Gittertiefe r = 1 nach k785/k790 -> z = K_perp)."),
 ("k794_meridian_windung.py:14-16", "enthalten K_perp nur als K_perp*2*pi*r mit K_perp*r in Z; ... am Output r=1: 2*pi*z == 0 (mod 2*pi)"),
 ("README.md:454", "k785s Theta-Formel setzt K_perp = K (die Kraeusel variiert um den Schlauch mit derselben Rate wie laengs der Wand)."),
 ("README.md:470-474", "Die k785-Isotropie K_perp = K = 2 war gesetzt - k790 misst sie: ihr Wert beruehrt den Ausgang unter ganzzahligen Raten nicht. Praeziseste Form des Rests: 'das Wandmuster variiert um den Meridian ueberhaupt' (K_perp != 0) mit bestandsartiger Rate in {1, 2}."),
 ("README.md:574", "z-Minimalitaet bei r = 1: 1 - 1/K_perp < d <=> K_perp <= 2.219 -> {1, 2} ... die Richtungsfrage (eine Rate vs. zwei - H280 spricht von einer) bleibt offene Lesart."),
]
for ref, txt in cites:
    P("  %s :: \"%s\"" % (ref, txt))
P("  (README.md-Zeilen aus 'sed -n' des Bestandes; Zeile 454/470 beziehen sich auf die k790-Runde.)")
P()
P("Rechnung mit d_T = 1/2 ln 3 = %s :" % mp.nstr(d_T, 20))
for Kp in [1, 2]:
    z = int(mp.ceil(d_T * Kp))
    r = sp.Rational(z, Kp)
    ufn = sp.simplify(1 - sp.Rational(Kp, 1)**2 / 4)
    rk = u_eff.subs(K, Kp).rank()
    beta_k = beta0_gen(2, float(r) if False else mp.mpf(z) / Kp, 1, 4)
    P("  K_perp = %d: d_T*K_perp = %s, z = ceil = %d, r = z/K_perp = %s ; u_eff(K_perp)^2 = %s * 1, Rang u_eff = %d ; beta(K=2, r, w=1, k=4) = %s"
      % (Kp, mp.nstr(d_T * Kp, 15), z, r, ufn, rk, mp.nstr(beta_k, 18)))
check("c.1 K_perp=2: z = 2, r = 1", int(mp.ceil(d_T * 2)) == 2 and sp.Rational(2, 2) == 1)
check("c.2 K_perp=1: z = 1, r = 1", int(mp.ceil(d_T * 1)) == 1 and sp.Rational(1, 1) == 1)
check("c.3 u_eff(2)^2 = 0, u_eff(1)^2 = 3/4 * 1", sp.simplify(u2.subs(K, 2)) == sp.zeros(2) and sp.simplify(u2.subs(K, 1) - sp.Rational(3, 4) * I2) == sp.zeros(2))
check("c.4 beta fuer K_perp=1 und 2 identisch (beide r=1, Formel K r w/(k+c) mit K=2)",
      abs(beta0_gen(2, mp.mpf(1) / 1, 1, 4) - beta0_gen(2, mp.mpf(2) / 2, 1, 4)) < mp.mpf("1e-28"))
P("  K_perp = 2 gibt Rang 1 (u^2=0); K_perp = 1 gibt Rang 2 (u^2 = 3/4 * 1, hyperbolisch/'AB != 0' in k776-Sprache).")
P("  Beide Raten fuehren (k790/k793/k795-Filter) auf r = 1, beta = 0,5494...; die Meridianschliessung K_perp*r in Z fragt nicht nach Rang.")
P("  Fundstellen-Befund: in k785 (Theta-Formel), k787 P1, k790 (SC), k794 steht KEINE Stelle, die Rang 1 fuer die Meridianrate verlangt;")
P("  k790 nennt die Isotropie K_perp = K = 2 'gesetzt' (Z.23, 139, 405); k790 P4a: K_perp != 0 ('minimale Varianz') ist die verbleibende Bedingung.")
P("  (Ob 'Rang 1 nur laengs einer Richtung' irgendwo im Bestand steht, wurde in den gelesenen Dateien nicht gefunden; die Rang-Aussage k776 P1 betrifft die Wand-Abbildung u = A n+ + B n-, nicht die Meridiankraeusel.)")
P()

# ============================================================ Teil d
P("=" * 74); P("Teil d  Verbleibende Groessen in beta = K*r*w/(k + c)"); P("=" * 74)
rows = [
 ("k", "Zahl der vollen 2pi-Drehungen der Spiegelrichtung (Crimp, Rate K) laengs der geschlossenen Lichtlinie (K*L = 2 pi k + tau0); Blatt: n = 2k (K-allgemein, k793 P1 Z.120-124)", "k581/k777 P7 (Schliessung); k784 P7; k793 P1; fest gemacht durch Fenster+Minimalitaet (k790 P4b: k<=4; k793/k795: k=4)"),
 ("w", "toroidale Windung der (w,1)-Kurve, L = 2 pi w/beta; Blatt-Ganzzahligkeit w in Z (k782); k780/k781: lk=1 nur fuer w=1 (Hopf)", "k777 Kopf Z.18-23; k782 Z.6; k795 P1 (w = K r/2 aus Gleichsetzung)"),
 ("z", "Zahl der Perioden (Crimp-Windungen) laengs des Meridians, K_perp*r = z in Z aus Theta = K_perp 2 pi r + pi = pi (mod 2 pi); z = ceil(d_T*K_perp)", "k785 Q3; k790 P1; k795 P2 (ceil-Familie)"),
 ("K", "Ringrate: Kraeuselung der Spiegelrichtung je Laengeneinheit laengs der Linie, 'K = 2 rad je Einheit' (H280); K=2 <=> u_eff^2 = 0 (Rang 1); in der Schliessung als ganze Zahl scannbar (Lesart K in Z, k793)", "H280/k497; k777 Kopf (ii); k793 P2; k795 P1"),
 ("K_perp", "Kraeuselrate um den Meridian (Schlauchquerschnitt); k785: K_perp = K = 2 gesetzt (isotrop); k790: freigegeben, ganzzahlig {1,2} ausgangsinvariant", "k785 Q3 (Theta-Formel); k790 (SC) Z.22-23, 139, 405; k794 Z.249-250"),
 ("r", "Schlauchradius / Gittertiefe in Wandeinheiten 1/m, r = z/K_perp, r >= d_T = 1/2 ln 3 (H288), Schicht-Anker r = beta*R, L = 2 pi r/beta (h354 (i-a))", "k784 Tiefe-Schranke; k785 Gitter; k790 (SA)+(SB); k793 Z.20-26; k795 P2"),
]
P("%-7s | %-120s | %s" % ("Groesse", "Bedeutung (laut Skripten)", "Herkunft"))
for a, b, cc in rows:
    P("%-7s | %s | %s" % (a, b, cc))
P()
P("Weitere Eingaben: c = tau0/(2 pi) (tau0 = -2 arctan(3/sqrt 2), k581/k777, irrational k793 P0.c); Fenster [0,54907; 0,54978] (m_W, k358); d_T = 1/2 ln 3 (H288).")
P("Zahlenwerte am Ausgang: K=2, K_perp in {1,2}, z = K_perp, r = 1, w = 1, k = 4 -> beta = %s ; K*r = 2 = 2w." % mp.nstr(beta0, 18))
P()

# ---- Bilanz
P("=" * 74)
npass = sum(1 for _, ok in RES if ok)
P("Kontrollen: %d PASS, %d FAIL" % (npass, len(RES) - npass))
for n_, ok in RES:
    if not ok:
        P("  FAIL: " + n_)
txt = "\n".join(OUT) + "\n"
with open(os.path.join(HERE, "k817_out.txt"), "w", encoding="utf-8") as f:
    f.write(txt)
print(txt)
