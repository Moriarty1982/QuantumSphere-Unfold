# Vorab-Notiz H345 (k572): Erzeugt der HC die Zeit, ist er sie, oder ist Zeit ein Feld, das er beim Spalten von Licht erzeugt? Und begründet die gemeinsame Uhr die Hand von G?

Stand 02.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Autor 02.12.2026, 07:54 und 07:55 MEZ, zur Weggabel
aus H343: „dann prüfen wir das, es könnte auch sein das der hc die zeit erst erzeugt, oder ganz verrückt, selbst die zeit ist“ und „wir
könnten auch testen ob zeit als solches nicht evtl. selbst ein feld ist was durch den hc erzeugt wird, sobald er licht spaltet“.
Bezug: OP4 (Vorzeichen von δ_CP), am Rand OP1 (Wand zu M) und OP2 (Hand von G). Nummern: H344/k571 sind im Thread „Zwei-Sonden-Bild der
Gravitation“ vergeben (Zweig geprüft); H345 und k572 gegen `main` und die offenen Zweige geprüft (frei).
**Wörterbuch dieses Tests:** Kopien-Wörterbuch; die Teile A bis D hängen an keinem Wörterbuch (nur G, D_θ und der HC).

## Vorwissen geprüft
- **H343 (k570):** Strom längs des Flusses von G exakt c·z; Phasenrate im Mittel c·sign(z); HC-Kette: E|z′| − |z| = max(m − |z|, 0);
  Vorzeichen nur relativ zur eigenen Zeit-Einheit; nachträglich: nur bei ±G und ±R(e₈) haben Kern und Richtungen dieselbe Zeit-Einheit.
- **H324 (k551):** HC als Messung auf dem Dublett der zwei Drehsinne, Kraus-Operatoren K± = diag(√((1±m)/2), √((1∓m)/2)); aus HS(0) exakt
  ½ : ½; z ↦ (z ± m)/(1 ± mz); nach einem Schritt ε = tanh(artanh(m)/2), für M ε = β_sym, m = 0,8440.
- **H311/H312:** HC als Projektor ½(1 + j), teilt in zwei gleiche Bereiche; läuft im Bestand in beide Richtungen; R stehende Welle.
- **H327 (k554):** D_θ f = ∂₀f + Σ L(u_i)∂_i f + L(e₈)∂₈f; f = S(c·x₀)·exp(c·x₈(½ + T₈))F₀ löst D_θ f = 0; Tiefenraten Kern +3c/2,
  Richtungen −c/2; Minkowski-Lesart: Kern und Richtungen lichtartig gegenläufig durch die Tiefe, reelles Feld = stehende Welle in der Tiefe;
  Richtung des Flusses ⇔ Orientierung der Tiefe. [G, L(e_i)] = L(e_{i+8}), [G, L(e₈)] = 0.
- **H276 (k493), H318 (k542):** An einer Spiegelwand gibt die Feldregel cosh s + j sinh s, Portgewichte im Verhältnis e^(−2s) (Frame-Leiter
  mit P bei η = 0, R bei ∞); die Spiegel-Lesart ist gleichbedeutend mit x₀ = it. **H275:** Tiefe in der Wand = Rapidität.
- **H267, H288:** Hand und Gewichte von G (Kern −3/2, Richtungen +½ in Einheiten von L(e₈)); Gewichte ½ : 1 eindeutig in den Wandmustern.
- **H317:** Tausch Drehung ↔ Schub (t ↦ it).
- Suche nach „Tiefe als HC“, „HC als Verschiebung“, „Zeit als Feld“, „Rapiditätsfeld“, „Mischung zweier Irrfahrten“, „Posterior“: kein
  Vorbefund, der die Verschiebung in der Tiefe von D_θ mit einem HC-Ausgang auf den Drehsinnen gleichsetzt oder die HC-Kette als Gemisch
  zweier unabhängiger Folgen schreibt. H276 Teil A enthält den Schub der Portgewichte längs der Tiefe unter der Spiegel-Lesart; das ist
  die nächste Fundstelle und wird im Ergebnis abgeglichen (dort liegt P bei Tiefe 0, hier R).

## Die drei Lesarten des Autors, als prüfbare Aussagen
Zustand ist die Bahn (F, Ḟ) mit den zwei Drehsinnen A, B (∂₀A = cGA, ∂₀B = −cGB), z = (|A|² − |B|²)/(|A|² + |B|²), η = artanh z.
- **(L1) „Der HC erzeugt die Zeit“:** Der HC macht aus dem reellen stehenden Feld (z = 0) einen Zustand mit Strom, und in der Kette
  entsteht eine Größe, die im Zweig monoton wächst und an der sich die Schrittzahl ablesen lässt.
- **(L2) „Der HC ist die Zeit“:** Ein HC-Ausgang ist dasselbe wie eine Verschiebung längs einer Koordinate der Feldgleichung D_θ.
- **(L3) „Zeit ist ein Feld, das der HC erzeugt, sobald er Licht spaltet“:** Aus dem reellen Feld (stehende Welle = zwei gegenläufige
  lichtartige Anteile, H327) erzeugt der HC ein zweites Feld Π (den Anteil, der vorher null war), und η ist als Feld über dem Ort erklärt.

## Aufbau (k572 Python, k572b Wolfram exakt)
Objekte wie k554 (D_θ, T₈ = −L(e₈)R(e₈)) und k570 (G, S, C, K, I = R(e₈), H).
- **Teil A (HC in der Feldgleichung, L2).** Lösungen von D_θ f = 0, homogen in x₁…x₇, mit beiden Drehsinnen:
  f = S(c·x₀)A₀(x₈) + S(−c·x₀)B₀(x₈). Wirkung der Verschiebung x₈ ↦ x₈ + σ auf (A, B); Vergleich mit dem Kraus-Operator K₊ der Stärke m je
  Sektor (Kern, Richtungen); z und η als Funktion von x₈ aus dem reellen Feld bei x₈ = 0. Kontrolle: Rest von D_θ f.
- **Teil B (Zeit-Feld, L3).** HC-Ausgang auf einem reellen Feld F₀ in der komplexen Schreibweise Ψ = A + B mit Drehsinn-Operator
  Ĵ (A ↦ A, B ↦ −B): erzeugter Anteil Π; Lage (C-gerade oder ungerade Hälfte von 𝕊), Winkel zu F₀, Betrag gegen ε = tanh(μ/2), Vergleich
  mit der Tangente des Flusses G F₀. Zwei Fassungen des HC auf dem ganzen Feld: gleich stark längs I (Zeit-Einheit) und gleich stark längs
  G (Kern dreifach). η als Feld: Additivität unter zwei HC-Schritten in beiden Fassungen.
- **Teil C (Uhr, L1).** Kette aus z = 0: exakte Verteilung P_n(k) auf dem Gitter η = kμ durch Vorwärtsrechnen; Vergleich mit
  ½·Bin(n, (1+m)/2) + ½·Bin(n, (1−m)/2) (Gemisch zweier unabhängiger Folgen); (1 + z)/2 gegen die bedingte Wahrscheinlichkeit des Zweigs;
  E|η_n|/n gegen m·μ; Streuung der aus η geschätzten Schrittzahl. Simulation als Kontrolle.
- **Teil D (erzeugt der HC die Rate?).** [K±, S(θ)] auf dem Dublett und auf dem Feld; Abhängigkeit der Wirkung aus Teil A von c
  (insbesondere c = 0).
- **Teil E (Hand, Option 3 aus H343).** Lösungsraum der Gleichungen [X, L(e_i)] = L(e_{i+8}) (i = 1…7), [X, L(e₈)] = 0 für reelle
  16×16-Matrizen X und für antisymmetrische X; Polar-Einheit jeder Lösung auf Kern und Richtungen. Spiegelbild: dieselbe Rechnung mit
  Rechtsmultiplikationen. Familie A = αL(e₈) + βR(e₈): Bedingung für die gemeinsame Einheit.
- **Teil F (Bericht, kein Kriterium).** Tiefe c·σ, die dem Schritt von M entspricht (m = 2β/(1+β²)), je Sektor, gegen die vorab feste
  Liste ½ ln 3, −ln β_sym, artanh β_sym, β_sym.

## Entscheidungskriterien (fest)
- **K1 (L2):** Die Verschiebung um σ in der Tiefe wirkt auf die Drehsinne als A ↦ e^{κ}A, B ↦ e^{−κ}B mit einem κ je Sektor, das zu c·σ
  proportional ist, und stimmt nach Normierung mit K₊ der Stärke m = tanh(2|κ|) überein (Rest ≤ 10⁻¹⁰); D_θ f = 0 (Rest ≤ 10⁻¹⁰).
- **K2 (L3):** Der HC erzeugt aus jedem reellen F₀ einen Anteil Π ≠ 0, der senkrecht auf F₀ steht, ganz in der C-ungeraden Hälfte liegt und
  (in der Fassung längs I) den Betrag ε·|F₀| hat; η ist unter zwei Schritten additiv (Rest ≤ 10⁻¹⁰) in mindestens einer Fassung.
- **K3 (L1, Uhr):** Die Verteilung der Kette ist exakt das Gemisch (Rest ≤ 10⁻¹² bis n = 60), (1 + z)/2 ist die bedingte
  Wahrscheinlichkeit des Zweigs, und E|η_n|/n → m·μ (Abweichung bei n = 60 unter 2 %, für m = 0,2 und m = 0,8440).
- **K4 (L1, Rate):** Der HC oder die Verschiebung in der Tiefe erzeugt eine Rate c ≠ 0 aus c = 0 oder ändert c.
- **K5 (Hand):** Jede antisymmetrische Lösung X aus Teil E hat auf Kern und Richtungen dieselbe Polar-Einheit, und die Aussage hängt
  nicht an der Wahl „Linksmultiplikation in D_θ“ (das Spiegelbild gibt nicht einfach die gespiegelte Aussage).
- **Urteil:** *trägt*, wenn K1 bis K4 erfüllt sind. *Trägt teilweise*, wenn K1 bis K3 erfüllt sind und K4 nicht. *Widerlegt*, wenn K1
  oder K3 scheitert. K5 bekommt ein eigenes Urteil (begründet / Folge der Feldgleichung, aber spiegelbildlich / nicht).

## Was nicht blind ist
Vor dieser Notiz auf Papier: Aus D_θ folgt für in x_i homogene Lösungen ∂₈f = L(e₈)∂₀f, und L(e₈) = T₈·I; daraus κ = c·σ·(½ + T₈)
(K1 erwartet erfüllt, Kern 3cσ/2, Richtungen −cσ/2). K₊F₀ ∝ F₀ − i·ε·I·F₀ (K2 im Kern erwartet). Die Gewichte der Kette sind
cosh((k±1)μ)/(2 cosh μ cosh kμ), also eine Doob-Transformation der symmetrischen Irrfahrt (K3 erwartet). K± und S vertauschen, und κ ∝ c
(K4 erwartet **nicht** erfüllt). Für K5: G selbst löst die Gleichungen (H327). **Erwartung: trägt teilweise.**
**Blind** sind: die Reste auf dem Feld (Teil A, B als Rechnung), die Fassung längs G in Teil B, die Zahlen in Teil C, der Lösungsraum
in Teil E (Dimension, ob alle Lösungen eine gemeinsame Einheit haben), das Spiegelbild. Teil F: Die zwei Zahlen (1,235 und 0,412) habe ich
überschlagen; kein Treffer erwartet.

## Folge, vorab festgelegt
Register und die Vorhersage von H125 bleiben unverändert, bei jedem Ausgang; keine neue Vorhersage. Bei „trägt teilweise“ wird dem Autor
vorgelegt, welche der drei Lesarten im Bestand steht und welche Setzung übrig bleibt. Die Ergebnis-Notiz setzt die Bilanz der Setzungen
aus H343 fort.

## Nachtrag vor dem ersten Lauf (02.12.2026; nicht blind)
Beim Aufsetzen von k572, vor jeder Rechnung, überschlagen: Der dritte Teil von K3 ist schlecht gestellt. Für m = 0,2 ist bei n = 60 der
Betragsmittelwert E|η_n| wegen der noch überlappenden Zweige etwa 3 % größer als n·m·μ; die Schranke „unter 2 % bei n = 60“ wäre eine Aussage
über die Wahl von n, nicht über die Kette. **Ersetzt wird nur dieser Teil von K3:** Im Gemisch ist der Mittelwert je Zweig exakt
E[η_n | Zweig ±] = ±n·m·μ (Rest ≤ 10⁻¹²), und E|η_n|/n nähert sich m·μ von oben (berichtet für n = 60, 240, 960). Alle anderen Kriterien
bleiben, wie sie oben stehen. Der Nachtrag ist nicht blind und wird im Ergebnis so genannt.
