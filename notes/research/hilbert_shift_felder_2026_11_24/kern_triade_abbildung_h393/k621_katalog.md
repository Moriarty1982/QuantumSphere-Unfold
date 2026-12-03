# k621 · Katalog (B1) zu H393: Stellen, die Sonden / Sondenkanäle / triadische Komponente mit Kernachsen (1, e₈), Generationen, Kopien oder C₇ verbinden

03.12.2026. Suche in `sources/research/parts/` (v470/10_sphaera_and_physics.tex, generation-coupling.tex, native-operator-link.tex,
v4100-post-release-layers.tex, v5-research-layers.tex), `analysis/*Triadic*`, `analysis/HC_Triadic_*`, und den Notizen H293, H300, H382–H385, H391, H392.
Pfade relativ zum Repo. Kein Urteil.

## Treffer

| # | Fundstelle | Zitat (kurz) | Abbildung, die sie angibt |
|---|---|---|---|
| 1 | `sources/research/parts/v470/10_sphaera_and_physics.tex:2159-2195` (`prop:triadic-two-probe`) | „Ψ₁, Ψ₂ two coupled probe modes … Ψ_⊥ a third orthogonal triadic component“; Ω_△ mit g_Y 𝒯₁₂ und χ 𝒯_{i⊥} | **Keine.** Nennt nur Blockform; keine Kernachsen, keine Generationen, keine Kopien. 𝒯 nicht ausgewertet. |
| 2 | `v470/10_sphaera_and_physics.tex:1958-1966` (Def. Meta-Septum closure C₇); `:2045-2054`; `:2145-2156` (`prop:closure-equation`) | „admissible septonic cluster selected by a projector P̂_{C₇} inside 𝓜₁₆ … Tr(𝓜₁₆P̂_{C₇}) ≡ 0 (mod HC)“; „(1−P̂_{C₇})Ψ = 0“; 𝓗_C = Λ[𝓜₁₆, P̂_{C₇}] | Ψ liegt im C₇-Sektor (Bedingung). **Kein Matrixeintrag**, keine Zuordnung Kern ↔ Sonde; P̂_{C₇} nur abstrakt. |
| 3 | `v470/10_sphaera_and_physics.tex:2500-2519` | „Ψ_△ closed triadic probe field … bilinears are computed entirely within the invariant C₇-sector“ | Sonde ⊂ C₇ (Sektorzugehörigkeit), keine Abbildung auf Kernachsen. |
| 4 | `sources/research/parts/native-operator-link.tex:182-188` | „The three entries (Ψ₁,Ψ₂,Ψ_⊥) … label probe channels, **not** the three generation coordinates … An explicit embedding and channel rank are needed“ | **Verneint** Sonde = Generation ausdrücklich; fordert eine Einbettung, die nicht angegeben ist. |
| 5 | `sources/research/parts/generation-coupling.tex:300-306` | „The triadic channels … are a place to seek such extra matrix elements, not a specification of them. They must be realized on the same generation/probe carrier“ | Verlangt dieselbe Generationen-/Sonden-Trägerebene; gibt keine Abbildung. |
| 6 | `native-operator-link.tex:192-201`, `:266` | „triadic blocks … elimination of a gapped complementary sector“; „No native values of μ, Δ or the triadic matrix elements“ | Keine Abbildung; nur bedingtes Massengesetz, Matrixelemente fehlen. |
| 7 | `sources/research/parts/v5-research-layers.tex:2885-2886` (Wand-Runde, Punkt (e)) | „there is no native embedding of the three-mode selector into P_{C₇} … The next native step named there is the triadic exchange slots of OP5.“ | **Verneint** eine native Einbettung Selektor → P_{C₇}; benennt die Lücke. |
| 8 | `v5-research-layers.tex:3062-3064` (Punkt (xxxvi), H382–H385) | „spin-flipping triad coupling T_⊥ ∝ σ_x (set). The working point of W … (set).“ | T_⊥ gesetzt; W-Arbeitspunkt gesetzt; keine Kern-Abbildung. |
| 9 | `v4100-post-release-layers.tex:4245-4249` (H115) | „the closure projector P_{C₇} is a different operator“ (als die Kompensator-Halbierung) | Trennt P_{C₇} vom Kompensator C = (id+J)/2; keine Matrix für P_{C₇}. |
| 10 | `notes/research/hilbert_shift_felder_2026_11_24/w_rang_eins_vermittler_h383/Ergebnis_H383.md`, Tabelle B, Zeile (iii) | „U_{C₇}, P = Sondenebene: Rang 1, w = e₃, nur ε, kein g, χ“ | P = Sondenebene (A,B) ist **Testannahme** in H383, nicht Bestand; liefert w = e₃ ohne Kernbezug. |
| 11 | `…/w_vektor_quelle_h384/Ergebnis_H384.md`, B3 | „Keine Fundstelle, die Sonden oder die orthogonale Komponente den Kern-Achsen 1, e₈ zuordnet. Bedingt (s ↔ 1, e₃ ↔ e₈, S ↔ C): J_v = L8·C“ | Nur bedingte Zuordnung, gesetzt. Entspricht A (Φ = ±1). |
| 12 | `…/z2_w_gemeinsam_h385/Ergebnis_H385.md`, Tabelle A/B/C | „Kein Bestandsoperator ist auf beiden Ebenen die 45°-Spiegelung“; Kopplung V = σ_x ⊗ 1 (Kern-Hälften ↔ (s,e₃), C ↔ S) überträgt den Winkel nicht | Kopplung (Hilfsannahme von H385), keine Abbildung; Zuordnung wieder gesetzt. |
| 13 | `…/bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md` (T1/T2) | „U_k = τ^k U₀“; Massen-Operator C(1,d) = 1 + (1/√2)(e^{Id}g + (e^{Id}g)⁻¹), Spektrum 1 + √2 cos(d + 2πk/3); „Elektron auf der g-festen Richtung (n₀+n₁+n₂)/√3“ | Generationen = Bahn von τ auf **Richtungen** (e₁..e₇ ⊕ e₉..e₁₅), Kern fest. Verbindet Generationen mit dem Kern nur über die Phase d bei festem Kern; **Sonden werden nicht genannt**. |
| 14 | `…/kernblock_z2_h392/Ergebnis_H392.md`, `k620_kern.py` | Kernblock: Kopien-Z₃ wirkt auf (e₀,e₈) als {±1}, ψ|Kern = 1, J_L|Kern = 1; D₄ mit Achsen 0/90 (C) und 45/135 (J_B, X) | Kopien wirken auf dem Kern trivial bzw. als −1: **keine** Kopie ↔ Sonde-Abbildung; Achsen des Kerns bekannt, ohne Triadenbezug. |
| 15 | `analysis/HC_Triadic_Gauge_Factorization.md:11-18` | „native-operator-link.tex explicitly distinguishes the three probe channels from the three generation coordinates … do not identify the native triadic channels with generations“ | Wiederholt die Trennung (Sonden ≠ Generationen); Identifikation nur als Annahme geführt. |
| 16 | `analysis/Triadic_Propagator_Identification.md:35` | „Identification with matter/tachyon/photon frames, or with the three lepton generations, is not made automatically“; Tensorfaktor C³_probe ⊗ C³_gen als Existenzbeispiel (Z. 163-190) | Tensorprodukt Sonde ⊗ Generation als **gewählte** Konstruktion („chosen“), keine native Abbildung. |
| 17 | `analysis/HC_Triadic_Gauss_Compatibility.md:155` | „The lift admits the full C₃ generation carrier in P. This is an assumption, not a result identifying the native C₇ sector.“ | P ↔ C₃-Generationsträger als Annahme; C₇ nicht identifiziert. |
| 18 | `analysis/OP5_Triadic_Invariant_Plane.md:1-25, :50` | invariante Ebene unter dem triadischen Term, σ_y-Generator „bedingte Einbettung in das angegebene Blockmuster“ | Ebene in der Triade (Dreimodengenerator → σ_y-Ebene); keine Verbindung zu den Kernachsen (1,e₈). |
| 19 | `…/lage_generationen_h293/Ergebnis_H293_Lage_Generationen.md:74` | „In Lage (N) bilden nicht die Generationen, sondern ihre Ströme das Quaternion-Tripel“ | Generationen und Ströme als Tripel in 𝕊; keine Sondenzuordnung. |

## Kandidaten (Abbildungen) aus dem Katalog
- **K-Sonde = Generation:** ausdrücklich verneint (#4, #15, #16).
- **K-C₇:** P̂_{C₇} abstrakt, keine Matrix (#2, #3, #7, #9); nur als Testannahme „P = Sondenebene“ in H383 (#10).
- **K-Kern ↔ Triade:** nur bedingt/gesetzt (#11, #12); Kern-Seite bekannt (#14), Triaden-Seite gesetzt (#8).
- **K-Generationen auf dem Kern:** Phase d und Z₃ wirken auf Richtungen, Kern fest bzw. ±1 (#13, #14).

## Katalogfazit
**Keine Fundstelle gibt eine Abbildung von span{1, e₈} auf (s, e₃) oder von Sonden auf Kernachsen, Kopien oder Generationen.** Die einzigen Stellen, die Sonden mit
Generationen verbinden (#4, #5, #15, #16, #17), tun es verneinend oder als ausdrückliche Annahme/Konstruktion. P̂_{C₇} hat im Bestand keine Matrix (#2, #7, #9).
Zuordnung Kern → Triade bleibt die bedingte aus H384 (#11).
