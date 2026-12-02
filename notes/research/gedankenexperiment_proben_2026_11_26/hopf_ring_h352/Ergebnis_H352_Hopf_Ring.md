# Ergebnis H352 (k579): Lichtlinie auf dem Ring als Hopf-Faser, und ist ihr Loch die Hopf-Lücke?

Stand 02.12.2026. Vorab-Notiz: `Vorab_H352_Hopf_Ring.md` (Commit 8f7982a, vor der Rechnung). Teil A nicht blind, Teil B blind.

## Urteil
**Trägt teilweise** (nach dem Kriterium: (a) und (b) wie erwartet). Die x³-Lichtlinie lässt sich auf dem Ring-Torus zu einer Schicht der Hopf-Faserung
„überreden“, topologisch, nicht metrisch, und nur mit einer gewählten Verdrehung. Die Klein'sche Flasche kann es nicht. Das Loch der Konstruktion (Spalt ε am
Hals) ist nicht die Hopf-Lücke: keine aus der Konstruktion feste Zahl trifft sie, und im Bestand ist die Hopf-Lücke eine Zählgröße, kein Loch in den Fasern.

## Befund
- **Exakt (Python und Wolfram):** Die Linie läuft an den Spitzen unter ψ_A = −arctan(3/√2) = −64,7606° ein (tan ψ_A = −3/√2, cos² ψ_A = 2/11) und dreht sich
  von A nach B um 2 arctan(3/√2) = 129,5212° um den Schlauch. Mit Verdrehung τ ist die Windungszahl um den Schlauch w = (τ + 129,5212°)/360°; glatt geschlossen
  genau für ganzes w.
- **K-a (Verschlingung, Gauß-Integral zweier um 90° bzw. 180° gedrehter Kopien):**

  | τ | w | Knick am Hals | Verschlingung | max. Abweichung ψ von linear |
  |---|---|---|---|---|
  | −129,52° | 0 | 0,000° | 0,0000 | 7,9° |
  | 230,48° | +1 | 0,000° | ±1,0000 | 17,2° |
  | −489,52° | −1 | 0,000° | ∓1,0000 | 24,0° |
  | 180° (J) | +1 | 50,48° | ±1,0000 | 50,0° |

  Kontrolle an exakten (p,q)-Torusknoten: |Verschlingung| = |p·q| für (1,±1), (1,0), (1,2). Wolfram auf einem anderen Torus (R = 3, r = 1) gibt dieselben
  Beträge (0; 1; 1; 1), das Vorzeichen hängt an der Orientierung der Einbettung. Mit w = ±1 sind die gedrehten Kopien (1,±1)-Kurven, paarweise einmal
  verschlungen: **eine Schicht der Hopf-Faserung**, bis auf Isotopie. Metrisch ist die Linie keine Villarceau-Kurve (ψ weicht bis 17° von linear ab). J
  (180°) windet auch einmal, schließt aber mit Knick 50,5°.
- **Klein'sche Flasche:** nicht orientierbar, nicht in S³ einbettbar ⇒ keine Hopf-Schicht, gleich wie man biegt.
- **K-b (Hopf-Lücke):** 11 feste Zahlen der Konstruktion × 13 Ziele (β_sym, β², 1/√3, γ_L, γ_L/2, 1/γ_L, β√3, 1 − β√3, 2 − γ_L, artanh β, artanh(1/√3), deren
  Verhältnis, ¼): **0 Treffer** unter 10⁻³ (Wolfram 9 × 13: 0). Nächste Paare 2,8 % (τ_Hopf/360° = 0,6402 gegen artanh(1/√3) = 0,6585) und 3,6 %
  ((180° − 2ψ)/360° = 0,1402 gegen 2 − γ_L = 0,1353). Zufallskontrolle: 0,08 Zufallstreffer erwartet.
- **Bestand:** Die Hopf-Lücke ist der Abstand β_sym = 0,5494 zum Hopf-Wert 1/√3 (γ_L = 1,865 statt 2), entstanden aus der Flächenzählung √(j(j+1)) gegen
  j + ½ (k245, H288, H303). Das Loch hier ist der Spalt ε am Hals, eine frei wählbare Länge. Die Kernkarte r32/r33 sagt ausdrücklich: Im bewachten Bild
  X = S³ \ B_ε(K) ist der fehlende Kern kein Hopf-Defekt, sondern das ausgeschlossene Objekt selbst. Das Loch der Konstruktion passt zu diesem bewachten
  Bild, nicht zur Hopf-Lücke.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Einlaufwinkel und Drehung (exakt), Windungs- und Verschlingungszahlen, dass die Flasche nicht geht.
- **Gesetzt:** die Verdrehung τ = 230,48° (Wahl w = 1), die ganze Verformung (Streckung, Biegung, Hals) und Spalt ε.
- **Nachträglich, nicht gewertet:** 230,48° = 180° (J) + 50,48° (Rest-Knick von J).

## Folge
Register unverändert; OP1 offen (β_sym bleibt beim Zählpostulat); I8 bleibt zurückgestellt. Offen bliebe, ob eine Feldregel die Verdrehung w = 1 statt w = 0
erzwingt; dafür gibt der Bestand nichts her.

## Werkzeuge und Grenzen
Python (`k579_test_h352.py`, `k579_out.txt`; Gauß-Integral mit 1600 Stützstellen), Wolfram unabhängig (`k579b_gegenprobe.wl`, `k579b_out.txt`; exakte Winkel,
eigene Einbettung, 240 Stützstellen, Rest-Knick 0,65° = Diskretisierung; nur statische Warnungen). Bild `hopf_ring_bild.png`. Grenzen: nur eine Torus-Schicht
gerechnet, nicht die geschachtelte Familie, die ganz S³ füllt; „Hopf“ hier topologisch (Isotopie), nicht als exakte Großkreise.

## Nachtrag (02.12.2026, nachträglich, k579c): Anschluss an den Companion
Auf Wunsch des Autors („mit dem Bild an den Text anknüpfen“). Nichts davon ist blind; es ordnet das Bild in bestehende Abschnitte ein.

1. **Finite Hopf-Linking Readout Test** (`parts/v470/32_atlas_and_op_promotion.tex`, `sec:finite-hopf-linking-readout-test`): derselbe Gauß-Schätzer
   (Segmentmitten, Segmentvektoren) und die Regel „Paar Hopf-stabil, wenn ||L_ij| − 1| ≤ τ_L = 0,180“. Die sechs Kopien des Bilds als endliche Familie
   (`k579c_linking_matrix.py`, `k579c_out.txt`): Verdrehung 230,48° ⇒ **15 von 15 Paaren Hopf-stabil** (Abweichung < 10⁻⁵); −129,52° ⇒ 0 von 15
   (topologische Hindernisse im Sinn des Textes). Der Text ließ offen, woher eine solche Familie kommt (dort N = 10 eingesetzte Hopf-Fasern); hier entsteht sie
   aus der x³-Lichtlinie des Zwei-Sonden-Bilds. Der „Hopf-linking guard“ gilt weiter: das stützt nur eine lokale topologische Ordnung, keine globale Faserung.
2. **Orbit-Scan um den bewachten Kern** (`parts/v470/05_orbit_scan.tex`, `prop:hopf-completion-vs-guarded-core-remainder`): Die Spitzen A und B entsprechen
   den zwei Brennlinsen F₋, F₊, der Hals mit Spalt ε dem bewachten Kern K bzw. B_ε(K); das Tripel (A, K, B) ist kernsichtig und, weil der Spalt symmetrisch
   ist, zentral balanciert (λ = ½). Das Bild liegt damit in Lesart (b) des Satzes: was übrig bleibt, ist der bewachte Kern, keine Hopf-Lücke.
   **Spannung:** Die Verschlingung braucht geschlossene Linien, also Linien durch den Hals. Der Orbit-Scan verbietet dagegen Bahnen durch den Kern
   (ρ_min > 0). Beides zugleich geht nur, wenn der Durchgang durch den Hals kein Weg durch K ist, sondern ein Austausch über den Spalt (Lesart von I8).
   Das ist eine Lesart, nicht gerechnet.
3. **Hopf-Wert von β_sym** (`parts/v470/18_op1_op2_mathematics.tex`, `rem:hopf-final-fix`, `rem:bsym-hopf-gap`): β_sym = sin(θ_H/2), Hopf-Wert 1/√3 am
   tetraedrischen Fixpunkt. Der Einlaufwinkel der Linie (tan ψ_A = 3/√2) ist nicht der Tetraederwinkel (tan = √2); K-b bleibt bei 0 Treffern.
