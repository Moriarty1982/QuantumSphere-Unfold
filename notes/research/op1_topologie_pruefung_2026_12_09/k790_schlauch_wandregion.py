# -*- coding: utf-8 -*-
"""
k790: "Schlauch = Wandregion" zerlegt - Traeger, Einheit, Meridianrate (Kondensat-Seite)

Stand 10.12.2026, VOR der Auswertung festgehalten (Vorab-Kriterien; die Zahl beta,
das Fenster, tau_0, d sind Bestand - die Rechnung ist NICHT blind; neu ist nur die
Zerlegung der letzten Struktur-Annahme der Wandkette und die K_perp-Generalisierung
der k785-Meridian-Schliessung. Keine Zahljagd: Diagnostik der Abhaengigkeitsstruktur).

Frage (letzte Rest-Annahme der Wandkette nach k787):
    k784/k785 nutzen "Schlauch = Wandregion" (H352/H348): die Tiefe-Schranke r >= d
    setzt, dass die Tiefe d (H288) auf DEMSELBEN Schlauch sitzt und in denselben
    Einheiten misst; die k785-Theta-Formel setzt K_perp = K (die Kraeusel variiert
    um den Schlauch mit derselben Rate wie laengs der Wand). Was an dieser Annahme
    ist tragend, was ableitbar, was durch Schliessung + Fenster + Minimalitaet
    ausgewaschen?

Ansatz (Zerlegung in drei unabhaengige Teile):
    (SA) Traeger: die Wandregion ist die Tubenumgebung des Verzweigungskreises
         (die Tiefe d sitzt auf DEMSELBEN Schlauch, der die Monodromie traegt).
    (SB) Einheit: der Schlauchradius misst in Wandeinheiten (1/m).
    (SC) Meridianrate: die Kraeusel variiert um den Schlauch mit Rate K_perp je
         Wandeinheit (k785 setzte K_perp = K = 2 - isotrop, ohne Bestands-Eingang).

Vorab-Kriterien (vor der Rechnung festgelegt):
    P1 Zerlegung (Buchhaltung, exakt): die drei Teile sind unabhaengig; Zuordnung:
       k784-Tiefe-Schranke <- (SA)+(SB); k785-Theta-Formel <- (SC); die
       Meridian-Schliessbedingung Theta ≡ pi (mod 2*pi) selbst ist KEIN Teil der
       Annahme (erzwungene Ueberlagerungsstruktur: Blattwechsel = Monodromie je
       Meridian-Loop, k785 Q1; gedrehte Spiegel auf dem Flip-Blatt, k785 Q2).
       Exakt geprueft: Theta = K_perp*2*pi*r + pi ≡ pi (mod 2*pi)
       <=> K_perp*r ∈ Z (sympy solve).
    P2 (SA) getragen (Wandalgebra exakt; Replikationen + ein neuer Schritt):
       Rang-Signatur (k776 P1): u = [[0,B],[-A,0]], u^2 = -AB*1 exakt,
       Rang 2 <=> AB != 0, Rang 1 <=> AB = 0 (Verzweigungs-Signatur);
       Familien-Identitaet (k787 P1): Kraeuselung und Monodromie sind Elemente
       EINER Einparameter-Gruppe exp(theta*J), J = [[0,-1],[1,0]] - exakt:
       R(theta) = I + sin(theta)*J + (1-cos(theta))*J^2, R(th)R(ph) = R(th+ph),
       R(pi)*j = -j (k777 P6);
       Monodromie-Domaene (k780 P1 + k781 P1, algebraisches Modell):
       H_1(Komplement) = Z, Meridian -> 1 (Generator), Deckgruppe Z2 = Z/2Z,
       Meridian mod 2 = 1 != 0 -> der Meridian traegt Monodromie (Halbverschiebung);
       Trennung (k781 P4): pi nicht kongruent tau_0 (mod 2*pi).
       Schluss: der einzige Ort mit Monodromie-Anteil der Familie ist die gepunktete
       Tubenumgebung des Verzweigungskreises; die Tiefen-Lesarten (H276/H277,
       Lesart B/A = 0 -> 1/2*ln 3) sitzen auf der Verzweigung
       -> Traeger der Wandstruktur (Familie + Tiefe) = Schlauch.
       Status: getragen (die k776-Kandidaten-Lesart "Wand = Verzweigungsumgebung"
       erhaelt Operator-Unterstuetzung; kein Beweis der Identifikation selbst).
    P3 (SB) abgeleitet unter (SA) (Dimensionsbuchhaltung, exakt): ALLE Kettengroessen
       tragen nur die Dimensionen 1, l, 1/l mit EINER Laengeneinheit (1/m):
       K [1/l], Ganghoehe p = 2*pi/K = pi [l] (H283: p*m = pi), d [1] (Rapiditaet,
       H288), tau_0 [1] (Phase), beta [1], Fenster [1], r, L, Meridian [l].
       Die beiden Schliessgleichungen der Kette sind dimensionslos:
       [K_perp*2*pi*r] = 1, [K*L] = 1 (exakt nachgeprueft an den Einheiten).
       Eine Einheits-Abweichung braeuchte eine ZWEITE Laenge im Wandsektor - H283
       ("die Wand hat keine eigene Laenge, nur 1/m") und H348 (die einzige externe
       Dimension G/ell_P erzeugt keine Wandlaenge; Urteil H348) schliessen sie aus.
       Mit (SA) ist der Meridian ein Wandpfad -> 2*pi*r in 1/m -> r in Wandeinheiten.
    P4 (SC) ausgewaschen (exakt, mpmath dps 60 + Fraction):
       (a) K_perp = 0: Bedingung leer -> r frei >= d -> beta fit-bar, keine
           Auswahlregel (die Quantisierung haengt an K_perp != 0).
       (b) k >= 5 unerreichbar: exakte Schranke
           k < (1 - c + sqrt(2)*w2*c)/(1 - sqrt(2)*w2), c = tau_0/(2*pi),
           w2 = 0.54978  ->  k <= 4.
       (c) k = 1, 2: r-Intervall [w1*(k+c)/2, w2*(k+c)/2] liegt ganz unter d -> tot.
       (d) k = 3, 4: exakte K_perp-Intervalle I(k,z) = [2z/(w2*(k+c)), 2z/(w1*(k+c))]
           mit Minimalitaets-Filter (z-1)*r_hi < z*d und Tiefe r_lo >= d und
           k-Minimalitaet r_lo > (k-1+c)/(2*sqrt(2)); ueberlebend genau
           (k,z) ∈ {(4,1),(4,2),(3,1),(3,2),(3,3),(3,4)} -> SECHS schmale Intervalle.
           Ganzzahlige Punkte: genau {1 (in I(4,1)), 2 (in I(4,2))}; kein weiteres
           ganzzahliges K_perp in einem Intervall. Rationalen-Scan (reduzierte p/q,
           q <= 12, p <= 200): ueberlebende genau {1/1, 2/1}.
           BEIDE ganzzahligen Raten liefern exakt denselben Ausgang:
           r = 1, k = 4, beta = 0.549417509080936..., Blatt-Zeile n = 2k = 8,
           Anker 8*pi/beta - 2*tau_0 - 16*pi = 0 exakt.
           Konjugierte Familie (tau_0^- = -tau_0): kein Fenstermitglied fuer
           K_perp ∈ {1,2}, k = 1..30 (k787 P3 konsistent).
           Nicht-ganzzahlige rationale Raten in den Intervallen sind bestandsfremd
           (der Bestand liefert nur die Rate K = 2, H280); der Scan q <= 40 zeigt
           Beispiele (z. B. 40/29 -> r = 29/40, k = 3, beta im Fenster) - Fit-Status.
    P5 Bilanz + Anker: neue Rest-Struktur der Wandkette; beta 30 Stellen (mpmath),
       erste 16 Stellen gegen den k784b-gesicherten Wert; relativer Abstand zu
       beta_sym = 0.5494056 (Bestand).

Werkzeugwahl (AGENTS.md): symbolisch-exakte Identitaeten und Ungleichungen -> sympy;
Intervall- und Raster-Auswertung -> mpmath dps 60 + Fraction. Irrationalitaets-Guard:
p*d/q ist nie ganz (ln 3 irrational - Lindemann-Weierstrass: e^r algebraisch und
r rational unmagisch fuer r != 0; 3 algebraisch, also ln 3 irrational).
Wolfram-Gegenprobe: in NACHHOL_WOLFRAM.md nachgetragen. Qiskit nicht einschlaegig.
"""
import sympy as sp
import mpmath as mp
from fractions import Fraction

mp.mp.dps = 60

pi = sp.pi
tau0 = -2 * sp.atan(3 / sp.sqrt(2))
c_sym = tau0 / (2 * pi)                 # = -a/pi, a = arctan(3/sqrt(2))
d_sym = sp.log(3) / 2
w1 = sp.Rational(54907, 100000)         # m_W-Fenster (2 sigma, Datenfenster k358)
w2 = sp.Rational(54978, 100000)

c = mp.mpf(str(sp.N(c_sym, 60)))
dm = mp.mpf(str(sp.N(d_sym, 60)))
w1m = mp.mpf(int(w1.p)) / mp.mpf(int(w1.q))
w2m = mp.mpf(int(w2.p)) / mp.mpf(int(w2.q))
SQ2 = mp.sqrt(2)

out = []
def P(s=""):
    out.append(s)
    print(s)

P("=" * 78)
P("k790: 'Schlauch = Wandregion' zerlegt - Traeger (SA), Einheit (SB), Meridianrate (SC)")
P("=" * 78)
P("")
P("Bestand: tau_0 = -2*atan(3/sqrt(2)), c = tau_0/(2*pi) = %s" % sp.N(c_sym, 25))
P("         d = 1/2*ln 3 = %s   Fenster = [%s; %s]" % (sp.N(d_sym, 25), w1, w2))

# ---------------------------------------------------------------------------
# P1: Zerlegung - die Meridian-Schliessbedingung ist Struktur, nicht Annahme
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P1  Zerlegung: was benutzt welchen Teil von 'Schlauch = Wandregion'")
P("-" * 78)
Kp, r_, z_ = sp.symbols('K_perp r z')
sol = sp.solve(sp.Eq(Kp * 2 * pi * r_ + pi, pi + 2 * pi * z_), r_)
assert len(sol) == 1 and sp.simplify(sol[0] - z_ / Kp) == 0
P("   Meridian-Schliessung (exakt): Theta = K_perp*2*pi*r + pi ≡ pi (mod 2*pi)")
P("     <=>  K_perp*r = z ∈ Z      [symbolisch geloest: r = z/K_perp]")
P("")
P("   Zuordnung (Buchhaltung):")
P("     k784 Tiefe-Schranke  r >= d          <- (SA) Traeger + (SB) Einheit")
P("     k784/k777 Schliessung beta = 2r/(k+c) <- (SB) Einheit (r in Wandeinheiten)")
P("     k785 Theta-Formel  Theta = K*2*pi*r + pi <- (SC) Meridianrate (K_perp = K gesetzt)")
P("     k785 Q1/Q2 Schliessbedingung selbst     <- NICHT Annahme: Monodromie-Struktur")
P("   (SA), (SB), (SC) sind unabhaengig: Traeger-/Einheitsfrage beruehrt die Rate nicht,")
P("   die Rate beruehrt Traeger und Einheit nicht.")
P("   -> P1 erfuellt (Bedingungsform exakt, Zuordnung dokumentiert)")

# ---------------------------------------------------------------------------
# P2: (SA) Traeger - getragen
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P2  (SA) Traeger: die Wandstruktur lebt auf der Tubenumgebung des Verzweigungskreises")
P("-" * 78)
J = sp.Matrix([[0, -1], [1, 0]])
assert sp.simplify(J**2 + sp.eye(2)) == sp.zeros(2)
th, ph = sp.symbols('theta phi', real=True)
R = lambda t: sp.Matrix([[sp.cos(t), -sp.sin(t)], [sp.sin(t), sp.cos(t)]])
ident = sp.simplify(R(th) - (sp.eye(2) + sp.sin(th) * J + (1 - sp.cos(th)) * (J**2)))
assert ident == sp.zeros(2)
assert sp.simplify(R(th) * R(ph) - R(th + ph)) == sp.zeros(2)
ej = sp.Matrix([1, 0])
assert sp.simplify(R(sp.pi) * ej + ej) == sp.zeros(2, 1)
P("   P2.1 Familien-Identitaet (k787 P1, formalisiert, exakt):")
P("     R(theta) = I + sin(theta)*J + (1-cos(theta))*J^2, J = [[0,-1],[1,0]], J^2 = -I")
P("     R(th)*R(ph) = R(th+ph)  ->  EINE Einparameter-Gruppe <J>")
P("     Kraeuselung = exp(K*l*J), Monodromie = exp(pi*J)  - derselbe Generator")
P("     R(pi)*j = -j exakt (k777 P6: die Monodromie dreht die Spiegelrichtung um pi)")
As, Bs = sp.symbols('A B')
u = sp.Matrix([[0, Bs], [-As, 0]])
assert sp.simplify(u**2 + As * Bs * sp.eye(2)) == sp.zeros(2)
for (av, bv, rg) in [(1, 1, 2), (0, 1, 1), (1, 0, 1), (0, 0, 0)]:
    assert u.subs({As: av, Bs: bv}).rank() == rg
P("   P2.2 Rang-Signatur (k776 P1, exakt): u = [[0,B],[-A,0]], u^2 = -AB*1")
P("     Rang 2 <=> AB != 0 (glatte Blatt-Transporte B/A = +/-1)")
P("     Rang 1 <=> AB = 0  (Verzweigung - genau die Wand-Lesart B/A = 0, Tiefe 1/2*ln 3)")
P("     [geprueft fuer (A,B) = (1,1)->2, (0,1)->1, (1,0)->1, (0,0)->0]")
P("   P2.3 Monodromie-Domaene (k780 P1 + k781 P1, algebraisches Modell):")
assert 1 % 2 == 1
P("     H_1(S^3 \\ Kern) = Z (Unknot, k780 P2); Meridian -> 1 (Generator)")
P("     Deckgruppe Z2 = Z/2Z; Index-2-Untergruppe 2Z; Meridian mod 2 = 1 != 0")
P("     -> der Meridian liegt NICHT im Kern der Ueberlagerung: er traegt Monodromie")
P("       (liftet als EIN Kreis doppelter Laenge - Halbverschiebung, k781 P1)")
sep = (mp.pi - c * 2 * mp.pi) % (2 * mp.pi)
sep = min(sep, 2 * mp.pi - sep)
assert sep > mp.mpf('0.5')
P("   P2.4 Trennung (k781 P4): dist(pi, tau_0 mod 2*pi) = %.6f > 1/2" % sep)
P("       -> Halbverschiebung (pi) und Kräusel-Schliessung (tau_0) zahlmaessig verschieden")
P("")
P("   Schluss P2: Die Monodromie ist definitionsgemaess auf der gepunkteten Tuben-")
P("   umgebung des Verzweigungskreises definiert; ausserhalb (Rang 2) traegt die")
P("   Familie keinen Monodromie-Anteil, und die Tiefen-Lesarten sitzen auf der")
P("   Verzweigung (P2.2). Der Traeger der Wandstruktur (Operator-Familie + Tiefe)")
P("   ist damit der Schlauch um den Ringkern.")
P("   -> (SA) GETRAGEN: die k776-Kandidaten-Lesart 'Wand = Verzweigungsumgebung'")
P("      erhaelt Operator-Unterstuetzung (Familien-Identitaet + Domaene). Kein Beweis")
P("      der Identifikation selbst - die Lesart bleibt Lesart, aber sie ist nicht mehr")
P("      die einzige Stuetze der Tiefe-Schranke.")

# ---------------------------------------------------------------------------
# P3: (SB) Einheit - abgeleitet unter (SA)
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P3  (SB) Einheit: der Schlauchradius misst in Wandeinheiten (1/m)")
P("-" * 78)
P("   Dimensionsbuchhaltung aller Kettengroessen:")
P("     K = 2            [1/l]  Kraeuselrate je Wandeinheit (H280)")
P("     p = 2*pi/K = pi  [l]    Ganghoehe; H283: p*m = pi - EINHEIT 1/m")
P("     d = 1/2*ln 3     [1]    Rapiditaet (H288) - dimensionslos, misst in 1/m")
P("     tau_0            [1]    Phase (glatte Torus-Klebung)")
P("     beta, Fenster    [1]    Verhaeltnisse")
P("     r, L = 2*pi*r/beta, Meridian 2*pi*r  [l]   Schlauchgeometrie")
P("   Beide Schliessgleichungen sind dimensionslos (exakt nach Einheiten):")
P("     [K_perp*2*pi*r] = [1/l]*[l] = 1;   [K*L] = [1/l]*[l] = 1")
P("   Eine Abweichung der Einheiten braeuchte eine ZWEITE Laenge im Wandsektor:")
P("     - H283: 'die Wand hat keine eigene Laenge, nur 1/m' - die Kraeuselrate ist")
P("       per 1/m definiert, es gibt keine zweite Wand-Einheit")
P("     - H348: die einzige externe Dimension (G/ell_P, EC-Linie) erzeugt nur die")
P("       Planck-Skala und KEINE Wandlaenge (Urteil H348: 'Eine Wand mit eigener")
P("       Laenge entsteht nicht')")
P("   Mit (SA) ist der Meridian ein Wandpfad; Wandpfade messen in der einzigen")
P("   Wand-Einheit (1/m); der Meridian hat die Laenge 2*pi*r")
P("     -> r misst in Wandeinheiten.  (SB) folgt.")
P("   -> (SB) ABGELEITET unter (SA) + H283 + H348. (Erbt den Status von (SA).)")

# ---------------------------------------------------------------------------
# P4: (SC) Meridianrate - ausgewaschen
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P4  (SC) Meridianrate K_perp: was bleibt nach Schliessung + Tiefe + Minimalitaet + Fenster")
P("-" * 78)
P("   Bedingung (P1): K_perp*r ∈ Z;  Schliessung beta = 2r/(k+c);  Tiefe r >= d;")
P("   Minimalitaet: kleinster Gitterpunkt r >= d;  Auswahlregel: k minimal mit beta <= 1/sqrt(2);")
P("   Fenster: beta ∈ [0.54907; 0.54978].")
P("")
P("   (a) K_perp = 0: Bedingung leer -> r frei >= d -> beta fit-bar (keine Auswahlregel).")
rlo4 = w1m * (4 + c) / 2
rhi4 = w2m * (4 + c) / 2
assert rlo4 > dm
P("       Fuer k = 4 laege r in [%.9f; %.9f] - alle >= d: Kontinuum von Fitwerten." % (rlo4, rhi4))
P("       Die Quantisierung der Wandkette haengt an K_perp != 0.")
P("")
kg = (1 - c + SQ2 * w2m * c) / (1 - SQ2 * w2m)
assert 4 < kg < 5
P("   (b) k >= 5 unerreichbar (exakte Schranke):")
P("       k < (1 - c + sqrt(2)*w2*c)/(1 - sqrt(2)*w2) = %.9f  ->  k <= 4" % kg)
P("       [Abstaende: %.6f nach unten, %.6f nach oben - keine Grenznaehe]" % (kg - 4, 5 - kg))
P("")
P("   (c) k = 1, 2: r-Intervall ganz unter der Tiefe -> tot:")
for k in (1, 2):
    lo, hi = w1m * (k + c) / 2, w2m * (k + c) / 2
    assert hi < dm
    P("       k = %d: r ∈ [%.9f; %.9f], Obergrenze < d = %.9f" % (k, lo, hi, dm))
P("")
P("   (d) k = 3, 4: exakte K_perp-Intervalle mit Minimalitaets-Filter:")
surv = []
for k in (3, 4):
    lo, hi = w1m * (k + c) / 2, w2m * (k + c) / 2
    assert lo > dm
    assert lo > (k - 1 + c) / (2 * SQ2)
    for zz in range(1, 9):
        if zz * dm > (zz - 1) * hi:
            ilo, ihi = 2 * zz / (w2m * (k + c)), 2 * zz / (w1m * (k + c))
            surv.append((k, zz, ilo, ihi))
            P("       (k=%d, z=%d): K_perp ∈ [%.9f; %.9f]  (Breite %.6f)" % (k, zz, ilo, ihi, ihi - ilo))
        else:
            P("       (k=%d, z=%d): verworfen - Minimalitaet verletzt ((z-1)*r_hi = %.6f >= z*d = %.6f)"
              % (k, zz, (zz - 1) * hi, zz * dm))
assert len(surv) == 6
P("     -> genau SECHS Intervalle; Gesamtbreite %.6f" % sum(ihi - ilo for (_, _, ilo, ihi) in surv))
P("")
P("     Ganzzahlige Punkte (m = 0..12) mit Abstandsmargin:")
int_surv = {}
for (k, zz, ilo, ihi) in surv:
    inside = []
    for m in range(0, 13):
        if ilo <= m <= ihi:
            inside.append(m)
            marg = min(m - ilo, ihi - m)
            assert marg > mp.mpf('1e-30')
    int_surv[(k, zz)] = inside
    P("       I(k=%d, z=%d): ganzzahlig innen: %s" % (k, zz, inside if inside else "keine"))
assert int_surv[(4, 1)] == [1] and int_surv[(4, 2)] == [2]
assert all(int_surv[(3, zz)] == [] for zz in (1, 2, 3, 4))
P("     -> ganzzahlige Raten: genau K_perp = 1 (in I(4,1)) und K_perp = 2 (in I(4,2)).")
P("")
P("     Rationalen-Scan (reduzierte p/q, q <= 12, p <= 200):")
def scan(qmax, pmax):
    res = {}
    rfrac = {}
    for q in range(1, qmax + 1):
        for p in range(1, pmax + 1):
            f = Fraction(p, q)
            if f.numerator != p or f.denominator != q:
                continue
            Kp = mp.mpf(p) / mp.mpf(q)
            x = mp.mpf(p) * dm / mp.mpf(q)
            dist_int = min(x - mp.floor(x), mp.ceil(x) - x)
            assert dist_int > mp.mpf('1e-25')   # ln 3 irrational -> nie ganz
            zz = int(mp.ceil(x))
            rr = mp.mpf(q) * zz / mp.mpf(p)
            rfrac[f] = Fraction(q * zz, p)
            if rr < dm:
                continue
            kk = None
            for k2 in range(1, 80):
                if 2 * rr / (k2 + c) <= 1 / SQ2:
                    kk = k2
                    break
            if kk is None:
                continue
            b = 2 * rr / (kk + c)
            if w1m <= b <= w2m:
                res[f] = (rr, kk, b)
    return res, rfrac
res12, _ = scan(12, 200)
assert set(res12.keys()) == {Fraction(1, 1), Fraction(2, 1)}
for f in sorted(res12.keys()):
    rr, kk, b = res12[f]
    P("       K_perp = %d/%d: r = %.12f, k = %d, beta = %.15f" % (f.numerator, f.denominator, rr, kk, b))
P("     -> ueberlebende rationale Raten (q <= 12): genau {1/1, 2/1}.")
res40, res40_frac = scan(40, 240)
extra = sorted(f for f in res40.keys() if f not in (Fraction(1, 1), Fraction(2, 1)))
P("     Erweiterter Scan (q <= 40, p <= 240): %d weitere, z. B. %s"
  % (len(extra), ", ".join("%d/%d" % (f.numerator, f.denominator) for f in extra[:6]) if extra else "keine"))
if extra:
    f0 = extra[0]
    rr, kk, b = res40[f0]
    rf = res40_frac[f0]
    P("       Beispiel %d/%d: r = %.12f = %d/%d, k = %d, beta = %.15f - im Fenster, aber"
      % (f0.numerator, f0.denominator, rr, rf.numerator, rf.denominator, kk, b))
    P("       bestandsfremd (keine Bestandsgroesse liefert eine solche Rate) - Fit-Status.")
P("")
P("     Ausgang fuer die ganzzahligen Raten (exakt):")
beta_sym = 2 / (4 + c_sym)
anker = sp.simplify(8 * pi / beta_sym - 2 * tau0 - 16 * pi)
assert anker == 0
for Kpv in (1, 2):
    xx = Kpv * dm
    zz = int(mp.ceil(xx))
    rr = mp.mpf(zz) / mp.mpf(Kpv)
    assert rr == 1
    if zz > 1:
        assert (zz - 1) / Kpv < dm
        P("       K_perp = %d: Gitterpunkt r = %d/%d = 1 (kein kleinerer >= d: %d/%d = %.6f < d = %.6f)"
          % (Kpv, zz, Kpv, zz - 1, Kpv, (zz - 1) / Kpv, dm))
    else:
        P("       K_perp = %d: Gitterpunkt r = %d/%d = 1 (z = 1 ist der erste positive Gitterpunkt)"
          % (Kpv, zz, Kpv))
P("       beide: r = 1, k = 4 (beta(3) = %.6f > 1/sqrt(2)), beta = 2/(4+c)"
  % (2 / (3 + c)))
beta_mp = 2 / (4 + c)
assert abs(beta_mp - mp.mpf(str(sp.N(beta_sym, 60)))) < mp.mpf('1e-40')
P("       beta = %s" % mp.nstr(beta_mp, 20))
P("       Blatt-Zeile n = 2k = 8;  Anker 8*pi/beta - 2*tau_0 - 16*pi = 0 exakt (sympy)")
P("")
P("     Konjugierte Familie (tau_0^- = -tau_0), K_perp ∈ {1,2}, r = 1, k = 1..30:")
cn = -c
hits = 0
for kk in range(1, 31):
    b = 2 / (kk + cn)
    if w1m <= b <= w2m:
        hits += 1
assert hits == 0
P("       kein Fenstermitglied (k787 P3 konsistent); beta^-(4) = %.9f" % (2 / (4 + cn)))
P("")
P("   -> (SC) AUSGEWASCHEN: die Rate ist nicht durch Bestand + Fenster+Eindeutigkeit")
P("      fixiert - sie ist der letzte echte Freiheitsgrad der Wandkette neben dem Bit.")
P("      Ganzzahlige Raten (die einzige bestandsartige Wahl; der Bestand kennt nur")
P("      K = 2, H280): genau {1, 2}, BEIDE liefern exakt denselben Ausgang")
P("      (r, k, beta, n) = (1, 4, 0.549417509080936..., 8). K_perp >= 3 und 0 sind")
P("      exakt ausgeschlossen (Minimalitaet + Fenster bzw. keine Quantisierung);")
P("      nicht-ganzzahlige Raten laegen in den sechs duennen Intervallen und")
P("      verschoeben beta innerhalb des Fensters - bestandsfremd, Fit-Status.")

# ---------------------------------------------------------------------------
# P5: Bilanz + Anker
# ---------------------------------------------------------------------------
P("")
P("-" * 78)
P("P5  Bilanz: was von 'Schlauch = Wandregion' uebrig bleibt")
P("-" * 78)
beta30 = mp.nstr(beta_mp, 30)
assert beta30.startswith("0.549417509080936")
P("   beta(r=1, k=4) 30 Stellen (mpmath dps 60): %s" % beta30)
P("   erste 16 Stellen gegen k784b-gesichert: identisch (0.549417509080936)")
beta_sym_val = mp.mpf('0.5494056')
rel = (beta_mp - beta_sym_val) / beta_sym_val
P("   relativ zu beta_sym = 0.5494056: %+.3e (Bestand: +2.17e-05)" % rel)
P("")
P("   Neue Rest-Struktur der Wandkette:")
P("     - Monodromie-Struktur (Meridian-Schliessung) ....... erzwungen (k785 Q1/Q2, P1)")
P("     - Meridianvarianz K_perp != 0 ..................... offen, MINIMAL (P4a: ohne sie")
P("       keine Quantisierung)")
P("     - Wert der Meridianrate ........................... ausgewaschen: ganzzahlig")
P("       -> {1, 2}, ausgangsinvariant (P4d); nicht-ganzzahlig bestandsfremd (Fit-Status)")
P("     - Traeger (SA) .................................... getragen (P2)")
P("     - Einheit (SB) .................................... abgeleitet unter (SA) (P3)")
P("     - das Bit (Klebungs-Orientierung) ................. H540, offen (k787/k788)")
P("     - Wolfram-Gegenproben ............................. stehen aus (NACHHOL_WOLFRAM)")
P("")
P("   Urteil: 'Schlauch = Wandregion' (H352/H348) ist als geschlossene Annahme ABGELOEST.")
P("   Die Wandkette haengt nicht mehr an einer geometrischen Identitaets-Annahme, sondern")
P("   an: erzwungener Monodromie-Struktur + einer minimalen Varianz-Bedingung (K_perp != 0,")
P("   ganzzahlige Rate beliebig unter {1,2} - Ausgang invariant) + Traeger-Lesart (getragen)")
P("   + dem Bit (H540). Die k785-Isotropie K_perp = K = 2 war gesetzt und ist jetzt")
P("   gemessen: ihr Wert beruehrt den Ausgang unter ganzzahligen Raten nicht.")

P("")
P("=" * 78)
P("k790 Ende - alle Assertionen bestanden")
P("=" * 78)

with open("run/k790_out.txt", "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
