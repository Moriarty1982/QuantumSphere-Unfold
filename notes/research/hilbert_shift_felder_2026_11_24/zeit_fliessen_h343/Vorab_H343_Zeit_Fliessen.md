# Vorab-Notiz H343 (k570): Wie kann die Zeit im Modell fließen, und folgen daraus Richtung und Vorzeichen von δ_CP?

Stand 02.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass: Autor 02.12.2026, 07:39 und 07:41 MEZ: „haben wir in
unserem kern eigentlich schon festgelegt was t physikalisch ist?“ und „t müsste die zeit sein, dann ist halt die frage wie zeit fließen
kann“. Bezug: OP4 (Vorzeichen von δ_CP), OP1 nur am Rand. Nummern H343 und k570 gegen `main` und die offenen Zweige geprüft (frei).
**Wörterbuch dieses Tests:** Kopien-Wörterbuch (Richtungsfelder), wie H325; nach H342 wird das vorab gesagt.

## Vorwissen geprüft
- **k253, H317:** HS(0) ist zeitumkehrinvariant; der erste ungerade Schritt ist der Stoß. **H312:** Ports a, b = die zwei gegenläufigen
  Anteile (R stehende Welle a = b, M Gegenwelle (1 − β)/(1 + β), P reine laufende Welle b = 0).
- **H324 (k551):** HC längs der Laufrichtung gibt aus HS(0) exakt ½ : ½; jeder Ausgang wirkt auf z = (a² − b²)/(a² + b²) wie die Addition
  von Geschwindigkeiten, z ↦ (z ± m)/(1 ± mz) mit Gewichten (1 ± mz)/2; z ist ein Martingal; endgültig ist die Richtung erst bei P.
  G ist unter der Zeitumkehr C kovariant; G bricht nur die Hand (K).
- **H325 (k552):** G = −I·H mit I = R(e₈), H = 3/2 (Kern), ½ (Richtungen); Phase der Richtungen −θ/2 bezüglich I; mit ℂ-linearem
  Wörterbuch sin δ_CP < 0. Setzungen (a) Zeit längs des Flusses von G aus dem reellen Feld, (b) positive Frequenz legt i fest, (c)
  ℂ-lineares Wörterbuch. Nachtrag k552c: Das Vorzeichen hängt allein an δ_e = δ_I.
- **H327 (k554):** D_θ = S(θ)D₀S(−θ); der Fluss ist eine mögliche Entwicklung in x₀ (θ = c·x₀), für jede Rate c, auch c = 0; die Richtung
  ist an die Orientierung der Tiefe gebunden. **H318:** D_θ unterscheidet t und it nicht; Minkowski-Zeit ist die Lesart x₀ = it.
- **H295:** σ ist für I = L(e₈) und I = R(e₈) gleich. **H140:** Ladung Q_k = ½ − (i/6)L(u_k) − (i/3)R(u_k) mit abstraktem i.
- **H45:** Maske ε = artanh β_sym für die Übertragung der Mischung in den Materie-Frame.
- Suche nach „Zeitpfeil“, „fließen“, „weg vom symmetrischen Punkt“, „Mehrheit“, „Anteil längs des Flusses“: kein Vorbefund, der die
  Port-Größe z mit der Bewegung längs des Flusses von G gleichsetzt oder den HC als Pfeil vom reellen Feld weg liest.

## Frage, genauer
Drei Kandidaten für „t“ stehen im Bestand: die Koordinate x₀, der Flussparameter θ und die Zeit-Einheit I = R(e₈). Keiner davon fließt von
selbst: x₀ und θ sind umkehrbar (H327), I ist eine Einheit. „Fließen“ braucht (1) eine Größe, die sagt, **ob** sich der Zustand längs des
Flusses bewegt und in welchem Sinn, (2) einen Vorgang, der diese Größe nur in eine Richtung ändert (Pfeil), und (3) einen Bezugspunkt, von
dem aus „früher“ und „später“ gezählt wird. Vermutung, die geprüft wird:
- (1) ist die Port-Größe z: der Anteil des Feldes, der längs +θ läuft, minus dem Anteil längs −θ. Im reellen stehenden Feld (HS(0)) ist
  z = 0, dort fließt keine Zeit.
- (2) ist der HC: Er treibt |z| von 0 weg, in beiden Zweigen gleich (Pfeil gerade unter C).
- (3) ist das reelle, C-feste Feld. Liegt es in der Vergangenheit, ist die Richtungsphase bezüglich der eigenen Zeit-Einheit negativ, und
  mit H325/k552c folgt sin δ_CP < 0, unabhängig vom Zweig und von der Hand des Erzeugers.

## Aufbau (k570 Python, k570b Wolfram exakt)
Objekte wie k551/k552: 𝕊, L(e₈), R(e₈), G, S(θ), C, K; Felder u(φ, n); Ports und Kraus-Operatoren K± wie k551.
- **Teil A (Träger).** F(t) = a·S(ct)F₀ + b·S(−ct)F₀ mit reellem F₀ (Kern und Richtungen): Flussgeschwindigkeit
  v = ⟨Ḟ, GF⟩/⟨GF, GF⟩, zeitgemittelt; Vergleich mit c·z. Verhalten unter C. Stehendes Feld (a = b) und reiner Fluss (b = 0).
- **Teil B (Pfeil).** Für die HC-Kette aus k551: E[|z′|] − |z| als Funktion von z und m (exakt); Vorzeichen auf (0, 1) × (0, 1); Verhalten
  unter z ↦ −z; Entropie der Gewichte (1 ± z)/2 im Mittel; Start bei z = 0. Simulation als Kontrolle.
- **Teil C (Vorzeichen, alle Hände, beide Zweige).** Für die Erzeuger ±G, ±K G K, ±L(e₈), ±R(e₈): Polarzerlegung A = −I_A·H_A; Phase der
  Richtungsfelder und des Kerns bezüglich I_A nach dem Fluss exp(θA) aus dem reellen Feld für θ > 0 und θ < 0 mit der jeweils eigenen
  Zeit-Einheit (für θ < 0: −I_A). Für die Übersetzung in sin δ_CP wird H325/k552c benutzt (δ_e = δ_I), nicht neu gerechnet.
- **Teil D (Frage 2: Ist das i der Ladung die Zeit-Einheit?).** Q_I = ½ − (1/6)·I·L(e₇) − (1/3)·I·R(e₇) mit I = R(e₈), als reelle Matrix auf
  𝕊, in beiden Reihenfolgen der Faktoren: Spektrum, Vergleich mit 0, ⅓, ⅔, 1; dasselbe mit −I. Vertauscht I mit L(e₇), R(e₇)?
- **Teil E (Bericht, kein Kriterium).** Kohärente Mischung der Mehrheit und der Minderheit in den Richtungen: wirksame Phase
  tan δ_eff = ε·tan(θ/2) am Baum für ε = β_sym, gegen die Phase des Registers (π/12 − φ).

## Entscheidungskriterien (fest)
- **K1 (Träger):** Die zeitgemittelte Flussgeschwindigkeit ist exakt c·z (Rest ≤ 10⁻¹⁰), unter C ungerade und im stehenden Feld null.
- **K2 (Pfeil):** E[|z′|] > |z| für alle 0 < |z| < 1 und 0 < m < 1; die Aussage ist unter z ↦ −z dieselbe.
- **K3 (Vorzeichen):** Für alle acht Erzeuger und beide Zweige ist die Phase der Richtungsfelder bezüglich der eigenen Zeit-Einheit negativ
  (gleiches Vorzeichen in allen Fällen).
- **K4 (Bestand):** Die Glieder stehen im Bestand: (a′) die Zeitentwicklung der Feldwerte ist der Fluss von G (θ = c·t mit c ≠ 0);
  (b′) der HC ist der Vorgang, der |z| wachsen lässt; (c) ℂ-lineares Wörterbuch.
- **Urteil:** *trägt*, wenn K1 bis K4 erfüllt sind. *Trägt teilweise*, wenn K1 bis K3 erfüllt sind und K4 nicht; die Notiz zählt die
  Setzungen und sagt, ob es weniger sind als in H325. *Widerlegt*, wenn K1, K2 oder K3 scheitert.

## Was nicht blind ist
Vor dieser Notiz überlegt: Die Kreuzterme in ⟨Ḟ, GF⟩ heben sich weg, also v = c·z (K1). |z| ist als konvexe Funktion eines Martingals ein
Submartingal (K2 folgt aus Jensen). Die Phase bezüglich der Zeit-Einheit aus der Polarzerlegung ist nach Konstruktion −θ·H mit H > 0 (K3
ist im Kern die Aussage „Phase = −E·t“). (a′) steht laut H327 nicht im Bestand. **Erwartung: trägt teilweise.**
**Blind** sind: Teil D (Spektrum von Q_I), Teil E (Zahl), die Polar-Einheiten der Erzeuger ±K G K, ±L(e₈) in Teil C, die genaue Form von
E[|z′|] − |z|.

## Folge, vorab festgelegt
Register und die Vorhersage von H125 bleiben unverändert, bei jedem Ausgang; keine neue Vorhersage. Trägt der Test teilweise, wird
vorgelegt, ob (a′) als Setzung des Modells festgehalten werden soll (das war Option 3 der Weggabel aus H327). Nach H324 bis H327 und H341
enthält die Ergebnis-Notiz die Fortsetzung der Bilanz der Setzungen.
