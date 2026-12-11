# Vorab H576 (k849): Sind die Marken 0°, 60°, 120° der Kernwörter eine Bahn der Kopien-ℤ₃?

11.12.2026, vor der Rechnung. Auftrag des Autors (Karte nach Runde v5-r85: „60°/120°-Wörter gegen Kopien“). Hypothese, Kriterium und
Urteil: Fable 5.2. Nummern H576/k849 nach Prüfung gegen `origin/main` (8a2f773d; H575/k848 und v5-r86 sind vergeben) und die offenen PRs (keine).

## Hypothese
In der Lage (N) liegen die reinen Kernwörter der drei Generationsfelder bei 0° (366 von 414) und ab Grad 6 bei 60° und 120° (je 24; H570 C1).
Die Deckung von Wort-Kreis und Feld-Kreis braucht drei Beine mit Kernachsen im 60°-Abstand (k842), und welcher Schritt die Beine verbindet,
steht nicht im Bestand (H571). H576 behauptet: **Die drei Marken sind eine Bahn der Kopien-ℤ₃.** Dann gäbe es eine von den Kopien
festgelegte Zuordnung Bein ↔ Marke, und der 60°-Schritt aus H571 wäre der Kopienschritt, auf den Marken abgelesen. Genauer:
(a) Eine Kopien-Operation des Bestands, auf die Buchstaben angewandt (zyklische Umbenennung k ↦ k + 1, ψ, τ = ψ∘g, e^{(2π/3)G}), führt
    die Wörter bei 0° in Wörter bei 60° oder 120° über.
(b) Mit frei verstimmten Feldphasen α_k (statt 2πk/3 − δ) trägt jedes Wort der 60°/120°-Klassen genau eine Form ±2(α_a − α_b), und die
    Formen geben eine mit den Kopien verträgliche, umkehrbare Zuordnung „Kopie k ↔ Marke“ (etwa über die Kante gegenüber k, wie in H263/H265),
    die am symmetrischen Punkt die drei Marken 0°, 60°, 120° auf die drei Kopien verteilt.
(c) Mit der Zuordnung aus (b) als Regel für die Kernachse der Beine (Bein k trägt die Marke von Kopie k, dazu eine gemeinsame Phase)
    schließen 414 von 414 Kernwörtern und 3 von 3 Feldern, ohne freie Wahl der Zuordnung.

## Kriterium und Urteil (vorab)
- **trägt:** (a) erfüllt (mindestens eine Bestands-Operation verschiebt die Klassen), und (c) erfüllt.
- **trägt teilweise:** (a) nicht erfüllt, aber (b) und (c) erfüllt: die Marken wären dann keine Bahn, aber über die Kanten an die Kopien gebunden.
- **widerlegt:** (a) nicht erfüllt und (b) oder (c) nicht erfüllt. Dann sind die Marken keine Kopien-Größe, die Zuordnung Bein ↔ Marke
  bleibt frei, und die Zutat aus H571 bleibt gesetzt.
- Zähl-Schwellen: Wort „bei Marke m“ heißt reiner Kernanteil > 1 − 10⁻¹⁰ und Winkel innerhalb 10⁻⁶° (mod 180°). „Trägt die Form f“ heißt:
  für 5 zufällige Phasensätze (Saat 576) ist der Kernwinkel gleich f(α) auf 10⁻⁸ rad (mod π), mit ganzzahligen Koeffizienten |n| ≤ 6.

## Erwartung, offen gesagt (nicht blind in Teil a)
Aus dem Bestand ist absehbar: Automorphismen lassen den Kern bis aufs Vorzeichen fest (H300), im Kern wirkt die Kopien-ℤ₃ nur als ±1
(H391, H392), und die Marken sind Ladung-0-Größen 2(α_a − α_b) (H291, H295 Z. 31, zitiert in Vorab_H571). Unter k ↦ k + 1 verschieben sich
alle α um 120°, die Differenzen bleiben. Erwartung also: **(a) nicht erfüllt.** Teil a ist damit nicht blind.
Blind sind: die Verteilung der 48 Wörter auf die sechs Formen ±2(α_a − α_b) (b), ob weitere Formen vorkommen, die Marken bei allen
Klammerungen des Grads 6 und bei Grad 8 (links- und rechtsgenormt), und die Zahl der geschlossenen Wörter unter der Kanten-Regel (c).
Vermutung zu (b), vor der Rechnung notiert: am symmetrischen Punkt fallen die drei Kanten gleichen Umlaufsinns auf dieselbe Marke; die
Marken wären dann „neutral, Umlaufsinn, Gegensinn“ (Differenzen a − b mod 3) und nicht drei Kopien. Dann wäre (b) nicht erfüllt.

## Vorwissen geprüft
- H570 (`kompensator_neu_h570/`, C1 und Nachtrag k840c): Marken 0°, 60°, 120°, δ-unabhängig; 366 + 24 + 24.
- k841, k842 (`kompensator_beine_k841/`, `kompensator_beine_biegen_k842/`): drei Stellungen ≠ Kopien-ℤ₃ (Periode 120° des Kernblocks);
  Biegungen s_k = 3δ − 60°k; „welches Bein auf welche Marke geht, ist frei (alle sechs Zuordnungen schließen)“.
- H571 (`kopienschritt_kernladung_h571/`): Kernladung c ≢ 0 (mod 3) nötig, Bestand hat c = −3 (G) und c = 0 (ψ); kein Produkt bis Länge 3
  dreht den Kern um ±60°; offene Folgefrage „Kernachse folgt 2(α_a − α_b)“ (dritte Option der Karte, hier nur soweit berührt, wie (c) es prüft).
- H291 (`vierer_summen_h291/`), H295: sichtbar 2(α_a − α_b), Sechser-Summen; Ladung 0 sieht φ nicht.
- H263, H265 (Kanten-Wörterbuch, Kopie k ↔ Kante gegenüber k), H300 (U_k = τ^k U₀), H391, H392 (Kopien-ℤ₃ im Kern nur ±1; D4).
- H574: zahme Trägheit, q ≡ ±1 mod n; hier nicht benutzt.

## Frames und Werkzeuge
Reelle Rechnung auf 𝕊 = ℝ¹⁶ (Konstruktion wie k840–k844), frame-unabhängig; J_B ist der Frame-Tausch M ↔ T (Konvention F), kein Vergleich
über Frames, keine Lehrbuchformel. Python k849 (Hauptrechnung), Wolfram k849b (Gegenprobe der Formen und der Zählung). Qiskit nicht nötig.

## Teile
- **A (nicht blind):** Klassen der 414 Wörter (Grad 2, 4, 6; links- und rechtsgenormt) vor und nach k ↦ k + 1, k ↦ −k, ψ, τ, e^{(2π/3)G}
  auf den Buchstaben; Übergangstabelle der Klassen.
- **B (blind):** freie Phasen α_k; ganzzahlige Form je Wort; Verteilung auf Kanten und Umlaufsinn; alle 42 Klammerungen bei Grad 6;
  Grad 8 links- und rechtsgenormt: Menge der Formen und Marken.
- **C (blind):** Beine J(t_k, s_k) wie k842, Kernachse nach der Kanten-Regel (Bein k auf die Marke der Kante gegenüber k, gemeinsame
  Phase frei optimiert); geschlossene Wörter und Felder am Baum und am gemessenen δ. Vergleich: beste freie Zuordnung (k842).

## Seed-Liste
Senken könnte der Test keinen gezählten Eintrag. Er betrifft die gesetzte Zutat aus H571 (Schritt der Kernachse in der Lage (N)) im Umfeld
von Z2. Erwartete Bilanz: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
