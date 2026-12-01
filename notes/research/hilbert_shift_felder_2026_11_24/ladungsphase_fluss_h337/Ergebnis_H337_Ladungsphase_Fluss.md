# Ergebnis H337 (k564): Die Feldgleichung erzeugt keine Ladungsphase; ihr Fluss dreht nur den Kern des Produkts. Jede Abbildung des Bestands gibt K_q = ⅓ oder keinen Wert

**Datum:** 2026-12-01. **Vorab:** `Vorab_H337_Ladungsphase_Fluss.md` (Commit e285ba8, vor der Rechnung).
**Urteil nach der Vorab-Regel: trägt teilweise** (K1 und K2 erfüllt, K3 und K4 nicht). **In der Sache ist der Befund für die Quarkzahlen
negativ:** K2 ist erfüllt, weil K_q längs des Flusses konstant ist, aber der konstante Wert ist ⅓ (kein Richtungsanteil, drei gleiche
Massen), 377σ von K_d. Die Feldgleichung legt χ nicht auf einen brauchbaren Wert fest; ihr Fluss erzeugt gar keine Ladungsphase.
**Teilweise nicht blind:** G = ½·L(e₈) und Re = −cos(t/2) standen auf Papier; erwartet war, dass K_q längs des Flusses **nicht** konstant
ist. Das war falsch. **Blind** waren [G, J_c] = 0, die Aufteilung des Produkts, die ganze diskrete Liste und der Nachtrag. OP3 und OP4
bleiben offen. Register und Festschreibung H333 unverändert.

## Werkzeuge und Prüfungen
- `k564_test_h337.py` → `k564_out.txt` (Python: numpy, scipy; Definitionen wie k562/k563). Keine Warnungen.
- `k564c_nachtrag_zwei_winkel.py` → `k564c_out.txt` (Nachtrag **nach** der Hauptrechnung; zählt nicht für das Urteil).
- `k564b_gegenprobe.wl` → `k564b_out.txt` (Wolfram Language, exakt; Produkt symbolisch in drei Winkeln für alle 15 Fälle; deckt Hauptrechnung
  und Nachtrag). Ein Lauf, keine Meldungen. Alle gemeinsamen Aussagen stimmen.
- Qiskit und HDL-Vergleich nicht einschlägig.
- **Grenzen:** Ablesung am Produkt bleibt gesetzt (H336); nur reelle Felder in einem Bildraum; D_θ ohne Massenterm und Kopplung; die Liste
  in Teil C ist endlich und vorab fest (22 Abbildungen).

## Antwort auf die Frage
**Nein.** Nimmt man als zweites Feld dieselbe Lösung an anderer Stelle des Flusses, b = S(t)·a, dann ist das Produkt exakt

> a·S(t)a = −cos(t/2) + sin(t/2)·e₈,

also **reiner Kern, ohne Richtungsanteil**. K_q ist längs des Flusses konstant ⅓. Dasselbe gilt für die Kopien (ψ ist auf dem farbigen
Block S(−4π/3)) und für alle Tausche und Spiegel der Liste: Jede der 22 Abbildungen gibt ⅓ oder gar keinen Wert (Realteil null). Die
Ladungsdrehung exp(χ·J_c) kommt in der Feldgleichung nicht vor und wird von keiner ihrer Bewegungen erzeugt.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | Auf dem farbigen Block G = ½·L(e₈), ψ = S(−4π/3). Auf jedem V_c: [G, J_c] = 0 und **G = ½·σ·J_c** mit einer Involution σ (Spur 0), die jeder Tausch umkehrt. Lösungen f = S(c·x₀)·e^(−c·x₈/2)·F₀ bleiben in V_c. | K1 | **erfüllt** (Vertauschen blind) |
| B | a tauschfest, b = S(t)a: a·b = −cos(t/2) + sin(t/2)·e₈, Richtungsanteil exakt null, für jeden Tausch, jedes V_c, jedes a. K_q(t) = ⅓ für alle t. e₈-Anteil ungerade in t. | K2 | **formal erfüllt** (konstant; erwartet war das Gegenteil) |
| C | 22 Abbildungen: ψ, ψ², S(mπ/3) außer m = 3, J3, die fünf Tausche, J = L(e₈)⁻¹R(e₈) geben ⅓; S(π), J_c, L(e₈), R(e₈), L(e₇), R(e₇), L(e₁₅), R(e₁₅) geben keinen Wert (Realteil null); C je nach Tausch ⅓ oder keinen. Einziger fester Wert: **⅓**. | – | blind |
| D | ⅓ liegt 377σ unter K_d und 693σ unter K_u. Kontrolle: 0 von 13 verschobenen Zielpaaren getroffen. Kein Wertepaar, das am Drehsinn hängt. | K3, K4 | **nicht erfüllt** |

## Urteil nach den festen Kriterien
- **K1 erfüllt**, **K2 formal erfüllt**, **K3 und K4 nicht erfüllt** → nach der Regel **trägt teilweise**.
- Offen gesagt: Das Kriterium K2 („konstant längs des Flusses“) sollte „die Feldgleichung legt χ fest“ messen. Es ist erfüllt, weil der
  Fluss χ gar nicht bewegt (χ = 0). Das ist keine Festlegung auf einen Wert der Daten. Für die Frage des Autors ist das Ergebnis **nein**.

## Was die Rechnung zeigt
1. **Fluss und Ladung sind im Produkt getrennt (Nachtrag, exakt).** Für b = exp(χ·J_c)·S(t)·a ist
   Re = −cos χ·cos(t/2), e₈-Teil = cos χ·sin(t/2), |Richtung| = |sin χ|, also
   **K_q = ⅓ + tan²χ / (6·cos²(t/2))**. Der Fluss von G dreht nur den Kern des Produkts in der Ebene (1, e₈), um t/2. Die Ladungsdrehung
   teilt nur zwischen Kern und Richtung auf. Die zwei komplexen Strukturen auf einem Quark-Bild (G und J_c) werden im Produkt zu den zwei
   Ebenen des Leptonblocks.
2. **G = ½·σ·J_c.** Auf jedem Quark-Bild ist der Fluss bis auf ein Vorzeichen σ die Ladungsdrehung: auf der einen Hälfte gleichsinnig, auf
   der anderen gegensinnig. Der Tausch vertauscht die Hälften. Ein tauschfestes Feld besteht aus beiden Hälften zu gleichen Teilen; deshalb
   hebt sich die Ladungsphase im Fluss heraus.
3. **Der Tausch legt auf dem Produkt genau das fest, was er bei den Leptonen festlegt (Nachtrag).** Er spiegelt den Kernwinkel t/2 an 45°
   und lässt χ fest. Tauschfest ist das Produkt bei Kern auf 45°, wie der Lepton-Kern. Dort ist K_q = (1 + tan²χ)/3: **χ ist dann genau
   der Winkel θ aus k376** (Leptonen 45°, Down 48,11°, Up 52,21°). Der Punkt der Leptonen ist (t/2, χ) = (45°, 45°).
4. **Was k376 „J-Bruch“ nannte, ist in dieser Sprache χ ≠ 45°:** Kern- und Richtungsanteil des Produkts sind bei den Quarks nicht gleich
   groß. Der Tausch der Feldgleichung (H322, J3) sieht das nicht; er wirkt auf t/2. Der Tausch tan θ ↦ 1/tan θ aus k376 wäre χ ↦ 90° − χ,
   also der Tausch von Kern- und Richtungsanteil. **Das sind zwei verschiedene Tausche.** Die Frage „warum ist J nur bei Quarks gebrochen“
   vermischte sie. Der Tausch der Feldgleichung ist bei Quarks nicht gebrochen (H335); der andere kommt in der Feldgleichung nicht vor.
5. **Zeit-ungerade Größe.** Der e₈-Anteil des Produkts ist ungerade in t (Flussrichtung), K_q sieht ihn nur quadratisch. Eine Größe,
   die Up und Down trennt, müsste ungerade in χ sein; die gibt es in K_q nicht.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| G = ½·L(e₈) und ψ = S(−4π/3) auf dem farbigen Block | **hergeleitet** (exakt; erwartet) |
| [G, J_c] = 0, G = ½·σ·J_c, Tausch kehrt σ um | **hergeleitet** (exakt, blind) |
| a·S(t)a = −cos(t/2) + sin(t/2)·e₈; K_q = ⅓ längs des Flusses | **hergeleitet** (exakt, blind; Erwartung war falsch) |
| Alle 22 Abbildungen der Liste: ⅓ oder kein Wert | **hergeleitet** (im aufgezählten Bereich, blind) |
| K_q = ⅓ + tan²χ/(6cos²(t/2)); Tausch spiegelt t/2 an 45°, lässt χ fest; χ = θ aus k376 bei t/2 = 45° | **hergeleitet**, **nachträglich** gerechnet |
| Ablesung K_q am Produkt zweier Felder; Felder tauschfest | **gesetzt** (H336) |
| χ_d, χ_u | **frei**; entsprechen den gemessenen K_d, K_u; nichts angepasst |

## Bilanz der Setzungen H335 bis H337 (drei Tests in Folge „trägt teilweise“)

| Schritt | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H335 | Bilder als Zustände | Tausch auf Quarks exakt, aber ohne kopienfesten Anteil | Welche kopienfeste Größe ersetzt K? |
| H336 | Ablesung am Produkt zweier Felder | Produkt leptonartig; K_q = ⅓ + tan²χ/6 | freier Winkel χ je Sektor |
| H337 | nichts Neues | Fluss dreht nur den Kern; Feldgleichung erzeugt kein χ; χ = θ aus k376 | **χ_d, χ_u bleiben frei; die Feldgleichung, wie sie steht, enthält nichts, das sie festlegt** |

- **Zählung:** zwei gemessene Zahlen am Anfang (K_d, K_u), zwei freie Winkel am Ende. Dreimal dieselbe Information, zuletzt als
  Wörterbuch (χ = θ). Gewonnen ist Struktur, keine Zahl.
- **Ist das Ziel gesetzt?** Nein, K_d und K_u sind gemessen. Gesetzt ist die Produkt-Lesart.
- **Entsteht die Frage nur in der gewählten Zerlegung?** Die Frage aus k376 enthielt eine Verwechslung (Punkt 4): Der dort „J“ genannte
  Tausch ist nicht der Tausch der Feldgleichung. Das ist jetzt getrennt.
- **Was fehlt:** ein Stück der Feldgleichung, das die Ladung enthält. D_θ enthält G, aber nicht J_c; solange das so ist, kann keine
  Rechnung an D_θ χ festlegen. Das ist dieselbe Auskunft wie am Ende von H334 („solange kein Stück der Feldgleichung die Quarks von den
  Leptonen unterscheidet“), jetzt schärfer: Es fehlt ein Term mit J_c bzw. σ.

## Weggabel für den Autor
1. **Strang anhalten (Empfehlung nach der Bilanz).** Drei Tests, Struktur gewonnen, keine Zahl; ohne Ladungsterm in der Feldgleichung
   kann ein vierter Test nur umschreiben. Auf Wunsch H335 bis H337 als Companion-Runde festhalten (Entscheidung des Autors).
2. **Ladungsterm ansetzen (neue Setzung, offen gesagt):** D_θ um einen Term mit σ oder J_c erweitern (σ ist im Bestand vorhanden: es ist
   −2·G·J_c) und prüfen, ob er χ festlegt und in χ ungerade ist. Das wäre eine Erweiterung der Feldgleichung, keine Herleitung aus ihr,
   und bräuchte vorab eine Begründung, warum gerade dieser Term.
3. **Den zweiten Tausch suchen:** Gibt es im Bestand eine Abbildung, die χ ↦ 90° − χ bewirkt (Kern- und Richtungsanteil des Produkts
   tauscht)? Wenn ja, wäre zu prüfen, was sie für Leptonen und Quarks festlegt. Klar umrissen, aber nach der Bilanz mit Vorsicht:
   Es könnte die nächste Umbenennung sein.

## Festschreibung (unverändert)
Register v5.8.0 und die Vermutung aus H333 bleiben, wie sie sind. Keine Companion-Runde ohne Entscheidung des Autors.

## Nummern
H337, k564, k564b, k564c. Nächste freie Nummern: H338, k565 (vor Vergabe gegen `main` und offene Zweige prüfen).
