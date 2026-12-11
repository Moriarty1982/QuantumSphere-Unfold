# Vorab H569 (k839): Folgt die Stärke λ = ⅔ der Strom-Kopplung (Z4) aus einer Normierungsregel des Bestands, ohne die Anteils-Lesart?

**Datum:** 11.12.2026, vor der Rechnung festgeschrieben. **Anlass:** Auftrag des Autors (Setzungen minimieren), Karte „Z4 testen (H569)“.
**Modell:** Hypothese, Kriterien, Urteil Claude Fable 5.2; Rechnung und Gegenprobe Claude Sonnet (Subagent). **OP-Bezug:** OP4.
**Seed-Bezug:** Z4 (λ = ⅔, Klasse B der Ordnung nach Art: Wert = Kehrwert der Rahmenkonstante, gesetzt ist die Anteils-Lesart). Bei „trägt“ fiele Z4
(6 → 5 Zahlen); sonst Zahl gleich.

## Vorwissen geprüft
- **H254** (`k2_spinorfeld_h254`): Einzelkante P₀₁ = −i·√2·tan x, das ist √2·o₂ der Kopie 2. Der Faktor √2 ist derselbe wie in der Brannen-Form
  √m_k ∝ 1 + √2·o_k (meine Lesart, dort nicht so benannt).
- **H255** (`rahmen_vorzeichen_h255`): duale Rahmenbasis als allgemeine Regel verworfen (auf N̂ 55σ); Knotenkopie F3, κ = 2√(2/3) sin x; „2/3 nicht aus Rahmen“.
- **H258** (`kopien_freiheitsgrad_h258`): äquivariante Kopplung P = λ·L(o − o_Baum), je Zuordnung eindimensional; Normierung ‖L u‖ = 2 gesetzt, damit
  κ = 2√6 sin(x/2) = 1,53 κ*, θ₁₃ +7,8σ. „Der Rahmenfaktor 2/3 ist die Normierung von L, eine Kopplungskonstante; ohne eine Wirkung mit fester Normierung bleibt er gesetzt.“
- **H261** (`staerke_anteil_h261`): straffer Rahmen Σ w_k w_kᵀ = (3/2)·𝟙; Anteils-Lesart (Massen sehen o_k, Ströme c_k = ⅔ o_k) gesetzt, „nicht hergeleitet“;
  κ = 4√(2/3) sin(x/2); θ₁₃ −1,22σ, θ₁₂ +0,07σ, θ₂₃ +1,44σ.
- **H264, H293** (`woerterbuch_g2_h264`, `lage_generationen_h293`): Kantenströme als Kommutatoren, [u_a, u_b] = 2 u_c + Kernteil; Prüfgleichung
  [σY_e, σY_f] = λ·c·σ·(2G)·Y_g lösbar mit λ = 2 (Y_ab = ½[U_a, U_b]). Das ist eine nichtlineare Relation und legt eine Normierung der Ströme fest.
- **H379** (`zwei_drittel_h379`): λ = d/N; prüft die Anteils-Lesart nicht. **H451** (`versatz_kraft_h451`): Versatz-Lesart folgt aus Z4 und S3.
- **H496, H498–H500** (`strom_massenterm_h498`, `erzeuger_x_h499`, `additive_kopplung_h500`): ρ² = 1 − κ²/3; P = i[X, C₀] in erster Ordnung, X eindeutig
  senkrecht zum Kommutanten, ‖X‖² = 7,5466·10⁻³ am Registerpunkt, X = α(b·L) + β{n̂·L, b·L}, kein Strom; Linearität und κ gesetzt.
- Seed-Liste: Z4 „rückwärts +0,74σ“. Bestandsaufnahme vom 11.12.2026 (`seed_minimum_2026_12_11`), Befund 6: die Asymmetrie Masse gegen Strom ist nie getestet.
- Kein Vorbefund, der die Normierungsregeln unten nebeneinander stellt.

## Aufbau
Modell und Zahlen aus `abhaengigkeiten_modellgroessen_k525/k525_modell.py` (`full_model`, E1, E2, Zuordnung Z01, a = −a₀ − x/2). Dort ist
κ = λ·2√6·sin(x/2), also κ = λ·2·‖Δo‖ mit Δo = o(δ_Baum − x) − o(δ_Baum), ‖Δo‖ = √6 sin(x/2). L_k = i(E_ab − E_ba) ist der Kantenstrom gegenüber Ort k
(Frobenius-Norm √2, [L_a, L_b] = i ε_abc L_c bis auf Vorzeichenkonvention).
Jede Regel legt fest, mit welchem Gewicht die Kopie k auf ihrer Kante steht; daraus folgt ein exaktes λ_R := κ_R/(2√6 sin(x/2)).

| Regel | Wortlaut | Fundstelle | Hand-Erwartung λ_R (nicht blind) |
|---|---|---|---|
| R0 | Anteils-Lesart: P = √2·Σ c_k L_k mit c = ⅔ Δo (Kontrolle, Register) | H261 | ⅔ |
| R1 | Knotenkopie ohne Anteil: P = √2·Σ Δo_k L_k | H255, H258 | 1 |
| R2 | Lie-normierte Ströme mit dem Überlapp: P = Σ Δo_k L_k | H264 (Ströme als Algebra) | 1/√2 |
| R3 | Prüfgleichungs-Normierung: ein Strom der Norm 1 in den Sedenionen entspricht 2 L_k (weil λ = 2); P = Σ Δo_k·2L_k | H293 | √2 |
| R4 | Gleiche Größe wie die Massenverschiebung: ‖P‖_F = ‖C(δ_Baum − x) − C(δ_Baum)‖_F | keine (neue Regel, nur Vergleich) | 1/√2 |
| R5 | Frobenius-normierte Ströme: P = Σ Δo_k L_k/√2 | keine (Vergleich) | ½ |
| R2a, R3a, R5a | R2, R3, R5 mit Anteil c statt Überlapp | Vergleich | 0,471; 0,943; ⅓ |

Rechnung (k839, Python; k839b Wolfram exakt):
- **T1 (exakt, nicht blind):** λ_R für alle Regeln symbolisch in x; Richtung von P unter jeder Regel gleich der Registerrichtung (cos = 1). Zerlegung
  von R0: zeigen, dass ⅔·√2 = (Rahmen ⅔)·(Brannen √2) ist, und ob √2 exakt der Faktor aus √m_k ∝ 1 + √2 o_k ist.
- **T2 (blind):** volles Modell (`full_model`, Massenfit je λ neu) für jedes λ_R: sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ_CP mit Abstand in σ (σ wie in H261/k478).
  Dazu rückwärts: das λ, das θ₁₃ trifft, und das 1σ- und 2σ-Intervall für λ aus θ₁₃ und θ₁₂ zusammen. Meine Überschlagserwartung für R2/R4 (λ = 1/√2): θ₁₃ etwa +3,7σ.
- **T3 (blind):** Drehungsform (H498): X(λ) = ad(C₀)⁻¹P in erster Ordnung in x, X = x·X₁(λ). Für λ ∈ {⅓, 0,471, ½, ⅔, 1/√2, 0,943, 1, √2}: ‖X₁‖_F, die
  Koeffizienten α/x, β/x aus H499 und der Drehwinkel (größter Eigenwert von X₁). Geprüft wird, ob einer dieser Werte bei einem λ exakt in der vorab
  festen Menge S = {½, 1/√2, 1, √2, 3/2, √3, 2, 3} liegt (symbolisch gleich, nicht nur numerisch nah).

## Frame und Versatz
Rechen-Frame: Materie-Frame M (Massenmatrizen der Leptonen, Im-Sektor). Alle Größen sind Matrizen im Generationenraum im selben Frame, keine Übertragung
zwischen Frames, die Maske (H45) wird nicht gebraucht. Invariant unter unitärer Konjugation: Frobenius-Normen, Kommutator-Relationen. Der Versatz x = φ ist
die gemessene Zahl Z3; die Zuordnung Z01 (B4, t = 0) und S3 werden wie im Register benutzt.

## Hypothese und Kriterien
**H569:** Es gibt eine Normierungsregel mit Fundstelle im Bestand, die die Anteils-Lesart nicht benutzt und exakt λ = ⅔ gibt.

- **trägt:** Eine der Regeln R1–R3 (Fundstelle im Bestand, ohne Anteil) gibt exakt λ_R = ⅔, oder T3 zeigt, dass genau λ = ⅔ (und kein anderes der acht λ)
  einen Wert in S exakt trifft und dieser Wert eine Fundstelle im Bestand hat (zum Beispiel Drehwinkel = x).
- **trägt teilweise:** λ = ⅔ entsteht exakt nur aus einer Regel ohne Fundstelle (R4, R5) oder aus T3 ohne Fundstelle, oder T3 trifft S bei ⅔ und zugleich bei
  einem anderen λ (keine Auszeichnung). Dann ist Z4 umbenannt, nicht hergeleitet.
- **widerlegt:** Keine Regel außer R0 gibt exakt ⅔, und T3 zeichnet ⅔ nicht aus.
- Zusatz zu T2 (kein eigenes Urteil): Liegt eine Bestandsregel R1–R3 mit λ_R ≠ ⅔ in allen drei Winkeln innerhalb 2σ, wird das als offene Alternative
  vermerkt; liegt keine innerhalb 2σ, ist ⅔ unter den geprüften Regeln rückwärts ausgezeichnet (keine Herleitung).

**Erwartung (offen gesagt):** widerlegt. T1 steht nach Handrechnung fest (R1 = 1, R2 = R4 = 1/√2, R3 = √2); blind sind die σ-Abstände in T2 und T3.

## Folge
Bei „trägt“: Z4 fällt, Runde nach Auftrag vom 05.12.2026, Streichung beim Autor. Bei „trägt teilweise“ oder „widerlegt“: Z4 bleibt Klasse B, die
Anteils-Lesart bleibt gesetzt; festgehalten wird, was ⅔ von den Nachbarregeln trennt (σ) und woraus der Faktor √2 besteht. Register v5.13.0 bleibt unverändert.
Werkzeuge: Python (Modell k525), Wolfram exakt (Normen, λ_R, X₁). Qiskit und HDL nicht einschlägig.
