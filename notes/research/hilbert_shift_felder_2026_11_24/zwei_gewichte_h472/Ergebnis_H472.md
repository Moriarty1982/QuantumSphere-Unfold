# Ergebnis H472 · Zwei Gewichte (M w = 0, Kern w = 1) und der Tausch w ↦ 2 − w

Datum 05.12.2026. Vorab: `Vorab_H472.md` (Commit 83002a7, vor der Rechnung, unverändert). Rechnung `k702_zwei_gewichte_h472.py` → `k702_out.txt`
(Python/sympy, mpmath; wenige Sekunden). Gegenprobe `k702b_gegenprobe.wl` → `k702b_out.txt` (Wolfram; alle Zahlen gleich). Modell: Opus.

## Urteil: trägt teilweise
Die Zuordnung „M liest mit Gewicht 0, der Kern mit Gewicht 1“ ist verträglich. Ein Tausch w ↦ 2 − w steht im Bestand. Er erzwingt das Gewicht 1 am
Kern aber nur zusammen mit Z2, und das Gewicht 0 von M bleibt eine Lesart. Ein Bruch mit zwei verschiedenen Gewichten gibt nie ⅔.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| A | Die Tiefen-Spiegelung D ↦ −D bildet das Exponentenpaar vom Gewicht w exakt auf das vom Gewicht 2 − w ab. Die Fläche hängt nur von \|1 − w\| ab, und der einzige Fixpunkt ist w = 1 (glatt). M und T lesen also bei jedem w dieselbe Fläche, was zu S1 passt. | K1 erfüllt (nicht blind) |
| B1 | Der Frame-Tausch J_B (S1) und jede lineare Abbildung erhalten den Euler-Grad (k = 1…3), können w also nicht tauschen. J_B macht aus w₀^k die Mode i·conj(w₀)^k, vertauscht also die zwei Moden größter Ladung (m = +j ↔ −j), die „Gewicht 2“ zählt. | blind; Nebenbefund |
| B2 | Das Weyl-Element der Tiefen-sl(2) aus H371 ist die Verdrehungseinheit i (i² = −1). Es gibt D ↦ −D und P ↦ K exakt, also die Viertelphase bzw. t = it (H317). | erfüllt (Standard) |
| B3 | i ist eine Drehung um 90° und keine Spiegelung. Auf dem Kern macht es aus der Verteilung (cos²κ, sin²κ) die Verteilung (sin²κ, cos²κ). Unter i fest ist die Verteilung nur bei 45°. i·C ist die Spiegelung an der 45°-Achse, also die zweite Zeitumkehr aus H380 (T1). „Kern selbstdual (w = 1)“ ist damit gleichwertig mit Z2. | K2 nur mit Z2 |
| C | p(w), der Anteil des Spin-½-Terms, ist ≥ ½ für alle w ∈ [−0,9; 2,9], mit Minimum genau bei w = 1 (p(0) = 0,549161, p(3/2) = 0,510892). K = ⅔ verlangt 1 − p(w_N) = p(w_D), und das geht nur bei w_N = w_D = 1. Jeder Bruch mit zwei verschiedenen Gewichten liegt unter ⅔ (K(0,1) = 0,6339, K(1,0) = 0,6368). | K3 nicht erfüllt (blind) |
| D | Das Spin-0-Element g₀ = (1−w)/2 + ½J ist genau für w = 0 der Kernprojektor C = (1+J)/2 (idempotent, lichtartig, Fläche 0). Für w = 2 ist es −(1−C) (lichtartig, nicht idempotent), für w = 1 ist es ½J (Fläche ½). | exakt; K4 nur als Lesart |

## Einordnung
1. **Zwei Frames in einem Bruch geht in dieser Form nicht.** Mit der Zuordnung aus H471 (Nenner = Spin-½-Anteil, Zähler = alle Spins) ist ⅔ der
   größte Wert von K, und er wird nur erreicht, wenn beide Teile glatt zählen. Koide gehört also ganz zum selbstdualen Gewicht w = 1 und m_W ganz
   zu w ∈ {0, 2}. Die beiden Gewichte gehören zu zwei getrennten Ablesungen, nicht zu einem Bruch.
2. **Der Tausch ist die Viertelphase, nicht J_B.** w ↦ 2 − w kommt aus der Verdrehungseinheit der Tiefen-sl(2). Unter ihr ist der Kern genau dann
   fest, wenn er bei 45° liegt. „Kern liest glatt“ und Z2 sind damit eine Aussage (Umschreibung, wie T1 in H322/H380).
3. **Gewicht 0 als Spin-0-Regel.** Casimir heißt: Der Spin-0-Anteil hat Fläche 0 und ist bei w = 0 genau der Kernprojektor C. Die Zählung ab
   j = ½ braucht dann keine Zusatzregel, weil Spin 0 kein Durchstoßpunkt ist. Bei glatt bekäme Spin 0 die Fläche ½ und müsste von Hand
   ausgeschlossen werden. Das ist eine Lesart, denn die Familie g_j mit festem 1-Anteil bleibt gesetzt (H360).
4. **Nebenbefund zu Ansatz 2 des Koordinators.** Der Frame-Tausch J_B vertauscht genau die zwei Moden, die Gewicht 2 zählt. Ob „nur dieses
   Paar zählt“ aus S1 und S6 folgt, ist ein eigener Test.

## Hergeleitet, gesetzt, nachträglich
| Aussage | Status |
|---|---|
| D ↦ −D ⇔ w ↦ 2 − w; Fixpunkt w = 1; Fläche nur von \|1 − w\| | hergeleitet (exakt) |
| Weyl-Element = Verdrehungseinheit i; i·C = 45°-Spiegelung | hergeleitet (exakt) |
| Kern unter i fest ⇔ 45° (Z2) | hergeleitet; Z2 bleibt gesetzt |
| K(w_N, w_D) ≤ ⅔, Gleichheit nur bei 1/1 | numerisch (Scan, zwei Werkzeuge) |
| M liest w = 0 (Spin-0-Anteil = C) | Lesart, gesetzt |
| J_B vertauscht m = ±j | hergeleitet (Nebenbefund) |

## Seed-Liste
Die Zahl bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen). Vermerke kommen zu S2 (C2 ⇔ Spin-0-Anteil = Kernprojektor, Lesart) und zu Z2
(Kern selbstdual unter der Viertelphase ⇔ 45°).

## Grenzen
Die Frame-Zuordnung im Bruch ist die aus H471 (eine Lesart). Andere Brüche, etwa mit Gewichten je Generation, wurden nicht gerechnet. Der Scan
von p(w) ist numerisch (Schrittweite 0,1, dazu Einzelwerte). Die Tiefen-sl(2) wurde nur in der 2×2-Darstellung geprüft.
