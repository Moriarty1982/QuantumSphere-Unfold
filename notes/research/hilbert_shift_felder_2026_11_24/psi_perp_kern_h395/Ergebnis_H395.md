# H395 · Trägt die dritte Triadenkomponente Ψ_⊥ den Kern span{1, e₈}? Ergebnis

03.12.2026. Vorab: `Vorab_H395.md` (ca2e604, vor der Rechnung committet).

Rechnungen:
- Python/SymPy exakt, aus den echten 16×16-Sedenion-Matrizen: `k623_test_h395.py` → `k623_out.txt`. Tabelle C steht am Ende.
- Wolfram-Gegenprobe über den MCP-Evaluator: `k623b_gegenprobe.wl` → `k623b_out.txt`. Rückgabewert Null. Die Warnungen sind nur Lint-Hinweise.
- Alle verglichenen Größen stimmen überein: charakteristische Polynome, Eigenwerte, Nullräume, Permutationsfamilien und B3.
- Kein Qiskit.

Konvention: Der W-Punkt heißt ε = g, χ = √2 g (Kopplung A–p wie in H382) und Spektrum ⊇ {3g, −g, −g}. Die Kopplung s–p ist dann 2g.

## Urteil: trägt teilweise

Mit Ψ_⊥ = Kern folgen die **Richtungen** aus dem Bestand: Ist der innere Block von Ψ_⊥ die Frame-Tausch-Spiegelung g·J_B und soll Ω unter J_B invariant sein (auf A, B trivial fortgesetzt), dann muss der Kopplungsvektor w ∝ (1, 1) sein. Das ist der Kern-45°-Zustand. Damit gilt ε = g ohne Spinbilanz, und der 135°-Zustand entkoppelt mit −g.

Die **Beträge** bleiben gesetzt. Keine Bestandsforderung macht den inneren Block gleich g oder |w| gleich g. Ebenso gesetzt bleiben die Wahl von J_B als innerem Block und „Ψ_⊥ = Kern“ selbst.

Die Erwartung der Vorab-Notiz, die Restwahl sei genau Z2, trifft nur verschoben zu:
- Welche Kernspiegelung den inneren Block bildet, entscheidet zwischen 45° und 0°. J_B gibt den W-Punkt bei 45°, C gibt ihn bei 0° (w ∥ e₀).
- Beide Zweige von Z2 erreichen also den W-Punkt. W wählt Z2 nicht und wird von Z2 nicht gewählt. Die Frage „welcher Block“ ist die Frage Z2 in neuer Gestalt.

## A · Kernblöcke (Kontrollen exakt)
Kontrollen: J_B|Kern = X|Kern = σ_x, C|Kern = diag(1, −1), J_L|Kern = 1, L8|Kern = 90°-Drehung, G|Kern = [[0, 3/2], [−3/2, 0]], i·L8 = σ_y.

| innerer Block | ε(w) | W-Punkt |
|---|---|---|
| g·J_B (= X) | 2w₀w₈/\|w\|² · g | nur w = ±g(1, 1): Spektrum {3, −1, −1, −1}; (1, −1) gibt ε = −g; (1, 0) gibt ε = 0 |
| g·C | (w₀² − w₈²)/\|w\|² · g | nur w = (±√2 g, 0); e₈ entkoppelt, das ist die H382-Matrix |
| g·J_L (= 1) | g für jedes w | nominell ja für \|w\| = √2 g, aber das Spektrum ist {3, 1, −1, −1} (Rest +g statt −g) und es gibt keine Richtung |
| g·L8, g·G (antisymmetrisch) | 0 (reell) | nein |
| g·iL8 = σ_y | – | nur mit komplexem w = g(1, −i), das neu ist und nicht im Bestand steht |

## B · Symmetrien (innerer Block g·J_B)
- **J_B- bzw. X-Invarianz mit trivialer Fortsetzung auf A, B (e = +1):** nur w ∝ (1, 1). Der 135°-Zustand ist ausgeschlossen.
- **Mit Vorzeichen auf A, B (e = −1):** nur w ∝ (1, −1), kein W-Punkt. Das Vorzeichen e steht nicht im Bestand, die triviale Fortsetzung ist die nächstliegende.
- **Betrag:** in jedem Fall frei. Der W-Punkt liegt genau bei w = g(1, 1).
- **C, Kern-D4 (L8|K, C|K) und Fluss U_π, U_{π/2}:** antikommutieren mit σ_x bzw. kommutieren nicht mit ihm, also ist kein w erlaubt. Von der D4 bleibt nur das Zentrum {±1, ±J_B}.
- **J_L und U_{2π/3} = −1:** kein Zwang.

## B2 · Beträge
| Forderung | erzwingt | bleibt frei |
|---|---|---|
| (i) A ↔ e₀, B ↔ e₈ | g_AB = g_⊥⊥, w₀ = w₈ | \|w\|, Diagonale |
| (iii) J_B ⊕ σ_x(A, B) | w₀ = w₈, Diagonalen paarweise gleich | g_AB, g_⊥⊥, \|w\| |
| (i) + (iii) | g_AB = g_⊥⊥, w₀ = w₈, alle Diagonalen gleich | \|w\|, Diagonale |
| (ii) volle S₄ der vier Moden | alle Kopplungen gleich | nur Skala und Diagonale; W-Punkt bei Diagonale 0 |

Nur die volle S₄ gibt den W-Punkt, und sie steht nicht im Bestand. (i) setzt einen Frame-Tausch zwischen Sondenpaar und Kern voraus, der ebenfalls nicht im Bestand steht.

## B3 · Spin-Lesart
Die Einbettung C_v ↔ p = (e₀ + e₈)/√2 ist exakt: VᵀΩV ist die H382-Matrix, und der Dreiraum ist invariant. Daraus folgt:
- Das Kernspektrum ist das Spinspektrum plus {−g}.
- Die Gewichte sind ¼, ¼, ½ in beiden Lesarten.
- σ_x (Spin) und J_B (Kern) sind dieselbe Matrix in verschiedener Rolle. Im Spinbild ist σ_x die Kopplung A↑–C↓, im Kernbild der innere Block. Es ist also eine Einbettung, keine rollengleiche Identifikation.
- Spinbilanz (H382) und Kern-Lesart geben dasselbe ε = g.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet** (unter Ψ_⊥ = Kern und innerem Block g·J_B):
  - J_B-Invarianz mit trivialer Fortsetzung erzwingt w ∝ (1, 1), den Kern-45°-Zustand.
  - Daraus folgt ε = g und der entkoppelte 135°-Zustand bei −g.
  - Bei J_B erzwingt schon ε = g die Bedingung w₀ = w₈.
  - Die Kern-Lesart enthält die Spin-Lesart von H382 als invarianten Dreiraum.
- **Gesetzt:**
  - Ψ_⊥ = Kern.
  - J_B als innerer Block statt C oder J_L.
  - Stärke des inneren Blocks = g_AB.
  - \|w\| = g.
  - Diagonale 0.
  - Triviale Fortsetzung von J_B auf A, B.
- **Nachträglich:** Mit innerem Block C liegt der W-Punkt bei 0°. Die Wahl J_B gegen C ist die Wahl 45° gegen 0°, also die Gestalt von Z2 auf dem Kern.

## Seed-Liste
Die Zahl ist gleich geblieben. Die W-Setzung „dim Ψ_⊥ = 2“ (H394) ist zu „Ψ_⊥ = Kern, innerer Block J_B, Beträge gleich“ geworden. Die Richtung ist hergeleitet, die Beträge nicht. Das ist eine Umbenennung mit Teilherleitung und zählt nicht als Wegfall.

## Bilanz (Regel: zweimal in Folge „trägt teilweise“ zur selben Voraussetzung, H394 und H395)
| Test | hergeleitet | gesetzt danach |
|---|---|---|
| H382 | ε = g (Spinbilanz) | χ/g = √2 |
| H383 | Rang eins nativ | Vektor v |
| H384 | – | C ↔ S |
| H393 | Φ = ±1 eindeutig | Φ selbst (Konvention) |
| H394 | W ⇔ dim Ψ_⊥ = 2 und gleiche Kopplung | dim Ψ_⊥ = 2, gleiche Beträge |
| H395 | Richtung w ∝ (1, 1) aus J_B-Invarianz | Ψ_⊥ = Kern, Block J_B (⇔ 45° statt 0°), Beträge |

**Wohin die offene Wahl gewandert ist:** ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B statt C, gleiche Beträge).

**Was dabei gefunden wurde:** In jeder Lesart bleibt eine Gleichheit der Beträge („alle Paare gleich g“), die der Bestand nicht hat. Die Richtungswahl ist in der Kern-Lesart dieselbe wie Z2.

**Ist das Ziel selbst gesetzt?** Ja. Der Arbeitspunkt (3g, −g) bei z = 3g ist aus H379/H380 übernommen.

**Entsteht die Frage nur in einer gewählten Zerlegung?** Ja. In der Vier-Moden-Lesart ist der W-Punkt einfach „S₄-symmetrisch, Diagonale 0“. Die Frage „warum √2“ verschwindet dort, „warum S₄“ bleibt.

## Grenzen
- Gleiche Kopplung von A und B an den Kern ist vorausgesetzt.
- Nur reelle w, außer im σ_y-Fall.
- Keine Raumabhängigkeit, kein Koframe.
- Die Fortsetzung von J_B auf A, B wurde nur mit e = ±1 geprüft.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H395 mit Bilanz als Runde v5-r11 aufnehmen (Empfehlung). Die offene Wahl ist jetzt auf eine Gleichheit der Beträge und auf Z2 zurückgeführt.
(b) Mehrkern-Ablesung: Gibt eine Feld-Bilinearform mehrerer Kerne die S₄-Gleichheit der vier Moden?
(c) Den Frame-Tausch zwischen Sondenpaar und Kern (A ↔ e₀, B ↔ e₈) im Bestand suchen. Er würde g_AB = g_⊥⊥ liefern, aber |w| nicht.
