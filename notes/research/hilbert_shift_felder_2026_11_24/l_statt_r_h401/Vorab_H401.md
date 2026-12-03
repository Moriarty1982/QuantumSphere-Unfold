# H401 · Muss die hermitesche Ablesung von G der Hand der Feldgleichung folgen (L statt R), und welche Bestandswahl ist L/R? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „L statt R prüfen“ (nach H400). Hypothese, Kriterium und Urteil schreibt das starke
Modell. Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **H400:** L(e₈)·G hat auf S = Kern ⊕ drei Generationsebenen das W-Spektrum ½(3, −1, −1, −1), spurfrei und G-invariant. R(e₈)·G hat ½(3, 1, 1, 1).
  - Auf dem Kern gilt L(e₈) = R(e₈).
  - Auf den Richtungen gilt L(e₈) = 2G = −R(e₈) (H295).
  - Gesetzt bleiben „L statt R“, die Modenbasis und die Zuordnung des Kerns.
- **H267 (r78.10):** Die Feldgleichung legt ihre eigene Hand fest (links): G = −3/2 L(e₈) auf dem Kern, +½ L(e₈) auf den Richtungen, Verhältnis −3 : +1.
  - Für die Flavour-Ströme gibt es zwei Lesarten:
    - A: Brannen-Phase, gleiche Hand, Verhältnis −3.
    - B: Phase je Kante, Händigkeitsregel, Verhältnis +3.
  - Keine Lesart ist erzwungen.
- **H295:** Beim ℂ-linearen Wörterbuch (dasselbe i für Brannen-Phase und Flavour-Algebra) fällt ε heraus und es gilt σ = ℓ. Das i := −2G aus H293 war antilinear.
- **Seed-Liste:** S5 „Hand von G = Hand von D_θ“ (H345).
- **Z2 (H380, H395):** Die Zeitumkehrungen exp(a L(e₈) + b R(e₈))·C kehren alle G um. Die Konjugation tauscht links und rechts: C L(x) C = R(x̄).

## Vorab-Analyse (nicht blind)
- Das Vorzeichen auf den Richtungen in H400 (L: −½, R: +½) ist genau das Verhältnis −3 gegen +3 aus H267.
- **Vermutung:** L/R in H400 ist dieselbe offene Wahl wie A/B in H267. A gehört zur gleichen Hand und damit zum W-Spektrum.

## Hypothese
Die Wahl L statt R ist im Bestand schon entschieden, und zwar durch das ℂ-lineare Wörterbuch von H295. Mit einem einzigen i für Phase und Algebra gilt:
- Die hermitesche Ablesung von G nutzt dasselbe i, mit dem die Feldgleichung G bildet. Das ist L(e₈) (H267 T1, H288 G = −L(e₈)(½ + J)).
- Daraus folgt Lesart A und das W-Spektrum.
- R entspräche dem antilinearen Wörterbuch bzw. Lesart B. Nach H295 ist dieses Wörterbuch nicht das verträgliche.

Dann fiele die W-Setzung „Abzug des Eigenanteils“ (= L statt R) auf eine Bestandsentscheidung zurück. Der Abzug wäre hergeleitet, sofern die Zuordnung des Kerns gegeben ist.

## Vorwissen geprüft
- H267 (r78.10, `v4100-post-release-layers.tex` Z. 11383 ff.; Tabelle Z. 11465).
- H288, H247, H290, H293, H295 (Kantenströme, ℂ-lineares Wörterbuch, σ = ℓ).
- H345 (S5).
- H380, H385, H392, H395 (J_B, C, Z2, Kern-D4).
- H278 (G unterscheidet Seiten an der Spiegelwand).
- v5-r01.1 (bedingte Chiralitätsauswahl).
- H400 (L·G gegen R·G).

## Test
- **A (blind) · Komplexe Strukturen auf S:**
  - Alle Bestandsoperatoren J mit J² = −1 auf S, die mit G vertauschen: L(e₈), R(e₈), die ℂ-Struktur aus H290, das ℂ-lineare i aus H295, das antilineare i = −2G aus H293, G/|G| (Polarteil), Kombinationen exp(a L + b R).
  - Je J die hermitesche Ablesung J·G (bzw. −J·G) auf S, mit Spektrum, Spur und Typ (3, −1³) oder (3, 1³).
- **B (blind) · Zuordnung zu den Wörterbüchern:**
  - Wie hängen L/R mit der ℂ-linearen und der antilinearen Ablesung aus H295 zusammen? Dazu die Kantenströme aus H293/H295 mit beiden J bauen und die Prüfgleichung (Rest² = cos² 6δ, σ = ℓ) für beide auswerten.
  - Mit welchem J ist das Wörterbuch ℂ-linear?
  - Mit welchem J ist das Verhältnis Kern zu Richtungen −3 (H267 Lesart A), mit welchem +3 (Lesart B)?
- **C (blind) · Zuordnung zu Z2, C und S5:**
  - Bildet C (bzw. T1 aus H322, J_B) die L-Ablesung auf die R-Ablesung ab, gegebenenfalls mit G → −G?
  - Ist der Tausch L ↔ R dieselbe Operation wie die Wahl J_B gegen C (H395) bzw. 45° gegen 0°?
  - Hängt er an S5 (Hand von G = Hand von D_θ)?
- **D:** Tabelle J × (im Bestand? | ℂ-linear? | Lesart A/B | Spektrum-Typ | Bezug zu Z2/S5/SÂ).

## Kriterium
- **trägt:** Das ℂ-lineare Wörterbuch aus H295 (oder eine andere Bestandsregel, die unabhängig von W ist) erzwingt J = L(e₈) für die Ablesung von G, und R gehört zu einer im Bestand ausgeschlossenen Ablesung. Dann ist der Abzug des Eigenanteils hergeleitet (bei gegebener Zuordnung des Kerns).
- **trägt teilweise:** L ist durch eine Bestandsregel bevorzugt, R ist aber unter einer anderen ebenso verträglich. Oder L/R ist dieselbe Wahl wie ein schon gesetzter Eintrag (S5, Z2, SÂ, Lesart A/B von H267). Dann ist es eine Umbenennung auf einen bestehenden Eintrag.
- **widerlegt:** Beide Ablesungen sind unter allen Bestandsregeln gleich zulässig, und L/R ist eine neue, unabhängige Wahl.

## Seed-Liste
Senken könnte der Test keinen gezählten Eintrag direkt. Fällt L/R mit S5 oder Z2 zusammen, hängt die W-Setzung an einem gezählten Eintrag, und die Zahl bleibt gleich. Bei „trägt“ fällt eine W-Setzung (außerhalb der Zählung) weg.

## Werkzeuge
- Python/SymPy `k629_test_h401.py` → `k629_out.txt`. G, Kantenströme und Prüfgleichung kommen aus `../lage_vertraeglich_h295/k512_test_h295.py` und `../eigenanteil_spurfrei_h400/k628_test_h400.py`.
- Wolfram-Gegenprobe `k629b_gegenprobe.wl` → `k629b_out.txt`.
- Kein Qiskit.
