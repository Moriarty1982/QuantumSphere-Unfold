# H371 · Legt der Bestand die Tiefe als Logarithmus einer Skala fest? Ergebnis

02.12.2026. Vorab-Notiz: `Vorab_H371.md` (vor der Rechnung committet). Hauptrechnung Wolfram (`k599_tiefe.wl` → `k599_out.txt`,
Nachtrag `k599c_wandalgebra.wl` → `k599c_out.txt`), Gegenprobe Python (`k599b_gegenprobe.py` → `k599b_out.txt`).

**Urteil: trägt teilweise.** Die konformen Abbildungen längs der Tiefe e₈ bilden für das Spinorfeld eine exakte sl(2,ℝ), und diese ist
genau die Zwei-Wand-Algebra aus H276: Streckung D = Spiegel, Verschiebung P₈ = Null-Einheit (u² = 0), P₈ + K₈ = Verdrehung, mit
Killing-Form = 8 u². „Tiefe = ln r“ ist damit die Spiegel-Lesart des Bestands, keine neue Art von Setzung. Unter der sl(2) des Feldes selbst
trägt der Kern aber das Gewicht 3/2 und wird mit den Richtungen gemischt; das Gewicht 1 aus H370 bleibt eine Lesart der Kernkomponenten.
Welcher Erzeuger die Tiefe ist (D oder P₈), legt der Bestand nicht fest.

## Befunde

| Teil | Befund | Werkzeug |
|---|---|---|
| A Skalar | K₈^{(w)} = 2x₈(E + w) − r²∂₈ bildet harmonische Funktionen genau für w = 1 auf harmonische ab. | Wolfram exakt; Python |
| B Spinor | K₈^{sp} = 2x₈(E + w) − r²∂₈ + c·x̸Γ₈ bildet Lösungen von D genau für (w, c) = (2, 1) auf Lösungen ab. Wegen x̸Γ₈ = −x₈ + Σ_a x_aΓ_aΓ₈ ist das Gewicht effektiv 3/2 mit Spinterm Σ_a x_aΓ_aΓ₈. | Wolfram exakt (Tripel {1,2,3}, n = 1, 2); Python alle 35 Tripel |
| C Kern | Kein skalares Gewicht w′ gibt C K₈^{sp} ψ = K₈^{(w′)}(Cψ), weder im wachsenden (drei Tripel) noch im abfallenden Zweig; der Mischterm C Σ_a x_aΓ_aΓ₈ Aψ ist ungleich null. | Wolfram exakt; Python |
| D sl(2) | Auf allen Lösungen n = 1, 2: [D,P] = −P, [D,K] = K, [P,K] = 2D (D = E + 3/2). Killing-Form B(aD + bP + cK) = 2a² − 8bc, Signatur (−,+,+); B(D) = 2, B(P) = 0, B(P+K) = −8, B(P−K) = 8. | Wolfram exakt; Python |
| c Wandalgebra | In der 2×2-Darstellung: D = j/2 (Spiegel, j² = +1), P + K = −i (Verdrehung, i² = −1), P − K = ji (zweiter Spiegel), P = (ji − i)/2 mit P² = 0. Alle Quadrate skalar, B = 8u². Flüsse: exp(sD) = diag(e^{s/2}, e^{−s/2}) (Spiegel-Lesart), exp(sP) = 1 + sP (Null-Lesart, linear), exp(s(P+K)) = Drehung (Verdrehung). | Wolfram exakt |
| c Exponenten | Unter dem Feld (Gewicht 3/2) haben die Kernkomponenten die Streckeigenwerte m + 3/2 und −m − 1/2 (Summe 1, nicht symmetrisch); symmetrisch ±(m+1) nur mit dem Gewicht 1. | Wolfram |

## Einordnung

1. **„Tiefe = ln r“ ist die Spiegel-Lesart.** Die Dreiteilung der sl(2)-Elemente nach dem Vorzeichen der Killing-Form ist exakt die
   Dreiteilung Spiegel / Null / Verdrehung aus H276; die Null-Einheit ist auch hier „Spiegel und Verdrehung gleich stark“
   (P = (ji − i)/2). Die Streckung D erzeugt den Exponentialfluss, also Tiefe = ln r; die Verschiebung P₈ erzeugt den linearen Fluss,
   also Tiefe = x₈. Das ist nicht blind: Jede reelle sl(2) hat diese Einteilung. Neu und blind ist, dass die Spinor-sl(2) mit den
   Sedenion-Γ exakt schließt (alle 35 Tripel) und dass ihr Spinterm Kern und Richtungen mischt.
2. **Der Bestand legt die Wahl nicht fest.** Beide Lesarten stehen schon in H276/H318 nebeneinander; H371 zeigt, dass sie zwei
   verschiedene Erzeuger derselben sl(2) sind. Für (k+1)² (H367–H370) braucht man die Tiefe als D (Spiegel-Lesart), für ½ ln 3 die
   Null-Lesart u² = 0 an der Wand zu M (H276, H286). Gelten beide für dieselbe Tiefe, widerspricht sich das: D und P₈ sind nicht
   konjugiert (B = 2 gegen B = 0). Für verschiedene Wände oder Rollen ist es kein Widerspruch. Benannt, nicht aufgelöst.
3. **Gewicht des Kerns.** Die sl(2) des Feldes gibt dem Kern das Gewicht 3/2 und mischt ihn mit den Richtungen (Teil C). Die
   symmetrischen Exponenten ±(m+1) entstehen nur, wenn man die Kernkomponenten wie eigene skalare Felder mit Gewicht 1 behandelt. Das
   bleibt die Lesart aus H370.

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| Spinor-sl(2) längs e₈ mit (w, c) = (2, 1), exakt, alle Tripel | **hergeleitet** |
| Zuordnung D ↔ Spiegel, P₈ ↔ Null (u² = 0), P₈ + K₈ ↔ Verdrehung, B = 8u² | **hergeleitet** (exakt; Einteilung selbst Standard) |
| Kern unter dem Feld: Gewicht 3/2, gemischt | **hergeleitet** |
| Tiefe = ln r (D statt P₈ als Tiefen-Erzeuger) | **gesetzt** (Spiegel-Lesart; Bestand wählt nicht) |
| Gewicht 1 für die Kernkomponenten | **gesetzt** (Lesart nach H363/H364) |
| Spannung D (für (k+1)²) gegen u² = 0 (für ½ ln 3) bei derselben Wand | nachträglich benannt |

## Seed-Liste

Zahl gleich. Kein Eintrag fällt weg. Die Setzung „Tiefe = ln r“ in S2 heißt jetzt genauer „Tiefen-Erzeuger = Streckung D
(Spiegel-Lesart), nicht Verschiebung P₈ (Null-Lesart)“; dazu bleibt die Lesart „Gewicht 1 je Kernkomponente“.

## Grenzen

Polynomlösungen bis Grad 2 (Teil B–D) bzw. harmonische Stichproben bis Grad 4 (Teil A); die sl(2)-Relationen sind als
Operatoridentitäten allgemein, die Rechnung prüft sie auf diesen Räumen. Flacher Raum ℝ⁴, kein Wandmodell der Frames. Es wurde kein
Parameter an β angepasst.

## Weggabel

- (a) Strang „Grund für (k+1)²“ ruhen lassen und H368–H371 als Runde v5-r07 einbauen (Empfehlung: die offene Wahl ist jetzt scharf
  benannt, ein weiterer Test im Bestand findet keinen neuen Grund).
- (b) Prüfen, ob die Wand zu M und die Tiefe des Kerns dieselbe Wand sind (dann Widerspruch D gegen u² = 0) oder verschiedene.
- (c) Ein Feld mit Gewicht 1 am Kern suchen, das die Mischung aus Teil C aufhebt (z. B. Kern als eigenes Skalarfeld), und prüfen,
  ob der Bestand es trägt.
