# Ergebnis H343 (k570): Wie die Zeit im Modell fließen kann, und was daraus für Richtung und Vorzeichen folgt

**Datum:** 2026-12-02. **Vorab:** `Vorab_H343_Zeit_Fliessen.md` (Commit 31e2083, vor der Rechnung). **Wörterbuch:** Kopien-Wörterbuch.
**Urteil: widerlegt nach der Vorab-Regel.** K1 und K2 scheitern in der festgelegten Form; beide waren vorab als „nicht blind“ erwartet und
von mir zu grob formuliert. K3 ist erfüllt, K4 nicht. Was an die Stelle von K1 und K2 tritt, ist unten als **nachträglich** markiert.
OP4 bleibt offen. Register und die Vorhersage von H125 bleiben unverändert; keine neue Vorhersage.

## Werkzeuge und Prüfungen
- `k570_test_h343.py` → `k570_out.txt` (Python, numpy/scipy: Fluss S(θ) = exp(θG), Strom und Phasenrate, HC-Kette mit Kraus-Kontrolle,
  Polarzerlegung von acht Erzeugern, Ladungsoperator mit reeller Einheit, Simulation mit 200 000 Läufen). Ein Lauf, keine Warnungen. In der
  Ausgabedatei wurde nur die Schreibweise `np.float64(…)` einer Zeile bereinigt.
- `k570b_gegenprobe.wl` → `k570b_out.txt` (Wolfram Language, exakt, mit symbolischer Zeit und symbolischen Ports). Alle gemeinsamen Größen
  stimmen. Der Kernel meldete `Symbol::undefined2` (Hinweis auf vorher undefinierte Symbole, kein Rechenfehler; in der Ausgabedatei
  vermerkt). Nicht in der Gegenprobe: die Simulation.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein RUN_TAPE).
- Grenzen: Gerechnet ist auf 𝕊 mit dem Fluss von G und der HC-Kette aus H324. Ob die Zeitentwicklung der Feldwerte dieser Fluss **ist**,
  kann keine dieser Rechnungen entscheiden (H327).

## Antwort auf die Frage des Autors
„t müsste die Zeit sein, dann ist die Frage, wie Zeit fließen kann.“ Im Bestand lässt sich das in drei Stücke zerlegen. Zwei davon sind
jetzt genau gefasst, das dritte bleibt eine Setzung.

1. **Ob und wohin Zeit fließt, sagt eine Größe, die es im Bestand schon gibt: z.** Das Feld sei eine Überlagerung aus einem Anteil a, der
   längs +θ läuft, und einem Anteil b längs −θ; z = (a² − b²)/(a² + b²) ist die Port-Größe aus H312/H324. Dann gilt exakt und zu jedem
   Zeitpunkt: der Strom längs des Flusses, j = ⟨Ḟ, GF⟩, ist c·z·(a² + b²)·⟨GF₀, GF₀⟩. Er ist erhalten, unter der Zeitumkehr C ungerade
   (C tauscht a und b) und im stehenden reellen Feld (a = b, HS(0)) null. **Im reellen Feld fließt keine Zeit.**
2. **Wie schnell die Phase läuft, hängt nicht an z.** In einem reinen Sektor (Kern oder Richtungen) ist die Phasenrate
   v(t) = c·z/(1 + q cos(ct)) mit q = 2ab/(a² + b²), und ihr Zeitmittel ist exakt **c·sign(z)**: Sobald eine Seite überwiegt, wie knapp
   auch immer, läuft die Phase im Mittel mit der vollen Rate in Richtung der Mehrheit (Windungszahl). Bei z = 0 steht sie.
   Das ist nicht, was K1 behauptete (Mittel = c·z). z misst den Netto-Strom, nicht das Tempo.
3. **Der Pfeil ist der HC, aber schwächer als behauptet.** z ist ein Martingal (H324). Exakt: E|z′| − |z| = max(m − |z|, 0). Der Betrag
   wächst im Mittel also nur, solange |z| < m ist; darüber bleibt er im Mittel gleich. K2 (strikt überall) ist damit falsch. Streng
   einseitig sind dagegen E[z′²] − z² = m²(1 − z²)²/(1 − m²z²) > 0 und die Entropie der Gewichte (1 ± z)/2, die im Mittel in jedem
   Schritt fällt. Die Kette endet bei |z| = 1 (Lichtpunkt). Beide Aussagen sind unter z ↦ −z gleich: Der Pfeil ist in beiden Zweigen
   derselbe, er unterscheidet sie nicht.
   Mit dem Schritt des Materie-Frames (m = 2β/(1 + β²) = 0,8440) aus z = 0: nach einem Schritt |z| = m sicher; im zweiten Schritt fällt
   die Kette mit Gewicht (1 − m²)/2 = 14,4 % auf z = 0 zurück; nach fünf Schritten E|z| = 0,992.
4. **Das Vorzeichen folgt nur relativ.** Für alle acht Erzeuger (±G, ±KGK, ±L(e₈), ±R(e₈)) und beide Zweige ist die Phase der
   Richtungsfelder bezüglich der **eigenen** Zeit-Einheit negativ (−θ/2 bzw. −θ; K3 erfüllt). Das ist nach Konstruktion so (Phase =
   −H·t mit H > 0) und sagt: Wer die Zeit vom reellen Feld weg zählt und seine Einheit aus dem eigenen Fluss nimmt, findet immer dasselbe
   Vorzeichen. Mit einer **festen** Einheit R(e₈) wechselt das Vorzeichen dagegen mit dem Zweig und mit dem Erzeuger (letzte Spalten in
   Teil C). Die Struktur legt also fest, dass sin δ_CP < 0 „in Flussrichtung gesehen“ gilt, nicht, welcher Zweig unserer ist. Das ist
   der Stand von H325, jetzt für alle Hände geprüft.
5. **Frage 2: Das i der Ladung ist nicht die Zeit-Einheit.** Ersetzt man in Q = ½ − (i/6)L(e₇) − (i/3)R(e₇) das i durch I = ±R(e₈),
   wird Q unsymmetrisch und hat die Eigenwerte ½ ± i/6 (zwölffach) und ½ ± i/(2√3) (vierfach), in beiden Reihenfolgen der Faktoren. Der
   Grund: R(e₈) vertauscht weder mit L(e₇) noch mit R(e₇) (mit R(e₇) antivertauscht es). Mit dem abstrakten i kommen 0, ⅓, ⅔, 1 heraus
   (Kontrolle zu H140). Die Ladung braucht ein i außerhalb von 𝕊; die Zeit-Einheit aus G kann es nicht sein. Das passt zu H342 (zwei
   Wörterbücher). Eine zweite, unter C ungerade Größe zum Festmachen des Vorzeichens liefert die Ladung so nicht.

## Kriterien
| Kriterium | Ergebnis |
|---|---|
| K1 Träger: zeitgemittelte Flussgeschwindigkeit = c·z | **Nicht erfüllt** in der festgelegten Form. Mittel von v = j/n: c·sign(z) im reinen Sektor, dazwischen im gemischten Feld (Rest bis 0,90). Exakt c·z ist nur ⟨j⟩/⟨n⟩ (Rest 8·10⁻¹⁵); der Strom selbst ist zu jedem Zeitpunkt c·z·n₀ (Rest 1,4·10⁻¹²). Ungerade unter C und null im stehenden Feld: erfüllt. |
| K2 Pfeil: E\|z′\| > \|z\| überall | **Nicht erfüllt.** Gleichheit für \|z\| ≥ m (halbes Gitter); nie kleiner. Strikt gilt es für z² und für die Entropie. |
| K3 Vorzeichen bezüglich der eigenen Einheit | Erfüllt (16 von 16 Fällen negativ; exakt −θ/2 bzw. −θ). |
| K4 Glieder im Bestand | Nicht erfüllt: (a′) „θ = c·t mit c ≠ 0“ steht nicht im Bestand (H327). (b′) Die Kette steht im Bestand (H324); dass ihre Schrittfolge „später“ bedeutet, ist Lesart. (c) Setzung wie in H325. |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, mit Gegenprobe):** erhaltener Strom j ∝ c·z; C-Ungeradheit; Phasenrate im reinen Sektor und ihr Mittel
  c·sign(z); E|z′| − |z| = max(m − |z|, 0); E[z′²] − z²; Entropie fällt im Mittel; Polar-Einheiten aller acht Erzeuger; Spektrum von Q_I.
- **Gesetzt (unverändert offen):** (a′) Die Zeitentwicklung der Feldwerte ist der Fluss von G mit Rate c ≠ 0; c selbst ist frei.
  (b) Positive Frequenz legt das i fest. (c) ℂ-lineares Wörterbuch. Dazu die Lesart, dass die Schrittfolge des HC die Zeitfolge ist.
  Das sind **nicht weniger** Setzungen als in H325; die Setzung (a) aus H325 ist nur zerlegt: „aus dem reellen Feld“ hat jetzt eine
  Stütze (dort ist z = 0, die Kette startet dort), „längs des Flusses“ bleibt gesetzt.
- **Nachträglich gefunden:**
  - Mittel der Phasenrate c·sign(z) statt c·z und die genaue Form des Pfeils (ersetzen K1 und K2).
  - Für ±G und ±R(e₈) haben Kern und Richtungen dieselbe Zeit-Einheit; für ±KGK und ±L(e₈) entgegengesetzte. Die Hand von G ist also
    genau die, bei der Kern und Richtungen eine gemeinsame Uhr haben. Nicht weiter geprüft.
  - Teil E (Bericht): Die kohärente Mischung gibt tan δ_eff = ε·tan(θ/2). Mit ε = β_sym (Amplituden des Materie-Frames) am Baum:
    δ_eff = 8,37° gegen 12,73° im Register, kein Zusammenhang. Erst danach angesehen: mit ε = m = 2β/(1 + β²) käme φ_eff = 0,039381
    gegen φ = 0,0395773 ± 0,0000016 heraus. Das ist 0,5 % daneben, aber 126 Standardabweichungen von φ; nötig wäre β = 0,54847, außerhalb
    des m_W-Fensters. Zwei Werte angesehen, kein Grund für ε = m im Bestand. **Kein Treffer;** φ bleibt Messzahl (Ruheregel gilt).

## Bilanz der Setzungen (Fortsetzung zu H324–H327, H341, H342)
| Test | Gesetzt | Hergeleitet | Wohin die offene Wahl wanderte |
|---|---|---|---|
| H324 | HC als Vorgang längs der Laufrichtung | ½ : ½ aus HS(0), Martingal | Vorzeichen von δ_CP = Zweig |
| H325 | (a) Zeit längs des Flusses aus dem reellen Feld, (b), (c) | sin δ < 0 relativ zur Zeit-Einheit | in (a) |
| H326/H327 | S1 bleibt; θ = c·x₀ möglich | Fluss ist zulässige Entwicklung | in die Rate c und die Orientierung der Tiefe |
| H341 | e₇ = feste Achse von g | Generation = Bildraum | S1 folgt nicht; zwei Wörterbücher |
| H342 | keine | Wörterbücher schließen sich in 𝕊 aus | Entscheidung zwischen den Wörterbüchern |
| H343 | (a′), (b), (c), Lesart „Schritt = später“ | Träger z, Pfeil, relative Vorzeichen, Q_I | bleibt in (a′): Ist der Fluss von G die Zeit? |

Das Ziel selbst (das Vorzeichen von δ_CP aus der Struktur) ist seit H325 nicht näher gekommen: Die offene Wahl wurde fünfmal umformuliert
und liegt jetzt in einem Satz, den der Bestand nicht hergibt und den auch die Ladung nicht stützt. Die Frage „welcher Zweig ist unserer“
entsteht nur, wenn man beide Zweige von außen mit einer festen Einheit vergleicht; von innen sind sie gleich (H324).

## Weggabel für den Autor
1. **Strang „Zeit und Vorzeichen“ anhalten (Empfehlung).** Festgehalten bleibt: Zeit fließt, wo z ≠ 0 ist; der HC ist der Pfeil;
   sin δ_CP < 0 gilt in Flussrichtung; der Satz „der Fluss von G ist die Zeit“ ist Setzung. H125 bleibt die datierte Vorhersage.
2. **(a′) als Setzung des Modells festschreiben** (Option 3 aus H327), als kurze Companion-Runde mit H324–H327 und H343. Das gibt keine
   Zahl (c bleibt frei) und keine neue Vorhersage, macht aber die Antwort auf „was ist t“ zitierbar.
3. **Die gemeinsame Uhr von Kern und Richtungen prüfen** (nachträglicher Befund: nur bei der Hand von G). Kleiner Test, ob das die Hand
   von G begründet (bisher H267, Setzung der Gewichte). Bezug OP2/OP4, Ausgang offen.

H343, k570, k570b. Nächste freie Nummern: H344, k571 (vor Vergabe gegen `main` und offene Zweige prüfen).
