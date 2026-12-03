# H407 · Verbindet der Turm die Ladung und den Zeit-Erzeuger so, dass das ℂ-lineare Wörterbuch (S8) folgt? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H407.md` (2808d0c) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k635_katalog.md`.
- Rechnung: `k635_test_h407.py` → `k635_out.txt`.
- Wolfram-Gegenprobe: `k635b_gegenprobe.wl` → `k635b_out.txt`. Der Evaluator ist zustandslos; der Text ist aus den Print-Ausgaben mehrerer Läufe übertragen. Rückgabewert Null, nur `Symbol::undefined2` und `General::messages`. Zwei eigene Fehler der Gegenprobe (Sektorbasis, P₃) wurden korrigiert und wiederholt; das steht im Kopf der Datei.

Python und Wolfram stimmen in allen gemeinsamen Größen überein. Qiskit kam nicht zum Einsatz.

## Urteil: widerlegt

Teil (i) gilt nur als formale Turm-Regel. Teil (ii) scheitert auf genau den Sektoren, die die Brannen-Felder und Kantenströme tragen. Nach dem Vorab-Kriterium ist das „widerlegt“: Die Brücke Q − ½ ∝ i·G besteht nur auf 𝕆. S8 bleibt, die Zahl bleibt bei 9.

- **(i) Turm-Regel (teilweise nicht blind, exakt):**
  - Der Verflechter einer Verdopplungsstufe ist ab Dimension 8 eindeutig. Auf 𝕆 mit u = e₇ und allen sechs Paaren sowie auf 𝕊 mit u = e₈ und allen sieben Paaren ist die antisymmetrische Lösung eindeutig, nämlich ±G_u mit G_u = −½L(u) − R(u).
  - Mit nur drei Paaren (x ∈ Im ℍ′) ist der volle Lösungsraum 4-dimensional; im Ansatz span{L(u), R(u)} bleibt die Lösung eindeutig.
  - In Dimension 4 (ℂ ⊂ ℍ) ist das Gewicht von R frei, wie in H288.
  - e₇ ist eine Verdopplungseinheit von 𝕆₀, verträglich mit dem Bestandsturm: 𝕆₀ = ℍ ⊕ ℍe₇ mit ℍ = span(e₀, …, e₃), ebenso für die anderen drei Geraden, die e₇ nicht enthalten. Die Verdopplungseinheit des Bestandsturms selbst ist e₄.
  - Auf 𝕆 ist G_{e₇} auf jedem Sektor von Q(e₇) ein festes Vielfaches von i (q = 0, ⅓, ⅔, 1 ↔ g = +3/2, +½, −½, −3/2).
- **(ii) Sektorweise Bindung auf 𝕊 scheitert (blind):**
  - Von den Bestandsladungen vertauschen nur die beiden mit Achse e₈ mit G: Q_* = Q^L_{e₈} und Q^R_{e₈} (Rest 0). Q^L_u, Q^R_u mit u = e₇, e₁₅, 20 Zufallsachsen in Im H_n und die Kopienladungen ψ^k Q(e₇) ψ^{−k} vertauschen nicht.
  - Auf den Sektoren q = ⅓ und ⅔ von Q_* und Q^R_{e₈} hat G beide Vorzeichen, je dreimal +i/2 und dreimal −i/2. Nur auf q = 0 und q = 1 ist das Vorzeichen fest.
  - Die Generationsfelder U_k und Kantenströme K_a (H295, Lagen N und G) liegen genau auf q = ⅓ und ⅔, zu je ¼ auf den vier Zellen (q, g = ±½). Dort legt die Ladung das Vorzeichen von 2G gegen das äußere i also nicht fest.
  - Eine feste Bindung je Sektor gibt nur Q(e₈) = ½ + (i/3)G. Das ist nach v5-r04.26 nicht die Bestandsladung, und sein Spektrum 1, 7, 7, 1 unterscheidet sich von dem der Bestandsladung (2, 6, 6, 2).
- **Turm-Hebung von G_{e₇} nach 𝕊 (blind):**
  - Hebung als Cayley-Dickson-Multiplikation mit (e₇, 0): vertauscht nicht mit G, ½ + (i/3)·Hebung ist keine Bestandsladung (Abstand ≥ 0,94).
  - Diagonale Hebung diag(G_{e₇}, G_{e₇}): ½ + (i/3)·Hebung ist exakt Q^L_{e₇}, die Ladung, die die Kopie 𝕆₀ treu fortsetzt (r65.3(a)). Sie vertauscht aber nicht mit G (‖[Q^L_{e₇}, G]‖ = 1).
  - Eine dritte Hebung (Kontrollfall) trägt ebenfalls nicht. Der Verflechter auf 𝕊 mit u = e₇ hat keine antisymmetrische Lösung.
  - Es gibt also eine Turm-Hebung, die die Ladung trägt, und eine Ladung, die mit der Uhr vertauscht, aber keine, die beides tut.
- **(iii) Katalog (blind):**
  - Das i der Brannen-Phase und das Flavor-i sind im Bestand derselbe Operator I = ±2G auf 𝕊 (H295, H325). Das ℂ-lineare Wörterbuch ist dort ausdrücklich gesetzt.
  - Keines der beiden ist über die Ladung oder das äußere i definiert. Kein Skript projiziert Felder oder Ströme auf Ladungssektoren.
  - Eine Bestandsabbildung Q(e₇) → Ladung auf 𝕊 oder G_{e₇} → G gibt es nicht (H406 Katalog B5; V4100:1849–1851, „naive Cayley-Dickson embedding preserves colour but not charge“).

## Berichtigung zu H406 (Vorzeichen)
Die Ergebnis-Notiz H406 schreibt „Q(e₇) = ½ − (i/3)·G₈“ mit G₈ = −½L(e₇) − R(e₇). Richtig ist **Q(e₇) = ½ + (i/3)·G₈**:
- Aus G₈ = −i(N − 3/2) und Q = N/3 folgt 3Q − 3/2 = iG₈, also Q = ½ + (i/3)G₈.
- So steht es auch in den Ausgaben von H406 (`k634_out.txt` Z. 32: „Q(e7) − 1/2 = +(i/3) X“) und hier (`k635_out.txt` Z. 120–121, Wolfram).
- Es ist dasselbe Vorzeichen wie auf 𝕊: Q(e₈) − ½ = (i/3)G (H334).
- Die Form mit Minus gilt für −G₈, also für die umgekehrte Partner-Reihenfolge u·x (i → −i).
- Das Urteil von H406 (trägt, S5 entfällt) hängt nicht daran. Betroffen sind nur der Satz in der Ergebnis-Notiz H406 und seine Wiedergaben (Runde v5-r12, Wiki, Artikel). Die Runde bleibt append-only; die Berichtigung kommt in die nächste Runde.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Turm-Regel: Ladung auf 𝕆 = ½ + (i/3)·(Verflechter der Stufe mit Einheit e₇); Zeit-Erzeuger auf 𝕊 = Verflechter der Stufe mit Einheit e₈. Beide eindeutig ab Dimension 8.
  - Von den Bestandsladungen vertauschen nur Q^L_{e₈} und Q^R_{e₈} mit G.
  - Auf den Sektoren, die Felder und Ströme tragen, legen sie das Vorzeichen von 2G gegen das äußere i nicht fest.
- **Gesetzt (bleibt):** S8, das ℂ-lineare Wörterbuch. Die Brücke liefert dafür keinen Grund.
- **Nachträglich:**
  - Die beiden Ziele der Brücke widersprechen sich auf 𝕊: Die Ladung, die die Kopie treu fortsetzt (Q^L_{e₇}, Turm-Hebung), steht quer zur Uhr. Die Ladung, die mit der Uhr vertauscht (Achse e₈, ψ-fest), bindet die Uhr nur auf den Singuletts q = 0 und 1. Das ist die Spannung „e₈ (ψ-fest) gegen e₇ (kopientreu)“ aus r65.3(c) in neuer Form.
  - Auf den Singuletts von Q_* haben q = 0 und q = 1 entgegengesetztes Vorzeichen; die Ladungskonjugation (q, g) → (1 − q, −g) wechselt dort das Vorzeichen des äußeren i, wie in der Vorab-Analyse erwartet.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.** S8 bleibt unverändert. Die Fundstelle wird um „H407: keine Bestandsladung bindet das äußere i an G auf den Sektoren der Felder“ ergänzt.

## Grenzen
- σ beim Sektorwechsel ist über die reellen Operatoren I = ±2G geprüft. Eine Projektion der Felder auf einzelne Zellen (q, g) als eigener σ-Test wurde nicht gerechnet, weil die Produkte die Zelle verlassen.
- Geprüft sind drei Hebungsregeln, nicht alle denkbaren.
- Die Zufallsachsen sind Stichproben.
- Einige Katalog-Fundstellen (k253, k452) sind nicht im vollen Kontext gelesen.

## Weggabel (für den Autor)
(a) **Strang „Brücke“ hier anhalten (Empfehlung).** Die Brücke ist auf 𝕆 exakt, aber auf 𝕊 bindet keine Bestandsladung die Uhr dort, wo die Felder liegen. H407 kommt mit der Berichtigung zu H406 in die nächste Runde v5-r13.
(b) **Nächster Seed-Eintrag nach dem Muster von H404–H406,** etwa S10 gegen S2/Z1 oder S3/S11 am Rand b = 0 (Katalog V4, V5 der Erkundung).
(c) **Die Spannung e₈ gegen e₇ direkt angehen:** prüfen, ob eine Ladung auf 𝕊 zugleich kopientreu und uhr-verträglich sein kann, wenn man die Ladung nicht nur auf H_n, sondern auf allen drei Kopien zusammen betrachtet. Das wäre ein Test zur Achsenwahl aus r65.3, nicht direkt zu S8.
