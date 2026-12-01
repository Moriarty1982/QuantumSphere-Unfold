# Ergebnis H272 (k489, k489c): Das Vorzeichenbit ist eine Händigkeit, die weder G noch √m ≥ 0 festlegt

**Datum:** 2026-11-29. **Vorab:** `Vorab_H272_Bit_Spiegel.md` (Commit 419bb49; Nachtrag zum Folgetest Commit 7f72a64).
**Werkzeuge:** Python (k489, k489c; eigene Sedenionen, Modell über k485), Wolfram exakt (k489b). Beide stimmen in allen gemeinsamen Aussagen.
**Urteil nach Vorab: trägt teilweise.** Teil B1 findet keinen Spiegel einer einzelnen Richtung (blind); ein Vorzeichen folgt daraus nicht. Teil B2 trägt nach
Kriterium nicht. Die Auftragsfrage ist beantwortet: **Weder die Asymmetrie von G noch √m ≥ 0 legen das Bit fest.** Das Bit ist jetzt als eine einzige
invariante Größe gefasst (Abschnitt 3). OP4 bleibt offen; eingefrorene Vorhersagen (Register v5.6.0) sind nicht berührt.

## 1. Was das Bit im Flavor-Modell ist (Teil A, nicht blind)
- **A1 (exakt, Python und Wolfram):** Das charakteristische Polynom von C(ρ, δ) + s·P ist für jede Störung P aus Kantenströmen ohne Umlauf **exakt gerade in s**.
  Die Massen der geladenen Leptonen sind für s = ±1 identisch (ρ = 0,9993004, δ_e = 132,6377° in beiden Fällen). Mit Umlauf-Anteil wäre der ungerade Teil
  ρ·s·(v₀+v₁+v₂)·(√2 − √2λ + 2ρ cos δ)·sin δ. **Folge:** Keine Bedingung, die nur das Spektrum sieht, kann s festlegen. Das gilt für √m ≥ 0 und für jede
  Energie, die nur von den Massen abhängt (verschärft H256/H257, dort nur für Tr H² gezeigt).
- **A2 (exakt):** In der Basis D = diag(1, −1, 1) wird T zur reinen Verschiebung S, und es gilt
  - C = 1 + (ρ/√2)·[cos δ·(S + Sᵀ) + sin δ·(1,1,1)·L],
  - P = s·(2√2/3)·Δo·L,
  mit den Spin-1-Matrizen (L_k)_ab = −iε_kab. Das Elektron ist die Achse n̂ = (1,1,1)/√3, μ und τ sind die beiden Umlaufzustände um diese Achse. Die Störung ist
  ein reines Querfeld B = s·κ·Δo (κ = 2√2/3) senkrecht zu n̂. In erster Ordnung kippt der Elektron-Vektor um δe = −Δg·B + i·ḡ·(B × n̂) mit Δg = +0,720, ḡ = −1,148
  (Kehrwerte der Massenlücken). Der reelle Teil ist eine Kippung der Elektron-Achse entlang −B.
- **A3:** Die K-invariante, messbare Form des Bits ist das Vorzeichen von |U_e1|² − 2/3:

| s | s_b | sin²θ₁₂ | sin²θ₁₃ | δ_CP | \|U_e1\|² | passt |
|---|---|---|---|---|---|---|
| +1 | +1 | 0,30405 (+0,07σ) | 0,02180 (−1,22σ) | +101,5° | 0,68078 | ja |
| +1 | −1 | 0,31353 (+1,55σ) | 0,00828 (−25,4σ) | −104,1° | 0,68078 | nein |
| −1 | +1 | 0,34434 (+6,37σ) | 0,01012 (−22,1σ) | +72,0° | 0,64902 | nein |
| −1 | −1 | 0,33592 (+5,05σ) | 0,02267 (+0,34σ) | −80,7° | 0,64902 | nein |
| ohne Störung | +1 | 0,32369 (+3,14σ) | 0,01426 (−14,7σ) | +90° | 0,66667 | nein |

  s allein bestimmt |U_e1|² (0,681 gegen 0,649; TM1-Wert 2/3). θ₁₃ unterscheidet nicht: mit (s, s_b) = (−, −) liegt es im Fenster, θ₁₂ aber bei +5σ.
  In Worten: Das Bit entscheidet, ob die Elektron-Achse zur festen Neutrino-Spalte v₀ (ν₁) hin kippt (Daten) oder von ihr weg.
- **A4 (Bericht):** ‖[M_e, N̂]‖² = 6,637 (s = +1), 6,384 (ohne Störung), 6,156 (s = −1). „Die Sektoren richten sich aus“ (kleinster Kommutator) wählt den
  verworfenen Zweig; die Daten liegen auf der Seite des größeren Kommutators und der größeren CP-Invariante (Im det[M_e, N̂] = 0,540 gegen 0,373).

## 2. Die zwei blinden Tests
### B1: Spiegel der Feldgleichung
Gesucht war eine orthogonale Abbildung Θ auf 𝕊 mit Θ L(e_i) Θᵀ = ε_i L(e_i), Θ L(e_{8+i}) Θᵀ = ε_i L(e_{8+i}), [Θ, L(e₈)] = 0 (dann ist ΘD_θΘᵀ für jedes θ die
Feldgleichung mit gespiegelten Achsen).
- **Keine der sieben Einzelspiegelungen existiert** (Lösungsraum der Dimension 0; Wolfram exakt). Bei festem θ = 0 allein gäbe es sie; die Forderung für alle θ
  zugleich schließt sie aus.
- Von den 128 Vorzeichenmustern haben genau **16** eine Lösung (je Dimension 1, orthogonal, vertauscht mit G): die 8 Vorzeichen-Automorphismen der Oktonionen
  und dieselben 8 mal der „Gesamtspiegelung“ ε = (−,…,−).
- Die Gesamtspiegelung ist **Θ = L(e₈)** selbst: eine Vierteldrehung jeder Ebene (e_i, e_{8+i}) und des Kerns. Sie spiegelt die Richtungen nicht gegen den Kern.
  Die Erwartung im Nachtrag der Vorab-Notiz („Θ = J = Kern +, Richtungen −“) war falsch; J ist kein Spiegel der Feldgleichung (passt zu [J, L₀] ≠ 0 aus H270).
- **Nicht blind:** Die Ebenen-Spiegelung Π₃ (−1 auf span{e₃, e₁₁}) vertauscht mit G, L(e₈), R(e₈) und bildet das Tripel (e₁, e₂, e₃) auf (e₁, e₂, −e₃) ab.
  G allein sieht die Händigkeit also nicht. Π₃ ist aber kein Spiegel der Feldgleichung.

### B2: Kantenstärken gegen Ortsphasen
Exakt gilt C + P = Ω·[1 + H(r, Φ)]·Ω† mit Kantenbeträgen r_k, gleicher Kantenphase und Ortsphasen Ω.
- Beträge r = (0,71997; 0,72092; 0,67964) gegen 0,70661 ungestört, also +1,9 %, +2,0 %, −3,8 %; in erster Ordnung Δr_k = κ·sin δ_e·Δo_k (Verhältnisse 1,008; 1,008; 0,983).
  Ortsphasen (0°; 2,09°; 1,08°). Der Fluss durch das Dreieck ändert sich nur in zweiter Ordnung (0,12°), wie H259.
- **Nur Beträge (M):** θ₁₂ +0,08σ, θ₂₃ +1,41σ, θ₁₃ −2,36σ, δ_CP 97,2°. **Nur Ortsphasen (Ω):** θ₁₂ +3,14σ, θ₁₃ −14,5σ, praktisch das ungestörte Modell.
- **Nach Kriterium: trägt nicht** (M verfehlt |z₁₃| < 2 knapp, Ω liegt weit außerhalb).
- **Nachträglich:** Die Wirkung der Störung sitzt fast ganz in den Kantenstärken; die Ortsphasen tragen nur den Rest von θ₁₃ (−2,36σ → −1,22σ) und 4° in δ_CP.
  Mit Beträgen aus s = +1 und Phasen aus s = −1 bleibt θ₁₂ bei +0,09σ. Das Bit ist damit in guter Näherung eine **reelle** Aussage: Die Kante gegenüber Ort k
  wird stärker, wenn der Überlapp o_k der Neutrino-Kopie k wächst (Daten), oder schwächer (verworfen).

## 3. Folgetest (k489c, nicht blind): das Bit als eine invariante Größe
Für Kopien X_k = u(2πk/3 + ψ, n_k) mit n₀n₁ = τ·n₂ gilt exakt (Wolfram symbolisch in ψ)

  **(X₀X₁)X₂ = −τ·κ(ψ),  κ(ψ) = cos 3ψ + sin 3ψ·e₈ = exp(θG)·1 mit ψ = −θ/2.**

- Das links geklammerte Produkt der drei Kopien ist bis auf das Vorzeichen −τ der mitgedrehte Kern, für jeden Drehwinkel. Kern (Ladung 3/2) und Richtungen
  (Ladung ½) aus H247 hängen also über das Dreierprodukt zusammen. Die rechte Klammerung X₀(X₁X₂) gibt die konjugierte Kernphase; nur die linke läuft mit G mit.
- Zyklisches Vertauschen ändert nichts, eine Transposition dreht das Vorzeichen um.
- Für die Feldanteile F_k = (2/3)·o_k·X_k ist ⟨κ, (F₀F₁)F₂⟩ = −τ·(2/3)³·cos 3δ/(4√2) (Kern bei 45°). Das Vorzeichen
  **A = sign⟨κ, (F₀F₁)F₂⟩** hängt nicht davon ab, wie man die Vorzeichen der einzelnen n_k wählt (Rest 0), und ist unter allen 16 Abbildungen aus B1 invariant
  (Abweichung 2·10⁻¹⁷). Es gibt in dieser Klasse keine Symmetrie der Feldgleichung, die A umkehrt.
- K-invariante Form: Â = sign⟨κ, (F_a F_b)F_c⟩ mit (a, b, c) nach wachsendem Überlapp geordnet (leicht, mittel, schwer). In allen acht geprüften Fällen
  (δ = ±27,7°, ±12,7°; τ = ±1) ist das Wörterbuch-Vorzeichen aus H269 genau **σ = Â**.
- Kette: Â = +1 ⇒ σ = +1 ⇒ s = +1 (θ₁₂ +0,07σ, θ₁₃ −1,22σ). Die H242-Orientierung n₂ = n₀n₁ hat Â = −1 und gibt den verworfenen Zweig (H269).

**Lesart:** Die Daten verlangen, dass das geordnete Produkt der drei Kopien-Anteile **gleichgerichtet zum Kern** steht („Kern = Produkt der Kopien“ mit Pluszeichen).
Die Quaternionen-Konvention e₃ = e₁e₂ aus H242 entspricht dem Minuszeichen (ijk = −1).

## 4. Antwort auf die Auftragsfrage
1. **√m ≥ 0 legt das Bit nicht fest.** Im Flavor-Modell ist das Spektrum exakt blind für s (A1). Im Feldbild legt √m ≥ 0 mit N̂ reell nur cos 3δ ≥ 0 fest (H245);
   A enthält zusätzlich τ.
2. **Die Asymmetrie von G legt das Bit nicht fest.** G vertauscht mit der Ebenen-Spiegelung Π₃, die A umkehrt. G bestimmt nur, welche Klammerung mitläuft (die linke).
3. **Die Feldgleichung unterscheidet die beiden Händigkeiten, wählt aber keine.** Es gibt keinen Spiegel, der A umkehrt (B1, C1). Die beiden Konfigurationen
   A = ±1 sind also nicht durch eine Symmetrie verbunden und haben dieselben Massen; welche vorliegt, ist eine Eigenschaft der Lösung. Eine Regel dafür fehlt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** Spektrum gerade in s; Spin-1-Form von C und P; die 16 Vorzeichen-Symmetrien der Feldgleichungs-Familie, Gesamtspiegelung
  = L(e₈), keine Einzelspiegelung; (X₀X₁)X₂ = −τκ(ψ); Formel und Invarianz von A; σ = Â unter den Setzungen von H269.
- **Gesetzt (unverändert übernommen):** Wörterbuch Kopie ↔ Kante (H263/H264), i := 2G und s = σ (H269), drei Kopien-Richtungen als Quaternionen-Tripel,
  N̂ (H173), Anteil 2/3 (H261), Kern bei 45° (H247), Kopie = Generation.
- **Neu als Kandidat für eine Setzung (nicht übernommen):** Â = +1, „Kopienprodukt gleichgerichtet zum Kern“.
- **Nachträglich:** Â = +1 wurde gefunden, nachdem das nötige Vorzeichen bekannt war. Es ist ein einzelnes Bit; zwei naheliegende Wahlen (H242: Minus,
  „Kern = Produkt“: Plus) widersprechen sich. Das zählt nicht als Herleitung. Nachträglich ist auch die Lesart von B2 (Wirkung in den Kantenstärken).
- **Abweichung von der Vorab-Notiz:** Die Urteilsregel sah den Fall „kein Einzelspiegel, aber eine Gesamtspiegelung“ nicht vor; der Folgetest wurde im Nachtrag
  vor k489c festgelegt. Die Erwartung dort, die Gesamtspiegelung sei J, traf nicht zu.

## Bilanz der Setzungen (H263–H272, Bit)
| Runde | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H263–H265 | Wörterbuch Kopie ↔ Kante, Kopie = Generation | Zuordnung Z01 | globales Vorzeichen des Wörterbuchs = L/R = i ↔ ±e₈ |
| H266–H267 | Matrix-Konvention | L = −R auf Richtungen, G −3 : 1 | Benennung Eigenvektor ↔ Kopie k / −k |
| H268 | (nichts Neues) | K: (δ_e, s) → (−δ_e, −s) | relative Orientierung s·sign(δ_e) |
| H269 | i := 2G, s = σ, Tripel | Baumphase π/6 als Darstellungsbedingung, σ·sign(δ) = −τ | Händigkeit τ des Tripels |
| H272 | (nichts Neues) | Spektrum blind; 16 Symmetrien, kein Spiegel für A; (X₀X₁)X₂ = −τκ; σ = Â | Vorzeichen Â des Kopienprodukts gegen den Kern |

Prüfung nach der Regel „Bilanz der Setzungen“: Das Ziel (s = +1) ist eine an θ₁₂ angepasste Eingabe von einem Bit. Die Frage entsteht nicht nur in einer gewählten
Zerlegung: |U_e1|² ≷ 2/3 ist messbar. Eine stillschweigende Weggabel gibt es an einer Stelle, sie liegt hiermit beim Autor: ob Â = +1 als Setzung geführt wird.

## Weggabel für den Autor
1. **Â = +1 als benannte Setzung führen** („Kopienprodukt gleichgerichtet zum Kern“), mit dem Vermerk „ein Bit, an θ₁₂ angepasst“, und den Strang schließen (empfohlen).
   Im Vorhersage-Register stünde dann: Lage, Stärke, Zuordnung erklärt; Vorzeichen gesetzt.
2. Strang ohne neue Setzung ruhen lassen; das Bit bleibt als „Vorzeichen fürs Fenster“ gesetzt wie bisher.
3. Weiter suchen: Es bräuchte eine Lösung der Feldgleichung mit drei Kopien-Anteilen, deren Energie von A abhängt (z. B. ein kubischer Term ⟨κ, (F₀F₁)F₂⟩ mit
   hergeleitetem Vorzeichen). Dafür gibt es bisher keinen Ansatz; nach der Kette H263–H272 nicht empfohlen.

## Grenzen
- C1 prüft nur Vorzeichenmuster (128), nicht die volle O(7); die stetigen Automorphismen (G₂-Anteil) erhalten Produkte und damit A ohnehin.
- Das Drei-Ebenen-Feld F = κ + ΣF_k ist die Lesart von H264/H269; eine Massen-Auslese für drei verschiedene Ebenen ist im Projekt nicht hergeleitet.
- B2 ohne neuen Massenfit: Variante Ω hat leicht andere Massen (0,0427 statt 0,0404 für das Elektron).
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein RUN_TAPE-Ablauf).

Vergeben: H272, k489. Nächste frei: H273, k490 (vor Vergabe gegen `main` prüfen).
