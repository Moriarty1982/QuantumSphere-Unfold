# Katalog k635 (zu H407): i der Brannen-Phase, i der Flavor-Algebra, Ladungssektor-Bezug, Turm-Hebung, Ergebnisse A und C

03.12.2026. Gehört zu `Vorab_H407.md`. Der Katalog führt **kein Urteil**. Abkürzungen: **H** = `notes/research/hilbert_shift_felder_2026_11_24/`,
**CL** = `sources/research/parts/v5-research-layers.tex`, **V4100** = `sources/research/parts/v4100-post-release-layers.tex`. „gelesen“ = Wortlaut an der Stelle gelesen;
„gerechnet“ = in `k635_out.txt` / `k635b_out.txt` nachgerechnet (Python und Wolfram). Zeilen sind die Zeilen der Markdown- bzw. Quelldatei beim Stand 03.12.2026.

## Teil B1: Wo wird das i der Brannen-Phase festgelegt, wo das i der Flavor-Algebra? Ist eines über die Ladung oder das äußere i definiert?

| Nr. | Fundstelle (Datei:Zeile) | Aussage | Bezug zur Ladung / zum äußeren i | Vermerk |
|---|---|---|---|---|
| i1 | `H/lage_vertraeglich_h295/Vorab_H295_Lage_Vertraeglich.md:24–27` | „Im Modell ist das i der Brannen-Phase e^{iδ} dasselbe wie das i in j_ab = i(E_ab − E_ba). Bildet man es auf **einen** Operator I ab …“ Auf den Richtungen 2G = L(e₈), −2G = R(e₈). | Das i ist hier das Modell-i; die Abbildung auf einen Operator I ∈ {±2G} ist die Wahl. Keine Ladung. | gelesen |
| i2 | `H/lage_vertraeglich_h295/Ergebnis_H295_Lage_Vertraeglich.md:12–17` | T1: Phase exp(δI)·U_k(0) und Flavor-i = I mit demselben I: σ = ℓ für I = L(e₈) und I = R(e₈); nur gemischte Paarung dreht σ (antilineares Wörterbuch). | I ist ein Operator auf 𝕊 (2G); die Ladung kommt nicht vor. | gelesen; in k635 für I = ±2G nachgerechnet (Teil C4) |
| i3 | `H/lage_vertraeglich_h295/Ergebnis_H295_Lage_Vertraeglich.md:48–50` (Grenzen) | „Ob das Wörterbuch ℂ-linear ist, ist eine Forderung an das Wörterbuch … gesetzt.“ | – | gelesen |
| i4 | `H/lage_vertraeglich_h295/k512_test_h295.py` (ganze Datei, Suche nach `Q_`, `charge`, `Ladung`: 0 Treffer; `k510_test_h293.py`, `k483_test_h266.py`, `k552_test_h325.py`, `k552c_nachtrag_konvention.py`: je 0 Treffer) | Felder u(θ, n) = (cos θ n, sin θ n) auf 𝕊, Phase exp(δ·L(e₈)) bzw. R(e₈), Algebra mit I2 = 2G; kein Ladungsoperator im Rechenweg. | Kein Bezug. | gerechnet (Suche in den Skripten) |
| i5 | `H/delta_cp_vorzeichen_h325/Ergebnis_H325_Delta_CP_Vorzeichen.md:52–58` | „Die Brannen-Phase δ_e der Matrix ist die Feldphase der Richtungen in derselben Einheit i (δ_e = δ_I) … Das ist die ℂ-Linearität des Wörterbuchs aus H295 (mit H247), dort gesetzt.“ | Einheit i; die Ladung kommt nicht vor. | gelesen |
| i6 | `H/hand_feldgleichung_h267/Ergebnis_H267_Hand_Feldgleichung.md:1–10, 13` | „Ladungssektor“ ist hier der Sektor der Generationenmatrix C(ρ, δ) der geladenen Leptonen (Massenmatrix), nicht ein Eigenraum des Ladungsoperators Q. Lesart A: Brannen-Phase der Eigenwerte (+δ), Lesart B: Kantenphase. Flavor-i auf den Richtungen L(e₈) (gleiche Hand) oder R(e₈) (Gegenhand). | Kein Operator Q. | gelesen; in `k484_test_h267.py:30` „Ladungssektor C(rho, delta)“ gelesen |
| i7 | `H/kopie_generation_h265/Ergebnis_H265_Kopie_Generation.md:16–17` | T4: Kernphase des Ladungssektors arg(C₀₁C₁₂C₂₀) = −3δ_e; „Liest man das Flavor-i als +e₈, passt der Ladungssektor zu L(e₈); mit −e₈ zu R(e₈). Die Abbildung i ↔ ±e₈ und die Wahl L/R sind also **eine** Wahl.“ | „Ladungssektor“ = Sektor der geladenen Leptonen (Matrix); kein Q. | gelesen |
| i8 | `H/komplexe_sprache_h290/Ergebnis_H290_Komplexe_Sprache.md:11, 42` | Messbar sind nur geschlossene Phasensummen; „Eine einzelne Brannen-Phase ist algebraisch nicht …“. | – | gelesen (Zeile 42 nur Anfang) |
| i9 | `H/zeit_fliessen_h343/Ergebnis_H343_Zeit_Fliessen.md:44–48`; CL:496 | „Das i der Ladung ist nicht die Zeit-Einheit“: Ersetzt man in Q = ½ − (i/6)L(e₇) − (i/3)R(e₇) das i durch I = ±R(e₈), wird Q unsymmetrisch (½ ± i/6 ×12, ½ ± i/(2√3) ×4). Die Ladung braucht ein i außerhalb von 𝕊. | **Das einzige Mal, dass im Bestand die Ladung mit der Einheit I verglichen wird: abstraktes i, nicht I.** | gelesen |
| i10 | `H/s6_s7_eine_wahl_h404/Ergebnis_H404.md:49` und `…/k632_katalog.md:38–39, 87` (A16, A17) | Zwei i im Bestand (Ladung abstrakt, Zeit-Einheit R(e₈) in 𝕊); S7 als Wahl eines Teilraums der Komplexifizierung, auf dem das abstrakte i gleich I ist. | Beide i ausdrücklich getrennt. | gelesen |
| i11 | `H/hand_konvention_h405/Ergebnis_H405.md:59`; `…/k633_katalog.md:19, 24` (Zeile 4: Ladung, i = äußeres ℂ-i; Zeile 9: Wörterbuch ℂ-linear) | Die H334-Identität nutzt das äußere i der Ladung; Wörterbuch: I_ph = I_alg gespiegelt bleibt ℂ-linear. | äußeres i nur bei der Ladung. | gelesen |
| i12 | `notes/research/Seed_Liste.md:41` | „S8 | ℂ-lineares Wörterbuch | H295, H342“ | – | gelesen |
| i13 | `H/woerterbuecher_platz_h342/README.md:14` | „In 𝕊 schließen sich die zwei Wörterbücher aus.“ (Kopien-Wörterbuch der Mischung und Dixon-Wörterbuch) | – | gelesen |

**Befund B1 (ohne Urteil):** Das i der Brannen-Phase und das i der Flavor-Algebra werden im Bestand beide durch einen **einzigen Operator I auf 𝕊** (I = ±2G, bzw. L(e₈)/R(e₈) auf den Richtungen) dargestellt (i1, i2, i5); keines ist über die Ladung oder das äußere i definiert. Das äußere i kommt nur in der Ladung und im Teilraum-Lesen von H404 vor (i9–i11). Eine Stelle, die „das i der Brannen-Phase = äußeres i“ setzt, wurde nicht gefunden.

## Teil B2: Werden Brannen-Felder und Kantenströme auf einem bestimmten Ladungssektor gelesen?

| Nr. | Fundstelle | Aussage | Vermerk |
|---|---|---|---|
| s1 | `H/lage_generationen_h293/Ergebnis_H293_Lage_Generationen.md:14–16` | Die Prüfgleichung ist bei δ = π/12 + nπ/6 lösbar; „das enthält die Baumphase π/12 des **Im-Sektors (geladene Leptonen)**“. | gelesen. Zuordnung der Phase zum Lepton-Sektor, **keine Projektion** auf einen Eigenraum von Q. |
| s2 | `H/lage_generationen_h293/Ergebnis_H293_Lage_Generationen.md:57–58` | Ströme tragen δ′ = −2δ; Baumphasen von Re-Sektor (π/6, H173) und Im-Sektor (π/12) verhalten sich wie Feld zu Strom. | gelesen |
| s3 | `k512_test_h295.py:30–42, 47–54` und `k510_test_h293.py` | Felder u(2πk/3 − δ, n_k) als Vektoren in 𝕊 (Komponenten e_i, e_{i+8}), Ströme Y_ab = ½[U_a, U_b]; keine Projektion auf Ladungseigenräume. | gelesen; in k635 C3 projiziert |
| s4 | `H/delta_cp_vorzeichen_h325/Ergebnis_H325_Delta_CP_Vorzeichen.md:33` | „Beide Sektoren liegen bei demselben Vorzeichen von θ.“ (Re-/Im-Sektor der Mischung) | gelesen |
| s5 | V4100:8672–8735 (r65.1–r65.4) | Q^L_u, Q^R_u: die Ladungs-Eigenräume 0, ⅓, ⅔, 1; keine Felder U_k. | gelesen |

**Befund B2 (ohne Urteil):** Der Bestand nennt Sektoren der Leptonen (Re-/Im-Sektor) als Zuordnung der Phasen; **kein Skript und keine Notiz projiziert Felder oder Ströme auf Eigenräume des Ladungsoperators** (Suche in k483, k484, k510, k512, k552 negativ). Die Frage, auf welchem Ladungseigenraum die Felder liegen, ist im Bestand nicht gestellt; k635 C3 rechnet sie erstmals.

## Teil B3: Gibt es eine Bestandsabbildung, die Operatoren von 𝕆 nach 𝕊 hebt (Cayley-Dickson-Hebung, Kopien ψ, Einbettung) und G_{e₇} auf G_{e₈} oder Q(e₇) auf eine Ladung auf 𝕊 abbildet?

| Nr. | Fundstelle | Aussage | Vermerk |
|---|---|---|---|
| t1 | `H/ursprung_eins_zwei_h406/k634_katalog.md` Teil B5 (Zeilen „Cayley-Dickson-Einbettung“ bis „Q(e₇) und Q(e₈) sind keine Bilder …“) | ι: a ↦ (a, 0) erhält die Hand, aber e₇ ↦ e₇; kein Automorphismus e₇ ↦ e₈ (Stabilisator 8 gegen 14); |Q(e₇)_𝕊 − Q(e₈)| = 1,33. | gelesen (H406) |
| t2 | V4100:1849–1851 (r14.4) | „The naive Cayley–Dickson embedding preserves colour but not charge.“ (für ℂ⊗𝕊 → ℂ⊗ℍ⊗𝕆 unter Q_\*) | gelesen |
| t3 | V4100:8706–8710 (r65.3(a)) und `H/ladungsachse_h162/k360_test_h162.py:d` | Q^L_{e₇} lässt ℂ⊗𝕆₀ invariant und ist dort die oktonionische Ladung Q₈ (Leck 0, Abweichung 0). Q_\* nicht (Leck² = ½); auf den Kopien 𝕆₁₂₀, 𝕆₂₄₀ Leck² = ⅜. | gelesen; in k635 C5 nachgerechnet (Leck 2,2·10⁻¹⁶) |
| t4 | V4100:8711 (r65.3(b)) | ψ vertauscht mit Q^L_u nur für u = ±e₈; ‖[Q^L_{e₇}, ψ]‖ = √3. | gelesen |
| t5 | `H/generationszahl_h138/Vorab_Notiz_H140_Kopien_als_Generationen.md:3–4, 12` | Kopienladungen Q^(k) = ψ^k Q_S ψ^{−k}, Q_S = Q(e₇) auf 𝕊, vertauschen nicht; Mittel ½·𝟙. | gelesen; [Q^(k), G] in k635 C1 gerechnet |
| t6 | `H/eingabe_halb_h288/Ergebnis_H288_Eingabe_Halb.md:21–40` | Die Verflechtung erzwingt in Dimension 8, 16, 32 (28 nicht assoziative Muster) a = −½, b = −1; in Dimension 4 nur a = −½. | gelesen; in k635 A (𝕆, 𝕊, Dim 4) nachgerechnet |
| t7 | `H/zeit_feld_hc_h345/Ergebnis_H345_Zeit_Feld_HC.md:57–67` | Verflechtungsgleichung [X, L(e_i)] = L(e_{i+8}), [X, L(e₈)] = 0; antisymmetrisch nur G. | gelesen |
| t8 | `H/k253_cayley_dickson_turm.py` (Turm) und `H/innen_aussen_turm_k452/` | Feldregel und Ableitungsalgebra im Cayley-Dickson-Turm; Vorzeichen je Wand. | nicht neu gelesen; Operator-Hebung nicht darin gesucht |

**Befund B3 (ohne Urteil):** Es gibt im Bestand **keine** Abbildung, die G_{e₇} (𝕆) auf G_{e₈} (𝕊) oder Q(e₇) auf eine Bestandsladung auf 𝕊 hebt (t1, t2). Es gibt eine Verträglichkeit auf Ladungsebene: Q^L_{e₇} ist auf ℂ⊗𝕆₀ gleich Q₈ (t3); gerechnet (k635 C5) ist Q^L_{e₇} sogar gleich diag(Q₈, Q₈) bezüglich 𝕊 = 𝕆₀ ⊕ 𝕆₀e₈ (Abstand 5·10⁻¹⁶).

## Ergebnisse der Rechnung k635 (Python/numpy/sympy, Wolfram exakt)

### A: Verflechter
- Quaternion-Teilalgebren ℍ′ ⊥ e₇ in 𝕆₀ (Fano-Geraden ohne e₇): (1,2,3), (1,4,5), (2,4,6), (3,5,6) — für alle vier gilt 𝕆₀ = ℍ′ ⊕ ℍ′e₇ mit dem Cayley-Dickson-Produkt (Abweichung ≤ 2,3·10⁻¹⁵). Die drei Geraden durch e₇ (1,6,7), (2,5,7), (3,4,7) scheiden aus. (1,2,3) ist der ℍ = span(e₀…e₃) des Bestandsturms; dessen Verdopplungseinheit ℍ → 𝕆 ist e₄ (e₇ = ± e₃e₄ liegt in ℍe₄); auch 𝕆₀ = ℍ ⊕ ℍe₇ gilt (gerechnet). 𝕊 = 𝕆₀ ⊕ 𝕆₀e₈ gilt mit u = e₈ (Abweichung 3,8·10⁻¹⁵). **gerechnet**
- 𝕆, u = e₇, x ∈ Im ℍ′ (3 Paare): voller Operatorraum: konsistent, affine Lösungsmenge Dimension 4 (Kommutant), antisymmetrische Lösungen affin Dimension 3 (für jede der vier Geraden, Python und Wolfram exakt; sympy-Rang 60 von 64). Im Ansatz span{L(u), R(u)}: eindeutig a = −½, b = −1 (Partner x·u) bzw. a = +½, b = +1 (Partner u·x). Mit 1: eine freie Konstante. G_{e₇} = −½L(e₇) − R(e₇) löst xu, −G_{e₇} löst ux. **gerechnet**
- 𝕆, u = e₇, x = e₁…e₆ (6 Paare): Lösungsdimension 1 (nur die Einheit), antisymmetrisch eindeutig = G_{e₇} (xu) bzw. −G_{e₇} (ux). **gerechnet**
- 𝕊, u = e₈, x = e₁…e₇: Lösungsdimension 1, antisymmetrisch eindeutig G (xu) bzw. −G (ux); Ansatz −½, −1 bzw. +½, +1. **gerechnet**
- Dimension 4 (ℂ ⊂ ℍ, u = e₂, x = e₁): voller Raum Dimension 4, antisymmetrisch 3; Ansatz span{L, R}: a = ∓½ festgelegt, b frei (Lösungsdimension 1). Bestandsturm ℍ ⊂ 𝕆 (u = e₄, 3 Paare): Dimension 4, antisymmetrisch 3, Ansatz −½, −1. **gerechnet**
- Q(e₇) = ½ + (i/3)G_{e₇} (mit G_{e₇} = −½L(e₇) − R(e₇)), Rest 0; die Form ½ − (i/3)G der Vorab-Notiz gilt für G′ = +½L(e₇) + R(e₇) = −G_{e₇} (Partner u·x). Auf 𝕆 vertauscht Q(e₇) mit G_{e₇}; G_{e₇} ist auf jedem Q(e₇)-Sektor ein festes Vielfaches von i: q = 0: +3i/2, q = ⅓: +i/2, q = ⅔: −i/2, q = 1: −3i/2. **gerechnet**

### C: Ladung und G auf 𝕊
- [Q, G] = 0 genau für u = ±e₈: Q_\* = Q^L_{e₈} und Q^R_{e₈} (Rest 3·10⁻¹⁶; Wolfram 0), ebenso Q(e₈)_𝕊. Nicht: Q^L_{e₇}, Q^L_{e₁₅} (‖[Q,G]‖ = 1, mit KGK 2), Q^R_{e₇}, Q^R_{e₁₅} (2, mit KGK 1), Q(e₇)_𝕊 und seine ψ-Kopien (2√5/3 = 1,49; mit KGK √11/3), ψ^kQ^L_{e₇}ψ^{−k} (1). 20 Zufallsachsen in Im H_n: 0 von 20 vertauschen (‖[Q^L_u, G]‖ wächst mit c₇² + c₁₅²). P₀, P₃, P₃̄ vertauschen mit G (und KGK). **gerechnet**
- G-Eigenwerte auf ℂ⊗𝕊: ±3i/2 (je 1, Kern span(1,e₈)), ±i/2 (je 7, Richtungen). **gerechnet**
- G auf den Ladungssektoren (Eigenwerte i·g, Vielfachheiten):

| Ladung | q | dim | g (Vielfachheit) | G ein festes Vielfaches von i? |
|---|---|---|---|---|
| Q_\* = Q^L_{e₈} | 0 | 2 | +3/2 (1), −1/2 (1) | nein |
| | ⅓ | 6 | +1/2 (3), −1/2 (3) | nein |
| | ⅔ | 6 | +1/2 (3), −1/2 (3) | nein |
| | 1 | 2 | −3/2 (1), +1/2 (1) | nein |
| Q^R_{e₈} | 0 | 2 | +3/2 (1), +1/2 (1) | nein |
| | ⅓ | 6 | +1/2 (3), −1/2 (3) | nein |
| | ⅔ | 6 | +1/2 (3), −1/2 (3) | nein |
| | 1 | 2 | −3/2 (1), −1/2 (1) | nein |
| Q(e₈)_𝕊 (nicht Bestandsladung, v5-r04.26) | 0 | 1 | +3/2 | ja |
| | ⅓ | 7 | +1/2 | ja |
| | ⅔ | 7 | −1/2 | ja |
| | 1 | 1 | −3/2 | ja |
| Q(e₇) auf 𝕆 (zum Vergleich) | 0, ⅓, ⅔, 1 | 1, 3, 3, 1 | +3/2, +1/2, −1/2, −3/2 | ja |

  Mit KGK statt G: dasselbe Muster mit umgekehrten Vorzeichen (Q_\*: q = 0 {−3/2, −1/2}, ⅓/⅔ {±1/2}, 1 {+3/2, +1/2}). **gerechnet** (Wolfram stimmt für Q_\*, Q^R_{e₈}, Q(e₈)_𝕊).
- Felder U_k und Ströme K_a (H295, δ = π/12, Lage N und G) liegen bei Q_\* und Q^R_{e₈} vollständig auf den farbigen Sektoren q = ⅓ und ⅔, zu je ¼ auf jeder der Zellen (q, g) mit q ∈ {⅓, ⅔}, g = ±½ (also beide G-Vorzeichen in jedem Q-Sektor); bei Q(e₈)_𝕊 zu ½ auf (⅓, +½) und ½ auf (⅔, −½). Kein Anteil auf dem Kern, keiner auf q = 0, 1. **gerechnet**
- σ: Mit I_ph = s_ph·2G und I_alg = s_alg·2G: gleiche Vorzeichen (s, s): (N) σ = +1 (1344 von 1344), (G) σ = −1 (336 von 336); gemischt: (N) −1, (G) +1 (alle Fälle). Auf einer Zelle mit G = i·g (g = ±½) ist das äußere i = sign(g)·2G; die Konjugation bildet Zelle (q, g) auf (1−q, −g) ab (G, L, R reell), also s ↦ −s. Bei Q_\* ist auf den Richtungen s nur auf den neutralen Sektoren fest (q = 0: g = −½, q = 1: g = +½; bei Q^R_{e₈} umgekehrt), auf q = ⅓, ⅔ tragen beide Vorzeichen. **gerechnet**
- Turm-Hebung G_{e₇} (𝕆₀) → 𝕊: Regel 1 (buchstabenweise: L_𝕆(x) → diag(L_𝕆(x), R_𝕆(x)), R_𝕆(x) → diag(R_𝕆(x), −R_𝕆(x)) = S-Multiplikation von (x, 0)): Ĝ = −½L_𝕊(e₇) − R_𝕊(e₇), ‖[Ĝ, G]‖ = 2√5 (vertauscht nicht); ½ + (i/3)Ĝ hat das Spektrum 0 (1), ⅓ (7), ⅔ (7), 1 (1), Abstand zu Bestandsladungen ≥ 0,94 (kleinster zu Q^R_{e₇}), ist keine Bestandsladung. Regel 2 (diagonal diag(G_{e₇}, G_{e₇})): ½ + (i/3)Ĝ = diag(Q₈, Q₈) = Q^L_{e₇} (Abstand 5·10⁻¹⁶, Wolfram 0), aber ‖[Ĝ, G]‖ = 3 und ‖[Q^L_{e₇}, G]‖ = 1. Regel 3 (Kontrollfall L↔R in der zweiten Hälfte): ‖[Ĝ, G]‖ = 2√3, keine Bestandsladung. Verflechter-Fortsetzung mit u = e₇ auf 𝕊 (x = e₁…e₆): Lösungsdimension 2 (voller Raum), keine antisymmetrische Lösung, im Ansatz {L, R} nicht lösbar (Rest 8). **gerechnet**

## Teil D: Tabelle Weg × (Ladung vertauscht mit G? | G je Sektor festes Vielfaches von i? | Phase und Flavor-i auf demselben Sektor? | gemischte Paarung ausgeschlossen durch? | gesetzt oder hergeleitet)

Kein Urteil. „Zelle“ = gemeinsamer Eigenraum (q, g) von Q und G.

| Weg | [Q, G] = 0? | G je Sektor ein festes Vielfaches von i? | Phase und Flavor-i auf demselben Sektor? | gemischte Paarung ausgeschlossen durch? | gesetzt / hergeleitet |
|---|---|---|---|---|---|
| (1) Q(e₇) auf 𝕆 mit G_{e₇} (H406, hier A5) | ja (Rest 0) | ja: q = 0, ⅓, ⅔, 1 ↔ +3i/2, +i/2, −i/2, −3i/2 | – (auf 𝕆 keine Felder U_k, keine Kantenströme im Bestand) | – | hergeleitet (Schur auf dem Fock-Raum); Reihenfolge der Partner (xu/ux) ↔ Vorzeichen i → −i gesetzt/offen |
| (2) Q_\* = Q^L_{e₈} auf 𝕊 | ja (3·10⁻¹⁶) | nein: jeder Sektor trägt beide Vorzeichen von g (q = 0, 1: Kern und eine Richtungsrichtung mit entgegengesetztem Vorzeichen; q = ⅓, ⅔: 3 × +½, 3 × −½) | Felder und Ströme liegen auf q = ⅓, ⅔ (je ¼ auf (q, ±½)); beide Vorzeichen von g im selben Q-Sektor | nicht durch Q ausgeschlossen: innerhalb eines Q-Sektors gibt es beide Zellen g = ±½ | Ladung gesetzt (r13.1 rückwärts, Typ L); G hergeleitet (H345) |
| (3) Q^R_{e₈} auf 𝕊 | ja | nein (wie (2); q = 0: +3/2, +1/2; q = 1: −3/2, −1/2) | wie (2) | wie (2) | Typ R gesetzt (r65.4: kein Kriterium trennt L, R) |
| (4) Q^L_u, Q^R_u, u = e₇, e₁₅ und 20 Zufallsachsen in Im H_n | nein (‖[Q,G]‖ = 1 bzw. 2; nur u = ±e₈) | nicht definiert (kein gemeinsamer Eigenraum) | nicht definiert | nicht definiert | Achse gesetzt (CT-003) |
| (5) Kopienladungen ψ^kQ(e₇)_𝕊ψ^{−k} (H140), Q(e₇)_𝕊 | nein (2√5/3; mit KGK √11/3) | nicht definiert | nicht definiert | nicht definiert | H140: Kopien vertauschen nicht |
| (6) Q(e₈)_𝕊 = ½ + (i/3)G (H334) | ja (identisch) | ja: q = 0, ⅓, ⅔, 1 ↔ +3/2, +1/2, −1/2, −3/2 | Felder und Ströme zu ½ auf (⅓, +½) und ½ auf (⅔, −½): Phase und Flavor-i auf jeweils einer Zelle, konjugierte Zellen für die Konjugierten | nicht ausgeschlossen: Konjugation bildet (⅓, +½) auf (⅔, −½) ab (s ↦ −s) | Identität exakt; **keine Bestandsladung** (Spektrum 1, 7, 7, 1 statt 2, 6, 6, 2; v5-r04.26) |
| (7) Turm-Hebung Regel 1 (S-Multiplikation von (e₇, 0)) | nein (2√5); ½ + (i/3)Ĝ keine Bestandsladung (Abstand ≥ 0,94) | nicht definiert | nicht definiert | – | formale Regel; Verflechter-Fortsetzung auf 𝕊 mit u = e₇ hat keine antisymmetrische Lösung |
| (8) Turm-Hebung Regel 2 (diagonal) | nein (3); ½ + (i/3)Ĝ = Q^L_{e₇} (Bestandsladung), aber ‖[Q^L_{e₇}, G]‖ = 1 | nicht definiert | nicht definiert | – | Regel gesetzt (Wahl der Hebung) |
| (9) σ bei Zellenwechsel (C4) | – | – | gleiche Zelle (s, s): σ = ℓ (N: +1, G: −1; alle Fälle); konjugierte Zelle (s, −s): σ = −ℓ | nur durch die Forderung gleicher Zelle (ℂ-lineares Wörterbuch, S8) | gesetzt (H295); durch Q nicht erzwungen, da Q-Sektoren beide Zellen enthalten |

## Grenzen
- „Sektor“ in der Rechnung: Eigenraum des Ladungsoperators auf ℂ⊗𝕊 mit dem äußeren i; die Zuordnung „äußeres i = sign(g)·2G auf der Zelle (q, g)“ wird nur über die Pruefgleichung von H295 mit I = ±2G getestet (reelle Operatoren auf 𝕊); eine Projektion der Felder auf eine einzelne Zelle als komplexer Vektor ändert die Prüfgleichung (Produkte verlassen die Zelle) und wurde nicht als eigener σ-Test gerechnet.
- Die Turm-Hebung ist durch die drei explizit angegebenen Regeln abgedeckt; weitere Hebungen (z. B. mit anderem Automorphismus der zweiten Hälfte) wurden nicht erschöpft.
- 20 Zufallsachsen sind Stichproben; die Ausnahme u = ±e₈ ist in Python exakt, in Wolfram für e₇, e₈, e₁₅ exakt.
- Wolfram: die Zeilen zu den Sektoren von G_{e₇} auf 𝕆 stammen aus einem Wiederholungslauf (erster Lauf mit falsch konjugierter Basis, siehe Kopf von `k635b_out.txt`); P₃ wurde ebenfalls einmal falsch konjugiert gebaut und wiederholt.
