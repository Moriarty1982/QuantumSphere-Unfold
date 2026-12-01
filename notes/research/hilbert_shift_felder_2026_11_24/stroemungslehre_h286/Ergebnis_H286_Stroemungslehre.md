# Ergebnis H286 (k503): Die Wand als Strömung. K = 2 ist die einfache Scherströmung; Haftung oder ein Endzustand am Rand der Stabilität gäben sie ohne Feinabstimmung, stehen aber nicht im Bestand

Stand 29.11.2026. Vorab-Notiz: `Vorab_H286_Stroemungslehre.md` (Commit e790a0c). Anlass: Frage des Autors („Woraus könnte es folgen? Hast du
schon mal versucht, Strömungslehre anzusetzen?“). **Überwiegend nicht blind:** Das Wörterbuch, der Satz zur Haftung, die Lage des
Rayleigh-Rands, Beltrami und die neutrale Kelvin-Helmholtz-Lösung standen vor der Rechnung auf Papier. Blind waren das Verhalten des
Relaxationsmodells (Fixpunkt oder Schwingung, Endwert auf dem Gitter) und die Wellenzahl größter Anfachung mit ihren Lesarten.

## Urteil
**Trägt teilweise** (wie vorab erwartet). K1 und K2 sind erfüllt, K3 nicht.
- Die Zuordnung ist exakt und keine Wahl: Drehung ist Wirbel, Schub und Spiegel sind Verzerrung, und Q = −u².
- Zwei Mechanismen der Strömungslehre geben u² = 0 ohne Feinabstimmung: die Haftbedingung (exakt) und die Relaxation auf den Rand der
  Stabilität (u² = ν², also u² → 0 bei kleiner Dämpfung).
- Die Zutaten dieser Mechanismen (Zähigkeit; Antrieb, Rückwirkung, Dämpfung) stehen nicht im Bestand, und bei der Wandtiefe ½ ln 3 allein
  greift die Relaxation nicht.
- Das Register bleibt beim Zählpostulat, OP1 bleibt offen.

## Befund

**S1 Wörterbuch (K1, erfüllt).** Liest man die Feldregel ψ′ = u ψ als Bahn eines Teilchens in einer ebenen linearen Strömung, so ist u der
Geschwindigkeitsgradient.
- Die spurfreien reellen 2×2-Matrizen sind die Wandalgebra. Der antisymmetrische Teil ist a·i (Wirbelstärke −2a), der symmetrische Teil
  b·j + c·k (Verzerrungsrate 2√(b² + c²)). Das Okubo-Weiss-Maß ist Q = a² − b² − c² = −u² (symbolisch exakt, beide Werkzeuge).
- Die Killing-Form ist diag(−8, +8, +8) in der Basis i, j, k. Es gibt genau eine kompakte Richtung. Auf der Höhenlinie (H285) hat die Drehung
  keinen reellen festen Punkt, der Schub zwei. „Drehung ↔ Wirbel, Schub ↔ Verzerrung“ ist damit eine Eigenschaft der Algebra.
- Die drei Typen: u² < 0 geschlossene Bahnen, u² > 0 Staupunkt mit Streckung, u² = 0 einfache Scherströmung (Couette), bei der Wirbelstärke
  und Verzerrungsrate gleich groß sind. Das ist die Gleichgewichtung aus H285.
- Gesetzt bleibt: dass ψ′ = u ψ eine Strömung ist, und dass u keinen Einheitsanteil hat (Volumentreue).

**S2 Haftbedingung.**
- Satz: Verschwindet die Geschwindigkeit auf einer Wand, so ist der Gradient dort τ ⊗ n, und sein Quadrat ist (n·τ) τ ⊗ n. Bei Volumentreue
  ist n·τ = 0, also u² = 0. Das gilt für jede glatte Strömung, in zwei und drei Dimensionen (symbolisch, beide Werkzeuge).
- Umkehrung für lineare ebene Strömungen: det u = −u². Eine Linie ruhender Punkte gibt es genau bei u² = 0.
- Einordnung: Für die lineare Feldregel ist das H284 B (ruhender Zustand ⇔ u² = 0) in anderer Sprache. Neu ist die Lesart: u² = 0 heißt
  „die Strömung haftet an etwas“. In der Strömungslehre ist Haftung eine Folge der Zähigkeit; eine ideale Flüssigkeit gleitet. Zähigkeit an
  der Wand steht nicht im Bestand.

**S3 Gedrehte Verzerrung, Rayleigh-Kriterium, Relaxation.**
- (a) H280 als Strömung: Eine Verzerrung der Stärke m, deren Hauptachsen sich mit der Winkelgeschwindigkeit K/2 drehen, ist im mitgedrehten
  Rahmen m j + (K/2) i (exakt). Der Anteil (K/2) i ist der Coriolis-Anteil des Rahmens. u² = m² − K²/4 vergleicht Verzerrung mit der Drehung
  ihrer Achsen.
- (b) Rayleigh: Störungen in einer rotierenden Scherströmung folgen A = (2Ω − S/2) i + (S/2) k mit A² = −2Ω(2Ω − S) = −κ². Der Rand κ² = 0
  liegt bei S = 2Ω (keine absolute Wirbelstärke) oder Ω = 0 (reine Scherung). Das ist u² = 0 mit gleichen Gewichten von Dreh- und Scheranteil.
  Der Rand der Stabilität aus H284 ist also das Rayleigh-Kriterium.
- (c) Relaxation (blind): Modell ψ′ = (m j + (K/2) i − ν) ψ, m′ = γ(m₀ − m) − ε ψᵀjψ. Die Störung wächst, solange die Verzerrung überwiegt, und
  zieht ihre Energie aus der Verzerrung. Ergebnis auf dem festen Gitter (96 Läufe, K = 2):
  - m₀ über der Schwelle (72 Läufe): m endet bei √(K²/4 + ν²), größte Abweichung 4·10⁻¹², keine Schwingung (Schwankung ≤ 3·10⁻⁸).
    Der Endwert hängt nicht von m₀, γ, ε ab. Wolfram: derselbe Fixpunkt analytisch, Jacobi-Eigenwerte mit negativem Realteil an vier
    Punkten, NDSolve an drei Punkten.
  - m₀ unter der Schwelle (24 Läufe): m bleibt bei m₀, die Störung stirbt aus. Der Mechanismus ist einseitig.
  - Ohne Antrieb und Dämpfung bleibt m nicht am Rand stehen: Es schwingt zwischen 2 und 0 (Energie erhalten auf 7·10⁻¹²).
  - Im Endzustand ist u² = ν² ≥ 0, also B/A ≤ 0. Die Lesart liegt bei oder knapp unter ½ ln 3: 0,549301 (ν = 0,01), 0,549256 (0,03),
    0,548754 (0,1), 0,544387 (0,3). Im Fenster der W-Masse liegt sie für ν/m ≤ 0,0648.
- Grenzen: Die Form des Modells ist gewählt. Der Endwert folgt aber nur aus „Anfachung = Dämpfung im stationären Zustand“ und hängt deshalb
  nicht an den Einzelheiten. Das Modell braucht viele Wandtiefen (Anfachung über ½ ln 3 bei m₀ = 1,2 nur Faktor 1,43) und dieselbe Koordinate
  für Tiefe und Relaxation. Bei der Tiefe ½ ln 3 allein greift es nicht, wie der Knick in H284.

**S4 Beltrami-Strömung.** v = m (cos Kz, sin Kz, 0) erfüllt rot v = −K v und v × rot v = 0 für jedes m und K. Die Helizitätsdichte −K m² hat
kein Extremum bei K = 2m. Keine Bindung. (Der Gradient ist für jedes K nilpotent; das ist die Aussage „Parallelströmung“, keine Aussage über
K.)

**S5 Kelvin-Helmholtz an der Wand.** Für die Scherschicht U = tanh(m s) ist die neutrale Wellenzahl α_c = m (exakt, ψ = sech). Die größte
Anfachung liegt bei α_max = 0,445 m (Python 0,4454; Wolfram 0,4467; Rate 0,190). Lesarten bei der Tiefe ½ ln 3: K = α_c gibt 0,511306;
K = α_max 0,5022; K = 2α_max 0,5089 (alle außerhalb); K = 2α_c gibt 0,549306. Dieser Treffer hängt am Faktor 2 und zählt nach der Vorab-Notiz
als gesetzt.

## Antwort auf die Frage des Autors
Aus der Strömungslehre könnte die Gleichgewichtung auf drei Wegen folgen. Alle drei führen auf dieselbe Bedingung u² = 0.
1. **Haftung:** Etwas ruht, und die Strömung haftet daran. Braucht Zähigkeit.
2. **Parallelströmung:** Die Strömung hängt nur von einer Koordinate quer zu ihrer Richtung ab. Das ist eine Symmetrie (Verschiebung längs
   der Strömung); dann ist u² = 0 für jedes Profil.
3. **Endzustand am Rand der Stabilität:** Die überwiegende Verzerrung facht Störungen an, die sie abbauen, bis Anfachung und Dämpfung gleich
   sind. Braucht Antrieb, Rückwirkung und kleine Dämpfung.

Gegenüber H284 ist der dritte Weg ein Fortschritt: Die frei gewählten „Kosten der Verdrehung“ entfallen, und der Endwert hängt von keinem
Parameter außer der Dämpfung ab.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, Python und Wolfram):** Wandalgebra = ebene volumentreue Geschwindigkeitsgradienten; Q = −u²; Zuordnung über die
  Killing-Form; Satz zur Haftung mit Umkehrung; H280 = Verzerrung mit gedrehten Hauptachsen; Rayleigh-Rand = u² = 0; stabiler Fixpunkt des
  Modells bei u² = ν²; neutrale Wellenzahl α_c = m.
- **Gesetzt:** ψ′ = u ψ als Strömung; Volumentreue; Haftung bzw. Zähigkeit; die Form des Relaxationsmodells mit Antrieb über der Schwelle;
  kleine Dämpfung; in S5 der Faktor 2.
- **Nachträglich:** Der Endzustand der Relaxation liegt auf der Seite u² ≥ 0 (Lesart ≤ 0,549306), das Zählpostulat auf der anderen
  (B/A = +0,0018, Lesart 0,549406). H284 nannte als einseitige Schranke die Gegenseite (K ≥ 2m, „Stabilität ohne Dämpfung“). Die Richtung
  der Abweichung hängt also an der Annahme über die Dämpfung; für ν → 0 treffen sich beide bei ½ ln 3. Keine Vorhersage des Registers.

## Weggabel für den Autor
Keine Fortsetzung ändert das Register.
1. **Hier anhalten.** Die Lesart ½ ln 3 bleibt benannte Alternative; die Setzung heißt jetzt „die Wand ist eine einfache Scherströmung“.
2. **Der Haftung nachgehen** (Empfehlung, falls weiter). Haftung heißt: u hat einen Kern, ist also ein Nullteiler der Wandalgebra. Nullteiler
   stehen im Bestand (H239, H240: ein Nullteiler teilt 𝕊). Zu prüfen wäre, ob die Wand zu unserem Frame ein solcher Nullteiler ist und ob das
   aus dem Turm folgt statt gesetzt zu sein. Das ist eine Frage an die Algebra und braucht keine Zähigkeit. Nicht geprüft.
3. **Der Dämpfung nachgehen.** Gibt es im Bestand einen Verlust an der Wand (etwa über G)? H278 fand, dass G u² erhält; das spricht eher
   dagegen.

## Look-elsewhere
Vier Kandidaten, in S5 vier feste Lesarten. Der eine Treffer in S5 zählt vorab nicht. Kein Parameter wurde auf das Fenster eingestellt.

## Folge (wie vorab festgelegt)
- Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.
- Kurztext: ein Satz (`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H286“).

## Werkzeuge und Grenzen
Python (numpy, scipy, sympy; `k503_test_h286.py`, `k503_out.txt`, Laufzeit etwa zwei Minuten): symbolische Teile mit sympy, Modell mit LSODA
auf 96 Gitterpunkten, Rayleigh-Gleichung mit finiten Differenzen. Wolfram Language (`k503b_gegenprobe.wl`, `k503b_out.txt`): alle exakten
Aussagen mit symbolischem Nullrest, Fixpunkt des Modells analytisch mit Jacobi-Matrix, NDSolve an drei Punkten, Rayleigh-Gleichung auf anderem
Gitter. Gemeinsame Zahlen stimmen auf die gezeigten Stellen überein, außer α_max (flaches Maximum, 0,4454 gegen 0,4467; keine Lesart wechselt
die Seite). Im Python-Lauf wurde vor dem abgelegten Lauf eine Zeile berichtigt (S3 (a): Drehrichtung des mitgedrehten Rahmens; die erste
Fassung gab eine von s abhängige Matrix); kein anderer Wert hing daran. Qiskit und HDL-Vergleich nicht einschlägig.
Literatur: Okubo-Weiss-Kriterium, Rayleigh-Kriterium, Anpassung turbulenter Scherströmungen an den Rand der Stabilität und die Werte von
Michalke zur tanh-Scherschicht sind aus dem Gedächtnis angeführt und nicht nachgeschlagen; die Rechnungen hier hängen nicht daran.
Grenzen: ebene lineare Strömung; ein Minimalmodell; keine Navier-Stokes-Rechnung; S5 nur reibungsfrei.

Vergeben: H286, k503. Nächste frei: H287, k504 (vor Vergabe gegen `main` und offene Zweige prüfen).
