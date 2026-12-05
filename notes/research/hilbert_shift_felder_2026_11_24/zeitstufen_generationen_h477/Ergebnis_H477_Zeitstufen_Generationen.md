# Ergebnis H477 (k707): Die Stufen mit gemeinsamer Zeit sind zwei, nicht drei; die drei Kopien sind drei Stellen auf der Uhr von G und entstehen am Schritt, an dem die gemeinsame Zeit endet

**05.12.2026. Vorab-Notiz `Vorab_H477_Zeitstufen_Generationen.md` (Commit 0d35c2e, Nachtrag e549f71, beide vor der Rechnung). Skript
`k707_test_h477.py`, Ausgabe `k707_out.txt`; Gegenprobe `k707b_gegenprobe.wl`, Ausgabe `k707b_out.txt`. Urteil: trägt teilweise** (K1, K2,
K3, K4 verfehlt, K5 erfüllt; nach der Vorab-Regel „K5 erfüllt bei verfehltem K1 und K3“). **Teilweise nicht blind:** Teil A für die
L-Fassung (H473), Teil C und die Herleitung in Teil E (v̄² ∝ v) standen vorab auf Papier, ebenso das Bild von ψ auf ℍ_t (Nachtrag). **Blind**
waren die R-Fassung in Teil A, die Abzählung in Teil B (18 Elemente × 35 Tripel), Teil D vollständig und die numerische/exakte Zählung in Teil E.
**Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Die Generationszahl ist kein eigener Eintrag; B4 und OP3 bleiben offen.

Anlass, Marc 05.12.2026 15:08: „bisher haben wir aber die 3 hart setzen müssen, so könnten wir zumindest sagen das es die mächtigkeit der
menge der zeitrichtungen“.

## Werkzeuge und Kontrollen
- Python (numpy, scipy `expm`, `minimize_scalar`), Turm wie k253/k703, 𝕊 mit G, g, ψ, τ wie k517/k568. Wolfram Language exakt über den
  Wolfram-MCP-Server: Blöcke des Abstiegs (L und R, n = 2, 3, 4), Abschlussbedingung der Kopien je Verdopplung symbolisch in (t₁, t₂),
  Automorphismen im Fluss exp(tX) für X = G, R(e₈), L(e₈), −2G (Solve über ℝ), ψ auf e₁, e₈. Alle gemeinsamen Aussagen stimmen. Warnungen
  nur `Symbol::undefined2` des MCP-Werkzeugs (Vorprüfung globaler Symbole), keine Auswertungsfehler. Qiskit nicht eingesetzt (keine
  Schaltung, kein Messablauf), HDL-Vergleich nicht einschlägig.
- L_e₁² + 1 = R_e₁² + 1 = 0 auf allen Stufen bis n = 4; g, ψ, τ Automorphismen der Ordnung 3 (Rest ≤ 6·10⁻¹⁶), κ: (a, b) ↦ (a, −b)
  Automorphismus der Ordnung 2; H138 reproduziert (Kopien bei 0°, 60°, 120°, Defekt ≤ 7·10⁻¹⁶, bei 30° 0,87).

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| A Zählung | Z_L = Z_R = {HS(1) = 1 + 1, HS(2) = 3 + 1}, also **2** Stufen; Bestand (Zeit = R der neuen Einheit e₈): unbeschränkt | K1: \|Z\| = 3 in der Bestands-Fassung | **verfehlt** |
| A Richtungen | Zeit-Einheiten in Im ℍ: Kugel S² (Basis 3); Bestand: eine Einheit, i = sign(c)·R(e₈) (H404) | K2: genau drei ausgezeichnete Zeitrichtungen | **verfehlt** |
| B Bijektion | 6 von 18 Elementen vertauschen die Kopien zyklisch; keines bildet eines der 35 Quaternion-Tripel zyklisch auf sich ab; ℂ, ℍ (Stufen) unter keinem kopienvertauschenden Element fest | K3: Element, das beides tut | **verfehlt** (0 Treffer) |
| C Schritt | Stufen-Dimensionen 1, 2, 4, 8, 16; τ Ordnung 3 auf fester Dimension | Stufenschritt wie g/τ | **nein** (analytisch) |
| D Fassung | Automorphismen im Zeitfluss: G bei t = 0, 4π/3, 8π/3 (Ordnung 3, vertauscht die Kopien zyklisch); −2G Ordnung 3; R(e₈), L(e₈), −R(e₈) nur t = 0 (Ordnung 1) | K4: Ordnung 3 für alle Erzeuger | **verfehlt** |
| E Kopien je Verdopplung | ℂ → ℍ: alle Winkel (Kreis); ℍ → 𝕆: 3 (0°, 60°, 120°); 𝕆 → 𝕊: 3 (0°, 60°, 120°); exakt: Bedingung t₂(3t₁² − t₂²) = 0 ab ℍ, keine bei ℂ | K5: ∞, 3, 3 und Wechsel gleichzeitig mit dem S6b-Rest | **erfüllt** |

Teil A im Einzelnen: Am Schritt ℍ → ℂ ist der b-Block der Zeit der unteren Zeit gleich (L-Fassung mit b ↦ b, R-Fassung mit b ↦ b̄); ab
𝕆 → ℍ weicht er in beiden Fassungen und beiden Identifikationen um 2 ab. HS(0) = 0 + 1 trägt keine Zeit (S6, c ≠ 0 unmöglich). „Stufe 1 + 1
bis 3 + 1“ sind im Turm **genau zwei** Elemente, weil die Stufen die Dimensionen 2ⁿ haben (2 + 1 kommt nicht vor). Drei erhält man nur, wenn
man HS(0) mitzählt, also eine Stufe ohne Zeitrichtung (Umzählen, nicht gedeckt).

## Warum es so ausgeht
- **Stufen und Kopien sind verschiedene Arten von Mengen.** Die Stufen ℝ ⊂ ℂ ⊂ ℍ ⊂ 𝕆 sind ineinander geschachtelt und verschieden groß; kein
  Automorphismus bildet eine auf eine andere ab. Die drei Kopien sind gleich große Unteralgebren derselben Stufe 𝕊 (gemeinsam nur die 1), die ψ
  zyklisch vertauscht. Eine natürliche Bijektion bräuchte ein Element, das auf beiden Seiten dieselbe Permutation macht; das gibt es nicht.
- **Die Zeitrichtungen sind keine endliche Menge.** In der L-Fassung ist jede Einheit u ∈ S² ⊂ Im ℍ eine Zeitrichtung; „drei“ ist nur eine
  Basiswahl und gleich der Zahl der **Raum**richtungen von 3 + 1. Im Bestand gibt es eine Zeit-Einheit (S6, H404).
- **Was ψ auf der Stufe 3 + 1 mit Bestandszeit tut (Nachtrag, nicht blind, gerechnet):** ℍ_t = span{1, e₈, e_a, e_{a+8}} ist für jedes a ein
  Quaternion-Tripel, ψ lässt e₈ fest und dreht span{e_a, e_{a+8}} um −120°. Die drei Kopien schneiden ℍ_t in drei Geraden unter 60°, **senkrecht
  zur Zeit**, und ψ vertauscht sie zyklisch (Bahn von e₁: 0°, 60°, 120° → Kopien 0, 1, 2). Die Generationen sind dort drei Raumgeraden, die der
  Zeitschritt ineinander dreht, keine drei Zeitrichtungen.

## Lesart
- **Antwort auf die Frage des Autors:** Die 3 ist nicht die Mächtigkeit der Menge der Zeitrichtungen und nicht die der Stufen mit gemeinsamer
  Zeit (das sind zwei). Die Zahl der Kopien ist schon in H138 erzwungen (Im z³ = 0); gesetzt bleibt, dass Kopie = Generation (OP3) und welche
  Kopie welche Generation ist (B4). Daran ändert dieser Test nichts.
- **Was sich ehrlich über Zeit und die 3 sagen lässt (Teil D, blind):** Unter der Zeit des Bestands (Fluss von G, S6) gibt es genau drei Zeitpunkte
  je Umlauf, an denen der Zeitschritt eine Symmetrie von 𝕊 ist (t = 0, 4π/3, 8π/3), und diese vertauschen die drei Kopien. Die Generationen sind
  so gelesen **drei Stellen auf der Uhr von G** (das ψ aus H300, ψ = exp(4π/3·G), jetzt als einzige nicht triviale Symmetrie im Zeitfluss).
  Das hängt an der Fassung: Mit R(e₈) oder L(e₈) allein als Zeit gibt es nur t = 0. Die Dreizahl braucht die Mischung ½ L(e₈) + R(e₈) von G
  (Gewichte ½ : 1, H288), also Kern 3/2 gegen Richtungen ½.
- **Gemeinsame Wurzel (K5, Herleitung nicht blind, Zählung blind):** Die Kopienbedingung v̄² ∝ v (Im v³ = 0) und das Ende der gemeinsamen Zeit
  (b-Block R_u ≠ L_u) kommen beide aus yx ≠ xy in der unteren Stufe. Bei ℂ (kommutativ) gibt es einen Kreis von Kopien und gemeinsame Zeit;
  ab ℍ gibt es genau drei Kopien je Verdopplung und keine gemeinsame Zeit mehr. Die erste Dreierwahl entsteht also genau beim ersten Schritt
  über 3 + 1 hinaus. Das ist dieselbe Ursache, keine Gleichheit der Mengen.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag betroffen; B4 (Zuordnung Generation → Kopie) bleibt, OP3 offen.

## Mögliche nächste Frage (nicht gerechnet, nur mit neuer Vorab-Notiz)
Für welche Mischungen X = a·L(e₈) + b·R(e₈) enthält der Zeitfluss eine Symmetrie der Ordnung 3? Wenn nur das Verhältnis von G (Kern 3 : 1
gegen die Richtungen) sie gibt, wären „drei Kopien als Zeitstellen“ und die Gewichte ½ : 1 von G (H288) dieselbe Aussage.
