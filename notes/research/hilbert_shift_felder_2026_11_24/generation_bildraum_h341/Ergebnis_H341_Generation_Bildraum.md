# Ergebnis H341 (k568): Es gibt eine Abbildung zwischen den zwei Wörterbüchern (Generation = Bildraum), aber sie liefert S1 nicht

**Datum:** 2026-12-02. **Vorab:** `Vorab_H341_Generation_Bildraum.md` (Commit 607d627, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 nicht; so erwartet). **Teilweise nicht blind:** Die Struktur (g vertauscht mit der
Familie, Phase = Drehung mit R₈, beide Feldsorten im farbigen Block) war vor der Vorab-Notiz überlegt. **Blind** waren die Abzählungen, die
Suche nach einem Automorphismus, die Zerlegung und die Phase des Familien-Partners. OP3 und OP4 bleiben offen. Das Register bleibt, wie es
veröffentlicht ist.

## Werkzeuge und Prüfungen
- `k568_test_h341.py` → `k568_out.txt` (Python: numpy, scipy `expm`; 𝕊 wie k552/k553; Bildräume wie H328; g und ψ wie H300). Keine
  Warnungen. Der erste Lauf hatte in Teil C eine unsaubere Ausgabezeile zur Phase des Partners (Vorzeichen des Vektors nicht herausgenommen);
  sie wurde vor dem Commit der Ausgabe ersetzt, und die Tabelle der g-festen Achsen kam dazu. Kein Zahlenwert hat sich geändert.
- `k568b_gegenprobe.wl` → `k568b_out.txt` (Wolfram Language, exakt: Bildräume, λ je Block, g als Automorphismus, ψ = exp(4π/3·G) symbolisch,
  Phase als Drehung mit R₈ für beliebiges φ, Σ). Alle gemeinsamen Aussagen stimmen. Nicht in der Gegenprobe: die Abzählung der 2688
  Automorphismen und die Tabelle der g-festen Achsen.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein Guard-Ablauf).
- Grenzen: Geprüft ist **eine** Abbildung, die naheliegende (Identität auf 𝕊, Generation = Bildraum). Ob eine andere Abbildung S1 liefert, ist
  damit nicht entschieden. Die Lesart der Blöcke als Leptonen und Quarks ist die des Dixon-Wörterbuchs (r14.4, CT-003, r33.2).

## Antwort auf die Frage
**Die Abbildung gibt es, und sie ist exakt. Sie zeigt aber, dass die beiden Wörterbücher dieselben Räume verschieden lesen, und S1 folgt
aus ihr nicht.**
- Der farbige Block ist genau (Familien-Dublett) × (drei Generationen). Jede Generation des Kopien-Wörterbuchs liegt in einem der drei
  Bildräume aus H328, und der Generationswechsel g vertauscht mit der Familie.
- Die CP-Phase der Leptonen wird im Kopien-Wörterbuch aus Feldern im **farbigen** Block gelesen, also in dem Block, den H125 den Quarks
  zuschreibt. Das Blockvorzeichen von H125 trennt im Kopien-Wörterbuch den Kern von den Richtungen, nicht Leptonen von Quarks.
- Die zwei Stützen für sin δ_PMNS < 0 (H125 über die Quarks, H325 über die Zeit-Einheit) stehen deshalb in zwei verschiedenen Wörterbüchern.
  In einem gemeinsamen Bild lassen sie sich mit dieser Abbildung nicht zusammenlegen.

## Was gerechnet ist
1. **Lage der Generationen (Teil A, blind).** Jede Richtung n liegt mit ihrer e₈-Hälfte in einem Bildraum (oder, für n = e₇, im
   Leptonblock). Von den 1344 Fällen der Lage (N) haben 192 je eine Generation je Bildraum, 576 zwei Generationen in einem Bildraum und 576
   eine Generation auf e₇. In Lage (G): 192 je eine je Bildraum, 144 mit e₇, keiner mit zwei in einem. **Die 192 Fälle der Lage (N) sind
   genau die, deren Generationswechsel g die Achse e₇ fest lässt.** Über alle 1344 Fälle ist die g-feste Achse gleich verteilt (192 je
   Achse e₁ … e₇). Die Abbildung verlangt also: Ladungsrichtung e₇ = feste Achse des Generationswechsels. Für das Tripel des Registers
   (e₁, e₂, e₄) gilt das. Zwischen den Lagen (N) und (G) wählt die Abbildung nicht.
2. **Generationswechsel gegen Familie (Teil B, exakt).** g (e₁→e₂→e₄, e₃→e₆→−e₅, e₇ fest) vertauscht mit R₇, R₈, R₁₅, mit den
   Linkswirkungen und mit G und permutiert die Bildräume zyklisch (V₁→V₂→V₃). ψ = S(4π/3) lässt den Kern fest, dreht die Richtungsphase um
   −120° und dreht die Familie um die 8-Achse um **−120° auf beiden Blöcken** (die Raten −2 und +1 aus H326 sind modulo 3 gleich). Unter
   den 2688 Vorzeichen-Permutations-Automorphismen von 𝕊 bildet keiner die Achse e₈ auf eine andere ab; keiner vertauscht die drei
   Familien-Achsen zyklisch. **Die drei Generationen sind also kein Triplett der Familien-su(2) und kein Dublett, sondern die Vielfachheit
   des Dubletts.** Das beantwortet die Grenze aus H125 („nur zwei Generationen im Dublett“): Das Dublett ist nicht der Generationsindex.
3. **Zerlegung (Teil E, blind).** g hat auf dem farbigen Block die Eigenwerte 1, ω, ω² je vierfach; der g-feste Teil ist ein
   Familien-Dublett und enthält (e₁ + e₂ + e₄)/√3 (die Richtung des Elektrons aus H300). Farbiger Block = Dublett × reguläre Darstellung
   von ⟨g⟩, Leptonblock = Dublett × triviale Darstellung. Das „zweite Tripel“ aus H300 besteht aus den Familien-Partnern R₇n_k der
   Generationsrichtungen (e₆, −e₅, e₃), der „Einzelzustand“ e₇ liegt im Leptonblock.
4. **Brannen-Phase als Familien-Drehung (Teil C, exakt).** U_k(φ) = exp(φ·R₈)·n_k für alle Richtungen, mit demselben Vorfaktor; die Phase
   der Generationsfelder ist die Drehung der Familie um die 8-Achse. In allen drei Bildräumen ist λ = +2. **Blind:** Der Familien-Partner
   R₇U_k(φ) trägt die Phase −φ, weil R₇ mit R₈ antivertauscht. Unter dem Fluss S(π/6) dreht der Kern um −45°, jede Richtung um −15°.
5. **S1 (Teil D).** Σ ist +1 auf (1, e₈) und (e₇, e₁₅) und −1 auf allen anderen Richtungen. Die Richtungsfelder der Leptonen (Brannen-Phase,
   CP-Phase) und die Quark-Felder aus H335/H336 liegen beide bei λ = +2. Entgegengesetztes λ haben der Kern der Leptonen (Koide-Winkel) und
   die Ladungsrichtung.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | 192 von 1344 Fällen (N) mit je einer Generation je Bildraum, genau die mit g-fester Achse e₇ | K1 | **erfüllt** (Abzählung blind) |
| B | g vertauscht mit der Familie, permutiert die Bildräume zyklisch; kein Automorphismus dreht das Familien-Triplett | K1 | **erfüllt** |
| C | Phase = exp(φR₈), gleicher Vorfaktor und λ = +2 in allen drei Bildräumen | K2 | **erfüllt** (nicht blind) |
| D | Lepton-Richtungsfelder und Quark-Felder im selben Block, λ gleich | K3 | **nicht erfüllt** |
| E | farbiger Block = Dublett × drei Generationen; zweites Tripel = Familien-Partner | Bericht | – |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Generation = Bildraum ist eine exakte, mit beiden Strukturen verträgliche Abbildung.
- **K2 erfüllt.** Die Brannen-Phase ist die Familien-Drehung um die 8-Achse, mit einem Vorzeichen für alle drei Generationen.
- **K3 nicht erfüllt.** S1 folgt nicht.
- **trägt teilweise.**

## Was davon Fortschritt ist und was nicht
- **Fortschritt (blind):** Die Lücke aus H326 („keine Abbildung zwischen den Wörterbüchern“) ist geschlossen, und zwar mit einem klaren Bild:
  Familie und Generation sind zwei vertauschende Strukturen, Dublett mal Vielfachheit drei. H328 hatte die drei Bildräume gefunden, H300 das
  zweite Tripel und den Einzelzustand; beides hat jetzt einen Platz.
- **Fortschritt (blind):** Die Abbildung bindet die Ladungsrichtung an den Generationswechsel (e₇ ist dessen feste Achse). Das war bisher
  zwei getrennte Angaben.
- **Fortschritt, aber unbequem:** Die zwei Stützen für sin δ < 0 sind nicht zwei Wege in einem Modell. H125 liest den Leptonblock als
  Leptonen und den farbigen Block als Quarks; H325 liest die CP-Phase der Leptonen aus Feldern im farbigen Block. Beide Rechnungen bleiben
  richtig. Was nicht mehr stimmt, ist die Formulierung aus H325 und H327, H325 sei eine „zweite Stütze“ für H125 im selben Bild.
- **Kein Fortschritt:** S1 bleibt gesetzt, die Setzungen (a) bis (c) aus H325 bleiben. Kein absoluter Anker.
- **Nachträglich, ohne Kriterium:** g ist ein Oktonion-Automorphismus mit fester Achse e₇, liegt also im Stabilisator von e₇ in G₂, der
  su(3)_c des Dixon-Wörterbuchs (OP3). Der Generationswechsel des Kopien-Wörterbuchs ist damit im Dixon-Wörterbuch eine Farbdrehung der
  Ordnung 3. Das ist die schärfste Form des Unterschieds der zwei Wörterbücher und eine Antwort auf die offene Frage aus H328 („drei
  Bildräume = drei Farben?“): Im Dixon-Wörterbuch ja, im Kopien-Wörterbuch sind es die Generationen.
- **Nachträglich, ohne Kriterium:** Das Blockvorzeichen von H125 (Kern gegen Richtungen bei gleicher Drehrichtung in R₈) ist dasselbe
  Vorzeichen wie das Verhältnis −3 : 1 aus H267 und die Hand von G.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Generation k liegt in Bildraum V_k (192 Fälle je Lage); g vertauscht mit der Familie | **hergeleitet** (exakt) |
| Farbiger Block = Dublett × drei Generationen; Generationen keine Darstellung der Familie | **hergeleitet** (exakt, blind) |
| Brannen-Phase = Familien-Drehung um die 8-Achse; Partner mit konjugierter Phase | **hergeleitet** (exakt) |
| Ladungsrichtung e₇ = feste Achse des Generationswechsels | **Bedingung der Abbildung** (für das Register-Tripel erfüllt; als Regel gesetzt) |
| Lesart der Blöcke als Leptonen und Quarks (Dixon) | **gesetzt** (r14.4, CT-003; unverändert) |
| Generationen = Richtungen mit Phase (Kopien), ℂ-lineares Wörterbuch | **gesetzt** (H247, H295; unverändert) |
| S1; Setzungen (a), (b), (c) aus H325 | **gesetzt** (unverändert) |
| g ∈ su(3)_c; Blockvorzeichen = Hand von G | **nachträglich** |

## Bilanz der Setzungen, Fortsetzung (H324 bis H327 und H341; fünf Tests in Folge trugen teilweise)

| Test | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H324 bis H327 | siehe Bilanz in H327 | Kette von Orientierungen (Drehsinn, Zeit-Einheit, Familie, Tiefe) | von Orientierung zu Orientierung |
| H341 | Abbildung „Identität auf 𝕊“; Lesart der Blöcke | Generation = Bildraum; Dublett × 3; S1 folgt nicht | von „Abbildung fehlt“ zu „zwei Wörterbücher lesen denselben Block verschieden“ |

- **Muster:** Auch dieser Test liefert Struktur und keinen Anker. Neu ist, dass die offene Stelle nicht mehr ein Vorzeichen ist, sondern die
  Frage, welches Wörterbuch gilt.
- **Ist das Ziel selbst gesetzt?** Nein, das Vorzeichen von δ_CP ist messbar. **Entsteht die Frage nur in einer gewählten Zerlegung?** Ja, zu
  einem guten Teil: „Leptonen gegen Quarks“ ist im Dixon-Wörterbuch „Leptonblock gegen farbiger Block“; im Kopien-Wörterbuch gibt es diese
  Zerlegung für die Leptonen nicht.
- **Stillschweigende Weggabel, hier offen vorgelegt:** Seit H131 rechnet die Mischung im Kopien-Wörterbuch, H125 und die Quark-Tests seit
  H328 im Dixon-Wörterbuch. Beide wurden nebeneinander benutzt. Für das Register ist nur das Kopien-Wörterbuch tragend; die Vorhersage von
  H125 hängt am Dixon-Wörterbuch und an S1.

## Festschreibung (unverändert, kein Nachjustieren)
Register v5.8.0, Zeile `Full-delta`: |δ_CP| = 101,5°, Vorzeichen „not fixed by the model“, Kandidaten 101,5° und (mit H125) 258,5°. Die
Vorhersage sin δ_PMNS < 0 aus H125 steht seit dem 24.11.2026 (Frist 31.12.2035) und wird nicht geändert. H341 fügt keine Vorhersage hinzu.

## Weggabel für den Autor
1. **Den Strang „Vorzeichen“ anhalten (Empfehlung).** Alle rechenbaren Wege aus H325 und H327 sind jetzt gegangen. Das Vorzeichen bleibt eine
   Vorhersage mit benannten Setzungen; die Messung entscheidet.
2. **Den Unterschied der Wörterbücher zur eigenen Frage machen (OP3):** Können Kopien-Wörterbuch und Dixon-Wörterbuch zugleich gelten? Der
   farbige Block hat 12 reelle Dimensionen (Dublett × 3); Quarks mit drei Farben und drei Generationen brauchen mehr. Ein Test könnte
   abzählen, ob ℂ ⊗ 𝕊 oder der Turm (HS(4)) Platz für beides hat. Das ist größer als die Vorzeichen-Frage und könnte den Quark-Strang neu
   ordnen.
3. **„θ läuft mit x₀“ als Setzung des Modells festhalten** (Term c·G, aus H327): unverändert eine Entscheidung des Autors.

## Nummern
H341, k568, k568b. Nächste freie Nummern: H342, k569 (vor Vergabe gegen `main` und offene Zweige prüfen).
