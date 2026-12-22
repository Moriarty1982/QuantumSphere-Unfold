# Vorab-Notiz H637: Hängen die drei HC-Klassen −1, 0, +1 mit den genau drei Kopien zusammen?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Idee des Autors vom 22.12.2026: „könnte es sein, dass es drei
Teilchengenerationen gibt, weil wir 3 s-Klassen haben? … der HC erzeugt doch drei verschiedene Klassen −1, 0, 1, vielleicht gibt
es genau deswegen nur drei Kopien. Also dass die Klasse irgendwie da mit rein spielt.“
Nummern: H637, k912 (gegen main bd776a1 und offene Zweige geprüft, keine offen), Runde voraussichtlich v5-r154.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur
lesend); Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** überwiegend nicht blind. Die Sätze S1 bis S7 unten stehen aus einer Handrechnung vor dieser Notiz
fest; die Rechnung prüft sie nach. Nicht blind sind damit die Kriterien a, b1, b2, b3 und die Struktur hinter c. Bekannt aus H138
sind N₄ = 3, N₅ = 15 = 9 + 6 und N₆ ≥ 207 (davon ≥ 79 oktonionisch, 128 nicht alternativ), o₆ ≥ 5 ohne oktonionisches Mitglied
und die 18 Winkel zwischen den Kopien von HS(6); die Formel aus S6 ist nach dem Aufstellen von Hand dagegen gehalten worden
(207 ≤ 255, 79 ≤ 81, 128 ≤ 174, o₆ = 5, 18 von 18 Winkeln, keine weiteren). Vom Dateianfang und Dateiende von `k321_out_n6.txt`
sind einzelne Richtungen gesehen, aber nicht gegen die Vorhersage gehalten. Blind sind: die Zugehörigkeit jeder einzelnen der
207 Richtungen zur vorhergesagten Menge und ihre Verteilung auf die Klassen (c3), die neue Suche (c4), die Stufe HS(7), die nie
gerechnet wurde, und die Nachrechnung der Handrechnung mit exakten Strukturkonstanten (c1, c2).

**Angehaltener Strang:** „Lage der Generationen“ (H298–H300) ist angehalten. Dieser Test betrifft die Herkunft der Zahl drei
(H138) auf Wunsch des Autors, nicht die Lage.

## Frage

Der HC unterscheidet drei Klassen (−1, 0, +1). In den Sedenionen gibt es genau drei Kopien (H138). Gibt es genau deshalb drei
Kopien? Geprüft wird in zwei Stärken:

- **(W) schwach:** Die Klasse spielt mit hinein. Die drei Kopien tragen die drei Klassen je einmal, und die Bedingung „Kopie“
  lässt sich in der HC-Größe s schreiben.
- **(S) stark:** Die Zahl drei folgt aus den drei Klassen: aus dem HC selbst (ein Dreier-Schritt) oder aus den Klassen allein.

Dazu die Gegenprobe im Turm: HS(5) hat 15 Kopien. Eine Beschreibung über Klassen muss dort und auf HS(6) richtig zählen.

## Vorwissen geprüft

- **Klassen.** „s-Klasse“ ist kein Begriff des Bestands. Gemeint ist die Sektorregel T3 (`wiki/Gesamtbild.md`):
  s = z₁² + z₂² + z₃², Materie s > 0, Dual s < 0, Licht s = 0.
- **HC-Schritt.** Im Bestand hat er zwei Ausgänge (H345, H359; H579: Φ_g(ρ) = ½(ρ + gρg)). Einen Nullausgang gibt es nur in der
  Erkundung `notes/research/hc_photonik_2026_12_01/` (Dreifach-Auslese Plus, Minus, Null aus s′ = 4p_E − n + 2i(p₊ − p₋); der
  Bezugseingang legt Achse und Plus-Vorzeichen fest; J_B: z ↦ i z̄ sendet s auf −s̄ und erhält Im s).
- **H144:** Signatur Quarks 0, Leptonen ±½ trennt Teilchenarten, nicht Generationen. Materie und Dual trennt die Sektorgröße nur
  bis auf die Dualitätsphase; „Licht oder nicht“ ist die einzige invariante Aussage.
- **H138** (`…/generationszahl_h138/`): Abschluss von O_v, v = (t₁, t₂), ist Im((t₁ + i t₂)³) = 0, drei Geraden 0°, 60°, 120°.
  HS(5): 15 exakt (9 oktonionisch = Produkte a ⊗ b, 6 nicht alternativ). HS(6): ≥ 207 (Suche nicht gesättigt), ≥ 79 oktonionisch
  (27 Produkte und mindestens 52 weitere). Vorhersage 3^(n−3) widerlegt. H139: die imaginären Elemente der nicht alternativen
  Kopien sind Nullteiler.
- **Kopien-ℤ₃ im Bestand:** H237 (drei G₂-Kopien, Feldgleichung wählt nicht), H241 (k₁ + k₂ + k₃ ≡ 0 mod 3), H247 (Kopienschritt
  erzeugt ℤ₆), H300 (τ = ψ∘g, Ordnung 3), H339 (vierte Generation widerlegt, die Drei sitzt in der Kubik), H477 (ℍ → 𝕆 und
  𝕆 → 𝕊 je genau drei), H571 (Kopienschritte mit Kernladung −3 und 0), H576 (nur k ↦ −k tauscht 60° und 120°), H593.
- **HC gegen Kopien:** H391 (Restgruppe der J_B-Quartik πℤ, Kopiengruppe 2πℤ/3, Schnitt nur ±1), H392 (auf dem Kernblock D4 aus
  Fluss und Spiegelungen C, J_B; die Kopien-ℤ₃ wirkt dort nur als ±1). Teil b2 ist damit im Kern bekannt.
- **Generation je Frame-Abbildung:** `notes/research/op3_frame_map_generations_2026_11_15/` trägt nicht; r38 (dieselben drei
  Plätze nicht Frames und Generationen zugleich); r51 (T-Abbildung z ↦ iz, Zeitumkehr z ↦ z̄, J_B = R∘T).
- **H166c:** τ ist m = 0, e und μ sind m = ∓1 (Umlaufzahl der Brannen-Form).
- **Seed-Liste:** P3 „Kopie = Generation“ gesetzt (ungezählte Prämisse); B4 Zuordnung Generation → Kopie.
- **Kein Fund:** Keine Bestandsstelle sagt „drei Kopien, weil drei Klassen“. Die Idee steht nicht in den zurückgestellten Ideen
  und nicht in der Fragenliste F1–F20. Die multikomplexe Form der Richtungsalgebra (S6) und die Zahl 255 stehen nirgends.
- **Nicht durchsucht:** `paper/`, `analysis/`, `tools/`, ältere Companion-Schichten vor v5.

## Aufbau (gesetzt)

**Algebra.** Cayley–Dickson wie k321 und k253: (a, b)(c, d) = (ac − d̄ b, da + b c̄). A_n hat Dimension 2ⁿ und m = 2^(n−3)
Oktonionen-Blöcke; G₂ wirkt blockweise. e_{8j+i} ist die Einheit i im Block j.

**Kopie (wie H138).** O_v = span{1} ⊕ Im 𝕆 ⊗ v mit einem Einheitsvektor v ∈ ℝ^m, gezählt als Gerade (±v). Abgeschlossen heißt
Unteralgebra; oktonionisch heißt alternativ und normmultiplikativ. Nicht gezählt werden G₂-feste Unteralgebren des Kerns
span{e_{8j}} (ab HS(6) ist der Kern selbst achtdimensional).

**Richtungsalgebra.** Für senkrechte Einheiten p, q ∈ Im 𝕆 ist (p ⊗ v)(q ⊗ w) = (pq) ⊗ M_n(v, w) mit einer bilinearen
Abbildung M_n auf ℝ^m. Abgelesen wird sie aus der Multiplikationstabelle: M_n(f_j, f_k) ist der Koeffizientenvektor von
e_{8j+1} · e_{8k+2} auf den e_{8l+3} (geteilt durch das Vorzeichen von e₁e₂ auf e₃). O_v ist genau dann abgeschlossen, wenn
M_n(v, v) = λ v.

**HC-Größe einer Richtung in 𝕊.** v = (t₁, t₂) = (cos θ, sin θ), z = t₁ + i t₂, s = z² = e^{2iθ}. Wörterbuch: untere Hälfte
≙ E, obere Hälfte ≙ B, wie z = E + iB in r51 und in der Photonik-Erkundung. Geprüft wird, dass R8, C16 und J_B auf den
Richtungen als z ↦ iz, z ↦ z̄ und z ↦ ±i z̄ wirken.

**Klassen, zwei Bezüge (beide vorab).** Die Klasse hängt an der Bezugsachse (Dualitätsphase, H144).
- **K-Re, Bezug Blockachse:** sgn Re s. Das ist die Sektorregel T3 und der Wortlaut des Autors (+1 Materie, −1 Dual, 0 Licht).
- **K-Im, Bezug HC-Achse:** sgn Im s. Die Eigengeraden von J_B auf den Richtungen liegen bei 45° und 135°; mit dieser Achse als
  Bezug ist die Auslese Re(e^{−2i·45°} s) = Im s. Der nichtselektive HC-Schritt Φ(ρ) = ½(ρ + J_B ρ J_B) löscht Re s und lässt
  Im s stehen; Im s ist die Bilanz p₊ − p₋ seiner zwei Ausgänge (bis auf das Vorzeichen der Benennung).
- Schwelle: Betrag unter 10⁻⁹ zählt als 0.

**HC-Buchstaben.** J_B = L8·C16, X = R8·C16, J_L = L8⁻¹R8, C16 = diag(1⁸, −1⁸), L8, R8 (Konstruktion wie k840). Die Uhr
G = −L8/2 − R8 ist kein HC-Buchstabe und läuft nur als Vergleich mit.

**Multikomplexe Zahlen.** ℂ_k = ℝ[i₁, …, i_k] mit i_a² = −1, alle vertauschend, Dimension 2^k, k = n − 3. Der Blockindex j
hat die Bits b_a(j); f_j ≙ ∏ i_a^(b_a(j)) (höchstes Bit = jüngste Verdopplung). * konjugiert alle Einheiten. Idempotente
Komponenten für σ ∈ {±1}^(k−1): α_σ(v) = Σ_j v_j · i^(b₁(j)) · ∏_{a≥2} (σ_a i)^(b_a(j)) ∈ ℂ. R = 2^(k−1) = 2^(n−4) ist die Zahl
der Komponenten, r die Zahl der Komponenten ≠ 0.

## Sätze der Handrechnung (nicht blind, werden nachgerechnet)

- **S1.** M₄(z, w) = conj(zw). Abschluss ⇔ z̄² ∝ z ⇔ z³ reell (H138).
- **S2.** Für alle Richtungen von 𝕊 gilt s(M(v, w)) = conj(s(v) s(w)). O_v ist abgeschlossen ⇔ s̄² = s ⇔ s ∈ {1, ω, ω̄}
  (ω = e^{2πi/3}). In x = Re s allein: x ↦ 2x² − 1 hat die festen Punkte x = 1 (eine Kopie) und x = −½ (zwei Kopien).
  Die Abbildung s ↦ s̄² hat auf ganz ℂ vier feste Punkte: 0, 1, ω, ω̄.
- **S3.** Kopien bei 0°, 60°, 120°: s = 1, ω, ω̄. K-Re: (+, −, −). K-Im: (0, +, −). Für eine beliebige Bezugsachse θ_ref tragen
  die drei Kopien die drei Klassen genau dann je einmal, wenn θ_ref ≡ 15° (mod 30°); die HC-Achse 45° gehört dazu, die
  Blockachse 0° nicht.
- **S4.** Die HC-Buchstaben wirken auf dem Richtungskreis als θ ↦ θ ± 90° (R8, L8), θ ↦ −θ (C16), θ ↦ 90° − θ (J_B, X, als
  Gerade) und als −1 (J_L): eine Gruppe der Ordnung 8 (D₄), auf Geraden die Vierergruppe. Nur C16 bildet die Kopienmenge auf
  sich ab (0° fest, 60° ↔ 120°). R8, L8, J_B, X bilden jede Kopie auf eine Gegen-Kopie ab (s³ = −1; 30°, 90°, 150°). Kein
  Element hat Ordnung 3. Die Uhr dreht die Richtungen um −t/2; t = 2π/3 ist der Dreier-Schritt.
- **S5.** Das Produkt zweier Elemente der Kopien j und k (senkrechte p, q) liegt in der Kopie −(j + k) mod 3 (H241 in dieser
  Sprache). Die Klassen der Kopien rechnen damit wie ℤ₃, nicht wie Vorzeichen.
- **S6 (Turm).** e_{8j+1} · e_{8k+2} = (−1)^(Zahl der Bits in j ODER k) · e_{8(j XOR k)+3} für alle j, k und alle n ≥ 3. Das
  heißt M_n(𝒵, 𝒲) = (𝒵𝒲)* in ℂ_(n−3), in Komponenten α_σ(M(v, w)) = conj(α_σ(v) α_σ(w)). Abschluss ⇔ conj(α_σ)² = λ α_σ für
  alle σ ⇔ α_σ ∈ λ·{0, 1, ω, ω̄}. **Zahl der Kopien N_n = 4^R − 1 mit R = 2^(n−4): 3, 15, 255, 65 535.** Oktonionisch ⇔ keine
  Komponente ist null: 3^R = 3, 9, 81, 6561. Für |v| = 1 ist λ² = R/r. **HS(6): r = 4: 81 (λ = 1); r = 3: 108 (λ = 2/√3);
  r = 2: 54 (λ = √2); r = 1: 12 (λ = 2); zusammen 255, davon 174 nicht alternativ.**
- **S7.** HS(6): größte Menge paarweise senkrechter Kopien 5 (vier mit demselben Träger aus drei Komponenten, eine auf der
  vierten), keine davon oktonionisch; zwei oktonionische Kopien sind nie senkrecht. Zwischen Kopien treten genau die 18 Winkel
  aus `k321_out_n6.txt` auf.

## Frame und Werkzeuge (Frame-Werkzeug-Matrix)

Reine Algebra im festen Blockrahmen der Verdopplung; keine Frame-Abbildung, keine Messwerte. Die Klassen sind nicht invariant
unter der Dualitätsphase (H144); gewertet werden nur die zwei vorab genannten Bezüge. Invariant ist „Komponente null oder
nicht“. Hauptrechnung Python: ganzzahlige Strukturkonstanten, exakte Prüfung der Kopien in ℚ(√3) (sympy), numpy und scipy für
die Suche. Gegenprobe Wolfram, exakt, mit eigener Umsetzung des Produkts: Strukturkonstanten, Reduce für 𝕊, die 15 und die 255
Richtungen. Qiskit nicht eingesetzt: Der HC-Schritt auf einer Richtungsebene ist ein Erwartungswert einer 2×2-Matrix, keine
Schaltung.

## Kriterien

**a (Zuordnung, nicht blind).** a-Re erfüllt, wenn die drei Kopien von 𝕊 die drei Klassen K-Re je genau einmal tragen; a-Im
ebenso für K-Im. a ist erfüllt, wenn a-Re oder a-Im erfüllt ist. Beide werden berichtet, dazu die Menge der Bezugsachsen aus S3.

**b1 (Abschluss in der HC-Größe, nicht blind).** Erfüllt, wenn exakt gilt: O_v abgeschlossen ⇔ s̄² = s, und wenn 2x² − 1 = x
in x = Re s dieselben drei Geraden gibt.

**b2 (Dreier-Schritt aus dem HC, nicht blind).** Erfüllt, wenn ein Element der von den sechs HC-Buchstaben erzeugten Gruppe die
drei Kopien zyklisch vertauscht (Gruppe durch Abschluss erzeugt, Ordnung auf 𝕊 und auf der Richtungsebene berichtet).

**b3 (Klassen allein, nicht blind).** Erfüllt, wenn die Vorzeichen allein die Kopien auswählen: wenn die Menge der Richtungen,
deren Klassenpaar (sgn Re s, sgn Im s) unter dem eigenen Produkt s ↦ s̄² gleich bleibt, genau die drei Kopien-Geraden ist
(Raster 0,01°; berichtet wird der Anteil des Kreises).

**c (Turm, teilweise blind).** Erfüllt, wenn c1 bis c4 erfüllt sind.
- c1: Die Formel für e_{8j+1} · e_{8k+2} aus S6 gilt exakt für n = 4 bis 8.
- c2: Alle 3, 15, 255 und 65 535 Geraden aus S6 (n = 4 bis 7) sind abgeschlossen (voller Abschlussdefekt wie in k321 unter
  10⁻¹⁰; für n = 7 voller Defekt an einer Stichprobe von 500, sonst über M_n), λ² = R/r, und oktonionisch (Alternator und
  Normdefekt unter 10⁻⁹) sind genau die mit r = R (für n = 7 an einer Stichprobe von 200 je Klasse r).
- c3 (blind): Jede der 15 Richtungen aus `k321_out.txt` und jede der 207 aus `k321_out_n6.txt` liegt in der vorhergesagten
  Menge (Abstand unter 10⁻⁵ wegen der sechsstelligen Ausgabe). Die dort als oktonionisch geführten 79 haben r = 4. Berichtet
  wird, wie viele je Klasse r damals gefunden waren.
- c4 (blind): Eine neue Suche für n = 6 nach dem Verfahren von k321 (voller Abschlussdefekt, 3000 Zufallsstarts, Saat 637)
  findet keine abgeschlossene Richtung außerhalb der 255. Berichtet wird die Zahl der gefundenen Geraden.

**d (Bestand).** Erfüllt, wenn eine Bestandsstelle die Kopie oder die Generation an die HC-Klasse bindet oder die Klasse als
Grund der Kopienzahl nennt. Stand der Vorwissen-Prüfung: keine.

**e (Zusätze, kein Kriterium).** Zahl der verschiedenen Klassen-Muster unter den 15 Kopien von HS(5) und den 255 von HS(6), je
Lesart und für beide Vorzeichen zusammen. ℍ → 𝕆 mit derselben Rechnung. Der Kern von HS(6) als achtdimensionale Algebra
(alternativ, normmultiplikativ?). Größte senkrechte Menge und Winkel aus S7. Produkt-Regel S5.

## Urteil nach Wortlaut

- **trägt:** a, b1 und c erfüllt, dazu b2 oder b3, dazu d. Dann folgte die Drei aus dem HC und stünde im Bestand.
- **trägt teilweise:** a, b1 und c erfüllt, aber nicht „trägt“. Dann beschreibt die HC-Größe die Kopien und zählt den Turm
  richtig (W), die Zahl drei folgt aber nicht aus den Klassen (S).
- **nur umbenannt:** a und b1 erfüllt, c nicht. Dann ist die Klassen-Sprache nur H138 in anderen Worten.
- **widerlegt:** a oder b1 nicht erfüllt.

**Erwartung:** trägt teilweise. a nur über K-Im, b1 erfüllt, b2 und b3 nicht, d nicht; c hängt an c3 und c4. Die Regel ist in
Kenntnis der Handrechnung geschrieben. Was Herleitung und was Umbenennung ist, trennt die Ergebnis-Notiz.

## Grenzen (vorab)

- Die Klasse einer Kopie hängt an der Bezugsachse. Das Wörterbuch „untere Hälfte ≙ E, obere Hälfte ≙ B“ für die Richtungen ist
  gesetzt; geprüft wird nur, dass die Operatoren darauf wie in r51 wirken.
- „Kopie“ wie in H138: G₂-stabil, gemeinsame Eins. Farbstabile Unteralgebren und Unteralgebren des Kerns zählen nicht.
- „Kopie = Generation“ bleibt gesetzt (P3). Der Test sagt nichts über Massen und nichts über die Zuordnung (B4).
- Der nichtselektive HC-Schritt ist keine lineare Abbildung der Richtungen. Er geht nur über seine Wirkung auf s ein.
- Jenseits n = 7 nur die Strukturkonstanten (n = 8), keine Aufzählung.

## Seed-Liste

Kein Eintrag kann durch diesen Test fallen. Berührt sind die ungezählte Prämisse P3 (Kopie = Generation) und das Bit B4. Die
Zahl drei ist kein Eintrag der Liste; sie folgt aus der Setzung „Kopie“ (H138).

## Werkzeuge

Python (numpy, scipy, sympy), Wolfram Language als Gegenprobe. Freier Arbeitsspeicher vor dem Lauf geprüft (15 GB). Große
Ausgaben in Dateien.
