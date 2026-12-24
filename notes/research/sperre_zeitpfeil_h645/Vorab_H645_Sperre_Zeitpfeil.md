# Vorab-Notiz H645: Ist die Sperre der Rückwirkung a³ = λJ/t im OP5-Sonden-Lauf ein Satz?

**24.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „OP5: Sperre im Zeitpfeil beweisen“ (24.12.2026) nach H644.
Hypothese, Kriterien, Vorwissen und Urteil: Claude Fable 5.2. Rechnung, Gegenprobe, Notizen: kleineres Modell (Subagenten), Python und Wolfram.
Skript `k920_sperre_zeitpfeil.py` → `k920_out.txt`, Gegenprobe `k920b_gegenprobe.wl` → `k920b_out.txt`. Nummern gegen `origin/main` und alle Zweige geprüft: H645, k920 frei; kein offener PR.

## Anlass
H538 (k770, v5-r47): Mit der gesetzten Rückwirkung i u′ = [M₀ + C·t/(λJ)] u (M₀ = i S/√15 hermitesch, C hermitesch, J = Tr u†Cu) erreicht J in 0 von 148 Läufen die Null.
Offen blieb ausdrücklich: „Nicht bewiesen: die Zeno-artige Sperre bei J → 0 (Lesart aus Punkt 84)“. Nebenbefund dort: mit einem gemeinsamen λ = 17 „erreichen 2 Läufe 0“ (Schwelle 10⁻⁶) und 26 brechen an der Rechenzeit ab.

## Vorwissen geprüft
- Punkt 84 (`erkundung_flache_frames_sonden_2026_12_06/rueckwirkung_a3/`): Ansatz, Mechanismus nur als Abschätzung („dreht so schnell, dass der Kreuzterm sich wegmittelt“).
- H538 (`…/rueckwirkung_blind_h538/`): numerisch getragen, Sperre nicht bewiesen. Punkt 93 (`…/lambda_aus_lauf/`): λ nicht festgelegt, gehalten in c ∈ [¼, c*], c* Median 129; die 81 % bei gemeinsamem λ „sind Steifheit und Schwellenstarts“.
- Punkt 76 (kein Bounce ohne Rückwirkung), Punkt 75 (unter S allein J = a + b cos 2t + c sin 2t, Kegel), H516 (a³ = J/t nur Ablesung).
- `op5-vergleichsmodell-rechnen.md`, „Bereits beantwortet“: J beschränkt, Λ Eingabe. Im Repo kein Beweis und keine untere Schranke für J unter der Rückwirkung (Suche nach „Sperre“, „Zeno“, „partielle Integration“, „untere Schranke“ in `notes/research/` und `analysis/OP5_*`).
- Zurückgestellte Ideen: I3 berührt (Auslöser „jede weitere OP5-Rechnung“), hier nicht geprüft; dreimal gescheitert.

## Aussage (Satz, vor der Vorab-Notiz von Hand skizziert, daher nicht blind)
Sei M₀ hermitesch, C hermitesch mit Eigenwerten c₁ < … < c_r, f ∈ C¹([t₀, ∞)) mit f > 0, λ > 0, und u löse i u′ = [M₀ + C·g] u mit g = f(t)/(λJ), J = Tr u†Cu, J(t₀) > 0.
Dann gilt, solange die Lösung existiert, mit N² = Tr u†u (erhalten), X_d = Teil von [M₀, C] zur Eigenwertdifferenz d ≠ 0 und κ = N² Σ_d ‖X_d‖/|d|:

  |ln J(t) − ln J(t₀)| ≤ λ κ [ 1/f(t₀) + 1/f(t) + ∫_{t₀}^{t} ( |f′|/f² + 2‖M₀‖/f ) ds ].

Insbesondere erreicht J in endlicher Zeit weder 0 noch verlässt die Lösung den Definitionsbereich; die Lösung existiert für alle t ≥ t₀. Für den Lauf (f = t, ‖M₀‖ = 1):
J(t) ≥ J(t₀)·exp(−2λκ/t₀)·(t₀/t)^{2λκ}, für jedes λ > 0.
Beweisidee: Wechselwirkungsbild v = exp(iθC)u mit θ′ = g; J′ = Σ_d A_d e^{idθ} mit A_d = i v†(X_d)v, |A_d| ≤ ‖X_d‖N², |A_d′| ≤ 2‖M₀‖‖X_d‖N²; der Diagonalteil d = 0 von [M₀, C] verschwindet. Wegen e^{idθ} = (λJ/(i d f))·(e^{idθ})′ ist J′/J eine Summe von Ableitungen mal beschränkten Faktoren; partielle Integration gibt die Schranke.
Erwartung: Die Schranke ist richtig, aber sehr grob (Exponent 2λκ ≫ 1); sie sagt „nie null“, nicht „J bleibt groß“.

## Kriterien
- **a (Beweis, nicht blind):** Der Beweis ist vollständig ausgeschrieben (alle Abschätzungen, Existenz für alle Zeiten, der Fall mehrerer Eigenwertdifferenzen). Zwei unabhängige Gegenleser (Modell-Instanzen) finden keinen Fehler; gefundene Lücken werden geschlossen und offen genannt. Ein nicht behebbarer Fehler: a nicht erfüllt.
- **b (Identität, blind in den Zahlen):** Auf frischer Saat 645 (Klasse B, e₈, Auswahl wie H538, c = 1, bis t = 16) gilt die Kernidentität ln J(t) − ln J(t₀) = Randterm − Integralterm (exakte Form aus dem Beweis, ohne Abschätzung) in jedem Lauf auf 10⁻⁴ relativ zum größeren der beiden Terme oder 10⁻⁶ absolut, an mindestens 5 Zeitpunkten. Dazu gilt die Schranke in jedem Lauf. Die Größen ‖X_d‖, κ werden exakt (Wolfram) und numerisch bestimmt und müssen übereinstimmen.
- **c (Vorhersage zu H538, blind):** Die zwei Läufe der Saat 538, die mit gemeinsamem λ „0 erreichten“ (Schwelle 10⁻⁶), werden mit Schwelle 10⁻¹⁰ und Nenner ohne Boden (max(J, 10⁻⁹) entfällt) neu gerechnet, bis t = 32, Rechenzeit-Grenze 1800 s je Lauf. Vorhersage: J kehrt in beiden um, kein Lauf erreicht 10⁻¹⁰. Bricht ein Lauf an der Rechenzeit ab, ohne 10⁻¹⁰ erreicht zu haben, gilt c für diesen Lauf als nicht entschieden (offen gesagt), nicht als verletzt. Erreicht ein Lauf bei sauberer Toleranz (rtol 10⁻⁹ bestätigt) die 10⁻¹⁰: c nicht erfüllt, und der Beweis ist zu prüfen.
- **d (Gegenstück, blind):** Für eine Kopplung mit Exponent p < 1, g = t/(λ_p J^p) mit p = ½ und λ_p = t₀⁴/J(t₀)^p, gibt der Beweis keine Sperre. Vorhersage: auf Saat 645 erreicht J in mindestens einem Lauf bis t = 32 die Schwelle 10⁻¹⁰ (Nenner ohne Boden; nach der Nullstelle wird nicht weitergerechnet). Kein solcher Lauf: d nicht erfüllt (der Exponent 1 wäre dann nicht als Grenze belegt).

## Urteil (Regel)
- **trägt:** a, b und c erfüllt (c auch dann, wenn ein Lauf unentschieden bleibt und der andere umkehrt; sind beide unentschieden, zählt c als nicht erfüllt).
- **trägt teilweise:** a erfüllt, aber b oder c nicht.
- **widerlegt:** a nicht erfüllt.
d ist Zusatz und ändert das Urteil nicht; es wird getrennt berichtet. Tritt ein Fall auf, den die Regel nicht vorsieht, wird nach dem Sinn der Frage entschieden und das offen gesagt.

## Blindheit
Nicht blind: Aussage und Beweisidee (a), dass die Schranke grob ist. Blind: alle Zahlen in b, das Verhalten der zwei Läufe in c, der Ausgang von d.

## Frame und Versatz
- Werkzeug: gewöhnliche Differentialgleichung, Wechselwirkungsbild, partielle Integration; kein Lehrbuchgesetz der Physik. Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix (e₈ übernimmt den Anteil, Status offen).
- Rechen-Frame M (Sonden-Lauf), kein Transport. T-Lesart (C → −C) fällt unter denselben Satz mit J < 0 (|J| statt J); auf den Saaten gibt es dort keine Treffer. Kein Datenvergleich, daher keine Übertragung von Zielwerten.
- Invariant: Norm N², Spektrum von C und M₀. Übersetzt: nichts.

## Kontrollen
Ohne Rückwirkung erreicht J auf Saat 645 die Null (Median t₀ ≈ 2,4 erwartet); H538-Stichprobe (Saat 538, 5 Läufe, c = 1) reproduziert; Normerhaltung; Toleranz rtol 10⁻⁹ gegen 10⁻⁷.

## Was auch bei „trägt“ nicht folgt
Die Rückwirkung selbst (Ablesung a³ = J/t als Gleichung) und λ bleiben gesetzt. Der Satz sagt nicht, dass J groß bleibt, nicht, dass die Expansion anhält, und gibt keinen Wert für Λ. OP5 bleibt offen.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen (die Rückwirkung ist kein Seed-Eintrag, sondern eine Setzung des Sonden-Laufs). Erwartet: Zahl gleich.
