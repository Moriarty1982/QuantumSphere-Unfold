# Vorab-Notiz H293 (k510): Lage der Generationen. Legt ein Tripel, das keine Gerade ist, das Vorzeichenbit fest?

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 3 aus H291, vom Autor gewählt („weiter mit 3.“). Bezug: OP4 (Setzung SÂ, Vorzeichenbit
der θ₁₂-Störung); H242, H263, H264, H265, H268, H269, H272, H291. Nummern H293 und k510 gegen `main` und die offenen Zweige geprüft
(H292/k509 gehören dem Thread „Kern um 45° gestreut prüfen“).

## Frage
H269 („eine Drehung“): Mit den Kopien-Feldern selbst als Kantenströmen und den Kopien-Richtungen als Quaternion-Tripel stellt der
Kommutator die Flavor-Algebra nur bei δ = π/6 + nπ/3 dar, und das Wörterbuch-Vorzeichen ist σ = −τ·sign(δ) mit der Händigkeit τ des
Tripels. Die naheliegende Wahl gab σ = −1, den von den Daten verworfenen Zweig (θ₁₃ −22σ). Das Bit hing an einer freien Händigkeit.
H291 (Bilanz): Dass die Generationen auf einem Quaternion-Tripel stehen, war eine stillschweigende Wahl.

**Was ändert sich, wenn (1) die Kantenströme, wie H264 es sagt, die Kommutatoren der Generationsfelder sind und (2) die Generationen auf
einem Tripel stehen, das keine Gerade ist?**

## Vorwissen geprüft
- **H264:** [u_a(p), u_b(q)] = 2u_c(p × q) − 2(p·q) sin(θ_b − θ_a)e₈; Kantenstrom j_ab ↔ ±[u_a, u_b], dieselbe Regel für alle Kanten; das
  gemeinsame Vorzeichen ist das Bit.
- **H269:** Prüfgleichung [σX_e, σX_f] = λ·c·σ·(2G)X_g mit den Strukturkonstanten c der Flavor-Algebra j_ab = i(E_ab − E_ba), i := 2G.
  Lösbar nur bei 3δ ≡ ±90°; σ·sign(δ) = −τ. Ergebnis H242-Orientierung: σ = −1, widerlegt.
- **H268/H272:** Die Daten verlangen s·sign(δ_e) = +1; messbar als |U_e1|² = 0,681 (s = +1) gegen 0,649 (s = −1). Weder G noch √m ≥ 0
  legen das Bit fest. Die Ebenen-Spiegelung Π₃ dreht das Tripel um und vertauscht mit G.
- **H265:** „Kopie = Generation“ (π = id) folgt aus N̂ und Knotenkopie.
- **H291:** Ein Tripel, das keine Gerade ist, zeigt 6δ statt 3δ; seine drei paarweisen Produkte liegen auf der Komplement-Geraden.
- Zurückgestellte Ideen I1 bis I6: kein Auslöser berührt. QAM-Lese-Server nicht erreichbar.

## Aufbau
Generationsfelder U_k = u(2πk/3 − δ, n_k), k = 0, 1, 2, mit orthonormalen n_k ∈ Im 𝕆 (Phasen wie in H269).
**Abgeleitete Kantenströme:** Y_ab := ½[U_a, U_b] für a < b. Für n_a ⊥ n_b ist Y_ab = u(2πc/3 + 2δ, n_a × n_b), c die dritte Kopie: Der
Strom trägt die Phase der gegenüberliegenden Kopie (Wörterbuch H263/H264) und die Richtung n_a × n_b.
Wörterbuch j_ab ↔ σ·Y_ab mit gemeinsamem σ. Prüfgleichung wie H269 mit Y statt X:
[σY_e, σY_f] = λ·c·σ·(2G)Y_g, λ > 0 gemeinsam für alle drei Relationen.

Lagen:
- **(G) Gerade:** n₂ = τ·n₀n₁. Dann ist n_a × n_b = ±n_c: Die Ströme liegen entlang der Generationsrichtungen.
- **(N) keine Gerade:** n₂ ⊥ n₀n₁ (drei Basis-Einheiten, die kein Quaternion-Tripel bilden). Die Ströme liegen auf drei **neuen**
  Richtungen n₀ × n₁, n₁ × n₂, n₀ × n₂; diese bilden selbst ein Quaternion-Tripel (H291).

## Schon auf Papier (nicht blind)
- Die Ströme Y haben die Phase 2πc/3 − δ′ mit δ′ = −2δ. Nach H269 T1 ist die Prüfgleichung daher nur bei 3δ′ ≡ ±90° lösbar, also bei
  **δ = π/12 + nπ/6**. Das enthält den Baum π/12 des Im-Sektors (geladene Leptonen), in dem die Störung wirkt, nicht den Baum π/6.
- Die Händigkeit des Strom-Tripels ist **nicht mehr frei**: Sie folgt aus dem Produkt und ist gegen n_k → −n_k unempfindlich
  (Y ist bilinear). Überschlag mit der Moufang-Identität: (n₁n₂)(n₀n₂) = +n₀n₁ für Lage (N) und = −n₀n₁ für Lage (G).
  Die beiden Lagen geben also **entgegengesetzte** Händigkeit.
- Daraus die **Erwartung, mit unsicherem Vorzeichen** (Konventionen aus H269 nur überschlagen): Lage (N) gibt σ = +1 bei δ = +π/12
  (Datenzweig), Lage (G) gibt σ = −1. Die Rechnung entscheidet; die Erwartung steht hier, damit sie nicht nachträglich gewählt ist.
  T1 und das Vorzeichen in T2 sind damit **nicht blind**.

## Tests
- **T1 (nicht blind):** Lösbarkeit der Prüfgleichung über δ ∈ [0°, 360°) für beide Lagen; Erwartung δ = 15° + n·30°.
- **T2 (Vorzeichen; Erwartung notiert):** σ bei δ = +π/12 für Lage (N) und Lage (G) (τ = ±1).
- **T3 (blind, Robustheit):** T2 für **alle** 28 Basis-Tripel, die keine Gerade sind, in allen 6 Reihenfolgen und mit allen 8
  Vorzeichenmustern der n_k (1344 Fälle), und für alle 7 Geraden ebenso (336 Fälle). Frage: Ist σ in jeder Lage **dasselbe**, ohne
  weitere Wahl?
- **T4 (blind, Zwischenlagen):** n₂ = cos χ·τ n₀n₁ + sin χ·e_⊥ für χ ∈ [0°, 90°]: Gibt es Lösungen nur an den beiden Enden?
- **T5 (blind, verbleibende Wahlen):** Was dreht σ um? (a) Nummerierung der Kopien im Gegensinn (Phasen −2πk/3); (b) δ → −δ; (c) i := −2G
  statt +2G; (d) Gegenalgebra (Produkt in umgekehrter Reihenfolge) mit G unverändert; (e) Gegenalgebra mit L und R in G vertauscht.
  Bericht je Variante für beide Lagen.
- **T6 (nicht blind):** Gesamtmodell mit s = σ (Maschinerie k485): Winkel, δ_CP, |U_e1|².
- **T7 (blind):** Wert an der gemessenen Phase δ_e = π/12 − φ statt am Baum: Rest der Prüfgleichung und Vorzeichen des besten σ.

## Kriterien
- **K1:** In Lage (N) ist die Prüfgleichung bei δ = +π/12 für genau ein σ lösbar (Rest < 10⁻⁹, λ > 0).
- **K2:** Dieses σ ist +1, und zwar in allen 1344 Fällen von T3.
- **K3:** Lage (G) gibt in allen 336 Fällen das andere Vorzeichen, und T4 zeigt Lösungen nur an den Enden. Dann ist das Bit
  gleichbedeutend mit der Lage der Generationen.
- **K4:** In T5 dreht nur δ → −δ das Vorzeichen (das ist die bekannte Bindung s·sign(δ_e) aus H268), aber nicht (a).
- **Urteil:** *trägt*: K1 bis K4. *trägt teilweise*: K1 und K2, aber σ hängt in T5 an einer weiteren Wahl außer δ → −δ, oder K3 fällt.
  *widerlegt*: Lage (N) ist nicht lösbar oder gibt σ = −1.
- **Was „trägt“ hieße und was nicht:** Das Bit SÂ wäre keine eigene Setzung mehr, sondern Folge von zwei Aussagen: „Ströme sind
  Kommutatoren“ (H264) und „Generationen stehen auf einem Tripel, das keine Gerade ist“. Die zweite wäre dann die neue Setzung, die an
  die Stelle von SÂ tritt, mit einem Unterschied: Sie ist keine Vorzeichenwahl, und sie hat eine zweite prüfbare Folge (6δ statt 3δ im
  Kern, H291). Das Register bleibt in jedem Fall unverändert; die Entscheidung über eine Runde liegt beim Autor.

## Suchrichtung
Rückwärts gedacht: Die Daten verlangen s·sign(δ_e) = +1. Gesucht ist eine Lage, deren Algebra dieses Vorzeichen ohne Händigkeitswahl
erzwingt. Notwendig dafür ist, dass die Ströme gegen n_k → −n_k unempfindlich sind (erfüllt durch Y bilinear) und dass die Prüfgleichung
lösbar ist (verlangt ein Quaternion-Tripel der Ströme: nur Lage (G) oder (N)). Es bleiben genau zwei Kandidaten; T2 entscheidet.

## Werkzeugwahl
Python (numpy; eigene Sedenionen wie k486, Gesamtmodell über k485). Wolfram Language exakt: Prüfgleichung symbolisch in δ für beide
Lagen, Rest als Funktion von δ, Vorzeichen, Moufang-Probe. Qiskit und HDL-Vergleich nicht einschlägig.

## Folge, vorab festgelegt
Register unverändert; SÂ bleibt im Register als Setzung geführt, bis der Autor entscheidet. Wiki und OP-Register nachziehen.
