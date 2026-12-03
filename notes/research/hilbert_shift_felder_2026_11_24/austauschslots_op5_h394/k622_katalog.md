# k622 Katalog (H394 Teil A, blind): Fundstellen zu 𝒯, 𝒯₁₂, 𝒯_{i⊥}, g_Y, χ, Ψ_⊥, Yokamono, triadic coupling, 𝓜₁₆

Pfade relativ zu `sources/research/parts/` (v470 = `v470/`). „Matrix/Dim.“ = ob Matrix oder Dimension angegeben ist.

| Fundstelle | Inhalt | Matrix/Dim. |
|---|---|---|
| v470/10_sphaera_and_physics.tex:2085–2096 | Ω = m₀1 + α P̂_{C₇}𝓜₁₆P̂_{C₇} + β g_Y 𝒯 + γ𝓗_C; „g_Y Yokamono coupling, 𝒯 triadic coupling operator“ | nein (nur Symbole, ein 𝒯) |
| v470/10_sphaera_and_physics.tex:2104–2106 | „𝓜₁₆ contributes internal septonic resonance structure, Yokamono sector the triadic coupling term g_Y𝒯“ | nein |
| v470/10_sphaera_and_physics.tex:2159–2195 (`prop:triadic-two-probe`) | Ω_△ mit g_Y𝒯₁₂, g_Y𝒯₂₁, χ𝒯_{i⊥}, χ𝒯_{⊥i}; Ψ_⊥ „third orthogonal triadic component“ | nein; Blockmuster 3×3 mit Operator-Einträgen, keine Dimension von Ψ_⊥ |
| v470/10_sphaera_and_physics.tex:2235 | „compensator matrix, Yokamono coupling, Heisenberg compensator as one variational system“ | nein |
| v470/10_sphaera_and_physics.tex:2500 | Ψ_△ = (Ψ₁,Ψ₂,Ψ_⊥)ᵀ „closed triadic probe field“ | nein |
| v470/16_master_model.tex:297–301, 674–686 | 𝓜₁₆ nur in Prosa definiert (Transport desselben Objekts); minimale Feldgleichung mit β𝒯 (ohne g_Y), „triolic source at effective coupling“ | nein |
| v470/08_nomenclature.tex:62 | „𝓜₁₆ 16×16 compensator matrix“ | nur Format 16×16, keine Einträge |
| v470/12_structural_core.tex:540–660 (bes. ~575–600, 614) | HC = Spektralprojektor von 𝓜; Lemma: 𝓜|_{im C} = λ₀·id (diagonale Selbsttraversal) | skalar auf im C; keine Einträge zwischen Sondenrichtungen |
| v470/12_structural_core.tex:973, 1010, 1042, 1612, 1676, 1689 | Ψ_⊥ „intrinsic coupling channel“, ohne ihn entkoppeln die Sonden | nein |
| v470/13_hc_hypotheses.tex:68, 151 | Ψ_⊥ als Argument des Kompensator-Auslesers | nein |
| native-operator-link.tex:181–185 | „(Ψ₁,Ψ₂,Ψ_⊥) label probe channels, not generation coordinates. An operator-valued channel can have dimension greater than one; the proposition does not prove that the native complementary space is one-dimensional. Explicit embedding and channel rank needed.“ | Dimension ausdrücklich offen (S2) |
| native-operator-link.tex:~200–250 | Schur-Elimination eines Komplementärblocks, A, V, H_⊥ „supplied“ | Hilfsmodell, „source does not establish block entries“ |
| coupling-scale-candidate.tex:42–43, 185, 408 | g_Y, χ, gepaarte Operatoren „specify products, not a factorization“; keine nativen Zahlenwerte für g_Y, χ, μ, Δ | nein |
| generation-coupling.tex:169–207 | L = aI + zU + z̄U* (Generationszyklus), Eigenwerte a+2r cos(θ+2πk/3) | ja, aber auf Generationen, nicht als 𝒯 |
| generation-coupling.tex:300–302 | Triadische Kanäle „a place to seek such matrix elements, not a specification“ | nein |
| v5-research-layers.tex:2885 | „no native embedding of the three-mode selector into P_{C₇}“; nächster Schritt: Austauschslots | nein |
| v5-research-layers.tex:3062–3098 | Setzungen T_⊥ ∝ σ_x, Arbeitspunkt (3g,−g) bei z=3g; H382/H383 | gesetzt |
| v480-post-release-layers.tex:506–507, 1937–1952 | 𝒯₁′… sind Triole (Fano), 𝒯 = {(a,b,c): (ab)c=1} – anderes 𝒯 (Triolen-Mannigfaltigkeit), kein Kopplungsoperator | anderer Gegenstand |
| analysis/OP5_Common_Operator_Representation.md:47, 100–125 | Ω-Struktur; Beispiel T_P = iA, A=[[0,−ω,−μ],[ω,0,−ν],[μ,ν,0]], T = T_P ⊕ 0₁₃; M=λ₊C+λ₋(I−C); „Rang(P)=3 nur minimale Einbettung; nativer Rang offen“ | Vergleichsbeispiel, ausdrücklich nicht nativ |
| analysis/OP5_QAM_Residual_Lift.tex:4999–5075, 6325–6390 | Ω_△-Blöcke, gerade Reduktion √2χ𝒯_{1⊥}; Familie H=[[ω₁,g,c₁],[ḡ,ω₂,c₂],[c̄₁,c̄₂,ω_⊥]], c₁,₂=k e^{±iδ/2}; Austauschdefekt 16k²sin²(δ/2) | deklariert, „does not evaluate coefficients“ |
| analysis/HC_Triadic_Intertwiner_Classification.md:3–70 | K_i = χ𝒯_{i⊥}, K₁₂ = g_Y𝒯₁₂ als Intertwiner; Beispiele K₁=4I, K₂=0.7I, Kanaldim. d=2 (Hilfsmodell) | Hilfsmodell, nicht nativ |
| analysis/HC_Triadic_Gauge_Factorization.md:3–16 | Slots genannt, „does not evaluate these operators“ | nein |
| analysis/OP5_Native_Action_Closure_Penalty_Audit.md:7–10 | Slots vorhanden; Einbettung der drei Komponenten in P_C7 offen; Slots nicht setzen | nein |
| analysis/Coupling_Scale_Determination.md:17, 176; Coupling_Physical_Origin_Diagnosis.md:27 | g_Y, χ ohne Matrix; c_T = βg_Y | nein |
| analysis/OP5_Independent_Contributions_Independent.md:16 | Ψ₁,Ψ₂,Ψ_⊥ „operator-valued channels“, keine Realisierung | nein |
| notes/research/op3_slot_u3_gauging_2026_11_13.md | Platzindex-U(3), Gram S=X†X; kein 𝒯 der Sonden | nicht einschlägig |
| notes/research/hilbert_shift_felder_2026_11_24/w_*/ (H382, H383) | Triadenblock, χ/g=√2 gesetzt, v=(1,1,√2) | gesetzt |

Kernbefund: 𝒯, 𝒯₁₂, 𝒯_{i⊥}, 𝓜₁₆ haben im Bestand keine Matrix; Dimension von Ψ_⊥ ausdrücklich offen (native-operator-link.tex:182–185); „Yokamono“ nur Name von g_Y. Konkrete Formen liefern nur Vergleichsmodelle (OP5_Common_Operator_Representation, OP5_QAM_Residual_Lift, HC_Triadic_*), nicht nativ.
