# H429 · Woher kommt der Versatz j = k + 1 zwischen Brannen-Index und Kopie? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „Versatz j = k + 1 klären“ (Weggabel nach H428).
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H429, k659 (gegen `origin/main` und
offene Zweige geprüft).

## Vorwissen geprüft
- **H428 (nachträglich):** Im Kettenzustand (c > 0, δ = +15°, S8) passen die Massenränge der Plätze zu den Kopien (e ↔ 2, μ ↔ 1, τ ↔ 0). Die
  Brannen-Indizes der Eigenwerte 1 + √2ρ cos(δ_e + 2πj/3) passen nur mit j = k + 1 (mod 3), nicht mit j = k.
- **k525:** `START_D = π/12 − φ + 2π/3` („wie k371“). Die Brannen-Phase des Matrixmodells enthält also ein zusätzliches 2π/3. H272 nennt
  δ_e = 132,6377° = 12,64° + 120°.
- **H247:** Überlapp des Feldes mit Kopie k ist cos(θ/2 + 2πk/3), also Brannen-Form mit δ = θ/2 und **+**2πk/3.
- **H422/H426:** Kopien U_k = u(2πk/3 − δ, n_k), Masse ∝ 1 + √2 cos(2πk/3 − δ), also **−**2πk/3 relativ zu δ (Spiegel k ↦ −k gegenüber H247).
- **H264:** Das Wörterbuch Kopie ↔ Kante gilt für beide Zuordnungen Generation → Kopie (direkt und Halbwinkel), weil „die dritte“ unter
  k ↦ −k die dritte bleibt.
- Auf Papier: δ_e ↦ δ_e + 2π/3 vertauscht nur die Indizes j zyklisch, das Spektrum bleibt. C(ρ, δ + 2π/3) = D·C(ρ, δ)·D⁻¹ mit
  D = diag(1, ω, ω²) (Vorzeichen von ω zu prüfen). Ob das bei vorhandener Störung P sichtbar wird, hängt davon ab, ob D mit P vertauscht.
  Das ist offen und wird gerechnet.

## Hypothese
Der Versatz j = k + 1 ist kein eigenes Bit. Entweder ist er eine reine Umbenennung ohne Wirkung auf irgendeine Messgröße, oder er folgt aus
schon vorhandenen Wörterbüchern (Halbwinkel H247, Richtung k ↦ −k zwischen H247 und H422, S8).

## Tests
Rahmen: `k525_modell.py`, `k658_zweig_masse_h428.py`, `k657_baum_dcp_h427.py`, Kopien aus `k652_masse_generation_h422.py`, Feld aus H247
(`spin_lift_kreis_h247/`).
- **T1 Herkunft:** Mit START_D ohne den Summanden 2π/3 (also π/12 − φ) und mit −2π/3 das Modell lösen. Welche Brannen-Phase δ_e kommt heraus,
  welcher Versatz j − k? Liegt der Versatz genau am Startwert bzw. am gewählten Zweig des Massenfits?
- **T2 Wirkung:** Sind sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, |U_e1|², sin δ_CP für δ_e, δ_e ± 2π/3 gleich (bei gleicher Störung P im Ortsbild)? Exakt
  prüfen, ob D·P·D⁻¹ = P gilt oder nicht. Wenn die Winkel sich ändern: Welche der drei Phasen passt zu den Daten, und wie weit liegen die
  anderen daneben?
- **T3 Herleitung:** Den Versatz aus den Wörterbüchern ableiten: H247 (+2πk/3, δ = θ/2) gegen H422 (−2πk/3, δ), Halbwinkel-Abbildung der
  Kopienphase auf die Brannen-Phase, Massenrang. Ergibt die Kette H247 → H422 → Matrix genau j = k + 1, und an welchem Glied entsteht die
  Verschiebung?
- **T4 Kontrolle:** Spiegel (c, δ) ↦ (−c, −δ) mit k ↦ −k und B2-Zweig (H428): Wie verhält sich der Versatz dort?
- **Gegenprobe Wolfram:** T2 (D·P·D⁻¹ gegen P, Winkel für die drei Phasen) und T3 exakt im kanonischen Fall.

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **widerlegt:** Der Versatz ändert Messgrößen (T2), und weder der Bestand (T3) noch die Daten wählen eindeutig eine der Phasen (mehrere passen
  gleich gut). Dann ist er eine offene diskrete Wahl, die bisher nicht in der Seed-Liste steht. Die Seed-Liste steigt um ein Bit.
- **trägt:** Entweder ist der Versatz ohne Wirkung auf alle Messgrößen (T2 exakt, dann reine Umbenennung), oder er ändert Messgrößen und T3
  leitet ihn ohne neue Wahl aus H247, H422 und S8 her. Die Seed-Liste bleibt gleich, die Lücke im Wörterbuch ist geschlossen.
- **trägt teilweise:** Der Versatz ändert Messgrößen, nur eine Phase passt zu den Daten, aber T3 leitet ihn nicht her. Er ist dann
  rückwärts bestimmt (aus den Winkeln), keine Herleitung. Die Seed-Liste bleibt gleich, aber das wird als verdeckte Wahl im Massenfit vermerkt.

## Welcher Eintrag könnte sinken
Keiner. Der Test kann eine Lücke schließen oder eine verdeckte Wahl aufdecken (dann stiege die Zahl).

## Werkzeuge
Python `k659_versatz_h429.py` → `k659_out.txt`; Wolfram `k659b_gegenprobe.wl` → `k659b_out.txt`. Qiskit nicht einschlägig.
