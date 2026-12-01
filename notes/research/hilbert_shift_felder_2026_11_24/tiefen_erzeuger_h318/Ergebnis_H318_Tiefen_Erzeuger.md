# Ergebnis H318 (k542): In der Feldgleichung ist der Erzeuger quer zur Wand ein Produkt, und er ist genau auf dem Lichtkegel null; das Koide-Feld ist keine solche Mode

**Datum:** 2026-12-01. **Vorab:** `Vorab_H318_Tiefen_Erzeuger.md` (Commit 45ade67, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 nicht). **Blind** waren die Antikommutation und L(u)² = −1 in 𝕊 für gedrehte und zufällige
Richtungen, die Reste der Lösung, die Lösungsmenge in C (iii) und Teil D. Nicht blind waren die Folgerungen daraus (Vorzeichen von M²,
Polarisation). OP1 bleibt offen, das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k542_test_h318.py` → `k542_out.txt` (Python, numpy/scipy; 𝕊 mit dem Produkt aus k253/k464; sechs Winkel θ, sieben Basisrichtungen und
  20 Zufallsrichtungen). Keine Warnungen.
- `k542b_gegenprobe.wl` → `k542b_out.txt` (Wolfram Language, exakt: allgemeines p ∈ Im 𝕆 mit sieben freien Koeffizienten, θ, a, b, ω, k und
  f₀ symbolisch). Alle gemeinsamen Aussagen stimmen. Meldungen (Symbol::undefined2, General::messages) stehen in der Ausgabedatei; kein Wert
  ist betroffen.
- Wahl der Werkzeuge: Wolfram für die Operator-Identitäten, Python für Stichproben und die Lösungsmengen. Qiskit und HDL-Vergleich nicht
  einschlägig.
- Grenzen: Exponential-Moden mit einer inneren Richtung; D_θ ohne Massenterm und ohne Kopplung; die Tiefe x₈ als Wand zu M ist die Lesart
  aus H276.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | In 𝕊 gilt für jedes θ und jede Richtung p ∈ Im 𝕆: L(u)² = −(p·p), {L(e₈), L(u)} = 0, und der Tiefen-Erzeuger M = −L(e₈)⁻¹(a + b·L(u)) erfüllt **M² = −(a² + b²)·1** (symbolisch; Stichproben ≤ 1,1·10⁻¹⁴). Die acht Einheiten von D_θ erfüllen die Clifford-Bedingung für jedes θ (≤ 1,7·10⁻¹⁶). | K1 | **erfüllt; blind** |
| B | Mit einem Faktor i zwischen den beiden Raten (x₀ = it): **M² = (ω² − k²)·1**. Auf dem Lichtkegel ω = ±k ist f = e^(iωt + k·x_n)·(1 + x₈M)f₀ für **jedes** f₀ eine exakte Lösung (Rest ≤ 1,1·10⁻¹⁵; Wolfram symbolisch 0): exakt linear in der Tiefe. Abseits davon tanh (M² > 0) oder tan (M² < 0) wie in H276. | K2 | **erfüllt** |
| C (i) | Für reelle Raten ist M² < 0: keine reelle Null-Lösung. | K3 | nicht erfüllt |
| C (ii) | Lichtartige Mode längs der Tiefe: f₀ = (1 ∓ i·L(e₈))·1 = 1 ∓ i·e₈. Beträge 1 : 1, relative Phase ∓i. | – | wie erwartet |
| C (iii) | Für das Feld des Bestands F = (1 ± e₈)/√2 + u_δ(p) sind F, L(u)F und L(e₈)F paarweise senkrecht mit gleicher Norm (Gram = 2·1, symbolisch in δ und θ, für n = p und n ⊥ p). F liegt im Kern **keines** Symbols a + b·L(u) + c·L(e₈), weder reell noch komplex. | K3 | **nicht erfüllt; blind** |
| D | Profil nach der Feldregel (∂₀f = w₀f, ∂_n f = w_n·L(u)f): Tiefen-Erzeuger (w₀ − w_n)·L(e₈), Quadrat −(w₀ − w_n)². Reine Verdrehung um e₈, null nur als Null-Operator. | Bericht | kein Null-Fluss; blind |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Der Erzeuger quer zur äußeren Wand ist in der Feldgleichung multiplikativ: äußere Einheit mal ein Element der Ebene (1, u).
  Das ist die Form aus H317 mit der Zuordnung n ↦ e₈, e ↦ u, (cos κ, sin κ) ↦ (a, b), und mit e² = −1 (Verdrehung): für reelle Raten nie null.
- **K2 erfüllt.** Die Spiegel-Lesart ist gleichbedeutend damit, dass x₀ die Minkowski-Zeit ist (Wellengleichung statt Laplace-Gleichung).
  u² = 0 heißt dann: Die Mode ist lichtartig in (t, x_n), sie trägt keinen Impuls in die Tiefe.
- **K3 nicht erfüllt.** Die Feldgleichung legt weder die Raten auf |a| = |b| fest, noch ist das Feld des Bestands mit Kern bei 45° die
  Polarisation irgendeiner Mode.
- **trägt teilweise.**

## Was die Rechnung zeigt
1. **Die Form aus H317 steht in der Feldgleichung.** „Richtung mal Kern“ war in H317 neu gesetzt. In D_θ ist der Tiefen-Erzeuger von selbst
   ein solches Produkt. Der „Kern“ darin ist aber das Paar der Raten (in x₀ und längs der Richtung), nicht der Kern des Feldwerts.
2. **Die Spiegel-Lesart ist die Minkowski-Zeit.** D_θ ist so, wie es steht, elliptisch: D̄D ist der Laplace-Operator in (x₀, x_i, x₈). Mit
   reellen Raten ist der Tiefenfluss immer eine Verdrehung. Erst x₀ = it macht aus der Ebene (1, u) eine Spiegelebene. Die seit H276 gesetzte
   Lesart „äußere Einheit als Spiegel, obwohl e₈² = −1“ ist damit keine eigene Setzung mehr, sondern die Aussage, dass eine der Koordinaten
   die Zeit ist. An dieser Stelle steht die Idee des Autors wörtlich in der Feldgleichung: Sie selbst unterscheidet t und it nicht; die
   Unterscheidung macht erst die Mode.
3. **u² = 0 ist der Lichtkegel.** M² = ω² − k²: Spiegel (tanh) für ω² > k², Verdrehung (tan) für ω² < k², dazwischen der exakt lineare
   Fluss. „Verhältnis = Tiefe“ aus H276 ist die Jordan-Lösung (1 + x₈M)f₀ auf dem Lichtkegel. Das ist „Feld des Lichtpunkts“ (H296) und
   „Lichtanteil, s = 0“ (H312), jetzt als Aussage über Lösungen von D_θ.
4. **Die Verbindung zu Koide fehlt um genau einen Faktor i.** Die lichtartige Mode längs der Tiefe hat die Polarisation 1 ∓ i·e₈, der
   Koide-Kern ist (1 ± e₈)/√2. Beide stehen zu gleichen Teilen in 1 und e₈; sie unterscheiden sich um den Faktor i am e₈-Anteil. Diesen
   Faktor wegzulassen ist die Annahme „t = it“ selbst. Die Feldgleichung liefert ihn nicht: Das reelle Feld F liegt im Kern keines Symbols.
5. **Die Feldregel aus k253 als Profil gibt keinen Null-Fluss** (Teil D), nur eine Verdrehung um e₈.
6. **Nachträglich (zählt nicht):** Für eine laufende Welle ist ω² − k² = k₈², also M² = −k₈². Spiegel-Fluss heißt dann abklingende Welle
   (Totalreflexion an der Wand), Verdrehung heißt durchlaufende Welle, und u² = 0 ist der Grenzwinkel dazwischen (streifender Einfall). Das
   passt zum „Rand der Stabilität“ aus H284/H285, ist aber eine Lesart.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Clifford-Bedingung der acht Einheiten von D_θ für jedes θ; M² = −(a² + b²) | **hergeleitet** (blind, exakt) |
| x₀ = it ⇒ M² = ω² − k²; linearer Tiefenfluss genau auf dem Lichtkegel, für jedes f₀ | **hergeleitet** (exakt) |
| Spiegel-Lesart ⇔ eine Koordinate ist die Minkowski-Zeit | **hergeleitet** (ersetzt die Setzung aus H276) |
| Erzeuger der Wand hat Produktform | **hergeleitet** für D_θ (in H317 gesetzt) |
| Die Mode, die die Wand zu M speist, ist lichtartig (kein Impuls in die Tiefe) | **gesetzt** (das ist u² = 0 in der Sprache der Feldgleichung) |
| Polarisation 1 ∓ i·e₈ ≙ Koide-Kern (1 ± e₈)/√2 (Faktor i weggelassen) | **gesetzt** (Annahme „t = it“ des Autors) |
| x₈ ist die Wand zu M; sie trägt die Rapidität von G; Anschluss 1 | **gesetzt** (unverändert) |
| ½ ln 3 im Fenster von m_W | **nachträglich** (H271) |

## Bilanz der Setzungen H317 und H318 (Regel in AGENTS.md: zweimal „trägt teilweise“ in Folge)
- **H317:** gesetzt „Tausch X“, „Erzeuger = Richtung mal Kern“, Spiegel-Lesart; hergeleitet u² = n²·cos 2κ; offene Wahl bei der Produktform.
- **H318:** Produktform und Spiegel-Lesart hergeleitet (aus D_θ und der Zeit als it); gesetzt „die speisende Mode ist lichtartig“ und der
  Faktor i zwischen Polarisation und Koide-Kern. Die offene Wahl ist gewandert von „warum u² = 0“ über „warum Richtung mal Kern“ zu
  „warum trägt die Mode keinen Impuls in die Tiefe“ und „warum darf man i am e₈-Anteil weglassen“.
- **Gewinn gegenüber dem Stand vor H317:** Zwei frühere Setzungen (Spiegel-Lesart, Produktform) sind jetzt Folgen der Feldgleichung mit
  Minkowski-Zeit. u² = 0 hat eine physikalische Fassung (Lichtkegel in der Feldgleichung). Die Bindung an Koide ist dagegen **nicht**
  hergeleitet; sie hängt an genau einem Faktor i.
- **Ist das Ziel selbst gesetzt?** Ja: ½ ln 3 ist nachträglich, und „x₈ ist die Wand zu M“ ist Lesart.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Ja, zum Teil: Die Auflösung nach der Tiefe x₈ und die Wahl einer inneren Richtung
  sind gewählt. Unabhängig von der Zerlegung ist nur „die Mode ist lichtartig“.
- **Stillschweigende Weggabel, hier offen vorgelegt:** Ob man den Faktor i weglassen darf („t = it“), ist keine Rechenfrage mehr. Es ist
  entweder ein Postulat oder falsch; die Feldgleichung entscheidet es nicht.

## Festschreibung (unverändert)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart). Keine Änderung.

## Weggabel für den Autor
1. **Strang hier anhalten (Empfehlung).** Der Folgetest hat entschieden, was er entscheiden konnte. Was bleibt, ist ein Postulat, keine Rechnung.
2. **„t = it“ als Postulat der Alternativlesart festhalten** (der Faktor i am e₈-Anteil entfällt): Dann folgen K = ⅔ und u² = 0 aus einer
   Annahme. Nur mit Freigabe; das Register bleibt beim Zählpostulat.
3. **Die lichtartige Mode als eigene Frage:** Warum trägt die Mode zur Wand zu M keinen Impuls in die Tiefe? Das schließt an den Thread zu den
   Grenzfällen von β_sym an (β → 0, β → c) und sollte dort mitgeprüft werden, nicht hier.

## Nummern
H318, k542, k542b. Nächste freie Nummern: H319, k543 (vor Vergabe gegen `main` und offene Zweige prüfen; ein paralleler Thread vergibt ebenfalls).
