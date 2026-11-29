# Ergebnis H258 (k475): Kopien-Amplituden als eigener Freiheitsgrad, S₃-äquivariante Kopplung an die Kantenströme

**Datum:** 2026-11-29. **Vorab:** `Vorab_H258_Kopien_Freiheitsgrad.md` (Commit c5742dc, vor der Rechnung). **Rechnung:** `k475_test_h258.py` → `k475_out.txt`;
**Gegenprobe:** `k475b_gegenprobe.wl` → `k475b_out.txt` (Wolfram, exakt; über den Wolfram-Kernel des MCP-Evaluators). Alle Geraden, Verträglichkeiten und
Stärken stimmen zwischen Python und Wolfram überein. Mit Opus gerechnet (Marcs Wahl „2.“ nach H257).

**Urteil nach Vorab: trägt teilweise** (C1 erfüllt, C2 für 2 von 12 Zuordnungen, C3 und C4 nicht erfüllt, C5 wie erwartet).
- Eingefrorene Vorhersagen (Register v5.6.0) sind nicht berührt. OP4 bleibt offen, φ bleibt Messzahl.

## Was herauskommt
1. **Die Kopien-Ebene macht die Wurzel weg, wie in H257 verlangt.** Jede S₃-äquivariante Kopplung P = λ·L(o − o_Baum) ist in beiden G_anti-Richtungen linear in x.
2. **Schur legt die Form fest, nicht die Lage.** Die Ortsgruppe, die C(ρ, ·) auf sich abbildet, hat 12 Elemente; es gibt 12 zulässige Zuordnungen Kopien-S₃ ↔ Orts-S₃.
   Für jede ist der Raum der äquivarianten L eindimensional (C1), ohne Umlauf-Anteil. Die Geraden liegen aber auf allen Vielfachen von 30°. Welche gilt, ist
   genau die Wahl der Zuordnung, also das Wörterbuch Kopie ↔ Kante aus H254/H255 in neuer Form.
3. **Zwei Zuordnungen treffen das Fenster** (C2), exakt: Z01 gibt a = −30° − x/2 = −31,13° (das ist W2Δ aus H254), Z11 gibt a = −30° + x/2 = −28,87°. Sie
   unterscheiden sich in der Orientierung des ℤ₃ (Kopienschritt ↔ T bzw. T⁻¹) und in der Spiegelung (Orte 1↔2 bzw. 0↔2, je mit K).
4. **Ohne Abzug des Baums** (C5) ist P = λ·L(o) die Lage +57,73° mit Stärke √6: genau K₂ im Wortlaut aus H254. Die Kopplung an das ganze o zerstört den Massenfit.
   Die Kopien-Kopplung **ist** also der K₂-Term, und „nur der Versatz koppelt“ bleibt eine eigene Setzung.
5. **Die Restsymmetrie des Baums wählt gegen das Fenster** (C3). Verträglich mit Kopien-Stabilisator (o_k → −o_{1−k}) ↔ σ = (0↔2)∘K sind nur 4 Zuordnungen,
   und die liegen auf 0° oder ±90°. Eine symmetrische Wahl der Zuordnung führt also aus dem Fenster heraus.
6. **Stärke** (C4): Mit der Normierung der Knotenkopie (‖L u‖ = 2 für einen Einheitsvektor u im Dublett) ist κ = 2√(3 − 3 cos x) = 2√6 sin(x/2) = 0,0969, also
   1,53-mal κ*. Der Faktor 2/3 erscheint wieder als Rahmenfaktor (H254/H255). Mit der Stärke nach Regel (iv): Z01 θ₁₃ −1,50σ, θ₁₂ +0,12σ, θ₂₃ +1,45σ, δ_CP 101,4°;
   Z11 θ₁₂ +0,31σ, δ_CP 100,5°. Mit eigener Stärke θ₁₃ +7,8σ.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zweifach):** Ortsgruppe 12 Elemente, 12 Zuordnungen; je eindimensionale äquivariante Kopplung ohne Umlauf; Geraden {0°, ±30°, ±60°, ±90°, 120°, 150°};
  Z01/Z11 exakt bei −30° ∓ x/2; κ = 2√(3 − 3 cos x) für alle; C3-Verträglichkeit nur für 0°/±90°; ganzes o gibt K₂ im Wortlaut (+57,73°, √6).
- **Gesetzt:** die Zuordnung (eine von 12; im Fenster nur Z01 oder Z11), das Vorzeichen von λ, der Bezug auf o_Baum, die Normierung von L (Faktor 2/3).
- **Nachträglich gesehen:** Die äquivariante Kopien-Kopplung reproduziert H254 vollständig (W2 = ganzes o, W2Δ = Versatz unter Z01). H254–H256 waren also
  schon Schnitte durch diese eine Familie; die Kopien als Feld bringen keine neue Auswahl, solange die Kopplung linear und rein symmetrisch ist.

## Was ein neues Prinzip braucht (für Fable festgehalten)
1. **Warum nur der Versatz koppelt.** Eine Lesart: Die Störung koppelt an den Strom der Kopien (Ableitung nach dem Kopienwinkel, Δo ≈ x·∂o/∂δ am Baum), nicht an
   ihre Lage. Das wäre eine Kopplung an einen Noether-Strom des Kopienkreises und würde den Baum-Anteil von selbst ausschließen.
2. **Welche Zuordnung.** Die Orientierung T gegen T⁻¹ könnte aus der Chiralität der Feldgleichung kommen (H247/H251, L(e₈)); die Spiegelung (1↔2 bzw. 0↔2 mit K)
   ist offen. Die naheliegende Forderung „mit der Baum-Symmetrie verträglich“ schließt das Fenster gerade aus.
3. **Die Stärke.** Der Rahmenfaktor 2/3 ist die Normierung von L, eine Kopplungskonstante; ohne eine Wirkung mit fester Normierung bleibt er gesetzt.

## Einordnung
Die vierte Runde mit „trägt teilweise“ zur selben offenen Voraussetzung (Lage, Vorzeichen und Stärke der θ₁₂-Störung). H258 zeigt, dass der in H257 benannte
fehlende Freiheitsgrad die Wurzel beseitigt, aber die Wahl in die Zuordnung der Dreier-Symmetrien verschiebt. Die Bilanz der Setzungen (H255, fortgeschrieben in
H257) ist damit um eine Zeile länger: Wörterbuch → Zuordnung Kopien-S₃ ↔ Orts-S₃ (12 Möglichkeiten, 2 im Fenster).

## Weggabel für den Autor
1. Strang ruhen lassen; Ergebnis: die Kopplung ist bis auf die Zuordnung und eine Konstante festgelegt (empfohlen, bis Fable frei ist).
2. Mit Fable die Strom-Kopplung (Prinzip 1) herleiten und prüfen, ob die Feldgleichung die Zuordnung (Prinzip 2) festlegt.

## Werkzeuge
Python (numpy/scipy, Maschinerie k471/k466/k370) für Gruppe, Äquivarianz (SVD), Normierung und volles Modell; Wolfram exakt für dieselbe Aufzählung, die
Lösungsräume, die Geraden und κ(x). Qiskit und HDL-Vergleich nicht einschlägig.

Vergeben: H258, k475. Nächste frei: H259, k476.
