# Ergebnis H274 (k491): J ist die einzige Involution, die aus G allein gebaut ist; die Kompression ist der Grenzfall des Schur-Komplements

**Datum:** 2026-11-29. **Vorab:** `Vorab_H274_J_Eindeutigkeit.md` (Commit 03e3020, vor der Rechnung gepusht).
**Urteil: trägt teilweise** (nach dem festen Kriterium der Vorab-Notiz). **Status: Erkundung, nicht blind:** alle sechs Erwartungen E1–E6 standen
vorab analytisch fest und sind exakt eingetreten, ohne Abweichung. OP2 bleibt offen (Teil D3), OP1 unverändert.

**Werkzeuge:** Python `k491_test_h274.py` → `k491_out.txt` (numerisch, Nullräume über SVD, 300 Zufallsimpulse). Wolfram `k491b_gegenprobe.wl` →
`k491b_out.txt` (exakt rational: Minimalpolynom, Nullraum-Dimensionen, Involutionen per `Solve` über ℝ, Determinantenidentität symbolisch in λ;
über den Wolfram-Dienst in vier Läufen). Alle gemeinsamen Aussagen stimmen überein. Qiskit und HDL-Vergleich nicht einschlägig.
Grenze: Die Vielfachheit 8 in E5 ist in Wolfram wegen einer Präzisionswarnung (N::meprec) nicht streng symbolisch gesichert; sie folgt aus einem
kurzen Argument (unten) und aus Python.

## Frage
H270 hatte J = −L(e₈)R(e₈) gesetzt und D₋ als Kompression A L₀ A definiert. Offen war: (a) Ist J die einzige zulässige Involution?
(b) Kompression oder Schur-Komplement? (c) Verschiebt eine andere Wahl den Versatz ½ zu β_sym?

## Ergebnisse (alle exakt, zwei Werkzeuge)
- **E1 trägt: J ist eine Funktion von G.** R(e₈) = L(e₈)·J, G = −L(e₈)(½ + J), Minimalpolynom (x² + 9/4)(x² + 1/4), und
  **J = −G² − 5/4**. Die Algebra ℝ[G] ist vierdimensional, gleich der Algebra aus L(e₈) und R(e₈), und hat die Gestalt ℂ ⊕ ℂ
  (Kern und Richtungen, jeweils mit L(e₈) als i). Ihre einzigen Involutionen sind **±1 und ±J** (Wolfram `Solve` über ℝ: genau vier Lösungen).
- **E2 trägt: G allein reicht nicht für „vertauscht mit G“.** Der Kommutant von G hat Dimension 100 (ℂ ⊕ M₇(ℂ)) und enthält ein Kontinuum von
  Involutionen (Beispiel: Spiegelung einer einzelnen Ebene span{e₁, e₉}, drehbar mit U(7)). Sein Zentrum ist aber genau ℝ[G] (Dimension 4).
  **J ist die einzige nichttriviale zentrale Involution.**
- **E3 trägt: Die Spiegel der Feldgleichung allein zeichnen J nicht aus.** Mit den 16 Spiegeln aus H272 schrumpft der Kommutant auf Dimension 16
  (kommutativ, ℂ⁸, aufgespannt von den acht Ebenenprojektoren P_i auf span{e_i, e_{8+i}} und L(e₈)P_i). Darin liegen **256 Involutionen**
  (ein Vorzeichen je Ebene). Ihr ungerader Anteil an L₀ ist f(8 − f)/32 bei f umgeklappten Ebenen: 0, 7/32, 3/8, 15/32, 1/2
  (2, 16, 56, 112, 70 Involutionen; symbolisch in θ). Den kleinsten nichttrivialen Anteil 7/32 haben 16 Involutionen; J ist eine davon.
  **„Kleinste Kopplung an den Rest“ unterscheidet J also nicht von der Spiegelung irgendeiner einzelnen Ebene.**
- **E4 trägt: Mit der vollen Symmetrie der Richtungen ist J eindeutig.** Die 14 Ableitungen der Oktonionen, diagonal auf 𝕊 fortgesetzt, sind
  Ableitungen der Sedenionen (Rest 0), lassen e₈ fest und vertauschen mit L(e₈), R(e₈), G. L₀ ist unter ihnen kovariant (der Impuls dreht mit).
  Der Kommutant von G und g₂ hat Dimension **4 = ℝ[G]**; Involutionen genau **±1, ±J**.
- **E5 trägt: Schur-Komplement.** det₁₄(λ − D_eff(λ))·(λ² − k₈²) = (λ² − |k|²)⁸ (Wolfram: Rest 0, symbolisch in λ). Die Gleichung
  D_eff(λ)ψ = λψ hat nur die Lösungen λ = ±|k|, je achtfach; C L₀ C hat die Eigenwerte ±k₈ (Pol). Die Kompression ist der Grenzfall λ → ∞.
  **Die beiden ±k₈-Moden der Kompression aus H270 sind keine Lösungen der vollen Gleichung**; sie entstehen, weil die Kompression die
  Rückwirkung des Kerns weglässt. (Achtfach: Der Eigenraum von H zu ±|k| ist achtdimensional und projiziert injektiv auf H₋, weil kein
  Eigenvektor ganz im Kern liegt.)
- **E6 trägt: Der Versatz bleibt ½.** S(2π) = −1 auf ganz 𝕊; Kompression und Schur-Komplement sind unter der Kopien-Drehung kovariant, ebenso
  die Kompressionen zu allen 256 Involutionen aus E3. Jede dieser Definitionen hat die Holonomie −1 und damit den Versatz ½.
  **Im Bestand verschiebt keine andere Wahl von Involution oder Definition den Versatz zu β_sym.**

## Lesart für OP2
- Die Setzung S1 aus H270 lässt sich schwächer fassen. Statt „J := −L(e₈)R(e₈)“ genügt eine der beiden gleichwertigen Forderungen:
  **(i)** die Involution ist aus der Dynamik G allein gebaut (Funktion von G, gleichbedeutend: zentral im Kommutanten von G), oder
  **(ii)** sie vertauscht mit G und behandelt die sieben Richtungen gleich (g₂-invariant). Beide lassen nur ±J zu. Das Vorzeichen ist die
  Benennung, welcher Sektor „symmetrisch“ heißt.
- Hergeleitet ist damit nicht, **dass** OP2 eine Involution dieser Art verlangt. Wer nur die diskreten Spiegel der Feldgleichung fordert (E3),
  hat 256 Kandidaten. Das ist der Grund für „trägt teilweise“.
- Für die Definition von D₋ gibt es jetzt zwei Lesarten mit klarer Bedeutung: die **Kompression** (selbstadjungierter Operator auf H₋, Spektrum mit
  zwei Zusatzmoden ±k₈, D2-Korrektur K vom Rang 2) und das **Schur-Komplement** (energieabhängig, gibt genau das Spektrum ±|k| der vollen Gleichung
  wieder, kein gewöhnlicher Operator im Sinn von T1/T2). OP2 fragt nach einem selbstadjungierten Operator; dafür bleibt die Kompression die passende
  Definition, mit dem Vermerk, dass ihre ±k₈-Moden nicht physikalisch sind.
- (D3) bleibt offen und ist jetzt enger: Der Abstand β_sym − ½ kann nicht aus der Wahl von J oder der Definition von D₋ kommen. Er ist der Rest
  von OP1 (Zählpostulat; H271: ½ln 3 als nicht blinde Lesart).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** J = −G² − 5/4; ℝ[G] ≅ ℂ ⊕ ℂ mit Involutionen ±1, ±J; Kommutant-Dimensionen 100, 16, 4 und Zentrum ℝ[G];
  Anteile f(8 − f)/32; g₂-Kovarianz von L₀; Determinantenidentität des Schur-Komplements; Kovarianz und Versatz ½ für alle geprüften Definitionen.
- **Gesetzt:** dass die Involution von OP2 aus G allein gebaut bzw. g₂-invariant sein soll (Forderung i oder ii); Feldwert in 𝕊, Dirac-Prinzip und e₈
  als feste achte Richtung (wie H270); die Kompression als Definition von D₋.
- **Nachträglich (nicht Teil des Urteils):** Zwischenstufe mit dem Stabilisator einer Richtung e₇ in g₂ (Dimension 8, su(3)): Kommutant mit G hat
  Dimension 8, also 16 Involutionen. Sobald eine Richtung ausgezeichnet wird (etwa durch die drei Kopien), ist J nach Forderung (ii) nicht mehr
  eindeutig, nach Forderung (i) weiterhin. Forderung (i) ist deshalb die robustere Fassung.

## Offen
- Ein Grund aus OP2 selbst, warum die Involution eine Funktion von G sein muss (Kandidat: Frame-Gleichberechtigung, Tausch J als Symmetrie der
  Dynamik; nicht geprüft).
- (D3)/OP1: ein Prinzip für β_sym statt ½. Mit dem jetzigen Bestand nicht erreichbar.
