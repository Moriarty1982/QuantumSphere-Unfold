# H393 · Abbildung Kern span{1, e₈} → gerade Triaden-Ebene (s, e₃) · Ergebnis

03.12.2026. Vorab: `Vorab_H393.md` (vor der Rechnung committet). Katalog `k621_katalog.md` (19 Fundstellen), Python `k621_test_h393.py` → `k621_out.txt`,
Wolfram-Gegenprobe `k621b_gegenprobe.wl` → `k621b_out.txt` (alle Zahlen gleich; Wolfram über den MCP-Evaluator, Ausgabe aus den Evaluator-Antworten
zusammengesetzt; `C`/`O` als `Cm`/`Om` wegen geschützter Symbole, `Reduce` statt `Solve`).

## Urteil: widerlegt

Der Bestand gibt keine Abbildung vom Kern auf die Triade. Die einzige Abbildung, die A erfüllt, ist die Konvention aus H384 B3. Sie steht nirgends im Bestand.
M1 und M2 scheitern an A, und M3 ist im Bestand nicht definiert. W behält die eigene Zuordnung C ↔ S als Setzung.

## A (nicht blind): Lösungsmenge
- Auf dem Kern: C = diag(1, −1), L8 = Drehung um 90°, L8·C = σ_x. Auf der geraden Ebene (s, e₃): S = diag(1, −1), J_v = σ_x.
- Die Bedingungen Φ C Φ⁻¹ = S und Φ (L8·C) Φ⁻¹ = J_v haben genau zwei isometrische Lösungen, Φ = ±1 (e₀ → s, e₈ → e₃). Es gibt keine freie Drehung, nur das globale Vorzeichen.
- „Kern-45° ↔ v“ ist keine eigene Forderung, sondern folgt aus den beiden Konjugationen.
- C ↔ S allein lässt vier Lösungen diag(±1, ±1) zu. Die Gegenlage Φ = ±diag(1, −1) führt auf J_v′ (135°).
- Die Richtung d der Triade hat kein Urbild (Kern 2-dimensional, Triade 3-dimensional).
- Kontrollen: Raster mit 7200 Winkeln × 2 Orientierungen und Wolfram `Reduce` bestätigen das.

## B1 (Katalog)
Keine der 19 Fundstellen bildet Kern und Triade aufeinander ab, und keine ordnet einer Sonde eine Kernachse, Kopie oder Generation zu. Ausdrücklich dagegen sprechen:
- `native-operator-link.tex:182-188`: Sondenkanäle sind keine Generationskoordinaten; eine Einbettung wird verlangt, aber nicht angegeben.
- `v5-research-layers.tex:2885`: „no native embedding of the three-mode selector into P_C7“.
- `generation-coupling.tex:300-306`: verlangt einen gemeinsamen Träger, gibt aber keine Abbildung.

`prop:triadic-two-probe` und `prop:closure-equation` geben nur die Blockform, und P̂_{C₇} ohne Matrix. H383, H384 B3 und H385 führen die Zuordnung nur als Annahme.

## B2 (Kandidaten)
- **M1 (Ψ_⊥ ∝ L8·Ψ_s):** T_⊥/√2 = σ_x ist eine Spiegelung (det −1), L8 auf dem Kern eine 90°-Drehung (det +1). Die beiden sind nicht konjugiert.
  - Konjugiert zu T_⊥/√2 ist L8·C, aber nur über die Setzung C ↔ S.
  - Exakt gilt (T_⊥/√2)·S = L8|Kern unter Φ = 1 (Nebenbefund, nachträglich).
  - Ψ_⊥ = L8Ψ_s steht nirgends im Bestand.
- **M2 (Generationen = Triade, Koide):** K = ⅔ gilt für jedes δ. Die Koide-45° liegen in der Ebene (u, f̂(δ)), die mit δ mitdreht (a/√6 = (u + f̂)/√2), und nicht in der festen Ebene (s, e₃).
  - Die Gewichte ¼, ¼, ½ sind für kein δ und keine der 6 Zuordnungen erreichbar (kleinste maximale Abweichung 0,2214).
  - Eine Amplitude ∝ v ergibt K = 6 − 4√2 ≈ 0,343 statt ⅔.
  - 45° in (s, e₃) verlangt cos(δ + 2πc/3) = 3 − 2√2, also eine Zusatzbedingung.
- **M3 (P̂_{C₇}):** Im Bestand gibt es keine Matrix dafür, die Prüfung ist damit nicht möglich.

## C: Folge für W
W braucht weiter die Zuordnung Kern → Triade (C ↔ S, e₀ → s, e₈ → e₃) als eigene Setzung. Sie ist eindeutig bis aufs Vorzeichen, aber nicht hergeleitet.
„W bei 45°“ ist deshalb nur unter dieser Setzung dieselbe Aussage wie „Kern bei 45°“ (Z2).

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Eindeutigkeit Φ = ±1 unter A.
  - „45° ↔ v“ folgt aus C ↔ S und L8·C ↔ J_v.
  - M1 und M2 sind mit A unvereinbar (Determinante bzw. K-Identität).
- **Gesetzt (unverändert):** Zuordnung C ↔ S (H384 B3).
- **Nachträglich:**
  - (T_⊥/√2)·S = L8|Kern.
  - Die Koide-45° sind ein anderer Winkel in einer anderen Ebene.

## Seed-Liste
Die Zahl der Einträge bleibt gleich. W hat keinen eigenen Eintrag, und die Zuordnung Kern → Triade bleibt eine Setzung außerhalb der Zählung (Z2 bleibt).

## Weiter (Reihenfolge laut Marc)
Da H393 nicht trägt, folgt als Nächstes H394: Die triadischen Austauschslots in OP5 sollen eine native Quelle für ε = g und χ = √2 g liefern. Danach kommt die Mehrkern-Ablesung.
