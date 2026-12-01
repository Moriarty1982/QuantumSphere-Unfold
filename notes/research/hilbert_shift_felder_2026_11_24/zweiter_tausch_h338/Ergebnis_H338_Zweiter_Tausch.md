# Ergebnis H338 (k565): Den zweiten Tausch gibt es im Bestand, aber er erklärt nichts: Er wirkt auf Leptonen und Quark-Produkte gleich und ist keine Symmetrie der Feldgleichung

**Datum:** 2026-12-02. **Vorab:** `Vorab_H338_Zweiter_Tausch.md` (Commit 652e6a0, vor der Rechnung).
**Urteil nach der Vorab-Regel: widerlegt (nur Umbenennung).** K1 ist erfüllt, K2, K3 und K4 nicht; die vorab festgelegten Bedingungen U2 und
U3 treffen zu. **Teilweise nicht blind:** Dass J_c als Drehung χ ↦ χ + 90° wirkt und dass L(e₇), R(e₇), L(e₁₅), R(e₁₅) auf dem Leptonblock
Kern und Richtung vertauschen, stand auf Papier; keine Zahl war erwartet. **Blind** waren die vollständige Liste, die Art der Wirkung
(Drehung oder Spiegelung), das Vertauschen aller Abbildungen mit J_c, das Verhalten gegen D_θ und die festen Produkte. OP3 und OP4 bleiben
offen. Register und Festschreibung H333 unverändert.

## Werkzeuge und Prüfungen
- `k565_test_h338.py` → `k565_out.txt` (Python: numpy, scipy; Definitionen wie k562 bis k564). Lauf mit `-W error`, keine Warnungen.
- `k565b_gegenprobe.wl` → `k565b_out.txt` (Wolfram Language, exakt und symbolisch in χ, t, θ). Alle gemeinsamen Aussagen stimmen. Zwei
  Aufrufe: Im ersten druckte Teil C statt True/False den Restvektor; die Prüffunktion wurde berichtigt und Teil C wiederholt (steht im Kopf
  der Ausgabedatei). Keine Meldungen.
- Qiskit und HDL-Vergleich nicht einschlägig.
- **Grenzen:** nur die vorab feste Liste (48 einfache, 96 zusammengesetzte Abbildungen); „Symmetrie von D_θ“ heißt wie in H322, dass die
  Konjugation M·L(x)·M⁻¹ die Symbole der Gleichung wieder auf Symbole abbildet; Ablesung am Produkt bleibt gesetzt (H336).
- **Vorwissen, erst nach der Vorab-Notiz gefunden:** H155 bis H158 (`generationszahl_h138/`). Dort ist das Postulat J des Autors als Tausch
  von Spur- und Nebendiagonalanteil der Wurzelmatrix geführt; „K = ⅔ ist gleiche Norm von Spur und Nebendiagonale“ (H158b). Das ist in der
  Feldsprache der Tausch von Kern- und Richtungsanteil, also genau der hier gesuchte zweite Tausch. Die Vorab-Notiz nennt nur H247 und k376.

## Antwort auf die Frage
**Ja, es gibt ihn, und nein, er hilft nicht.** Der Tausch ρ ↦ 1/ρ (ρ = |Richtung|²/|Kern|², bei Quarks tan²χ) steht im Bestand: Es sind die
Multiplikationen mit den farblosen Richtungen, L(e₇), R(e₇), L(e₁₅), R(e₁₅), allein oder zusammen mit der Konjugation C oder dem ersten Tausch.
Auf dem Leptonblock und auf dem Quark-Produkt wirken sie aber **gleich** (das Produkt ist ein Element des Leptonblocks), mit demselben festen
Punkt ρ = 1. Der zweite Tausch sagt damit nur: Bei den Leptonen sind Kern und Richtung gleich groß, bei den Quarks nicht. Das ist k376 in der
Sprache der Feldgleichung. Dazu kommt: **Keine dieser Abbildungen ist eine Symmetrie der Feldgleichung**, weder für Leptonen noch für Quarks.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | Auf dem zweiten Feld geben 18 Abbildungen ρ ↦ 1/ρ in allen 15 Fällen: L(e₇), R(e₇), L(e₁₅), R(e₁₅), J_c, σ, je allein, mit C und mit X(3, 0). Auf dem Produkt 12 (dieselben ohne J_c, σ). Auf beide Felder zugleich: keine. | K1 | **erfüllt** |
| A | Alle 18 wirken als **Drehung** χ ↦ χ + 90°, keine als Spiegelung χ ↦ 90° − χ. Grund: Jede Abbildung der Liste, die ein Quark-Bild erhält, vertauscht mit J_c (216 von 216 Paaren; keine antivertauscht). Ein festes χ gibt es auf den Quarkfeldern nicht. | U3 | **trifft zu** (blind) |
| B | Auf dem Leptonblock geben genau dieselben 12 Abbildungen ρ ↦ 1/ρ; sie vertauschen Kernwinkel κ und Richtungswinkel δ. Vier davon sind Spiegelungen mit zweidimensionalem Festraum (L(e₁₅)∘C, R(e₁₅)∘C, L(e₇)∘X, R(e₁₅)∘X), acht sind Vierteldrehungen (M² = −1). Die Ladung Q_* hat auf dem Leptonblock die Eigenwerte 0 und 1 und dreht **innerhalb** von Kern und Richtung, sie vertauscht sie nicht. | K2, U2 | **K2 nicht erfüllt, U2 trifft zu** |
| C | Keiner der 18 Funde bildet die Symbole von D_θ wieder auf Symbole ab (L-Typen und J_c, σ scheitern an L(u_θ(e_i)), R-Typen schon an L(e₈)). Der erste Tausch X(3, 0), C und ψ tun es. | Bericht | 0 von 18 |
| D | Feste Produkte der vier Spiegelungen: χ = 45° und entweder jedes t oder t/2 auf Vielfachen von 15°. Werte K_q: ½; 0,512; 0,556; ⅔; 1; 2,821. Kein Treffer bei K_d, K_u (nächster Wert ⅔: 74σ und 276σ), Kontrolle 0 von 13. Nichts hängt am Vorzeichen von χ oder σ. | K3, K4 | **nicht erfüllt** |

## Urteil nach den festen Kriterien
- **K1 erfüllt:** Der zweite Tausch steht in der Liste, er ist nicht für den Zweck gebaut (U1 trifft nicht zu).
- **K2 nicht erfüllt, U2 trifft zu:** gleiche Abbildungen, gleiche Wirkung, gleicher fester Punkt ρ = 1 auf dem Leptonblock und auf den
  Quark-Produkten.
- **U3 trifft zu:** Auf den Quarkfeldern selbst gibt es nur die Vierteldrehung, kein festes χ.
- **K3, K4 nicht erfüllt.** Nach der Regel: **widerlegt, nur Umbenennung.**

## Was die Rechnung trotzdem zeigt
1. **Der zweite Tausch ist das ursprüngliche Postulat J.** „Gleiche Norm von Spur und Nebendiagonale“ (H155 bis H158) ist in der
   Feldsprache „gleiche Norm von Kern und Richtung“. Im Bestand ist das die Multiplikation mit e₇ oder e₁₅. R(e₇) ist das vierte, farblose
   Glied der Familie ψ_c = R(e_c) aus H328: Die drei farbigen bilden den Leptonblock auf die Quark-Bilder ab, das farblose bildet ihn auf sich
   ab und vertauscht dabei Kern und Richtung.
2. **K = ⅔ der Leptonen steht auf zwei Beinen, und nur eines kommt aus der Feldgleichung.** K = ⅓ + ρ/(6·cos²κ). Der erste Tausch (H322) ist
   eine Symmetrie von D_θ und bindet κ = 45°. Der zweite Tausch würde ρ = 1 binden, ist aber keine Symmetrie von D_θ; ρ = 1 ist bei den
   Leptonen über das Startfeld gesetzt (H247). **Die Frage „warum weichen die Quarks ab“ ist dieselbe wie „warum ist bei den Leptonen
   ρ = 1“, und die zweite ist im Bestand auch nicht beantwortet.**
3. **Die Trennung in zwei Tausche entsteht in der Feldsprache.** In der Brannen-Form ist K = ⅔ eine einzige Bedingung (B² = 2A²). Erst das
   Feld mit Kern in zwei Komponenten (1 und e₈) zerlegt sie in κ = 45° und ρ = 1. Gemessen wird je Sektor nur eine Zahl, die Kombination
   ρ/cos²κ. Dass bei den Quarks κ beim Tauschwert bleibt und nur ρ abweicht, ist eine Zuordnung, keine Messung.
4. **Auf den Quarkfeldern lässt sich der Drehsinn der Ladung nicht umkehren.** Jede Abbildung des Bestands, die ein Quark-Bild erhält,
   vertauscht mit J_c. Deshalb gibt es dort keine Spiegelung in χ, nur die Vierteldrehung J_c selbst. Das ist die richtige Fassung dessen, was
   H178 im Oktonionen-Potential „keine feste Richtung auf den Farbrichtungen“ nannte; eine Zahl folgt daraus nicht.
5. **Bei den Leptonen ist die Ladung etwas anderes als bei den Quarks.** Auf dem Leptonblock dreht Q_* innerhalb der Kern-Ebene und innerhalb
   der Richtungs-Ebene (Ladungen 0 und 1). Bei den Quarks teilt die Ladungsdrehung das Produkt zwischen Kern und Richtung auf. Dieser Vergleich
   stellt ein Leptonfeld neben ein Quarkfeld, nicht neben ein Quark-Produkt, und zählt deshalb nicht für K2.
6. **Berichtigung zu H337, Punkt 1.** Dort steht, der Fluss von G drehe „nur den Kern des Produkts“. Genau gilt: Kernwinkel 180° − t/2 und
   Richtungswinkel δ₀ + t/2 mit δ₀ aus {30°, 90°, 150°} je nach Tausch. Der Fluss dreht also Kern und Richtung gegenläufig; die Summe der
   beiden Winkel ist längs des Flusses fest. K_q und alle Aussagen aus H337 bleiben, weil K_q nur den Betrag der Richtung sieht.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| ρ ↦ 1/ρ durch L(e₇), R(e₇), L(e₁₅), R(e₁₅) (mit C, X) auf Leptonblock und Quark-Produkt; durch J_c, σ auf dem zweiten Feld | **hergeleitet** (exakt; erwartet) |
| Alle Abbildungen der Liste vertauschen auf den Quark-Bildern mit J_c; auf den Quarkfeldern nur Drehung χ ↦ χ + 90° | **hergeleitet** (im aufgezählten Bereich, blind) |
| Keiner der Funde ist Symmetrie von D_θ | **hergeleitet** (exakt, blind) |
| Feste Produkte und ihre Werte K_q | **hergeleitet** (blind); kein Treffer |
| Winkel des Produkts: Kern 180° − t/2, Richtung δ₀ + t/2 | **hergeleitet**, berichtigt die Wortwahl in H337 |
| ρ = 1 bei den Leptonen | **gesetzt** (H247: Startfeld; H155 bis H158: Postulat J) |
| Ablesung K_q am Produkt | **gesetzt** (H336) |
| Gleichsetzung „zweiter Tausch = Postulat J aus H155 bis H158“ | **nachträglich** (Vorwissen nach der Vorab-Notiz gefunden) |
| χ_d, χ_u | **frei**; nichts angepasst |

## Bilanz der Setzungen H335 bis H338

| Schritt | Urteil | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|---|
| H335 | trägt teilweise | Bilder als Zustände | erster Tausch auf Quarks exakt, aber ohne kopienfesten Anteil | Welche kopienfeste Größe ersetzt K? |
| H336 | trägt teilweise | Ablesung am Produkt | Produkt leptonartig, K_q = ⅓ + tan²χ/6 | freier Winkel χ je Sektor |
| H337 | trägt teilweise | nichts Neues | Feldgleichung erzeugt kein χ; χ = θ aus k376 | χ_d, χ_u frei; D_θ fehlt ein Ladungsterm |
| H338 | widerlegt | nichts Neues | zweiter Tausch = Postulat J; wirkt auf Leptonen und Quarks gleich; keine Symmetrie von D_θ | **zurück am Anfang: „ρ = 1 nur bei Leptonen“ ist k376** |

- **Zählung:** zwei gemessene Zahlen am Anfang, zwei freie Winkel am Ende, unverändert seit H336.
- **Der Kreis ist geschlossen.** Die Ausgangsfrage war „warum ist J nur bei Quarks gebrochen“. Nach vier Tests heißt sie „warum ist ρ = 1
  bei den Leptonen und nicht bei den Quarks“, und ρ ↦ 1/ρ ist J. Neu und haltbar ist: (a) Der Tausch, der in der Feldgleichung steht (H322),
  ist ein anderer und bei Quarks nicht gebrochen. (b) Das Postulat J ist keine Symmetrie von D_θ, auch nicht bei den Leptonen. (c) ρ = 1 der
  Leptonen ist selbst gesetzt.
- **Ist das Ziel gesetzt?** K_d, K_u sind gemessen. Aber der Vergleichswert ⅔ der Leptonen ist zur Hälfte gesetzt (ρ = 1).
- **Entsteht die Frage nur in der gewählten Zerlegung?** Zum Teil ja (Punkt 3): Die Aufteilung auf κ und ρ ist bei den Quarks eine Zuordnung.

## Empfehlung
**Strang anhalten.** Nach der vorab festgelegten Regel ist der Fund eine Umbenennung, und die Bilanz zeigt den geschlossenen Kreis. Ein
weiterer Test in dieser Richtung müsste etwas Neues in die Feldgleichung einführen (einen Term, der ρ bindet oder die Ladung enthält); das
wäre eine Setzung, keine Herleitung, und bräuchte vorab eine Begründung des Autors. Ob H335 bis H338 als Companion-Runde festgehalten werden,
entscheidet der Autor. Für die Artikel ist ein Satz betroffen: „J ist nur bei Quarks gebrochen“ sollte künftig zwischen dem Tausch der
Feldgleichung (nicht gebrochen) und dem Postulat J (gleiche Norm, bei Leptonen gesetzt) unterscheiden; das wird erst mit einer Runde
nachgezogen.

## Festschreibung (unverändert)
Register v5.8.0 und die Vermutung aus H333 bleiben, wie sie sind. Keine Companion-Runde ohne Entscheidung des Autors.

## Nummern
H338, k565, k565b. Nächste freie Nummern: H339, k566 (vor Vergabe gegen `main` und offene Zweige prüfen).
