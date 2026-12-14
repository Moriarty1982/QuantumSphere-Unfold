# k870 Belege Teil d: Legt der Bestand Energieform, Unabhängigkeit des negativen Zweigs oder „T = negativer Zweig“ für D_θ fest?

Feste Suchliste aus der Vorab-Notiz: H318, k452, H247, H270, H288, H345, H35, H401, H436, S1, r07. Nachträglich (über „positive Frequenz“,
„Ladungskonjugation“) dazu: S6 mit H404/H410/H465 und H444.

| # | Fundstelle | Wortlaut (gekürzt) | (i) Energieform | (ii) komplex ohne Bedingung | (iii) T = negativer Zweig |
|---|---|---|---|---|---|
| 1 | `hilbert_shift_felder_2026_11_24/tiefen_erzeuger_h318/Ergebnis_H318_Tiefen_Erzeuger.md` (Teil B) | Moden in 𝕊 ⊗ ℂ mit x₀ = it; „Spiegel-Lesart ist die Minkowski-Zeit“ | keine Energie | ℂ nur für Moden | nein |
| 2 | k452 (über H318 Vorwissen, H270 S2) | D̄D = Δ genau bei Clifford-Bedingung; D_θ hat 8 Clifford-Einheiten | keine | – | nein |
| 3 | `…/spin_lift_kreis_h247/Ergebnis_H247_Spin_Lift_Kreis.md:17–20` | D_θ = S(θ) D₀ S(θ)ᵀ, S(θ) = exp(θG); δ = θ/2 | keine | – | nein (bestimmt nur, dass J_B mitgedreht werden muss, s. Teil a) |
| 4 | `…/op2_dirac_nativ_h270/Ergebnis_H270_*.md:18` | „S2: L₀ := Dirac-Hamiltonian der Kopien-Feldgleichung … auf L²(ℝ⁸, ℂ ⊗ 𝕊)“ | E₁ als **Setzung** S2 eines Spektraltests (Selbstadjungiertheit), keine Energieaussage über das Feld | ℂ ⊗ 𝕊 als Definitionsbereich derselben Setzung | nein |
| 5 | `…/eingabe_halb_h288/Ergebnis_H288_Eingabe_Halb.md:55–56` | „glatt oder Casimir“ = „Dirac-artig oder Laplace-artig“; „eine Lesart; eine Herleitung … gibt es nicht“ | Wahl E₁ (Dirac) gegen E₂ (Laplace) ausdrücklich offen | – | nein |
| 6 | `…/zeit_feld_hc_h345/Ergebnis_H345_Zeit_Feld_HC.md:34–36, 81` | „Das reelle Feld ist die stehende Welle aus zwei gleich starken Drehsinnen“; Ψ = F + i H⁻¹Ḟ/c; gesetzt „positive Frequenz“ | – | **Gegenteil:** Feld reell, das Komplexe aus F gebaut (Bauart Variante 2) | nein |
| 7 | H35 (`v4_10_0_r48_r55/llm/Vorab_Notiz_H35_e7_als_Frame_Achse.md:28`), H170:52 | „Ladungskonjugation ist der Zeitumkehr-Anteil T, nicht die Tachyon-Abbildung“ | – | – | **Gegenteil:** trennt Ladungskonjugation vom Dual-Frame |
| 8 | `…/l_statt_r_h401/Ergebnis_H401.md:24–25, 66–70` | negative Frequenzen nur als Ablesung der W-Moden gegen die Uhr von G | – | – | nein |
| 9 | `…/leck_m_t_h436/Ergebnis_H436.md:39–40` | J_B-gerade Energie gibt E_M = E_T; J_B-ungerade Energie „bricht S1“ | E₁ ist J_B-ungerade (Teil c), nach H436 bräche sie S1 | – | nein |
| 10 | Seed-Liste S1 | Frame-Gleichberechtigung (Tausch J) | – | – | nein |
| 11 | r07 (thm:artqft), über H318 Vorwissen | Wick-Drehung t ↦ iτ_E am Biquaternion | keine | – | nein |
| 12 | Seed-Liste S6 mit `…/s6_s7_eine_wahl_h404`, `…/vorzeichenbit_s6_h410`, `…/positive_energie_h465/Ergebnis_*.md:14` (nachträglich) | „positive Frequenz bezüglich dieser Zeit (Spektralbedingung)“, Ein-Teilchen-Raum E₊ = {I v = i v}, I = sign(c)·R(e₈) | positive Frequenz bezüglich des **G-Flusses**, nicht bezüglich H(k) von D_θ | – | nein |
| 13 | `…/teilchen_antiteilchen_h444/Ergebnis_H444.md:15–22` (nachträglich) | Lesart A Dirac-See, Lesart C Ladungskonjugation, beide geführt | Zweig negativer Frequenz als Antiteilchen positiver Energie (Lesart C) oder See (A) | – | nein |

Ergebnis: Keine Stelle legt (i) und (ii) zusammen fest. (i) steht nur als Setzung S2 in H270 und als ausdrücklich offene Wahl in H288;
(ii) steht nur als Definitionsbereich derselben Setzung, H345 führt das Feld dagegen reell. (iii) steht nirgends; H35/H170 trennen die
Ladungskonjugation ausdrücklich vom Dual-Frame. **Kriterium d nicht erfüllt.**
