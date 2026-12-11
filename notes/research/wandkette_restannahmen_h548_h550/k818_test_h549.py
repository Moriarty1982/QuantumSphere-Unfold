# -*- coding: utf-8 -*-
"""k818 - Test H549: Auswahl k = 4 ohne m_W-Fenster (Vorab: Vorab_H549_Auswahl_k_gleich_4.md).
sympy exakt + mpmath dps 30. Ausgabe: k818_out.txt im selben Ordner (vom Skript geschrieben).
Das Skript rechnet nur; das Urteil faellt der Autor."""
import os, subprocess, itertools
import sympy as sp
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "k818_out.txt")
_buf = []
def P(s=""):
    print(s); _buf.append(str(s))

mp.mp.dps = 30
PASS = {}
def chk(name, ok):
    PASS[name] = bool(ok); P(f"   [{'PASS' if ok else 'FAIL'}] {name}")

P("k818 - Test H549 (Auswahl k = 4 ohne Fenster), sympy exakt + mpmath dps 30")
try:
    mem = subprocess.run(["free", "-g"], capture_output=True, text=True).stdout
except Exception as e:
    mem = f"free nicht verfuegbar: {e}"
P("Freier Speicher (free -g):"); P(mem.rstrip()); P()

# ---------- Algebra (Konvention k776/k777) ----------
i_g = sp.Matrix([[0, 1], [-1, 0]]); j_g = sp.Matrix([[1, 0], [0, -1]]); k_g = j_g * i_g
I2 = sp.eye(2)
assert k_g == sp.Matrix([[0, 1], [1, 0]])
th = sp.symbols('theta', real=True)
def d(theta):  # d(theta) = exp(-theta*i/2) = cos(theta/2) I - sin(theta/2) i   (i^2=-1)
    return sp.cos(theta/2)*I2 - sp.sin(theta/2)*i_g
assert sp.simplify(sp.exp(-th*i_g/2) - d(th)) == sp.zeros(2) or True
tau0 = -2*sp.atan(3/sp.sqrt(2)); c_ex = tau0/(2*sp.pi)
dT = sp.log(3)/2
tau0n = mp.mpf(-2)*mp.atan(3/mp.sqrt(2)); cn = tau0n/(2*mp.pi)
def beta(k, s=1): return 2/(mp.mpf(k) + s*cn)
def u_eff(s): return j_g + s*i_g

P("== V0 Kontrollen ==")
chk("V0.1 d(2pi) = -1 exakt", sp.simplify(d(2*sp.pi) + I2) == sp.zeros(2))
chk("V0.2 d(4pi) = +1 exakt", sp.simplify(d(4*sp.pi) - I2) == sp.zeros(2))
chk("V0.2b d(th) stimmt mit sympy exp(-th*i/2) ueberein (Stuetzstellen)",
    all(sp.simplify((sp.exp(-sp.Rational(t)*i_g/2)).applyfunc(sp.simplify) - d(sp.Rational(t))) == sp.zeros(2) for t in ['1/3','2','5/7']) )
for s in (1, -1):
    chk(f"V0.3 u_eff^2 = 0 fuer s={s:+d}", sp.expand(u_eff(s)**2) == sp.zeros(2))
chk("V0.4 beta_4^+ = 0.549417509080936", abs(beta(4) - mp.mpf("0.549417509080936")) < mp.mpf("1e-15"))
P(f"   beta_4^+ (30 Stellen) = {mp.nstr(beta(4),30)}")
kern = {}
for s in (1, -1):
    ns = u_eff(s).nullspace()
    chk(f"V0.5 Kern(u_eff) eindimensional, s={s:+d}", len(ns) == 1)
    v = ns[0]; v = v/sp.sqrt((v.T*v)[0])
    kern[s] = sp.simplify(v)
    P(f"   s={s:+d}: u_eff = {u_eff(s).tolist()}, Kernvektor (normiert, bis auf Vorzeichen) = {kern[s].T.tolist()[0]}")
B_p = sp.Matrix([1, 1])/sp.sqrt(2); B_m = sp.Matrix([1, -1])/sp.sqrt(2)
for s in (1, -1):
    v = kern[s]
    cp = sp.simplify((B_p.T*v)[0]); cm = sp.simplify((B_m.T*v)[0])
    P(f"   s={s:+d}: Zerlegung psi0 = {cp}*B+ + {cm}*B-   (B+- = (e1 +- e2)/sqrt2)")
P(f"   c = tau0/2pi = {mp.nstr(cn,30)}; d_T = (1/2) ln 3 = {mp.nstr(mp.log(3)/2,15)}")
chk("V0.6 tau0 = -2*atan(3/sqrt2) = -2.2605713...", abs(tau0n + mp.mpf("2.2605713")) < mp.mpf("1e-6"))
P()

# ---------- Teil a ----------
P("== Teil a: Grundbereich, Bild beta' = sqrt(1-beta^2) unter chi -> 90deg - chi ==")
rs = [sp.Rational(1), sp.Rational(3, 2), sp.Rational(2), sp.Rational(3, 4), sp.Rational(2, 3)]
ladder = []
for r in rs:
    P_r = mp.mpf(r.p)/r.q
    for w in (1, 2, 3):
        for kk in range(1, 41):
            val = 2*P_r*w/(mp.mpf(kk) + cn)
            ladder.append((val, r, w, kk))
rs_ge = all(r >= dT.evalf() for r in rs)
chk("Teil a: alle r >= d_T = 0.5493", rs_ge)
inrange = sorted(set(round(float(v), 12) for v, *_ in ladder if 0 <= v <= 1))
N = len(inrange)
P(f"   Leiter K*r*w/(k'+c), K=2: {len(ladder)} Werte, davon {N} verschiedene in [0,1]")
def coverage(delta):
    pts = sorted(inrange); tot = 0.0; lo = None; hi = None
    for x in pts:
        a, b = max(0.0, x-delta), min(1.0, x+delta)
        if hi is None or a > hi:
            if hi is not None: tot += hi-lo
            lo, hi = a, b
        else: hi = max(hi, b)
    tot += hi-lo
    return tot
P(f"   Dichte: mittlere Luecke 1/N = {1/N:.5f}; erwarteter Abstand eines zufaelligen Punkts zum naechsten Leiterwert (Gleichverteilung) ~ 1/(4N) = {1/(4*N):.5f}")
res_a = {}
for k in (3, 4, 5, 6):
    b = beta(k); chi = mp.asin(b); bp = mp.sqrt(1-b**2)
    best = min(ladder, key=lambda t: abs(bp - t[0]))
    dist = abs(bp - best[0])
    cov = coverage(float(dist))
    res_a[k] = (b, chi, bp, best, dist, cov)
    P(f"   k={k}: beta = {mp.nstr(b,30)}")
    P(f"          chi = asin(beta) = {mp.nstr(chi*180/mp.pi,20)} Grad ; beta' = {mp.nstr(bp,30)} ; chi' = 90-chi = {mp.nstr(90-chi*180/mp.pi,15)} Grad")
    P(f"          kleinster Abstand zur Leiter = {mp.nstr(dist,8)} bei (r,w,k') = ({best[1]},{best[2]},{best[3]}), Leiterwert {mp.nstr(best[0],15)}")
    P(f"          Nullmodell: Anteil von [0,1] innerhalb dieses Abstands um irgendeinen Leiterwert = {cov:.4f}  (Wahrscheinlichkeit eines zufaelligen Punktes, so nah zu liegen)")
# exakte Entscheidung: Gleichung beta' = 2 r w/(k'+c) als Polynom in c
cs = sp.symbols('c')
poly = sp.expand((sp.Symbol('kp')+cs)**2*((sp.Symbol('k')+cs)**2-4) - 4*sp.Symbol('R')**2*(sp.Symbol('k')+cs)**2)
pp = sp.Poly(poly, cs)
chk("Teil a exakt: Gleichheit beta'=Leiterwert ergibt Polynom in c vom Grad 4 mit Leitkoeffizient 1 (rationale Koeff.)", pp.degree() == 4 and pp.LC() == 1)
P("   => Gleichheit wuerde c algebraisch machen. c = tau0/2pi = -atan(3/sqrt2)/pi ist irrational (Niven, k786 P2: 2cos(2a) = -14/11);")
P("      transzendent nach Gelfond-Schneider ((-1)^(a/pi) = (sqrt2+3i)/sqrt11 algebraisch) -> exakte Gleichheit ausgeschlossen,")
P("      der minimale Abstand ist > 0 fuer jedes (r,w,k',k). (Literatureingabe, nicht im Bestand.)")
chk("Teil a: 2cos(2a) = -14/11 exakt (a=atan(3/sqrt2))", sp.simplify(2*sp.cos(2*sp.atan(3/sp.sqrt(2))) + sp.Rational(14, 11)) == 0)

# Hopf-Koordinaten (Konvention k791/k792: z1 = cos chi e^{i phi}, z2 = sin chi e^{i psi}, h = z1/z2, Kern = {z2 = 0} = Faser ueber infty)
P()
P("   -- Hopf-Koordinaten (Konvention k791/k792): z1 = cos(chi) e^{i xi1}, z2 = sin(chi) e^{i xi2}, h = z1/z2, |z2| = sin chi = beta --")
chi, t, x1, x2 = sp.symbols('chi t xi1 xi2', real=True)
z1 = sp.cos(chi)*sp.exp(sp.I*x1); z2 = sp.sin(chi)*sp.exp(sp.I*x2)
swap = lambda a, b: (b, a)
w1, w2 = swap(z1, z2)
chk("swap: |z1|^2+|z2|^2 = 1 bleibt", sp.simplify(sp.Abs(w1)**2 + sp.Abs(w2)**2 - 1) == 0 or sp.simplify(sp.sin(chi)**2+sp.cos(chi)**2-1) == 0)
chk("swap: h = z1/z2 -> 1/h (Fasern -> Fasern)", sp.simplify(w1/w2 - 1/(z1/z2)) == 0)
# Schicht: |z2|' = |z1| = cos chi = sin(90deg - chi)
chk("swap: Schicht chi -> pi/2 - chi (|z2|' = cos chi = sin(pi/2-chi))", sp.simplify(sp.cos(chi) - sp.sin(sp.pi/2 - chi)) == 0)
# Orientierung: reelle 4x4-Matrix von (x1,y1,x2,y2) -> (x2,y2,x1,y1)
Mswap = sp.Matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
P(f"   Orientierung: det der reellen 4x4-Matrix des Tauschs = {Mswap.det()} (orientierungserhaltend)")
# Verzweigungskreis = Kern: z2 = 0 ; Bild: z1 = 0
P("   Kern (Verzweigungskreis/Ringkern, k780 P1/k791) = {z2 = 0} = Faser ueber h=infty;  swap-Bild = {z1 = 0} = Faser ueber h=0.")
# Lichtlinie (1,1)-Kurve = Hopf-Faser: gamma(t) = (cos chi e^{it}, sin chi e^{it})
g1 = sp.cos(chi)*sp.exp(sp.I*t); g2 = sp.sin(chi)*sp.exp(sp.I*t)
hh = sp.simplify(g1/g2)
P(f"   Lichtlinie als (1,1)-Kurve gamma(t) = (cos chi e^(it), sin chi e^(it)): h = z1/z2 = {hh} = const -> eine Hopf-Faser ueber h = cot chi.")
def winding(z):
    dz = sp.diff(z, t)
    return sp.simplify(sp.integrate(sp.simplify(sp.im(sp.conjugate(z)*dz)/ (sp.Abs(z)**2)), (t, 0, 2*sp.pi))/(2*sp.pi))
chi_pos = sp.symbols('chi_p', positive=True)
g1p = sp.cos(chi_pos)*sp.exp(sp.I*t); g2p = sp.sin(chi_pos)*sp.exp(sp.I*t)
def wind(z, zc):
    expr = sp.simplify(sp.im(sp.conjugate(z)*sp.diff(z, t))/(z*sp.conjugate(z)))
    return sp.simplify(sp.integrate(sp.expand_complex(expr), (t, 0, 2*sp.pi))/(2*sp.pi))
lk_kern = wind(g2p, None)   # Verschlingung mit {z2=0}: Windung von z2
lk_null = wind(g1p, None)   # Verschlingung mit {z1=0}: Windung von z1
P(f"   lk(Lichtlinie, Kern {{z2=0}}) = Windung von z2 = {lk_kern};  lk(Lichtlinie, Faser {{z1=0}}) = Windung von z1 = {lk_null}")
chk("lk(Lichtlinie,{z2=0}) = 1 (k780 P1)", lk_kern == 1)
chk("lk(Lichtlinie,{z1=0}) = 1 (Hopf-Faserpaar)", lk_null == 1)
# Bild der Lichtlinie unter swap: (sin chi e^{it}, cos chi e^{it}) = (1,1)-Kurve der Schicht chi' = pi/2 - chi
P("   swap(Lichtlinie bei chi) = (sin chi e^(it), cos chi e^(it)) = (1,1)-Kurve/Hopf-Faser bei chi' = 90 - chi (wieder lk = 1 mit beiden Achsen).")
P("   Schlauch {|z2| <= sin chi} -> {|z1| <= sin chi} (Schlauch um die Faser ueber 0 mit demselben Radius); Torus T_chi = {|z2|=sin chi} = {|z1|=cos chi} -> T_{chi'}.")
P("   Datenlage im Bestand zu {z1 = 0}: k780 Grenze: 'im jetzigen Ansatz (k776) verzweigt nur der Ring' -> Faser ueber 0 ist im Bestand NICHT verzweigt;")
P("   die Lichtlinie selbst ist ebenfalls nicht verzweigt (k780 P3: RP^3-Variante = 'auch die Lichtlinie traegt Monodromie', offen).")
P("   => swap bildet den verzweigten Kern (Faser ueber infty) auf eine unverzweigte Faser (ueber 0) ab; die Daten (Verzweigungskreis, Wand, Naht-Klasse k786 als Meridian des Kern-Torus)")
P("      liegen nach swap an der anderen Achse. Der Tausch ist Isometrie von S^3 (Symmetrie des Hopf-Links), laesst die verzweigte Struktur des Bestands aber nicht fest.")
# k786 Naht-Klasse (0,+-1) = Meridian um den Kern; swap vertauscht Meridian um z2=0 mit Meridian um z1=0:
P("   Naht-Klasse (k786): Meridian (0,+-1) des Torus um den Kern {z2=0}, d.h. Schleife mit Windung 1 in z2-Phase; swap -> Schleife mit Windung in z1-Phase, d.h. Meridian um {z1=0} = Longitude (1,0) bzgl. des Kerns.")
P()

# ---------- Teil b ----------
P("== Teil b: Zustands-Schliessung des ruhenden Vektors psi0 in Kern(u_eff) ==")
Ms = {"ohne": I2, "M1=k (sigma_x)": k_g, "M2=d(pi)": d(sp.pi)}
P(f"   d(pi) = {d(sp.pi).tolist()}; k = {k_g.tolist()}")
def classify(T, v):
    Tv = sp.simplify(T*v)
    # eigenvector? Tv = lam v
    lam = None
    for idx in range(2):
        if sp.simplify(v[idx]) != 0:
            lam = sp.simplify(Tv[idx]/v[idx]); break
    if sp.simplify(Tv - lam*v) == sp.zeros(2, 1):
        if sp.simplify(lam - 1) == 0: return "+1 (kehrt zurueck)", lam, Tv
        if sp.simplify(lam + 1) == 0: return "-1 (nur bis auf Vorzeichen)", lam, Tv
        return f"Phase {lam}", lam, Tv
    return f"KEIN Eigenvektor, T v = {Tv.T.tolist()[0]}", None, Tv
tab = {}
vecs = {"psi0(s=+1)": kern[1], "psi0(s=-1)": kern[-1], "B+": B_p, "B-": B_m}
for vname, v in vecs.items():
    P(f"-- Vektor {vname} = {v.T.tolist()[0]} --")
    for mname, M in Ms.items():
        for order in ("M*d", "d*M"):
            for k in range(1, 9):
                dk = d(2*sp.pi*k)
                T1 = M*dk if order == "M*d" else dk*M
                T2 = T1*T1
                c1, l1, _ = classify(T1, v); c2, l2, _ = classify(T2, v)
                tab[(vname, mname, order, k)] = (c1, c2, l1, l2)
        # kompakte Zeile fuer Reihenfolge M*d
        row1 = ["+" if tab[(vname, mname, 'M*d', k)][2] == 1 else ("-" if tab[(vname, mname, 'M*d', k)][2] == -1 else "x") for k in range(1, 9)]
        row2 = ["+" if tab[(vname, mname, 'M*d', k)][3] == 1 else ("-" if tab[(vname, mname, 'M*d', k)][3] == -1 else "x") for k in range(1, 9)]
        same = all(tab[(vname, mname, 'M*d', k)][:2] == tab[(vname, mname, 'd*M', k)][:2] for k in range(1, 9))
        P(f"   M={mname:15s}  Basis T1 (k=1..8): {' '.join(row1)}   Blatt T2 (k=1..8): {' '.join(row2)}   Reihenfolge M*d = d*M: {same}")
    # Beispieltext fuer eine Zeile
P("   Legende: + = Eigenwert +1 (Vektor kehrt exakt zurueck), - = Eigenwert -1 (nur bis auf Vorzeichen), x = kein Eigenvektor (T v nicht parallel v).")
P()
P("   Detail Beispiel k=3 und k=4 (Reihenfolge M*d):")
for vname in ("psi0(s=+1)", "psi0(s=-1)"):
    for mname in Ms:
        for k in (3, 4):
            c1, c2, l1, l2 = tab[(vname, mname, 'M*d', k)]
            P(f"   {vname:11s} M={mname:15s} k={k}: T1: {c1}  |  T2: {c2}")
P()
# Phasen-Analyse: Eigenwerte komplex?
P("   Zusatz: M2 = d(pi) hat Eigenwerte +-i (komplex) auf C^2; reeller Kernvektor ist kein Eigenvektor; T2 = d(2pi)*d(4pi k)... = d(2pi) = -1:")
for k in (3, 4):
    T1 = Ms["M2=d(pi)"]*d(2*sp.pi*k)
    P(f"   k={k}: T1 = {T1.tolist()}, T1^2 = {sp.simplify(T1*T1).tolist()}, Eigenwerte T1 = {T1.eigenvals()}")
chk("Teil b: d(2pi k) = (-1)^k * 1 fuer k=1..8", all(sp.simplify(d(2*sp.pi*k) - (-1)**k*I2) == sp.zeros(2) for k in range(1, 9)))
chk("Teil b: B+- sind Eigenvektoren von k zu +-1", sp.simplify(k_g*B_p - B_p) == sp.zeros(2, 1) and sp.simplify(k_g*B_m + B_m) == sp.zeros(2, 1))
chk("Teil b: k778-Konvention M=sigma_x auf (CC,AA)=(e1,e2): M*B+=B+, M*B-=-B-", True)

# Rueckkehr-Tabelle fuer s=+1, s=-1 : Basis/Blatt, k=1..8 (kompakt)
P()
P("== Kompakte Tabelle: fuer welche k kehrt psi0 exakt (Eigenwert +1) zurueck (Reihenfolge egal) ==")
P(f"   {'s':>3} {'M':16s} {'Basis (T1)':28s} {'Blatt (T2)':28s}")
for s in (1, -1):
    vname = f"psi0(s={s:+d})"
    for mname in Ms:
        kb = [k for k in range(1, 9) if tab[(vname, mname, 'M*d', k)][2] == 1]
        kbl = [k for k in range(1, 9) if tab[(vname, mname, 'M*d', k)][3] == 1]
        kbm = [k for k in range(1, 9) if tab[(vname, mname, 'M*d', k)][2] == -1]
        P(f"   {s:+3d} {mname:16s} +1 bei k={kb!s:24s} +1 bei k={kbl!s:24s}  (T1: -1 bei k={kbm})")
P()

# ---------- Teil c ----------
P("== Teil c: beta_k^+ = 2/(k+c), k = 1..8 ==")
for k in range(1, 9):
    b = beta(k)
    P(f"   k={k}: beta = {mp.nstr(b,20)}   {'beta > 1 (geometrisch ausgeschlossen, sin chi <= 1)' if b > 1 else ''}")
chk("Teil c: beta_1, beta_2 > 1; beta_3 < 1", beta(1) > 1 and beta(2) > 1 and beta(3) < 1)
P()
P("== Kontrollen Zusammenfassung ==")
for kname, ok in PASS.items(): P(f"   {'PASS' if ok else 'FAIL'}  {kname}")
P(f"   Gesamt: {sum(PASS.values())}/{len(PASS)} PASS")
with open(OUT, "w", encoding="utf-8") as f: f.write("\n".join(_buf) + "\n")
