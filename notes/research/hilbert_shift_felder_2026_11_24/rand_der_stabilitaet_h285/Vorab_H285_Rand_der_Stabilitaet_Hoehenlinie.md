# Vorab-Notiz H285 (k502): Rand der Stabilität bei endlicher Tiefe, Herkunft der „kleinsten Verdrehung“, und die zwei Routen auf der Höhenlinie

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Überwiegend nicht blind** (Erkundung mit festem Urteilskriterium): Teil A (Algebra auf
der Höhenlinie) und D1 (Krümmung der Casimir-Energie) sind auf Papier überschlagen, siehe „Schon überschlagen“. Blind sind die Prüfung an
Feldvektoren, der Grenzübergang in B, alle Schranken in C und die Zahlen in D3 und D4. Anlass: Marc, 29.11.2026, 18:12 MEZ: „weiter sobald
wolfram fertig ist“; der Koordinator schlug vor, den einzigen tragenden Kandidaten aus H284 weiterzuverfolgen. Nummern H285, k502 gegen
`origin/main` (61ed58b) und den offenen Zweig `claude/project-thread-4kxema` (H283, PR #490) geprüft.

## Frage
H284: K = 2m ist der Rand zwischen exponentiellem und beschränktem Fluss; ein Minimalprinzip legt ihn fest, aber nur für eine lange Wendel
und mit neuem Prinzip. Drei Fragen:
1. Lässt sich der Rand ohne unendliche Tiefe scharf fassen, und stehen die Zutaten im Bestand?
2. Folgt „kleinste Verdrehung“ aus Bekanntem (Casimir-Energie aus k449, G, Zählregel)?
3. H284 E2 fand, dass die zwei Routen aus r70.2(d) im Feldraum vertauschen. Der Kompensator sieht aber nur die Höhe b_C (r70.2(a)), und „ein
   Frame ist eine Höhe“ (r70, Lesart). Wie wirken die Routen auf der Höhe allein, und was ist dort ihre gleich gewichtete Mischung?

## Vorwissen geprüft
- **H284/k501** (`../k_gleich_2_h284/`): Rand der Stabilität als Knick-Minimum; bei Tiefe ½ ln 3 kein Knick; E2: [Dualitätsdrehung, Schub] = 0
  im Feldraum, b_C(s) = cos 2s / cosh 2s, s* = 0,391310. Folgerung dort: „Der Schub aus r70.2(d) ist nicht die Einheit k der Wand.“ Diese
  Folgerung wird in Teil A geprüft; sie gilt für den Feldraum, für die Höhenlinie ist sie offen.
- **H276/k493** (`../null_fluss_h276/`): Frame-Leiter mit Portgewichten 1 : x, x = e^{−2η}; gesetzt „Kompensator-Einheit σ_x = Spiegeleinheit j“.
- **H277/k494** (`../einbahn_h277/`): u = A n₊ + B n₋, Fluss von R: β(s) = A tan(√(AB) s)/√(AB); Fenster B/A ∈ [−0,0042; +0,0086]; G1: beschränkt
  nur für AB > 0.
- **H282/k499** (`../normierung_lesart_h282/`): Auslese von P (H276) und von der Seite (H277) unterscheiden sich; von R aus ist die Rate A.
- **r70** (`sources/research/parts/v4100-post-release-layers.tex`): R, M, P, T auf dem Meridian bei 0°, 57,57°, 90°, 122,43°; p₊ : p₋ = 1 : x bei M;
  r70.2(b): behaltener Teil am Pol b_C = 1, entfernter Teil am Gegenpol; r70.2(c): nicht-selektiver Schritt = Projektion auf die Achse.
- **k449** (`../innen_aussen_k449/`): Casimir-Energie im Spalt als Funktion der Phase, E(α) ∝ −S(α), S(α) = π⁴/90 − π²α²/12 + πα³/12 − α⁴/48;
  Minimum bei α = 0 (Bosonen-Vorzeichen) oder π (Fermionen-Vorzeichen); nur α = π hält den Spalt offen.
- **H278/k495**: G erhält u² und treibt B/A nur exponentiell (Richtung und Tiefe nicht im Bestand). Wird nicht wiederholt.
- Suche nach „Höhenlinie“, „Möbius“, „Riccati“, „Translation“ zusammen mit „Kompensator“ oder „r70“ in `notes/research/` und `wiki/`: kein Vorbefund.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser trifft.

## Suchrichtung (rückwärts)
Ziel: B = 0 im Fluss t′ = A + B t² der Höhe. Notwendig ist entweder eine zweiseitige scharfe Bedingung (eine von jeder Seite) oder eine
Regel, die die Gewichte der beiden Routen gleich macht. Rückwärts gelesen: Der Fluss mit B = 0 ist die Verschiebung t ↦ t + s. Sie hat genau
einen festen Punkt (t = ∞). Gesucht ist also im Bestand eine Aussage der Art „genau ein fester Frame“ oder „Routen gleich gewichtet“.

## Modell und Bezeichnungen (gesetzt)
Höhe h = b_C, Koordinate t = tan(θ/2) mit h = cos θ = (1 − t²)/(1 + t²); dann ist t² = p₋/p₊, und die Frames liegen bei t = 0 (R), β_sym (M),
1 (P), 1/β_sym (T), ∞ (Gegenpol, entfernter Teil). Die Routen wirken auf t als Schub t ↦ (t + tanh η)/(1 + t tanh η) (Vertreter auf dem
Meridian) und als Drehung t ↦ (t + tan α)/(1 − t tan α) (Vertreter auf dem Rand). Mischung mit Gewichten a (Drehung) und b (Schub):
t′ = (a + b) + (a − b) t², also A = a + b, B = a − b. Tiefe p₀ = ½ ln 3, Fenster für β_sym [0,549074; 0,549784].

## Aufbau (Skript `k502_test_h285.py`, Gegenprobe `k502b_gegenprobe.wl`)
- **Teil A, Algebra auf der Höhenlinie.**
  - A1: An Feldvektoren (6×6-Erzeuger aus k501): Wirkt der Schub längs des Energieflusses auf Meridian-Zustände als die Möbius-Abbildung oben,
    und die Dualitätsdrehung auf Rand-Zustände ebenso? Reste.
  - A2: Vektorfelder V_i = ½(1 + t²)∂, V_k = ½(1 − t²)∂, V_j = t∂ (Dehnung t ↦ e^{−η} t, die Frame-Leiter aus H276). Erfüllen ihre Kommutatoren
    die der Wandalgebra (i, j, k mit i² = −1, j² = k² = +1)? Sind V_i ± V_k die beiden Einbahn-Richtungen (∂ und t²∂)?
  - A3: Lösung von t′ = A + B t² gegen die Formel aus H277.
- **Teil B, drei Arten „beide Routen zugleich“ von R aus, gleiche Gewichte.**
  - B1 Feldraum (H284 E2): b_C = cos 2s / cosh 2s (Kontrolle).
  - B2 Höhenlinie mit Wechsel: N Doppelschritte (Drehung um s/2N am Rand-Vertreter, Schub um s/2N am Meridian-Vertreter, mit echten
    Feldvektoren), N = 10 … 10⁴. Grenzwert t(s)? Fehlerordnung?
  - B3 fortlaufende Projektion ohne neuen Vertreter (nicht-selektiver Schritt nach jedem Drehschritt): Friert die Drehung ein?
- **Teil C, endliche Tiefe.**
  - C1: Zahl der festen Punkte des Flusses auf dem Kreis (2, 1, 0 für B < 0, B = 0, B > 0).
  - C2: Schranken an B/A (A = 1) aus den vier Frames des Bestands: T erreichbar (t* > 1/β_sym); Gegenpol nicht vor T erreicht; und für eine
    Leiter der Länge L: Gegenpol nicht in der Tiefe L erreicht. Welche Länge L braucht es, damit die Schranke das Fenster der W-Masse
    schneidet? Bei welcher Tiefe erreicht der Fluss des Zählpostulats (B/A = +0,0018) den Gegenpol?
  - C3: Beide einseitigen Bedingungen ohne Längenangabe („jede Höhe unterhalb des Gegenpols wird erreicht“; „der Gegenpol wird in keiner
    endlichen Tiefe erreicht“): Schnittmenge.
- **Teil D, „kleinste Verdrehung“ oder „gleiche Gewichte“ aus Bekanntem.**
  - D1 Casimir (k449): S(α) um α = π; Vorzeichen der Krümmung; ist eine Verdrehung weg vom Spiegel (α = π) teuer oder günstig, je Vorzeichen
    (Bosonen, Fermionen)?
  - D2 G: nur Verweis auf H278 (keine neue Rechnung).
  - D3 Zählregel: Enthält sie eine Größe für K? Lage des Zählpostulats (B/A), Vorzeichen, Tiefe bis zum Gegenpol.
  - D4 Gewichte aus dem Bestand, Liste fest: a : b ∈ {1 : 1, 1 : x, x : 1, 3 : 1, 1 : 3, 1 : 2, 2 : 1} (Gleichgewichtung; Portgewichte in beiden
    Reihenfolgen; −3 : 1 aus H267 ohne Vorzeichen; Links- zu Rechtsgewicht von G). Normierung A = a + b = 1 (Anschluss 1 von R aus, H275/H277).
    Je Eintrag: t(p₀), im Fenster ja/nein.

## Schon überschlagen (nicht blind)
- A: Aus h = cos θ folgt für die Drehung θ ↦ θ + 2α und für den Schub tan(θ/2) = tanh η. Die Erzeuger sind (1 + t²)∂ und (1 − t²)∂; ihre
  halbe Summe ist ∂, also t = s. Mit V_j = t∂ ist [V_j, ∂] = −∂ und [V_j, t²∂] = +t²∂: Die beiden Einbahn-Richtungen sind die Eigenrichtungen
  der Dehnung, wie n± unter j in H277. Erwartet: Die Wandalgebra ist auf der Höhenlinie durch Abbildungen des Bestands verwirklicht, und die
  Folgerung aus H284 E2 gilt nur für den Feldraum.
- B3: Ein Drehschritt von einem Achsenpunkt aus ändert die Höhe erst in zweiter Ordnung. Erwartet: Einfrieren (wie H277 G5 (ii)).
- C3: Die erste Bedingung gibt B ≥ 0, die zweite B ≤ 0. Erwartet: zusammen B = 0, aber keine der beiden steht so im Bestand.
- D1: S″(π) = π²/12 > 0. Mit Fermionen-Vorzeichen ist der Spiegel ein Minimum (Verdrehung kostet), mit Bosonen-Vorzeichen ein Maximum
  (Verdrehung senkt die Energie). Erwartet: kein eindeutiger Grund; die Statistik je Frame ist OP1 selbst.

## Kriterien
- **K1 (Bestand trägt die Algebra):** Schub und Dualitätsdrehung aus r70.2(d) wirken auf der Höhe als die beiden Möbius-Gruppen (Rest ≤ 10⁻¹⁰
  an Feldvektoren), ihre Erzeuger erfüllen mit der Dehnung die Kommutatoren der Wandalgebra (symbolisch exakt), und ihre gleich gewichtete
  Mischung im Sinn von B2 ist t = s (Grenzwert, Fehler fällt wie 1/N oder schneller).
- **K2 (scharfe Bedingung bei endlicher Tiefe aus dem Bestand):** Die vier Frames und die Aussagen von r70 erzwingen B = 0 oder schränken B/A
  auf ein Intervall innerhalb des Fensters [−0,0042; +0,0086] ein, ohne unendliche Tiefe und ohne neue Setzung.
- **K3 (Gewicht oder Kosten aus Bekanntem):** Casimir, G oder Zählregel liefern ohne neue Setzung „Verdrehung kostet“ mit festem Vorzeichen,
  oder ein Eintrag der Liste D4 außer 1 : 1 liegt im Fenster, oder 1 : 1 folgt aus einer Aussage des Bestands. Typfestlegung vorab: „Der
  Kompensator unterscheidet die Routen nicht“ (r70.2(d)) ist eine Aussage über die Auslese; daraus gleiche Gewichte zu machen ist ein
  Indifferenzprinzip und zählt als gesetzt.
- **Urteil:** *trägt*: K1 und (K2 oder K3). *trägt teilweise*: nur K1 (die Algebra von H276 bis H280 ist auf der Höhenlinie durch Abbildungen
  des Bestands verwirklicht, K = 2 heißt dort „beide Routen gleich gewichtet“; das Gewicht bleibt gesetzt). *widerlegt*: K1 scheitert.
- **Erwartung:** *trägt teilweise*. Bei Erfolg von K1 wird die Folgerung aus H284 E2 berichtigt (sie gilt für den Feldraum, nicht für die
  Höhenlinie); H284 selbst bleibt stehen.
- **Look-elsewhere:** D4 hat sieben feste Einträge; 1 : 1 ist die bekannte Setzung in neuer Gestalt und zählt nicht als Treffer. Kein
  Parameter wird auf das Fenster eingestellt.
- **Welcher Wert als Erfolg zählt:** wie H275 bis H284 (½ ln 3 nur bei *trägt*; Zählpostulat nur bei |Δβ| < 10⁻⁶ ohne Zählsumme).

## Werkzeugwahl
Python (numpy, scipy, mpmath, sympy) für Feldvektoren, den Wechsel-Grenzwert, Schranken und die Liste. Wolfram Language für die exakten
Aussagen (Möbius-Abbildungen aus h = cos θ, Kommutatoren der Vektorfelder, Riccati-Lösung, S(α), Schranken). Qiskit und HDL-Vergleich nicht
einschlägig.

## Folge, vorab festgelegt
- *trägt*: Entscheidung über das Register beim Autor.
- *trägt teilweise* / *widerlegt*: Register bleibt beim Zählpostulat; Kurztext höchstens ein Satz; OP1 offen; keine Companion-Runde aus diesem
  Thread. Die Berichtigung zu H284 E2 steht in der Ergebnis-Notiz und im Wiki, die Notiz H284 wird nicht umgeschrieben.
