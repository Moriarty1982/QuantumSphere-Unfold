# Vorab H246 (k463): Senkt die ℤ₃-Regel den θ₁₂-Boden (OP4)?

**Datum:** 2026-11-28, vor der Rechnung committet. **Anlass:** Marc (21:53) „3. dann 2. dann 1.“, Schritt 2 heißt OP4 im Mischungsstrang mit ℤ₃/ℤ₆
(H241–H245) als neuem Zugang.

## Vorwissen geprüft
- **H208/k418:**
  - Die feste Spalte v₀ ergibt |U_e1|² = 2/3 und damit TM1. Nur mit K₂ ist sin²θ₁₂ = 0,3195 (+2,5σ).
  - Über Einzelrichtungen und Paare der 8 DIRS-Richtungen liegt der Boden bei 0,3155 (+1,9σ), erreicht über S+d+K₂, wenn Massen erhalten bleiben
    (ρ = 1) und |sin δ| > 0,99 gilt.
  - Ohne die CP-Bedingung liegt der Boden bei 0,2336.
  - Die Daten bräuchten |U_e1|² = 0,681.
- **H243:**
  - Die θ₁₃-Richtungen (b, K₂, S+b, S−q) sind rein ℤ₃-geladen (Klasse-0-Anteil 0).
  - S+d hat (⅓, ⅓, ⅓), ist also gemischt. sin²θ₁₂ = ⅓ sitzt im geladenen Teil des Baums.
- **H244/H245:**
  - θ₁₃-Richtungen sind „zwei Kopien gegenphasig“ (ℤ₂-ungerade).
  - Das Zweigvorzeichen folgt aus Gültigkeitsbedingungen (Entscheidung des Autors 22:37).
- **H206:** K₂ ist die eindeutige massenerhaltende θ₁₃-Richtung.

## Größen (gesetzt)
- Ladungsbasis t_k (T-Eigenbasis), Dirac-Regel: Klasse (j − i) mod 3 (H243).
- **Raum G (ℤ₃-Regel):** alle hermiteschen Störungen D des geladenen Sektors mit Klasse-0-Anteil 0, also außerdiagonal in der Ladungsbasis.
  G ist 6-dimensional und enthält K₂, S+b und S−q.
- **Kontrollraum:** die 8 DIRS-Richtungen (wie H208), gleiche Suche.
- **Suche:**
  - 2000 zufällige Richtungen u auf der Einheitssphäre des Raums (Seed 463).
  - Für jede Richtung die kleinste Stärke κ > 0 mit sin²θ₁₃ = Datenwert (Massen exakt nachgeführt, Maschinerie k371).
  - Danach lokale Verfeinerung der 10 besten Richtungen.
  - Filter wie H208: |ρ − 1| < 2·10⁻³ (Massen-Erhaltung), |sin δ| > 0,99.
- Der Klasse-0-Raum (diagonal in der Ladungsbasis) kommutiert mit T. C + D bleibt zirkulant, θ₁₃ bleibt 0; er wird nur als Kontrolle gerechnet.

## Hypothese
Wenn Korrekturen nur aus rein ℤ₃-geladenen Richtungen kommen dürfen (wie θ₁₃), senkt das den θ₁₂-Boden bei erhaltenen Massen und maximaler CP
in den 1σ-Bereich der Daten.

## Kriterien
- **Messgröße:** min sin²θ₁₂ in G unter Massen-Erhaltung und |sin δ| > 0,99, mit θ₁₃ auf dem Datenwert.
- **trägt:** |z(θ₁₂)| ≤ 1 und θ₂₃ innerhalb 3σ.
- **trägt teilweise:** min sin²θ₁₂ ≤ 0,3185, also mindestens 0,001 unter K₂ allein, aber |z| > 1.
- **widerlegt:** min sin²θ₁₂ > 0,3185, die ℤ₃-Regel senkt den Boden also nicht.
- **Nur Bericht:**
  - Böden ohne CP-Bedingung.
  - Pareto-Front θ₁₂ gegen |sin δ| in G.
  - Kontrollraum DIRS mit gleicher Suche; das prüft, ob der Paar-Scan von H208 den Boden verfehlt hat.
  - Teilräume G ∩ symmetrisch und G ∩ antisymmetrisch.
  - Klasse-0-Kontrolle.
- **Nicht blind:** K₂ ∈ G ergibt 0,3195 (bekannt), S+d ∉ G (H243). Der Boden in G ist nicht vorab bekannt.

## Werkzeuge
Python k463 (Suche, Maschinerie k371), Wolfram k463b (exakt: Basis von G, Klassen, Zugehörigkeit von K₂, S+b, S−q, S+d; numerische
Nachrechnung des besten Punkts). Qiskit nicht einschlägig.
