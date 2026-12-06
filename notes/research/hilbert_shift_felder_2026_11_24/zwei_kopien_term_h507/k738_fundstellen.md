# k738 Fundstellen (H507, K3): Steht ein Kandidat als TERM einer Feldgleichung oder Wirkung im Bestand?

Pfade relativ zu `notes/research/`. Suche: grep über `hilbert_shift_felder_2026_11_24/{nullteiler_haftung_h287, leck_scherung_h289, op2_dirac_nativ_h270, kreis_energie_h238, xor_kopien_h241, sedenion_bereiche_h237, c1_feldgleichung_h506}`,
`w1_holst_frame_maps_2026_11_22`, `v4_10_0_w1`, `v5_r19_b2_leck`, `v5_r20_leck_chiral`, `sources/research/parts/v5-research-layers.tex`, `v4100-post-release-layers.tex`. Keine Urteile.

## (A) L_x L_y als Struktur, nicht als Term
- `hilbert_shift_felder_2026_11_24/nullteiler_haftung_h287/Ergebnis_H287_Nullteiler_Haftung.md:16`: „Der Durchgang durch zwei Wände x und y mit x·y = 0 ist in 𝕊 immer nilpotent, also eine Scherung.“ (nur für Nullteiler x·y = 0, 336 Paare von Basis-Nullteilern, :18)
- dieselbe Datei `:55`: „Dass ein Durchgang durch zwei Wände (ein Produkt L_x L_y) Erzeuger der Feldregel sein darf, steht nicht im Bestand. Die Feldregel hat ein / Element als Erzeuger.“ (Zeile :56 setzt fort)
- `…/leck_scherung_h289/Vorab_H289_Leck_Scherung.md:59-64`: Liste „L_x L_y L_x, L_x L_y + L_y L_x …“ als Operatoren auf Scherungseigenschaft (N² = 0); `Ergebnis_H289_Leck_Scherung.md:108`: „Leck-Energie H238: eine andere Größe.“
- Kein Treffer, in dem L(U_a)L(U_b) mit zwei Generationsfeldern U_a ≠ U_b (Nicht-Nullteiler) vorkommt, in den durchsuchten Dateien (grep „L(U_a)“, „L_{U“, „U_a U_b“, „zwei Generationsfeld“, „Kreuzterm“ in v5_r19, v5_r20, v5-research-layers.tex, v4100-post-release-layers.tex: null Treffer). H506 selbst (`c1_feldgleichung_h506/k737_fundstellen.md:26`): „Der Bestand führt „Kopplung = Kommutator/Produkt der Generationsfelder“ als gesetzte Lesart mit ausdrücklich fehlender Herleitung aus der Feldgleichung (1, 2, 4–8); Kompressionen kommen für Kern und Master-Seeds vor (9–12), nicht für ⟨U_a, Op U_b⟩“.

## (B) Assoziator-Operator
- `…/nullteiler_haftung_h287/Ergebnis_H287_Nullteiler_Haftung.md:40-41`: „Weil (x·y)·z = 0 ist, ist M z = x·(y·z) der negative Assoziator. Die Scherung ist also genau das Leck aus k452 („bei vier Wänden geht Intensität verloren“), als Abbildung gelesen.“ (Abbildung, nur bei x·y = 0)
- `…/leck_scherung_h289/Vorab_H289_Leck_Scherung.md:82`: „F2: Assoziator-Energie auf dem Kreis der Richtungsräume: A(θ) = Σ_{a,b} ‖L_{u_a} L_{u_b} − L_{u_a u_b}‖² und Σ tr(T²) über U_θ.“ Ergebnis `Ergebnis_H289_Leck_Scherung.md:96`: „Die Assoziator-Energie auf dem Kreis der Richtungsräume ist konstant, A(θ) = 1344“. Dies ist eine Summe über die 7 Basisrichtungen EINES Feldes U_θ (u_a = Basis-Imaginärrichtungen von U_θ), nicht über zwei Generationsfelder verschiedener Kopien; als Prüfgröße (Kontrolle/Erkundung), nicht als Term der Feldgleichung.
- `…/kreis_energie_h238/Ergebnis_H238_Kreis_Energie.md:11`: „Leck-Energie eines quadratisch selbstwechselwirkenden Feldes in span{1, U_θ}: L(θ) = Σₐᵦ ‖P⊥_θ(uₐuᵦ)‖².“ und `:35`: „Gesetzt: Die Energie selbst (quadratische Selbstwechselwirkung, Leck als Projektion …)“; `:34`: „L(θ) = 42 sin²3θ“. Eine ENERGIE-Größe (gesetzt) mit Summe über Basisrichtungen eines Feldes, ein Produkt im Raum U_θ; kein Term mit zwei Feldern verschiedener Kopien.
- `…/xor_kopien_h241/Ergebnis_H241_XOR_Kopien.md:38`: „Die Formel erklärt die Leck-Energie. Ein Produkt im Raum U_θ landet in U_{−2θ}.“ (Produkte innerhalb einer Kopie; U_θ·U_θ' für θ ≠ θ' wird dort nicht als Term geführt.)
- H506/H505 (k736: U_aU_b liegt in der dritten Kopie bei n_a × n_b) steht nur im Vorab_H507, nicht als Feldgleichungsterm.

## (C) Kreuzterm zweier Kopien-Feldgleichungen
- `…/op2_dirac_nativ_h270/Vorab_H270_OP2_Dirac_nativ.md:16`: „k452/H237: Feldgleichung erster Ordnung D_θ = ∂₀ + Σᵢ L(u_θ(eᵢ))∂ᵢ + L(e₈)∂₈ auf 𝕊-wertigen Feldern, D̄D = Δ“; `Ergebnis_H270_OP2_Dirac_nativ.md:18`: „L₀ := Dirac-Hamiltonian der Kopien-Feldgleichung (k452/H237), Symbol H_θ(k) = Σ_{μ=1..8} k_μ iΓ_μ, Γᵢ = L(u_θ(eᵢ)), Γ₈ = L(e₈)“. Je EINE Kopie θ; ein Term {D_θa, D_θb} oder [D_θa, D_θb] steht dort nicht.
- `sources/research/parts/v4100-post-release-layers.tex:10934-10936`: „For each θ the field equation D_θ = … of k452 and H237 is the same equation …, so D_θ = S(θ) D_0 S(θ)^T“ (Kopien als unitär äquivalente Kopien derselben Gleichung, kein Kopplungsterm).
- Hinweis zur Rechnung: bei k = n_a, k′ = n_b ist H_θa(n_a) = iL(U_a) (da U_a = u(θ_a, n_a)), (C) reduziert sich auf {iL(U_a), iL(U_b)} bzw. [.,.] und fällt rechnerisch mit (A) zusammen (siehe k738_out.txt).

## (D) Wirkung W1/W2
- `v4_10_0_w1/Wirkung_W1_Dixon_U1.md:13`: S = ∫ e [ (1/2κ) R(e, ω) + ½(Ψ̄ iγ^μ D_μΨ − (D_μΨ)‾ iγ^μ Ψ) − ¼ F_μν F^μν ] (später auf −(1/2κ)R korrigiert, `Bestandsaufnahme_Wirkungsansaetze.md:71`): EIN Weyl-/Dirac-Feld Ψ; keine Generationen/Kopien-Indizes. Vier-Fermionen-Anteil T^(4f) ∝ j² (`Wirkung_W1_Dixon_U1.md:55`): quartisch in einem Strom j, nicht zwei Felder verschiedener Kopien.
- `v4_10_0_w1/Bestandsaufnahme_Wirkungsansaetze.md:37-38`: „(W1) Alle Felder unabhängig variiert: Ψ, Eichverbindung, Skalar bzw. H_C, Koframe …“, „(W2) Erklärte Stationarität …“ (Anforderungsliste, keine Terme); `:86`: „Dynamik-Programm W1/W2: … eingefroren“.
- `w1_holst_frame_maps_2026_11_22/README.md:3`, `Methoden_Notiz.md:5`: nur W1 + Holst-Term, Wirkung der Frame-Abbildungen auf γ; kein Term mit Generationsfeldern.
- `v5_r19_b2_leck/README.md:39-41`, `v5_r20_leck_chiral/README.md:10`: Energie-Leck M↔T (Dualitätsdrehung, J_B-Sprung), „keine Skala“; keine Kopien-Kopplung als Term.

## Zusammenfassung der Fundlage (ohne Urteil)
(A) nur als Struktur für Nullteiler-Paare (H287/H289), ausdrücklich „nicht im Bestand“ als Erzeuger der Feldregel (H287 :55). (B) als Abbildung bei x·y = 0 (H287 :40) und als gesetzte Energie-Größe über Basisrichtungen eines Feldes (H238 :11, H289 F2); nicht für zwei Generationsfelder. (C) kein Treffer. (D) W1 ist Ein-Feld-Wirkung ohne Generationsindex.
