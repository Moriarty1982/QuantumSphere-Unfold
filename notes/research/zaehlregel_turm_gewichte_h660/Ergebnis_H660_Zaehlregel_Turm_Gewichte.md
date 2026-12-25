---
test: H660
blind: partial
not_blind: [Identitaeten I1 bis I3 (Verdopplung gibt die 2) vorab von Hand bekannt, Divergenz von F1 und F4 fuer Kopien und Sorten vorab bekannt, F4 mit E ist das konstante Gewicht 6 aus H615]
---
# Ergebnis H660 (k935): Die Zahlen der Kopien im Turm legen die Zählregel nicht fest; die 2 gibt der Turm nur als Verdopplung

**25.12.2026. Vorab-Notiz `Vorab_H660_Zaehlregel_Turm_Gewichte.md` (Commit 9134a09, vor der Rechnung). Skript `k935_zaehlregel_turm.py`,
Ausgabe `k935_out.txt`, Daten `k935_daten.json`. Wolfram-Gegenprobe `k935b_gegenprobe.wl` → `k935b_out.txt` (41 von 41 Werten gleich).
Modell: Claude Opus 5.5 (Hypothese, Kriterien, Rechnung, Urteil).**

**Urteil: nur umbenannt nach Wortlaut der Vorab-Regel (a erfüllt, b und c nicht erfüllt).** Teilweise blind (blind: partial). Kein Mensch
hat geprüft. Erwartung der Vorab-Notiz bestätigt.

## Kontrollen
- K0: Zählregel S2 mit Gewicht 2 gibt γ_L = 1,864699764609372563527857, β_sym = 0,5494056409745289986679325 (Python und Wolfram gleich).
- K1: Σ 2·e^(−2ηk) = 1 gibt η = ½ ln 3 (Abweichung 4,5·10⁻⁴³).
- K2: alle 41 endlichen Lösungen in Wolfram nachgerechnet, 40 auf 10⁻¹⁵ gleich, F1-E-M2 auf 7·10⁻¹³ (dort NSum bis unendlich mit
  Meldungen zur langsamen Konvergenz der Integration; Vorab-Schranke 10⁻¹⁵ für diesen einen Wert verfehlt, ohne Einfluss auf das Urteil,
  der Wert liegt bei 0,797). Ein erster Wolfram-Aufruf mit zu kurzer Summe (Glieder unter M2 beginnen erst bei k = 4) gab für F3-A/B/C-M2
  abweichende Werte; er ist in `k935b_out.txt` vermerkt und zählt nicht.
- Sortenzahlen T_n aus der Formel von H640 für n = 4 bis 16 exakt (Werte 1, 2, 7, 111, 561 431 wie dort), darüber die Näherung der
  Vorab-Notiz; deren Abweichung ist für n = 12 bis 16 kleiner als 10⁻⁴⁰.
- Numerik: nach dem ersten Lauf zwei Fehler im Skript behoben, bevor ein Urteil gelesen wurde: (1) bei sehr schnell wachsender Fläche
  (F3 mit A, B, C) meldete die Divergenzprüfung fälschlich „divergent“ (Überlauf zu −∞), (2) für F1-E-M2 reichte die Summe bis k = 4000
  nicht, der Rest wird jetzt nach Euler-Maclaurin addiert (γ verschob sich von 4,479113 auf 4,479217). Das Nullmodell lief erst nach einer
  Beschleunigung (Länge der Summen je Kombination nach dem mp-Lauf) vollständig; Definition unverändert. Der erste, unvollständige Lauf ist
  verworfen, nicht verschwiegen.
- Frame: die Turmzahlen sind algebraisch und frame-frei, verglichen wird nur β; die Übersetzung nach M ändert das Urteil nicht.

## Ergebnis
| Teil | Messwert | Kriterium | Entscheidung |
| --- | --- | --- | --- |
| a | I1 (F4, Dimension, M1 und M2), I2 (F4, Komponenten R, M1), I3 (F5, oktonionische Kopien, M1): \|β − β_sym\| = 3·10⁻³³ | Rest ≤ 10⁻²⁰ | erfüllt (nicht blind) |
| a, Zusatz | A: 3, 15, 255, 65 535 (Verhältnis 5, 17, 257, 65 537); B: 3, 9, 81, 6561 (Verhältnis 3, 9, 81, 6561); C: 1, 2, 7, 111, 561 431 | eine Kopienfolge gibt ohne Logarithmus auf jeder Stufe 2 | nein |
| b | 60 Kombinationen: 12 divergent (F1 und F4 mit A, B, C), 7 mit γ ≤ 1, 41 endlich (4 davon I1 bis I3); 37 übrige mit 29 verschiedenen Werten; 0 strenge Treffer, 0 im Fenster A; nächster Wert F2-A-M2 β = 0,547979 (1,33·10⁻³ unter ½ ln 3, außerhalb von Fenster A) | ≥ 1 strenger Treffer, p₁ ≤ 0,01, p₂ ≤ 0,01 | nicht erfüllt |
| Z1 | n_loc = 12 Werte in [0,45; 0,65], λ = 0,0048, p₁ = 1 (kein Treffer) | – | – |
| Z2 | 2000 Ziehungen (Saat 660): 3 mit mindestens einem strengen Treffer, p₂ = 0,0015 | – | – |
| c | keine Fundstelle führt eine Zahl von Kopien oder Sorten des Turms als Gewicht, Fläche oder Verzweigung einer Zählung | Fundstelle | nicht erfüllt |

Werte der Kopien-Folgen (A Kopien, B oktonionische Kopien, C Sorten), soweit endlich:

| Form | A (M1 / M2) | B (M1 / M2) | C (M1 / M2) |
| --- | --- | --- | --- |
| F1 Gewicht | divergent | divergent | divergent |
| F2 Information log₂ N | 0,662010 / 0,547979 | 0,650713 / 0,543161 | 0,617459 / 0,544380 |
| F3 Fläche aus dem Turm | 0,386801 | 0,442893 | 0,346891 |
| F4 Verzweigung | divergent | divergent | divergent |
| F5 Wachstum der Information | 0,575458 / γ ≤ 1 | **β_sym (I3)** / γ ≤ 1 | 0,457355 / γ ≤ 1 |

Strukturzahlen (D Dimension, E |Σ_n|, F Komponenten): F4 mit D gibt β_sym (I1), F4 mit F unter M1 β_sym (I2); F3 mit D (M2), E und F gibt
0,475704 (die Fläche wird linear, das ist der Wert aus H492, γ = log₂ 3); F4 mit E gibt 0,710341 (Gewicht 6, H615); alle übrigen liegen zwischen
0,39 und 0,81 (Tabelle in `k935_out.txt`).

## Warum es nicht trägt
Die Zählregel braucht ein Gewicht, das je Spin beschränkt bleibt. Die Zahl der Kopien wächst doppelt exponentiell (4^R − 1 mit R = 2^(n − 4)),
als Gewicht oder Verzweigung divergiert die Summe für jedes γ. Erst der Logarithmus macht sie zählbar, und dann ist das Verhältnis zweier
Stufen log N_{n+1}/log N_n = 2R/R = 2 (exakt für 3^R, nur für große n für 4^R − 1 und die Sorten): die Zahl 2 ist die Verdopplung der
Komponenten R ↦ 2R, also die Cayley-Dickson-Verdopplung, dieselbe 2 wie Dimension 2^(n+1)/2^n. Wo die Kopien selbst eingehen (F2, F3, F5 mit A
und C), liegt kein Wert näher als 1,3·10⁻³ an einer der zwei Zahlen. Im Nullmodell trifft der Katalog in 0,15 % der Ziehungen zufällig streng;
ein echter Treffer wäre also nicht leicht durch Suche zu erklären gewesen, es gab aber keinen.

## Lesart
Die 2 der Zählregel und die 2 des Turms sind dieselbe Zahl nur in der Form „Gewicht = Verhältnis aufeinanderfolgender Stufen“ (I1 bis I3),
und das ist die schon bekannte Lesart „Spin = Zahl der Verdopplungen“ (r67.3, H356) in anderer Schreibweise. Die eigentlichen Turmzahlen
(3, 15, 255; 3, 9, 81; 1, 2, 7, 111) legen keine Zählregel fest. Gesetzt bleiben: das Gewicht 2 je Spin (C1, im Bestand aus den zwei
harmonischen Moden des Kerns, H474), die Casimir-Fläche, die Form „Summe = 1“.

Nachträglich (kein Befund): Der nächste Wert F2-A-M2 (Information log₂(4^R − 1) je Stufe, Spin = Verdopplungen) liegt 1,4·10⁻³ unter β_sym,
und 1,3·10⁻³ unter ½ ln 3 (etwa dreizehn Reste); ohne Vorab-Kriterium und mit p₂ des Katalogs ist das keine Spur.

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). S2 bleibt gesetzt, β_sym Zählpostulat, ½ ln 3 Alternativlesart. Register v5.16.0 unverändert,
OP1 bis OP5 offen.

## Mögliche nächste Frage (nicht gerechnet)
Ob die Zahl der Sorten je Bahnlänge (H640: Bahnlängen 24, 36, 216, …) als Zustandssumme statt als Gewicht eine endliche Zählung ergibt, bräuchte
eine eigene Vorab-Notiz; nach diesem Befund ist Erfolg unwahrscheinlich, weil auch dort die Zahlen doppelt exponentiell wachsen.
