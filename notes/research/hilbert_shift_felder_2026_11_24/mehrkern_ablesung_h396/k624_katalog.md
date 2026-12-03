# k624 · Katalog A (H396): Mehrkern-/Kopien-Bilinearformen im Bestand

03.12.2026, Katalog ohne Urteil. Suchorte: `sources/research/parts/` (v5-research-layers.tex = v5, v4100-post-release-layers.tex = v4100, v490-post-release-layers.tex = v490, v470/10_sphaera_and_physics.tex), `notes/research/`, `analysis/`. Zeilen mit `git grep`/`sed` bestimmt. Matrixwerte und Zerlegungen: `k624_out.txt` (Python), `k624b_out.txt` (Wolfram).
Lesart: „Matrix ja“ = die Form liegt im Bestand als Matrix bzw. Zahlentabelle vor; „Modell“ = nur in einer Erkundung.

| # | Fundstelle | Form | N | Matrix |
|---|---|---|---|---|
| 1 | v5-research-layers.tex:574 (H147 (xii)); v4100:8141 (r62.9); `notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H147_Rest_als_Graviton.md` („zwei Rest-Zustände koppeln gleich stark an alle vier Kopien, c∘c = (1,1,1,1)“) | neutraler Skalar, gleiche Kopplung an alle Kopien (Vektor (1,1,1,1); Stärke offen) | 4 | nein (nur Vektor c∘c; Form λJ₄ ist die Lesart B2) |
| 2 | v5:597 (H344(b), k571 `gedankenexperiment_proben_2026_11_26/zwei_arme_ablenkung_h344/k571_test_h344.py`) | Skalar mit Spurkopplung α: m_K=(1+α²)m̃ (diagonaler Beitrag bleibt) | – (Kernmasse) | nein (Zahlenformel) |
| 3 | v4100:8130–8134 (r62.8, H146); `generationszahl_h138/k329_massen_gram.py` (`gram()`), `k329_out.txt` | Gram-Matrix der Generationszustände über Kopien G=X X† | 3 (84 Auswahlen), 4 (9 H142-Quadrupel) | ja: 3 Kopien (0,1,2) Lepton ¼J₃+¾·1, Farbe −½J₃+3/2·1; 4 Kopien Lepton {{1,¼,⅝,⅝},…}, Farbe {{1,−½,¼,¼},…}, Nullvektor c=(−1,−1,1,1) (v4100:8125) |
| 4 | v4100:11277 (r78.4, H261); Z. 11459, 11888 | enger Rahmen Σ_k w_k w_kᵀ=3/2·1; Gesamtnorm \|Σ o_k w_k\|² = oᵀGo, G_kl=w_k·w_l (120°) | 3 | ja (G=3/2·1−½J₃) |
| 5 | v4100:11344–11349 (r78.7, H263) | Kopien-Kommutator [u_a,u_b]=2u_c(p×q)−2(p·q)sin(θ_b−θ_a)e₈, Koeffizient +2 für jedes geordnete Paar (antisymmetrisch) | 3 | ja (zyklische antisymmetrische Paarmatrix) |
| 6 | v4100:1827–1829 (r14.3), Z. 2243 | H=−(aQ+bR), Q=(1+D+D²)/3, R=(1+τ+τ²)/3=J₃/3; Gleichgewicht a=b ohne Quelle | 3 (Slots) | ja (Operatoren); keine Kerne |
| 7 | v490:4001–4012 (r28.1(a–c)); `HC_Viertelphase.md` „Austauschmodell“ | gesteuerte Kopplung, partieller Tausch (Winkel θ) des Systems mit dem eigenen Tachyon-Bild; ρ⊗σ_yρσ_y ↦ cos²θ ρ+sin²θ σ_yρσ_y | 2 Kerne | ja (S, 4×4) |
| 8 | `kern_hc_halb_h380/Erkundung_HC_Viertelphase.md` Abschnitte „Feldbilinearformen bei getrennter und interferierender Ablesung“ (Z. 100), „Zwei Hilfskerne als Stromleiter“ (133), „Vollständiger Austausch statt XY“ (136), „Ganzzahlige Tauschkoppelung“ (≈231) | Kernobservable M: getrennt K₊†MK₊+K₋†MK₋, Interferenz K₊†MK₋+K₋†MK₊; Hilfskerne mit H=S₀₁+S₀₂ bzw. H=3S₁₂+3S₁₃−3S₁₄−S₂₃−S₂₄−S₃₄ | 2 (Paar), 3 (System+2 Hilfskerne), 4 (2 Paare) | ja (Modell, rückwärts konstruiert) |
| 9 | `Erkundung_W_Vermittler.md` Z. 1–12 („Kreuzblock M={{3,−3},{−1,−1}}“), Z. 77 (direkter Tausch gσ_x), Z. 84 (Dreisonden {{0,g,g},{g,0,g},{g,g,ε}}), Z. 91 (Nullmode) | Kreuzblock, Dreisondenmodell | 4 (2+2), 2, 3 | ja (Modell, kein Bestand) |
| 10 | v5:2861, 2935, 3041 | Feststellung: Mehrkern-Operationen ohne Herkunft, gemeinsame Mehrkern-Ablesung fehlt | – | nein |
| 11 | v470/10_sphaera_and_physics.tex:2160–2192 (prop:triadic-two-probe); `generation-coupling.tex:300`, `native-operator-link.tex:182,192` | Triade (Ψ₁,Ψ₂,Ψ_⊥): Ω_△ = [[Ω₁,g_Y T₁₂,0],[g_Y T₂₁,Ω₂,0],[0,0,Ω_⊥]] + χ[[0,0,T₁⊥],[0,0,T₂⊥],[T⊥₁,T⊥₂,0]] | 3 | ja (symbolisch, Einträge T unbestimmt) |
| 12 | `analysis/OP5_Two_Probe_Exchange_First_Jet.md:7,9`; `OP5_Two_Probe_Exchange_Evolution.md:7,10` | Zwei-Sonden-Austausch M=gσ_y (hermitesch, Spektrum ±g), Hamiltonform ∂ₜ(A,B)=… | 2 | ja (g=8 gewählt) |
| 13 | v4100:11549–11600 (r79 / H270, S1–S3, r79.1c), `notes/research/…/k487_test_h270.py` | Dirac-Hamiltonian des Kopienfelds auf ℂ⊗𝕊, Γ_μ, J, Kompensator C=½(1+J) (Rang 2); Kompression A L₀ A | Einzelfeld, 16 Komponenten (2 Kern+14 Richtungen) | ja; kein Austausch zwischen Kopien |
| 14 | v5:2110–2120 (r06.6, H359); `HC_Viertelphase.md` (Gram der Zeiger, `{{1,Sech[2h]},{Sech[2h],1}}`) | zwei Tiefenausgänge K±=U(±σ)N, Gram/Überlapp sech 2h | 2 | ja (K± 2×2; Gram 2×2) |
| 15 | v4100:10641–10665 (r76.1/H237); Z. 10933–10941 (H247) | je Kopie eigene Clifford-/Dirac-Gleichung, Kern span{1,e₈}; Ladungen 3:1 | 3 Kopien | – (keine Form zwischen Kopien) |

## Befunde (ohne Urteil)
- Keine Fundstelle gibt eine Bilinearform über das **Summenfeld** Σ_aΨ_a (Gesamtnorm im Sinn von B1) oder eine Austausch-/Gesamtform mit Eigenanteil abgezogen für vier Kerne. Nächste Verwandte: #4 (Σ_k o_k w_k, N=3, Gram −½J₃+3/2·1) und #3 (Gram über Kopien); beide mit Eigenanteil (Diagonale 1) und N=3 bzw. 4 mit 2+2-Block.
- #1 (H147) benennt nur gleiche Kopplung an vier Kopien (Vektor), keine Matrix und keine Diagonale.
- #8, #9 (Vierkern-Generator, Kreuzblock, Dreisonden) sind Erkundungsmodelle, rückwärts bestimmt; nach der Erkundungs-Bilanz selbst keine Bestandsform.
- #7 hat N=2 Kerne, #14 N=2, #11/#4/#5/#6 N=3, #1/#3/#8/#9 N=4 (letztere als Kopienzahl bzw. 2+2 Hilfskerne).
- Fundstellen mit mehreren Seiten Rechenausgabe wurden nicht ganz gelesen, sondern gezielt gegreppt; weitere Mehrkernformen in den ~800 Dateien unter `analysis/HC_*` wurden nicht durchsucht (HC-Familie betrifft Einzelfeld-Cartan/Geometrie; Stichprobe `OP5_*Gram*` = Realifizierung, nicht Kopien).
