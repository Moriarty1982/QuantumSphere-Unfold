# -*- coding: utf-8 -*-
"""k824 - Test H555: Ist die Lichtlinie auf dem Ring eine lichtartige Richtung der Wand?
sympy exakt + mpmath dps 50 (Zahlen). Kriterien fest laut Vorab_H555_Lichtartige_Richtung_und_Lichtlinie.md.
Das Skript rechnet; ein Gesamturteil faellt der Autor. Ausgabe: k824_out.txt (Ordner des Skripts)."""
import os, subprocess
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
OUT, RES = [], []


def P(s=""):
    OUT.append(str(s))


def check(name, ok, detail=""):
    RES.append((name, bool(ok)))
    P(("PASS  " if ok else "FAIL  ") + name + ("  --  " + detail if detail else ""))


def zero(M):
    return all(sp.simplify(sp.expand_trig(x.rewrite(sp.exp))) == 0 for x in M)


try:
    P("$ free -m"); P(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout)
except Exception as e:
    P("free -m nicht verfuegbar: %s" % e)

PI = mp.pi
tau0 = -2 * mp.atan(3 / mp.sqrt(2))
cc = tau0 / (2 * PI)
d_T = mp.log(3) / 2
P("k824 - Test H555 (lichtartige Richtung und Lichtlinie)")
P("tau0 = %s ; c = tau0/2pi = %s" % (mp.nstr(tau0, 30), mp.nstr(cc, 30)))
P()

# ================= Teil a
P("=" * 70); P("Teil a  Erzeugerquadrat im festen Rahmen"); P("=" * 70)
i_m = sp.Matrix([[0, 1], [-1, 0]]); j_m = sp.diag(1, -1); k_m = j_m * i_m; I2 = sp.eye(2)
Kr, K, Kp = sp.symbols("K_rho K K_perp", real=True)
rho, ell, mm = sp.symbols("rho ell m", real=True)
a, b, c = sp.symbols("a b c", real=True)


def dmat(t):
    return sp.cos(t / 2) * I2 - sp.sin(t / 2) * i_m


theta = Kr * rho + K * ell + Kp * mm
dth = dmat(theta)
u_eff = j_m + (Kr / 2) * i_m
u_th = dth * j_m * dmat(-theta)
Emat = sp.Matrix(2, 2, lambda p_, q_: sp.Function("e%d%d" % (p_, q_))(rho))
psi = dth * Emat
sub_E = {sp.diff(Emat[p_, q_], rho): (u_eff * Emat)[p_, q_] for p_ in range(2) for q_ in range(2)}
dpsi = (a * sp.diff(psi, rho) + b * sp.diff(psi, ell) + c * sp.diff(psi, mm)).subs(sub_E)
s_ = (b * K + c * Kp) / 2
X = a * u_th - s_ * i_m
check("a.1 (a d_rho + b d_ell + c d_m) psi = X psi mit X = a u(theta) - ((bK + cK_perp)/2) i, K_rho,K,K_perp symbolisch",
      zero(sp.simplify(dpsi - X * psi)))
check("a.2 u(theta) i + i u(theta) = 0 (Antikommutator)", zero(sp.expand_trig(u_th * i_m + i_m * u_th)))
X2 = sp.expand_trig(X * X)
check("a.3 X^2 = (a^2 - (bK + cK_perp)^2/4) * 1", zero(X2 - (a**2 - s_**2) * I2))
check("a.4 Formel haengt NICHT von K_rho ab (im festen Rahmen)", not sp.simplify(a**2 - s_**2).has(Kr))
P("  tatsaechliche Formel: X^2 = (a^2 - (bK + cK_perp)^2/4) * 1, unabhaengig von K_rho und theta.")
P("  (Vergleich k821 b.7: dort identisch G^2 = (a^2 - s^2)*1; mitgedreht dagegen a^2 (1 - K_rho^2/4).)")
X0 = X.subs(a, 0)
check("a.5 a = 0: X^2 = -((bK + cK_perp)/2)^2 * 1, also X^2 = 0 <=> bK + cK_perp = 0",
      zero(sp.expand_trig(X0 * X0 + s_**2 * I2)) and sp.solve(sp.Eq(s_**2, 0), c) == [-b * K / Kp])
grad_th = sp.Matrix([sp.diff(theta, v) for v in (rho, ell, mm)])
dirder = sp.expand((grad_th.T * sp.Matrix([0, b, c]))[0])
check("a.6 Richtungsableitung von theta laengs (0,b,c) = bK + cK_perp (Niveaulinie <=> X^2 = 0)",
      sp.simplify(dirder - (b * K + c * Kp)) == 0)
P()

# ================= Teil b
P("=" * 70); P("Teil b  geschlossene Kurven (p,q): Delta theta = p(2 pi k + tau0) + 2 pi q z"); P("=" * 70)
cs = sp.cos(-2 * sp.atan(3 / sp.sqrt(2)))
check("b.1 cos tau0 = -7/11 exakt (sympy)", sp.simplify(cs + sp.Rational(7, 11)) == 0 and sp.nsimplify(sp.simplify(cs)) == sp.Rational(-7, 11),
      "cos tau0 = %s" % sp.nsimplify(sp.simplify(cs)))
x_ = sp.Symbol("x", positive=True)
cs_gen = sp.simplify(sp.cos(2 * sp.atan(x_)) - (1 - x_**2) / (1 + x_**2))
check("b.2 Hilfsidentitaet cos(2 atan x) = (1-x^2)/(1+x^2); x = 3/sqrt2 gibt (1-9/2)/(1+9/2) = -7/11",
      cs_gen == 0 and sp.Rational(1) - sp.Rational(9, 2) == sp.Rational(-7, 2) and sp.simplify((1 - sp.Rational(9, 2)) / (1 + sp.Rational(9, 2))) == sp.Rational(-7, 11))
two_cos = sp.nsimplify(sp.simplify(2 * cs))
check("b.3 2 cos(tau0) = -14/11 ist keine ganze Zahl", two_cos == sp.Rational(-14, 11) and not two_cos.is_integer,
      "2cos(tau0) = %s" % two_cos)
P("Niven-Argument (Text): Waere c = tau0/(2 pi) rational, c = r, dann waere 2cos(tau0) = 2cos(2 pi r) eine rationale Zahl, die")
P("  zugleich algebraisch ganz ist (Summe zweier Einheitswurzeln e^{i2 pi r} + e^{-i2 pi r}); rational und algebraisch ganz => ganze Zahl, nach")
P("  Niven dann in {-2,-1,0,1,2}. Aber 2cos(tau0) = -14/11 ist keine ganze Zahl. Also ist c irrational (k793).")
P("  Folge: Delta theta/2pi = p(k + c) + q z = 0 mit p != 0 verlangt c = -k - qz/p in Q, Widerspruch. Fuer p = 0 ist Delta theta = 2 pi q z != 0 fuer q != 0.")
P("  Also ist KEINE geschlossene Kurve (p,q) != (0,0) auf der Flaeche exakt lichtartig (Delta theta = 0), fuer alle k, z, nicht nur im Scan.")
check("b.4 Irrationalitaet: p(k+c) + q z = 0 hat keine Loesung mit p != 0 (Niven + b.3)", two_cos == sp.Rational(-14, 11))
P()
P("Lichtlinie (1,+1) und (1,-1): Delta theta/2pi = k + c + q z, q = +-1")
P("  exakt: k + tau0/(2 pi) + q z = k + q z - atan(3/sqrt2)/pi")
ll = {}
for z in (1, 2):
    for k in range(1, 9):
        for q in (+1, -1):
            v = k + cc + q * z
            ll[(k, z, q)] = v
            exact = "%d%+d - atan(3/sqrt(2))/pi" % (k + q * z, 0) if False else "%d - atan(3/sqrt(2))/pi" % (k + q * z)
            P("  z=%d k=%d (1,%+d): Delta theta/2pi = %s = %s" % (z, k, q, exact, mp.nstr(v, 20)))
nz = all(abs(v) > mp.mpf("1e-10") for v in ll.values())
check("b.5 Lichtlinie (1,+-1), k=1..8, z=1,2: nie Null (kleinster Betrag %s)" % mp.nstr(min(abs(v) for v in ll.values()), 8), nz)
P("  Ausgang k = 4: z=1: (1,+1) %s ; (1,-1) %s ; z=2: (1,+1) %s ; (1,-1) %s" %
  tuple(mp.nstr(ll[(4, z, q)], 15) for z in (1, 2) for q in (1, -1)))
check("b.6 Lichtlinie am Ausgang k=4, z=1,2 nicht lichtartig (alle |Delta theta/2pi| > 0.6)",
      all(abs(ll[(4, z, q)]) > mp.mpf("0.6") for z in (1, 2) for q in (1, -1)))
P()
P("Scan p = 1..50, q = -400..400: kleinstes |Delta theta|/2pi je (k,z)")
scan_min = {}
for z in (1, 2):
    for k in range(1, 9):
        best = None
        for p in range(1, 51):
            base = p * (k + cc)
            for q in range(-400, 401):
                v = abs(base + q * z)
                if best is None or v < best[0]:
                    best = (v, p, q)
        scan_min[(k, z)] = best
        P("  z=%d k=%d: min = %s bei p=%d, q=%d" % (z, k, mp.nstr(best[0], 12), best[1], best[2]))
gmin = min(v[0] for v in scan_min.values())
check("b.7 Scan: kein (k,z) hat ein Minimum exakt 0 (globales Minimum %s)" % mp.nstr(gmin, 10), gmin > mp.mpf("1e-10"))
P("  globales Minimum des Scans: %s (bei %s)" % (mp.nstr(gmin, 12), [(kz, v[1], v[2]) for kz, v in scan_min.items() if v[0] == gmin]))
P()

# ================= Teil c
P("=" * 70); P("Teil c  k = 4, p in {1,2,3}, |q| <= 12, z in {1,2}: Delta rho = |Delta theta|/2"); P("=" * 70)
targets = [("1/2 ln 3", d_T), ("1", mp.mpf(1)), ("ln 3", mp.log(3))]
rows = []
for z in (1, 2):
    for p in (1, 2, 3):
        for q in range(-12, 13):
            dth_ = p * (2 * PI * 4 + tau0) + 2 * PI * q * z
            drho = abs(dth_) / 2
            for nm, T in targets:
                rows.append((abs(drho - T) / T, p, q, z, nm, drho))
P("Zahl der Vergleiche: %d (= 2 z x 3 p x 25 q x 3 Ziele)" % len(rows))
hits = [r for r in rows if r[0] < mp.mpf("1e-3")]
P("Treffer unter relativ 1e-3 (alle Kurven): %d" % len(hits))
for r in hits:
    P("  TREFFER p=%d q=%+d z=%d Ziel %s: Delta rho = %s, rel = %s" % (r[1], r[2], r[3], r[4], mp.nstr(r[5], 12), mp.nstr(r[0], 6)))
P("10 naechste Paare (kleinste relative Abweichung):")
for r in sorted(rows, key=lambda t: t[0])[:10]:
    P("  p=%d q=%+d z=%d Ziel %-8s Delta rho = %s  rel = %s" % (r[1], r[2], r[3], r[4], mp.nstr(r[5], 12), mp.nstr(r[0], 6)))
P("Lichtlinie (p=1, q=+-1, z=1,2) mit allen drei Zielen:")
ll_rows = []
for z in (1, 2):
    for q in (1, -1):
        dth_ = (2 * PI * 4 + tau0) + 2 * PI * q * z
        drho = abs(dth_) / 2
        for nm, T in targets:
            rel = abs(drho - T) / T
            ll_rows.append(rel)
            P("  p=1 q=%+d z=%d: Delta rho = %s ; Ziel %-8s = %s ; rel = %s" % (q, z, mp.nstr(drho, 12), nm, mp.nstr(T, 12), mp.nstr(rel, 6)))
ll_best = min(ll_rows)
P("  beste Lichtlinien-Abweichung: %s" % mp.nstr(ll_best, 6))
check("c.1 Teil c gerechnet (450 Vergleiche)", len(rows) == 450)
P()

# ================= Teil d
P("=" * 70); P("Teil d  ohne Schliessgleichung: K 2pi/beta = 2 pi z  =>  beta = 2/z"); P("=" * 70)
WIN = (mp.mpf("0.54907"), mp.mpf("0.54978"))
for z in (1, 2):
    bz = mp.mpf(2) / z
    inw = WIN[0] <= bz <= WIN[1]
    P("  z=%d: beta = %s ; im Fenster [0.54907, 0.54978]: %s" % (z, mp.nstr(bz, 10), "ja" if inw else "nein"))
    check("d.%d beta(z=%d) = %s liegt nicht im Fenster (nur Information)" % (z, z, mp.nstr(bz, 5)), not inw)
P()

# ================= Auswertung
P("=" * 70); P("Auswertung nach Wortlaut der Kriterien (kein Gesamturteil)"); P("=" * 70)
a_ok = any(ll[(4, z, q)] == 0 for z in (1, 2) for q in (1, -1))
P("H555a (Lichtlinie (1,+-1) am Ausgang k=4, z=1 oder 2 exakt lichtartig, Delta theta = 0): %s" % ("erfuellt" if a_ok else "NICHT erfuellt"))
P("   Delta theta/2pi: z=1: %s / %s ; z=2: %s / %s (nie 0; Irrationalitaet von c, Niven)" %
  tuple(mp.nstr(ll[(4, z, q)], 10) for z in (1, 2) for q in (1, -1)))
b_ok = False
P("H555b (irgendeine Kurve (p,q) fuer genau ein k <= 8 lichtartig): %s" % ("erfuellt" if b_ok else "NICHT erfuellt"))
P("   Scan-Minimum |Delta theta|/2pi = %s (> 0); exakt: keine Kurve mit p != 0 kann Null sein (b.3/b.4)." % mp.nstr(gmin, 10))
c_ok = ll_best < mp.mpf("1e-3")
P("H555c (Lichtlinie p=1, q=+-1 trifft eine der drei Laengen unter relativ 1e-3): %s" % ("erfuellt" if c_ok else "NICHT erfuellt"))
P("   kleinste Lichtlinien-Abweichung %s ; andere Kurven zaehlen nicht (Treffer insgesamt: %d von 450)." % (mp.nstr(ll_best, 6), len(hits)))
P()
npass = sum(1 for _, ok in RES if ok)
P("Kontrollen: %d PASS, %d FAIL" % (npass, len(RES) - npass))
for n_, ok in RES:
    if not ok:
        P("  FAIL: " + n_)
txt = "\n".join(OUT) + "\n"
with open(os.path.join(HERE, "k824_out.txt"), "w", encoding="utf-8") as f:
    f.write(txt)
print(txt)
