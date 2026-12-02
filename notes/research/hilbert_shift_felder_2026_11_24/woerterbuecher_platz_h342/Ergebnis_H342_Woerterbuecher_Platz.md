# Ergebnis H342 (k569): In 𝕊 schließen sich das Kopien-Wörterbuch der Mischung und das Dixon-Wörterbuch aus

**Datum:** 2026-12-02. **Vorab:** `Vorab_H342_Woerterbuecher_Platz.md` (Commit e3f0f5a, vor der Rechnung).
**Urteil: widerlegt** (K1, K2 und K3 scheitern; so erwartet). **Teilweise nicht blind:** Dass eine su(3) in G₂ nur eine Richtung fest
lässt und dass der Kommutant auf dem farbigen Block sp(1) ⊕ u(2) ist, war vorab überlegt. **Blind** waren die Ladungen und die Farbe der
Mischungsfelder, die Dimensionen und Lie-Typen als Rechnung und das Gegenstück K3. OP3 und OP4 bleiben offen. Das Register bleibt, wie es
veröffentlicht ist; keine Registerzeile hängt an diesem Befund.

## Werkzeuge und Prüfungen
- `k569_test_h342.py` → `k569_out.txt` (Python, numpy: G₂ als Derivationen von 𝕆, su(3)_f als Stabilisator, Ladungen Q_k und Kopien wie
  k567, Familie und g wie k568, Kommutanten als Nullräume, Zerlegung des kompakten Teils in Ideale). Der erste Lauf brach in Teil D an einer
  überflüssigen Zeile der Hilfsfunktion ab; sie wurde entfernt, die Teile A bis C blieben unverändert. Keine Warnungen.
- `k569b_gegenprobe.wl` → `k569b_out.txt` (Wolfram Language, exakt, mit eigenen Derivationen und eigenen Kommutanten). Alle gemeinsamen
  Ränge und Dimensionen stimmen. Nicht in der Gegenprobe: die Zerlegung in einfache Ideale, die Stabilisatoren der Achsen e₁ bis e₆ und der
  normierte Casimir (Anmerkung in der Ausgabedatei).
- Qiskit und HDL-Vergleich nicht einschlägig.
- Grenzen: Geprüft ist 𝕊 (bzw. ℂ⊗𝕊), nicht der Turm. Farbe heißt hier: eine su(3) in G₂ (K1) oder irgendeine su(3) im Kommutanten von
  Familie und Generationswechsel (K2). Eine Farbe, die weder das eine noch das andere ist, wäre eine neue Setzung.

## Antwort auf die Frage
**Nein. In 𝕊 gibt es keinen Platz für beide zugleich, und zwar in beiden Richtungen.**
- Jede Farb-su(3) aus G₂ lässt in Im 𝕆 genau **eine** Richtung farblos. Die Mischung braucht drei orthonormale Richtungsfelder. In der
  Dixon-Lesung sind die drei Generationsfelder der Mischung **Farbtripletts**, je zur Hälfte mit Ladung ⅓ und ⅔.
- Neben Familie und Generationswechsel bleibt keine su(3): Der kompakte Kommutant ist su(2) ⊕ su(2) ⊕ u(1).
- Neben Farbe und Familie bleibt kein Generationsindex: Der Kommutant ist ℍ auf dem Leptonblock und ℂ auf dem farbigen Block, beides
  Divisionsalgebren, also ohne Projektor auf „Generation k“.
- Drei Dixon-Generationen (24 Zustände) haben in ℂ⊗𝕊 nur Rang 15; die sechs Leptonen fallen auf drei Dimensionen zusammen.

## Was gerechnet ist
1. **Abzählen (Teil A, Kontrolle zu H141).** Drei Kopien C₀, C₁₂₀, C₂₄₀ mit je acht Zuständen: Rang 15, es fehlt e₈, Kern 9. Im
   Leptonblock: Rang 3 für sechs Lepton-Zustände. Im farbigen Block: Rang 12 für 18 Quark-Zustände.
2. **Dixon-Lesung der Mischungsfelder (Teil B, blind).** U_k der Lage (N) (Richtungen e₁, e₂, e₄), am Baum und am Registerpunkt:
   Farb-Casimir exakt der des Tripletts, Anteil am Farbsingulett null, ⟨Q_j⟩ = ½ mit Streuung ⅙ für alle drei Kopienladungen; die
   Zerlegung nach Q₀ gibt Ladung ⅓ und ⅔ je mit Gewicht ½. Die Phase ändert daran nichts. Zum Vergleich die Bahn mit g = 1 auf der
   Ladungsrichtung (H247): farblos, aber die drei Felder spannen nur eine Ebene auf (Rang 2), sie sind keine drei orthonormalen Richtungen.
3. **Farblose Richtungen (Teil C).** Für alle sieben Achsen und eine Zufallsachse: su(3)_f hat Dimension 8, der Singulettraum in 𝕊 ist
   span(1, e_f, e₈, e_{f+8}), in Im 𝕆 ist genau eine Richtung farblos. Die Prüfgleichung der Mischung lässt sich im Singulettraum nicht
   einmal aufstellen.
4. **Kommutanten (Teil D, exakt).**

   | vertauscht mit | Raum | Kommutant | kompakter Teil |
   |---|---|---|---|
   | Familie, g | farbiger Block | Dimension 12 | Dimension 7: su(2) ⊕ su(2) ⊕ u(1), Rang 3 |
   | Familie, g | 𝕊 | 16 | 10: dreimal su(2) und u(1) |
   | Familie, g, G | 𝕊 | 14 | 8: zweimal su(2), zweimal u(1) |
   | su(3)₇, Familie | Leptonblock | 4 (ℍ) | su(2) |
   | su(3)₇, Familie | farbiger Block | 2 (ℂ) | u(1) |
   | su(3)₇, Familie | 𝕊 | 6 | su(2) ⊕ u(1) |

   Eine su(3) kommt in keiner Zeile vor. Der kompakte Teil der dritten Zeile hat zufällig die Dimension 8, ist aber su(2) ⊕ su(2) ⊕ u(1)²
   und keine su(3).

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| B, C | Mischungsfelder sind Farbtripletts; je su(3)_f genau eine farblose Richtung | K1 | **nicht erfüllt** |
| D | Kommutant von Familie und g ohne su(3) | K2 | **nicht erfüllt** |
| D | Kommutant von Farbe und Familie: ℍ und ℂ, kein Vielfachheitsraum der Dimension 3, kein Projektor | K3 | **nicht erfüllt** (blind) |
| A | 24 Zustände, Rang 15; Leptonen 6 auf 3 | Kontrolle | wie H141 |

## Urteil nach den festen Kriterien
K1, K2 und K3 scheitern. **Widerlegt:** In 𝕊 können das Kopien-Wörterbuch der Mischung und das Dixon-Wörterbuch nicht zugleich gelten.

## Was davon Fortschritt ist und was nicht
- **Fortschritt (Klarheit):** Seit dem 24.11. wurden zwei Lesarten desselben Raums nebeneinander benutzt. Jetzt steht fest, dass sie sich in
  𝕊 ausschließen, und zwar mit Dimensionen und nicht als Meinung. Die offene Frage aus H328 („drei Bildräume = drei Farben?“) und die Lücke
  aus H326 haben dieselbe Antwort: derselbe Block, zwei unverträgliche Lesungen.
- **Fortschritt (blind):** In der Dixon-Lesung sind die Generationsfelder der Mischung Farbtripletts mit halb Ladung ⅓, halb ⅔. Umgekehrt
  gelesen: Was die Quark-Tests H335 bis H337 als Quark-Felder in den Bildräumen behandelt haben, sind im Kopien-Wörterbuch die
  Lepton-Generationen mit ihren Familien-Partnern.
- **Gemeinsamer Boden:** Der Kern (1, e₈) ist farblos, kopienfest und in beiden Lesarten derselbe. Der Koide-Winkel hängt an keinem der
  beiden Wörterbücher.
- **Kein Fortschritt:** S1, das Vorzeichen von δ_CP, die Lage der Generationen und die Quark-Zahlen bleiben, wie sie sind. Der Befund sagt
  nicht, welches Wörterbuch richtig ist.
- **Bekannt und bestätigt:** r13 (Weg A trägt zwei Generationen), r19 (kein Generations-Qubit) und H141 (Kern 9) hatten den Platzmangel
  jeweils für eine Seite gezeigt. Neu ist die Aussage für beide Seiten zusammen und der Bezug auf die Mischung.

## Welche Befunde an welchem Wörterbuch hängen (Bericht aus dem Bestand)

| hängt am Kopien-Wörterbuch (Richtungsfelder) | hängt am Dixon-Wörterbuch (Farbe, Blöcke) | hängt an keinem von beiden |
|---|---|---|
| H269 (zweiter Weg zu TM1), H293, H295 (Lage, SÂ ⇔ keine Gerade), H298 bis H300 | H125 (Stufe A und S1), H140, H141, H340 | Register v5.8.0 (Matrixmodell k525: Winkel, \|δ_CP\|, Massen) |
| H325 (Vorzeichen über die Richtungsphase), H341 | H328 bis H338 (Quarks in den Bildräumen), H333 | H173 (erster Weg zu TM1), H227 (Neutrinomassen) |
| | H339 zum Teil | Kern (1, e₈): Koide, H290, H317 bis H324 |

Die Tabelle ordnet nur zu; sie nimmt keinen Befund zurück.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Je su(3) in G₂ genau eine farblose Richtung; Mischungsfelder sind Farbtripletts mit Ladung ⅓ und ⅔ | **hergeleitet** (exakt) |
| Kein su(3) im Kommutanten von Familie und Generationswechsel | **hergeleitet** (exakt) |
| Kein Generationsindex im Kommutanten von Farbe und Familie | **hergeleitet** (exakt, blind) |
| Farbe = su(3) in G₂ (Stabilisator der Ladungsrichtung) | **gesetzt** (Dixon-Wörterbuch, r14.4, H140) |
| Generationen = drei orthonormale Richtungsfelder mit Wechsel g | **gesetzt** (H293; verlangt von der Prüfgleichung H269) |
| Zuordnung der Befunde zu den Wörterbüchern | Bericht aus dem Bestand |

## Bilanz (H341 trug teilweise, H342 ist widerlegt)
Die Regel zur Bilanz greift hier nicht (kein zweites „trägt teilweise“ in Folge). Trotzdem in einem Satz: H324 bis H327 haben das offene
Vorzeichen von Orientierung zu Orientierung verschoben; H341 und H342 zeigen, dass dahinter eine Wahl des Wörterbuchs steht, die 𝕊 allein
nicht aufhebt. Das Ziel (Vorzeichen von δ_CP) ist messbar und nicht gesetzt.

## Festschreibung (unverändert, kein Nachjustieren)
Register v5.8.0 und die festgeschriebenen Vorhersagen (H125: sin δ_PMNS < 0, Frist 31.12.2035; H227; H333) bleiben unverändert. H342 fügt
keine Vorhersage hinzu und ändert keine Zahl.

## Weggabel für den Autor
1. **Beide Lesarten ausdrücklich als Alternativen führen und den Strang hier anhalten (Empfehlung).** Im Wiki und im nächsten Register
   stünde dann bei jedem Befund, an welchem Wörterbuch er hängt (Tabelle oben). Das kostet nichts und verhindert, dass künftige Tests beide
   stillschweigend mischen.
2. **Die Generationen aus 𝕊 herausnehmen und in den Turm legen:** Die Erkundung vom 16.11. zeigt, dass auf mehreren Dixon-Kopien der
   Kopienindex von der Farbe getrennt ist (drei Generationen als Triplett in vier Kopien, HS(8)). Ein Test müsste prüfen, ob die Struktur
   der Mischung (Wechsel g, Fluss von G, Familien-Dublett) dort wieder entsteht oder gesetzt werden muss. Das ist der eigentliche Weg zu
   OP3, aber groß, und „die Kopien müssen vorher da sein“.
3. **Sich in 𝕊 für ein Wörterbuch entscheiden:** entweder die Mischung behält die Richtungsfelder (dann sind die Quark-Tests in den
   Bildräumen Aussagen über Lepton-Generationen, und H125 verliert seine Lesung), oder Dixon gilt (dann fällt der zweite Weg zu TM1 und die
   Aussage SÂ ⇔ Lage, und SÂ ist wieder eine reine Setzung). Das ist eine Entscheidung des Autors; rechnen lässt sich dazu nichts mehr.

## Nummern
H342, k569, k569b. Nächste freie Nummern: H343, k570 (vor Vergabe gegen `main` und offene Zweige prüfen).
