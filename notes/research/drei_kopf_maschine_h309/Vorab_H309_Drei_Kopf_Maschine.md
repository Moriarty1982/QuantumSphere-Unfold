# Vorab-Notiz H309: Rotierende Drei-Kopf-Maschine auf dem Spinorband – ein an die Idealisierung angepasster Test

**Stand:** 30.11.2026, vor der Rechnung festgelegt. **Überwiegend nicht blind:** Die Sätze in Abschnitt „Analytisch vorab“ stehen
fest, bevor gerechnet wird; die Rechnung prüft sie und misst dazu einige Zahlen, die vorab nicht bekannt sind (unten als „blind“
markiert). Die Vergleiche mit dem Bestand (kπ/3, π/6, √3/2, ℤ₆) sind **Zahlenähnlichkeiten aus bereits bekannten Befunden** und zählen
nicht als Treffer. Anlass: Marc, 30.11.2026, 10:42–10:57 (MEZ): Ebene aus aneinandergelegten Spinorlinien; drei Qubits als schwebende
Schreib-/Leseköpfe (zwei lesen, einer ist der Zustand); es gibt Drehwinkel, bei denen zwei Köpfe dasselbe Band bearbeiten; jede
Drehung davon weg wählt drei statt zwei Spinoren; die Drehung als Schleife wie bei der Z3 mit geklebtem Band; „wir gehen von einer
idealisierten Fläche aus, die ersten Rechnungen werden höchstwahrscheinlich daneben liegen, aber man könnte einen für so ein Modell
angepassten Test entwickeln“; dazu 10:57: zwei Fälle trennen, (1) beide Leseköpfe auf einem Band („wenig passiert“), (2) Lese- und
Schreibkopf auf einem Band, „interessant, wenn erst geschrieben und dann weiter gelesen wird, ohne dass sich die Köpfe drehen“.

Für: (a) Lage der Generationen (OP4, Setzung SÂ; Strang seit r84 angehalten), (b) Paket V (S₄ → S₅) der Maschinen-Hierarchie.
Register unverändert. Coprozessor und HDL werden nicht angefasst (ruhen).

## Vorwissen geprüft
- **Paket V:** `sources/research/parts/v470/24_computational_specification.tex`, Abschnitte 19AA–19AE: V = (V_∞, V_ext, V_dec) mit
  den Zertifikaten 𝔘^∞ (jedes Bandfenster hat ein echt längeres; beliebig oft, ohne „terminal collapse, bounded cycling artifact,
  hidden global cutoff“), 𝔈^glob (Fortsetzung ohne Nahtdefekt, Abschneiden oder unverträgliche Umnummerierung) und 𝔇^ext (Dekodierung
  verträgt Verlängerung; Einschränkung auf ein Teilfenster vertauscht mit dem Auslesen; keine neue Mehrdeutigkeit). Unbedingt steht der
  Companion bei S₁, bedingt bei S₅ entlang einer zertifizierten Route. Ein Modell, das die drei Bedingungen erfüllt, ist ein Kandidat
  für einen Referenzkern ℛ; es schließt die Lücke nicht, solange der Transport vom Companion in dieses Modell nicht gezeigt ist.
- **Z3 und Schleife:** `paper/qam-standalone/s9_tape.tex` (Rojas 1998): Die Z3 wird durch das geklebte Band universell, aber nur im
  beschränkten Sinn (endlicher Speicher). Der eigene Ausführer ist dort ausdrücklich „universal only in the bounded sense“.
- **Lage der Generationen:** H293 (k510): Lage (N), keine Gerade, gibt σ = +1; Lage (G), Quaternion-Tripel, gibt σ = −1;
  Rest² = cos² 6δ; Zwischenlagen haben keine Lösung (Rest |sin 2χ|). H295: SÂ ⇔ Lage (N), nicht hergeleitet. H298–H300 (r84): kein
  Grund für die Lage im Bestand; Strang angehalten. H300: U_k = Θ^k U₀ mit Θ = ψ∘g der Ordnung 3 (ψ = Phase e^{2πi/3} auf den
  Richtungen).
- **Kopien bei kπ/3:** H237/H290 (reelle Formen bei kπ/3), H245 (ℤ₆-Zweig), H247 (Spinor, Brannen-Phase δ = θ/2), H288 (|½ + J| = √3/2).
- **Bänder:** H191 (`spin_baender_h191`, Schleife über Bänder verschiedener Spins, Casimir-Profil widerlegt), H192, k399/k420 (Bänder auf
  der Sphäre), H137 (`bandschaltung_ueberlagerung_2026_11_25`). Dort ist „Band“ ein Spin-j-Band der QTape-Maschine, kein Linienraster
  mit mehreren Köpfen. Eine Mehrkopf-Geometrie, Zöpfe (Suche „Zopf|braid|Burau“: kein Treffer in `notes/`, `wiki/`, `analysis/`) oder
  ein rollendes Dreieck gibt es im Bestand nicht.
- **Laufend:** H305 (Teichmüller-Thread). Berührung möglich (Zopfgruppe B₃ → SL(2,ℤ)); hier wird nur die Gruppentatsache benutzt.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser trifft zu.
- **Gesamtbild:** berührt T14 (QAM als Maschine) und, als Lesart, die Generationen (OP4). Keine These wird geändert.
- **Rechenwerkzeuge:** Geometrie, Störungen und Automaten in Python (numpy); exakte Gruppen- und Winkelaussagen in Wolfram
  (Gegenprobe). Qiskit wird nicht gebraucht (keine Schaltung, keine Messsimulation). Der HDL-Vergleich entfällt: `RUN_TAPE` und seine
  Übergangsregeln werden weder geändert noch wird über sie etwas behauptet.

## Modell
- **Fläche:** Ebene mit Blattfunktion h(x, y); die Spinorlinien sind die Höhenlinien h = const. Ideal: h = y (gerade, parallele
  Linien). „Aneinandergelegt“ heißt im Ideal: Kontinuum von Linien. Daneben das Raster: Linien bei h ∈ a·ℤ, Zellen der Länge ℓ längs
  der Linie.
- **Köpfe:** p_k(θ) = c + R·(cos(θ + 2πk/3), sin(θ + 2πk/3)), k = 0, 1, 2; Seite s = √3·R. Rollen: Köpfe 0 und 1 lesen (L₁, L₂), Kopf 2
  ist der Zustand und schreibt (S).
- **Lesen:** Kopf k arbeitet auf der Linie h(p_k). Spinor: Drehung des Kopfes um θ gegen die Linie gibt die Phase θ/2.
- **Bewegung:** (i) reine Drehung um den festen Schwerpunkt; (ii) Drehung mit gleichmäßigem Vorschub längs der Linien; (iii) Rollen
  ohne Schlupf (Drehung um 2π/3 um eine Ecke je Schritt).
- **Schritt der Maschine:** neuer Zustand = f(L₁, L₂, S_alt), f eine der 256 Booleschen Funktionen von drei Bits (Zellen tragen im
  Lauf ein Bit; beim Universalitäts-Beispiel ein Bitpaar).

## Analytisch vorab (nicht blind; die Rechnung prüft nur nach)
- **A1, Ausnahmewinkel.** F_ab(θ) = h(p_a) − h(p_b). Wegen p_a(θ + 2π/3) = p_{a+1}(θ) sind die drei Funktionen Verschiebungen einer
  Funktion F mit F(θ) + F(θ + 2π/3) + F(θ + 4π/3) = 0. F hat Mittelwert null, also mindestens zwei Nullstellen je Umlauf: **mindestens
  sechs Lagen „zwei Köpfe auf einer Linie“ je Umlauf, für jede stetige Blattfunktion**, solange die Köpfe auf einem gemeinsamen Kreis
  um das Drehzentrum sitzen. Im Ideal sind es genau sechs, im Abstand π/3. Die Lage „alle drei auf einer Linie“ braucht zwei
  Bedingungen zugleich und tritt generisch nicht auf.
- **A2, Zählung 2 ↔ 3.** Im Kontinuum werden generisch drei Linien gewählt, zwei nur an den Ausnahmewinkeln (Maß null). Im Raster haben
  die Ausnahmelagen eine Breite der Ordnung a/s.
- **A3, Rollen der sechs Lagen.** Je Umlauf: zweimal L₁ und L₂ auf einer Linie (Fall LL), viermal ein Lesekopf und S auf einer Linie.
  Von diesen vier liegt bei fester Vorschubrichtung zweimal S **vor** dem Lesekopf (Fall SL: der Lesekopf liest später, was S
  geschrieben hat; Rückkopplung mit Verzögerung d = s/ℓ Zellen) und zweimal **hinter** ihm (Fall LS: gelesen, dann überschrieben; keine
  Rückkopplung). Marcs Fall (2) ist SL.
- **A4, Schleife und Vorzeichen.** Die Drehung dreier Punkte um 2π ist in der Zopfgruppe B₃ der volle Twist Δ² = (σ₁σ₂)³, das Zentrum
  von B₃; die Drehung um 2π/3 ist σ₁σ₂. In der reduzierten Burau-Darstellung bei t = −1 (Bild SL(2,ℤ)) ist Δ² = −1, σ₁σ₂ hat
  Ordnung 6 mit Eigenwerten e^{±iπ/3}, Δ hat Ordnung 4. Das Spinor-Vorzeichen der Drehung um 2π entsteht also schon aus dem Tausch der
  drei Köpfe. In B₃ selbst hat Δ² unendliche Ordnung. Lehrbuchwissen (aus Vorwissen); Wolfram prüft die Matrizen.
- **A5, reine Drehung ist beschränkt.** Bei festem Drehzentrum überstreichen die Köpfe einen Kreis; im Raster sind das endlich viele
  Zellen. Die Maschine ist dann ein endlicher Automat und kehrt in eine Periode zurück. Das ist die Z3 mit geklebtem Band:
  universell nur im beschränkten Sinn. **Die Drehung allein kann V_∞ nicht erfüllen.**
- **A6, Vorschub ohne Rückkehr ist auch beschränkt.** Bei gleichmäßigem Vorschub wird jede Zelle nur in einem beschränkten Zeitfenster
  besucht. Fall LL und Fall LS sind dann gleitende Fensterfunktionen (Reichweite ≤ d Zellen). Fall SL ist eine Rückkopplung über eine
  Verzögerungsstrecke fester Länge d: ein endlicher Automat mit höchstens 2^d Zuständen je Linie, aber mit unbegrenzter Nachwirkung
  eines einzelnen Bits. Der Speicher d = s/ℓ hängt an der Idealisierung (im Kontinuum ℓ → 0 ist er formal unendlich).
- **A7, Rollen ohne Schlupf.** Auf dem Dreiecksgitter (Linienabstand a = (√3/2)·s) erreicht das rollende Dreieck alle gleich
  orientierten Gitterdreiecke; das Gitter ist dreifärbbar, und Kopf k steht immer auf Farbe k. Die Zuordnung „welcher Kopf, welche
  Rolle“ ist wegunabhängig. Auf einem Kegel mit n statt 6 Dreiecken um eine Spitze kommt das Dreieck um den Fehlwinkel (6 − n)·π/3
  gedreht zurück: die Köpfe passen wieder genau für gerades n, das Spinor-Vorzeichen nur für n ≡ 6 (mod 12).
- **A8, zwei Rastertypen.** Stehen an den Ausnahmewinkeln alle drei Köpfe auf Rasterlinien, so gilt a | (√3/2)·s (Typ A, zwei Linien).
  Stehen sie 30° daneben auf drei gleich weit entfernten Linien, so gilt a | s/2 (Typ B, drei Linien). Beides zugleich geht nicht
  (√3 irrational).
- **A9, Koide-Bild (bekannt, nur zur Einordnung).** Die Höhen dreier Ecken eines gleichseitigen Dreiecks mit Mittelpunktshöhe 1 und
  Umkreisradius √2 sind 1 + √2·cos(δ + 2πk/3), also die Brannen-Form der √m_k. „Zwei Köpfe auf einer Linie“ ⇔ zwei gleiche √m ⇔
  δ ≡ 0 (mod π/3); „drei gleich weit entfernte Linien“ ⇔ δ ≡ π/6 (mod π/3), die Baumphase des Re-Sektors. Die Baumphase π/12 des
  Im-Sektors ist kein Symmetriepunkt des Dreiecks über den Linien (Abstandsverhältnis 1 + √3, mit keinem Raster verträglich).

## Der angepasste Test
Weil die Fläche idealisiert ist, werden die Größen des Modells **vor** jedem Vergleich in drei Klassen sortiert. Nur Klasse 1 und 2
dürfen als Beleg zählen. Zahlen der Klasse 3 zählen nur mit einem Fehlerband, das aus dem Störlauf kommt und nicht aus Messfehlern.

| Klasse | Bedeutung | Vorab einsortiert |
|---|---|---|
| 1 topologisch | überlebt jede stetige Verformung | Anzahl der Ausnahmelagen (≥ 6), Zählung 2 ↔ 3, Reihenfolge der Paare (reduziertes Wort), Zopfklasse Δ², Vorzeichen −1 nach 2π, Fälle LL/SL/LS (je 2), Beschränktheit bei reiner Drehung |
| 2 symmetriegeschützt | gilt, solange eine Symmetrie hält (gleiche Köpfe, gerade Linien, flache Fläche) | Abstand π/3, Wegunabhängigkeit beim Rollen, gleiche Rollen der drei Köpfe |
| 3 metrisch | hängt an der Idealisierung | Lage der Winkel im Einzelnen, Breite der Ausnahmelagen, √3/2, Rastertyp A/B, Speicher d = s/ℓ, Mittelpunktshöhe und Radius (Koide-Wert) |

**Störungen (Stärke ε, je 200 Ziehungen, Startwert 20261130):**
- P1 gekrümmte Linien: h = y + ε·R·g(x, y), g glattes Zufallsfeld (6 Fourier-Moden, Wellenlängen 2R bis 8R, |g| ≤ 1).
- P2 ungleiche Köpfe: jede Ecke um ε·R zufällig verschoben; Drehzentrum bleibt.
- P3 versetztes Drehzentrum: Zentrum um ε·R neben dem Schwerpunkt.
- P4 ungleiche Abstände im Raster: Linien bei a·(m + ε·ξ_m), ξ gleichverteilt in [−1, 1].
- P5 Rauschen: Kopfhöhen je Winkelschritt mit Gauß-Rauschen ε·R.
- P6 Krümmung der Fläche: Kegel mit n Dreiecken um die Spitze (n = 3 … 9), exakt.
ε ∈ {0; 0,01; 0,03; 0,1; 0,3; 1}.

**Blind gemessen** (vorab nicht bekannt): die Schwelle ε* je Störfamilie, bis zu der in allen Ziehungen genau sechs Lagen in der
richtigen Reihenfolge auftreten; die Verschiebung der Winkel je ε (Fehlerband der Klasse 3); der Anteil der 256 Regeln mit unbegrenzter
Nachwirkung in den Fällen LL, LS, SL; die Periodenlängen im Fall SL für d ∈ {1, 2, 3, 5}.

## Kriterien, vorab festgelegt

### Teil 0, Sortierung (Voraussetzung für alles Weitere)
- **K0a:** Für P1 und P3 treten bei ε ≤ 0,03 in allen Ziehungen genau sechs Lagen je Umlauf auf, und das Wort der Paare ist
  (01), (20), (12) zweimal hintereinander (bis auf zyklischen Anfang und Umlaufsinn). Für jedes ε ist die Anzahl gerade und ≥ 6 (P1).
  Scheitert das, ist A1 falsch angewandt und der Lauf ungültig.
- **K0b:** Die Winkel der Lagen verschieben sich bei P1–P3 in erster Ordnung in ε (Klasse 3). Das gemessene mittlere Fehlerband bei
  ε = 0,1 wird als „Idealisierungsfehler“ festgehalten. Ein Vergleich eines Modellwinkels mit einer Zahl des Bestands gilt nur dann als
  Treffer der Klasse 3, wenn er innerhalb von einem Zehntel dieses Bands liegt **und** vorab in der Liste unten steht.
- **Look-elsewhere:** Die Liste der Vergleiche ist: kπ/3 (H237), π/6 und π/12 (Baumphasen), √3/2 (H288), ℤ₆/ℤ₃ (H245, H300),
  Vorzeichen nach 2π. Alle sechs sind aus dem Bestand bekannt und folgen aus der Dreier-Symmetrie mit Halbwinkel; **keiner zählt als
  Treffer.** Sie werden nur als „stimmt überein, erwartbar“ oder „stimmt nicht“ berichtet.

### Teil (a), Lage der Generationen
Wörterbuch (gesetzt, das einfachste): gewählte Linien ↔ unabhängige Richtungen in Im 𝕆. Zwei Linien ↔ zwei Erzeuger, das dritte Feld
ist ihr Produkt ↔ Lage (G), Gerade. Drei Linien ↔ drei unabhängige Erzeuger ↔ Lage (N), keine Gerade.
- **Ka1 (Zählung, Klasse 1):** Der Anteil des Umlaufs mit drei verschiedenen Linien ist im Kontinuum 1 und bleibt es unter P1–P3
  (Anteil „zwei Linien“ ≤ 10⁻³ bei 10⁵ Winkelschritten). Im Raster fällt er mit a/s. Erwartet: erfüllt (nicht blind).
- **Ka2 (trägt die Idee die Lage?):** „Trägt“ nur, wenn die Maschine an den Lagen mit **drei** Linien arbeitet, also Lesen und
  Schreiben dort stattfinden, und diese Lagen im Raster ausgezeichnet sind (Typ B). Arbeitet sie an den Ausnahmelagen (zwei Linien,
  Typ A), dann gibt das Wörterbuch mit H293 die Lage (G), also das verworfene Vorzeichen σ = −1: „trägt nicht“. Hängt die Antwort nur
  an der Wahl des Rastertyps, ist das Urteil „trägt teilweise“: die Setzung SÂ ist dann in die Gitterkonstante verschoben, nicht
  begründet.
- **Ka3 (Zwischenlagen):** In H293 haben Zwischenlagen keine Lösung. Die Maschine müsste also an den Arbeitslagen einrasten. Geprüft
  wird, ob eine der drei Bewegungen (i)–(iii) solche Rastlagen hat und welche (zwei oder drei Linien). Keine Rastlage: „kein Grund für
  die Lage aus diesem Modell“.
- **Nicht als Beleg zugelassen:** Rest² = cos² 6δ aus H293 hat die Periode π/6 der Symmetrielagen des Dreiecks über den Linien. Das
  ist bekannt und wird nur notiert.

### Teil (b), Paket V
- **Kb1 (V_∞):** Anzahl verschiedener besuchter Zellen nach n Umläufen. „Erfüllt“ nur bei unbeschränktem Wachstum. Erwartet (A5):
  reine Drehung beschränkt, also **widerlegt als Quelle von V_∞**; Vorschub und Rollen unbeschränkt.
- **Kb2 (V_ext):** Bei Vorschub und beim Rollen ist das Wort der Lagen in jedem Umlauf gleich (ideal, 1000 Umläufe), und beim Rollen
  auf geschlossenen Wegen (1000 Zufallswege, Länge bis 200 Schritte) kommt jeder Kopf auf seine Ecke zurück. Auf dem Kegel (P6) gilt
  das nur für die n aus A7. Ein Nahtdefekt auf der flachen Fläche widerlegt Kb2.
- **Kb3 (V_dec):** Die Dekodierung (welches Paar, welcher Fall LL/SL/LS) ist unter P1–P4 für ε < ε* in allen Umläufen richtig. Bei
  Rauschen ohne Schranke (P5) ist die Fehlerrate je Umlauf größer als null; dann gilt V_dec **nur für beschränkte Störungen**. Trägt,
  wenn ε* > 0 für P1–P4.
- **Kb4 (die zwei Fälle, Marc 10:57):** Maschine mit Vorschub, 256 Regeln, d ∈ {1, 2, 3, 5}, Band 400 Zellen, 20 Zufallsbänder je
  Regel. Gemessen wird die Nachwirkung eines umgedrehten Bits. Vorab: Fall LL und Fall LS haben für jede Regel Nachwirkung ≤ d Zellen
  („wenig passiert“ bestätigt); Fall SL hat für einen Teil der Regeln Nachwirkung bis zum Bandende. Marcs Vermutung **trägt**, wenn
  genau das eintritt. Dazu: die Folge im Fall SL ist bei konstantem zweitem Eingang schließlich periodisch mit Periode ≤ d·2^d
  (endlicher Automat). Ist die Periode bei einer Regel größer, ist A6 falsch.
- **Kb5 (reicht es für Universalität auf Fenstern?):** Regel 110 wird mit Bitpaaren je Zelle nur aus Schritten „zwei Köpfe lesen auf
  Linie m, der dritte schreibt auf Linie m + 1“ nachgebaut (Fall LL, jede Linie ein Zeitschritt). Vergleich mit der direkten Regel 110
  für Fenster W = 64 und 128 über 64 Schritte: gleich in allen Zellen; die Einschränkung des großen Fensters auf das kleine stimmt im
  Abhängigkeitskegel überein (Bedingung 2 von 𝔇^ext). Das zeigt relative Universalität auf beliebig langen Fenstern für das Modell,
  **nicht** S₅ für den Companion.
- **Gesamturteil (b):** „Trägt“ nur, wenn die Drehung selbst V_∞ liefert. Liefert erst Vorschub oder Rollen die Unbeschränktheit und
  die Drehung nur Schleife und Rollentausch: „trägt teilweise“ (die Drehung ist die Z3-Schleife, beschränkt; was fehlt, ist der
  Vorschub). Scheitern Kb2 oder Kb3 schon auf der idealen Fläche: „widerlegt“.

## Folge, vorab festgelegt
- Aus einem bestandenen Lauf folgt **keine** Aussage über Zahlen des Registers und kein Schluss „Companion bei S₅“. Es folgt nur,
  welche Teile von Marcs Bild robust sind und wo die offene Wahl sitzt.
- Kein OP wird als geschlossen dargestellt. OP4 (Lage, SÂ) und die Maschinenstufe bleiben, wie sie sind.
- Eine nächste Frage (etwa ein festes Wörterbuch Linien ↔ Fano-Punkte, oder eine Verzögerungsstrecke wachsender Länge) braucht eine
  eigene Vorab-Notiz.

## Dateien
`k533_test_h309.py` → `k533_out.txt` (Python); `k533b_gegenprobe.wl` → `k533b_out.txt` (Wolfram: A1 symbolisch im Ideal, A4
Burau-Matrizen, A7 Fehlwinkel, A8/A9 Winkel exakt).
