# H603 · Hat die Stelle einen eigenen Winkel? Vorab-Notiz

15.12.2026, vor der Rechnung festgeschrieben. Folgetest aus H602 (OP1, Karte nach H602 „Eigener Winkel der Stelle“, Marc). Nummern: H603,
k876, Runde voraussichtlich v5-r111 (gegen main und offene PRs geprüft: nur als „nächste freie“ erwähnt, kein offener PR).
Modell: Hypothese, Vorab, Urteil Claude Opus 5.5; Rechnung Python (k876) und Wolfram (k876b).

## Frage
H602: Der Deckel der Stelle mit dem festen Frame-Tausch J_B (Strafe λ‖F − J_B F̄‖², H600) steht nur bei θ ∈ πℤ; die Wahl „Stelle bei
θ = 0“ ist gleichwertig mit „fester J_B“. **Frage:** Legt eine Bestandsgröße den Winkel θ der Stelle auf πℤ fest, oder macht sie ihn
bedeutungslos?

## Vorwissen geprüft
- H597 (`t_eigenes_feld_h597/`): {J_B, L(u_θ)} = 2 sin θ·J_B L(e_{i+8}); J_B antikommutiert mit allen acht Einheiten nur bei θ ∈ πℤ.
- H599 (`zeit_der_stelle_h599/`): e^{sG} L_j(θ) e^{−sG} = L_j(θ + s), der Fluss von G ist Drift von θ, verstimmt nur bei k₈ ≠ 0; bei
  k = e₈ Deckel mit g* = μ/2 (Jordan).
- H600, H601, H602 (`paarkopplung_bestand_h600/`, `mittelfeld_kompensator_h601/`, `strafe_mitgedreht_h602/`): Strafe auf das Feld gesetzt;
  feste Strafe stabil ohne Jordan für kleine |θ|, Deckel nur bei 0, π; mitgedreht Deckel bei jedem θ (Konjugation).
- H582 (`woerterbuch_zustaende_h582/`): Zeitumkehr C = σ_z auf dem Kern, M ↔ T exakt auf dem Frame-Meridian; J_B lässt alle Frames fest.
- H345 (`zeit_feld_hc_h345/`): HC-Ausgang = Schritt in die Tiefe x₈, ∂₈f = L(e₈)∂₀f für in x₁…x₇ homogene Lösungen.
- H390/H391: Restgruppe der J_B-Quartik unter e^{tG} ist πℤ; H237/H290: Kopien = reelle Formen bei kπ/3.
- H559/H560: Stelle = M–T-Paar, Ad_d(π) ≙ Tausch M ↔ T.

## Kandidaten (vorab festgelegt)
- **K1 Zeitumkehr C:** C16 = diag(1⁸, −1⁸) ist Automorphismus der Sedenionen; Handerwartung C16 D_θ(k) C16 = D_{−θ}(k̃), k̃₈ = −k₈. Verlangt
  man, dass das M–T-Paar der Stelle unter C geschlossen ist (C tauscht M ↔ T, H582), folgt θ ≡ −θ, also θ ∈ πℤ (nicht blind).
- **K2 Tiefe:** Läuft die Stelle längs der Tiefe x₈ (k ∥ e₈, H345), ist D_θ(e₈) = L(e₈) unabhängig von θ; Handerwartung {J_B, L8} = 0, die
  feste Strafe trägt dort den Deckel für jedes θ (Winkel bedeutungslos, nicht blind). Blind: Struktur (Jordan-Zahl) und was bei kleiner
  Querkomponente passiert.
- **K3 Kompensator längs der G-Drift:** Energie E(θ) = λ‖F_θ − J_B F̄_θ‖² des mit S(θ) = e^{θG} transportierten Kern-Zustands der θ = 0-Strafe;
  Menge der Minima (erwartet πℤ nach H391; braucht die gesetzte Strafe auf das Feld).
- **K4 Kopien:** reelle Formen bei kπ/3; welche Kopien tragen den Deckel mit festem J_B (erwartet nur k ≡ 0 mod 3).

## Kriterien
- **a (formal):** a1 C16 D_θ(k) C16 = D_{−θ}(k̃) exakt für zufällige θ, k; Menge {θ : Spektrum/Einheiten-Familie unter C geschlossen} = πℤ
  (Raster 0…2π); a2 bei k = e₈ und fester Strafe J_B (λ ∈ {½, 1}) für 12 θ stabil (max Re ≤ 1e-6) mit Jordan-Blöcken (dim ker(A − i)² >
  dim ker(A − i)), Wolfram exakt bei einem θ ∉ πℤ; a3 Minima von E(θ) auf dem Raster; a4 Deckel mit festem J_B bei den sechs Kopien kπ/3.
- **a5 (Robustheit K2):** k = cos ε·e₈ + sin ε·n (n zufällige Querrichtung), θ = π/6 und π/3 − 2φ: kleinstes ε mit max Re > 1e-6 (Bericht).
- **b (Bestand, blind), Suche** `git grep` über `notes/research`, `sources/research/parts`, `wiki` vor H603:
  b1 eine Fundstelle legt die Ausbreitung der Stelle (M–T-Paar, Deckel, u² = 0, H74/H559) längs der Tiefe x₈ bzw. k ∥ e₈ fest;
  b2 eine Fundstelle verlangt, dass die Stelle bzw. das M–T-Paar unter der Zeitumkehr C geschlossen ist (nicht nur „C tauscht M und T“);
  b3 eine Fundstelle setzt die Stelle in eine bestimmte Kopie.
- **Urteilsregel:** trägt = a erfüllt für den Kandidaten und eine b-Fundstelle (b1, b2 oder b3) trägt ihn ohne neue Lesart; trägt teilweise =
  a erfüllt und der Kandidat steht im Bestand nur mit einer zusätzlichen Lesart (z. B. „C tauscht M und T“ ⇒ „Paar C-geschlossen“); nur
  umbenannt = der Kandidat ist erfüllt, aber nur als neu benannte Forderung „θ ∈ πℤ“ (kein Bestandsbeleg); widerlegt = kein Kandidat legt
  θ fest oder macht ihn bedeutungslos.
- **Seed-Liste:** könnte die Setzung „Winkel der Stelle“ (an u² = 0 / „Kompensator als Strafe auf das Feld“ hängend) zurückführen;
  Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frame-Werkzeug-Matrix
Rechen-Frame: Feldzeit Z2 (D_θ mit äußerem ℂ), Paar F_k, F_{−k} realifiziert wie k873/k875. Invariant: Spektrum unter reell-orthogonaler
Konjugation (S(θ), C16). Übersetzt: Winkel θ der Einheiten-Familie; C auf dem Kern-Dublett (H582) nur als Lesart „M ↔ T“. Keine Übertragung
zwischen Frames.
