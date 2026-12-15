# H601 · Gibt das Mittelfeld der Kompensator-Quartik (H387) um ein Kondensat die Strafform mit |g| = μ? Vorab-Notiz

15.12.2026, vor der Rechnung festgeschrieben. Folgetest aus H600 (OP1, Karte „Mittelfeld der H387-Quartik“, Marc). Nummern: H601, k874,
Runde voraussichtlich v5-r109 (gegen main und offene PRs geprüft: nur als „nächste freie“ erwähnt, kein offener PR).
Modell: Hypothese, Vorab, Urteil Claude Opus 5.5; Rechnung Python (k874) und Wolfram (k874b).

## Frage
H600: Die Strafe λ‖F − J_B F̄‖² auf das Feld in der Feldzeit Z2 ist Verstimmung μ = 2λ plus antilineare Paarkopplung mit |g| = μ; die
Stelle liegt dann für jedes λ auf dem Deckel. Gesetzt blieb „Kompensator als Strafe auf das Feld“: der Bestand straft nur das Hilfsfeld 𝓗_C.
H387: Integriert man 𝓗_C (Strafe λ_H Tr(𝓗 − Λ)², Kopplung γ⟨F, 𝓗F⟩) aus, entsteht V_ind = −g Σ_X ⟨F, XF⟩², g = γ²/4λ_H, Kanal {1, J_B}.
**Frage:** Hat die quadratische Schwankung dieser Quartik um ein Kondensat F₀ (Idee I4) von selbst die Projektorform aus H600, mit |g| = μ
aus der Stationarität statt gesetzt?

## Aufbau
Feld F ∈ ℂ¹⁶ in Z2 (äußeres i), V = μ²|F|² + α₀|F|⁴ + V_ind (Form H387 B3), μ² < 0. Schwankung δF = F_k e^{ikx} + F_{−k} e^{−ikx} um
homogenes statisches F₀, Dynamik wie k873 (A = Om·S, S = S0(θ, k) + Hesse-Form).
Zwei Hebungen des reellen Kanals auf das komplexe Feld:
- **L1 (ℂ-linear):** 𝓗_C hermitesche Matrix, ⟨F, XF⟩ = F†XF, X ∈ {1, J_B} ℂ-linear. U(1)-invariant.
- **L2 (reell-linear):** J_B antilinear wie im Bestand (r02.3, 𝒥F = J_B F̄), 𝓗_C reell-symmetrisch auf dem realifizierten Raum,
  ⟨F, XF⟩_ℝ = Re(F†XF): Kanal gibt |F|² und Q = Re(Fᵀ J_B F).

## Handerwartung (vor der Rechnung)
- L1: Antilinearer Teil der Hesse-Form nur aus (δ⟨F, XF⟩)², Rang ≤ 2 (komplex), nie volle Paarkopplung Vanti(J_B, g). Keine Projektorform.
- L2: V = μ²|F|² + (α₀ − g)|F|⁴ − gQ². Stationär mit J_B F̄₀ = ±F₀, r² = −μ²/(2(α₀ − 2g)) (braucht α₀ > 2g). Hesse-Form
  = m(|δF|² ∓ Re δFᵀJ_BδF) + (α₀ − 2g)(2 Re F₀†δF)² mit m = μ² + 2(α₀ − g)r² = 2gr² = Paarstärke: **|g| = μ aus der Stationarität**,
  plus eine Rang-1-Radialmode. Die Statik von Teil b ist damit **nicht blind**; blind sind Minimumslage (numerische Suche),
  Dynamik, Stabilität und Jordan-Struktur mit Radialmode.

## Kriterien
- **a (L1, exakt, nicht blind):** an 20 zufälligen stationären Kondensaten von L1 hat der antilineare Teil der Hesse-Form reellen Rang ≤ 4
  und ist nie proportional zu Vanti(J_B, ·); kein Jordan-Block bei θ = 0 in 20 Richtungen ohne zusätzliche Abstimmung.
- **b (L2):** b1 die numerische Minimierung (50 Starts, α₀ > 2g, μ² < 0) endet in 50/50 bei J_B F̄₀ = ±F₀ (Abweichung ≤ 1e-6);
  b2 Hesse-Form − Projektorform hat Rang 1 (reell, Radialrichtung), Paarstärke = Verstimmung bis 1e-9;
  b3 Dynamik θ = 0, 20 Richtungen, 3 Parametersätze: stabil (Schwelle 1e-6, wegen H600 nicht 1e-7) und Jordan-Blöcke vorhanden
  (exakt per Rang dim ker(A ∓ i|k|)² in Wolfram).
- **c (Bestand, blind):** c1 der Bestand führt 𝓗_C als hermitesche (ℂ-lineare) Matrix (dann L1); c2 eine Fundstelle führt den Kompensator
  reell-linear mit antilinearem J_B auf dem Feld (dann L2); c3 der Bestand gibt α₀ > 2g oder ein Kondensat F₀ mit J_B F̄₀ = ±F₀.
- **Urteilsregel:** trägt = b erfüllt und c2 (Bestand gibt L2) und c3; trägt teilweise = b erfüllt, aber L2 nicht aus dem Bestand (c2 nicht)
  oder c3 nicht; nur umbenannt = b nur mit zusätzlicher Abstimmung (|g| = μ nicht aus der Stationarität); widerlegt = b nicht erfüllt.
- **Seed-Liste:** könnte die neue Setzung „Kompensator als Strafe auf das Feld“ (H600) auf „Kompensator reell-linear + Kondensat“ zurückführen;
  ein Eintrag fällt nur bei „trägt“. Frame: Rechnung in Z2 (Feldzeit, H599), keine Übersetzung in andere Frames.

## Vorwissen geprüft
H387 (Quartik, Kanal J_B, λ_H > 0, α₀ > g gesetzt), H388–H392 (Kanal-Weggabel, Restgruppe), H570 (Kompensator als Klein-Mittel),
H599 (Z2, antilineare Kopplung braucht Verstimmung), H600 (Strafform, Deckel als Identität), `hc-dynamics-and-geometry.tex` Z. 240–258
(λ_H Tr(H − Λ)², hermitesches H, Ward-Identität), r02.3 (J_B z = i z̄ antilinear), Zurückgestellte Idee I4 (Kondensat).

## Bilanz H592–H600 (was jeweils verschoben oder umbenannt wurde)
| Test | Urteil | Gesetzt danach |
|---|---|---|
| H592 HC-Potential | widerlegt | Rang 1 da, u² = 0 nicht: T-Vorzeichen bleibt H77 Lesart B |
| H593 Richtung der Kräuselung | nur umbenannt | Hälfte = C-Parität = Art M/U |
| H594 mitdrehender Rahmen | widerlegt | T-Vorzeichen bleibt Lesart B |
| H595 Phasenformel Grad 8 | trägt (Nachrechnung) | Z2 unverändert |
| H596 Grund des T-Vorzeichens | nur umbenannt | T als eigener Freiheitsgrad |
| H597 T als negativer Zweig | nur umbenannt | Energieform/komplexes Feld |
| H598 T unter S6 | widerlegt | Spannung Lesart B gegen S6 |
| H599 Zeit der Stelle | trägt teilweise | Feldzeit Z2 + antilineare Paarform + Verstimmung |
| H600 Paarkopplung im Bestand | trägt teilweise | Kompensator als Strafe auf das Feld |
Die Setzung wanderte: u² = 0 → T-Vorzeichen (Lesart B) → Wahl der Zeit Z2 → Paarform mit |g| = μ → Strafe auf das Feld. Keine ist gefallen;
seit H599 ist die Lesart B durch eine benannte Wahl (Z2) ersetzt, seit H600 ist |g| = μ keine Abstimmung mehr, sondern Folge der Strafform.
