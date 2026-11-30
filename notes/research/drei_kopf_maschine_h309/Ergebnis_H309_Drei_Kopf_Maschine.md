# Ergebnis H309 (k533): Die Drehung der drei Köpfe ist die Z3-Schleife (beschränkt); robust sind Zählung, Reihenfolge und Vorzeichen, die Lage der Generationen hängt an der Richtung der Linien

**30.11.2026.** Vorab-Notiz `Vorab_H309_Drei_Kopf_Maschine.md` (Commit 742b552, vor der Rechnung). Skript `k533_test_h309.py`, Ausgabe
`k533_out.txt`; Wolfram-Gegenprobe `k533b_gegenprobe.wl`, `k533b_out.txt`. Für OP4 (Lage, SÂ) und die Maschinenstufe (Paket V).
Register unverändert. Überwiegend **nicht blind** (die Sätze A1–A9 standen vorab fest); blind gemessen sind die Schwellen, das
Fehlerband und die Zahlen zu den Fällen LL/LS/SL.

**Urteile nach Vorab:** Teil 0 (Sortierung) erfüllt. Teil (a) Lage: **trägt teilweise.** Teil (b) Paket V: **trägt teilweise.**
Marcs Vermutung zu den zwei Fällen (10:57): **trägt.**

**Offengelegt:** Lauf 1 (`k533_out_lauf1_fehlerhaft.txt`) meldete K0a als nicht erfüllt. Ursache war die Auswertung: Die idealen
Nullstellen (30°, 90°, …) lagen genau auf Gitterpunkten des Winkelrasters, und die Suche nach Vorzeichenwechseln übersah sie bei
ε = 0 und bei P3. Das Winkelraster ist jetzt um einen Bruchteil eines Schritts versetzt; Modell, Kriterien und Startwert sind
unverändert. Die Teile ab Kb4 sind in beiden Läufen gleich. In der Wolfram-Gegenprobe gab ein Vergleich sortierter Eigenwertlisten
zuerst `False` (Sortierung, kein Rechenfehler); ersetzt durch das charakteristische Polynom (`True`).

## Der Test, der zu dem Modell passt
Die Größen des Modells sind vor jedem Vergleich in drei Klassen sortiert. Der Störlauf bestätigt die Sortierung:

| Klasse | Größe | Befund |
|---|---|---|
| 1 topologisch | Anzahl der Lagen „zwei Köpfe auf einer Linie“ | genau 6 je Umlauf in allen Ziehungen bis ε = 1 (P1, P2), bis ε = 0,7 bei P1+P2 und P1+P3; immer gerade und ≥ 6 |
| 1 | Reihenfolge der Paare (01), (12), (02), (01), (12), (02) | unverändert, solange es 6 Lagen sind; bei P1+P3, ε = 1 in 1 von 200 Fällen 8 Lagen, das gekürzte Wort bleibt richtig |
| 1 | Zählung: generisch drei Linien, zwei nur an den Lagen | 6 von 10⁵ Winkelschritten, auch unter P1 und P2 |
| 1 | Zopf: Drehung um 2π = voller Twist Δ² = (σ₁σ₂)³; bei t = −1 ist Δ² = −1, σ₁σ₂ hat Ordnung 6, Δ Ordnung 4 | exakt (Wolfram) |
| 2 symmetriegeschützt | Abstand π/3 der Lagen | nur im Ideal; verschiebt sich linear in ε |
| 2 | Wegunabhängigkeit beim Rollen (Kopf k bleibt auf Farbe k) | flach: 1727 von 1727 Rückkehren richtig; auf dem Kegel nur für gerades n |
| 3 metrisch | Lage der Winkel | Versatz 10,4° bis 11,8° je Einheit ε (P1), 18° bis 19° (P2) |
| 3 | Breite der Lagen im Raster | Anteil „zwei Linien“ ≈ a/s (0,47 bei a/s = 0,5; 0,099 bei 0,1; 0,0094 bei 0,01) |
| 3 | √3/2, Rastertyp, Speicher d = s/ℓ, Koide-Wert der Höhen | hängen an Abständen |

- **K0a erfüllt.** P1 und P3: bei ε ≤ 0,03 in allen Ziehungen genau sechs Lagen im richtigen Wort; bei P1 für jedes ε gerade und ≥ 6.
  P3 allein hat auf geraden Linien gar keine Wirkung (Versatz 0,0000°): Die Höhenunterschiede hängen nicht am Drehzentrum.
- **K0b, Idealisierungsfehler.** Bei ε = 0,1 (Linien um ein Zehntel des Umkreisradius verbogen) verschieben sich die Winkel im Mittel um
  **1,04°**. Ein Winkelvergleich der Klasse 3 dürfte also höchstens auf **0,10°** stimmen müssen, um bei dieser Störstärke als Treffer
  zu zählen. Das ist das Maß, das hier an die Stelle eines Messfehlers tritt.
- **Schwelle ε\*.** P1 allein: ≥ 1 (im geprüften Bereich kein Bruch). P1+P2 und P1+P3: 0,7. Rauschen (P5): Mit Bündeln und Zählen
  ungerader Wechsel ist die Dekodierung bis ε = 0,3 in allen 200 Umläufen richtig, bei ε = 1 nie. Bei Gauß-Rauschen ist die Fehlerrate
  grundsätzlich größer als null (Abstand der Mitte zwischen zwei Lagen: 0,61/ε Standardabweichungen).
- **Look-elsewhere.** kπ/3, π/6, ℤ₆, das Vorzeichen −1 nach 2π und √3/2 stimmen mit dem Bestand überein. Alle folgen schon aus „drei
  gleiche Köpfe plus Halbwinkel“ und waren vorab bekannt. **Kein Treffer wird gezählt.** π/12 ist kein Symmetriepunkt des Modells
  (Abstandsverhältnis 1 + √3).

## Teil (a): Lage der Generationen – trägt teilweise
- **Ka1 erfüllt.** Marcs Satz „jede Drehung weg von der Lage wählt drei statt zwei Spinoren“ ist die robusteste Aussage des Modells.
- **Ka2, Ka3.** Reine Drehung und Drehung mit Vorschub haben keine Rastlagen. Das rollende Dreieck hat welche, und ihre Linienzahl hängt
  nur an der Richtung der Linien zum Kopfgitter:
  - Linien **parallel** zu einer Dreiecksseite (Typ A): in jeder Rastlage **zwei** Linien. Mit dem Wörterbuch der Vorab-Notiz und H293
    ist das die Lage (G), also σ = −1, das verworfene Vorzeichen.
  - Linien **senkrecht** zu einer Dreiecksseite (Typ B): in jeder Rastlage **drei** gleich weit entfernte Linien. Das ist die Lage (N),
    σ = +1, also SÂ.
  - Beides zugleich geht nicht (Verhältnis der Abstände √3, exakt).
- **Lesart.** Das Modell begründet die Lage nicht. Es verschiebt die Setzung SÂ in eine Zweierwahl „Linien längs oder quer zu einer
  Seite des Kopfdreiecks“. Das ist eine weitere Umbenennung, kein Grund; der Strang „Grund für die Lage“ bleibt angehalten.
- **Spannung, neu.** Marcs interessanter Fall (Lese- und Schreibkopf auf einer Linie) gibt es nur im Typ A. Die Lage, die SÂ braucht,
  ist Typ B, und dort teilen sich nie zwei Köpfe eine Linie. Rückkopplung auf einer Linie und „keine Gerade“ schließen sich in diesem
  Modell aus.

## Teil (b): Paket V – trägt teilweise
- **Kb1: Die Drehung allein liefert V_∞ nicht (widerlegt als Quelle).** Bei festem Drehzentrum besuchen die Köpfe 46 Zellen, nach 1
  wie nach 1000 Umläufen. Das ist die Z3 mit geklebtem Band: universell nur im beschränkten Sinn, wie es das QAM-Paper für den eigenen
  Ausführer schon sagt. Mit Vorschub wächst die Zahl linear (137, 1271, 12611, 126011), beim Rollen ebenso (5, 32, 302, 3002).
- **Kb2 erfüllt (flache Fläche).** Beim Rollen kommt jeder Kopf auf jedem geschlossenen Weg auf seine Ecke zurück (Dreifärbung des
  Dreiecksgitters). Auf einem Kegel mit n Dreiecken um die Spitze gilt das nur für gerades n; das Spinor-Vorzeichen stimmt nur für
  n ≡ 6 (mod 12) mit der flachen Fläche überein. Krümmung macht also genau den „Nahtdefekt“, den 𝔈^glob ausschließt, und zwar
  gequantelt.
- **Kb3 erfüllt für beschränkte Störungen.** Mit Vorschub über gekrümmte Linien ist das Wort bis ε = 0,7 in allen 1000 Umläufen
  richtig (0,979 bei ε = 1). Im Raster mit ungleichen Abständen (P4) wird jede Lage richtig erkannt. Für Rauschen ohne Schranke gilt
  V_dec nicht streng.
- **Kb4: die zwei Fälle (Marc 10:57) – trägt.**

  | Fall | Regeln (von 256) mit Nachwirkung über d Zellen hinaus | bis zum Bandende |
  |---|---|---|
  | LL, beide Leseköpfe auf einer Linie | 0 (für d = 1, 2, 3, 5) | 0 |
  | LS, Lesekopf vor dem Schreibkopf | 0 | 0 |
  | SL, Schreibkopf vor dem Lesekopf | 172, 182, 142, 137 | 12 |

  Bei zwei Leseköpfen passiert wenig: Die Ausgabe ist eine gleitende Fensterfunktion. Auch „Lesen, dann überschreiben“ hat kein
  Gedächtnis. Nur „erst schreiben, dann weiterlesen“ hat Nachwirkung über die Kopfweite hinaus.
  - **Blind gefunden, nachträglich erklärt:** Die größte Periode im Fall SL ist **2d** (2, 4, 6, 10), nicht 2^d. Die Rückkopplung
    x_{n+d} = f(x_n, …) zerfällt in d verschachtelte Schleifen mit je einem Bit. Der Speicher ist d = s/ℓ Bits, eine Größe der Klasse 3.
  - Die 12 Regeln mit Nachwirkung bis zum Bandende sind genau die, die im Lesewert linear sind (16) und den alten Bandinhalt nicht
    wegwerfen (ohne 4). Nachträglich abgezählt.
- **Kb5 erfüllt.** Regel 110 läuft mit Bitpaaren nur aus Schritten „zwei Köpfe lesen auf Linie m, der dritte schreibt auf Linie
  m + 1“ (das ist die Ausnahmelage mit der Spitze nach oben), für W = 64 und 128 über 64 Schritte gleich der direkten Regel; die
  Einschränkung des großen Fensters stimmt im Abhängigkeitskegel. Der Fall, in dem „wenig passiert“, reicht also über die Linien hinweg
  für relative Universalität auf beliebig langen Fenstern: Jede Linie ist ein Zeitschritt, und der Speicher sind die Linien.
- **Gesamt.** Die Drehung liefert Schleife, Rollentausch der Köpfe und das Vorzeichen. Unbeschränktheit kommt erst vom Vorschub (längs
  der Linie und von Linie zu Linie); der ist eine eigene Annahme. Rollen ohne Schlupf bindet Drehung und Vorschub aneinander (je 2π/3
  eine Seitenlänge) und ist die einfachste Form, in der Marcs Schleife nicht mehr schließt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (Satz oder exakt nachgerechnet):** mindestens sechs Lagen für jede stetige Blattfunktion (Mittelwert null); Zopfklasse
  und Burau-Bild; Beschränktheit der reinen Drehung; Dreifärbung und Kegelbedingung; Unverträglichkeit der Rastertypen (√3);
  Fensterreichweite ≤ d in LL und LS.
- **Gesetzt:** Blattfunktion mit globaler Höhe; drei gleiche Köpfe auf einem Kreis; Rollen fest (zwei lesen, einer schreibt);
  Zellenlänge ℓ; ein Bit bzw. ein Bitpaar je Zelle; Vorschub; das Wörterbuch „Linien ↔ unabhängige Richtungen“; für Kb5 die
  Zuordnung „Linie = Zeitschritt“.
- **Nachträglich:** Periode 2d; die 12 Regeln; die Spannung zwischen Fall SL (Typ A) und Lage (N) (Typ B).
- **Nicht gezeigt:** S₅ für den Companion. Das Modell ist ein Kandidat für einen Referenzkern; der Transport der Companion-Strukturen in
  dieses Modell ist offen. OP4 und die Maschinenstufe bleiben, wie sie sind.

## Grenzen
Kleine Stichproben (200 Ziehungen, ein Feldtyp mit 6 Moden). Krümmung nur als Kegel. Spinor nur als Halbwinkel-Phase, kein
Spinorfeld auf den Linien. Ein Bit je Zelle, klassische Regeln; keine Überlagerung der Köpfe.

## Mögliche nächste Fragen (nicht gerechnet, je mit eigener Vorab-Notiz)
1. **Verzögerungsstrecke wachsender Länge:** Wird die Linie zur Spirale oder Schraube (jeder Umlauf länger), wächst d im Fall SL. Dann
   wäre SL eine Warteschlange, also ein Tag-System, und die Rückkopplung allein könnte unbeschränkt rechnen. Anschluss an die
   gekräuselte Wand (H280, H283).
2. **Festes Wörterbuch Linien ↔ Fano-Punkte** (Linien mod 7, Geraden {i, i+1, i+3}): macht aus Typ A/B eine prüfbare Aussage über die
   Lage, mit blindem Kriterium.
3. **Voller Twist bei allgemeinem t:** In der Burau-Darstellung ist die Drehung um 2π die Phase t³; nur bei t = −1 ist das der Spinor.
   Ob der Bestand ein t auszeichnet, ist offen.
