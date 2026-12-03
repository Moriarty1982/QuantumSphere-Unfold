# H385 · Gibt es einen gemeinsamen Grund für Z2 (Kern bei 45°) und den W-Vektor? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc wählte nach H384 die Karte „Gemeinsamer Grund für Z2 und W“.
Rückwärtssuche (AGENTS.md „Suchrichtung prüfen“). Hypothese, Kriterium und Urteil: starkes Modell. Rechnung und Gegenprobe: kleines Modell.

## Ziel und notwendige Bedingungen
H380 und H384 zeigen dieselbe Form an zwei Stellen. Ein reeller Zustand ist fair unter einer Ablese-Spiegelung R, weil er auf der Achse einer
zweiten Spiegelung T liegt, die mit R antikommutiert (Achse 45° gegen R):
- Kern-Ebene (1, e₈): R = C (Zeitumkehr der Ablesung), T = L8·C (Achse 45°) bzw. X_T (135°), Z2 ⇔ K = ⅔.
- Gerade Triaden-Ebene (s, e₃), s = (e₁ + e₂)/√2: R = S = diag(1, −1) (Axialspin), T = J_v (Achse 45°), W-Vektor v = (s + e₃)/√2.

Gesucht ist ein Operator T*, der schon im Bestand steht und beide Bedingungen zugleich liefert. Notwendig:
(N1) T* wirkt auf beiden Ebenen (oder auf einem Raum, der beide enthält, etwa Kern ⊕ Triade oder Kern ⊗ Triade);
(N2) eingeschränkt ist T* auf jeder Ebene eine reelle Spiegelung (oder ihre Eigenachse ist reell);
(N3) {T*, R} = 0 auf jeder Ebene, also Achse 45° oder 135°;
(N4) T* ist hergeleitet oder schon ein anderer Eintrag der Seed-Liste (sonst ist es T1 unter neuem Namen).

## Teil A (nicht blind) · Vergleich der zwei Erzeuger
Auf dem Kern ist der Erzeuger G = −3i/2 (Diagonale ausgeglichen), der Austausch zwischen den Hälften von C ist L(e₈), eine **Drehung**
(σ_y-Art, Eigenvektoren 1 ∓ i·e₈, Faktor i aus H318). Auf der Triade ist der Austausch zwischen den Hälften von S die spin-umklappende Kopplung
χT_⊥, **reell symmetrisch** (σ_x-Art, Eigenachse 45°), aber die Diagonale ist nur bei ε = g ausgeglichen (H382, aus Spinbilanz).
Tabelle: je Ebene Diagonale ausgeglichen ja/nein, Austausch-Art, Eigenachsen. Erwartung: Die zwei Stellen haben je die Hälfte von „ausgeglichene
Diagonale + reeller Austausch“, aber verschiedene Hälften.

## Teil B (blind) · Katalog der Kandidaten T*
Für jeden Kandidaten: Wirkung auf Kern-Ebene und gerade Triaden-Ebene, reell?, {T*, R} = 0?, Achsen, Status im Bestand (hergeleitet / Seed-Eintrag).
1. Zeitumkehr mit Spin-Flip Θ = (1 ⊗ iσ_y)·K auf (A, B, C) ⊗ (↑, ↓); Wirkung auf den Triaden-Unterraum (A↑, B↑, C↓) und sein Komplement;
   auf dem Kern die Konjugation C bzw. K.
2. Frame-Tausch J (S1), so wie er im Bestand auf 𝕊 wirkt (J = L(e₈)⁻¹R(e₈) bzw. J_B aus r02.3), und seine Wirkung auf dem Kern.
3. Familie T(a, b) = exp(a L8 + b R8)·C (H380) und X_T = S(π/3)·C (H322).
4. Austausch-Erzeuger als hermitesche Form: i·L(e₈), G, und auf der Triade T_⊥ (aus `prop:triadic-two-probe`).
5. HC-Viertelphase W = P₊ − iP₋ und W² (zu den Hälften von C bzw. S).
6. ℂ-lineares Wörterbuch (S8): Ist unter i := L(e₈) (bzw. −2G, H295) die 45°-Spiegelung des Kerns linear oder antilinear (z ↦ i·z̄)?
7. Gemeinsame Ablese-Spiegelung auf Kern ⊗ gerade Triaden-Ebene: R⊗R, T⊗T, Tausch der Faktoren; welche reellen Zustände sind fair unter
   C ⊗ 1 und 1 ⊗ S zugleich und invariant unter einem Bestandsoperator, der beide Faktoren koppelt (z. B. dem W-Vermittler mit Kern als Sonde)?

## Teil C (blind) · Kopplungsbedingung
Kern und Triade über einen Vermittler koppeln (Kern-Hälften ↔ (s, e₃) mit C ↔ S, Stärke η). Bleibt ein gemeinsamer stationärer Zustand nur bei
45° auf beiden Seiten stationär, oder wird 45° auf der einen Seite auf die andere übertragen (eine Wahl statt zwei)? Ergebnis als Zahl der freien
Winkel vor und nach der Kopplung.

## Kriterium
- **trägt:** Ein Kandidat erfüllt N1–N4. Z2 und W folgen aus einem schon vorhandenen Eintrag; Z2 fällt aus der Seed-Liste (Zahl sinkt um eins).
- **trägt teilweise:** Ein Kandidat erfüllt N1–N3, ist aber selbst gesetzt (= T1), oder Teil C zeigt, dass Kopplung die zwei Wahlen zu einer
  macht. W braucht dann keinen eigenen Eintrag, Z2 bleibt. Zahl gleich.
- **widerlegt:** Kein Kandidat erfüllt N1–N3 und die Kopplung überträgt den Winkel nicht. Die 45° an beiden Stellen sind getrennte Wahlen.
Erwartung: trägt teilweise.

## Vorwissen geprüft
H380 (`kern_hc_halb_h380/Ergebnis_H380.md`, T(a, b), L8·C, „zu beiden Basen unverzerrt“), H384 (`w_vektor_quelle_h384/`), H382, H383,
H322 (`postulat_tausch_h322/Ergebnis_H322_Postulat_Tausch.md`, X_T, T1), H317/H318 (Tausch Drehung ↔ Schub, Faktor i), H295/H342 (S8),
H288 (g = ½ + J), H324 (erster Stoß ½ : ½), Seed-Liste Z2, S1, S8, S10, `prop:triadic-two-probe`
(`sources/research/parts/v470/10_sphaera_and_physics.tex:2160`).

## Seed-Liste
Kann Z2 senken (nur bei „trägt“). Sonst Zahl gleich.

## Werkzeuge
Python/SymPy `k613_test_h385.py` → `k613_out.txt`; Wolfram-Gegenprobe `k613b_gegenprobe.wl` → `k613b_out.txt`.
