# H405 · Ist die Hand der Feldgleichung (S5) eine eigene Wahl neben S6, oder eine Konvention, die mit der Uhr gemeinsam spiegelt? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H405.md` (f869f2f) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k633_katalog.md`. Er enthält 17 Objekte mit einer Hand und die Tabelle D.
- Rechnung: `k633_test_h405.py` → `k633_out.txt`.
- Wolfram-Gegenprobe: `k633b_gegenprobe.wl` → `k633b_out.txt`. Rückgabewert Null, nur eine Lint-Warnung des Evaluators.

Python und Wolfram stimmen überein in:
- Teil A,
- den Spektren und Anomaliekoeffizienten aller vier Q-Varianten,
- der Identität Q(e₈) − ½ = (i/3)G je Kombination,
- einem σ-Fall.

Nur in Python gerechnet sind die vollen Fallzahlen von B2/B3, Jc, H278 und Brannen. Qiskit wurde nicht eingesetzt.

## Urteil: trägt teilweise

Die **absolute** Hand ist Konvention. Es bleibt aber **eine relative Hand**, die kein anderer Eintrag nennt: die zwischen der Feldgleichung D_θ und der Ladung Q. S5 wird damit schärfer gefasst, entfällt aber nicht. Die Zahl bleibt bei 10.

**Was trägt:**
- **Erzeuger (A):** Der Erzeuger von D_θ ist eindeutig G. Der Kommutant der Symbole hat Dimension 1, und antisymmetrisch ist nur G. Für die gespiegelte Gleichung ist es entsprechend KGK. Der Teil „G = Erzeuger von D_θ“ in S5 ist damit hergeleitet (wie in H345).
- **Gemeinsame Spiegelung (A, B):** K bildet Hand und Uhr gemeinsam ab: R(e₈) → −L(e₈), G → KGK, D_θ → D_θ^R. Unter K spiegelt der ganze geprüfte Bestand mit, und jede Relation bleibt erhalten:
  - **Ladung (B1):** Q → Q′_K hat dasselbe Spektrum 0, ⅓, ⅔, 1 mit den Dimensionen 1, 3, 3, 1, und die Farbe vertauscht mit K. Die Anomalie-Auswahl wandert von ±iL nach ±iR. Die gewählten Ladungspaare {0, ⅔} und {⅓, 1} sowie die Koeffizienten (0, 0, 0) bzw. (±3/2, ∓1/2, 0) bleiben gleich.
  - **Wörterbuch (B2):** Die Prüfgleichung und σ = ℓ sind in allen 48 Fällen je Lage erhalten. Auch die Lage bleibt erhalten.
  - **δ_CP (B3):** sin δ_CP relativ zur gespiegelten Einheit ist unverändert (−0,9799 bzw. −0,9508).
  - **Übrige Objekte (B4):** Jc → −L(e₈). Die Brannen-Wurzelmenge ist symmetrisch. Spektrum und Kommutant von KGK sind wie bei G.
- **Folge:** Die Frage „L oder R“ für sich allein ist eine Namenswahl (wie r59.4/r59.12). Sie zählt nicht als Eintrag (Abgrenzung aus der Vorab-Notiz).

**Was nicht trägt:** Teil C findet vier relative Hände.
1. **Phase-i gegen Algebra-i:** Gemischte Paare drehen σ. Diese Hand legt S8 fest (bestehender Eintrag).
2. **δ_CP-Vorzeichen:** Es hängt an der Matrixkonvention, der Lage und dem Wörterbuch. Das steht in S4, S8 und H266/H268, unter K allein ändert sich nichts. Auch das sind bestehende Einträge.
3. **Hand der Anomalie-Auswahl gegen D_θ:** Kein Ergebnis hängt daran. Die Auswahl hängt nur an Q (r59.12 (b): „bis auf den Frame-Spiegel“).
4. **D_θ gegen Q:** Die exakte Identität **Q(e₈) − ½ = (i/3)·G** aus H334 gilt nur, wenn D_θ und Q dieselbe Hand haben, also (L, Q) oder (R, Q′_K). In der gemischten Kombination ist der Rest 1,41 (Wolfram: False).
   - Die Koeffizienten L : R = 1 : 2 stehen in Q (r35.1(d)) und in G (H345) unabhängig voneinander.
   - Der Bestand stellt beide Objekte getrennt auf. Keine Regel verlangt, dass sie dieselbe Hand haben. Die Identität zeigt nur, dass sie es tun.
   - Diese relative Hand ist messbar und steht in keinem anderen Eintrag.

Nach dem Vorab-Kriterium ist das „trägt teilweise“: Eine relative Hand ist messbar, und sie folgt nicht aus einer Regel, die selbst keine Setzung ist. Nicht „widerlegt“, denn die relative Hand ist nicht frei. Sie ist durch die beiden Definitionen festgelegt, und die Identität verbindet sie. Offen ist nur, ob dahinter ein gemeinsamer Grund steht.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - G ist der Erzeuger von D_θ.
  - K ist eine Spiegelung des ganzen geprüften Bestands: Hand, Uhr, Ladung, Anomalie-Auswahl, Wörterbuch, Lage und δ_CP spiegeln gemeinsam.
  - Die absolute Hand ist Konvention.
- **Gesetzt (S5, neu gefasst):** „Die Feldgleichung D_θ und die Ladung Q haben dieselbe Hand.“ Gleichbedeutend: Die Gewichte L : R = 1 : 2 in Q und in G liegen auf derselben Seite, sichtbar in Q(e₈) − ½ = (i/3)G (H334).
- **Nachträglich:**
  - S5 sagte bisher „Hand von G = Hand von D_θ“. Das ist hergeleitet (A). Die eigentliche Setzung hinter S5 ist die relative Hand zur Ladung.
  - Da die Anomalie-Auswahl nur an Q hängt, ist die Hand der Feldgleichung über diese Identität an die anomaliefreie Wahl gekoppelt. Gesetzt wird damit, dass G und Q aus derselben Konstruktion stammen.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 10 strukturelle Setzungen.** S5 ist neu gefasst als „Feldgleichung und Ladung Q haben dieselbe Hand (Gewichte 1 : 2, Q(e₈) − ½ = (i/3)G, H334); die absolute Hand ist Konvention (H405)“. Das ist eine Umbenennung mit schärferem Inhalt, kein Wegfall.

## Grenzen
- Nicht gerechnet: der Turm-Drehsinn (r59.4/r59.12, nur katalogisiert) und der Aufbau von N̂ (nur über das Spektrum geprüft).
- Die Varianten von K sind nur mit den Umbenennungen geprüft, die der Bestand nahelegt (Q′_K, Q′_Kc, Q_c).
- Einige Fundstellen im Katalog sind aus Ergebnis-Notizen übernommen. Das ist je Zeile vermerkt.
- Die Identität aus H334 nutzt das äußere i der Ladung. Die Uhr-Einheit I ist dort nicht eingesetzt (H343).

## Weggabel (für den Autor)
(a) **Gemeinsamen Ursprung von 1 : 2 prüfen (Empfehlung).** H406 fragt, ob die Gewichte L : R = 1 : 2 in Q (Ladung, r35) und in G (Feldgleichung, −L(e₈)(½ + J)) aus derselben Konstruktion folgen. Das wäre etwa der Fall, wenn Q eine Funktion von G wäre oder beide aus einem gemeinsamen Erzeuger kämen. Wenn ja, entfällt S5, und die Zahl sinkt auf 9. Das ist der letzte offene Rest von S5.
(b) S5 in der neuen Fassung stehen lassen und mit Erkundung, H404 und H405 die Runde v5-r12 bauen.
