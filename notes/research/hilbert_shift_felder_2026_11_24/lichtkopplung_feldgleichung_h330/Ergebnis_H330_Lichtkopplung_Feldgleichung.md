# Ergebnis H330 (k557): Der Kopplungsterm G + g·Ψ gibt einen Teil-Kern bis K = 0,81, erreicht Up nie und sagt keine Quarkmasse voraus

**Datum:** 2026-12-01. **Vorab:** `Vorab_H330_Lichtkopplung_Feldgleichung.md` (Commit 1ffcd98a, vor der Rechnung).
**Urteil: widerlegt** (K1 nicht erfüllt, K2 nicht erfüllt). **Teilweise nicht blind:** Die Frequenzen des gekoppelten Erzeugers standen auf
Papier, die Zielwerte waren bekannt. **Blind** waren K(θ, g), die Erreichbarkeit, alle angepassten g, die vorhergesagten Verhältnisse und
die Kontrolle. Erwartet hatte ich „K1 erfüllt, K2 offen“; K1 ist **nicht** erfüllt. OP3 bleibt offen, das Register bleibt unverändert.

## Werkzeuge und Prüfungen
- `k557_test_h330.py` → `k557_out.txt` (Python: numpy, scipy `expm` und `brentq`; Sedenionen wie k552/k556; Massendaten wie k401). Keine
  Warnungen.
- `k557c_nachtrag_beta.py` → `k557c_out.txt` (Nachtrag **nach** der Hauptrechnung zu einer Beobachtung in Teil E).
- `k557b_gegenprobe.wl` → `k557b_out.txt` (Wolfram Language: Struktur exakt in g, Zahlen mit 30 Stellen auf dem Block V_k, eigenes Produkt).
  Teil A, Teil B und der Nachtrag stimmen im ersten Lauf. **Teil C lief im ersten Lauf fehlerhaft** (die Zielfunktion wurde mit
  symbolischem g ausgewertet, die Sortierung der Wurzeln war dann falsch); das Skript ist berichtigt, der zweite Lauf stimmt in allen sechs
  Stichproben mit Python überein. Beides steht in der Ausgabedatei.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein Such- oder Guard-Ablauf der Maschine).
- **Grenzen:** Der Kopplungsterm steht nicht im Bestand; er ist in der Vorab-Notiz gesetzt (G_g = G + g·Ψ_k mit dem Spiegel der eigenen
  Richtung). Das Feld ist der Fluss aus dem reellen Feld an den zwei festen Stellen θ = π/6 und π/3; |g| ≤ 5. Ein negatives Ergebnis gilt für
  dieses Modell.

## Antwort auf die Frage
**Die Kopplung gibt einen Teil-Kern, aber nicht den der Quarks.** Der gekoppelte Erzeuger ist sauber: Er erhält die Norm, lässt den Block
jeder Kopie fest und hat die Frequenzen √(1 + g²) ± ½ (Spiegel von rechts) bzw. √(¼ + g²) ± 1 (von links). Der Koide-Wert K lässt sich
damit über ⅔ heben, höchstens bis 0,81. Down (0,73 bis 0,75) ist in einer von vier Fassungen erreichbar, Up (0,85 bis 0,89) in keiner.
Passt man g an das große Massenverhältnis an, ist das kleine Verhältnis für Up um einen Faktor 100 bis 500 daneben. Für Down gibt es zwei
Einzeltreffer; an verschobenen Zielen gibt es im Mittel 1,5. Das ist kein Signal.

## Was gerechnet ist
1. **Struktur (Teil A, exakt).** G_g = G + g·Ψ_k ist schiefsymmetrisch und lässt V_k = span(1, e₈, n_k, e_{n_k+8}) fest. Frequenzen:
   V1 (Ψ = R(n_k)): √(1 + g²) ± ½. V2 (Ψ = L(n_k)): √(¼ + g²) ± 1. Für g = 0 und θ = π/6 kommt der Im-Baum heraus (K = ⅔). Lage (N) und (G)
   geben dieselben Wurzeln.
2. **Wertebereich von K (Teil B).**

   | Fassung | K von | bis | Down erreicht | Up erreicht |
   |---|---|---|---|---|
   | V1, θ = π/6 | 0,335 | 0,712 (g = −0,53) | nein | nein |
   | V1, θ = π/3 | 0,336 | 0,660 | nein | nein |
   | V2, θ = π/6 | 0,334 | 0,667 (g = 0) | nein | nein |
   | V2, θ = π/3 | 0,334 | 0,810 (g = −4,29) | ja (sechs Werte von g) | nein |

3. **Vorhersage (Teil C).** g an m₃/m₂ angepasst, m₂/m₁ vorhergesagt. In sechs von acht Fassungen wird das große Verhältnis von Up nie
   erreicht. Wo es erreicht wird (V2, θ = π/3), ist m₂/m₁ für Up 1,0 bis 6,6 statt 506 bis 589. Für Down gibt es zwei Einzeltreffer auf
   einen Faktor 2: V2, θ = π/3, g = +0,531 bei M_Z (35 statt 20) und g = −4,23 bzw. −4,51 bei PDG-Skalen (23 und 29 statt 20). Bei der
   jeweils anderen Skala liegen dieselben Fassungen daneben (Faktor 2,3 bis 4). **Doppeltreffer: 0 von 16.**
4. **Kontrolle (Teil D).** An verschobenen Zielen: 1 Doppeltreffer bei 24 Zielpaaren, 1,5 Einzeltreffer je Verschiebung (echt: 2 bei 32
   Versuchen). Die echten Ziele werden nicht häufiger getroffen als verschobene.
5. **Liste (Teil E) und Nachtrag k557c.** Von zehn Bändern enthält eines einen Kandidaten: β = 0,5494 liegt im Band 0,531 bis 0,551 für Down
   (V2, θ = π/3). Der Nachtrag zeigt, was g = β gibt: m₃/m₂ = 45,3 (Down bei PDG-Skalen: 44,7), K = 0,7505 (Down bei M_Z: 0,7478), aber
   m₂/m₁ = 63 statt 20. In diesem Bereich geht die kleinste Wurzel durch null (bei g ≈ 0,541), m₂/m₁ läuft dort durch unendlich und ändert
   sich zwischen g = 0,52 und 0,56 von 8 über 3000 auf 13. Grobe Zufallsquote: Drei Kandidaten der Liste liegen im Bereich 0,2 bis 0,6, die
   Bänder dort sind zusammen 0,08 breit, erwartet sind 0,6 zufällige Lagen. **Ich werte das nicht als Hinweis.**

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | G_g normerhaltend, V_k fest, Frequenzen √(1 + g²) ± ½ bzw. √(¼ + g²) ± 1 | – | exakt (nicht blind) |
| B | K höchstens 0,810; Down nur in V2 bei θ = π/3; Up nie | K1 | **nicht erfüllt** (blind) |
| C | 2 Einzeltreffer (Down), 0 Doppeltreffer; Up um Faktor 100 bis 500 daneben | K2 | **nicht erfüllt** (blind) |
| D | Kontrolle: 1,5 Einzeltreffer je Verschiebung | K2 | kein Signal |
| E, k557c | β im Band für Down; m₃/m₂ und K passen, m₂/m₁ nicht; Nulldurchgang | Bericht | zählt nicht, nachträglich ausgewertet |

## Urteil nach den festen Kriterien
- **K1 nicht erfüllt.** An den festen Stellen wird K von Up für kein g erreicht.
- **K2 nicht erfüllt.** Kein Doppeltreffer.
- **Widerlegt** nach der Vorab-Regel.

## Was davon Fortschritt ist und was nicht
- **Fortschritt (exakt):** Der Kopplungsterm ist in der Struktur des Bestands wohldefiniert. Er bleibt in dem Block, den jede Kopie ohnehin
  hat, erhält die Norm und verschiebt die beiden Frequenzen 3/2 und ½ auf √(1 + g²) ± ½.
- **Fortschritt, negativ:** Ein Teil-Kern allein reicht nicht. Die Kopplung hebt K über ⅔, aber nur bis 0,81, und die Phase des
  Richtungsteils läuft dabei mit; deshalb passt das kleine Verhältnis nicht, sobald das große passt. Die Quarks brauchen zwei unabhängige
  Zahlen je Sektor (K und δ), dieses Modell hat eine.
- **Kein Fortschritt:** Quarkmassen. Nach H183 bis H194 und H329 ist dies der neunte Versuch, der sie nicht trägt.
- **Nachträglich, zählt nicht:** g = β trifft für Down das große Verhältnis auf 1 % (PDG-Skalen) und K auf 0,4 % (M_Z). Das sind zwei
  verschiedene Skalen, das kleine Verhältnis ist um den Faktor 3 daneben, die Stelle liegt an einem Nulldurchgang, und Up wird gar nicht
  erreicht.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| G_g schiefsymmetrisch, V_k fest, Frequenzen √(1 + g²) ± ½ und √(¼ + g²) ± 1 | **hergeleitet** (exakt) |
| K ≤ 0,810 an θ = π/6 und π/3 für |g| ≤ 5; Up nie erreicht | **hergeleitet** (für dieses Modell) |
| 0 Doppeltreffer; Kontrolle ohne Unterschied | **hergeleitet** (für dieses Modell) |
| Kopplungsterm g·Ψ_k in der Feldgleichung; feste Stellen θ; Ablesung | **gesetzt** (Vorab-Notiz; nicht im Bestand) |
| g je Sektor | **angepasst** |
| g = β für Down | **nachträglich** ausgewertet, Zufallsquote grob 0,6 |

## Bilanz der Setzungen H328 bis H330
- **H328** (trägt teilweise): nichts gesetzt; hergeleitet der Spiegel mit drei Bildern.
- **H329** (trägt teilweise, für Massen negativ): gesetzt die Lesart „Koppler zweier Ablesungen“; hergeleitet b_k = Re z − cos φ_k und dass
  ein balancierter Koppler Kern und Richtung trennt.
- **H330** (widerlegt): gesetzt der Kopplungsterm; hergeleitet seine Struktur und dass er Up nicht erreicht.
- **Wohin die offene Wahl gewandert ist:** nirgendwohin. Sie steht, wo sie seit k374 steht: zwei Zahlen je Quarksektor (K, δ), für die es
  keine Quelle gibt. Der Spiegel aus H328 ist ein echter Strukturbefund; für die Massen hat er in zwei Lesarten nichts geliefert.
- **Ist das Ziel selbst gesetzt?** Teilweise: Die Quarkmassen sind gemessen, K hängt aber an der Skala (Up: 0,85 gegen 0,89).
- **Stillschweigende Weggabel:** Beide Lesarten von „Licht als Koppler“ habe ich gewählt, weil der Bestand keine vorgibt. Eine dritte müsste
  vom Autor kommen oder aus einem neuen Stück der Feldgleichung.

## Festschreibung (unverändert)
Register v5.8.0 unverändert. Keine Zahl für Quarkmassen. Keine Companion-Runde aus diesem Test ohne Entscheidung des Autors.

## Weggabel für den Autor
1. **Quark-Strang wieder ruhen lassen (Empfehlung).** Zwei Lesarten der Idee sind gerechnet, beide tragen die Massen nicht.
2. **Die Farben-Frage aus H328** (sind die drei Bildräume die drei Farben der su(3)_c): klein, klar, unabhängig von den Massen.
3. **Weggabel aus H327** (Strang „Zeitrichtung“) ist weiter offen.

## Nummern
H330, k557, k557b, k557c. Nächste freie Nummern: H331, k558 (vor Vergabe gegen `main` und offene Zweige prüfen).
