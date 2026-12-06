# Ergebnis H497 · Die Begründung von Z2 (Frame-Tausch J_B, H386) trägt für die volle Matrix M = C + P nicht

Datum 06.12.2026. Vorab `Vorab_H497.md` (Commit ae4f154, vor der Rechnung, unverändert). Rechnung `k728_z2_volle_matrix_h497.py` mit Ausgabe `k728_out.txt`
(Python, sympy exakt, mpmath mit 40 Stellen, numpy), Gegenprobe `k728b_gegenprobe.wl` mit Ausgabe `k728b_out.txt` (Wolfram Language über den
Wolfram-Evaluator, Ausgabe von Hand übertragen), Fundstellen `k728_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung,
Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent.

## Urteil: widerlegt (als Begründung von Z2 für die volle Matrix)
Der Bestand gibt kein Wörterbuch für die volle Massenmatrix M = C + P auf der Algebra-Seite (K2, K4). Die Vorab-Regel sah nur ein Wörterbuch vor. Bei
mehreren Kandidaten treffen dem Wortlaut nach zwei Klauseln zugleich zu: „trägt teilweise“ über D1 (Form (i) mit einer in K4 benannten Wahl) und
„widerlegt“ über D2 (Form (ii) beziehungsweise (iii)). Das wird hier offen gesagt. Entschieden ist „widerlegt“, aus diesem Grund: D1 gibt die Form (i) nur
per Konstruktion. D1 liest den Kern aus den Eigenwerten von ganz M und ist damit die Lesart (L) aus H496 selbst, kein Grund für sie. Die Zuordnung, die die
vorhandenen Teile des Bestands zusammensetzt (D2: Kern aus C nach H471, H379, H380 und H300, P als Kantenströme σ·Y_ab in den Richtungen nach H264, H293,
H295), gibt für den Kern die Form (ii) (ρ = 1) und für Kern plus Ströme die Form (iii): Die Ströme liegen ganz in den Richtungen, haben unter J_B keine
feste Parität, und ihr Anteil W ist für keine Lage a fest unter J_B. D4 (J_B als komplexe Konjugation von M) lässt Spektrum und K exakt fest und gibt keine
Bedingung an (ρ, κ). K3 zählt nach der Vorab-Regel nicht („Wahl nötig“) und wird nur berichtet.

## Befunde
Kontrolle K0 bestanden (Python und Wolfram gleich). Eingaben aus k525: φ = 0,0395773407, λ = 2/3, a₀ = 30°, κ = 0,064625308748, Lage a = −a₀ − φ/2 = −31,13380729°.

| Teil | Befund | Status |
|---|---|---|
| K0 | Exakt (sympy, Reste 0): L8² + 1 = 0, J_B = L8·C mit J_B² = 1, symmetrisch, Kernblock [[0, 1], [1, 0]]; charakteristisches Polynom (λ − 1)⁸(λ + 1)⁸, also 8 gegen 8; Spur J_B = 0 auf Kern, Richtungen und ganz 𝕊 (Kern 1 gegen 1, Richtungen 7 gegen 7); Kern invariant (Leck 0); J_B G J_B⁻¹ + G = 0 (Gegenprobe J_B G J_B⁻¹ − G: Rest 4√2); {J_B, L8} = 0; J_B u(θ, n) = u(−θ − π/2, n). Spuren: Spur(C) = 3, Spur(P) = 0, Spur(CP) = 0, Spur(P²) = κ²s², Spur(M²) = 3 + 3ρ² + κ² (mit s² = 1), wie H496 K1. E₁, E₂ gleich den Matrizen aus k525 (1,1·10⁻¹⁶). | gerechnet, exakt, Wolfram gleich |
| K1 | Die Ströme Y_ab = ½[U_a, U_b] liegen ganz in den Richtungen: Kernanteil 0 (auch für das symmetrische Produkt ½{U_a, U_b}), in Lage (N) und (G), bei δ = π/12 (exakt) und bei δ = π/12 − φ (40 Stellen). Y_ab = u(2πc/3 + 2δ, n_a n_b) (Rest 3,2·10⁻¹⁷³ bzw. 4,6·10⁻⁴¹), J_B Y_ab = u(−θ_c − π/2, m_c) (Rest 3,2·10⁻¹⁷³ bzw. 5,7·10⁻⁴¹); Fixstrahl von J_B bei θ = −π/4 (mod π). Keine feste Parität. Anteil J_B = +1 bei δ = π/12: Y₀₁ 0,5, Y₁₂ 0,0669872981, Y₀₂ 0,9330127019 (die U_k: 0,75, 0,75, 0); bei δ = π/12 − φ: Y₀₁ 0,4211755317, Y₁₂ 0,1118142601, Y₀₂ 0,9670102082. Phasen θ_c = 30°, 150°, 270° (δ = π/12) bzw. 25,4648°, 145,4648°, 265,4648°. Erwartung (a) „ganz in den Richtungen“ (nicht blind) eingetroffen. | gerechnet, exakt, Wolfram gleich (Lage (N), δ = π/12) |
| K2 D4 | Operator-Lesart: J_B wirkt auf M als komplexe Konjugation (z ↦ −i·z̄ auf den Koeffizienten). Eigenwerte von M und conj(M) gleich (max. Differenz 0), also Spektrum und K für jedes (ρ, κ) J_B-invariant: keine Bedingung. conj(C(ρ, δ)) = C(ρ, −δ), conj(P) = −P (Rest 0): M fest nur bei sin δ = 0 und P = 0; das gemessene δ_e = 132,64° ist nicht fest (CP-Verletzung). | gerechnet, exakt |
| K2 D1 | Kern aus den Eigenwerten von ganz M: a_K = √3, b_K = √(3ρ² + κ²). Strikt fest (β = 0) ⇔ a_K = b_K ⇔ 3 = 3ρ² + κ² (Form (i)). Bei ρ = 0,9993036858: Rest 0; bei ρ = 1: Rest 2,905·10⁻⁶ (Wolfram: 2,9050735·10⁻⁶; bei ρ² = 1 − κ²/3: 0 auf 64 Stellen). Dieselbe Bedingung wie K_M = ⅔ (H379/H380) und schon in der Zuordnung „Kern = Eigenwerte von M“ enthalten. Bis auf Phase exp(β L8) ist die Kernbedingung für jedes ρ erfüllt (Rest 0, Cauchy-Schwarz): leer. | gerechnet, exakt, Wolfram gleich |
| K2 D2 | Kern aus C allein, tan κ_Kern = ρ, plus Richtungsanteil W = σ·ν·κ·√2·Σ p_ab Y_ab. Kern strikt fest ⇔ ρ = 1 (Form (ii)). W ist in keiner Lage, bei keinem δ, a, ν fest: strikter Rest von W 8,19·10⁻³ bis 9,01·10⁻³ (ν = 1) bzw. 1,02·10⁻³ bis 1,13·10⁻³ (ν = 1/(2√2)); Rest bis auf Phase (Richtungen allein) 4,18·10⁻³ bzw. 5,22·10⁻⁴ (= ν²κ²). Mit gemeinsamer Phase für Kern und W liegt das Minimum über ρ ∈ [0,2; 3] (Raster 2·10⁻⁴) bei 4,92·10⁻³ (δ = π/12) bzw. 5,33·10⁻³ (δ = π/12 − φ) am Rasterrand ρ = 3; strikt bei ρ = 1 mit 8,19·10⁻³ bzw. 8,85·10⁻³. Keine Nullstelle mit κ ≠ 0: Form (iii). Analytisch: Die θ_c unterscheiden sich um 120° (mod 180°: 60°), also ist W höchstens fest, wenn nur ein w_c ≠ 0 ist; p(a) senkrecht zu (1, 1, 1) hat nie nur einen Eintrag ≠ 0, der zweitkleinste |p_c| ist über a mindestens 0,288675. | gerechnet, exakt/numerisch, Wolfram gleich für die vier (N)-Fälle |
| K2 D3 | Richtungsanteil ohne Stromphase (θ_c = 0): bis auf Phase fest mit β = π/4. Eine gemeinsame Phase für Kern und Richtungen verlangt dann κ_Kern = 0, also ρ = 0 (Rest 0), unphysikalisch; bei ρ = 0,9993 bleibt der Rest 8,34·10⁻³. | gerechnet |
| K3 | Quartik V = α\|z\|⁴ + β⟨z, Cz⟩² (β > 0, H386 B2) braucht eine Fortsetzung auf P; der Bestand legt keine fest (Wahl). V1 (P nicht im Potential): Minimum bei ρ = 1 (Form (ii)), Abstand zu (i) +6,963·10⁻⁴. V3 (Kern aus ganz M): Form (i) per Konstruktion. V2 (C auch auf W): ⟨Ψ, CΨ⟩ = 3 − 3ρ² + ν²κ²Q mit Q = Σ 2p_c² cos 2θ_c = −0,4965 (δ = π/12 − φ, a_Soll; −0,5 bei δ = π/12), also 3ρ² = 3 + ν²κ²Q; ρ_min zwischen den beiden: 0,99965 (ν = 1; 0,9996519 bis 0,9996563, Abstand zu (i) +3,48·10⁻⁴ bis +3,53·10⁻⁴) und 0,99996 (ν = 1/(2√2); Abstand zu (i) +6,53·10⁻⁴). Form (i) bräuchte ν²Q = −1; vorhanden −0,49 bis −0,50 (ν = 1) bzw. −0,062 (ν = 1/(2√2)). Wolfram: Q = −0,496479815072, ρ_min = 0,999654354688. Kontrolle der Minimierung (Kernwinkel): tan = 0,999654474, analytisch gleich. Die Schranke 10⁻⁹ der Vorab-Notiz wird von V2 verfehlt, V1 und V3 sind per Konstruktion. | gerechnet, Wolfram gleich für Q und ρ_min; K3 zählt nicht |
| K4 | Wahlen: W1 Wörterbuch M ↦ Ψ (Bestand gibt keins; (W-K) nur für ρ = 1, (W-C) ohne P, (W-S) nur Kommutator-Lesart); W2 Stärke (Frobenius-Norm κ gegen Lie-Homomorphismus λ = 2, ν = 0,353553; H261 „Massen sehen den Überlapp, Ströme den Anteil“ ist selbst gesetzt); W3 Stromphase (Feld am Baum oder bei δ = π/12 − φ; H293 T7: Rest sin 6φ = 0,2352); W4 Vorzeichen σ, s, Lage (N) gegen (G); W5 strikt gegen bis auf Phase (H386 A2); W6 welche Teile fest sein müssen (Kern allein → (ii), Kern + W → (iii), Kern aus ganz M → (i) per Konstruktion); W7 Zuordnung Kernwinkel ↔ Matrix gilt für Eigenwerte, nicht für C und P getrennt; W8 Fortsetzung der Quartik; W9 Lage a, Zuordnung j_ab ↔ Y_ab, B4. | Wahlen gelistet |
| Fundstellen | Kein Fund beantwortet die Frage: 342 Dateien nennen J_B, keine verbindet J_B mit den Kantenströmen oder mit P; keine Fundstelle bildet M = C + P auf die Algebra-Seite ab (`k728_fundstellen.md`). | gelesen |

## Was das heißt
1. **H386 begründet K = ⅔ für den Kernzustand, also die ungestörte Form.** Die Störung P trägt der Tausch nicht mit: Die Ströme liegen ganz in den
   Richtungen, haben keine feste J_B-Parität, und ihr Anteil W ist für keine Lage a fest. Die Zuordnung aus den vorhandenen Teilen des Bestands gibt für den
   Kern ρ = 1 und für Kern plus Ströme keine Lösung mit κ ≠ 0.
2. **Die Lesart „Z2 für die volle Matrix“ aus H496 bleibt eine Lesart (gesetzt).** Sie ist nicht falsch gerechnet und wird von den Daten verlangt (bei ρ = 1
   mit P verfehlen die Massen die Messung, H495 und H496); es fehlt ihr ein Grund aus H386. D1 reproduziert sie nur, weil es sie voraussetzt.
3. **Nebenbefund:** Mit frei zugelassener Phase ist die Kernbedingung leer (Cauchy-Schwarz, Rest 0 für jedes ρ). Z2 steckt in „der Kernzustand ist J_B-fest
   ohne Phase“ (S1/T1, wie H386 A2). Das ist keine neue Setzung, nur bestätigt.
4. **Offen benannt:** Der Bestand hat keine Regel, wie die Massenmatrix des vollen Modells (mit P) auf der Algebra-Seite steht. P ist als Strom definiert
   (H261: „Massen sehen den Überlapp, Ströme den Anteil“, gesetzt), wird im vollen Modell aber additiv in die Massenmatrix der geladenen Leptonen gesetzt.
5. OP3 (Bezug aus der Vorab-Notiz: Koide und Leptonmassen, Z2) bleibt offen und wird nicht als geschlossen dargestellt. Das Register bleibt unverändert, ebenso
   das Vorzeichen β > 0 (gesetzt). Eine Empfehlung, den Strang anzuhalten, wird nicht ausgesprochen.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): K0; K1 (die Ströme liegen ganz in den Richtungen, Y_ab = u(2πc/3 + 2δ, n_a n_b), J_B u(θ, n) = u(−θ − π/2, n), keine feste Parität);
  D2 ohne Lösung mit κ ≠ 0; D4 spektrumserhaltend.
- Gesetzt: die Lesart (L) (= D1); die Wahlen W1 bis W9 aus K4.
- Nur umbenannt: D1 = (L).
- Nicht blind: K0 und die Erwartung (a) zu K1 (eingetroffen). Blind: K2 bis K4.
- Die Kandidaten D1 bis D4, ν und V1 bis V3 stammen vom kleinen Modell, nicht aus dem Bestand.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Der Test konnte keinen Eintrag senken und hat es nicht getan. Die Anmerkung zu Z2 aus H496
(„für die volle Matrix nur gelesen“) bleibt bestehen und wird bestätigt. Die Tabelle der Einträge bleibt unverändert.

## Grenzen
- Die Wolfram-Ausgabe `k728b_out.txt` ist von Hand aus einem Aufruf des Evaluators übertragen (Zeilenumbrüche und Exponentenformat vereinfacht, „0. 10^-30“
  bedeutet Null im 30-Stellen-Rechnen). Warnungen: Symbol::undefined2 (nicht lokalisierte Namen) und General::messages.
- Die Gegenprobe deckt (G), D3, D4 und die V2-Minimierung nicht ab; dort gilt nur die Python-Rechnung.
- Die „exakten“ Reste 3,2·10⁻¹⁷³ in K1 am Baum sind N[…, 40] von Ausdrücken, die symbolisch null sind, kein echter Rest.
- Das Raster-Minimum der D2-Phasenvariante liegt am Rand ρ = 3; belegt ist nur, dass es im Raster keine Nullstelle gibt.
- Korrigiert vor dem Endlauf: toter Code und ein unnötiger Bedingungsausdruck in der Tripel-Definition; ein Vorzeichenfehler im D3-Text (die gemeinsame
  Phase führt auf κ_Kern = 0, nicht π/2); siehe `k728_fundstellen.md`.
- Die Fundstellen sind eine Textprüfung (nur gelesen). Die Aussagen zu D1 bis D4, ν und V1 bis V3 beziehen sich auf die vom kleinen Modell gewählten
  Kandidaten, nicht auf eine Zuordnung des Bestands.

## Mögliche nächste Frage (nicht gerechnet)
Gibt es im Bestand eine Regel, die P in die Massenmatrix bringt (Strom → Massenterm), und legt sie fest, ob der Kern aus C oder aus M gelesen wird?
Alternativ: Gilt die Koide-Bedingung für die Neutrinos (Re-Sektor) im vollen Modell ebenfalls für die volle Matrix?
