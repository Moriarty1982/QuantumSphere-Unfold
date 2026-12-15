# Vorab-Notiz H604 (k877): Antilineare Zeitumkehr C als Strafe auf das Feld

Stand 15.12.2026, vor der Rechnung festgeschrieben. Anlass: Karte nach H603, Marc wählte „Antilineare Zeitumkehr als Strafe“
(„Ich rechne die Strafe mit C (statt J_B), da C laut H582 M und T tauscht.“). Strang OP1 (Stelle, Deckel u² = 0).
Modell: Opus 5.5 (Claude Code, Cloud), Denktiefe nicht dokumentiert.

## Hypothese H604
In der Feldzeit Z2 (D_θ mit äußerem ℂ, Paar F_k, F_{−k}, Aufbau wie k873/k875/k876) trägt die Strafe
P_λ^C = λ‖F − C F̄‖² mit der Zeitumkehr des Bestands C = C16 = diag(1×8, −1×8) (Automorphismus von 𝕊; H582: auf dem Kern
σ_z, tauscht M und T) den Deckel (stabil, Jordan-Blöcke, charakteristisches Polynom (1 + x²)³²) beim Bestandswinkel der
Stelle, also dort, wo die feste Strafe mit J_B scheitert (H600/H602/H603: J_B nur bei θ ∈ πℤ bzw. k ∥ e₈).

## Vorwissen geprüft
- H600 (paarkopplung_bestand_h600/): Strafe = Verstimmung 2λ + antilineare Paarkopplung M = J_B, |g| = μ; Deckel als Identität
  bei θ = 0; J_B im Bestand antilinear (r02.3).
- H597 (t_eigenes_feld_h597/): {J_B, L(u_θ)} = 2 sin θ·J_B L(e_{i+8}); J_B antikommutiert mit allen Einheiten nur bei θ ∈ πℤ.
- H602 (strafe_mitgedreht_h602/): mitgedrehte J_B(θ) trägt den Deckel bei jedem θ, aber nur als Konjugation; bricht Klein-Gruppe.
- H603 (winkel_der_stelle_h603/): C16 L(u_θ) C16 = L(u_{−θ}), C16 L8 C16 = −L8; Familie unter C geschlossen für (π/2)ℤ;
  C nur linear auf der Familie gerechnet, antilineare Zeitumkehr als Strafe ausdrücklich offen (Grenzen).
- H582 (woerterbuch_zustaende_h582/): C = σ_z auf dem Kern, (b_C, b_S, b_3) ↦ (−b_C, b_S, b_3), M ↔ T exakt.
- H579/H580/H581: Zeitumkehr auf der Wand (Ad(i)/Ad(k)), keine Strafe.
- Suchwörter für Teil d: „Zeitumkehr“, „time reversal“, „C16“, „Strafe“, „penalty“, „λ_H“, „Kompensator“ in notes/research
  und sources/research/parts/v5-research-layers.tex.

## Handrechnung (nicht blind)
C16 vertauscht mit L_i (i = 1…7) und antikommutiert mit L8 und mit L_{i+8}. Also antikommutiert C16 mit allen acht Einheiten
von D_θ genau bei cos θ = 0, also θ ∈ π/2 + πℤ, dem Gegenstück zu J_B bei θ ∈ πℤ. Erwartung: Deckel mit C genau bei
θ ∈ π/2 + πℤ, nicht bei den Bestandswinkeln π/6, π/3 (und gemessen π/6 − 2φ, π/3 − 2φ). Auf dem Kern span{1, e₈} wirkt C als
diag(1, −1): Fixstrahlen 0° und 90°, nicht 45° (Z2 ginge verloren). C16 antikommutiert mit J_B (C J_B C = −J_B).

## Teile und Kriterien
- a (Zerlegung, nicht blind): P_λ^C = 2λ·1 + antilineare Paarkopplung mit M = C16, |g| = 2λ (exakt, Norm < 1e-12).
- b (Deckelwinkel): Menge Θ_C der θ in [0, 2π) (Gitter 2400 Punkte, dazu die Bestandswinkel exakt), bei denen die feste
  Strafe mit C16 für 10 zufällige Richtungen k stabil ist (max Re < 1e-6) und Jordan (dim ker, dim ker²) = (16, 32) hat.
  b erfüllt, wenn Θ_C einen Bestandswinkel (π/6, π/3, π/6 − 2φ, π/3 − 2φ) enthält.
- c (Kern): Fixstrahlen von C auf dem Kern; c erfüllt, wenn 45° darunter ist (Z2 bleibt).
- d (Bestand): Fundstelle, die C (Zeitumkehr) als Strafe/Kompensator auf das Feld setzt; dazu Verträglichkeit mit der
  Klein-Gruppe {1, J_B, X, J_L} (Kommutatoren).
- e (Zusatz): Ist C16 auf dem Feld gleich ±J_B(θ) = S(θ) J_B S(θ)ᵀ für ein θ (oder ±J_B·Klein-Element)? Dann ist die
  C-Strafe eine gedrehte J_B-Strafe (H602).
- Wolfram-Gegenprobe: a, Deckel bei θ = π/2, kein Deckel bei π/6, Kernwirkung.

## Urteilsregel
- trägt: b, c und d erfüllt.
- trägt teilweise: b erfüllt, c oder d nicht.
- nur umbenannt: b nicht erfüllt, der Deckel steht nur bei θ ∈ π/2 + πℤ (Winkelwahl verschoben, nicht gesenkt) oder e zeigt,
  dass die C-Strafe eine gedrehte J_B-Strafe ist.
- widerlegt: b nicht erfüllt und kein Deckel mit C bei irgendeinem θ für allgemeine Richtungen.
Erwartung nach Handrechnung: nur umbenannt.

## Seed-Liste
Könnte senken: die Setzung „Kompensator als Strafe auf das Feld“ samt Winkel der Stelle (wenn C, ein Bestandsoperator,
den Deckel beim Bestandswinkel trüge). Stand vorher: 6 Zahlen, 1 Bit, 8 Setzungen.

## Frame
Rechen-Frame: Feldzeit Z2 (D_θ, äußeres ℂ), Zustandsraum 𝕊 ⊗ Paar. Invariant: Spektrum, Jordan-Struktur. Keine Übertragung
in andere Frames.
