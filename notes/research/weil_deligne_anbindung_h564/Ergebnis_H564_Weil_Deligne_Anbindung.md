# Ergebnis H564 (k833): Weil–Deligne-Anbindung – q = 3 ist das Gewicht ½ unter neuem Namen

**11.12.2026. Vorab-Notiz `Vorab_H564_Weil_Deligne_Anbindung.md` (Commit df40e0e, vor der Rechnung; Teil a nicht blind).
Skript `k833_test_h564.py`, Ausgabe `k833_out.txt` (14 PASS, 0 FAIL). Gegenprobe `k833b_gegenprobe.wl`, Ausgabe `k833b_out.txt`
(Wolfram 15, MCP-Kernel, alle Werte gleich).**

**Urteil: nur umbenannt** (a erfüllt, b, c und d nicht erfüllt).

## Befunde
**Teil a (HC + Gewicht, exakt, nicht blind).** Für jede lineare Involution J mit HC C = ½(1+J), A = ½(1−J) und jedes N = A X C gilt
exakt N² = 0, J N J = −N und (1 + wJ) N (1 + wJ)⁻¹ = q⁻¹ N mit q = (1+w)/(1−w) = e^{2 artanh w}. Das Gewicht der Feldgleichung zerfällt
exakt als ½ + J = J·(1 + ½J): eine Involution (Ordnung 2, wirkt auf N als −1) mal einem Schub mit q = 3. Mit σ = J gilt auch die zahme
Relation F σ F⁻¹ = σ = σ³. **Der HC trifft die Definition D1 (und D2) also für jedes Gewicht w; der Bestand wählt über H288 w = ½, also
q = 3.** Umgekehrt gehört zu jeder Primzahlpotenz ein Gewicht: q = 2, 3, 4, 5, 7, 8, 9 ↔ w = ⅓, ½, ⅗, ⅔, ¾, 7/9, ⅘.

**Teil b (Registerwert, nicht erfüllt).** β_sym = 0,5494056 als Geschwindigkeit gibt q = 3,43858, als Rapidität (Vergleich wie H271)
q = 3,000597. Keine Lesart des Registerwerts ist eine Primzahlpotenz. Genau q = 3 gibt die Alternativlesart ½ ln 3 (H271), die
schon bekannt ist. Die Forderung „q ist Primzahlpotenz“ würde also die Weggabel H271/H491 zugunsten von ½ ln 3 entscheiden. Einen
Grund im Bestand für diese Forderung gibt es aber nicht (kein endlicher Körper, keine Charakteristik p).

**Teil c (Stelle H559, nicht erfüllt).** Die Eigenachse des Deckel-Elements u_D = j + i ist die symmetrische Kopplung k (H560):
[k, u_D] = −2u_D, exp(s k) u_D exp(−s k) = e^{−2s} u_D, und der Blattwechsel Ad(k) schickt u_D auf −u_D. Die Stelle hat also exakt die
Form eines Weil–Deligne-Paars mit Monodromie-Vorzeichen, aber q = e^{2η} ist frei. An den dokumentierten Punkten: Ziel η_t q = 3,43858
(gleich wie Teil b, weil cosh 2η_t = γ_L), c1 q = √3 + √2 = 3,14626, c2 q = 6,37203. Keine Primzahlpotenz. q = 3 an der Stelle
verlangte cosh 2η = 5/3, also β = ⅘, weit weg vom Fenster.

**Teil d (Sedenionen, blind, nicht erfüllt).** Alle 336 Leck-Scherungen M = L_x L_y (84 Basis-Nullteiler wie k506) sind nilpotent und
**rein J-gerade** (JMJ = M exakt, J-ungerader Anteil 0 in allen 336 Fällen). Sie bleiben ganz in den Richtungen und vertauschen mit J.
(1 + ½J) skaliert sie deshalb nicht; kein Bestandspaar (F, M) mit q = 3 entsteht hier. (Die Zeile „J-ungerade Teile mit M_odd² = 0:
336/336“ der Ausgabe ist leer, weil M_odd = 0.)

**Bericht.** Sphaera-Kaskade: Jede geschachtelte Folge von Unterräumen mit Graduierung F = diag(1, Q, Q², …) und Absenkung N erfüllt
D1 für jedes Q. Sie trifft die Definition also, wählt aber kein q. D3 (Rang-1-Modifikation) trifft der Deckel u² = 0 (H559). D4
(rationale Slope) trifft die Wandkette nicht, weil τ₀/2π irrational ist (k793).

## Lesart
- **Hergeleitet (exakt, zwei Werkzeuge):** Der HC zusammen mit dem Gewicht ½ der Feldgleichung (H288) ist genau ein Weil–Deligne-Paar
  mit q = 3 und Monodromie der Ordnung 2. Die Stelle (H559) hat dieselbe Form mit Achse k und freiem q.
- **Nur umbenannt:** q = 3 ⇔ w = ½ ⇔ Tiefe ½ ln 3 ⇔ Ladungsverhältnis 3 : 1 (H288, k505 nannte schon „3 : 1 = e^(2 p0)“). Die Sprache
  „Frobenius mit q = 3“ fügt keine Zahl hinzu.
- **Nicht hergeleitet:** ein Grund, warum q eine Primzahlpotenz sein soll. Ohne ihn trennt die Anbindung Z1 und ½ ln 3 nicht.
- **Nachträglich (kein Befund):** Die zweite Bestandszahl ⅔ (K, λ) gibt als Gewicht q = 5. Der Bestand trägt also, als Gewichte
  gelesen, die zwei kleinsten ungeraden Primzahlen 3 und 5. Das ist ohne Look-elsewhere-Behandlung (sieben Gewichte, viele kleine
  Primzahlpotenzen) und nur notiert.

## Bilanz
- **Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen); Z1 bleibt gesetzt. Register v5.13.0 unverändert. OP1 und H543 offen.
- **HC, Sphäre und andere Teile gegen die Definitionen (Auftrag Marc):** HC trifft D1/D2 (mit dem Gewicht der Feldgleichung q = 3),
  die Sphaera-Kaskade trifft D1 ohne Auswahl, der Deckel D3, die Leck-Scherung D1 nicht (J-gerade), die Wandkette D4 nicht.
- **Möglicher Folgetest:** ein Bestandsgrund für eine endliche Struktur mit 3 Elementen (ℤ₃ der Kopien, H241) als „Restklassenkörper“;
  das wäre eine neue Setzung und gehört vorher zur Entscheidung des Autors.
