# Vorab H263 (k480): Legt das Kopie↔Kante-Wörterbuch von N̂ die Zuordnung (und das Vorzeichen) der θ₁₂-Störung fest?

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (08:55 MEZ) nach H262, Weg 2 der Weggabel: Kopie↔Kante und Orientierung aus
der Feldgleichung herleiten. Mit Opus (Fable gesperrt); Schritte, die ein neues Prinzip brauchen, werden für Fable festgehalten. Nummern H263/k480 gegen
`origin/main` (5a8a60b) geprüft. **Einstufung:** D1–D3 blind (die Zuordnung des Wörterbuchs zu den 12 Zuordnungen aus H258 ist nicht vorab bekannt).

## Vorwissen geprüft
- **H173/k370:** N̂ = [[1, b, c], [b, 1, −b], [c, −b, 1]], c = l_min − 1 = √2·o_k der Kopie mit kleinstem |l| (bei δ_ν = π/6 − x ist das k = 1), b aus den
  beiden anderen Kopien. N̂ setzt also Kopie 1 auf die Kante (0,2).
- **H255/k472:** Knotenkopie (k = 2, o₂ = 0 am Baum) trägt Δo auf die Kante (0,1) und gibt a = −30° exakt.
- **H258/k475:** 12 S₃-äquivariante Zuordnungen, je dim 1; Fenster nur Z01 (−30° − x/2) und Z11 (−30° + x/2); Baum-Restsymmetrie wählt 0°/±90° (C3).
- **H262/k479:** Kernphase trennt Z01/Z11 nicht (exakte Spiegelsymmetrie um −30°). **H261:** Anteils-Stärke (2/3).
- **H237, H247:** drei G₂-Kopien auf 𝕊, Feld dreht als Spinor; Kopie k = Brannen-Phase δ + 2πk/3, d. h. Kopie k gehört zu Generation k. Eine Kanten-Zuordnung
  wurde dort nicht hergeleitet.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Ansatz
N̂ (Kopie 1 → Kante (0,2)) und die Knotenkopie (Kopie 2 → Kante (0,1)) folgen beide dem Muster **„Kopie k ↔ Kante gegenüber dem Ort k“**. Vervollständigt:
Kopie 0 ↔ Kante (1,2). Dieses Wörterbuch L_W(o) = Σ_k s_k o_k j_{opp(k)} macht Kopien-S₃ und Orts-S₃ zur selben Gruppe (Kopie k = Ort k = Generation k).
Die Vorzeichen s_k der Ströme sind eine eigene Wahl; als natürliche Wahl gelten die Vorzeichen der Einträge in N̂: Kante (0,2) +, (0,1) +, (1,2) −.

## Tests und Kriterien
- **D1 (blind):** Für welche Vorzeichen s ∈ {±1}³ (bis auf global) ist L_W, auf das Dublett und G_anti eingeschränkt, proportional zu einer der 12 Zuordnungen
  aus H258? Welche?
- **D2 (blind):** Mit N̂-Vorzeichen (+, +, −): Lage a von P = L_W(Δo) in G_anti; im Fenster? Z01, Z11 oder keine?
- **D3 (blind):** Lagen aller Vorzeichenklassen.
- **Urteil:** **trägt**, wenn D2 im Fenster liegt und genau eine von Z01/Z11 trifft (Zuordnung und Vorzeichen aus dem Wörterbuch). **Trägt teilweise**, wenn das
  Wörterbuch eine Fenster-Zuordnung trifft, aber erst mit anderen Vorzeichen als denen von N̂. **Widerlegt**, wenn keine Vorzeichenklasse Z01 oder Z11 trifft.
- Danach, je nach Ergebnis: volles Modell mit Anteils-Stärke (H261), und was für die Orientierung L(e₈)/R(e₈) offen bleibt (für Fable notieren).

## Werkzeuge
Python (Maschinerie k475/k478), Wolfram exakt für L_W und die Lagen. Qiskit und HDL nicht einschlägig.
