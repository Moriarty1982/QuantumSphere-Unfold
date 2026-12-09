# -*- coding: utf-8 -*-
"""
k791: Die Faserphasen-Alternative fuer die Meridianrate K_perp - die Hintergrund-
      Hopfphase kann die Rate nicht tragen, und das Fenster erzeugt ihre Abkopplung

Stand 10.12.2026, VOR der Auswertung festgehalten (Vorab-Kriterien; beta, Fenster,
tau_0, d, die k790-Filter und der dokumentierte Ausgang sind Bestand; neu ist die
Herleitung der Hintergrund-Holonomie und ihr Ausschluss als Traeger der Rate).

Frage (Anschluss an k790 P2/k787 P1, Runde v5-r55, Punkt 109):
    k790 hat die Meridianrate als wand-intern behandelt (SC) und den Traeger als
    Schlauch getragen (SA). Offene Alternative: koennte die Phase in der
    Meridian-Schliessung aus der HINTERGRUND-Faserphase stammen (Hopf-Verbindung
    der Faserung S^3 -> S^2) statt aus der Wand-Familie exp(theta*J)? Dann waere
    K_perp Buendelgeometrie, keine Wandgroesse - die k790-Rest-Annahme
    "K_perp != 0 (minimal)" haette einen zweiten, nicht-wand-internen Kandidaten.

Modell (Bestands-Anker):
    - S^3 = {(z1,z2): |z1|^2 + |z2|^2 = 1}, Hopf-Abbildung h = z1/z2 (k780 P1:
      Kern + Lichtlinie = Hopf-Link; der Ringkern ist eine Faser, hier die Faser
      ueber unendlich: z2 = 0).
    - Schicht-Parametrisierung |z2| = sin(chi) mit sin(chi) = beta
      (h354 (i-a), hergeleitet: beta_sym = sin(theta_H/2), chi = theta_H/2,
      stereographisch r/R = sin chi exakt; h353-Bilanz: "Weg der offenen Wahl:
      beta_sym -> Hopf-Schicht chi (sin chi = beta)"; h354 (i-b): der Schlauch
      sitzt auf der Schicht).
    - Schlauch = {|z2| <= sin(chi)}, Meridiankreis auf der Schicht (k780 P1:
      der Meridian verschlingt den Kern genau einmal).
    - Die Monodromie pi des Blattwechsels ist wand-eigen (k777 P6: R(pi)j = -j;
      k785 Q1); eine Hintergrundphase kaeme ADDITIV zur Schliessung hinzu.

Vorab-Kriterien:
    P0  Kontrollen: Konstanten (tau_0, c, d, Fenster); beta(r=1,k=4) 30 Stellen
        ...4768 (mpmath, k784b C11); die sechs k790-K_perp-Intervalle 9-stellig.
    P1  Geometrie exakt (sympy):
        (i)   Basisbild des Meridians = Breitenkreis mit Oeffnungswinkel 2*chi
              (|h| = cot(chi), tan(theta0/2) = tan(chi));
        (ii)  Meridian-Scheibe -> Kugelkappe um unendlich vom Festgrad 1;
              Kappe Omega = 2*pi*(1-cos(2*chi)) = 4*pi*sin^2(chi);
        (iii) Holonomie-Phase = Kappenfluss (Stokes; dA = h*F ist als globaler
              Kruemmungs-2-Form chartunabhaengig):
              Theta_H = 2*pi*sin^2(chi)   [Euler-1-Normierung, ∫_{S^2} F = 2*pi];
              Normierung x2: Theta_H = 4*pi*sin^2(chi).
              Beide Normierungen werden getragen; das Urteil muss
              normalisierungsunabhaengig fallen.
    P2  Dokumentierter Ausgang (r=1, k=4, beta = 0.549417509080936...):
        sin(chi) = beta -> Theta_H = 2*pi*beta^2 (Zahl), und
        (a) nicht kongruent 0 (mod 2*pi), (b) nicht kongruent pi (mod 2*pi),
        (c) nicht gleich tau_0 (mod 2*pi) - keine zufaellige Deckung mit der
            Kraeuselphase, (d) die gekoppelte Schliessung K_perp*r + sin^2(chi) ∈ Z
            ist fuer BEIDE Bestandsraten K_perp ∈ {1,2} bei r=1 verletzt
            (Abstand zur naechsten Ganzzahl > 0.1). Auch unter Normierung x2.
    P3  Reine Hintergrund-Schliessung, exakt ueber Fraction:
        Theta_H kongruent 0 (mod 2*pi)  <=> sin^2(chi) ∈ Z <=> beta ∈ {0, 1};
        Theta_H kongruent pi (mod 2*pi) <=> sin^2(chi) = 1/2 <=> beta = 1/sqrt(2)
        (= Auswahlgrenze, h354 (iii-b)). Normierung x2 zusaetzlich
        beta ∈ {1/2, sqrt(3)/2}. Kein Kandidat liegt im Fenster:
        exakt [w1^2, w2^2] ∩ {0, 1/4, 1/2, 3/4, 1} = leer.
        -> Das Fenster ist unter Hintergrund-Schliessung LEER.
    P4  Selbstkonsistente Kette unter Kopplung (Bestandsraten K_perp ∈ {1,2}):
        K_perp*r + beta^2 = z ∈ Z zusammen mit beta = 2r/(k+c) gibt
            beta^2 + (K_perp*(k+c)/2)*beta - z = 0,
            beta(k,z) = (-(K_perp*(k+c)/2) + sqrt((K_perp*(k+c)/2)^2 + 4*z))/2
        (positive Wurzel, symbolisch verifiziert). Scan k = 2..60, z = 1..80 mit
        den k790-Filtern: Fenster [w1,w2]; Tiefe r = beta*(k+c)/2 >= d;
        z-Minimalitaet r - 1/K_perp < d (der vorherige Gitterpunkt ist tot);
        k-Minimalitaet r > (k-1+c)/(2*sqrt(2)); Grundbereich beta <= 1/sqrt(2).
        (a) UNKOPPELTE Kontrolle (beta^2-Term gestrichen, beta = 2z/(K_perp*(k+c))):
            genau zwei Treffer, (K_perp,k,z,r) = (1,4,1,1) und (2,4,2,1),
            beta 30 Stellen ...4768 (Regression der k790-Logik auf Fixraten).
        (b) Gekoppelt: ERWARTUNG LEER. Roh-Fenstermitglieder (nur Fensterfilter)
            werden einzeln mit allen Filter-Margins gemeldet; Erwartung: jeder
            Roh-Treffer scheitert an z-Minimalitaet oder k-Minimalitaet.
        (c) Auswahl-Logik (z-minimal je (K_perp,k)): alle tot; engste
            Fehlschlaege mit Margins gemeldet.
    P5  Bilanz: Urteil ueber die Faserphasen-Alternative; was damit an der
        Wandkette explizit wird (Abkopplung der Hintergrundphase vom Meridian
        ist nicht frei, sondern vom Fenster + dokumentiertem Ausgang erzwungen).

Werkzeugwahl (AGENTS.md): P1/P4-Formeln symbolisch (sympy); Scans und Margins
mpmath dps 80; P3 exakt ueber Fraction (Fenster-Endpunkte rational, Quadrate
rational). Margins-Schwelle fuer Zahlenurteile: > 1e-6 (tatsaechlich > 0.01).
Irrationalitaets-Guard: c = tau_0/(2*pi) - Rationalitaet unbekannt; alle
Vergleiche, die c enthalten, laufen numerisch bei dps 80 mit Margins > 0.01
gegenueber einer Unsicherheit 1e-70. Wolfram-Gegenprobe: NACHHOL_WOLFRAM.md.
Qiskit nicht einschlaegig.
"""
import sympy as sp
import mpmath as mp
from fractions import Fraction

mp.mp.dps = 80

pi_sym = sp.pi
tau0_sym = -2 * sp.atan(3 / sp.sqrt(2))
c_sym = tau0_sym / (2 * pi_sym)          # = -a/pi, a = arctan(3/sqrt(2))
d_sym = sp.log(3) / 2
w1_sym = sp.Rational(54907, 100000)      # m_W-Fenster (2 sigma, Datenfenster k358)
w2_sym = sp.Rational(54978, 100000)

tau0m = -2 * mp.atan(mp.mpf(3) / mp.sqrt(2))
cm = tau0m / (2 * mp.pi)
dm = mp.log(3) / 2
w1m = mp.mpf('0.54907')
w2m = mp.mpf('0.54978')
SQ2m = mp.sqrt(2)

out = []
def P(s=""):
    out.append(s)
    print(s)

P("=" * 78)
P("k791: Faserphasen-Alternative fuer die Meridianrate K_perp (Runde v5-r55, Punkt 109)")
P("=" * 78)
P("")
P("Bestand: tau_0 = -2*atan(3/sqrt(2)) = %s" % mp.nstr(tau0m, 25))
P("         c = tau_0/(2*pi) = %s" % mp.nstr(cm, 25))
P("         d = 1/2*ln 3 = %s   Fenster = [0.54907; 0.54978]" % mp.nstr(dm, 25))
P("         sin(chi) = beta (h354 (i-a), hergeleitet; h353-Bilanz)")
P("         Monodromie pi wand-eigen (k777 P6, k785 Q1); Hintergrund kaeme additiv")

# ---------------------------------------------------------------------------
# P0: Kontrollen
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P0  Kontrollen (BestandsRegression)")
P("-" * 78)
betap = 2 / (4 + cm)                      # beta(r=1, k=4) = 2/(4+c)
s30 = mp.nstr(betap, 30)
P("   beta(r=1,k=4) = %s" % s30)
assert s30.endswith('4768'), "P0 FEHLGESCHLAGEN: beta 30. Stelle"
# sechs k790-K_perp-Intervalle, 9-stellig (k790 P4d)
I_doc = {
    (4, 1): ("0.999340662", "1.000632905"),
    (4, 2): ("1.998681324", "2.001265810"),
    (3, 1): ("1.377847407", "1.379629095"),
    (3, 2): ("2.755694814", "2.759258191"),
    (3, 3): ("4.133542221", "4.138887286"),
    (3, 4): ("5.511389628", "5.518516382"),
}
for (k, z), (lo_doc, hi_doc) in sorted(I_doc.items()):
    lo = 2 * z / (w2m * (k + cm))
    hi = 2 * z / (w1m * (k + cm))
    ok = (abs(lo - mp.mpf(lo_doc)) < mp.mpf('5e-10')) and (abs(hi - mp.mpf(hi_doc)) < mp.mpf('5e-10'))
    assert ok, "P0 FEHLGESCHLAGEN: Intervall I(%d,%d)" % (k, z)
P("   die sechs k790-K_perp-Intervalle I(k,z) = [2z/(w2(k+c)), 2z/(w1(k+c))]: 9-stellig reproduziert")
P("   -> P0 ERFUELLT")

# ---------------------------------------------------------------------------
# P1: Geometrie - Holonomie der Hopf-Verbindung um den Meridian (exakt)
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P1  Hopf-Holonomie um den Meridian (exakt, sympy)")
P("-" * 78)
chi, th, ph = sp.symbols('chi theta phi', positive=True)
# (i) Basisbild des Meridians: z1 = cos(chi)*e^{i*phi}, z2 = sin(chi)*e^{i*psi0}
#     h = z1/z2 = cot(chi)*e^{i*(phi-psi0)} -> Breitenkreis |h| = cot(chi);
#     Kolatitude des Basisbildes: tan(theta0/2) = 1/|h| = tan(chi) -> theta0 = 2*chi
ident = sp.simplify(sp.tan(2 * chi / 2) - 1 / sp.cot(chi))
assert ident == 0, "P1(i) FEHLGESCHLAGEN"
P("   (i)  |h| = cot(chi), tan(theta0/2) = tan(chi) -> Oeffnungswinkel theta0 = 2*chi  [exakt]")
# (ii) Meridian-Scheibe D = {|z2| <= sin(chi), arg z2 fest}: Bild = Kugelkappe um
#     unendlich mit Oeffnungswinkel 2*chi; jede Breitenlinie der Kappe wird genau
#     einmal umlaufen (Festgrad 1 -Standardargument, im Skript dokumentiert).
Omega = 2 * sp.pi * (1 - sp.cos(2 * chi))
assert sp.simplify(Omega - 4 * sp.pi * sp.sin(chi) ** 2) == 0, "P1(ii) FEHLGESCHLAGEN"
P("   (ii) Kappe: Omega = 2*pi*(1-cos(2*chi)) = 4*pi*sin^2(chi)  [exakt]")
# (iii) Holonomie = Kappenfluss (Stokes mit dA = h*F global); Euler-1-Normierung
F1 = sp.Rational(1, 2) * sp.sin(th)
flux_total1 = sp.integrate(sp.integrate(F1, (ph, 0, 2 * sp.pi)), (th, 0, sp.pi))
assert sp.simplify(flux_total1 - 2 * sp.pi) == 0, "P1(iii) Normierung FEHLGESCHLAGEN"
flux_cap1 = sp.integrate(sp.integrate(F1, (ph, 0, 2 * sp.pi)), (th, 0, 2 * chi))
assert sp.simplify(flux_cap1 - 2 * sp.pi * sp.sin(chi) ** 2) == 0, "P1(iii) FEHLGESCHLAGEN"
F2 = sp.sin(th)
flux_total2 = sp.integrate(sp.integrate(F2, (ph, 0, 2 * sp.pi)), (th, 0, sp.pi))
assert sp.simplify(flux_total2 - 4 * sp.pi) == 0, "P1(iii) Normierung x2 FEHLGESCHLAGEN"
flux_cap2 = sp.integrate(sp.integrate(F2, (ph, 0, 2 * sp.pi)), (th, 0, 2 * chi))
assert sp.simplify(flux_cap2 - 4 * sp.pi * sp.sin(chi) ** 2) == 0, "P1(iii) x2 FEHLGESCHLAGEN"
P("   (iii) Euler-1-Normierung (∫_{S^2} F = 2*pi, exakt nachintegriert):")
P("        Theta_H = ∫_Kappe F = pi*(1-cos(2*chi)) = 2*pi*sin^2(chi)  [exakt]")
P("        Normierung x2 (∫_{S^2} F = 4*pi): Theta_H = 4*pi*sin^2(chi)  [exakt]")
P("   -> P1 ERFUELLT (Herleitung komplett symbolisch; die Formel ist NEU, nicht Bestand)")

# ---------------------------------------------------------------------------
# P2: Dokumentierter Ausgang unter der Hintergrundphase
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P2  Dokumentierter Ausgang (r=1, k=4) unter der Hintergrundphase")
P("-" * 78)
b2 = betap ** 2
ThH1 = 2 * mp.pi * b2
ThH2 = 4 * mp.pi * b2
P("   sin(chi) = beta = %s" % mp.nstr(betap, 25))
P("   sin^2(chi) = beta^2 = %s" % mp.nstr(b2, 25))
P("   Theta_H (Normierung 1) = 2*pi*beta^2 = %s rad" % mp.nstr(ThH1, 15))
P("   Theta_H (Normierung 2) = 4*pi*beta^2 = %s rad" % mp.nstr(ThH2, 15))

def dist_mod(x, target, m=2 * mp.pi):
    d = (x - target) % m
    return min(d, m - d)

d0 = dist_mod(ThH1, 0)
dpi = dist_mod(ThH1, mp.pi)
dtau = dist_mod(ThH1, tau0m)
d02 = dist_mod(ThH2, 0)
dpi2 = dist_mod(ThH2, mp.pi)
P("   Abstand zu 0   (mod 2*pi): %.6f   (Norm. 2: %.6f)" % (d0, d02))
P("   Abstand zu pi  (mod 2*pi): %.6f   (Norm. 2: %.6f)" % (dpi, dpi2))
P("   Abstand zu tau_0 (mod 2*pi): %.6f   (tau_0 mod 2*pi = %s)" % (dtau, mp.nstr(tau0m % (2 * mp.pi), 12)))
assert d0 > mp.mpf('0.1') and dpi > mp.mpf('0.1'), "P2(a/b) FEHLGESCHLAGEN"
assert d02 > mp.mpf('0.1') and dpi2 > mp.mpf('0.1'), "P2(a/b) Norm.2 FEHLGESCHLAGEN"
assert dtau > mp.mpf('0.1'), "P2(c) FEHLGESCHLAGEN"
for Kp in (1, 2):
    val = Kp * 1 + b2
    fr = val - mp.floor(val)
    dfar = min(fr, 1 - fr)
    P("   gekoppelte Schliessung K_perp*r + sin^2(chi) bei (K_perp=%d, r=1): %s -> Abstand zur Ganzzahl %.6f"
      % (Kp, mp.nstr(val, 18), dfar))
    assert dfar > mp.mpf('0.1'), "P2(d) FEHLGESCHLAGEN bei K_perp=%d" % Kp
P("   -> P2 ERFUELLT: der dokumentierte Ausgang verletzt die gekoppelte Schliessung")
P("      EINDEUTIG (in beiden Normierungen); der Hintergrund traegt die Phase nicht")

# ---------------------------------------------------------------------------
# P3: Reine Hintergrund-Schliessung - Fenster exakt leer (Fraction)
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P3  Reine Hintergrund-Schliessung: kein Fenstermitglied (exakt, Fraction)")
P("-" * 78)
lo = Fraction(54907, 100000) ** 2
hi = Fraction(54978, 100000) ** 2
P("   Fensterquadrate: [w1^2, w2^2] = [%s, %s]" % (lo, hi))
cands = {
    '0        (beta=0,   Norm1/2: Theta_H=0)': Fraction(0),
    '1/4      (beta=1/2, Norm2: Theta_H=pi)': Fraction(1, 4),
    '1/2      (beta=1/sqrt(2), Norm1: Theta_H=pi)': Fraction(1, 2),
    '3/4      (beta=sqrt(3)/2, Norm2: Theta_H=pi)': Fraction(3, 4),
    '1        (beta=1,   Norm1/2: Theta_H=0)': Fraction(1),
}
for name, q in sorted(cands.items(), key=lambda kv: kv[1]):
    inside = (lo <= q <= hi)
    pos = 'unterhalb des Fensters' if q < lo else ('oberhalb des Fensters' if q > hi else 'IM FENSTER')
    P("   Kandidat sin^2(chi) = %s: %s" % (name, pos))
    assert not inside, "P3 FEHLGESCHLAGEN: Kandidat %s im Fenster" % name
grenze = 1 / mp.sqrt(2)
P("   Bemerkung: bei beta = 1/sqrt(2) (= Auswahlgrenze, h354 (iii-b)) ist Theta_H kongruent pi")
P("   (Norm. 1) - degeneriert mit dem Blattwechsel; Abstand zum Fenster: %.6f" % (grenze - w2m))
assert grenze - w2m > mp.mpf('0.1'), "P3 FEHLGESCHLAGEN: Auswahlgrenze zu nah am Fenster"
P("   -> P3 ERFUELLT: unter reiner Hintergrund-Schliessung ist das Fenster LEER")

# ---------------------------------------------------------------------------
# P4: Selbstkonsistente Kette unter Kopplung (Bestandsraten K_perp in {1,2})
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P4  Gekoppelte Kette: beta^2 + (K_perp*(k+c)/2)*beta - z = 0 (Scan)")
P("-" * 78)
# symbolische Herleitung der geschlossenen Form
bb, KK, kk, cc, zz = sp.symbols('beta K k c z', positive=True)
A_sym = KK * (kk + cc) / 2
sols = sp.solve(sp.Eq(bb ** 2 + A_sym * bb - zz, 0), bb)
root = (-A_sym + sp.sqrt(A_sym ** 2 + 4 * zz)) / 2
assert any(sp.simplify(s - root) == 0 for s in sols), "P4 Wurzelform FEHLGESCHLAGEN"
P("   geschlossene Form (symbolisch geloest): beta = (-A + sqrt(A^2 + 4z))/2, A = K_perp*(k+c)/2")

def beta_coupled(Kp, k, z):
    A = Kp * (k + cm) / 2
    return (-A + mp.sqrt(A * A + 4 * z)) / 2

def beta_uncoupled(Kp, k, z):
    return 2 * z / (Kp * (k + cm))

def evaluate(Kp, k, z, coupled):
    beta = beta_coupled(Kp, k, z) if coupled else beta_uncoupled(Kp, k, z)
    r = beta * (k + cm) / 2
    m = {
        'fenster_lo': beta - w1m,
        'fenster_hi': w2m - beta,
        'tiefe':      r - dm,
        'z_min':      (dm + 1 / Kp) - r,
        'k_min':      r - (k - 1 + cm) / (2 * SQ2m),
        'grund':      1 / SQ2m - beta,
    }
    ok = all(v > 0 for v in m.values())
    return beta, r, m, ok

# P4a: unkoppelte Kontrolle
P("")
P("   (a) UNKOPPELTE Kontrolle (Regression der k790-Logik auf Fixraten):")
treffer_a = []
for Kp in (1, 2):
    for k in range(2, 61):
        for z in range(1, 81):
            beta, r, m, ok = evaluate(Kp, k, z, coupled=False)
            if ok:
                treffer_a.append((Kp, k, z, beta, r))
for (Kp, k, z, beta, r) in treffer_a:
    P("      Treffer: K_perp=%d, k=%d, z=%d, r=%s, beta=%s" % (Kp, k, z, mp.nstr(r, 18), mp.nstr(beta, 30)))
assert len(treffer_a) == 2, "P4a FEHLGESCHLAGEN: %d Treffer" % len(treffer_a)
assert {(t[0], t[1], t[2]) for t in treffer_a} == {(1, 4, 1), (2, 4, 2)}, "P4a FEHLGESCHLAGEN: andere Tuple"
for t in treffer_a:
    assert mp.nstr(t[3], 30).endswith('4768'), "P4a FEHLGESCHLAGEN: beta-Stellen"
    assert abs(t[4] - 1) < mp.mpf('1e-30'), "P4a FEHLGESCHLAGEN: r != 1"
P("      -> genau die beiden dokumentierten Ausgaenge (r=1, k=4, beta ...4768) - Regression ok")

# P4b: gekoppelter Scan
P("")
P("   (b) GEKOPPELT (beta^2-Term aktiv):")
roh = []
for Kp in (1, 2):
    for k in range(2, 61):
        for z in range(1, 81):
            beta, r, m, ok = evaluate(Kp, k, z, coupled=True)
            if m['fenster_lo'] > 0 and m['fenster_hi'] > 0:
                roh.append((Kp, k, z, beta, r, m, ok))
P("      Roh-Fenstermitglieder (nur Fensterfilter): %d" % len(roh))
for (Kp, k, z, beta, r, m, ok) in roh:
    kills = [name for name, v in m.items() if v <= 0]
    P("      K_perp=%d, k=%2d, z=%2d: beta=%s (Margin Fenster %.2e), r=%s" %
      (Kp, k, z, mp.nstr(beta, 12), min(m['fenster_lo'], m['fenster_hi']), mp.nstr(r, 12)))
    P("          Filter: z_min=%s, k_min=%s, tiefe=%s, grund=%s -> tot wegen %s" %
      (mp.nstr(m['z_min'], 9), mp.nstr(m['k_min'], 9), mp.nstr(m['tiefe'], 9),
       mp.nstr(m['grund'], 9), ','.join(kills) if kills else 'NICHTS'))
    assert not ok, "P4b FEHLGESCHLAGEN: gekoppelter Treffer K_perp=%d k=%d z=%d" % (Kp, k, z)
    assert 'z_min' in kills or 'k_min' in kills, \
        "P4b FEHLGESCHLAGEN: Roh-Treffer nicht an Minimalitaet gescheitert"
if roh:
    engste = min(min(m['fenster_lo'], m['fenster_hi']) for (_, _, _, _, _, m, _) in roh)
    P("      engster Fenster-Margin unter den Roh-Treffern: %.3e" % engste)
P("      -> KEIN gekoppelter Treffer unter den k790-Filtern (Erwartung erfuellt)")

# P4c: Auswahl-Logik (z-minimal je (K_perp, k))
P("")
P("   (c) Auswahl-Logik (z-minimal je (K_perp, k), dann Fensterpruefung):")
engste_fehler = None
for Kp in (1, 2):
    for k in range(2, 61):
        z_min = None
        for z in range(1, 400):
            beta, r, m, ok = evaluate(Kp, k, z, coupled=True)
            if r >= dm:
                z_min = z
                break
        beta, r, m, ok = evaluate(Kp, k, z_min, coupled=True)
        if m['fenster_lo'] > 0 and m['fenster_hi'] > 0:
            P("      UEBERRASCHUNG: K_perp=%d, k=%d trifft mit z_min=%d ins Fenster" % (Kp, k, z_min))
            assert False, "P4c FEHLGESCHLAGEN: gekoppelter Fenstertreffer"
        gap = (-m['fenster_lo']) if m['fenster_lo'] <= 0 else (-m['fenster_hi'])
        if engste_fehler is None or gap < engste_fehler[0]:
            engste_fehler = (gap, Kp, k, z_min, beta)
P("      engster Fehlschlag: Abstand %.6f vom Fenster bei K_perp=%d, k=%d (z_min=%d, beta=%s)"
  % (engste_fehler[0], engste_fehler[1], engste_fehler[2], engste_fehler[3], mp.nstr(engste_fehler[4], 12)))
assert engste_fehler[0] > mp.mpf('0.001'), "P4c FEHLGESCHLAGEN: Margin zu klein"
P("   -> P4 ERFUELLT: die gekoppelte Kette ist LEER; die Bestandsraten {1,2} tragen")
P("      die Meridian-Schliessung nur OHNE Hintergrundphase")

# ---------------------------------------------------------------------------
# P5: Bilanz
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P5  Bilanz: Urteil ueber die Faserphasen-Alternative")
P("-" * 78)
P("   1. Die Hopf-Holonomie um den Meridian ist exakt Theta_H = 2*pi*sin^2(chi)")
P("      (Euler-1; x2 unter Doppelnormalisierung) - hergeleitet, nicht Bestand.")
P("   2. Am dokumentierten Ausgang: Theta_H = 2*pi*beta^2 = %s rad - weder" % mp.nstr(ThH1, 12))
P("      kongruent 0 noch pi (mod 2*pi), auch nicht tau_0; die gekoppelte Schliessung")
P("      K_perp*r + beta^2 ∈ Z verletzt um 0.3019 (beide Bestandsraten).")
P("   3. Reine Hintergrund-Schliessung: Beta-Kandidaten {0, 1/2, 1/sqrt(2), sqrt(3)/2, 1}")
P("      - keiner im Fenster (exakt); die Auswahlgrenze 1/sqrt(2) ist der einzige")
P("      Degenerationspunkt (Theta_H kongruent pi) und liegt 0.157 ueber dem Fenster.")
P("   4. Selbstkonsistente gekoppelte Kette (k790-Filter, beide Bestandsraten): LEER.")
P("      Roh-Fenstermitglieder (z. B. K_perp=2, k=18, z=10) scheitern an der")
P("      z-Minimalitaet - sie liegen an nicht-minimalen Gitterpunkten.")
P("   5. Urteil: die Faserphasen-Alternative ist WIDERLEGT (unter Bestand + Fenster).")
P("      Die Abkopplung der Hintergrund-Faserphase vom Meridian ist nicht eine freie")
P("      Wahl, sondern vom Fenster + dokumentiertem Ausgang ERZWUNGEN; sie war bisher")
P("      implizit in k785 Q1 (Schliessbedingung ohne Hintergrundterm) und ist damit")
P("      EXPLIZIT. Die Meridianrate ist wand-intern (k790 P2 verschärft: nicht nur")
P("      getragen auf dem Schlauch, der Hintergrund KANN sie nicht tragen).")
P("      Rest-Struktur der Wandkette (nach k791): erzwungene Monodromie-Struktur +")
P("      minimale Varianz (K_perp != 0) + ausgangsinvariante Rate {1,2} + Abkopplung")
P("      der Hintergrundphase (jetzt explizit + erzwungen) + Traeger-Lesart + Bit H540.")
P("")
P("ALLE KONTROLLEN BESTANDEN (P0-P5) - die Faserphasen-Alternative fuer K_perp ist")
P("ausgewaschen; die Wandkette haelt den neuen Angriff.")

with open('run/k791_out.txt', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(out) + '\n')
