# Ergebnis H335 (k562): Der Frame-Tausch ist auf den Quarks nicht gebrochen; er hat dort keinen Kern, an dem er K festhalten könnte. Eine Zahl für K_d, K_u und die Trennung von Up und Down folgen nicht

**Datum:** 2026-12-01. **Vorab:** `Vorab_H335_Frame_Tausch_Quarks.md` (Commit d268bf0, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 und K4 nicht). **Teilweise nicht blind:** Dass die Achsen auf den Bildern von der Wahl
abhängen, stand auf Papier (Raten 3/2 gegen ½). **Blind** waren: ob die Bilder unter dem Tausch fest sind, die Lage der Achsen, das Verhalten
von J = L(e₈)⁻¹R(e₈), die Wirkung auf die Ladung Q_* und alles im Nachtrag. OP3 und OP4 bleiben offen. Register und Festschreibung H333
bleiben unverändert; es entsteht keine Vorhersage für Quarks.

## Werkzeuge und Prüfungen
- `k562_test_h335.py` → `k562_out.txt` (Python: numpy, scipy `expm`; Sedenionen wie k550/k555; Q_* aus dem OP3-Modul wie k561c). Keine
  Warnungen.
- `k562c_nachtrag_ladung_kopien.py` → `k562c_out.txt` (Nachtrag **nach** der Hauptrechnung; zählt nicht für das Urteil).
- `k562b_gegenprobe.wl` → `k562b_out.txt` (Wolfram Language, exakt, eigenes Produkt; Q_* eigenständig nach dem Rezept des OP3-Moduls gebaut).
  Ein Lauf, keine Meldungen. Alle gemeinsamen Aussagen und Achsen stimmen mit Python überein. Die Winkel sind in der Ausgabedatei von der
  zweizeiligen Bruchdarstellung des Kerns in Grad abgeschrieben; das steht dort.
- Wahl der Werkzeuge: Wolfram für die exakten Achsen und Vertauschungsrelationen, Python für die Aufzählung. Qiskit und HDL-Vergleich nicht
  einschlägig (keine Schaltung, kein Such- oder Guard-Ablauf der Maschine).
- **Grenzen:** nur die Tausch-Familie X = ψ^k·S(θ₀)·C aus H322 und J3 aus H320; Bildabbildungen nur ψ_c = R(e_c) aus H328; die Ablesung von K im
  Bild ist übertragen (Lesart, gesetzt). D_θ ohne Massenterm und ohne Kopplung.

## Antwort auf die Frage des Autors
**Der Tausch muss bei den Quarks nicht gebrochen sein.** Er wirkt auf dem farbigen Block genauso sauber wie auf dem Leptonblock (jedes der drei
Bilder bleibt fest, überall eine Spiegelung). Der Unterschied ist: Bei den Leptonen gibt es den Kern (1, e₈). Der Kopienwechsel ψ lässt ihn
fest, deshalb legen alle zulässigen Tausche denselben Kernwinkel 45° fest, und K = ⅔ ist eine kopienfeste Zahl. Auf den Quark-Bildern gibt es
keinen solchen Anteil. Was aus dem Kern wird, ist dort eine Richtung, und ψ dreht sie um 120°. Derselbe Tausch hält sie je nach Kopie bei
45°, 105° oder 165° fest. Eine kopienfeste Größe „K“ gibt es auf den Bildern nicht, also kann der Tausch auch keine festhalten.

Das beantwortet das **Warum** aus k376 strukturell („J bindet K nur, wo es einen Kern gibt“), aber nicht das **Wieviel**: Aus der Rechnung
folgt keine Zahl für K_d und K_u, und sie trennt Up und Down nicht.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | Alle fünf Tausche aus H322 und J3 lassen jeden Bildraum V₁, V₂, V₃ fest und sind dort Involutionen (exakt). | K1 | **erfüllt** (blind) |
| A | J = L(e₈)⁻¹R(e₈) hat J² = +1 auf ganz 𝕊, auch auf dem farbigen Block. Die Aussage „J² = −1 auf den Farbrichtungen“ aus H178 gilt für das J des Oktonionen-Potentials (U = e₇), **nicht** für die Tausche der Feldgleichung. | Bericht | blind |
| B | Leptonblock: Kern-Achse für alle fünf Tausche ±45°. Bilder: Kernbild-Achse 45°/135° für (θ₀, k) = (π/3, 1), (π, 0), (5π/3, 2); **165°/75° für (π, 1); 105°/15° für (π, 2)**. Kernbild und Richtungsbild haben in jedem Fall dieselbe Achse. Unabhängig von V_c; die Einheiten e₁…e₆ und e₉…e₁₄ unterscheiden sich um 90°. | K2 | **erfüllt** (Abhängigkeit erwartet, Lage blind) |
| C | Übertragene Ablesung an den festen Achsen: K = ⅔ (45°), 5/3 − 2/√3 = 0,5120 (15°, 165°), 5/3 + 2/√3 = 2,8214 (75°, 105°). Daten: K_d = 0,7478(11), K_u = 0,8876(8). Kein Wert innerhalb 3σ (nächster: ⅔, 74σ unter K_d). | K3 | **nicht erfüllt** |
| D | Alle Tausche vertauschen auf dem farbigen Block mit Q_*. Q_* = ½ + (i/6)·J_c mit einer reellen komplexen Struktur J_c auf jedem V_c; der feste Raum jedes Tauschs ist eine komplexe Gerade von J_c und enthält die Ladungen ⅔ und ⅓ **zu gleichen Teilen**. | K4 | **nicht erfüllt** (blind) |

## Urteil nach den festen Kriterien
- **K1 erfüllt, K2 erfüllt:** Es gibt einen strukturellen Grund, warum der Tausch auf den Quarks keine eindeutige Bedingung an K stellt.
- **K3 nicht erfüllt:** keine Zahl.
- **K4 nicht erfüllt:** Der Tausch sieht die Ladung nicht.
- **trägt teilweise.**

## Was die Rechnung zeigt
1. **Kein Bruch, sondern fehlende Bindung.** k376 hatte die Frage als „J ist bei Quarks gebrochen“ gestellt. An der Feldgleichung ist das die
   falsche Fassung: Der Tausch ist auf beiden Blöcken eine exakte Spiegelung. Er bindet K nur dort, wo es einen Anteil gibt, den der
   Kopienwechsel nicht sieht. Das ist der Kern, und den haben nur die Leptonen (H328).
2. **Der Grund in einer Zeile.** Die Achse einer Spiegelung „Drehung um α mal Konjugation“ liegt bei α/2. Auf dem Kern dreht S(θ₀) mit 3/2 und
   ψ gar nicht: Die Achse hängt nur an θ₀. Auf den Bildern dreht S mit ½ und ψ um 120°: Die Achse hängt an θ₀ **und** k (Nachtrag, Tabelle für
   alle 18 Involutionen). Das „Kernbild“ der Quarks verhält sich genau wie eine Lepton-Richtung.
3. **K ist auf den Bildern keine Größe (Nachtrag).** ψ wirkt auf dem Kernbild als Drehung um 120°, auf dem Lepton-Kern als Eins. Die
   übertragene Ablesung gibt für ein Feld und seine zwei Kopien drei verschiedene Werte (bei 45°: 0,667; 0,512; 2,821). Jede kopienfeste
   Größe der Quarks muss anders gebaut sein als K der Leptonen. Das verschärft H328 („Ablesung im Bild nicht definiert“): Sie ist nicht nur
   nicht definiert, eine Übertragung kann es nicht geben.
4. **Berichtigung zu H178.** H178 erklärte den Unterschied mit „J² = −1 auf den Farbrichtungen“. In 𝕊 gilt das für keinen der geprüften
   Tausche. Die Lesart von H178 („J legt den Winkel nur für farblose Felder fest“) bleibt richtig, der Grund ist aber ein anderer: nicht die
   Vierteldrehung, sondern der fehlende kopienfeste Anteil.
5. **Up und Down.** Die Ladung ist auf jedem Bild eine komplexe Struktur J_c (Up und Down sind die zwei Drehsinne), und jeder Tausch
   vertauscht mit ihr. Ein tauschfestes Feld ist halb Up, halb Down. Was Up und Down in K trennt, kann deshalb nicht aus dem Tausch kommen;
   es muss ein Term sein, der J_c sieht, also ungerade in der Ladung ist. Das passt zu H334 („nur die Ladung unterscheidet“), ist aber eine
   Anforderung, kein Mechanismus.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Tausche und J3 lassen V₁, V₂, V₃ fest, Involution dort | **hergeleitet** (exakt, blind) |
| Kernbild-Achsen hängen an der Kopie k (45°, 105°, 165°); Lepton-Kern nicht | **hergeleitet** (exakt; Abhängigkeit vorab erwartet) |
| J = L(e₈)⁻¹R(e₈): J² = +1 auf ganz 𝕊 | **hergeleitet** (exakt, blind); berichtigt die Begründung von H178 |
| Tausche vertauschen mit Q_* auf dem farbigen Block; fester Raum halb Up, halb Down | **hergeleitet** (exakt, blind) |
| ψ dreht das Kernbild um 120°; übertragenes K nicht kopienfest | **hergeleitet**, **nachträglich** gerechnet |
| Ablesung K im Bild über ψ_c⁻¹ | **gesetzt** (Lesart für Teil C; durch Punkt 3 als untauglich erkannt) |
| „Quarks = Bilder ψ_c des Leptonblocks als Zustände“ | **gesetzt** (H328, dort nicht übernommen; hier Arbeitsannahme) |
| K_d, K_u | **gemessene Eingabe**; nichts angepasst |

## Bilanz der Setzungen (k376, H178, H328, H335)

| Schritt | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| k376 | nichts | K ≠ ⅔ ist kein Bruch der Dreiersymmetrie | Warum ist J nur bei Quarks gebrochen? |
| H178 | U = e₇, Potential Grad 4, Farbanteil α je Sektor | J legt θ nur für farblose Felder fest | zwei Koeffizienten und α |
| H328 | nichts | Quarks = drei Spiegelbilder ohne Kern | Ablesung für Felder ohne Kern |
| H335 | Bilder als Zustände; übertragene Ablesung | Tausch exakt, aber ohne kopienfesten Anteil; sieht die Ladung nicht | **Welche kopienfeste Größe der Quarks ist K_q, und welcher ladungsungerade Term legt sie fest?** |

Die offene Wahl ist damit nicht kleiner, aber anders gestellt: nicht mehr „was bricht J“, sondern „was ersetzt den Kern“. Das Ziel selbst
(K_d, K_u) ist gemessen, nicht gesetzt. Die Zerlegung „Quark = Bild eines Leptonfelds“ ist gewählt.

## Weggabel für den Autor
1. **Kopienfeste Größe der Quarks suchen (Empfehlung, falls weiter).** Vorab aufzählen, welche Größen eines Felds im farbigen Block unter ψ
   fest sind (dort gibt es keinen festen Vektor, also frühestens quadratische Größen), und prüfen, ob eine davon die Rolle von K übernimmt
   und was der Tausch für sie festlegt. Klar umrissen, mit Kriterium machbar.
2. **Kopplung an den Kern:** K der Quarks als Verhältnis zwischen dem farblosen Kern und dem farbigen Bild, also ein gemischtes Feld. Das
   braucht einen Kopplungsterm; H330 hat einen solchen Term bereits widerlegt, der Spielraum ist eng.
3. **Hier anhalten.** Das Warum ist strukturell beantwortet, das Wieviel bleibt offen; H333 entscheidet sich an m_u/m_d.

## Festschreibung (unverändert)
Register v5.8.0 und die Vermutung aus H333 bleiben, wie sie sind. Keine Companion-Runde aus diesem Test ohne Entscheidung des Autors.

## Nummern
H335, k562, k562b, k562c. Nächste freie Nummern: H336, k563 (vor Vergabe gegen `main` und offene Zweige prüfen).
