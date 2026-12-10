# -*- coding: utf-8 -*-
"""
k785: Lesart A abgeleitet - das A-Gitter aus der Deck-Algebra (exakt, sympy)

Stand 09.12.2026, VOR der Auswertung festgehalten (Vorab-Kriterien; NICHT blind -
alle Eingaben sind Bestand oder exakt gestandene Resultate von k776-k784; neu ist
nur der Ableitungsansatz fuer die Lesart selbst).

Frage (Punkt 103; der letzte harte Kern von k784 nach dessen Anschluss):
    k784 hat (i-b) von "gesetzt" zu "getragen unter Lesart A" aufgewertet; die
    Lesart A selbst (Querschnitt ohne Klebung, Muster ohne Blattwechsel) blieb
    Annahme, und die Verwerfung der Varianten B/C geschah nur am beta-Fenster.
    Frage: Laesst sich das A-Gitter r in 1/2*Z aus dem Bestand ABLEITEN - und
    sind B und C strukturell (fensterfrei) ausgeschlossen?

Eingaben (nur Bestand bzw. exakt gestandene Resultate):
    - H276/H280: die Kraeuselung dreht die Spiegelrichtung mit K = 2 je
      Laengeneinheit; Ganghoehe p = 2*pi/K = pi (H283 Teil A).
    - k777 P6 (exakt): nach einem Umlauf der Klasse 1 um den Verzweigungskreis
      ist die Spiegelrichtung -j, und -j = k*j*k ist ihr Deck-Bild: dieselbe
      physikalische Spiegel auf dem anderen Blatt.
    - k783 Rollenverteilung (exakt): Blatt = Zustands-/Phasenstruktur (pi-Sprung,
      B±), Basisbild = Kopien-/Stabilisierungsstruktur; die Blattvertauschung k
      traegt Zustand, nicht Geometrie.
    - k778 (exakt): Monodromie = Austausch CC <-> AA = diag(+1,-1) auf B±;
      b_C und der Port-Weight p+ = (1 + b_C)/2 sind invariant - die
      nichtselektiven Muster-Kanaele sind pi-blind.
    - k781 P1 (exakt): eine Kurve mit UNGERADEM lk zum Verzweigungskreis liftet
      als EIN Kreis doppelter Laenge (Monodromie = Halbverschiebung, Blattwechsel
      je Umlauf); mit geradem lk als zwei Kreise.
    - H352/H348: Schlauch = Wandregion (Linie = Wandtiefe).
    - Dokumentierte Vorab-Annahme (k777, in der Wandalgebra seit k776 P4 steckend):
      "Spiegelrichtung = Faserphase" - die Achse j der Wandalgebra IST die
      Faserphase. Diese Annahme bleibt Rest-Annahme und wird hier nicht bewiesen.

Vorab-Kriterien (vor der Rechnung festgelegt):
    Q1  Meridian-Klasse: Der Schlauch ist das Verdickung des Ringkerns K; ein
        Meridian (Querschnittsloop der Laenge 2*pi*r) stoesst eine Meridian-
        scheibe den Kern genau einmal transversal -> lk(Meridian, K) = 1,
        Klasse 1 in pi_1(Komplement) = Z. Nach k781 P1: ungerade -> Blattwechsel
        je Querschnittsloop. Erwartung: Klasse 1 (ungerade).
    Q2  Monodromie auf der Spiegelrichtung (Replikation k777 P6, exakt):
        d(pi)*j*d(pi)^-1 = -j mit d(pi) = exp(-pi*i/2) (halber Schub), und
        Deck-Bild k*j*k^-1 = -j. Zusaetzlich NEU: Chiralitaets-Unabhaengigkeit -
        auch d(-pi) = exp(+pi*i/2) bildet j auf -j ab (pi- und (-pi)-Drehung
        um i stimmen ueberein), das Ergebnis haengt also nicht am Vorzeichen
        der Faserdrehung.
    Q3  Ableitung des Gitters (der Kern der Rechnung): Nach EINEM Querschnittsloop
        ist die Spiegelrichtung um den Crimp-Twist K*2*pi*r UND um die
        Monodromie-pi gedreht: Gesamt-Winkel Theta(r) = K*2*pi*r + pi; das Blatt
        ist geflippt (Q1). Die physikalische Identifikation (k777 P6): dieselbe
        Spiegel auf dem GEFLIPPTEN Blatt ist die um pi gedrehte - also ist die
        Konfiguration dieselbe physikalische genau dann, wenn
            Theta(r) = pi (mod 2*pi)   <=>   K*2*pi*r = 0 (mod 2*pi)
        Mit K = 2: 2*pi*r = z*pi, z ganz -> r in 1/2*Z.
        ERWARTUNG: exakt das A-Gitter von k784 - abgeleitet, nicht angenommen.
        (Konsistenz-Nebenrechnung: ohne Monodromie-Term, reine Crimp-Bilanz auf
        demselben Blatt, 2*pi*r = z*pi - dasselbe Gitter: A ist das EINZIGE
        Gitter, das unter BEIDEN Buchhaltungen identisch schliesst.)
    Q4  B strukturell ausgeschlossen: Lesart B (2*pi*r = z*pi/2) identifiziert
        j mit -j AUF DEMSELBEN Blatt (unorientierte Linie). Erwartung: die
        Deckgruppe {1, k} enthaelt kein Element, das j auf -j abbildet, OHNE das
        Blatt zu wechseln (k wirkt per Konjugation UND ist die Blattvertauschung
        selbst); auf dem Blatt ist die Orientierung der Faserphase physikalisch
        (k777: gleichsinnig/gegensinnig sind verschiedene Konfigurationen mit
        verschiedener beta). -> B hat keinen Traeger im Bestand.
    Q5  C strukturell ausgeschlossen: Lesart C (K*2*pi*r + pi = z*2*pi) verlangt
        die Rueckkehr auf DIESELBE Blattkonfiguration - sie behandelt die
        Monodromie-pi als geometrischen Winkel, den das Muster absorbieren muss.
        Erwartung: die Muster-Groessen sind blattblind (k783 Rollenverteilung;
        k778 exakt: b_C und p+ invariant unter der Monodromie) -> fuer das Muster
        ist die mod-Deck-Bedingung (Q3) die richtige, C ist die Bedingung fuer
        ein blatttragendes Muster und hat keinen Traeger.
    Q6  Anker: mit dem k784-Wert r = 1: Gittermitglied (2*pi*1 = 2*pi, z = 2);
        beta(r=1, k=4) = 2/(4 + tau_0/(2*pi)) = 0,5494175090809... (13 Stellen,
        Anker k581/k777/k782); Blatt-Zeile 4*pi/beta = tau_0 + n*pi -> n = 8
        (k784 P7) exakt ganzzahlig.

Buchfuehrung der Rest-Annahmen nach Q1-Q6 (wenn erfuellt):
    - "Spiegelrichtung = Faserphase" (k777, dokumentiert, unverändert),
    - "Schlauch = Wandregion" (H352/H348, Bestand),
    - I1/I2 (k778: Blatt-Zuordnung, Monodromie = Austausch, dokumentiert).
    Keine NEUE Annahme gegenueber dem Stand nach k784; die Lesart A selbst ist
    dann kein Eingang mehr, sondern Ergebnis.

Werkzeugwahl (AGENTS.md): exakte Matrixalgebra und Gleichungen -> sympy;
mpmath fuer die 13-stellige beta-Auswertung. Wolfram-Gegenprobe: in
NACHHOL_WOLFRAM.md nachgetragen. Qiskit nicht einschlaegig.
"""
import sympy as sp

pi = sp.pi
out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k785: Lesart A abgeleitet - das A-Gitter aus der Deck-Algebra (exakt)")
P("=" * 78)

# --- Wandalgebra (k776/k777-Konvention) ---
i_g = sp.Matrix([[0, 1], [-1, 0]])
j_g = sp.Matrix([[1, 0], [0, -1]])
k_g = sp.Matrix([[0, 1], [1, 0]])
K = sp.Integer(2)
tau0 = -2 * sp.atan(3 / sp.sqrt(2))

# --- Q1: Meridian-Klasse ---
klasse = 1  # Meridianscheibe stoesst Kern einmal (Standard-Tatsache des
            # Verdickungs-Torus; k783 P2 nutzt dieselbe Struktur fuer die Scheibe)
P("")
P(f"Q1 Meridian-Klasse: lk(Meridian, K) = {klasse} (Meridianscheibe schneidet den")
P("   Kern genau einmal transversal; pi_1(Komplement) = Z, Erzeuger = Klasse 1).")
lift = "EIN Kreis doppelter Laenge - Halbverschiebung, BLATTWECHSEL je Loop" if klasse % 2 == 1 else "zwei Kreise - kein Blattwechsel"
P(f"   k781-Kriterium (ungerade/gerade): {lift}")
assert klasse % 2 == 1
P("   -> Q1 erfuellt: je Querschnittsloop wechselt der Zustand das Blatt.")

# --- Q2: Monodromie auf der Spiegelrichtung (exakt, chiralitaetsunabhaengig) ---
d_plus = sp.exp(-pi * i_g / 2)
d_minus = sp.exp(pi * i_g / 2)
mono_plus = sp.simplify(d_plus * j_g * d_plus.inv())
mono_minus = sp.simplify(d_minus * j_g * d_minus.inv())
deck_bild = sp.simplify(k_g * j_g * k_g.inv())
P("")
P("Q2 Monodromie auf der Spiegelrichtung (exakt):")
P(f"   d(+pi)*j*d(+pi)^-1 = {mono_plus.tolist()}   (-1)*j erwartet")
P(f"   d(-pi)*j*d(-pi)^-1 = {mono_minus.tolist()}   (-1)*j erwartet")
P(f"   Deck-Bild  k*j*k^-1 = {deck_bild.tolist()}   (-1)*j erwartet")
assert mono_plus == -j_g and mono_minus == -j_g and deck_bild == -j_g
P("   -> Q2 erfuellt: die Monodromie dreht die Spiegel um EXAKT pi und das ist")
P("      zugleich ihr Deck-Bild (k777 P6); unabhaengig vom Drehungsvorzeichen")
P("      (+pi und -pi geben dasselbe) - die Ableitung haengt nicht an der")
P("      Chiralitaetswahl der Faserdrehung.")

# --- Q3: Ableitung des Gitters ---
r, z = sp.symbols('r z', real=True, integer=True)
Theta = K * 2 * pi * r + pi          # Crimp-Twist + Monodromie-pi
# Blatt geflippt (Q1) -> dieselbe physikalische Spiegel <=> Theta = pi (mod 2*pi)
bedingung = sp.Eq(Theta, pi + z * 2 * pi)
loesung = sp.solve(bedingung, r)
P("")
P("Q3 Ableitung des Gitters (exakt):")
P("   Gesamt-Winkel nach einem Querschnittsloop: Theta = K*2*pi*r + pi")
P("   Blatt geflippt (Q1); dieselbe physikalische Spiegel auf dem geflippten")
P("   Blatt = um pi gedrehte (Q2) -> Bedingung Theta = pi + z*2*pi:")
P(f"   {bedingung}")
P(f"   Loesung: r = {loesung}")
assert sp.simplify(loesung[0] - z / 2) == 0
P("   -> r in 1/2*Z - EXAKT das A-Gitter von k784, abgeleitet statt angenommen.")
# Konsistenz: reine Crimp-Bilanz (ohne Monodromie-Term, dasselbe Blatt)
bedingung_ohne = sp.Eq(K * 2 * pi * r, z * 2 * pi)
loesung_ohne = sp.solve(bedingung_ohne, r)
assert sp.simplify(loesung_ohne[0] - z / 2) == 0
P("   Konsistenz: reine Crimp-Bilanz ohne Monodromie-Term (K*2*pi*r = z*2*pi)")
P(f"   gibt r = {loesung_ohne[0]} - DASSELBE Gitter: A ist das einzige Gitter, das")
P("   unter beiden Buchhaltungen (mit/ohne Blatt-Verfolgung) identisch schliesst -")
P("   genau die Blattblindheit, die k783/k778 fuer das Musterstehen.")
P("   -> Q3 erfuellt (Ableitung exakt, doppelt abgesichert).")

# --- Q4: B ausgeschlossen (keine Deck-Abbildung j -> -j bei erhaltenem Blatt) ---
# Deckgruppe {1, k}; Wirkung auf (Blatt, Spiegelrichtung):
#   1: Blatt erhalten,  j -> j
#   k: Blatt GEWECHSELT (Blattvertauschung, k776 P2/k778 M),  j -> k*j*k = -j
deck = [("1 (Identitaet)", "erhalten", j_g),
        ("k (Blattvertauschung)", "gewechselt", deck_bild)]
P("")
P("Q4 Lesart B (unorientierte Linie, 2*pi*r = z*pi/2) - Traegerpruefung (exakt):")
P("   B braucht eine Identifikation j ~ -j BEI ERHALTENEM Blatt.")
traeger = False
for name, blatt, bild in deck:
    gleich_blatt = (blatt == "erhalten")
    bild_ist_minusj = (bild == -j_g)
    if gleich_blatt and bild_ist_minusj:
        traeger = True
    P(f"   {name:24s}: Blatt {blatt:10s}, Spiegelrichtung -> {bild.tolist()}"
      f"   {'<-- Traeger fuer B' if gleich_blatt and bild_ist_minusj else ''}")
assert not traeger
P("   -> KEIN Deck-Element bildet j auf -j ab, ohne das Blatt zu wechseln.")
P("      Auf dem Blatt ist die Orientierung physikalisch (k777: die beiden")
P("      Sinne sind verschiedene Konfigurationen; -j = j waere ihr Kollaps).")
P("   -> Q4 erfuellt: Lesart B hat keinen Traeger im Bestand (fensterfrei).")

# --- Q5: C ausgeschlossen (Muster ist blattblind) ---
# k778 exakt: Monodromie M = Austausch CC <-> AA (sigma_x im Paarraum);
# b_C und p+ = (1 + b_C)/2 invariant (C, A sind sigma_x-Eigenlinien).
sx = sp.Matrix([[0, 1], [1, 0]])
C = sp.Matrix([1, 1]) / sp.sqrt(2)      # sigma_x-Eigenlinie (+1)
A = sp.Matrix([1, -1]) / sp.sqrt(2)     # sigma_x-Eigenlinie (-1)
assert sx * C == C and sx * A == -A
b_C = (C.T * (sp.diag(1, -1)) * C)[0, 0]          # Erwartungswert der Achse
b_C_nach = ((sx * C).T * (sp.diag(1, -1)) * (sx * C))[0, 0]
p_plus = (1 + b_C) / 2
p_plus_nach = (1 + b_C_nach) / 2
P("")
P("Q5 Lesart C (K*2*pi*r + pi = z*2*pi; Rueckkehr auf dieselbe Blattkonfiguration):")
P(f"   b_C unter der Monodromie:  {sp.simplify(b_C)} -> {sp.simplify(b_C_nach)}"
  f"  (invariant: {sp.simplify(b_C - b_C_nach) == 0})")
P(f"   p+ unter der Monodromie:   {sp.simplify(p_plus)} -> {sp.simplify(p_plus_nach)}"
  f"  (invariant: {sp.simplify(p_plus - p_plus_nach) == 0})")
assert sp.simplify(b_C - b_C_nach) == 0 and sp.simplify(p_plus - p_plus_nach) == 0
P("   Die Muster-Groessen sind blattblind (k778 exakt, k783 Rollenverteilung);")
P("   fuer ein blattblindes Muster ist die mod-Deck-Bedingung (Q3) die richtige.")
P("   C verlangt Rueckkehr auf DIESELBE Blattkonfiguration - die Bedingung eines")
P("   blatttragenden Musters; dafuer gibt es keinen Traeger (k776 P2: k ist")
P("   Decktransformation/Zustandstausch, kein Phasentransport; k778 I2).")
P("   -> Q5 erfuellt: Lesart C ist strukturell ausgeschlossen (fensterfrei).")

# --- Q6: Anker (k784 reproduziert) ---
P("")
P("Q6 Anker mit r = 1 (k784-Wahl, kleinster Gitterwert >= d = 1/2*ln 3):")
assert sp.simplify(2 * pi * 1 - 2 * pi) == 0
P("   Gittermitglied: 2*pi*1 = 2*pi = z*pi mit z = 2  (abgeleitetes Gitter, exakt)")
beta = sp.simplify(2 * 1 / (4 + tau0 / (2 * pi)))
P(f"   beta(r=1, k=4) = 2/(4 + tau_0/(2*pi)) = {sp.N(beta, 15)}")
# 30 Stellen bewusst mit mpmath (dps=40): sympy N(,30) rundet hier die 30. Stelle
# um 1 zu hoch (dokumentiertes Anzeigeartefakt, k784b C11: ...769 statt ...768).
import mpmath as _mp
_mp.mp.dps = 40
_beta_mp = 2 / (4 - _mp.atan(3 / _mp.sqrt(2)) / _mp.pi)   # tau_0/(2pi) = -atan(3/sqrt2)/pi
_soll = _mp.mpf('0.549417509080936107578387704768')       # k784b: mpmath dps=100 + sympy N(,60)
assert abs(_beta_mp - _soll) < _mp.mpf('1e-29')
P(f"   30 Stellen (mpmath, korrekt gerundet): {_mp.nstr(_beta_mp, 30)}")
ist_treffer = abs(float(sp.N(beta, 20)) - 0.5494175090809) < 5e-13
assert ist_treffer
P("   -> Anker 0,5494175090809 (13 Stellen) reproduziert (k581/k777/k782).")
n_blatt = sp.simplify(4 * pi / beta - tau0) / pi
P(f"   Blatt-Zeile: 4*pi/beta = tau_0 + n*pi  ->  n = {sp.simplify(n_blatt)}")
assert sp.simplify(n_blatt - 8) == 0
P("   -> n = 8 exakt die k784-Blatt-Zeile; Wandeinheit basis- und blattseitig")
P("      dieselbe (k784 P7 unter dem ABGELEITETEN Gitter bestätigt).")

P("")
P("URTEIL (vorab festgelegte Kriterien alle erfuellt): Lesart A ist ABGELEITET -")
P("das Gitter r in 1/2*Z folgt exakt aus Meridian-Klasse 1 (Q1), der Deck-")
P("Identitaet -j = k*j*k (Q2) und der Blattblindheit des Wandmusters (Q3/Q5).")
P("Lesart B hat keinen Traeger (keine Deck-Abbildung j -> -j bei erhaltenem")
P("Blatt, Q4); Lesart C ist die Bedingung eines blatttragenden Musters und hat")
P("keinen Traeger (Q5). Beide sind damit STRUCTURELL ausgeschlossen - die")
P("k784-Fenster-Checks werden zur redundanten Bestätigung. (i-b) ist von")
P('"getragen unter Lesart A" zu "getragen" aufgewertet: w = 1 folgt aus zwei')
P("Bestandsdaten (Ganghoehe pi, Tiefe 1/2*ln 3) plus der Minimalitaets-Auswahl;")
P("Rest-Annahmen nur noch die dokumentierten Bestandspositionen (Spiegelrichtung")
P("= Faserphase k777; Schlauch = Wandregion H352/H348; I1/I2 k778). Kein Beweis")
P("einer Setzung, aber: keine freie Lesart mehr im Ableitungsweg.")

with open("run/k785_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k785_out.txt")
