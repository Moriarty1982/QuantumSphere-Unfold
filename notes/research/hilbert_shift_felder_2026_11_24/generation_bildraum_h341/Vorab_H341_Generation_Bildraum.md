# Vorab-Notiz H341 (k568): Gibt es eine Abbildung zwischen dem Kopien-Wörterbuch und dem Familien-Wörterbuch, und folgt daraus S1?

Stand 02.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Autor 02.12.2026, 07:05 MEZ: „vorzeichen wieder
anfangen“. Gewählte Lesart: Der Strang „Vorzeichen von δ_CP“ wird an der Weggabel aus H327 wieder aufgenommen, und zwar bei Option 2
(„die Wörterbücher verbinden“), der einzigen dort noch nicht gerechneten Stelle, an der S1 fallen könnte. Option 3 (Term c·G als Setzung)
ist eine Entscheidung des Autors, keine Rechnung. Bezug: OP4 (Vorzeichen von δ_CP), OP3 (Generationen im Dixon-Wörterbuch). Nummern H341 und
k568 gegen `main` und den offenen Zweig geprüft (frei).

## Vorwissen geprüft
- **H125 (k252):** Familien-su(2) aus r14.4 (R₇, R₈, R₁₅): [R₇, R₈] = −2R₁₅ auf dem Leptonblock H_n = span(1, e₇, e₈, e₁₅), +2R₁₅ auf dem
  farbigen Block. Mit S1 (CP entsteht in beiden Sektoren gleich aus der Familienstruktur) und J_CKM > 0: sin δ_PMNS < 0. Grenze dort: nur
  zwei Generationen (Dublett).
- **H325 (k552):** Zeit-Einheit I = R(e₈); Phase der Richtungsfelder −θ/2 bezüglich I; mit ℂ-linearem Wörterbuch sin δ_CP < 0.
- **H326 (k553):** Σ = T₇T₈T₁₅; Familie dreht längs des Flusses mit −2 (Leptonblock) und +1 (farbig). **Benannte Lücke:** „Zwischen den
  beiden Wörterbüchern gibt es im Bestand keine Abbildung“ (drei Richtungen gegen Familien-Dublett).
- **H327 (k554):** Richtung des Flusses ⇔ Orientierung der Tiefe; Weggabel Option 2 = diese Frage.
- **H328 (k555):** R(e_c) mit farbigem e_c bildet den Leptonblock auf genau drei Bildräume V₁, V₂, V₃ ab; Summe = farbiger Block. Offen:
  „drei Bildräume = drei Farben?“. **H335/H336:** Quark-Felder liegen in den Bildräumen V_c (Ladung Q_* = ½ + (i/6)J_c); V_c·V_c ⊂
  Leptonblock, V_c·V_c′ ⊂ V_c″.
- **H293/H295/H300:** Generationen der Leptonen = drei orthonormale Richtungen n_k (Lage (N) ohne Gerade, Datenzweig; Lage (G) Gerade);
  U_k = Θ^k U₀ mit Θ = ψ∘g, ψ = Phase e^(2πi/3) auf den Richtungen, g Oktonion-Automorphismus der Ordnung 3 (in (N): e₁→e₂→e₄, e₃→e₆→−e₅,
  e₇ fest). In (N) trägt ℂ⁷ ein zweites Tripel und den Einzelzustand e₇ (H300, „Bedeutung offen“).
- **H128, H162:** e₇ ist die Ladungsrichtung, e₈ die Verdopplungseinheit.
- Suche nach „Bildraum“ zusammen mit „Generation“, „quaternionische Gerade“, „Familie“ und „Kopie“: kein Vorbefund, der Generationsindex und
  Bildraum-Index gleichsetzt.

## Frage, genauer
Das Kopien-Wörterbuch (Mischung, Register) trägt die Generationen als drei Richtungen n_k mit Phase. Das Familien-Wörterbuch (H125) trägt
die Familie als su(2) der Rechtswirkung auf zwei Blöcken. Gesucht ist eine Abbildung, die mit beiden Strukturen verträglich ist:
**Vermutung: Generation k des Kopien-Wörterbuchs = Bildraum V_k des Familien-Wörterbuchs** (jede Generation ist ein Familien-Dublett, g
vertauscht mit der Familie und permutiert die Bildräume, die Brannen-Phase ist die Familien-Drehung um die 8-Achse). Danach: Folgt unter
dieser Abbildung das relative Vorzeichen Leptonen gegen Quarks (S1)?

## Aufbau (k568 Python, k568b Wolfram exakt)
Objekte wie k552/k553/k555: 𝕊, L, R, G, S(θ), C, Blöcke, Bildräume V_c = H_n·e_c; dazu g und ψ wie k517.
- **Teil A (Lage der Generationsfelder).** Für alle geordneten, vorzeichenbehafteten Tripel orthonormaler Oktonion-Einheiten in Lage (N)
  (1344) und (G) (336): In welchem Block und welchem Bildraum liegen U_k(φ) = cos φ·n_k + sin φ·n_k e₈? Zahl der Fälle mit genau einer
  Generation je Bildraum; Zahl der Fälle, die e₇ (Leptonblock) enthalten.
- **Teil B (g, ψ, Θ gegen die Familie).** Vertauscht g mit R₇, R₈, R₁₅? Permutiert g die Bildräume zyklisch? Wirkung von ψ und Θ auf
  span(R₇, R₈, R₁₅) je Block (Drehwinkel um die 8-Achse). Gibt es unter den Vorzeichen-Permutations-Automorphismen von 𝕊 einen, der die
  Familien-Achsen zyklisch vertauscht (Generationswechsel als Drehung des Tripletts)?
- **Teil C (Brannen-Phase als Familien-Drehung).** Ist U_k(φ) = exp(c·φ·R₈)·n_k mit festem c in allen drei Bildräumen, und welches Vorzeichen
  hat c·λ (λ aus [R₇, R₈] = λR₁₅ auf dem Block, in dem U_k liegt)? Dasselbe für den Kern (1, e₈) im Leptonblock.
- **Teil D (S1).** Unter der Abbildung: Auf welchem Block liegt die Größe, aus der das Kopien-Wörterbuch die CP-Phase der Leptonen liest
  (Richtungsfelder), und auf welchem liegen die Quark-Felder (H335)? Haben beide Blöcke entgegengesetztes λ? Gegenprobe: Welche zwei Größen
  des Kopien-Wörterbuchs trennt das Blockvorzeichen Σ von H125 tatsächlich?
- **Teil E (Bericht, kein Kriterium).** Zerlegung des farbigen Blocks unter Familie × ⟨g⟩ (Vielfachheiten); Lage des zweiten Tripels und von
  e₇ aus H300 in dieser Zerlegung.

## Entscheidungskriterien (fest)
- **K1 (Abbildung existiert):** In Lage (N) gibt es Tripel mit genau einer Generation je Bildraum, g vertauscht mit der Familien-su(2) (Rest
  ≤ 10⁻¹²) und permutiert die drei Bildräume zyklisch. Scheitert das, gibt es die vermutete Abbildung nicht.
- **K2 (Phase = Familien-Drehung):** U_k(φ) = exp(c·φ·R₈)·n_k mit demselben c für k = 0, 1, 2, und c·λ hat in allen drei Bildräumen dasselbe
  Vorzeichen.
- **K3 (S1 folgt):** Die CP-tragende Größe der Leptonen und die Quark-Felder liegen unter der Abbildung auf Blöcken mit entgegengesetztem λ.
- **Urteil:** *trägt*, wenn K1, K2 und K3 erfüllt sind (dann wäre S1 keine eigene Setzung mehr). *Trägt teilweise*, wenn K1 und K2 erfüllt
  sind und K3 nicht: Dann gibt es die Abbildung, aber sie liefert S1 nicht; die Ergebnis-Notiz sagt, was das Blockvorzeichen von H125 im
  Kopien-Wörterbuch stattdessen trennt. *Widerlegt*, wenn K1 oder K2 scheitert.

## Was nicht blind ist
Vor dieser Notiz auf Papier überlegt: g lässt e₇ und e₈ fest und vertauscht deshalb mit R₇, R₈, R₁₅; die Bildräume sind die Geraden
span(e_c, e_c e₇, e_c e₈, e_c e₁₅), und e₁, e₂, e₄ liegen in drei verschiedenen. Auf den Richtungen ist G = −½R₈, also ist die Phase eine
Drehung mit R₈. ψ = S(4π/3) dreht die Familie mit −2·4π/3 und +1·4π/3, beides −2π/3 modulo 2π. Die Richtungsfelder der Leptonen liegen im
farbigen Block, wie die Quark-Felder. **Erwartung: trägt teilweise** (K1 und K2 ja; K3 nein: Das Blockvorzeichen trennt im
Kopien-Wörterbuch Kern und Richtungen, nicht Leptonen und Quarks).
**Blind** sind: die Abzählung in Teil A, die Suche nach einem Automorphismus in Teil B, die Vorzeichen in Teil C, die Zerlegung in Teil E.

## Folge, vorab festgelegt
Register und die Vorhersage von H125 (sin δ_PMNS < 0, Frist 31.12.2035) bleiben unverändert, bei jedem Ausgang. Trägt die Abbildung S1
nicht, wird offen gesagt, ob die zwei Stützen für sin δ < 0 (H125, H325) in **einem** Wörterbuch nebeneinander bestehen können oder nur in
zwei verschiedenen. Keine Companion-Runde ohne Entscheidung des Autors. Nach H324 bis H327 (viermal „trägt teilweise“) enthält die
Ergebnis-Notiz die Fortsetzung der Bilanz der Setzungen.
