# H415 · Sind S10 (Stromerhaltung beim Spalten) und S2 (Zählregel) verträglich, und folgt eine aus der anderen? Ergebnis

04.12.2026. Die Vorab-Notiz `Vorab_H415.md` (81ddadc) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k643_katalog.md`.
- Rechnung: `k643_test_h415.py` → `k643_out.txt`.
- Wolfram-Gegenprobe: `k643b_gegenprobe.wl` → `k643b_out.txt`, über den Wolfram-Evaluator. Rückgabewert Null; die Warnungen `Symbol::undefined2` und `General::messages` haben keine Folge für die Werte.
- Qiskit: `k643c_qiskit.py` → `k643c_out.txt`. Die Kette aus K1 als Schaltung mit zustandsabhängigen Drehungen, k = 1 … 6.

Python und Wolfram stimmen in allen gemeinsamen Größen überein. Beide rechnen:
- A1 und A2 (Nullreste);
- die Summen in K1 und den Schluss in K2;
- die Summen und die Drift-Nullstelle in K3;
- die Lesarten aus K4.

Nur Python rechnet die Abstände (Totalvariation) zu glatt und Casimir, den Drift-Scan über 2000 Zustände und die Tabelle zu K4 (ii). Qiskit bestätigt die Verläufe der Kette auf 7·10⁻¹⁶; bei m = 0 trifft es H356 (2^(−k)).

## Urteil: widerlegt

S10 und S2 sind außer bei Stärke m = 0 unverträglich, und keine folgt aus der anderen. Der Bestand benutzt für M nur m ≠ 0 (β_sym oder m_M = 2β/(1 + β²)), und dort schließt die stromerhaltende Kette nicht. Eine Regel, die die Zählung (fair) von der Messung (stromerhaltend) trennt, steht nicht im Bestand. Beide Einträge bleiben, die Spannung ist jetzt gerechnet.

## Was die Rechnung zeigt

**A (nicht blind, exakt):**
- Das Gemisch aus H345 gibt für k + 1 gleiche Ausgänge a^{k+1} + b^{k+1} mit a, b = (1 ± m)/2.
- Die Summe über k ≥ 1 ist 4/(1 − m²) − 3, also Summe − 1 = 4m²/(1 − m²). Null ist das nur bei m = 0, wie in H356.
- Die Bayessche Fortschreibung von z unter S10 gibt in allen 126 Verläufen mit n ≤ 6 exakt das Gemisch. z ist die Differenz der Wahrscheinlichkeiten der beiden Zweige.
- Unter S10 ist der Drift E[z′] − z = 0 an jedem Knoten. Mit fairen Gewichten ist er −m²z(z² − 1)/((mz)² − 1), also ungleich null.

**K1, Zählkette aus S10 (blind):**
- Die Summe ist 1,167 bei m = 0,2, 2,729 bei β_sym, 10,91 bei m_M und 1652 beim Kern.
- Normiert ist der Abstand zur Casimir-Verteilung (Totalvariation) bei jedem m > 0 aus dem Katalog größer als bei der fairen Kette (0,0492). Bei β_sym ist er 0,378; der Abstand zur glatten Kette ist dort 0,337.
- Die Verteilung ist nicht geometrisch.
- Rückwärts bestimmt, zählt nicht: Das erste Glied trifft das Casimir-p₁ bei m = 0,3136. Diese Stärke steht nicht im Bestand.

**K2, Schluss erzwingt m (blind):**
- Die Kette schließt nur bei m = 0.
- Für die Zählung von M hat der Bestand dort keine Stärke. m = 0 kommt nur als erster Stoß aus dem reellen Feld vor (H324).

**K3, folgt eine aus der anderen? (blind):**
- In der Familie w(η) aus H359 steigt die Summe mit s monoton. Summe = 1 bei μ ≠ 0 gibt es nur bei s = 0 (Gewichte ½), nicht bei s = 1 (S10).
- Der Drift hat in 2000 Zufallszuständen genau eine Nullstelle, s = 1.
- „Summe = 1, zwei Ausgänge“ mit den Erhaltungssätzen der Feldgleichung (H359 B, ½ : ½) führt also zu s = 0, nicht zu S10.
- Umgekehrt legt S10 s = 1 fest. Daraus folgt a^{k+1} + b^{k+1}, eine Summe zweier geometrischer Folgen. Die Form 2x^{k+1} von S2 gibt es nur bei m = 0.
- Der Faktor 2 (zwei Ausgänge) kommt aus den zwei Schritten ±σ der Feldgleichung, nicht aus S10.

**K4, andere stromerhaltende Lesarten (blind, Fassungen im Katalog festgelegt):**
- **(i) Gewichte aus ⟨z⟩:**
  - ⟨z⟩ ist bei jedem Schritt 0, die Gewichte sind also ½. Die Kette schließt für jedes m und ist die faire Kette.
  - Der Strom bleibt aber nur im Mittel über alle Zweige erhalten, nicht an jedem Knoten (Drift −0,085 bei β_sym). S10 wirkt hier nicht.
- **(ii) Stromwechsel:**
  - P(T = 2r + 2) = 2·C_r·(ab)^{r+1}, Gesamtmasse 1 − m. Die Kette schließt nur bei m = 0, und dort wegen des langen Schwanzes sehr langsam.
  - Bei m_M ist der Abstand zu glatt 0,422 und zu Casimir 0,373.
- **(iii) Norm des Zweigs:** Sie ist identisch mit K1 und keine eigene Kette.

**Katalog (blind):**
- Für M nennt der Bestand zwei Stärken:
  - β_sym in der Liste aus H356 und in H359 D;
  - m_M = 0,8440405 in H324, H343 und H345.
- Für den Kern kommt tanh(3·artanh m_M) dazu.
- Eine Regel, wann S10 und wann S2 gilt, steht nirgends. Die Spannung ist nur benannt (H359 Nachtrag; H356: keine Regel, die M eine solche Kette zuschreibt).

## Abgleich mit dem Kriterium
Beide Bedingungen für „widerlegt“ treffen zu:
- Für jede Stärke m ≠ 0, die der Bestand benutzt, schließt die S10-Kette nicht. Von den Lesarten aus K4 schließt nur (i), und dort wirkt S10 nicht.
- Eine Trennung der Bereiche folgt nicht aus dem Bestand.

„Trägt teilweise“ trifft nicht zu: Der Faktor 2 je Spin kommt nicht aus S10, sondern aus den zwei Schritten der Feldgleichung. Die geometrische Form gibt es nur bei m = 0, wo S10 leer ist.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Unter S10 ist die Kette ab dem reellen Feld exakt das Gemisch aus H345 (Bayes = Gemisch).
  - Sie schließt genau bei m = 0.
  - Die Erhaltungssätze der Feldgleichung zusammen mit dem Schluss wählen s = 0, also faire Gewichte. S10 wählt s = 1. Das sind zwei verschiedene Punkte derselben Familie.
- **Gesetzt (bleibt):** S2 und S10, beide unverändert.
- **Nachträglich:**
  - Die einzige gerechnete Lesart, unter der beide zugleich gelten, ist K4 (i): Die Zählung sieht das Ensemble aller Zweige (Gewichte aus ⟨z⟩ = 0, faire Kette), die Messung sieht den einzelnen Zweig (S10).
  - Das wäre eine neue Regel „Zählung vor dem Zweig, Messung im Zweig“. Sie steht nicht im Bestand und wird nicht übernommen. Sie würde die Seed-Liste um einen Eintrag erhöhen, falls man sie bräuchte.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.** S2 und S10 bleiben. Die Spannung zwischen ihnen ist gerechnet: Verträglich sind sie nur bei m = 0 oder unter der nicht übernommenen Regel aus K4 (i).

## Grenzen
- K4 (ii) und (iii) sind Fassungen der Rechnung (siehe `k643_katalog.md`, „Festlegung der Lesarten“). Andere Fassungen sind nicht geprüft.
- In K3 wurde die Summe nur für s ∈ (0,01; 3] gescannt, mit höchstens 200 000 Termen; der Drift nur für s ≤ 6.
- K2 meldet drei Gitterpunkte mit |Summe − 1| < 10⁻⁹. Das sind Punkte mit m ≲ 3·10⁻⁵, keine zweite Nullstelle.
- Der Katalog ist gezielt. Nicht gelesen sind unter anderem das Register-JSON, die Rundentexte, H316 und H386 (siehe „Nicht gelesen“).

## Bilanz der Seed-Tests nach H406 (H407–H415)
- **H404–H406:** Die Seed-Liste sank von 11 auf 9 Setzungen.
- **H407–H411 (CT-003):** CT-003 wurde auf ein Bit verkleinert. Die Seed-Liste blieb gleich.
- **H413, H414 (S11):** zweimal widerlegt; S11 wurde nur umbenannt (Zweig, CP mit G = 1, Träger s).
- **H415 (S10, S2):** widerlegt, Spannung gerechnet.
- **Muster:** Die drei letzten Angriffe auf die Seed-Liste fanden nur Umbenennungen oder Spannungen. Die verbleibenden Setzungen sind untereinander unabhängig, soweit der Bestand sie heute fasst.

## Weggabel (für den Autor)
(a) **Runde v5-r15 bauen (Empfehlung):** mit H414, H415, den Berichtigungen aus H414 und der gerechneten Spannung S10/S2.
(b) **Regel „Zählung vor dem Zweig, Messung im Zweig“ prüfen:** Folgt sie aus S6 oder H343 (Strom unter dem Fluss exakt, beim Spalten nur im Mittel)? Bei Erfolg wären S2 und S10 verträglich, ohne neuen Eintrag.
(c) **Nächster Seed-Eintrag:** Z4 (λ = ⅔, Anteils-Lesart) mit Z2 (Variante V8).
