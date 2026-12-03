# H402 · Ist W auf „Kern ⊕ drei Generationen“ (H400) dasselbe wie W auf „Sondenpaar + Kerndublett“ (H394–H396)? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „Zuordnung des Kerns prüfen“ (nach H401). Hypothese, Kriterium und Urteil schreibt das
starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Zwei Lesarten von W
- **(I) Vier-Moden-Lesart (H394–H396):**
  - Vier reelle Moden (A, B, e₀, e₈), Ω = g(J₄ − 1).
  - Der 3g-Eigenvektor ist der Gleichvektor (A + B + e₀ + e₈)/2. Legt man den Kern zusammen, ergibt er v = (1, 1, √2)/2 mit p = (e₀ + e₈)/√2, dem Kern-45°-Zustand.
  - Der 135°-Zustand (e₀ − e₈)/√2 liegt im −g-Raum (H395: Ψ_⊥ = Kern, innerer Block J_B).
- **(II) G-Lesart (H400):**
  - M = L(e₈) · G auf S = Kern ⊕ drei Generationsebenen (reell 8-dim), W = 2g · M.
  - Reell hat M die Eigenwerte 3/2 auf dem ganzen Kern span{e₀, e₈} (zweifach) und −½ auf den sechs Richtungen.
  - Der 3-Eigenraum ist der Kern selbst.

## Vorab-Analyse (nicht blind)
- In (II) liegt span{e₀, e₈} ganz im 3-Eigenraum. In (I) liegt (e₀ − e₈)/√2 im −1-Raum.
- Bezeichnen e₀ und e₈ in beiden Lesarten dieselben Kernvektoren von 𝕊 und ist M derselbe Operator, dann sind (I) und (II) **unverträglich**.
- Ein M-invarianter reeller 4-dim Teilraum mit Spektrum ∝ (3, −1, −1, −1) enthält aus dem Kern genau eine Richtung (z. B. die 45°-Richtung) und drei Generationsrichtungen. Die Sonden A, B müssten dann Generationsrichtungen sein, und die 135°-Richtung fiele heraus.
- Offen und blind ist, ob ein Bestandsoperator die beiden Lesarten trotzdem verbindet. Gemeint ist etwa M plus ein Kernterm vom Typ J_B, der den Kern in 45° und 135° spaltet, oder eine Identifikation der Sonden mit Generationsrichtungen.

## Hypothese
(I) und (II) sind dieselbe W-Struktur. Dazu gibt es im Bestand
- eine Identifikation der OP5-Sonden A, B mit zwei Generationsrichtungen und
- einen Kernterm, der in (II) die 135°-Richtung auf −1 bringt, ohne die G-Invarianz zu brechen.

Dann wäre die Zuordnung des Kerns keine eigene Wahl, und Ψ_⊥ = Kern (H395) und „Kern = 3-Mode“ (H400) wären zwei Ansichten derselben Konstruktion.

## Vorwissen geprüft
- H394 (Ψ_⊥ zweidimensional), H395 (Ψ_⊥ = Kern, Block J_B, w ∝ (1, 1)), H396 (Summenfeld).
- H397–H399 (Kopien, D4, Einbettung).
- H400 (M = L(e₈)G, W-Spektrum), H401 (L gegen R, Uhr von G).
- H393 (keine Bestandsabbildung Kern → Triade; C ↔ S gesetzt), H385 (kein gemeinsamer Operator Kern/Triade).
- H384 (Zuordnung C ↔ S nicht im Bestand).
- OP5-Sonden: `native-operator-link.tex`, `analysis/OP5_*`, 𝓜₁₆ auf im ℂ (H394 Katalog).
- H293/H295 (Generationsrichtungen, Komplement der Strom-Geraden).

## Test
- **A (Katalog):** Gibt es im Bestand eine Identifikation der OP5-Sonden (Zwei-Sonden-Bild, im ℂ, Sonden-Koframe H381) mit Generations- oder Kopienrichtungen von 𝕊? Fundstellen; C ↔ S (H384/H393) ausdrücklich einbeziehen.
- **B (nicht blind) · Unverträglichkeit:**
  - Für M auf S: Spektrum auf dem Kern, Lage von (e₀ ± e₈)/√2.
  - Alle M-invarianten reellen 4-dim Teilräume mit Spektrum ∝ (3, −1, −1, −1). Welche Kernrichtung enthalten sie, und enthält einer e₀ und e₈ zugleich?
  - Der Gleichvektor in einer Basis aus einer Kernrichtung und drei Generationsrichtungen.
- **C (blind) · Brücken:**
  - Operatoren der Form M + κ K, mit K aus {J_B, C, L8|Kern, X_T, J_L} (auf den Kern beschränkt bzw. auf S fortgesetzt) und κ frei.
  - Gibt es ein κ, bei dem ein reeller 4-dim Teilraum mit e₀ und e₈ das Spektrum ∝ (3, −1, −1, −1) trägt, mit dem 3-Vektor gleich verteilt auf (Sonde₁, Sonde₂, e₀, e₈)?
  - Ist der Operator dann noch G-invariant? Ist κ im Bestand festgelegt?
  - Dazu Polynome in G und Produkte aus der Bibliothek (G, L8, R8, J_B, C, X_T), soweit auf S definiert.
- **D:** Tabelle Lesart/Brücke × (e₀, e₈ beide drin? | Spektrum | 3-Vektor gleich verteilt? | G-invariant? | Zusatzwahl).

## Kriterium
- **trägt:** Ein Bestandsoperator bzw. eine Bestandsidentifikation macht (I) und (II) ohne neue Wahl zu derselben W-Struktur, mit e₀ und e₈ als Kernvektoren in beiden Lesarten. Dann fällt die Zuordnung des Kerns als Setzung weg.
- **trägt teilweise:** Die Lesarten stimmen nur nach einer benannten Zusatzwahl überein, etwa einem Kernterm mit gesetzter Stärke κ, der Identifikation „Sonden = Generationsrichtungen“ oder dem Weglassen der 135°-Richtung.
- **widerlegt:** (I) und (II) sind unverträglich (wie vorab erwartet), und kein Bestandsoperator überbrückt sie. Dann muss zwischen „Ψ_⊥ = Kern“ (I) und „Kern = 3-Mode“ (II) gewählt werden.

## Seed-Liste
Senken könnte der Test keinen gezählten Eintrag; die W-Setzungen stehen außerhalb der Zählung. Die Zahl bleibt in jedem Fall gleich.

## Werkzeuge
- Python/NumPy bzw. SymPy `k630_test_h402.py` → `k630_out.txt`. M, S und die Kernoperatoren kommen aus `../eigenanteil_spurfrei_h400/k628_test_h400.py` und `../l_statt_r_h401/k629_test_h401.py`.
- Katalog `k630_katalog.md`.
- Wolfram-Gegenprobe `k630b_gegenprobe.wl` → `k630b_out.txt`.
- Kein Qiskit.
