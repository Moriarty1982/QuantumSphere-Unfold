# Vorab H608 (k881): Gibt der Bestand einen Grund für λ = ¼ (t = ½, Rapidität ½ ln 3)?

Datum: 15.12.2026 · Folgetest aus H607 (OP1) · Marc wählte auf der Karte „Bestandsgrund für λ = ¼“ (15.12.2026, 18:12 Berlin).

## Hypothese
Der Vollstabilitätspunkt λ = ¼ der Strafe P_λ = λ‖F − J_B F̄‖² (H600, H605, H607) ist im Bestand ausgezeichnet: (i) als Einheitsgewicht des Kompensator-Projektors ½(1 + J_B) (H297/r83, H311), (ii) als Gleichgewicht von J_B-Strafe und Zeitumkehr-Strafe C (H604), oder (iii) über die Bestands-Energie H_S = I·G mit Gewichten ½ und 3/2 (H288, H598).

## Seed-Eintrag, den der Test senken könnte
Setzungen „Stärke λ“ und „Kompensator als Strafe auf das Feld“ (H600), dahinter OP1 (β_sym bzw. ½ ln 3). Erwartung: keiner fällt.

## Vorwissen geprüft
H288 (Gewicht ½ von G, ½ + J mit Rapidität ½ ln 3), H297/r83 (Port ½(1 + T), Kompensator ½(1 + J_B)), H311 (HC-Projektor ½(1 + j), Zwei in K = 2), H387 (λ_H Tr(H − Λ)² nur auf 𝓗_C), H598 (H_S = I·G, Eigenwerte ½ und 3/2, J_B-gerade), H599 d (Rate gesetzt), H600 (Zerlegung μ = 2λ, |g| = 2λ, c2: kein λ im Bestand), H604 (C16 = −J_B(π/2), C-Deckel bei θ ∈ π/2 + πℤ), H605 (sin θ* = 1/(4λ), Achsen e₁…e₇, charakteristisches Polynom [(x² + 1)² − 16λ² sin² θ]¹⁶), H606 (λ = ½ ⇔ T-Zweig ruht; |G|-gewichtete Strafe gibt sin θ* = 1/(2√3)), H607 (t = 2λ, t = ½ hat Rapidität ½ ln 3). Lehre aus H607: Jordan-Kriterien nehmen θ = 0 (Deckel für jedes λ, H600) und die Achse k ∥ e₈ (H603) aus.

## Kriterien (vor der Rechnung)
**a (nicht blind, Handrechnung):**
- a1: Mit K F = J_B F̄ (reell-lineare Involution, K² = 1) und P = ½(1 + K) gilt λ‖F − KF‖² = 4λ‖(1 − P)F‖². Einheitsgewicht des Projektor-Abstands ‖(1 − P)F‖² heißt λ = ¼. P hat auf ℝ³² Rang 16.
- a2: Bei λ = ¼ liegt der Rand genau bei θ* = π/2: auf den Achsen e₁…e₇ ist x²(x² + 2) Faktor, Frequenz 0 mit Jordan-Block (algebraische Vielfachheit > geometrische).
- a3: Bei λ = ¼ liegt der J_B-Rand auf dem C-Deckel (θ = π/2, H604) und der C-Rand auf dem J_B-Deckel (θ = 0); das folgt aus C16 = −J_B(π/2) und ist keine eigene Bedingung.
- Einheitenfrage: λ steht in Einheiten von |k|. „Gewicht 1“ heißt „Gewicht 1·|k|“, also wieder eine Rate in Einheiten der Frequenz (wie H606).

**b (blind, 64-dim, Feldzeit Z2, |k| = 1, 28 Richtungen wie H605, Achse e₈ und θ = 0 ausgenommen):**
- b1: Gemeinsame Strafe λ(‖F − J_B F̄‖² + ‖F − C16 F̄‖²) für λ ∈ {⅛, ¼, ⅜, ½, 1} und θ-Raster: Rand θ*(λ) (Minimum über Richtungen) und Jordan-Blöcke bei Bestandswinkeln θ ∈ {π/6, π/4, π/3, π/2, π/6 − 2φ, π/3 − 2φ}. Erfüllt, wenn genau λ = ¼ einen Jordan-Block bei einem Bestandswinkel hat oder der Rand genau bei λ = ¼ einen Bestandswinkel trifft (auf 10⁻⁶), bei keinem der anderen λ.
- b2: Projektor-Strafe mit Einheitsgewicht in der Bestands-Energie: pen_w(J_B, ¼, W) mit W = H_S = I·G (bzw. W = |G| zur Kontrolle). Erfüllt, wenn der Rand (Minimum über Richtungen) genau π/2 ist (Vollstabilität gerade erreicht, Abstand ≤ 10⁻⁶) oder ein Bestandswinkel ist.

**c:** Eine Bestandsstelle setzt den Kompensator als Projektor-Abstand ‖(1 − P)F‖² mit Gewicht 1 in Einheiten der Frequenz des Felds (git grep nach Projektor-Strafe, ‖(1 − P)‖, λ_H, Kompensator-Gewicht).

**Urteil:** trägt = c erfüllt (dann folgt λ = ¼ aus a1); trägt teilweise = b1 oder b2 erfüllt; nur umbenannt = nur a; widerlegt = a1 oder a2 falsch.

Erwartung: nur umbenannt. a1 macht λ = ¼ zu „Einheitsgewicht des Projektors“, das Gewicht 1 bleibt in Einheiten der Frequenz gesetzt; b1 zeichnet λ nicht aus (Verstimmung 4λ gegen Paarstärke 2√2 λ, kein Deckel), b2 gibt auf den Richtungen ⅛ und auf dem Kern ⅜, also keinen Rand bei π/2.

Werkzeuge: Python (numpy/scipy, k881_test_h608.py, Gerüst aus k880), Wolfram-Gegenprobe (k881b_gegenprobe.wl) für a1, a2 und die exakten Polynome von b1.
