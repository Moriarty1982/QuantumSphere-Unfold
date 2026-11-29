# Ergebnis H292 (k509): Eine Verteilung des Kernwinkels um 45° gibt den Versatz φ nicht. Koide hält den Kern auf 0,3° scharf, und β_sym als Wahrscheinlichkeit trifft nicht

Stand 29.11.2026. Vorab-Notiz: `Vorab_H292_Kern_Streuung.md` (Commit 1094980, Nachtrag zu β_sym Commit 30a28d8; beide vor der Rechnung).
Anlass: Fragen des Autors vom 29.11.2026, 20:36 und 20:37 Uhr. Bezug: OP3. **Teil T war nicht blind, Teil C war blind** (bis auf die in
der Vorab-Notiz benannten Kandidaten bei κ₁ = 15°), **Teil R ist Bericht**. **Nachträglich** (Skript `k509c`, nach dem ersten Lauf gestellt)
sind N1 bis N5.

## Urteil
**Widerlegt** nach der vorab festgelegten Regel: K1 erfüllt (für M1 und M2), K2 nicht erfüllt, kein naher Kandidat.
- Unter 5984 festgeschriebenen Verteilungen liegt keine im engen Fenster für φ, und keine liegt zugleich im weiten Fenster für φ (1 %) und
  für K (10⁻³).
- β_sym als Wahrscheinlichkeit (zehn Gewichte aus der Zählregel, 2560 Kandidaten): kein Treffer, kein naher Kandidat.
- φ bleibt Messzahl, OP3 bleibt offen, das Register bleibt unverändert, die Ruheregel gilt wieder.

## Aufbau in Kürze
Kernwinkel κ = π/4 − ε mit Verteilung P(ε). Die Richtungsphase folgt mit der Kopplung m: δ = δ_Baum − m·ε (m = ⅓ starre Familie aus H247;
m = 1, 2, 3 Monome der Produktformel aus H290). Lesarten: M1 Feldmittel (Erwartungswert), M2± Überlagerung mit Amplituden √p und ±√q,
M3 Mischung (Massen gemittelt). Ausgabe je Kandidat: φ_eff und K_eff. Zielwerte: x = 0,0395773 ± 1,56·10⁻⁶ und K = ⅔ ± 2σ_K mit
σ_K = 5,08·10⁻⁶ (K_mess − ⅔ = −2,2·10⁻⁶, −0,43σ).

## Befund

**T1 (nicht blind, bestätigt): Symmetrische Streuung erzeugt kein φ.** Für jede um 45° symmetrische Verteilung ist ⟨e^{imε}⟩ reell
(Wolfram symbolisch: 0). In M1 und M2 ist φ_eff = 0 für jede Kopplung (E1, E4, E5: 0 auf 10⁻¹⁶). Die Streuung müsste einseitig sein.

**T2 (Schranke): Koide hält den Kern scharf.**
- M1 (zwei Punkte 45° ± s): K − ⅔ = ⅓(1 − m²)s² (Wolfram, Reihe). Aus |K − ⅔| ≤ 2σ_K folgt **s ≤ 0,0055 rad = 0,32°** (m = 0; mit
  m = ⅓ 0,34°).
- M3: Die Formel der Vorab-Notiz, (4/3)σ², **war falsch**. Am Baum ist die kleinste Wurzel null, und die Streuung des Kerns gibt ihr eine
  Masse; K ändert sich dort linear, K − ⅔ ≈ −(4/9)s, Schranke s ≤ 2·10⁻⁵ rad. Am Datenpunkt (Richtung um x gedreht, nachträglich N3) gilt
  K − ⅔ ≈ −5,32 s² und **s ≤ 0,0014 rad = 0,079°**.
- In Worten: Der Versatz der Richtung beträgt 2,27°. Der Kern darf höchstens um 0,32° (als Überlagerung) oder 0,08° (als Mischung)
  streuen. Der Kern ist die scharfe Größe, nicht die unscharfe.

**T3 und N2: Einseitig heißt Koide verletzen.** Verschiebt man den Kern einseitig um ε = φ/m, damit die Richtung um φ mitgeht, dann ist

| Kopplung m | nötige Verschiebung des Kerns | K | Abstand zu ⅔ |
|---|---|---|---|
| ⅓ (starr, G) | 6,80° | 0,60319 | −12 500 σ_K |
| 1 | 2,27° | 0,64224 | −4800 σ_K |
| 2 | 1,13° | 0,65398 | −2500 σ_K |
| 3 | 0,76° | 0,65810 | −1700 σ_K |

In führender Ordnung K − ⅔ = −(2/(3m))·φ. Jede schmale einseitige Verteilung trägt diese Verschiebung. Ausgleichen kann sie nur ein
schweres, weit entferntes zweites Gewicht (Teil R).

**N1 (nachträglich, exakt): Für m = 1 gibt es gar keine Verteilung.** In M1 und M2 tragen Kern und Richtung bei m = 1 denselben Faktor
⟨e^{−iε}⟩. Dann ist K = ⅓ + 1/(6cos²(π/4 − φ_eff)) für **jede** Verteilung (Wolfram: Rest 0; Python 2000 Zufallsverteilungen, 5·10⁻¹²).
Bei φ_eff = x ist K = 0,64224. Die einfachste Kopplung der Produktformel (z̄w, zw) scheidet damit ohne Rechnung an Kandidaten aus.

**C (blind): die festgeschriebenen Kandidaten.** N = 5984 (5888 Zwei-Punkt-Verteilungen, 96 Mehrpunkt- und stetige).

| | Zahl |
|---|---|
| im engen φ-Fenster | 0 |
| im weiten φ-Fenster (1 %) | 14 (nach der Dichte um x erwartet: 9 bis 10) |
| im engen K-Fenster | 97; bei allen ist φ_eff ein Vielfaches von 90° (entartete Fälle) |
| im weiten K-Fenster, nicht im engen | 2 (φ_eff = −0,045 und +0,225) |
| in beiden weiten Fenstern | **0** |
| Zufallserwartung für einen Treffer | λ = 1,2·10⁻³ |

- Die 14 Kandidaten im 1-%-Fenster für φ haben K zwischen 0,49 und 0,65. Der beste liegt 3250 σ_K neben ⅔ (K = 0,6501).
- Der nächste in φ: Gewicht β_sym² bei 45°, Rest bei cos²κ₁ = ⅔ (35,26°), starr, Feldmittel: φ_eff = 0,0395456 (−0,08 %, 41 Fensterbreiten
  daneben), K = 0,6047.
- Die nicht blinden Kandidaten (κ₁ = 15° mit q = ¼ oder (1 − β_sym)/2): φ_eff = 0,0436 und 0,0392 (M1, starr), K = 0,612 und 0,616.
- Re-Sektor: In M1 und M2 ist φ_eff für beide Sektoren gleich (der gemeinsame Versatz käme von selbst). In M3 nicht.

**Teilfrage β (blind): β_sym als Wahrscheinlichkeit.** Gewichte β_sym, 1 − β_sym, β_sym², 1 − β_sym², (1 ± β_sym)/2, p₁, 1 − p₁, 1/γ_L,
1 − 1/γ_L; 2560 Kandidaten.
- Enges φ-Fenster: 0. Weites φ-Fenster: 6 (erwartet 3 bis 4). Beide weiten Fenster: 0.
- Am nächsten in φ: p = β_sym² mit 35,26° (siehe oben); p = β_sym oder p₁ mit κ₁ = 30° (starr, M1): φ_eff = 0,03932 (−0,65 %), K = 0,6077.
- Rückwärts (p fest, κ₁ aus φ_eff = x, K als Vorhersage): Für p = β_sym, starr, M1 wäre κ₁ = 29,90° nötig, und dann ist K = 0,6074. Über
  alle sieben Gewichte, vier Lesarten und vier Kopplungen kommt K nie in das weite Fenster. Der nächste Wert ist 0,6680 (p = 1 − β_sym²,
  M3, m = 2, κ₁ = 131,4°), das sind 270 σ_K; diese Lage steht nicht in der Liste und liegt 86° von 45° entfernt. Mit p = β_sym selbst
  ist der nächste Wert 0,6732 (M3, m = 2, κ₁ = 132,5°), 1300 σ_K.
- Antwort: Als Wahrscheinlichkeit für „Kern bei 45°“ erzeugt β_sym den Versatz nicht. Die Nähe bei κ₁ = 30° ist ein Winkel von vierzehn
  im 1-%-Fenster und scheitert an Koide wie alle anderen.

**R (Bericht): Was wäre nötig?** Zwei Punkte (Gewicht q bei κ₁), φ_eff = x und K = ⅔ exakt:

| Lesart | m = ⅓ | m = 1 | m = 2 | m = 3 |
|---|---|---|---|---|
| M1 | q = 7,26 % bei −52,9°; 3,86 % bei 97,9° | keine | q = 99,0 % bei −136,1° | 5,3 % bei −120,9°; 5,2 % bei 119,8°; 84,7 % bei 164,1° |
| M2+ | 0,61 % bei −52,9° | keine | 99,99 % bei −136,1° | 0,32 % bei −120,9°; 0,30 % bei 119,8°; 96,9 % bei 164,1° |
| M2− | 0,16 % bei −82,1°; 0,61 % bei 127,1° | keine | 0,16 % bei −90,3° und bei 88,1° | 0,30 % bei −60,2°; 0,32 % bei 59,1°; 96,9 % bei −15,9° |
| M3 | keine | keine | 27,6 % bei 131,0° | keine |

Wo es Lösungen gibt, liegt das zweite Gewicht 43° bis 181° von 45° entfernt, nie „leicht daneben“. Kein Wertepaar stimmt mit einer Lage
und einem Gewicht aus der festgeschriebenen Liste überein. Zwei Gleichungen für zwei Unbekannte: Die Lösungen sind Anpassung, keine
Vorhersage.

**N4 (nachträglich): Symmetrische Streuung als Quelle der Elektronmasse?** Am Baum (φ = 0) ist das Elektron masselos (H101). In M3 gibt die
Streuung des Kerns ihm eine Masse. Mit s = 2,53° stimmt m_e/m_μ; dann ist aber m_μ/m_τ um 21 % zu groß und K = 0,6475. Die Streuung
ersetzt den Versatz nicht.

## Warum es scheitert
- Die Daten sagen zwei Dinge zugleich: Die Richtung ist um 2,27° gedreht, und K = ⅔ gilt auf 10⁻⁵. K misst den Kern (K = ⅓ + B²/(6A²) mit
  A = Realteil des Kerns, B = Betrag der Richtung). Jede Verteilung des Kerns, die die Richtung mitnimmt, bewegt A in erster Ordnung.
- Deshalb ist „Kern fest, Richtung gedreht“ (H247) nicht nur eine Beschreibung, sondern eine Schranke: Der Kern steht auf 0,3° genau bei
  45°. Was φ erzeugt, muss auf dem Kern null sein. Das ist die reine Richtungsdrehung mit dem Erzeuger (L(e₈) − R(e₈))/2 aus H247.
- Für das Feldmittel gilt dasselbe für die Richtung selbst: Streut die Richtungsphase bei scharfem Kern, dann ist B < 1 und
  K − ⅔ = −(1 − B²)/3. Auch eine Überlagerung zweier Richtungsphasen verletzt Koide, solange sie nicht eine reine Drehung ist.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** T1; die Schranke aus T2 für M1; N1 (K hängt bei m = 1 nur von φ ab); die Tabelle zu T3/N2.
- **Blind bestätigt:** kein Treffer und kein naher Kandidat in C; ebenso in der Teilfrage β.
- **Gesetzt:** die Auslese a_k = cos κ + cos(δ + 2πk/3) aus H247; die Kopplungen m; die drei Lesarten der Mittelung; die Listen der Lagen
  und Gewichte; die Bäume π/12 und π/6.
- **Gemessene Eingabe:** φ = 0,0395773; die Lepton-Massen für K_mess und σ_K.
- **Nicht blind:** T1 bis T3; die Kandidaten bei κ₁ = 15° mit q = ¼ und q = (1 − β_sym)/2.
- **Nachträglich:** N1 bis N5, darunter die Schranke am Datenpunkt für M3 und die Berichtigung der M3-Formel aus T2.

## Kontrollen
- Die Auslese gibt am Datenpunkt φ = 0,0395773, K = ⅔ und die Wurzeln (2,3794; 0,0404; 0,5802) aus H227; die starre Familie gibt 0,6032 (H247).
- Python und Wolfram stimmen in T1, T2, N1, neun Stichproben aus C, drei Rückwärtslösungen und N3 auf alle gezeigten Stellen überein.
  Eine Rückwärtslösung fand Wolfram im gleichwertigen Zweig mit negativem Gewicht (in `k509b_out.txt` vermerkt).
- E4 mit m = 1 gibt exakt K = ⅔ bei φ_eff = 0 (Wolfram), passend zu N1.
- Warnung im Python-Lauf: eine Division durch null bei einem entarteten Kandidaten (A = 0, K unendlich). Sie betrifft keinen Kandidaten in
  einem Fenster.

## Grenzen
- Geprüft ist die Auslese aus H247. Eine andere Auslese (Eigenwertproblem statt Projektion) ist nicht gerechnet.
- Die Kopplung m ist auf ⅓, 1, 2, 3 beschränkt. Summen von Monomen mit verschiedenen m (ganze Wörter aus H290) sind nicht einzeln
  durchgerechnet; N1 und die Tabelle zu T3 zeigen aber, dass die Koide-Verletzung für jedes m dieselbe Form hat.
- Verteilungen der **Richtungsphase** bei scharfem Kern sind nur im Feldmittel erledigt (K − ⅔ = −(1 − B²)/3). Als Mischung (Massen
  gemittelt) sind sie nicht gerechnet.
- Die Listen der Lagen und Gewichte sind eine Auswahl. Eine nicht aufgeführte Struktur ist damit nicht ausgeschlossen; Teil R sagt aber,
  wonach man suchen müsste (ein Gewicht von einigen Prozent weit weg von 45°), und T2 sagt, dass „leicht daneben“ nicht geht.

## Werkzeugwahl
Python (numpy, scipy) für Kandidatenliste, Rückwärtssuche und Nachtrag (`k509_test_h292.py`, `k509c_nachtrag.py`). Wolfram Language für
T1, T2 und N1 symbolisch, Stichproben und Rückwärtslösungen (`k509b_gegenprobe.wl`, ein Aufruf über den Wolfram-Dienst, keine Warnungen).
Qiskit nicht eingesetzt (keine Schaltung). HDL-Vergleich nicht einschlägig. QAM-Lese-Server nicht verfügbar; keine gespeicherten Belege benutzt.

## Folge (wie vorab festgelegt)
Kein Treffer: φ bleibt Messzahl, die Ruheregel gilt wieder; Register unverändert; OP3 offen; keine Companion-Runde.
Neu als notwendige Bedingung für spätere Arbeit an φ: Der Mechanismus muss den Kern auf 0,3° bei 45° lassen. Zusammen mit H290 (eine
geschlossene Phasensumme, deren Wert nicht nur vom Produkt und vom Kern kommt) heißt das: gesucht ist eine reine Richtungsdrehung.

## Mögliche nächste Frage (nicht gerechnet, braucht eigene Vorab-Notiz)
Mischung der Richtungsphase bei scharfem Kern: Die Richtung sitzt mit Wahrscheinlichkeit p am Baum und sonst an einer anderen
ausgezeichneten Phase (etwa der zweite Baum oder eine Kopie), Massen gemittelt. Dort ist Σm für jede Phase gleich, und nur Σ√m ändert
sich. Ob Koide das zulässt, ist offen. Empfehlung: φ ruhen lassen, solange keine Idee dazukommt, die nicht nur von φ abhängt.

## Nummern
Vergeben: H292, k509 (k509, k509b, k509c). H291/k508 gehören dem Parallel-Thread „Vierer-Summen“. Nächste frei: H293, k510 (vor Vergabe
gegen `main` und offene Zweige prüfen).
