# H413 · Sind S3 (Re-Baum π/6 mit gemeinsamem Versatz) und S11 („N̂ reell“) am Rand b = 0 eine Setzung? Ergebnis

04.12.2026. Die Vorab-Notiz `Vorab_H413.md` (a6d27de) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k641_katalog.md`.
- Rechnung: `k641_test_h413.py` → `k641_out.txt`.
- Wolfram-Gegenprobe: `k641b_gegenprobe.wl` → `k641b_out.txt`. Exakt für A, die reelle Lösung von N̂ und K3. Gerechnet über den Wolfram-Evaluator, nicht lokal. Warnungen `Symbol::undefined2` und `General::messages` ohne Folge für die Print-Werte.

Python und Wolfram stimmen in allen verglichenen Größen überein. Nur in Python gerechnet sind:
- der Darstellungsscan in K1;
- die Zufallsfamilien in K2;
- die Schar der verallgemeinerten CP-Bedingung.

Wolfram bestätigt aus der Familie nur zwei Punkte, beide innerhalb der Spannweite aus Python. Qiskit kam nicht zum Einsatz.

## Urteil: widerlegt

S11 bleibt eine eigene Setzung. Keine ihrer zwei Rollen folgt aus S3 oder den übrigen Einträgen:
- **R1, Zweig:** Den Zweig wählt der gemeinsame Versatz nur, wenn beide Sektoren in derselben Orientierung gelesen werden. Das ist die neue Regel σ_Re = σ_Im aus H378, also eine Umbenennung.
- **R2, Form:** Die reelle Form ist nicht erzwungen, und sie ändert die Messgrößen.

Nachträglich zeigt die Rechnung einen strukturellen Grund, warum der Re-Baum auf dem Rand b = 0 liegt. Der Grund wählt aber nichts und senkt die Zahl der Einträge nicht.

## Was die Rechnung zeigt

**A, Symmetrien und Bereiche (nicht blind, exakt):**
- Für K = ⅔ gilt b² = cos δ · cos(δ + π/3). Allgemein gilt b² = −(a²/2)·o_p·o_q, mit o = cos(δ + 2πk/3) für die beiden nicht kleinsten Wurzeln.
- b² ≥ 0 gilt auf [0, π/6]. Bei π/6 − x ist b² = +0,0350, bei π/6 + x ist b² = −0,0335.
- Spektrumerhaltend sind die D3-Elemente δ ↦ ±δ + 2πk/3. Z2 (δ ↦ π/3 − δ) bildet die Wurzeln r auf 2 − r ab. Die Spiegelung um den jeweiligen Baum ist für keinen der beiden Bäume eine Symmetrie des Spektrums.
- Unter D3 × D3 bleibt ein gemeinsamer Versatz nur für 18 der 36 Elemente erhalten. Das ist genau die Diagonale ε_Re = ε_Im. Unter Z2 ist ein gemeinsamer Versatz nicht kovariant.

**K1, Zweig aus dem gemeinsamen Versatz (blind):**
- **Lesart der Vorab-Notiz** (Versatz im Brannen-Winkel, je Sektor eine Darstellung (ε, k)): Positivität im Im-Sektor wählt den Re-Datenzweig bei 18 von 36 Darstellungswahlen. Es sind genau die mit ε_Re = ε_Im.
  - Auch das Vorzeichen von φ, das die Positivität erzwingt, hängt von ε_Im ab.
  - Die Regel σ_Re = σ_Im (H378) wählt in gleicher Darstellung π/6 − |φ| in 52 von 52 Fällen und π/6 + |φ| in keinem. Sie ist dieselbe Gleichsetzung der Orientierungen.
- **Lesart des Bestands** (gemeinsame Drehung des Feldwinkels d, H221, H273, k490): Beide Re-Minima bleiben gleich tief. Die Positivität wählt nur im Im-Sektor (φ > 0). Wie die Z2-Etiketten der beiden Sektoren verknüpft sind, ist Konvention.
- K1 ersetzt R1 also nur mit einer zusätzlichen Regel, die beide Sektoren gleich orientiert.

**K2, reelle Form (blind):**
- Die allgemeine komplex-symmetrische (Majorana-)Form mit den Symmetrien aus k262 und den Brannen-Eigenwerten hat eine Lösungsfamilie. Sie ist 4-dimensional bei gleichem Betrag der Diagonale und 3-dimensional bei exakt gleicher Diagonale.
- Auf der Familie ändern sich die Messgrößen. Das sind Stichproben, also untere Schranken der Spannweite:

  | Größe | Spannweite in der Stichprobe | reelle Lösung |
  |---|---|---|
  | sin²θ₁₃ | 0,014 bis 0,151 | 0,01426 |
  | sin²θ₁₂ | 0,215 bis 0,324 | 0,32369 |
  | sin²θ₂₃ | 0,03 bis 0,98 | 0,5 |
  | sin δ_CP | −1 bis +1 | ±1 |

- Die Majorana-Invarianten variieren ebenfalls.
- Hermitesche Vergleichsform: Die Familie ist 1-dimensional. θ₁₃ und θ₁₂ bleiben fest, θ₂₃ und δ_CP sind frei.
- Die reelle Lösung ist der Schnitt mit der verallgemeinerten CP-Bedingung bei G = 1 (Ortsraum-Konjugation, die μτ-artige Involution aus k262b und H8).
- Keine Bestandsbedingung schränkt die Familie darauf ein:
  - S1 (J) wirkt im Bestand auf (δ, φ), nicht antilinear auf N̂.
  - S6 und S8 legen nur das i fest.
  - Eine „CP-Fairness“ setzt die reelle Form schon voraus.
- K2 ersetzt R2 nicht. Die reelle Form ist keine Konvention, denn sie bestimmt θ₁₃, θ₂₃ und δ_CP mit.

**K3, Baum und Rand (blind gerechnet, Faktorisierung nachträglich gefunden):**
- Die Vorab-Notiz hatte zwei Größen verwechselt. Das Vakuumminimum π/6 aus H273 ist ein Versatz (φ_Re* = π/6, also δ = 0, dort b² = ½), nicht der Baum. Im Versatz hat e_Re bei b² = 0 einen Knick am Maximum.
- Auf Baumniveau fallen beide Bedingungen trotzdem zusammen. Mit o = cos(δ + π/3) gilt:
  - V_Re(δ) = cos 2(δ + π/3) = 2o² − 1, also V′ = −4 sin(δ + π/3)·o;
  - b² = cos δ · o.
- Der Baum (stationärer Punkt von V_Re) und der Rand b = 0 sind dieselbe Nullstelle o = 0. Auf [0, π/3] ist das nur π/6.
- Bei K = 0,6, ⅔ und 0,7 liegt die Nullstelle von b² jeweils bei π/6. Das gilt unter der Annahme, dass das Potential nicht von K abhängt; k490 rechnet nur bei K = ⅔.
- K3 erklärt also, warum der Re-Baum auf dem Rand liegt, und hängt dabei nicht an K = ⅔. Die Zweigwahl lässt K3 offen, und R2 bleibt.

**Katalog (blind):**
- S11 wird in zwei Rollen benutzt:
  - als Zweigwahl im Re-Sektor (H245, H357, H378);
  - als Form von N̂, aus der die Mischung folgt (H173, k262, Register-Mischung über H246–H269).
- Der Bestand definiert den gemeinsamen Versatz als Drehung des Feldwinkels d (H221, H273), nicht vorzeichenbehaftet im Brannen-Winkel je Sektor.
- Eine Bedingung an die Phasen von N̂ steht nur in der Ein-Feld-Form selbst (H173, H158/k278). Sie ist dort als Setzung geführt.

## Abgleich mit dem Kriterium
Zwei Bedingungen für „widerlegt“ treffen zu:
- Der Bestand definiert den Versatz nicht sektorübergreifend vorzeichenbehaftet; K1 wählt nur mit gleicher Orientierung.
- Die reelle Form ist nicht erzwungen und ändert Messgrößen.

Die dritte Bedingung trifft nicht zu: Der Rand und der Baum fallen strukturell zusammen, nicht zufällig und nicht nur bei K = ⅔. Das ist aber kein Teil der Kriterien für „trägt“, weil keine Rolle von S11 dadurch wegfällt. Eine „trägt teilweise“-Lesart über σ_Re = σ_Im wäre eine reine Umbenennung von R1; R2 bliebe ohnehin.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Ein gemeinsamer Versatz ist nur unter der Diagonale ε_Re = ε_Im von D3 × D3 wohldefiniert.
  - Die reelle Form von N̂ ist ein Punkt einer 3- bis 4-dimensionalen Familie. Auf der Familie ändern sich θ₁₃, θ₁₂, θ₂₃ und δ_CP.
- **Gesetzt (bleibt):**
  - S11, mit zwei Rollen: Zweig (gleichwertig zu σ_Re = σ_Im) und reelle Form (gleichwertig zur CP-Bedingung mit G = 1).
  - S3 unverändert.
- **Nachträglich:**
  - Der Re-Baum π/6 und der Rand b = 0 teilen den Faktor o = cos(δ + π/3). Der Baum liegt also nicht zufällig auf dem Rand.
  - Das Vorzeichen φ > 0 aus H245 gilt in der Lesart „Drehung des Feldwinkels“. Liest man den Versatz im Brannen-Winkel, hängt es von der Darstellung ab.

## Berichtigungen
- **Vorab_H413, Teil K3:** „π/6 als Vakuumminimum aus H273“ meint den Versatz φ_Re* = π/6 (δ = 0), nicht den Baum. Der Baum ist der stationäre Punkt von V_Re bei φ = 0. Beides ist im Skript getrennt gerechnet.
- **Vorab_H413, Ausgangslage:** Der Im-Gegenzweig ist π/4 + φ, nicht π/12 + φ.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.** S11 wird genauer gefasst: Sie trägt zwei Rollen, den Zweig (gleichwertig zu σ_Re = σ_Im) und die reelle Form (gleichwertig zur CP-Bedingung mit G = 1, wirkt auf θ₁₃, θ₂₃ und δ_CP).

## Grenzen
- Die Spannweiten in K2 stammen aus Zufallsstarts (Levenberg–Marquardt) und sind untere Schranken. Die Familie verlangt Singulärwerte gleich |r_k|; reelle Lösungen mit anderen Vorzeichenmustern sind nicht einzeln aufgezählt.
- Die Zuordnung der kleinsten Masse zu w = (1, 0, 1)/√2 (TM1, H173) ist übernommen.
- Das Vorzeichen von sin δ_CP hängt von der Zuordnung der Zeilen und Spalten ab; |sin δ_CP| nicht.
- Die K-Unabhängigkeit in K3 setzt voraus, dass das Potential K-frei ist.
- Der Katalog ist gezielt; H320, H281 und `predictions/` wurden nur über Zitate gelesen (siehe „Nicht gelesen“ in `k641_katalog.md`).

## Weggabel (für den Autor)
(a) **Runde v5-r14 bauen (Empfehlung):** H412 und H413, die Berichtigungen und die genauere Fassung von S11.
(b) **S11 als CP-Bedingung mit G = 1 angreifen:** Prüfen, ob die μτ-artige Involution aus k262 und H8 die Bedingung G = 1 aus dem Bestand liefert. Bei Erfolg fiele R2. R1 (gleiche Orientierung) bliebe offen.
(c) **Nächster Seed-Eintrag:** S10 gegen S2 (faire gegen stromerhaltende Kette, V4).
