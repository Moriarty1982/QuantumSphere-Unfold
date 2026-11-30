# Ergebnis H311 (k535): Die Zwei in K = 2 folgt daraus, dass der HC in zwei gleiche Bereiche teilt; den Null-Fluss selbst erzeugt die HC-Runde nicht

**Datum:** 2026-11-30. **Vorab:** `Vorab_H311_HC_Zwei_Haelften.md` (Commit 7c7c6ee, vor der Rechnung).
**Urteil: trägt teilweise** (K1 erfüllt, K2 nur im ersten Teil, K3 nicht). Teile A und B waren **nicht blind** (vorab auf Papier), blind waren
Teil C (Schleifen des Bestands bei schwächerem HC), die Auszählung über die Wandmuster in Teil A, die volle Struktur in Teil D und die
Zahlen in Teil E. OP1 bleibt offen, das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k535_test_h311.py` → `k535_out.txt` (Python: numpy, scipy; eigenes Wandprodukt wie k452/k504/k505). Zwei Laufzeitwarnungen von `fsolve`
  („xtol too small“) betreffen nur die Abbruchgenauigkeit der Fixpunktsuche; die Fixpunkte erfüllen f(b) = b auf 10⁻¹².
- Qiskit 2.6.2 (nachinstalliert) für die Runde als Schaltung mit Kanälen, weil die Runde eine Messung enthält: 200 zufällige Runden,
  Abweichung Schaltung gegen Formel 2,4·10⁻¹⁶.
- `k535b_gegenprobe.wl` → `k535b_out.txt` (Wolfram Language, exakt, eigene 2×2-Darstellung; keine Warnungen). Alle gemeinsamen Aussagen und
  Zahlen stimmen. Eine Zeile (Umformung der Diskriminante) wurde von FullSimplify nicht reduziert; maßgeblich ist die Probe durch Einsetzen
  (Rest 0), das steht in der Ausgabedatei.
- HDL-Vergleich nicht einschlägig (kein RUN_TAPE, kein endlicher Such- oder Guard-Ablauf).
- Grenzen: Runde aus k395 mit dem Austausch als Ersetzungskanal (für den scharfen HC des Bestands gleich dem Teil-SWAP; für d < 1 mit dem
  Teil-SWAP in Teil C3 gegengeprüft); Schleifen L0, L2, L3 (L1 nicht, sie braucht ein mitlaufendes Reservoir); HC-Stärke d als einzige
  Erweiterung; Sedenionen-Teil auf dem Raster π/24.

## Antworten auf die drei Fragen

**1. Braucht OP1 die Bedingung u² = 0?** Nein. OP1 fragt nach dem Grund für das Zählpostulat (β_sym = 0,5494056), und dort kommt u² = 0 nicht
vor. Die Bedingung braucht nur die Alternativlesart β = ½ ln 3, und zwar für genau einen Schritt: dass ein Verhältnis gleich einer Tiefe
ist. Innerhalb der Wandalgebra kann es dafür keinen Grund geben, weil ihre Automorphismen Drehung, Schub und Null je in sich überführen. Die
fünf bisherigen Namen (kleinste Verdrehung, gleiche Gewichte, Haftung, Leck, Feld des Lichtpunkts) kennzeichnen alle dieselbe Klasse
„nilpotent“. Ein Grund muss von außen kommen. Zwischen beiden Lesarten entscheiden die Daten noch nicht (H308: Δχ² = +0,43).

**2. Kommt die Zwei daher, dass der HC in zwei gleiche Bereiche teilt?** Ja, für die Zwei.
- Der HC ist ein Projektor e₊ = c + d·j. Aus e₊² = e₊ folgt c = d = ½ (Wolfram: einzige nicht triviale Lösungen). Für jede Einheit X, die
  nur über den Projektor führt, ist X·e₊ = ½X + ½X·j: Verdrehung und Spiegel stehen 1 : 1, also K = 2 und (X e₊)² = 0. In der Sprache der
  Wurzeln: [j, n±] = ∓2 n±, die Zwei ist der Abstand der beiden Eigenwerte ±1 des HC.
- Abgrenzung gegen H285: Dort war das gleiche Gewicht der beiden Routen eine Eingabe. Hier ist es Folge der Projektor-Eigenschaft. Gesetzt
  bleibt, dass der Erzeuger nur in **eine** Richtung über den HC führt (H277: „kein Rückweg“). Für einen unscharfen HC E = p e₊ + q e₋ ist
  (iE)² = −pq; der Rückweg ist die Unschärfe.
- **Blind, 42 Fälle (alle Muster mit zwei bis vier Wänden, zwei Projektoren):** Rest 0 überall. Aber: Einheiten, die rein über den Projektor
  führen, gibt es ab drei Wänden nur bei der Teilung in **gleich große** Hälften (C = ½(1 + L(e)) an einer Spiegelwand, 4 : 4 und 8 : 8; dort
  6 von 7 bzw. 14 von 15 Einheiten). Für den Kern-Kompensator C = ½(1 + J) aus H270 (2 : 6, 2 : 14) gibt es keine einzige. „Zwei gleiche
  Bereiche“ ist also wörtlich nötig, und der Kompensator der Sedenionen ist nicht dieser HC.
- Im Bestand steht die gleiche Teilung seit r83 (H297): Unter der Konvention des Autors zeigt der Kompensator für alle vier Frames ½ : ½.

**3. Erzeugt eine Dynamik des Bestands den Null-Fluss?** Nein, nur seine Vorstufe.
- Die Runde aus k395 mit HC-Stärke d hat auf der Zustandsscheibe den linearen Teil M = (1 − x)·diag(1 − d, 1)·Rot(2α). Ein doppelter
  Eigenwert mit Jordan-Block liegt genau bei sin 2α = d/(2 − d). Für den scharfen HC (d = 1, Bestand) heißt das 2α = 90°: Der HC teilt den
  gedrehten Zustand ½ : ½. Für schwachen HC wird daraus d = 2·(2α), im stetigen Grenzfall κ = 2ω: Die Messung dämpft nur eine von zwei
  Komponenten, daher wieder eine Zwei.
- **Blind (Teil C):** Bei d = 1 hat die selbstjustierende Schleife L3 am Fixpunkt b = ½ die Jacobi-Matrix {{0, 0}, {1/√3, 0}} (Wolfram exakt):
  nilpotent, von sich aus, ohne Wahl. L0 und L2 haben dort die Eigenwerte 0 und ±⅓ (kein Jordan-Block); sie bräuchten d = 0,928 bzw. 0,932.
  Für d < 1 schwingen alle drei Schleifen; L3 hat keinen Grenzfall mehr. Mit dem Teil-SWAP statt des Ersetzungskanals dasselbe Bild.
- **Der entscheidende Unterschied:** Beim scharfen HC gehört der Jordan-Block zum Eigenwert **null**. Dann ist M² = 0: Die Schleife vergisst
  eine Störung nach zwei Runden. „Verhältnis = Tiefe“ verlangt dagegen M = λ(1 + N) mit λ ≠ 0, dann wächst das Verhältnis linear mit der
  Rundenzahl (geprüft für d = 0,5 über 20 Runden, Rest 7·10⁻¹⁵). Das gibt es nur für d < 1 bei eingestelltem Winkel, und dort steht keine
  Schleife des Bestands. Der Bestand enthält also den nilpotenten Schritt, aber nicht den Fluss, der sich längs der Tiefe aufsummiert.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A Algebra | Projektor ⇒ ½ : ½ ⇒ K = 2 im einseitigen Anteil; (iE)² = −pq; [j, n±] = ∓2 n± | K1 | erfüllt (nicht blind) |
| A Muster | 42 Fälle, Rest 0; ungerade Einheiten nur bei gleich großen Hälften, keine beim Kern-Kompensator | K1 | erfüllt; Auszählung blind |
| B Runde | Grenzfall bei sin 2α = d/(2 − d); d = 1: 2α = 90° ⇔ HC teilt ½ : ½; stetig κ = 2ω | K2, erster Teil | erfüllt (nicht blind; Qiskit-Kontrolle) |
| C Schleifen | d = 1: nur L3 im Grenzfall (nilpotent, Eigenwert 0). d < 1: keine Schleife | K2, zweiter Teil | nicht erfüllt; blind |
| D Sedenionen | Runde „Kopienwechsel, dann HC“: Jordan-Blöcke bei θ = π/6, π/4, π/2, 3π/4, 5π/6 (Teilung 8 : 8) und π/6, π/3, π/2, 5π/6, π (reelle Achse); keine für den Kern-Kompensator. θ = π/6 ist der Im-Baum (Kernwinkel 45°). Alle zum Eigenwert 0 | – | Vorhersage für den Kern bestätigt; π/4 und π/3 waren nicht vorhergesagt |
| E Zahlen | Fenster von m_W: κ/(2ω) zwischen 0,9830 und 1,0084; Zählpostulat 0,9964; gleichwertig HC-Unschärfe q/p zwischen −0,42 % und +0,86 %, Zählpostulat +0,18 % | – | Umrechnung, keine Herleitung |
| F Anbindung | Der Bestand sagt nicht, dass die Wand zu M diese Runde ist; beim scharfen HC gibt es keine Ablesung längs der Tiefe | K3 | nicht erfüllt |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Die Zwei folgt aus der Projektor-Eigenschaft, in allen Mustern, sofern die Hälften gleich groß sind.
- **K2 nur im ersten Teil.** Der Grenzfall liegt genau bei gleicher Teilung. Eine Schleife des Bestands steht nur beim scharfen HC dort
  (L3), und dann zum Eigenwert 0; für d < 1 keine. Nach dem Wortlaut der Vorab-Notiz ist der zweite Teil nicht erfüllt.
- **K3 nicht erfüllt.**
- **trägt teilweise.**

## Was davon Fortschritt ist und was nur ein Name
- **Fortschritt:** Die Zahl 2 in K = 2 ist keine eigene Setzung mehr. Sie ist die Projektor-Eigenschaft des HC. Aus zwei Setzungen („einseitig“
  und „gleich stark“) ist eine geworden: „Der Erzeuger an der Wand führt nur in eine Richtung über den HC.“
- **Nur ein Name:** „Aperiodischer Grenzfall“ ist die sechste Kennzeichnung derselben Klasse und begründet nichts. Dass L3 dort steht,
  liegt daran, dass der scharfe HC die Zeile von b_S löscht und L3 die Steigung 0 hat (k395); es ist dieselbe Tatsache wie „L3 zieht
  quadratisch an“.
- **Nachträglich, ohne Gewicht:** Am Fixpunkt von L3 stehen b = ½ = tanh p₀ und die Stärke 1/√3 = e^(−p₀) mit p₀ = ½ ln 3. Beides folgt aus
  x = ⅓ und α = π/6 und ist seit k395/H275 bekannt (glatter Fall = Wand 3 : 1); kein neuer Treffer.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Projektor ⇒ c = d = ½ ⇒ einseitiger Anteil mit Verdrehung : Spiegel = 1 : 1 (K = 2) | **hergeleitet** (exakt) |
| gilt ab drei Wänden nur für gleich große Hälften; Kern-Kompensator ohne solche Einheit | **hergeleitet** (blind) |
| Grenzfall der Runde bei sin 2α = d/(2 − d); d = 1 ⇔ HC teilt ½ : ½; κ = 2ω | **hergeleitet** (nicht blind) |
| L3 bei d = 1 nilpotent am Fixpunkt ½; für d < 1 schwingend | **hergeleitet** (blind) |
| Der Erzeuger an der Wand zu M führt nur in eine Richtung über den HC | **gesetzt** (unverändert seit H277; jetzt die einzige Setzung für u² = 0) |
| Die Wand zu M ist eine HC-Runde; HC schwächer als scharf mit eingestelltem Winkel | **gesetzt, wäre neu**; nicht im Bestand |
| Runde und Schleifen L0 bis L3 selbst | Erkundung k395 (gesetzte Regeln x = (1 − b)/(1 + b), tan² α = x) |
| ½ ln 3 im Fenster | **nachträglich** (H271) |

## Bilanz der Setzung u² = 0 (Fortschreibung der Bilanz aus H287)
- H276 bis H296: fünf Namen, kein Grund. H288: Die Eingabe ½ hat eine Herkunft (Spin-Lift), die Anbindung an M nicht.
- H311: Die Zwei hat eine Herkunft (Projektor). Offen ist nur noch die **Einseitigkeit**. Sie ist eine Aussage über Unumkehrbarkeit, und die
  einzige unumkehrbare Operation des Bestands ist der HC als Messung. Die HC-Runde liefert aber den vergessenden Schritt (M² = 0), nicht
  den aufsummierenden Fluss.
- Ist das Ziel selbst gesetzt? Ja, unverändert. Entsteht die Frage nur in einer gewählten Zerlegung? Ja: Sie entsteht nur in der Lesart
  ½ ln 3; im Zählpostulat gibt es sie nicht.

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart).

## Weggabel für den Autor
1. **Strang anhalten** (Empfehlung). Der Stand ist jetzt knapp sagbar: Die Lesart ½ ln 3 braucht genau zwei Setzungen (die Wand zu M trägt
   den Kopienwechsel; der Erzeuger führt nur in eine Richtung über den HC). Beide Zahlen darin, ½ und 2, sind hergeleitet. Eine m_W-Messung
   mit 1 bis 2 MeV entscheidet.
2. **Einseitigkeit als eigene Frage:** Gibt es im Bestand einen HC, der schwach und wiederholt wirkt (d < 1 je Schritt längs der Tiefe)?
   Nur dann kann sich ein Verhältnis aufsummieren. Kandidat wären die Stufen des Hilbert-Shift-Turms als viele schwache Schritte; dafür
   bräuchte es eine Stärke je Stufe, die der Bestand bisher nicht hergibt (wie die „Länge je Zelle“ in H310).
3. **Umgekehrt fragen:** das Zählpostulat in dieser Sprache lesen. Es entspricht einem HC mit 0,18 % Unschärfe bzw. κ/(2ω) = 0,9964. Ob
   die Casimir-Fläche eine solche Unschärfe bedeutet, ist nicht geprüft.

## Folge (wie vorab festgelegt)
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread. Der Kurztext für die Artikel bekommt einen Satz
(`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H311“).

## Vergeben
H311, k535, k535b. Nächste freie Nummern: H312, k536 (vor Vergabe gegen `origin/main` und offene Zweige prüfen).
