# k728 Fundstellen zu H497 (Vorwissen, nur gelesen; Rechenteil ohne Urteil)

Pfade relativ zu `notes/research/hilbert_shift_felder_2026_11_24/`, falls nicht anders angegeben.

## Ergebnis
Kein Fund beantwortet die Frage von H497. Suche: `J_B` zusammen mit Kantenstrom / Y_ab / E1 / P / Störung / Kopie in `notes/research`, `wiki`
(342 Dateien nennen J_B; keine verbindet J_B mit den Kantenströmen oder mit P). Keine Fundstelle gibt eine Zuordnung M = C + P ↔ Algebra-Seite an.

## Algebra-Seite (J_B, Kern)
- `z2_frame_tausch_h386/Ergebnis_H386.md` Z. 7-8, 15, 30-33 (B1), 38-45 (B2/B3), 49: J_B = L8·C = [[0,1],[1,0]] auf dem Kern, 8 gegen 8 auf 𝕊, J_B G J_B⁻¹ = −G, antilinear bzgl. i := L8; A2: jeder Strahl hat einen J_B-festen Vertreter (Phase), Z2 = Phase relativ zur Ablesung C; B2: V = α|z|⁴ + β⟨z,Cz⟩², 2a−b = 4β, β>0 gesetzt. Kein P.
- `z2_frame_tausch_h386/k614_test_h386.py`: Sedenionen (a,b)(c,d) = (ac − d̄b, da + bc̄), e8 = Einheit Nr. 8, C = diag(1⁸, −1⁸), K = diag(1, −1¹⁵). Von k728 übernommen.
- `restgruppe_kopien_h391/Ergebnis_H391.md` Z. 25, 28: C, J_B, X invertieren den Fluss und ψ (Diedergruppe); J_B-Quartik invariant nur für t ∈ πℤ. Wirkt auf Fluss und ψ, nicht auf Ströme.
- `kernblock_z2_h392`, `kern_triade_abbildung_h393/k621_katalog.md` Z. 24: Kern-Block D4 mit Achsen 0/90 (C) und 45/135 (J_B).
- `t_null_sektor_transport_h455/Ergebnis_H455.md` Z. 18: C: u(θ,q) ↦ u(−θ,q); J_B dort als unzulässiger Transport (nur Hälfte der Fahne). Berührt die Wirkung von J_B auf u(θ,n), nicht auf Y_ab.

## Wörterbuch-Seite (Ströme, Massen)
- `woerterbuch_g2_h264/Ergebnis_H264_Woerterbuch_G2.md` Z. 6-16: [u_a(p), u_b(q)] = 2 u_c(p×q) − 2(p·q) sin(θ_b−θ_a) e₈; j_ab ↔ σ·[u_a,u_b] (nur Vorzeichen σ, Lie-Homomorphismus); symmetrischer Teil im Kern, Ströme in den Richtungen. Wörterbuch Ströme ↔ Kommutatoren **gesetzt** („Lesart“).
- `lage_generationen_h293/Ergebnis_H293_Lage_Generationen.md` Z. 6-30: U_k = u(2πk/3−δ, n_k), Y_ab = ½[U_a,U_b] = u(2πc/3+2δ, n_a n_b) (k510), Prüfgleichung [σY_e,σY_f] = λ c σ(2G)Y_g mit λ = 2 bei δ = π/12; σ = +1 (N), −1 (G); bei δ = π/12 − φ Rest sin 6φ.
- `lage_vertraeglich_h295/Ergebnis_H295_Lage_Vertraeglich.md` Z. 6-17: L(e₈) = 2G, R(e₈) = −2G auf den Richtungen; σ = ℓ unter ℂ-linearem Wörterbuch.
- `bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md` Z. 6-27 (T1, T2): τ = ψ∘g Automorphismus der Ordnung 3, U_k = τ^k U₀; Massen-Operator C(1,d) = 1 + (1/√2)(e^{Id}g + (e^{Id}g)⁻¹) mit I = −2G auf den Richtungen, Spektrum 1 + √2 cos(d+2πk/3) auf dem Spann der drei Richtungen. **Nur C (ρ = 1), kein P.** T3: der Umlaufstrom erzeugt die ℤ₃ nicht.
- `staerke_anteil_h261/Ergebnis_H261_Staerke_Anteil.md` Z. 6-30: κ = 4√(2/3) sin(φ/2) (Versatzlesart, λ = 2/3); „Massen sehen den Überlapp o_k, Ströme den Anteil c_k = (2/3)o_k“ — **gesetzt, nicht hergeleitet**.
- `kopie_kante_h263/Ergebnis_H263_*.md` Z. 6-12: Lage a = −30° − x/2 (Z01), gleichförmige Vorzeichen (+,+,+); P ∈ G_anti = span{j_ab} (`abhaengigkeiten_modellgroessen_k525/k525_modell.py` Z. 82-89, 139-145: P = s·κ·(cos a E1 + sin a E2), E1 = (−j01 + j12)/2, E2 = (j01 + j12)/(2√3) − j02/√3).

## Kern ↔ Massen (Spur, spurfreier Teil)
- `ko_kontra_versatz_h471/Ergebnis_H471.md` Z. 34-37: K = ⅔ − N/(3a²), N = a² − b² (Spur a, spurfreier Teil b der √m-Vektoren); K = ⅔ ⇔ lichtartig; g₀ = ½ + ½J = C Kernprojektor; „Umschreibung von Z2, keine Herleitung“.
- `zwei_drittel_h379/Ergebnis_H379.md` Z. 6-16: K(r) = (2+r²)/(2N), tan²θ = r²/2 (θ Kernwinkel, r = √2ρ), K = ⅔ ⇔ θ = 45°. `kern_hc_halb_h380/Ergebnis_H380.md` Z. 6-18: Kern z = cos κ + e₈ sin κ, K = ⅔ ⇔ Kern fair unter C. Beide für die **ungestörte Form** (ρ = 1).
- `rho_folge_oder_fit_h496/Ergebnis_H496.md` Z. 10-40, `k727_fundstellen.md`: keine Begründung von Z2 nennt M = C + P; Mögliche nächste Frage = H497.

## Fazit zum Wörterbuch (Fundstellen)
Der Bestand gibt (1) Kern ↔ (Spur, spurfreie Norm) der √m-Eigenwerte nur für ρ = 1, (2) Massen-Operator C aus τ (H300) ohne P, (3) Ströme j_ab ↔ σ·Y_ab (H264/H293/H295) mit gesetzter Stärke (H261). Eine Zuordnung, die M = C + P als Zustand Ψ auf 𝕊 abbildet, steht nirgends.

## Laeufe, Fehllaeufe, Korrekturen (k728)
- Python-Erstlauf ohne Fehler (2 s). Korrigiert vor dem Endlauf: (1) toter Code und ein unnoetiger Bedingungsausdruck in der Tripel-Definition entfernt; (2) Text zu D3: die gemeinsame Phase fuehrt auf kappa_Kern = 0 (rho = 0), nicht pi/2 (Vorzeichen der Phase beim Richtungsanteil falsch notiert); Rest(rho = 0) = 0 bestaetigt.
- "Exakte" Reste in K1 am Baum (3,2e-173) sind sp.N(...,40) von Ausdruecken, die symbolisch null sind; kein echter Rest.
- D2-Minimum ueber rho (Raster 0,2 bis 3) liegt fuer "bis auf Phase" am Rasterrand rho = 3; nur Aussage: keine Nullstelle im Raster.
- Wolfram: ein Aufruf, alles in einem Skript, Ausgabe von Hand nach k728b_out.txt uebertragen; Python und Wolfram stimmen in allen gegengeprueften Zahlen ueberein. k728c (numpy-Kontrolle) nicht noetig, nicht angelegt.
