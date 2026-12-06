# k742 Fundstellen (K4, H511): Hat der „Biquaternion kernel“ bzw. haben die Kerne eine eigene Feld-/Bewegungsgleichung, Wirkung oder Zwangsbedingung?

grep im Repo (Zweig claude/project-thread-ba5nho), ohne Urteil. Pfade relativ zum Repo-Wurzelordner. Suchbegriffe: „biquaternion kernel“ (alle Schreibweisen), „kernel definition“, „Kern-Definition“,
„kernel“ zusammen mit field equation / equation of motion / action / constraint / Euler; zusätzlich `kernel_xor_h242`, `lage_vertraeglich_h295`. Art: D = nur Definition, I = hergeleitete Identität, G = Gleichung/Zwangsbedingung für eigene Kern-Felder.

| Fundstelle (Datei:Zeile) | Zitat (gekürzt) | Art |
|---|---|---|
| `sources/research/parts/v470/10_sphaera_and_physics.tex:126-134` (Def. `def:biquaternion`) | „The ground state of a stratum S_n of the Sphaera consists of three complex spheres K_1,K_2,K_3 whose unit coordinates form a biquaternion q_n := it·1 + z_1e_1 + z_2e_2 + z_3e_3 …“ | D |
| `sources/research/parts/v480-post-release-layers.tex:780-815` (v4.8.0-r06) | „Signature of the Biquaternion Kernel …“: Signatur (1,6), Norm N(q) = q q̄ = −t² + z₁² + z₂² + z₃², N(pq) = N(p)N(q); „adopts as working reading …“ | I (Eigenschaften der Definition) und Lesart; keine Bewegungsgleichung für z_k |
| `paper/physics-standalone/sections/02-carrier.tex:8-24, 49-70` | Definition (Gl. A-kernel) q = it·1 + z₁e₁ + z₂e₂ + z₃e₃; „Reading B“: z = E + iB, s = z·z; „Its role is Open“ (zu t); Triole-Satz (z₁+z₂+z₃ = 0 ∧ s = 0) | D / I |
| `sources/research/parts/v4100-post-release-layers.tex:10707-10716` (r76.6, H242) | „The kernel definition of the Companion (q = it + z₁e₁ + …; matter K₁, tachyon (dual) K₂ = JK₁, photon K₃ = e₁e₂) survives the embedding … K₃ := K₁K₂ … closing residue … |sin(α₁+α₂+α₃)| … Open: … a reason that each kernel carries a copy are missing.“ | D / I (Schlussrest, ℤ₃-Regel); keine Gleichung für K_i |
| `notes/research/hilbert_shift_felder_2026_11_24/kernel_xor_h242/Ergebnis_H242_Kernel_XOR.md:17-28, 41` | N1: K₃ := K₁K₂ senkrecht auf K₁, K₂, K₁K₂ = u_{−(α₁+α₂)}(e₃); N2: Schlussrest |sin(α₁+α₂+α₃)|; N4: 9 von 27 Belegungen schließen; „Offen: ob die ℤ₃-Ladung der Kerne die physikalischen Generationen sind“ | D / I |
| `notes/research/hilbert_shift_felder_2026_11_24/kernel_xor_h242/Vorab_H242_Kernel_XOR.md` | Vorab-Notiz zu H242 (gleicher Gegenstand) | D |
| `sources/research/parts/v4100-post-release-layers.tex:12519-12523` (H295, (c)) | „The kernel definition of H242. With K₁ = Y₁₂, K₂ = Y₀₂, K₃ = Y₀₁, exactly and cyclically, K_aK_b = ℓ(cos 6δ K_c + sin 6δ (2G)K_c) = ℓ exp(6δ·2G) K_c, ℓ = +1 for (N), −1 for (G).“ | I (hergeleitet aus den Generationsfeldern; K_c = Kommutatoren) |
| `notes/research/hilbert_shift_felder_2026_11_24/lage_vertraeglich_h295/Ergebnis_H295_Lage_Vertraeglich.md:21-23, 38-39` | „Die Kern-Definition aus H242 gilt für die Ströme, um 6δ gedreht (T3, K3) … K_aK_b = ℓ·exp(6δ·2G)·K_c“; „Die alte Kern-Gerade (H242) ist kein Hindernis. In (N) ist sie die Gerade der Ströme“ | I |
| `wiki/Forschungsstand.md:1864, 1916-1924` | „die alte Kernel-Definition K₃ = K₁K₂ schließt in 𝕊 genau bei Σα ≡ 0 (mod π)“; „Dass das Generationen sind, ist nicht gezeigt.“ | Wiedergabe von H242 |
| `notes/research/v4_8_0_r03_r12/rounds/v480_r06_round.tex`, `…/README.md`, `…/Quantum_Sphaera_Companion_v4_8_0_r20_working_source.tex` | Arbeitsquellen der Runde v4.8.0-r06 (Signatur des Biquaternion-Kerns) | wie v480-r06 |

## Andere Bedeutung von „Kern“ (nicht verwechseln)
- `sources/research/parts/v4100-post-release-layers.tex:10783` (H237): „kernel span{1, e₈}; field equation D = ∂₀ + Σ u_a∂_a; stability = D̄D = Δ“ – hier ist „Kern“ der Unterraum span{1, e₈} der Sedenionen; die Feldgleichung gilt für das Feld der Kopien (u_a), nicht für die Kerne K_c.
- `…:11384`, `sources/research/parts/v5-research-layers.tex:3161-3175` (v5-r10, H390–H392): „kernel block“, Erzeuger G auf dem Kern (Eigenwerte ±3i/2 auf dem Kern) – Kern = span{1, e₈} wie in H237.
- v5-research-layers.tex:211, 255, 283, 2338–2339, 2861, 2935 (Kern als Block / Multi-Kern-Operationen): gleicher Wortsinn (Kern der Kopien bzw. „kernel and direction“), keine Gleichung für K_c.

## Zusammenfassung (nur Befund)
- Eigene Feld-, Bewegungs-, Wirkungs- oder Zwangsbedingung für den Biquaternion-Kern bzw. die K_c (H242/H295: Sektoren Materie K₁, Dual K₂ = JK₁, Licht K₃ = K₁K₂): keine gefunden. Der Bestand führt die Kerne als Definition (v470, Def. `def:biquaternion`), als Eigenschaften der Definition (v480-r06: Norm, Signatur), als Einbettungsregel mit Schlussrest und ℤ₃-Ladung (H242) und als hergeleitete Identität K_aK_b = ℓ exp(6δ·2G) K_c für die Kommutatoren der Generationsfelder (H295).
- Die Relation K_aK_b = ℓ·exp(6δ·2G)K_c kommt im Bestand nur als Identität für K_c = ½[U_a, U_b] vor (Art I), nicht als Gleichung für unabhängige Unbekannte X_c (Art G): kein Treffer.
