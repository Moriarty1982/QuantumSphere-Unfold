# Ergebnis H450 (k680): Folgt das Bit B1 (Ebene) aus Z5 (Wörterbuch H263)?

**Datum:** 2026-12-05. **Vorab:** `Vorab_H450.md` (Commit f7eba153, unverändert). **Urteilsvorschlag nach der Regel der Vorab-Notiz: trägt teilweise**
(K1–K4 erfüllt, K5 nicht). Das endgültige Urteil schreibt der Autor. Python (k680) und Wolfram (k680b) stimmen.

## Befund (mit Zahlen)
- **Konvention (Vorprüfung):** Die Basis e₁, e₂ der k471/k475-Maschinerie ist die Basis E₁, E₂ von k525 (Rest 4·10⁻¹⁶), K₁ = j₀₂, K₂/√2 = E₁; Winkel a mit
  P = κ(cos a·E₁ + sin a·E₂) und `ganti` sind dieselbe Größe (Rundreise exakt). Z01 gibt −31,1338° bei x = φ = 0,0395773407 (H263).
- **A (K1 erfüllt, aber anders als in der Vorab-Notiz vermutet):** Für alle 12 Zuordnungen der Kopien-S₃ (H258) ist der Projektor auf das Dublett in G_anti
  **exakt gleich** dem Projektor auf span{E₁, E₂} (Rest ≤ 8·10⁻¹⁶; Wolfram: Pd − PE = 0 symbolisch, 12 von 12). Der Rest, also der Umlauf, ist aber nur in
  **6 von 12** die Vorzeichen-Darstellung; in den anderen **6 ist er die triviale Darstellung**. Punkt 1 der Hypothese („Umlauf = Vorzeichen-Darstellung“) stimmt
  also nur zur Hälfte; für „Ebene = Dublett“ ist das ohne Belang. Wörtlich genommen (reine Permutationsmatrizen, A → PAPᵀ) gilt die Gleichsetzung **nicht**: Der
  Vorzeichen-Vektor ist dann j₀₁ + j₁₂ − j₀₂ (nicht der Umlauf j₀₁ + j₁₂ + j₀₂ der Rechnung), ‖P_Dub − P_Ebene‖_F = 4/3. Grund: T hat Vorzeichen; nur 2 von 6 reinen
  Permutationen erhalten die Familie C(ρ, ·) = {T, T², −T, −T²}. Die Orts-S₃ der Zuordnungen wirkt durch vorzeichenbehaftete Permutationen (6 mit, 6 ohne K).
- **B (K2 erfüllt):** Σₖ Δoₖ(x) = 0 exakt für jedes x (Wolfram: 0 symbolisch; Python max. 7·10⁻¹⁶ über 16 Werte inkl. x = φ), ebenso Σ oₖ(d) = 0 für jedes d. Δo liegt
  also im Dublett, ‖Δo‖² = 6 sin²(x/2) (exakt). Das Schur-Argument wird nicht gebraucht; es gäbe es nur in 6 von 12 Zuordnungen (dort hat G_anti keine triviale
  Komponente, der Singulett-Eingang wird vernichtet), in den anderen 6 wäre Singulett → Umlauf erlaubt, hat hier aber keinen Eingang.
- **C (K3 erfüllt):** Alle 12 äquivarianten Kopplungen (je Dimension 1, Normierung ‖L u‖ = 2) sind umlauffrei: Umlauf-Anteil ≤ 2·10⁻¹⁴ (Python), 0 symbolisch (Wolfram).
  Stärke κ(Δo) = 2√6·sin(x/2) = 0,096938 für alle gleich (mit Anteil 2/3: 4√(2/3)·sin(x/2) = 0,064625, wie k525). Lage exakt a = k·30° ± x/2 (Wolfram, symbolischer Test
  c₁ + i c₂ = κ e^{ia} für alle 12). Bei x = φ, mod 180°: +58,8662, −31,1338, −1,1338, +88,8662, −61,1338, +28,8662 (Vorzeichen −x/2) und
  +1,1338, −88,8662, −58,8662, +31,1338, +61,1338, −28,8662 (Vorzeichen +x/2); Geraden in erster Ordnung 0, ±30, ±60, 90°.
- **D (a ≡ 0):** **Keine** der 12 Zuordnungen gibt a ≡ 0 (mod 180°) exakt, denn die Lage ist immer k·30° ± x/2 mit x ≠ 0. Zwei Zuordnungen haben die Gerade 0° in erster
  Ordnung: **Z02** (a = −x/2 = −1,1338°) und **Z06** (a = +x/2). Gleiche Stärke wie k525 `plane=False` (Verhältnis 1,000000), Richtung weicht um 1,1338° ab (cos = 0,99980421).
  Mischung (σ gegen Daten): `plane=False` θ₁₂ +2,46σ (sin² 0,31935), θ₁₃ +0,79σ, θ₂₃ +1,39σ, δ_CP 91,08°; Z02 θ₁₂ +2,37σ (0,31874), θ₁₃ +0,76σ, δ 91,47°; Z06 θ₁₂ +2,56σ
  (0,31996), θ₁₃ +0,81σ, δ 90,69°. Mit umgekehrtem globalem Vorzeichen (s = −1): θ₁₃ −26σ, also ausgeschlossen. Die Kontrolle `full_model(a0 = 0, edge = ∓1)` gibt dieselben
  Zahlen wie Z02/Z06 aus der k475-Maschinerie (0,31874 / 0,31996; Übereinstimmung auf Rundung). „Ebene aus“ (a = 0 exakt, 2,46σ) ist kein Wert einer äquivarianten Kopplung;
  die nächsten sind Z02/Z06 bei ∓x/2 (2,37σ/2,56σ), beide in der Verwerfungszone von H347.
- **E (Kontrolle erfüllt):** `full_model` mit a₀ = 30°, edge = −1 gibt P = κ(cos a·E₁ + sin a·E₂), a = −31,13380729°, κ = 0,06462531, gleich P(H263, Z01) = (2/3)·L(Δo) mit
  ‖ΔP‖_F = 2,4·10⁻¹⁶ (Kriterium 10⁻¹⁰). Auch die Mischung stimmt: sin²θ₁₂ 0,30404559, sin²θ₂₃ 0,49448760, sin²θ₁₃ 0,02179667, δ_CP 101,51064° in beiden Maschinerien (Differenz ≤ 10⁻¹⁵,
  2,4·10⁻¹³°).

## Kriterien
| Nr. | Urteil | Zahl |
|---|---|---|
| K1 Ebene = Dublett exakt | **erfüllt** (12 von 12 Zuordnungen; wörtliche Permutations-Konjugation nicht, siehe oben) | Rest ≤ 8·10⁻¹⁶, Wolfram 0 |
| K2 Δo im Dublett für alle x | **erfüllt** (erster Zweig; zweiter Zweig nur in 6 von 12) | Σ Δoₖ = 0 exakt |
| K3 alle 12 umlauffrei | **erfüllt** | ≤ 2·10⁻¹⁴, Wolfram 0 |
| K4 unter Z5 kein a ≡ 0; Kontrolle E | **erfüllt** | Z01: −31,1338° bzw. 148,8662° ≡ −31,1338°, Abstand zu 0° 31,13°; E: 2,4·10⁻¹⁶ |
| K5 Δo-Kopplung ohne weiteren ungezählten Eintrag | **nicht erfüllt** | siehe unten |

**K5 (Textprüfung H261/H263/Seed-Liste):** Die Kopplung an Δo = o(π/6 − x) − o(π/6) („Versatz-Lesart“, Abzug des Baums) steht in H261 als eine von zwei Lesarten
(Versatz, Kraft), die denselben Faktor 2/3 und in führender Ordnung dieselbe Stärke 2√(2/3)·x geben, sich aber in der Lage unterscheiden (Z01: Versatz −31,13°, Kraft −32,27°).
H261 führt V1 (Versatz Z01) als „nicht blind“; H258 (C5) zeigt, dass die Kopplung an das ganze o statt Δo die Mischung zerstört. In der Seed-Liste nennt Z4 nur die
Anteils-Lesart (λ = ⅔, H261/H379), Z5 nur a₀ = 30° (H263, „Kante gegenüber Ort k“), S3 den Baum π/6 mit gemeinsamem Versatz. **Keine Zeile trägt „P koppelt an Δo
(Baum-Abzug, Versatz- statt Kraft-Lesart)“.** Diese Lesart ist also benannt, aber nicht gezählt; sie ersetzt B1 (Regel „trägt teilweise“).

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet (nicht blind, durch Schur und Rechnung vorab festgelegt):** Dublett = Ebene (K1) und Umlauf-Freiheit der Dublett-Kopplungen (K3) folgen aus der Darstellungstheorie:
  jede äquivariante Abbildung vom Kopien-Dublett landet im Dublett von G_anti. Σ Δoₖ = 0 (K2) ist eine Identität. Die Lage k·30° ± x/2 ist exakt (Wolfram).
- **Blind/neu:** die Zerlegung 6 + 6 (Vorzeichen/trivial), dass das Dublett in beiden Fällen gleich der k525-Ebene ist, und die Zuordnung „Ebene aus“ → Z02/Z06 mit ihren σ-Werten.
- **Gesetzt (bleibt):** H263-Wörterbuch (Z5) samt globalem Vorzeichen; Anteils-Lesart λ = ⅔ (Z4); die Lesart „Kopplung an Δo statt Kraft/ganzes o“ (Baum-Abzug), die Einzelkopie-Normierung.
- **Nachträglich:** Z01 = W2Δ aus H254 bleibt nachträglich/nicht blind (H263).
- **Nicht blind:** K1, K2, K3 stehen vor der Rechnung durch Schur fest. Ihre Erfüllung ist eine **Bereinigung der Buchführung** (B1 „Ebene“ ist kein eigener Wahlschritt, sobald Z5/H258
  gilt), keine neue Herleitung. K4 folgt aus H263 (a = −30° − x/2).

## Auffälligkeiten
- Der Umlauf der Rechnung (j₀₁ + j₁₂ + j₀₂) ist nur dann die Vorzeichen-Darstellung, wenn die Orts-S₃ die Zuordnungen mit Vorzeichen und gegebenenfalls K benutzt; reine Permutationsmatrizen
  geben den Vorzeichen-Vektor j₀₁ + j₁₂ − j₀₂ und ein anderes Dublett (siehe A).
- Die Hälfte der Zuordnungen (6 von 12) hat den Umlauf als triviale Darstellung. Das ändert K1 und K3 nicht.
- Der k525-Schalter `plane=False` (a = 0 exakt) ist kein Wert einer S₃-äquivarianten Kopplung; Z02/Z06 liegen bei ∓x/2.

## Seed-Liste (Vorschlag, Urteil beim Autor)
**Zahl gleich** (7 Zahlen, 1 Bit, 9 Setzungen nach der Streichung von B2 am 05.12.2026): kein Eintrag fällt weg, B1 wird durch die benannte Lesart ersetzt
(„Kopplung der Störung an Δo = o_Vakuum − o_Baum in der S₃-äquivarianten Kopplung, Kopien-Freiheitsgrad H258, Versatz- statt Kraft-Lesart“); Umbenennen zählt nach der Regel nicht.
Die Aussage „Ebene ist von (θ₁₂, θ₁₃) verlangt (ohne Ebene 2,48 σ)“ bleibt richtig und wird zu: „Ebene folgt aus der äquivarianten Δo-Kopplung unter Z5; ‚Ebene aus‘ ist unter ihr
nicht realisierbar (nächste Z02/Z06: 2,37σ/2,56σ)“. Würde der Autor die Δo-Lesart als Folge von S3 (Baum + Versatz) werten, wäre das Urteil „trägt“ und B1 entfiele
(7 Zahlen, 0 Bits, 9 Setzungen); das tut diese Notiz nicht, weil Kraft- und Versatz-Lesart verschiedene Lagen geben (H261) und der Baum-Abzug in H258 als Hypothese eingeführt wurde.

## Werkzeuge und Grenzen
Python (k680, importiert k475 und k525), Wolfram exakt (k680b; Auswertung über den MCP-Evaluator, `wolframscript` fehlt im Container). Qiskit und HDL nicht einschlägig.
Grenze: geprüft sind nur die 12 Zuordnungen mit je eindimensionaler Kopplung des H258-Rahmens und das Wörterbuch „Kante gegenüber Ort k“; andere Lesarten (Kraft) wurden hier nicht neu gerechnet.
