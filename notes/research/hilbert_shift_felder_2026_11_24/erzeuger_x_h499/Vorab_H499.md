# Vorab-Notiz H499 · Woher kommt der Erzeuger X der Drehungsform? Ist er ein Objekt des Bestands oder Störungsrechnung erster Ordnung?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (K0 Kontrolle; K1 folgt analytisch aus H272 A2, siehe unten; zu K2/K3 ist eine
Erwartung notiert). Anlass: Der Autor wählte am 06.12.2026 um 06:35 MEZ die Karte „Woher kommt der Erzeuger X? (H499)“. Hypothese, Kriterien, Vorwissen
und Urteil: Fable. Rechnung, Gegenprobe und Notizen: kleines Modell. Skript `k730_erzeuger_x_h499.py` (Python, sympy exakt, mpmath, numpy; Bausteine aus
`notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py` und aus k729), Gegenprobe `k730b_gegenprobe.wl` (Wolfram).

## Frage
H498: Die volle Massenmatrix lässt sich als M_D = e^{iX} C₀ e^{−iX} schreiben (X senkrecht zum Kommutanten von C₀, i[X, C₀] = P), mit exakt dem Spektrum
von C₀ und einer zum Register gleichwertigen Mischung. X ist aber kein Strom (28,1 % in G_anti, 71,9 % in G_sym). Frage: Ist X ein Objekt, das der Bestand
ohne die Massenlücken angibt (dann folgt die Drehungsform als eigene Regel)? Oder ist X nur ad(C₀)⁻¹ P, also die Störungsrechnung erster Ordnung der
additiven Form, in der die Kehrwerte der Massenlücken stehen (dann ist die Drehungsform eine Umschreibung der additiven Form und keine eigene Regel)?

## Vorwissen geprüft
- H272 A2 (`*h272*/Ergebnis_H272_Bit_Spiegel.md`, exakt): In der Basis D = diag(1, −1, 1) ist T die reine Verschiebung S,
  C = 1 + (ρ/√2)·[cos δ·(S + Sᵀ) + sin δ·(1,1,1)·L] und P = s·(2√2/3)·Δo·L mit den Spin-1-Matrizen (L_k)_ab = −iε_kab. Das Elektron ist die Achse
  n̂ = (1,1,1)/√3, μ und τ die zwei Umlaufzustände. P ist ein Querfeld B ⊥ n̂. In erster Ordnung kippt der Elektron-Vektor um
  δe = −Δg·B + i·ḡ·(B × n̂) mit Δg = +0,720, ḡ = −1,148 (Kehrwerte der Massenlücken). Daraus folgt (nicht blind): X besteht aus einem Vektorteil
  (Drehung, Strom) und einem Tensorteil der Form {n̂·L, b·L}, und die Gewichte sind Kehrwerte von Massenlücken.
- H272 B2: C + P = Ω·[1 + H(r, Φ)]·Ω† (Kantenbeträge und Ortsphasen); die Wirkung der Störung sitzt fast ganz in den Kantenbeträgen.
- H272 A3: ohne Störung sin²θ₂₃ = ½ und δ_CP = 90°. H498 K3: nur der Stromanteil von X exponiert gibt ebenfalls sin²θ₂₃ = 0,5 und δ_CP = 90° exakt.
- H498: X eindeutig, ‖X‖ = 0,08687, Bruchteile 0,280873 / 0,719127; Strom-Operatoren der Algebra-Seite antilinear.
- H261 (Versatz-Lesart, κ = 4√(2/3)·sin(φ/2)), H263 (Lage a), H246 (G_anti, G_sym), H173/H269 (TM1-Baum, N̂ reell).
- Suche nach einem Vorbefund „Tensorteil“, „Quadrupol“, „{n̂·L“, „Kehrwerte der Massenlücken“ außerhalb von H272: Das kleine Modell wiederholt die Suche und
  trägt Fundstellen in `k730_fundstellen.md` ein; beantwortet ein Fund die Frage schon, wird das vor der Rechnung gemeldet.
- Gesamtbild: Mischung der Leptonen (OP4), Koide (Z2, OP3). Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Basis D wie H272 A2. C₀ = C(1, δ₀) mit δ₀ = 2π/3 + π/12 − φ; Eigenwerte λ₀ (Achse n̂), λ₊, λ₋ (Umlaufzustände); P = B·L mit B ⊥ n̂ (aus κ, a, s des
Registers). X aus H498. Mischung wie in k729 (Neutrino-Seite unverändert, `Nhat`, `angles`).

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** X, ‖X‖ und die Bruchteile aus H498 sowie die Form von C und P aus H272 A2 werden reproduziert (Reste < 10⁻¹²).
  Scheitert K0, ist der Lauf ungültig.
- **K1 (nicht blind, exakt): geschlossene Form.** X = α·(b₁·L) + β·{n̂·L, b₂·L} mit b₁, b₂ ⊥ n̂ aus B und B × n̂, und α, β sind Kombinationen der
  Kehrwerte der zwei Lücken 1/(λ₊ − λ₀) und 1/(λ₋ − λ₀) (Mittel und halbe Differenz). Kriterium: Rest der Darstellung exakt 0 (sympy) und die Bruchteile
  28,1 % / 71,9 % folgen aus α und β. Zusätzlich wird ausgegeben, wie α, β und der Bruchteil von der Phase δ abhängen (Tabelle über δ bei festem P).
- **K2 (blind): Reicht eine Drehung aus Strömen?** Klasse R: W = exp(i·t·û·L) mit beliebiger Richtung û und beliebigem Winkel t (reelle Drehung, drei
  Parameter), M = W C₀ W†. Gesucht wird über die ganze Klasse der kleinste Abstand zum Register. Kriterium „im Fenster“: sin²θ₁₂, sin²θ₁₃, sin²θ₂₃ je
  höchstens 2σ von der Messung und δ_CP höchstens 5° vom Registerwert 101,5°. Erwartung (Vermutung von Fable, nicht blind): sin²θ₂₃ = ½ und |δ_CP| = 90°
  für die ganze Klasse, also nicht im Fenster für δ_CP.
- **K3 (blind): Grund.** Falls K2 für die ganze Klasse sin²θ₂₃ = ½ und |δ_CP| = 90° gibt: exakte Begründung (welche Symmetrie von C₀, der reellen
  Drehung und N̂ das erzwingt) mit symbolischer oder hochgenauer Probe an mindestens 1000 zufälligen (û, t). Falls nicht: Bereich der erreichbaren Werte.
- **K4 (blind): Drehung plus Ortsphasen.** Klasse RΩ: W = Ω·exp(i·t·û·L) und W = exp(i·t·û·L)·Ω mit diagonalen Phasen Ω (zwei Parameter mehr). Kleinster
  Abstand zum Register und ob das Fenster erreicht wird; die nötigen Parameter werden angegeben und mit den Ortsphasen aus H272 B2 (0°; 2,09°; 1,08°)
  verglichen.
- **K5 (blind): Was trägt der Tensorteil?** Mischung mit nur dem Vektorteil, nur dem Tensorteil und beiden; und die Abhängigkeit der Mischung der vollen
  Drehungsform, wenn man β künstlich auf 0 bis zum vollen Wert hochfährt (fünf Schritte). Nur Bericht.

## Urteil, vorab festgelegt
- **trägt:** Es gibt in der Klasse R oder RΩ einen Punkt im Fenster, dessen Parameter ohne Anpassung aus Bestandsgrößen folgen (Winkel aus φ, Richtung aus
  der Lage a, Phasen aus H272 B2), ohne Massenlücken. Dann ist X durch ein Bestandsobjekt ersetzbar und die Drehungsform eine eigene Regel.
- **trägt teilweise:** Die Klasse R oder RΩ erreicht das Fenster, aber nur mit angepassten Parametern.
- **widerlegt:** Keine der Klassen erreicht das Fenster. Dann ist X = ad(C₀)⁻¹ P mit den Kehrwerten der Massenlücken (K1) nicht durch ein Objekt ohne
  die Lücken ersetzbar, und die Drehungsform ist eine Umschreibung der additiven Form.
Sollte ein Fall auftreten, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Das Register bleibt unverändert. Auch bei „widerlegt“ bleibt richtig, dass P in erster Ordnung eine Drehung ist (H498 K1); nur folgt
daraus keine eigene Regel. Die Frage, warum P additiv in die Massenmatrix kommt, bleibt dann offen.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Der Test kann keinen Eintrag streichen. Er kann die Anmerkung zu Z2 (H496 bis H498) auflösen (bei „trägt“) oder
bestätigen.
