# Vorab-Notiz H489 · Folgt die Einbahn aus dem Bestand, nämlich aus S6 (positive Frequenz der Uhr G)?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026 um
01:45 MEZ auf der Entscheidungskarte nach H488 „Einbahn aus dem Bestand? (H489)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable.
Rechnung und Gegenprobe: kleines Modell (Sonnet-Subagent), Python `k720_einbahn_s6_h489.py` → `k720_out.txt`, Wolfram
`k720b_gegenprobe.wl` → `k720b_out.txt`.

## Frage
H488 braucht für die Kette zu ½ ln 3 eine Einbahn-Wand (W′). Bisher fand kein Test einen Grund dafür (H277, H284, H286, H287, H311, H312).
Neuer Ansatz aus H488 K5: In 𝕆 ⊗ ℂ und 𝕊 ⊗ ℂ gibt es Richtungen x mit x·(1 ± i e) = 0 und x² = 0 (Nullraum 3 bzw. 7). Das sieht aus wie
die Eigenrichtungen der Uhr G (H290: G = −i/2 auf ℂ⁷, −3i/2 auf dem Kern). Die Seed-Liste enthält S6: Zeitentwicklung ist der Fluss von c·G,
und nur positive Frequenz zählt.

## Hypothese
(a) Die komplexen Eigenrichtungen von G mit festem Vorzeichen der Frequenz sind genau die Einbahn-Erzeuger des Bestands: Jede solche Mode x
erfüllt x² = 0 und lässt genau einen Kern-Zustand ruhen, und zwar einen Eigenzustand von G (w₀ = 1 − i e oder sein Konjugiertes).
(b) Umgekehrt hat eine komplexe Richtung mit Anteilen beider Frequenzvorzeichen keinen ruhenden Kern-Zustand.
(c) Dann gilt: S6 ⇒ jede zugelassene Richtungs-Mode ist eine Einbahn mit derselben ruhenden Seite. Die Einbahn wäre in der Uhr-Lesart keine
eigene Setzung. Die Spiegel-Lesart D1 (ruhender 45°-Strahl) wäre davon das Bild unter der Viertelphase (H484) und bliebe gesetzt, weil die
Viertelphase keine Symmetrie ist.

## Vorwissen geprüft
- H488 (`wand_kanal_h488/`): K5 (Nullraum 3 bzw. 7, ruhender Strahl (1, ±i), Kanal i·L(e) statt Tausch), K6 (DW).
- H479 (`ruhender_strahl_wand_h479/`): Unter DW ruhen nur die komplexen Eigenvektoren 1 ∓ i e₈ von G; bei drei Wänden sind die
  Einbahn-Erzeuger genau die Eigenräume ∓½ von G_X.
- H312 (`hc_einbahn_lichtanteil_h312/`): einseitig ⇒ s = 0 in 14 Mustern (Eigenwerte −2/0/+2 von ad_e); Umkehrung nur bei zwei Wänden.
  Dort Wand-Algebra mit Spiegel, nicht die Uhr G mit S6.
- H277, H287: reelle Sedenion-Nullteiler sind Drehungen mit ruhendem Unterraum, keine Einbahn; der Bestand gibt keinen Nullteiler als Wand
  vor. Komplexe Null-Richtungen als G-Moden sind dort nicht geprüft.
- H290 (`komplexe_sprache_h290/`): Sprache ℂ ⊕ ℂ⁷, G = −i/2 auf den Richtungen, −3i/2 auf dem Kern; Nullteiler als Nullvektoren.
- H474, H481–H484: S6 wählt eine der zwei harmonischen Kern-Moden w₀^k; Kern-Paar bei t = ±i, P-Paar bei t = ±1, Viertelphase V dazwischen,
  V keine Symmetrie.
- Seed-Liste S6 (H343, H404): positive Frequenz bezüglich des Flusses von c·G legt i = sign(c)·R(e₈) fest.
Die Frage „Einbahn aus S6“ ist im Bestand nicht beantwortet.

## Aufbau
Oktonionen (n = 8) und Sedenionen (n = 16), Cayley-Dickson wie in k718/k719, e = e₄ bzw. e₈, Kern span{1, e}, Richtungen = Komplement,
alles über ℂ. G = −L(e)(½ + J_R) mit J_R = L(e)⁻¹R(e) wie in k718. Die komplexe Einheit für „Frequenz“ ist nach S6 I = sign(c)·R(e);
zusätzlich wird mit der äußeren Einheit i von ⊗ ℂ gerechnet und beides verglichen. Kontrolle in der Wand-Algebra (k709/k719).

## Kriterien
- **K1 (teilweise nicht blind, H488 K5):** N± = {x in den Richtungen ⊗ ℂ : x·(1 ± i e) = 0}. Erfüllt, wenn N₊ und N₋ genau die zwei
  Eigenräume von G auf den Richtungen sind (Eigenwerte ±i/2, je Dimension 3 bzw. 7), und wenn für alle x in N± gilt x² = 0 (allgemeines
  Element symbolisch oder 200 Zufallsproben, Rest ≤ 10⁻¹²).
- **K2 (blind):** Für x = a + b mit a in N₊, b in N₋, beide ≠ 0: L_x hat auf der Kern-Ebene ⊗ ℂ keinen Kern (Rang 2). Erfüllt, wenn das für
  alle 200 Zufallsproben gilt; nicht erfüllt, wenn gemischte x mit ruhendem Kern-Zustand vorkommen (dann Ausnahmemenge beschreiben).
- **K3 (blind):** Der ruhende Kern-Zustand einer Mode aus N± ist ein Eigenvektor von G; Vorzeichen der Frequenz von Mode und ruhendem
  Zustand vergleichen (gleich oder entgegengesetzt), mit beiden Einheiten (äußeres i, I = R(e)). Erfüllt, wenn alle Moden eines
  Frequenzvorzeichens denselben Kern-Zustand ruhen lassen.
- **K4 (blind):** Produkte innerhalb von N₊: x·y für x, y in N₊ (liegt es im Kern, in N₋, ist es 0?). Und L_x L_x = 0 auf der ganzen
  Algebra oder nur auf dem Kern? Rang und Nilpotenz von L_x. Reine Beschreibung, entscheidet, ob „Einbahn“ wie in der Wand-Algebra gemeint
  ist (dort L_n² = 0).
- **K5 (blind):** Viertelphase. Mit V_C = ½(1 + C) + i·½(1 − C) (H484): Ist V_C(N±) reell? Gilt für x in N₊ im gewöhnlichen Produkt
  (V_C x)·(1 ± e) = 0? Erwartet nach H488 K5: nein (reell gibt es keine Einbahn zum 45°-Strahl). Dann bleibt D1 gesetzt.
- **K6 (Zählung, folgt aus H488 K5, als Kontrolle):** ½ + J_R gibt 3/2 auf dem ruhenden Kern-Zustand und −½ auf dem getragenen Anteil;
  Verhältnis 3^{−k}; Σ 2·3^{−k} = 1.
- **K7 (Textprüfung):** Wortlaut von S6 und seiner Fundstellen (H343, H404): Gilt „positive Frequenz“ im Bestand für alle Moden, auch für
  die Richtungen und für den Erzeuger einer Wand, oder nur für Ein-Teilchen-Zustände? Fundstellen in `k720_k7_fundstellen.md`.

## Entscheidungsregel, vorab festgelegt
- **trägt:** K1 bis K3 erfüllt, K7 ja (S6 gilt für die Richtungs-Moden als Erzeuger) und K5 zeigt, dass auch der 45°-Strahl ohne weitere
  Setzung folgt.
- **trägt teilweise:** K1 bis K3 erfüllt, aber die Einbahn folgt nur in der Uhr-Lesart (ruhend ist w₀, nicht der 45°-Strahl; K5 nein), oder
  K7 nein (S6 sagt nichts über den Erzeuger der Wand).
- **widerlegt:** K1, K2 oder K3 scheitert.
Was nicht folgt: β = Tiefe und die Normierung bleiben gesetzt (H276, H487); keine neue Zahl.

## Seed-Liste
u² = 0 und W′ sind keine Einträge. Der Test könnte den Teil C1 von S2 („nur die Enden“, nach H482 gleichwertig mit u² = 0) auf S6
zurückführen; die Zahl der Einträge bliebe auch dann gleich, weil S2 als Eintrag bleibt. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8
Setzungen).
