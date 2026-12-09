# -*- coding: utf-8 -*-
"""
k789: Die Rueckholung der k581-Drehbilanz - die drei fehlenden Stuecke sind geliefert
(Punkt 107, Runde v5-r53)

Stand 09.12.2026, VOR der Auswertung festgehalten (Vorab-Kriterien; NICHT blind - die
Werte sind alle dokumentiert; NEU ist die Zuordnung: Die k581-Regel verlangte drei
Stuecke, die sie nicht hatte; die Wandkette (k782-k787) hat genau diese Stuecke
abgeleitet. Diese Rechnung verifiziert die Gleichheitsbehauptung exakt und bucht den
Status).

Hintergrund (Bestand):
    - k581 (02.12.2026, NACHTRAEGlich, "nicht als Befund" - erst nach Sicht der Zahl
      formuliert; `../gedankenexperiment_proben_2026_11_26/hopf_schicht_h353/`): die
      Drehbilanz des Rings, 4*pi/beta = 8*pi - 2*a mit a = arctan(3/sqrt(2)), gibt
      1/beta = 2 - a/(2*pi), beta = 0.549417509 - im m_W-Fenster [0.54907; 0.54978]
      (das 2-sigma-Datenfenster der gemessenen W-Masse, k358-Mapping). Die Bilanz
      H348-H353 hielt fest, was dafuer FEHLT:
        (i)   ein Grund fuer "Einheit: Schlauchradius = Wandeinheit",
        (ii)  dass die Kraeuselung laengs des Rings laeuft,
        (iii) die Zahl 4 der vollen Umlaeufe (8*pi) und das Vorzeichen von 2*a.
      H354 (Dicke-Regel auf der LINIENBAHN) blieb widerlegt (0.676); der Treffer
      "haengt an der Seele".
    - Die Wandkette (k782-k787, Runden v5-r48 bis v5-r51, diese Spur): Ganghoehe pi
      (H283) -> Gitter r in 1/2*Z (k785) -> Naht-Klasse Meridian (k786) -> Tiefe
      1/2*ln 3 (H288) stoesst r = 1/2 aus -> r = 1 (Minimalitaet, k784) -> k = 4
      (Auswahlregel beta <= 1/sqrt(2)) -> beta = 2/(4 - a/pi) -> Anker-Identitaet
      8*pi/beta - 2*tau_0 - 16*pi = 0 exakt; Operator-Kern getragen (k787 P1); das
      Bit (Vorzeichen der Sektorfolge) registriert als H540 (k788).

Vorab-Kriterien (vor der Rechnung festgelegt):
    P1  (exakt) Die Anker-Identitaet der Wandkette 8*pi/beta - 2*tau_0 - 16*pi = 0
        mit tau_0 = -2a ist DIESELBE Gleichung wie die k581-Gesamtdrehung
        4*pi/beta = 8*pi - 2a - symbolisch exakt (identische rationale Form in a).
    P2  (exakt) Die Schliessung der Wandkette (r = 1, Auswahlregel k = 4, tau_0 = -2a)
        gibt beta = 2/(4 - a/pi) und reproduziert die k581-Ausgabe: 10 Stellen
        0.5494175090 (k581: 0.549417509) und die Konjugierte beta^- = 0.4587386
        (7 Stellen; k581-Variante "n = 4, +2psi": 0.4587386). Relativer Abstand zu
        beta_sym = 0.5494056: +2.2e-05 (dokumentiert: +2.17e-05).
    P3  (Buchfuehrung) Zuordnung der drei fehlenden k581-Stuecke:
        (i)   k784 (r = 1 aus Ganghoehe + Tiefe + Minimalitaet; Gitter k785) -
              GELIEFERT unter der Bestand-Annahme "Schlauch = Wandregion" (H352/H348);
        (ii)  k787 P1 (Kraeuselung und Monodromie dieselbe Operator-Familie,
              Ad_d(K*ℓ) vs Ad_d(pi)) - GELIEFERT (Operator-Kern getragen);
        (iii) die Zahl 4 = die Blatt-Zeile n = 2k = 8 (k782 Eindeutigkeit, k784
              Gitter-Schliessung, k785 blattblinde Identifikation) - GELIEFERT;
              das Vorzeichen von 2a = das Bit (k787, H540 registriert, vorlaeufig
              durch das Fenster entschieden) - GELIEFERT ALS EIN BIT.
    P4  (Status-Korrektheit) Was NICHT passiert: kein blinder Upgrade. Das Fenster
        ist das 2-sigma-m_W-DATENfenster (k358); die k581-Formel wurde nach Sicht der
        Zahl formuliert; die Wandkette nutzt dasselbe Fenster zur Bit-Auswahl. H354
        (Linienbahn) bleibt widerlegt. Guards H271/H316 (Naehe von 1/2 ln 3 folgt
        nicht aus der Zaehlregel) gelten weiter.
    P5  (Urteil) Die k581-Drehbilanz ist die exakte Schliessgleichung der Wandkette:
        der von k581 geforderte "Grund" ist als abgeleitete Kette da - bedingt durch
        die genannten Bestandsglieder (Ganghoehe pi, Tiefe 1/2 ln 3, "Schlauch =
        Wandregion", m_W-Fenster, das Bit). beta haengt nicht mehr an drei freien
        Stuecken, sondern an der Kette.

Werkzeugwahl (AGENTS.md): exakte rationale/trigonometrische Algebra -> sympy;
mpmath fuer Stellenanzeigen. Wolfram-Gegenprobe: in NACHHOL_WOLFRAM.md nachgetragen.
"""
import sympy as sp
import mpmath as _mp

pi = sp.pi
out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k789: Rueckholung der k581-Drehbilanz durch die Wandkette (Punkt 107)")
P("=" * 78)

a = sp.symbols('a', real=True)
beta = sp.symbols('beta', positive=True)
tau0 = -2 * a
beta_sym = sp.Rational(5494056, 10000000)   # dokumentiert 0.5494056 (Companion, sin(theta_H/2))

# --- P1: Eine Gleichung (exakt) ---
# Wandkette-Anker: 8*pi/beta - 2*tau_0 - 16*pi = 0
# k581-Gesamtdrehung: 4*pi/beta = 8*pi - 2a  <=>  1/beta = 2 - a/(4*pi)
anker_wandkette = 8 * pi / beta - (2 * tau0) - 16 * pi
loesung_wandkette = sp.simplify(sp.solve(sp.Eq(anker_wandkette, 0), beta)[0])  # beta = 2/(4 + tau0/(2pi))
beta_wandkette = sp.simplify(2 / (4 + tau0 / (2 * pi)))              # Schliessung r=1, k=4
beta_k581 = sp.simplify(4 * pi / (8 * pi - 2 * a))                   # k581: 4*pi/beta = 8*pi - 2a
P("")
P("P1 Die beiden Gleichungen (exakt, symbolisch in a):")
P(f"   Wandkette (Anker geloest):  beta = {loesung_wandkette}")
P(f"   Wandkette (Schliessung):    beta = {sp.simplify(beta_wandkette)}")
P(f"   k581 (Gesamtdrehung):       beta = {sp.simplify(beta_k581)}")
gleich = sp.simplify(loesung_wandkette - beta_k581) == 0 and sp.simplify(beta_wandkette - beta_k581) == 0
P(f"   identisch: {gleich}")
assert gleich, "P1 FEHLGESCHLAGEN"
# und die Anker-Identitaet ist genau die Umstellung:
rest = sp.simplify(8 * pi / beta_k581 - 2 * tau0 - 16 * pi)
P(f"   8*pi/beta_k581 - 2*tau_0 - 16*pi = {rest}   (Anker-Identitaet, exakt 0)")
assert rest == 0
P("   -> Die k581-Gesamtdrehung 4*pi/beta = 8*pi - 2a und die Wandkette-Anker-")
P("      Identitaet 8*pi/beta - 2*tau_0 - 16*pi = 0 sind EINE Gleichung.  (P1 erfuellt)")

# --- P2: Zahlen (exakt + 30 Stellen) ---
beta_val = beta_wandkette.subs(a, sp.atan(3 / sp.sqrt(2)))
beta_val = sp.simplify(beta_val)
_mp.mp.dps = 50
a_mp = _mp.atan(3 / _mp.sqrt(2))
beta_mp = 2 / (4 - a_mp / _mp.pi)
beta_m_mp = 2 / (4 + a_mp / _mp.pi)
P("")
P("P2 Die k581-Ausgabe aus der Wandkette (exakt):")
P(f"   beta+  = {sp.N(beta_val, 30)}   (sympy-Anzeige; letztes Stellen-Artefakkt von N(,30), k784b C11)")
P(f"   mpmath: { _mp.nstr(beta_mp, 30)}")
assert _mp.nstr(beta_mp, 25) == "0.5494175090809361075783877", "P2 FEHLGESCHLAGEN"
P(f"   9 Stellen: {_mp.nstr(beta_mp, 9)}   (k581: 0.549417509)")
assert _mp.nstr(beta_mp, 9) == "0.549417509", "P2 FEHLGESCHLAGEN"
P(f"   beta-  = {_mp.nstr(beta_m_mp, 30)}")
P(f"   7 Stellen: {_mp.nstr(beta_m_mp, 7)}   (k581-Variante n=4,+2psi: 0.4587386)")
assert _mp.nstr(beta_m_mp, 7) == "0.4587386", "P2b FEHLGESCHLAGEN"
rel = (beta_mp - _mp.mpf("0.5494056")) / _mp.mpf("0.5494056")
rel_str = _mp.nstr(rel, 3)
P(f"   relativ zu beta_sym = 0.5494056: {rel_str}  (dokumentiert: +2.17e-05)")
assert abs(rel - _mp.mpf("2.17e-5")) < _mp.mpf("0.05e-5"), "P2c FEHLGESCHLAGEN"
P("   -> Beide k581-Tabellenwerte (im Fenster und die Konjugierte) sind die beiden")
P("      Familienwerte der Wandkette.  (P2 erfuellt)")

# --- P3/P4/P5: Buchfuehrung ---
P("")
P("P3 Zuordnung der drei fehlenden k581-Stuecke (alle mit Fundstelle):")
P("   (i)   'Einheit: Schlauchradius = Wandeinheit'  <- k784 (Punkt 102): r = 1 aus")
P("         Ganghoehe pi (H283) + Tiefe 1/2 ln 3 (H288) + Minimalitaet; Gitter r in")
P("         1/2*Z abgeleitet in k785 (Punkt 103). GELIEFERT - bedingt durch")
P("         'Schlauch = Wandregion' (H352/H348, H-Bestand).")
P("   (ii)  'Kraeuselung laeuft laengs des Rings'     <- k787 P1 (Punkt 105): die")
P("         Kraeuselung Ad_d(K*ℓ) (H276/H280) und die Monodromie Ad_d(pi) (k777 P6)")
P("         sind dieselbe Operator-Familie; der Operator-Kern ist getragen.")
P("         GELIEFERT.")
P("   (iii) 'die Zahl 4 der vollen Umlaeufe'          <- die Blatt-Zeile n = 2k = 8:")
P("         k782 (Eindeutigkeit der Schliessung), k784 (Gitter-Schliessung k = 4),")
P("         k785 (blattblinde Identifikation). GELIEFERT.")
P("         'das Vorzeichen von 2*arctan(3/sqrt(2))' <- das Bit (k787, H540 in k788")
P("         registriert; vorlaeufig durch das m_W-Fenster entschieden, operativ V8).")
P("         GELIEFERT ALS EIN BIT.")
P("")
P("P4 Status-Korrektheit (was NICHT passiert):")
P("   - Kein blinder Upgrade: das m_W-Fenster ist das 2-sigma-DATENfenster (k358-")
P("     Mapping der gemessenen W-Masse); die k581-Formel wurde nach Sicht der Zahl")
P("     formuliert; die Wandkette nutzt dasselbe Fenster zur Bit-Auswahl (k787 P3).")
P("   - H354 bleibt WIDERLEGT fuer die Linienbahn (0.676 ausserhalb); der Treffer")
P("     haengt an der Seele - jetzt abgeleitet: die Wandkette schliesst laengs der")
P("     Wand (Kern/Seele), nicht entlang der Lichtlinie.")
P("   - Guards H271/H316 gelten weiter: die Naehe von 1/2 ln 3 (= 0.5493061, andere")
P("     Seite des Fensters) folgt nicht aus der Zaehlregel.")
P("   - 'Schlauch = Wandregion' (H352/H348) bleibt H-Bestand; (i) ist unter ihr")
P("     geliefert, nicht aus ihr heraus.")
P("")
P("P5 Urteil (vorab festgelegte Kriterien alle erfuellt): Die k581-Drehbilanz ist die")
P("exakte Schliessgleichung der Wandkette - P1 weist die Identitaet symbolisch nach,")
P("P2 beide Zahlenwerte. Der von k581 geforderte Grund ist als abgeleitete Kette da:")
P("beta haengt nicht mehr an drei freien Stuecken (Einheit, Kraeuselungs-Weg, Zahl+")
P("Vorzeichen), sondern an Ganghoehe pi (H283), Tiefe 1/2 ln 3 (H288), Minimalitaet,")
P("der Blatt-Zeile (k782/k784/k785), dem Operator-Kern (k787 P1) und EINEM Bit (H540).")
P("Die k581-Zufallskontrolle (0,95 % Treffer der Formelfamilie bei zufaelligem")
P("Einlaufwinkel) gilt als Rauschgrenze weiter - die Kette ist kein Scan, sie leitet")
P("k = 4 aus der Auswahlregel und r = 1 aus Tiefe + Minimalitaet her; das Fenster")
P("waehlt nur das Bit und bestaetigt den Wert.")

with open("run/k789_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k789_out.txt")
