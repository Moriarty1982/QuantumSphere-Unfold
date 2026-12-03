# H400 · Zieht eine Regel des Bestands den Eigenanteil der Vier-Moden-Kopplung ab (b = −a)? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H400.md` (8f38dd5) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k628_katalog.md` (21 Zeilen mit Fundstellen).
- Rechnung: `k628_test_h400.py` → `k628_out.txt`. Die Tabelle E steht am Ende.
- Wolfram-Gegenprobe über den MCP-Evaluator: `k628b_gegenprobe.wl` → `k628b_out.txt`.
  - Rückgabewert Null.
  - Warnungen: nur `Symbol::undefined2` und `General::messages`.
- Python und Wolfram stimmen exakt überein. Kein Qiskit.

## Urteil: trägt teilweise

**Was trägt:**
- Der Bestand hat einen spurfreien Vier-Moden-Operator mit genau dem W-Spektrum. Er entsteht aus dem Erzeuger G, gelesen mit der Hand der Feldgleichung.
- H267 (r78.10) gibt G = −3/2 L(e₈) auf dem Kern und +½ L(e₈) auf den Richtungen, mit i = e₈ als Flavour-i aus der Feldgleichung.
- Die hermitesche Ablesung H = L(e₈) · G auf dem Raum S aus „Kern ⊕ drei Generationsebenen“ hat das Spektrum ½(3, −1, −1, −1). Jeder Eintrag ist komplex einfach.
- S ist exakt G-invariant (Leck 0), in beiden Lagen („keine Gerade“ und „Gerade“).
- Damit ist W = 2g · H: Die Diagonale ist nicht frei, sondern liegt am Nullpunkt des Erzeugers. Der Abzug des Eigenanteils ist **Spurfreiheit eines Erzeugers** und keine eigene Setzung.

**Was gesetzt bleibt:**
- **L statt R:** Die Ablesung mit R(e₈), also das gleichsinnige Bild ℂ ⊕ ℂ⁷ aus H247/H290, gibt ½(3, 1, 1, 1) mit Diagonale +. Der Bestand hat beide Bilder.
  - Die Wahl L hat einen Bestandsgrund: Sie ist die Hand der Feldgleichung (H267).
  - Ob die hermitesche Ablesung dieser Hand folgen *muss*, steht nicht im Bestand.
  - Diese Orientierung ist **nicht** SÂ: σ = ℓ hängt nicht an L/R. Eine Gleichheit mit Z2 ist nicht geprüft.
- **Modenbasis:** Der 3-Eigenvektor ist der reine Kern und nicht der Gleichvektor der Generationen.
  - Gleich gekoppelte vier Moden (S₄, H399) entstehen nur in einer gewählten Basis, in der der Kern gleich verteilt ist (Fourier-Basis zum Kern).
  - D4 → S₄ wird damit zur Wahl dieser Basis.
- **Zuordnung:** In W ist der Kern ein reelles Paar (e₀, e₈) von vier Moden und Ψ_⊥ (H395). Hier ist der Kern *eine* komplexe Mode, und die drei anderen sind Generationen. Die beiden Zuordnungen sind verschieden. Welche W meint, ist nicht entschieden.

## A · Katalog (Kern)
- **Abzug b → −a auf einer Moden-Kopplung:** Im Bestand nur für N = 2: der HC-Austausch σ_x = J₂ − 1 (`v490:623–624`, r28.1(c)) und das spurfreie Paar-H (`analysis/OP5_QAM_Residual_Lift.tex:4929` ff.). Für N = 4 gibt es keine Regel.
- **Konstantenabzüge ¼ und 5/4** (H288, H360, H303; H274, H368–H370) wirken auf Spektren einzelner Operatoren, nicht auf Kopplungsmatrizen.
- **Die Diagonale lassen stehen:**
  - H147 (`v5:574`) und H344(b) (`v5:597`).
  - Die Normalordnung in `HC_Quantum_State_Gravity` zieht nur das Vakuum ab.
  - `Triadic_Propagator_Identification.md:61, 80` verlangt ausdrücklich: Direktterme herleiten, nicht löschen (|N₁₂|² ≤ N₁₁N₂₂).
- **Spurfreiheit in OP5, HC, H190, H312, H223:** jeweils als Annahme oder Test, nicht hergeleitet.

## B · Bestandsformen unter den Regeln
| Form | Regel | b/a | Spektrum | W ohne Wahl? |
|---|---|---|---|---|
| λJ₄ (H147) | keine | 0 | {4, 0, 0, 0}λ | nein |
| λJ₄ | spurfrei bzw. Diagonale weg | −1 | {3, −1, −1, −1}λ | ja, aber die Regel ist für N = 4 nicht im Bestand |
| λJ₄ | −¼ bzw. −5/4 | −¼ bzw. −5/4 | – | nur bei λ = ¼ bzw. 5/4 (Stärke frei) |
| Lepton-Gram ½J₄ + ½V | keine | 1 | {5/2, ¾, ¾, 0} | nein |
| Lepton-Gram | spurfrei | −1 | {3/2, −¼, −¼, −1} | nein (D4-Rest √6/4) |
| Lepton-Gram | Realteil weg | – | {¾, ¾, ½, 0} | nein |
| Drei-Sonden-Block | jede Regel | – | – | ε bleibt frei |

## C · G-Route (der tragende Teil)
| Ablesung | Spektrum auf S (komplex einfach) | 3-Eigenvektor |
|---|---|---|
| L(e₈) · G (Hand der Feldgleichung, H267) | ½(3, −1, −1, −1) | reiner Kern |
| R(e₈) · G (ℂ ⊕ ℂ⁷, H247/H290) | ½(3, 1, 1, 1) | reiner Kern |
| L/R je Ebene gemischt (6 Fälle) | Typ ½(3, −1, −1, +1) | – |
| −G² | ¼(9, 1, 1, 1) | – |
| J₂₇₄ = −G² − 5/4 | (1, −1, −1, −1) | – |

Kontrollen:
- Auf den Richtungen gilt L(e₈) = 2G = −R(e₈) (H295).
- Reelle 4-dim-Varianten haben Leck √3 und P G P = 0. Ohne komplexe Struktur gibt es keine Form.
- Mit der vierten Komplementrichtung statt des Kerns entstehen nur ±½-Spektren.
- Die Prüfgleichung H293/H295 hat für gemischte Zuordnungen keine Lösung.

## D · Nullpunkt
- Der signierte W-Quotient (3g + s)/(−g + s) hängt von der Verschiebung s ab.
- Das 3 : 1 von G und ½ ln 3 = artanh ½ hängen am Erzeuger, dessen Nullpunkt fest ist (antisymmetrisch, G + s·1 ist kein Erzeuger).
- In der L-Ablesung ist der W-Quotient 3 : −1 **dieselbe Zahl** wie das 3 : 1 von G (H267/H288). Der Nullpunkt, den W braucht, ist der von G.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Spurfreiheit ⇔ Abzug des Eigenanteils, für jedes N.
  - L(e₈) · G auf Kern ⊕ drei Generationsebenen ist G-invariant, spurfrei und hat das W-Spektrum ½(3, −1, −1, −1), in beiden Lagen.
  - Der W-Nullpunkt ist in dieser Lesart der Nullpunkt von G.
  - Für N = 4 gibt es keine Regel, die auf Kopplungsmatrizen wirkt (λJ₄, Lepton-Gram).
- **Gesetzt:**
  - L statt R für die hermitesche Ablesung. Begründet durch die Hand der Feldgleichung, aber nicht erzwungen.
  - Die Modenbasis, in der der Kern gleich verteilt ist (D4 → S₄ in neuer Gestalt).
  - Die Zuordnung „Kern = eine Mode, Generationen = drei Moden“ statt „Kern = zwei von vier Moden“ (Ψ_⊥ = Kern, H395).
- **Nachträglich:**
  - Der Abzug des Eigenanteils und die S₄-Gleichheit trennen sich sauber: Das Spektrum (aus G) legt die Diagonale fest, die Basis legt die Gleichkopplung fest.
  - Der W-Quotient 3 : −1 ist in der L-Lesart das 3 : 1 von G. Damit steht W neben ½ ln 3 = artanh ½ (H271/H288).

## Seed-Liste
Die Zahl bleibt gleich (7 Zahlen, 2 Bits, 11 Setzungen); die W-Setzungen stehen außerhalb der Zählung. Die Setzung „Abzug des Eigenanteils“ wird zu „L statt R bei der Ablesung von G“. Das ist eine Umbenennung mit Teilherleitung über H267 und kein Wegfall.

## Bilanz (Strang W, H393–H400)
| Test | Urteil |
|---|---|
| H393 | widerlegt |
| H394–H397 | trägt teilweise |
| H398, H399 | widerlegt |
| H400 | trägt teilweise |

Die offene Wahl ist gewandert:

ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B, Beträge) → (N = 4, Eigenanteil) → D4 → S₄ → (L statt R, Modenbasis, Zuordnung Kern)

H400 ist der erste Test seit H393, der einen Teil von W an ein Bestandsobjekt bindet, nämlich das Spektrum an G. Dafür ist eine neue Zuordnungsfrage entstanden. Sie widerspricht der Lesart „Ψ_⊥ = Kern“ aus H395.

## Grenzen
- Der Katalog ist gezielt nach Stichworten gesucht, ohne Vollständigkeitsgarantie.
- Die OP5-Restnormen im Katalog sind zitiert, nicht nachgerechnet.
- Die Gleichheit „L/R ⇔ Z2“ ist nicht geprüft.
- Keine Raumabhängigkeit.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H400 mit Bilanz als Runde v5-r11 einbauen. Das ist die Empfehlung: Der Gewinn aus H400 (W-Spektrum = 2g · L(e₈)G) ist festgehalten, und die weitere Frage ist eine Zuordnung.
(b) **L statt R:** Muss die hermitesche Ablesung von G der Hand der Feldgleichung folgen? Dabei auch prüfen, ob L/R dieselbe Wahl wie Z2 (J_B gegen C) ist.
(c) **Zuordnung:** Ist W auf „Kern ⊕ drei Generationen“ (H400) dasselbe wie W auf (A, B, e₀, e₈) (H394–H396)? Welche Lesart passt zur Sondenkopplung?
