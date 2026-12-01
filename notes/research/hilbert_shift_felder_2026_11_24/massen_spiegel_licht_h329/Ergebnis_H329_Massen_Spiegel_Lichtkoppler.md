# Ergebnis H329 (k556): Der gespiegelte Blick dreht nur das Vorzeichen des Richtungsteils; ein Koppler trennt Kern und Richtung; kein fester Koppler gibt Quarkmassen

**Datum:** 2026-12-01. **Vorab:** `Vorab_H329_Massen_Spiegel_Lichtkoppler.md` (Commit 6d88dfc1, vor der Rechnung).
**Urteil nach der Vorab-Regel: trägt teilweise** (K1 und K3 erfüllt, K2 nicht). **In der Sache ist der Befund für die Quarkmassen negativ:**
0 Treffer bei 448 Kombinationen, und K3 ist nur in einer Nebenlesart erfüllt (siehe unten). **Teilweise nicht blind:** Die Form von b_k und
die Entartung von L1 waren auf Papier erwartet; die Zielwerte waren bekannt. **Blind** waren die Spiegel-Ablesung für alle 24 Spiegel, die
Koppler L2 bis L4, alle Zahlen und die Kontrolle. OP3 bleibt offen, das Register bleibt unverändert.

## Werkzeuge und Prüfungen
- `k556_test_h329.py` → `k556_out.txt` (Python, numpy; Sedenionen wie k552/k555; Massendaten wie k401, je PDG-Skalen und M_Z). Keine Warnungen.
- `k556b_gegenprobe.wl` → `k556b_out.txt` (Wolfram Language: Teil A exakt und symbolisch im Kernwinkel und in φ_k, Teil B und C mit
  30 Stellen, eigenes Produkt). Ein Lauf. Formeln, Anzahlen (448, 0, 20, 232) und Zahlen stimmen mit Python überein.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein Such- oder Guard-Ablauf der Maschine).
- **Grenzen, wichtig:** Der Bestand enthält keine Regel „Licht koppelt zwei Sektoren“ für Massen. Die Lesart (Ablesung am gespiegelten Feld,
  endliche Liste von sieben Kopplern) ist meine Wahl aus der Vorab-Notiz. Ein negatives Ergebnis gilt für diese Liste, nicht für jede
  denkbare Kopplung. Die Fehlerbänder in Teil D benutzen nur die Fehler aus k401, nicht die Abhängigkeit von Skala und Schema; das δ in den
  Zeilen von Teil D stammt aus einer groben Abtastung an einem Verhältnis und wird nicht verwendet.

## Antwort auf die Frage
**So gelesen sehen die Massen nicht wie Quarkmassen aus.** Der gespiegelte Blick auf eine Kopie gibt b_k = Re z − cos φ_k: derselbe Kern,
der Richtungsteil mit umgekehrtem Vorzeichen. Führt man beide Blicke an einem balancierten Koppler zusammen, trennt er genau Kern und
Richtung: Ein Ausgang trägt nur den Kern (drei gleiche Massen), der andere nur die Richtungen (kein Kern). Keiner der sieben festen Koppler
trifft die Verhältnisse von Up oder Down, auch nicht auf einen Faktor 2; an zufällig verschobenen Zielen gibt es im Mittel 2,4 Treffer je
Ziel, an den echten keinen. Mit einem frei gewählten Kopplerwinkel bekommt man jedes K, aber das ist nur ein anderer Name für K.

## Was gerechnet ist
1. **Spiegel-Ablesung (Teil A, exakt).** Mit a_k = Re z + cos φ_k (eigener Sektor, φ_k = 2πk/3 − δ) ist für ψ = L(n_k) und ψ = R(n_k):
   **b_k = Re z − cos φ_k.** Für alle anderen Spiegel ist b_k = 0, bis auf die Partner-Einheit e_{n_k+8} (blind gefunden):
   b_k = ±Im z − sin φ_k. Lage (N) und (G) geben dasselbe. Der Spiegel muss also die eigene Richtung der Kopie haben; ein gemeinsamer
   Spiegel für alle drei Kopien wirkt nur auf eine.
2. **Der Koppler trennt Kern und Richtung.** a_k + b_k = 2·Re z (für alle k gleich), a_k − b_k = 2·cos φ_k (Summe null). Der Lichtanteil
   (L4) liest für jede Kopie denselben Betrag: drei gleiche Massen.
3. **Feste Koppler (Teil B).** 448 Kombinationen (2 Lagen × 8 Spiegelwahlen × 4 Eingaben × 7 Koppler). Treffer an Up oder Down, bei
   PDG-Skalen oder M_Z: **0**. Die nächste Kombination liegt 0,80 Dekaden neben einem Ziel. Mit dem Spiegel je Kopie liegt K immer
   zwischen ⅓ und ½, also auf der falschen Seite von ⅔ (Zielwerte: Down 0,73 bis 0,75, Up 0,85 bis 0,89).
4. **K zwischen ⅔ und 1 (K3).** 20 Kombinationen, alle mit **einem** Spiegel für alle Kopien (dann ist nur eine Kopie gespiegelt), Koppler
   L1− oder L2. Die Werte sind 0,669, 0,669, 0,694, 0,696 (Im-Sektor) und 0,777 (Re-Sektor Daten). Die Verhältnisse dazu sind zum Beispiel
   207 und 22,6 oder 2,4 und 137; die Ziele sind 590 und 135 (Up) bzw. 20 und 45 (Down).
5. **Kontrolle (Teil C).** An 96 verschobenen Zielen (log-Verhältnisse um ±1, ±2 Dekaden) gibt es 232 Treffer, 2,4 je Ziel. Die echten Ziele
   werden seltener getroffen als verschobene.
6. **Freier Winkel (Teil D, angepasst, zählt nicht).** cos χ·a_k + sin χ·b_k hat wieder die Form r_eff + cos φ_k mit
   r_eff = Re z·(1 + tan χ)/(1 − tan χ). Nötig wären χ = −3,1° (Down) und −7,2° (Up) bei M_Z, −2,5° und −6,2° bei PDG-Skalen. Das Verhältnis
   T = (r_eff/Re z_Lepton)² ist 0,804 und 0,601 bei M_Z, 0,838 und 0,647 bei PDG-Skalen. Von den zehn Kandidaten liegt keiner in einem
   68-%-Band; im 95-%-Band liegt nur 3/5 für Up bei M_Z (nachträglich). 4/5 und 2β² liegen in keinem Band.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | b_k = Re z − cos φ_k für den Spiegel mit der eigenen Richtung, sonst 0 (Partner: ±Im z − sin φ_k) | K1 | **erfüllt** (Form erwartet, Aufzählung blind) |
| B | 0 Treffer bei 448 Kombinationen und 4 Zielen; Kontrolle 2,4 Treffer je verschobenem Ziel | K2 | **nicht erfüllt** (blind) |
| B | 20 Kombinationen mit ⅔ < K < 1, nur mit einem Spiegel für alle Kopien; K = 0,669 bis 0,777 | K3 | **erfüllt**, schwach (blind) |
| D | freier Winkel ist Umbenennung von K; kein Kandidat im 68-%-Band | Bericht | zählt nicht |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Die Ablesung am gespiegelten Feld ist definiert und hat eine geschlossene Form.
- **K2 nicht erfüllt.** Kein fester Koppler gibt Quarkmassen.
- **K3 erfüllt, aber nur in der Lesart „ein Spiegel für alle Kopien“.** In der naheliegenden Lesart (jede Kopie mit ihrem eigenen Spiegel)
  geht K in die falsche Richtung.
- **trägt teilweise** nach der Vorab-Regel. Für die Frage „bekommen Leptonen ohne Kern über die Lichtkopplung Quarkmassen“ ist die Antwort
  in dieser Lesart **nein**.

## Was davon Fortschritt ist und was nicht
- **Fortschritt (exakt):** Im Kopien-Wörterbuch ist der Spiegel aus H328 einfach: Er lässt den Kern, wie er ist, und kehrt den Richtungsteil
  um (δ ↦ δ + π). Das ist anders als im Familien-Wörterbuch, wo das Bild keinen Kern hat (H328). Die beiden Wörterbücher sehen denselben
  Spiegel verschieden; das ist die Lücke aus H326 an einem Beispiel.
- **Fortschritt (exakt):** Ein balancierter Koppler aus eigenem und gespiegeltem Blick trennt Kern und Richtung sauber. „Nur Kern“ heißt
  drei gleiche Massen, „nur Richtung“ ist der Re-Baum (Summe der Wurzeln null).
- **Fortschritt, negativ:** Die Zielrichtung ist jetzt scharf. Quarks brauchen einen Kernanteil zwischen dem der Leptonen und null:
  T = 0,80 (Down) und 0,60 (Up) bei M_Z. Ein balancierter Koppler kann das nicht liefern, er gibt nur 0 oder alles. Es bräuchte einen
  Koppler mit kleinem Winkel (3° und 7°), und für diese Winkel gibt es im Bestand keine Quelle.
- **Kein Fortschritt:** Quarkmassen. Dies ist nach H183 bis H194 der achte Versuch, sie aus dem Leptonvakuum zu erhalten, und der erste mit
  dem Spiegel; er trägt die Massen ebenfalls nicht.
- **Nachträglich, zählt nicht:** T liegt bei M_Z nahe 4/5 und 3/5. Das hatte ich vor der Vorab-Notiz gesehen. Bei PDG-Skalen sind es 0,84 und
  0,65, und in den Fehlerbändern liegt nur 3/5 einmal am Rand. Die Nähe hängt an der Skala; ich werte sie nicht als Hinweis.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| b_k = Re z − cos φ_k für ψ = L(n_k), R(n_k); 0 für andere Spiegel | **hergeleitet** (exakt) |
| a + b = 2·Re z, a − b = 2·cos φ_k; Lichtanteil liest gleiche Beträge | **hergeleitet** (exakt) |
| 0 Treffer bei 448 Kombinationen; Kontrolle 2,4 je Ziel | **hergeleitet** (für die feste Liste) |
| Ablesung am gespiegelten Feld als „Blick im anderen Sektor“; Liste der sieben Koppler | **gesetzt** (Wahl des Prüfers; im Bestand keine Regel) |
| Kopplerwinkel χ je Sektor | **angepasst** (Teil D), Umbenennung von K |
| Nähe von T zu 4/5 und 3/5 bei M_Z | **nachträglich**, skalenabhängig |

## Festschreibung (unverändert)
Register v5.8.0 unverändert. Keine Zahl für Quarkmassen. Keine Companion-Runde aus diesem Test ohne Entscheidung des Autors.

## Bilanz der Setzungen (Regel in AGENTS.md; H328 und H329 trugen beide teilweise)
- **H328:** nichts gesetzt; hergeleitet die Spiegel-Abbildung mit drei Bildern; offen blieb, ob der Spiegel etwas über Massen sagt.
- **H329:** gesetzt die Lesart „Ablesung am gespiegelten Feld“ und die Kopplerliste; hergeleitet, dass der Spiegel im Kopien-Wörterbuch nur
  δ um π verschiebt und ein balancierter Koppler Kern und Richtung trennt. Die offene Wahl ist gewandert von „warum haben Quarks ein anderes
  K“ zu „woher käme ein Kopplerwinkel von 3° und 7°“. Das ist dieselbe eine Zahl je Sektor wie vorher.
- **Ist das Ziel selbst gesetzt?** Die Quarkmassen sind gemessen, aber K und T hängen an Skala und Schema (0,60 gegen 0,65 für Up). Ein
  Vergleich auf Prozent ist deshalb nicht sinnvoll, solange nicht feststeht, bei welcher Skala das Modell spricht.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil: „Kernanteil“ gibt es nur in der Ablesung aus H247.
- **Stillschweigende Weggabel, hier offen vorgelegt:** Ich habe „Licht als Koppler“ als Koppler zweier Ablesungen gelesen. Meinst du etwas
  anderes, zum Beispiel eine Kopplung in der Feldgleichung (ein Term, der F und ψF verbindet) oder HC als Schalter zwischen den Sektoren,
  dann ist das ein anderer Test.

## Mögliche nächste Fragen (nicht gerechnet, je eigene Vorab-Notiz)
1. **Kopplung in der Feldgleichung statt in der Ablesung:** D_θ für das Paar (F, ψF) mit einem Kopplungsterm über die lichtartige Mode;
   prüfen, ob der Kernanteil der gekoppelten Lösung zwischen 0 und dem Lepton-Wert liegt und wovon er abhängt.
2. **Die zurückgestellte Farben-Frage aus H328** (sind die drei Bildräume die drei Farben).
3. **Quark-Strang wieder ruhen lassen.**

## Nummern
H329, k556, k556b. Nächste freie Nummern: H330, k557 (vor Vergabe gegen `main` und offene Zweige prüfen).
