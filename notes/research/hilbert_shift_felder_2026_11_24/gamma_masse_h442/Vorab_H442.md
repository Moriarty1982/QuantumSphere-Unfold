# Vorab H442 · Legt eine Masse des Bestands die Sprungamplitude Γ fest?

Datum 04.12.2026, vor der Rechnung festgeschrieben. Rechnung k672 (Python), Gegenprobe k672b (Wolfram). Anlass: Entscheidung des Autors auf der Karte nach H441
(„Γ an Massenskala binden“). Strang „Leck M ↔ T“ (H436, H438–H441).

## Frage
H440/H441 lassen genau eine Energie offen: die Sprungamplitude Γ im Zwei-Zustands-System eines Paares {Zustand, J_B(Zustand)} (H = −Γ X je Paar, Lücke 2Γ).
Mit ihr ist die Kopplung zweier Punktquellen J = α/r, die Bindung −J²/(4Γ) und die einzige Länge ℓ = α/(2Γ). Gibt der Bestand einen Grund, Γ mit einer Ruheenergie m
gleichzusetzen, mit festem Faktor und ohne Wahl der Masse?

## Hypothese
Der Sprung J_B (E ↔ B) ist auf Spinor-Ebene eine Chiralitätsoperation: Die Dualitätsdrehung des Tensor-Bilinears F^{μν} = ψ̄σ^{μν}ψ ist die chirale Drehung
ψ ↦ e^{iθγ₅}ψ (mit Winkel 2θ). Der einzige Term der Dirac-Gleichung (H270, Spinor H247), der die beiden Chiralitäten verbindet, ist die Masse. Dann ist die
Sprungamplitude zwischen „Zustand“ und „J_B-Bild“ die Masse der Quelle: Γ = m (oder ein fester Bruchteil), und ℓ = α/(2m) ist ein halber klassischer Radius.

## Vorwissen geprüft
- H436 (Leck = Dualitätsdrehung R_α, unsichtbar), H438 (J_B(M) = D ∘ Schub, Austausch b₃·u), H439 (Vorzeichen σ·sign(c)·r_A), H440 (Bindung −J²/(4Γ), Γ gesetzt),
  H441 (J = κ/r, κ = α, ℓ = κ/(2Γ); nachträglich: Γ = m gäbe halben klassischen Radius, nicht gerechnet).
- H303: Hopf-Lücke ist Drehung längs der Tiefe, kein Massenterm. H375: G als ortsabhängiger Massenterm (Wand mit Nullmoden). H270: D₋ selbstadjungiert, nativ.
- H355: Gewicht 2 = zwei Helizitäten eines masselosen Zustands (Lesart). r56: OP5-Skala ist gesetzte Eingabe.
- Kein Vorbefund zur Beziehung chirale Drehung ↔ Dualitätsdrehung der Bilineare im Repo (Suche „Helizität“, „Massenterm“, „Riemann-Silberstein“).

## Rechnung
- **T1** Identität: Unter ψ ↦ e^{iθγ₅}ψ dreht (E, B) aus ψ̄σ^{μν}ψ um 2θ (Dualitätsdrehung)? Symbolisch für allgemeines ψ (Dirac-Darstellung und chirale Darstellung).
- **T2** Spinor-Bild von J_B: Gibt es eine lineare Operation O auf ψ mit Bilinear(Oψ) = J_B(Bilinear(ψ)) für alle ψ? (Kandidaten: γ₅-Funktionen, Parität, Ladungskonjugation,
  antilinear.) Linear oder antilinear, mit oder ohne Parität?
- **T3** Amplitude: Im Ruhesystem H_D = m γ⁰. Matrixelement von H_D zwischen ψ und Oψ (bzw. in der Basis, in der O diagonal ist): Ist das Zwei-Zustands-System exakt
  −Γ X mit Γ = m · c, c fest? Prüfung mit Zufallsspinoren und Qiskit (Zeitentwicklung, Sprungrate = Rabi-Frequenz).
- **T4** Zwei Massen: Bindung mit Γ₁ = m₁, Γ₂ = m₂: −J²/(2(Γ₁ + Γ₂)). Vergleich mit der bekannten Klein-Gordon-Ordnung −V²/(2m) (Grenzfall m₂ → ∞).
- **T5** Zahlen: ℓ für e, μ, τ (aus Z6 + Koide/Brannen-Phase des Bestands); Neutrinos (κ = 0) ausgeschlossen. Vergleich ℓ mit r_e = α/m_e, und Lage gegenüber der
  Λ-Länge (ρ_Λ^(−1/4)) mit Look-elsewhere-Kontrolle; erwartet kein Treffer.

## Kriterien
- **K1 (Grund):** T1 exakt, T2 liefert eine lineare Spinor-Operation ohne Zusatzsetzung, T3 gibt Γ = c·m mit festem c. Scheitert T2 oder T3 (J_B nur antilinear, nur mit
  Parität, oder die Masse koppelt nicht Zustand und Bild), ist Γ = m nur eine Umbenennung.
- **K2 (welche Masse):** Γ ist die Masse der koppelnden Quelle selbst, ohne Wahl unter Z6/Z7.
- **K3 (Bedeutung):** T4 trifft die bekannte Struktur (Koeffizient und Massenabhängigkeit, inklusive m₂ → ∞). Nicht blind: Der Koeffizient −α²/(4mr²) bei Γ = m stand aus
  H441 vor der Rechnung fest; blind ist die Massenabhängigkeit bei zwei Massen und der Grenzfall.

## Urteil (festgelegt)
- **trägt:** K1, K2 und K3 erfüllt.
- **trägt teilweise:** K1 erfüllt, K2 oder K3 verfehlt.
- **widerlegt:** K1 verfehlt (Γ = m nur Umbenennung).

## Seed-Liste
Kein Eintrag kann sinken: Γ steht nicht auf der Liste (wurde in H440/H441 nicht übernommen); Z6/Z7 bleiben Messzahlen. Ziel ist, dass für den Strang keine neue Setzung
nötig wird. Ergebnis-Notiz nennt, ob die Zahl gleich bleibt.
