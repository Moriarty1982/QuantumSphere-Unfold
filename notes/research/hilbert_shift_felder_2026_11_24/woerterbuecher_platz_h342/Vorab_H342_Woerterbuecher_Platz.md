# Vorab-Notiz H342 (k569): Haben Kopien-Wörterbuch der Mischung und Dixon-Wörterbuch in 𝕊 zugleich Platz?

Stand 02.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Weggabel 2 aus H341; Autor 02.12.2026, 07:18 MEZ:
„verfolge 2. weiter“. Bezug: OP3 (Träger für drei Generationen), OP4. Nummern H342 und k569 gegen `main` und den offenen Zweig geprüft (frei).

## Vorwissen geprüft
- **H341 (k568):** Farbiger Block = (Familien-Dublett) × (drei Generationen); Generation der Mischung = Bildraum aus H328; der
  Generationswechsel g vertauscht mit der Familie; nachträglich: g liegt im Stabilisator von e₇ in G₂ (su(3)_c des Dixon-Wörterbuchs).
- **H140 (k323), H141 (k324):** Drittes Bild im Bestand: Generation = Oktonion-Kopie C_k (Phase 0°, 120°, 240°). Je Kopie eine volle
  Dixon-Generation mit Ladung Q_k (Spektrum 0, ⅓³, ⅔³, 1); die su(3) ist für alle drei Kopien dieselbe; Φ: C₀ ⊕ C₁₂₀ ⊕ C₂₄₀ → ℂ⊗𝕊 hat
  Kokern e₈ und einen Kern der Dimension 9 (24 Zustände in 16 Dimensionen). **H340:** gemeinsame Farbsinguletts = span{e₀, e₇, e₈, e₁₅};
  ⟨ν_a|ν_b⟩ = ¼.
- **H293/H295/H300:** Die Prüfgleichung der Mischung verlangt drei orthonormale Richtungen (600/600); Datenzweig = Lage (N); Bahn U_k = Θ^k U₀
  mit Θ = ψ∘g; H247 ist dieselbe Bahn mit g = 1 (ein Feld, drei Kopien).
- **K28** (`v4_8_0_r03_r12/llm/Trennung_Farbe_Generation.md`): 𝕊 = (1,1) ⊕ (1,sgn) ⊕ (7,2) unter G₂ × S₃. **r13:** Weg A (Sedenionen) trägt
  unter Q_* zwei Generationen; ψ ist dort eine Phase, kein Generationsschritt. **r19:** Kommutant der Eich- und Lorentzgruppe auf einer
  Generation ist ℂ⁶; kein Generations-Qubit.
- **Erkundung vom 16.11.** (`op3_dixon_copies_2026_11_16`): Auf n Dixon-Kopien ist der Kopienanteil des Kommutanten M_n(ℂ), die Eichgruppe
  wirkt auf dem Kopienindex trivial; drei Generationen mit positiven Massen brauchen vier Kopien (HS(8), Triplett + Singulett). „Die Kopien
  müssen vorher da sein.“
- **H328, H335/H336:** Quark-Felder liegen in den Bildräumen V_c.
- Suche nach „Farbe“ zusammen mit „Richtungsfeld“, „Prüfgleichung“, „Generationswechsel“: kein Vorbefund, der die Dixon-Ladung und Farbe der
  Mischungsfelder ausrechnet oder einen Kommutanten von Familie und Generationswechsel bestimmt.

## Frage, genauer
Die Mischung (H293 bis H300) braucht drei orthonormale Richtungsfelder mit einem Generationswechsel g. Das Dixon-Wörterbuch (H125, H140,
H328 bis H338) braucht eine Farb-su(3), unter der Leptonen Singuletts und Quarks Tripletts sind. **Können beide in 𝕊 (bzw. ℂ⊗𝕊) zugleich
gelten?** Das heißt: Gibt es eine su(3), unter der die drei Generationsfelder der Mischung farblos sind und die mit dem Generationswechsel
verträglich ist?

## Aufbau (k569 Python, k569b Wolfram exakt)
Objekte wie k567/k568: 𝕊, G₂ als Derivationen von 𝕆 (auf beide Hälften fortgesetzt), su(3)_f = Stabilisator der Achse e_f in G₂, Kopien C_k,
Ladungen Q_k = ½ − (i/6)L(u_k) − (i/3)R(u_k), Familie R₇, R₈, R₁₅, g und ψ.
- **Teil A (Abzählen, Kontrolle).** Rang von span(C₀, C₁₂₀, C₂₄₀) getrennt nach Leptonblock und farbigem Block; Dimension des Kerns.
- **Teil B (Dixon-Lesung der Mischungsfelder).** Für die Generationsfelder U_k der Lage (N) (Richtungen e₁, e₂, e₄, Phasen des Baums und
  des Registerpunkts): Farb-Casimir unter su(3)_7, Erwartungswert und Streuung der Ladungen Q_j, Anteil am Farbsingulett. Dasselbe für die
  Bahn mit g = 1 auf der Ladungsrichtung (U_k = ψ^k u(δ, e₇)).
- **Teil C (farblose Richtungen).** Für jede der sieben su(3)_f (f = 1 … 7): Dimension des Singulettraums in 𝕊 und Zahl der orthonormalen
  Richtungsfelder u(φ, n), die darin liegen. Prüfgleichung (H293, eigene Fassung aus k552) für drei Felder im Singulettraum, falls es drei
  gibt.
- **Teil D (Kommutant).** Auf dem farbigen Block (reell 12): die Algebra aller reellen Matrizen, die mit R₇, R₈, R₁₅ und mit g vertauschen;
  Dimension, schiefer Teil (kompakte Lie-Algebra), deren Rang und Killing-Zerlegung. Enthält sie eine su(3)? Dasselbe auf ganz 𝕊 und, als
  Gegenstück, der Kommutant von su(3)_7 und Familie (Platz für einen Generationsindex neben Farbe).
- **Teil E (Bericht, kein Kriterium).** Was der Turm laut Bestand bietet (Erkundung vom 16.11.: vier Dixon-Kopien, HS(8)); welche
  Befunde seit H125 an welchem Wörterbuch hängen.

## Entscheidungskriterien (fest)
- **K1 (Platz mit der Farbe aus G₂):** Es gibt eine Achse f, sodass die drei Generationsfelder der Mischung (drei orthonormale Richtungen,
  Lage (N) oder (G)) unter su(3)_f Singuletts sind.
- **K2 (Platz für irgendeine Farbe):** Der Kommutant von Familie und Generationswechsel auf dem farbigen Block enthält eine su(3).
- **K3 (Gegenstück):** Der Kommutant von su(3)_7 und Familie auf 𝕊 enthält einen Operator der Ordnung 3 mit drei verschiedenen Eigenräumen
  auf den Farbsinguletts oder einen dreidimensionalen Vielfachheitsraum (Platz für drei Generationen neben der Farbe).
- **Urteil:** *trägt*, wenn K1 erfüllt ist. *Trägt teilweise*, wenn K1 scheitert, aber K2 oder K3 erfüllt ist (dann gibt es Platz mit
  einer anderen Zuordnung; die Notiz benennt sie). *Widerlegt*, wenn K1, K2 und K3 scheitern: In 𝕊 schließen sich die zwei Wörterbücher
  aus, und die Ergebnis-Notiz sagt, welche Befunde an welchem hängen.

## Was nicht blind ist
Vor dieser Notiz überlegt: Eine su(3) in G₂ ist der Stabilisator einer Achse und zerlegt Im 𝕆 in 1 + 3 + 3̄; sie lässt also höchstens eine
Richtung fest. Drei orthonormale farblose Richtungen gibt es dann nicht, **K1 scheitert voraussichtlich**. Der farbige Block ist ℍ³ mit
zyklischem g; der Kommutant von Rechts-ℍ und g ist ℍ ⊗ ℝ[ℤ₃] = ℍ ⊕ M₂(ℂ) mit kompaktem Teil sp(1) ⊕ u(2), ohne su(3): **K2 scheitert
voraussichtlich**. Zu K3 keine Erwartung auf Papier außer r19 (kein Generations-Qubit im Dixon-Träger). **Erwartung: widerlegt.**
**Blind** sind: die Ladungen und der Casimir der Mischungsfelder (Teil B), die Dimensionen und Lie-Typen in Teil D als Rechnung, K3.

## Folge, vorab festgelegt
Register v5.8.0 und alle festgeschriebenen Vorhersagen (H125, H227, H333) bleiben unverändert, bei jedem Ausgang. Die Zahlen der Mischung
hängen am Matrixmodell k525, nicht an der Lage in 𝕊; betroffen wäre die Deutung (welcher Block was ist), nicht eine Registerzeile. Bei
„widerlegt“ wird dem Autor als Weggabel vorgelegt, welches Wörterbuch in 𝕊 gelten soll und was aus dem anderen wird. Keine Companion-Runde
ohne Entscheidung des Autors.
