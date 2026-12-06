"""k724 (Test H493): Ist die lineare Flaeche a=j dieselbe Groesse wie die einseitige Rate k aus H486?
Vorab: Vorab_H493.md. Aufruf aus diesem Ordner: python3 k724_flaeche_rate_h493.py > k724_out.txt
Nur Zahlen/Reste, kein Urteil. Python: mpmath 40 Stellen, sympy exakt."""
import mpmath as mp, sympy as sp
mp.mp.dps = 40
LO, HI = mp.mpf('0.549074'), mp.mpf('0.549784')
def im_fenster(v): return bool(LO <= v <= HI)
def bis(f, a, b, n=200):
    """Bisektion auf [a,b] (Vorzeichenwechsel noetig)."""
    fa = f(a); fb = f(b)
    assert fa*fb < 0, (fa, fb)
    for _ in range(n):
        m = (a+b)/2; fm = f(m)
        if fa*fm <= 0: b, fb = m, fm
        else: a, fa = m, fm
    return (a+b)/2

print("="*90); print("H493 (k724)"); print("Fenster [0.549074, 0.549784]"); print("="*90)

# ---------------- K0
print("\nK0 Kontrolle")
x = sp.symbols('x', positive=True)
k = sp.symbols('k', integer=True, positive=True)
S = sp.summation(2*x**k, (k, 1, sp.oo), )  # geometrisch, |x|<1
print("  beide Exponenten k: Summe 2 x/(1-x) = 1 ->", sp.solve(sp.Eq(2*x/(1-x), 1), x), "; sympy-Summe:", sp.simplify(S))
x0 = sp.Rational(1, 3); eta0 = -sp.log(x0)/2
print("  eta = -1/2 ln x =", eta0, "=", sp.N(eta0, 40), "; tanh eta =", sp.simplify(sp.tanh(eta0)), "=", sp.N(sp.tanh(eta0), 40))
# Registerregel
def f_reg(g):
    # sum_{k>=1} 2*2^(1-g c_k)?? Vorab: Sum 2^(1-g c_k) = Sum 2*x^{c_k}, x=2^-g
    return mp.nsum(lambda kk: mp.mpf(2)**(1 - g*mp.sqrt(kk*(kk+2)/mp.mpf(3))), [1, mp.inf]) - 1
def f_reg_direkt(g):
    return mp.fsum(mp.mpf(2)**(1 - g*mp.sqrt(kk*(kk+2)/mp.mpf(3))) for kk in range(1, 3000)) - 1
gL = bis(f_reg_direkt, mp.mpf('1.2'), mp.mpf('3'))
gL_ns = bis(f_reg, mp.mpf('1.2'), mp.mpf('3'))
bR = mp.sqrt((gL-1)/(gL+1))
print("  Registerregel sum_{k>=1} 2^(1-gamma c_k) = 1, c_k = sqrt(k(k+2)/3):")
print("    gamma_L (Direktsumme, 2999 Terme) =", mp.nstr(gL, 30), "; (nsum) =", mp.nstr(gL_ns, 30))
print("    beta = sqrt((gamma_L-1)/(gamma_L+1)) =", mp.nstr(bR, 30), "; im Fenster:", im_fenster(bR))
# Exponenten k+1
xs = sp.solve(sp.Eq(2*x**2/(1-x), 1), x)
print("  Exponenten k+1: 2 x^2/(1-x) = 1, x = 2^(-gamma/2): Loesungen", xs)
xg = [s for s in xs if s > 0][0]
g1 = -2*sp.log(xg, 2)
print("    gamma_L =", sp.simplify(g1), " beta = sqrt((g-1)/(g+1)) =", sp.simplify(sp.sqrt((g1-1)/(g1+1))), "=", sp.N(sp.sqrt((g1-1)/(g1+1)), 30))

# ---------------- K1
print("\nK1 Exponenten einseitig, k=1..8 (exakt)")
print("  k | a_in(w=0) a_out(w=0) | a_in(w=2) a_out(w=2) | a_in(0)=k? a_out(2)=k? | a=j=k/2 | Flaeche sqrt(a_in a_out)/2 (w=0), (w=2) | sqrt(j(j+1)) | glatt (a_in+a_out)/4")
alle = True
for kk in range(1, 9):
    w0 = (kk+0, kk+2); w2 = (kk+2, kk+0)
    j = sp.Rational(kk, 2)
    F0 = sp.sqrt(w0[0]*w0[1])/2; F2 = sp.sqrt(w2[0]*w2[1])/2
    ok = (w0[0] == kk) and (w2[1] == kk) and sp.simplify(F0 - F2) == 0 and sp.simplify(F0 - sp.sqrt(j*(j+1))) == 0 and j == sp.Rational(kk, 2)
    alle &= ok
    print(f"  {kk} | {w0[0]} {w0[1]} | {w2[0]} {w2[1]} | {w0[0]==kk} {w2[1]==kk} | j={j} | {F0} , {F2} | {sp.sqrt(j*(j+1))} | {sp.Rational(w0[0]+w0[1],4)}  (symb. gleich: {ok})")
print("  K1 exakt fuer alle k=1..8:", alle)
print("  Hinweis: a = j = k/2 ist die Haelfte der einseitigen Rate; einseitig gelesen ist die Flaeche k (bzw. j) und nicht sqrt(j(j+1)).")

# ---------------- K2
print("\nK2 ein Gewicht, zwei Seiten: Summe_{k>=1} (x^(k+w)+x^(k+2-w)) = (x^(1+w)+x^(3-w))/(1-x) = 1, x = exp(-2 eta)")
def G(w, xx): return (xx**(1+w) + xx**(3-w))/(1-xx) - 1
def x_von_w(w):
    w = mp.mpf(w)
    return bis(lambda xx: G(w, xx), mp.mpf('1e-30'), mp.mpf(1)-mp.mpf('1e-30'))
print("  Referenz 'beide k': x=1/3 (siehe K0)")
xr = mp.mpf(1)/3; er = -mp.log(xr)/2
print(f"  {'w':>5} {'x':>34} {'eta=-1/2 ln x':>34} {'tanh eta':>34}  eta im Fenster / tanh eta im Fenster")
print(f"  {'ref':>5} {mp.nstr(xr,30):>34} {mp.nstr(er,30):>34} {mp.nstr(mp.tanh(er),30):>34}  {im_fenster(er)} / {im_fenster(mp.tanh(er))}")
for w in ['0', '0.5', '1', '1.5', '2']:
    xx = x_von_w(w); e = -mp.log(xx)/2; t = mp.tanh(e)
    print(f"  {w:>5} {mp.nstr(xx,30):>34} {mp.nstr(e,30):>34} {mp.nstr(t,30):>34}  {im_fenster(e)} / {im_fenster(t)}")
xw1 = x_von_w('1'); print("  w=1 exakt: 2x^2 = 1-x -> x = 1/2, eta = 1/2 ln 2 =", mp.nstr(mp.log(2)/2, 30), "; Abweichung der Wurzel:", mp.nstr(xw1-mp.mpf(1)/2, 5))
# Kontrolle w=0: x^3+2x-1=0 (exakt)
print("  w=0 exakt: x^3 + 2x - 1 = 0 ->", [sp.N(r, 30) for r in sp.Poly(x**3+2*x-1, x).nroots(n=30) if abs(sp.im(r)) < 1e-20])
# stetiger Scan in w in [0,2]
print("  Stetiger Scan w in [0,2] (Schritt 1/200), eta(w), tanh eta(w); Fenster-Test; Wurzelsuche wo Vorzeichenwechsel von (v - Fenstergrenze):")
import itertools
ws = [mp.mpf(i)/200*2 for i in range(0, 201)]
etas = []; tans = []
for w in ws:
    xx = x_von_w(w); e = -mp.log(xx)/2; etas.append(e); tans.append(mp.tanh(e))
print("    eta(w) min/max:", mp.nstr(min(etas), 15), mp.nstr(max(etas), 15), "; tanh eta min/max:", mp.nstr(min(tans), 15), mp.nstr(max(tans), 15))
print("    Rasterpunkte mit eta im Fenster:", sum(im_fenster(e) for e in etas), "; mit tanh eta im Fenster:", sum(im_fenster(t) for t in tans))
def eta_w(w): return -mp.log(x_von_w(w))/2
def tan_w(w): return mp.tanh(eta_w(w))
for name, fn, vals in (("beta=eta", eta_w, etas), ("beta=tanh eta", tan_w, tans)):
    # Fenstergrenzen als Zielwerte, Vorzeichenwechsel im Raster suchen
    gefunden = []
    for ziel in (LO, HI):
        for i in range(len(ws)-1):
            a, b = vals[i]-ziel, vals[i+1]-ziel
            if a*b < 0:
                wr = bis(lambda w: fn(w)-ziel, ws[i], ws[i+1], n=100)
                gefunden.append((ziel, wr))
    print(f"    {name}: Durchgaenge durch Fenstergrenzen (w):", [(mp.nstr(z, 8), mp.nstr(wr, 12)) for z, wr in gefunden] if gefunden else "keine (Wertebereich laeuft nicht durch das Fenster)")
# Wert bei w=1 ist Minimum? Ausgabe
imin = min(range(len(etas)), key=lambda i: etas[i]); print("    eta minimal bei w =", mp.nstr(ws[imin], 6), " eta =", mp.nstr(etas[imin], 20))
# Welches w gibt beta=eta oder tanh eta = Fenstermitte? (Zusatzinformation, nur Wertebereichs-Check)
print("    Wertebereich eta(w) schneidet [0.549074,0.549784]?", (min(etas) <= HI and max(etas) >= LO), "; tanh eta(w) schneidet?", (min(tans) <= HI and max(tans) >= LO))

# ---------------- K4
print("\nK4 Bekenstein-Hawking (exakt)")
kk = sp.symbols('kk', integer=True, positive=True)
Ak = 4*kk*sp.log(3)
term = 2*sp.exp(-Ak/4)
Ssum = sp.summation(sp.simplify(term), (kk, 1, sp.oo))
print("  A_k = 4 k ln 3; 2 exp(-A_k/4) =", sp.simplify(term), "; Summe_{k>=1} =", sp.simplify(Ssum))
print("  kleinste Stufe 4 ln 3 =", sp.N(4*sp.log(3), 30))
AT = sp.symbols('AT', positive=True)
print("  T: 2 exp(-A_T/4) = 1 ->", sp.solve(sp.Eq(2*sp.exp(-AT/4), 1), AT), "= 4 ln 2 =", sp.N(4*sp.log(2), 30))
print("  omega_M/T_H = ln 3 =", sp.N(sp.log(3), 30), "; omega_T/T_H = ln 2 =", sp.N(sp.log(2), 30), "; Verhaeltnis =", sp.N(sp.log(3)/sp.log(2), 30), "= log2 3 exakt:", sp.simplify(sp.log(3)/sp.log(2) - sp.log(3, 2)) == 0)
gM = gL*mp.log(2)/(mp.pi*mp.sqrt(3))
print("  Register: gamma_M = gamma_L ln2/(pi sqrt3) =", mp.nstr(gM, 20), "; kleinstes M-Quant 8 pi gamma_M (sqrt3/2) =", mp.nstr(8*mp.pi*gM*mp.sqrt(3)/2, 20), "(= 4 gamma_L ln 2)")
print("  erste sechs Flaechenstufen Register A_k = 8 pi gamma_M sqrt(k(k+2))/2 vs. aequidistant 4 k ln 3:")
prev = None
for k_ in range(1, 7):
    Ar = 8*mp.pi*gM*mp.sqrt(k_*(k_+2))/2; Ae = 4*k_*mp.log(3)
    print(f"    k={k_}: Register {mp.nstr(Ar,15)} | 4k ln3 {mp.nstr(Ae,15)} | Diff {mp.nstr(Ar-Ae,10)} | Schritt Register {mp.nstr(Ar-(prev or 0),12)} (Schritt aequidistant {mp.nstr(4*mp.log(3),12)})")
    prev = Ar

# ---------------- K5
print("\nK5 Hoehenlinie t = tanh s, e^{2s} = (1+t)/(1-t)")
t = sp.symbols('t')
e2 = lambda tt: sp.simplify((1+tt)/(1-tt))
print("  Kette: R t=0 ->", e2(sp.Integer(0)), "; M t=1/2 ->", e2(sp.Rational(1, 2)), "(s = 1/2 ln 3 =", sp.N(sp.log(3)/2, 30), "); P t=1 -> Pol (s -> oo); T t=2 ->", e2(sp.Integer(2)), "(s = artanh 2 = 1/2 ln 3 - i pi/2, Zweig:", sp.N(sp.atanh(2), 20), ")")
print("  Kontrolle e^{2(1/2 ln3 - i pi/2)} =", sp.N(sp.exp(2*(sp.log(3)/2 - sp.I*sp.pi/2)), 20))
print("  Register: t_M = beta_R =", mp.nstr(bR, 20), "; t_T = 1/beta_R =", mp.nstr(1/bR, 20))
eM = (1+bR)/(1-bR); eT = (1+1/bR)/(1-1/bR)
print("    e^{2s_M} = (1+b)/(1-b) =", mp.nstr(eM, 20), " ; e^{2s_T} = (1+1/b)/(1-1/b) =", mp.nstr(eT, 20), " (= -e^{2s_M}:", mp.nstr(eT+eM, 5), ")")
print("    zum Vergleich 3 =", 3, ": e^{2s_M} - 3 =", mp.nstr(eM-3, 10), "; e^{2s_M} = e^{2 artanh b} und 2 artanh(b) =", mp.nstr(2*mp.atanh(bR), 20), " vs ln 3 =", mp.nstr(mp.log(3), 20))
tv = mp.log(3)/2
print("  Variante beta_A = eta = 1/2 ln 3 als Geschwindigkeit t =", mp.nstr(tv, 20), ": (1+t)/(1-t) =", mp.nstr((1+tv)/(1-tv), 20), "; T bei 1/t: ", mp.nstr((1+1/tv)/(1-1/tv), 20))

# ---------------- Literaturvergleich (Zahlen): -(1+2cos(pi j))
print("\nK5 Literaturvergleich: e^{omega/T_H} = -(1 + 2 cos(pi j)) (Quelle siehe k724_fundstellen.md bzw. Ergebnis; Formel aus Motl/Motl-Neitzke, Beleg dort)")
for jj in (sp.Integer(0), sp.Rational(1, 2), sp.Integer(1), sp.Rational(3, 2), sp.Integer(2)):
    v = sp.simplify(-(1 + 2*sp.cos(sp.pi*jj)))
    print(f"  j={jj}: -(1+2cos(pi j)) = {v}   (Kette e^{{2 s_T}} = -3: gleich: {v == -3})")
print("  Verglichene Groessen (ehrlich gezaehlt): 5 Spinwerte x 1 Kettenwert (-3) = 5 Vergleiche; Treffer j=0 und j=2 (beide -3), j=1/2, 3/2 geben -1, j=1 gibt +1 (Sonderfall, dort Re omega = 0). Register: e^{2 s_T} =", mp.nstr(eT, 10), "vs -3: kein Treffer (Register-Variante 1 weiterer Vergleich je Spinwert, 5 weitere, 0 Treffer)")
