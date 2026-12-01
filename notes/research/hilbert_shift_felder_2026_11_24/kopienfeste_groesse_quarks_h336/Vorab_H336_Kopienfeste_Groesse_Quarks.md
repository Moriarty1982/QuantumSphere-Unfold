# Vorab H336 (k563): Welche kopienfeste Größe der Quarks ersetzt K, und was legt der Frame-Tausch für sie fest?

Stand 01.12.2026, **vor der Rechnung**. Anlass: Autor, 01.12.2026, 23:39 MEZ: „mache das“ (Weggabel H335, Option 1). Bezug OP3, OP4. Nummern H336
und k563 gegen `main` geprüft (frei; keine offenen PRs). Register und Festschreibung H333 bleiben unberührt; es wird nichts nachjustiert.

## Vorwissen geprüft
- **H335 (k562):** Tausche X = ψ^k·S(θ₀)·C und J3 sind auf den Bildräumen V₁, V₂, V₃ exakte Spiegelungen; die feste Achse hängt an der Kopie; K ist
  auf den Bildern keine kopienfeste Größe. Jeder Tausch vertauscht mit Q_* = ½ + (i/6)·J_c.
- **H328 (k555):** farbiger Block = drei Bilder des Leptonblocks ohne Kern; H = ½ überall.
- **H290 (k507):** Produktformel in ℂ ⊕ ℂ⁷: (z₁ + w₁)(z₂ + w₂) = [z₁z₂ − h(w₁, w₂)] + [z̄₁w₂ + z₂w₁ + conj(w₁ × w₂)]. Das Produkt zweier
  Richtungen hat also einen Kernanteil −h(w₁, w₂).
- **H247 / H322:** Ablesung a_k = Re z + cos(δ + 2πk/3) für F = z + u_δ(p), |p| = 1; K = ⅓ + 1/(6 (Re z)²).
- **H329 (k556):** gespiegelte Ablesung b_k = Re z − cos φ_k; sieben feste Koppler, 0 Treffer für Quarkmassen. **H330 (k557):** Kopplungsterm
  zwischen Feld und Spiegelbild in der Feldgleichung widerlegt. **H331:** E und B als zwei Eingaben des Kopplers, trägt teilweise.
- **H178, k376, H333, H334:** Daten K_d = 0,7478(11), K_u = 0,8876(8) bei M_Z; festgeschrieben ¾ und 8/9; Up/Down trennt nur die Ladung.
- Nicht gefunden: eine Rechnung, die ψ-feste Größen im farbigen Block aufzählt oder das Produkt zweier farbiger Felder als Ablesung benutzt.

## Frage
Im farbigen Block lässt der Kopienwechsel ψ keinen Vektor fest. Kopienfest können erst Größen zweiten Grades sein. Gibt es darunter eine, die
die Rolle von K übernimmt, und legt der Tausch für sie etwas Eindeutiges fest?

## Lesart (gesetzt, vorab)
Kandidat für die kopienfeste Größe ist das **Sedenionen-Produkt zweier farbiger Felder a, b aus demselben Bildraum V_c**. Liegt a·b im
Leptonblock, hat es einen Kernanteil, und die Ablesung der Leptonen ist darauf definiert:
**K_q(a, b) = ⅓ + |Richtungsteil von a·b|² / (6·(Realteil von a·b)²)** (Richtungsteil = Komponenten e₇, e₁₅; das ist die Ablesung aus H247,
auf beliebige Norm verallgemeinert). Dass Quarkmassen so abzulesen sind, ist **eine Setzung dieser Notiz**, kein Bestand.

## Erwartung auf Papier (nicht blind)
- Auf ψ-festen quadratischen Formen wirken alle Tausche gleich: ψ^k und S(θ₀) sind dort Phasen und fallen heraus, übrig bleibt C.
- a·b liegt für a, b ∈ V_c im Leptonblock (V_c ⊕ H_n sieht wie eine Unteralgebra aus); nicht nachgerechnet.
- K_q ist unter Vertauschen a ↔ b und unter b ↦ −b unverändert. Es ist deshalb zu erwarten, dass K_q den Drehsinn von J_c (Up gegen Down) nicht
  sieht.
- **Blind:** Zahl und Zerlegung der ψ-festen Formen, wohin a·b wirklich fällt, die Werte von K_q auf tauschfesten Feldern und ob sie festliegen.

## Schritte (k563 Python, k563b Wolfram exakt)
- **Teil A (Zählung).** Dimension der ψ-festen Vektoren im farbigen Block und in jedem V_c. Dimension der ψ-festen quadratischen Formen (ganzer
  Block, je V_c). Wirkung der fünf Tausche aus H322 und von J3 auf diesen Formen: gleich? Zerlegung in gerade und ungerade Formen.
- **Teil B (Produkt).** Für a, b ∈ V_c (gleiches c) und für a ∈ V_c, b ∈ V_c′ (c ≠ c′): In welchem Block liegt a·b? Ist der Kernanteil für
  generische Felder ungleich null? Ist K_q(ψa, ψb) = K_q(a, b)?
- **Teil C (Tausch).** Für jeden der fünf Tausche: a, b aus dem festen Raum von X in V_c (zwei Dimensionen, also je ein Winkel). K_q als
  Funktion der zwei Winkel: ein Wert, endlich viele, oder ein Kontinuum? Hängt die Wertemenge an der Wahl des Tauschs? Sonderfälle: b = a,
  b = J_c·a, b aus dem (−1)-Raum von X.
- **Teil D (Zahl und Ladung).** Falls Teil C endlich viele Werte gibt: Abstand zu K_d, K_u in σ, mit Kontrolle (dieselbe Zählung an 13
  verschobenen Zielen im Bereich 0,5 bis 1). Abhängigkeit von K_q vom Drehsinn von J_c: K_q(a, J_c a) gegen K_q(a, −J_c a) und K_q(J_c a, a).

## Kriterien (fest)
- **K1:** Kein ψ-fester Vektor im farbigen Block; ψ-feste quadratische Formen gibt es; alle fünf Tausche wirken auf ihnen gleich.
- **K2:** a·b liegt für a, b aus demselben V_c im Leptonblock, mit Kernanteil ungleich null für generische Felder, und K_q ist ψ-fest.
- **K3:** Auf tauschfesten Feldern nimmt K_q einen Wert oder endlich viele an, unabhängig von der Wahl des Tauschs.
- **K4:** Ein Wert liegt innerhalb 3σ von K_d oder K_u, die Kontrolle hebt ihn vom Zufall ab (höchstens 1 von 13 verschobenen Zielen getroffen),
  und die Werte lassen sich den Ladungsklassen zuordnen.

## Urteil (fest)
- **trägt:** K1 bis K4.
- **trägt teilweise:** K1 und K2 erfüllt (es gibt eine kopienfeste Größe mit der Form von K), K3 oder K4 nicht.
- **widerlegt:** K1 oder K2 nicht erfüllt (die Produkt-Lesart gibt keine kopienfeste Größe mit der Form von K).

## Grenzen (vorab)
Nur das Sedenionen-Produkt als quadratische Bildung, nur Felder aus einem oder zwei Bildräumen, nur reelle Felder. D_θ ohne Massenterm und
Kopplung. Ein Treffer in K4 wäre nachträglich gefunden und käme nicht ins Register.
