# Ergebnis H310 (k534): Die Übergabe an den anderen Lesekopf gibt es immer, gehalten werden die Daten nur bei abgestimmtem Umkreis; die Spirale rechnet unbeschränkt nur mit Längenzellen und einer gesetzten Naht

**30.11.2026.** Vorab-Notiz `Vorab_H310_Spirale_Uebergabe.md` (Commit 9274d8e, vor der Rechnung; Nachtrag vor k534c im Commit danach).
Skripte `k534_test_h310.py` → `k534_out.txt`, Zusatz `k534c_resonanz.py` → `k534c_out.txt`; Wolfram `k534b_gegenprobe.wl` →
`k534b_out.txt`. Für Paket V (Maschinenstufe). Register unverändert. Teilweise nicht blind; der Zusatz k534c ist eine Erkundung nach
dem Lauf.

**Urteile nach Vorab:** Kc1 erfüllt. Kc2 (Marcs Vermutung zur Übergabe): **trägt teilweise.** Kc3 (gekoppeltes Register): im vorab
festgelegten Raster **nicht erfüllt**, dort wird gar nichts gehalten. Kc4 erfüllt. Ks1 erfüllt. Ks3 (V_∞ aus der Spirale): **trägt
teilweise.**

**Offengelegt:** Lauf 1 (`k534_out_lauf1.txt`) drehte in Teil C2 ein Bit in der Fenstermitte um, wo kein Kopf vorbeikommt; die Spalte
„Nachwirkung“ war dadurch leer. Lauf 2 dreht eine eben von S geschriebene Zelle um und zählt zusätzlich die Endzustände aus acht
Starts. Die Teile C1 und S sind in beiden Läufen gleich. In der Wolfram-Gegenprobe lag die Referenz zuerst eine Zelle daneben
(Saat endete mit 0); berichtigt, siehe `k534b_out.txt`.

## Teil C: Übergabe durch die Drehung
Kennzahl λ = Vorschub je Umlauf / Umfang des Umkreises. Großer Umkreis heißt kleines λ.

**Die Gleichung (exakt, Wolfram).** Ein Lesekopf trifft später den Punkt, an dem S geschrieben hat, genau wenn
2 cos a = λ·(π − 2a + Δφ + 2πn). Gezählte Kanäle je Umlauf, Gleichung und Bahnschnitte stimmen überall überein:

| λ | zu L₁ | zu L₂ | S auf eigener Spur | älteste Daten (Umläufe zurück) |
|---|---|---|---|---|
| 4 | 1 | 1 | 0 | 0,08 |
| 1 | 1 | 1 | 0 | 0,29 |
| 0,5 | 1 | 1 | 1 | 0,6 |
| 0,3 | 1 | 3 | 1 | 0,97 |
| 0,2 | 3 | 3 | 3 | 1,56 |
| 0,1 | 7 | 7 | 5 | 3,18 |
| 0,05 | 13 | 13 | 11 | 6,23 |

- **Kc2, trägt teilweise.** Dein Effekt ist da: Je größer der Umkreis, desto mehr Kanäle, und unterhalb der Schwellen kommen Daten
  aus früheren Umläufen an (bei λ = 0,05 bis zu sechs Umläufe alt). Aber die Übergabe an **beide** Leseköpfe gibt es schon beim
  kleinsten Umkreis, je ein Kanal. Für λ → ∞ sind das genau die zwei Ausnahmelagen vom Typ „Schreibkopf vor Lesekopf“ aus H309
  (a → ±π/6). Der Umkreis entscheidet also nicht, ob der andere Lesekopf die Daten bekommt, sondern wie viele und wie alte.
- **Schwellen (Klasse 3):** zu L₂ bei λ = 0,415; 0,176; 0,113; …, zu L₁ bei 0,284; 0,149; 0,101; …, eigene Spur bei 1 (exakt); 0,217;
  0,128; … Die zwei Leseköpfe sind nicht gleichwertig: Der Drehsinn zusammen mit der Laufrichtung zeichnet einen aus (nachträglich
  bemerkt).
- **Kc1 erfüllt (Klasse 1 zwischen den Schwellen):** Mit ungleichen Köpfen bleibt die Zahl in 50 von 50 Ziehungen gleich, sobald λ
  mehr als 10 % von einer Schwelle entfernt ist; nahe einer Schwelle kippt sie (29/50, 39/50, 45/50).

**Werden die Daten gehalten? (Raster-Maschine, 256 Regeln)**
- **Im vorab festgelegten Raster (R/ℓ = 1, 2, 4, 8, 16; Vorschub 6 Zellen): nein.** Keine Regel hat eine Periode über einem Umlauf,
  kein umgedrehtes Bit wirkt länger als zwei Umläufe nach, der Endzustand hängt nie vom Start ab. Die Daten werden übergeben, einmal
  weiterverarbeitet und sind dann weg. **Kc3 nicht erfüllt.** Kc4 erfüllt (alles beschränkt).
- **Warum (auf dem Papier, nach dem Lauf):** Ein Kanal legt fest, bei welchem Winkel S schreiben muss. Was S beim Lesen dieser Zelle
  schreibt, steht bei einem anderen Winkel. Die Kette schließt sich nur, wenn Umkreis, Vorschub und Zellengröße aufeinander
  abgestimmt sind. In H309 (Fall SL ohne Drehung) schließt sie sich immer, weil die Lage steht.
- **Zusatz k534c (Erkundung, nicht blind):** Abtastung R/ℓ = 1 … 16 in Schritten von 0,25.

  | Vorschub (Zellen je Umlauf) | Schritte je Umlauf | Umkreise mit Speicher (von 61) | größte Periode (Umläufe) | meiste Regeln mit dauerhafter Nachwirkung |
  |---|---|---|---|---|
  | 3 | 48 | 55 | 120 (Obergrenze des Laufs) | 160 |
  | 6 | 48 | 2 | 2 | 64 |
  | 12 | 48 | 15 | 6 | 152 |
  | 6 | 96 | 9 | 12 | 128 |
  | 6 | 192 | 17 | 40 | 128 |

  Es gibt also Umkreise, bei denen die Übergabe Daten hält, zum Teil mit langen Perioden (ein gekoppeltes Register, nicht mehr
  getrennte Ein-Bit-Schleifen). Welche das sind, hängt an Umkreis, Vorschub, Zellengröße und sogar am Zeitschritt der Rechnung.
  **Das Halten ist eine Größe der Klasse 3**, die Übergabe selbst ist Klasse 1. Die Abhängigkeit vom Zeitschritt heißt: Das Raster
  dieser Rechnung ist für eine Aussage „bei welchem Umkreis“ zu grob; fest steht nur „in Fenstern, nicht überall“.

## Teil S: Spirale
Regel 110 auf den Windungen, Start mit 40 Zufallszellen im Ring von 200, 3000 Schritte, Vergleich mit dem unbegrenzten Band.

| Variante | erste Abweichung | Befund |
|---|---|---|
| W, Winkelzellen (jede Windung gleich viele Zellen) | Schritt 164 | wird periodisch (ab Schritt 889, Periode 1200): die Z3-Schleife |
| Ln, Längenzellen, c = 1, 2, 3 neue Zellen je Umlauf an einer Naht | keine | Ring wächst auf 3200 bis 9200 Zellen, Rechnung wie auf unbegrenztem Band |
| Lv, Längenzellen, neue Zellen verteilt (starre Köpfe), c = 1, 2, 3 | Schritt 127, 27, 1 | die Rechnung wird gestört |

- **Ks1 erfüllt**, in Python und in Wolfram (Ring 60, Abweichung bei c = 0 nach 41 Schritten, bei c ≥ 1 keine).
- **Ks2:** Starre Köpfe auf der Spirale stören die Rechnung früh. Die Naht ist eine eigene Setzung.
- **Ks3, trägt teilweise.** Mit der Spirale liefert die Drehung allein die Unbeschränktheit, ohne eigenen Vorschub. Das braucht aber
  zwei Dinge, die gesetzt sind: eine **Länge je Zelle** (mit Winkelzellen bleibt es die Z3-Schleife) und **eine Naht**, an der die
  neuen Zellen leer entstehen und die vor der Rechnung herläuft (Ganghöhe in Zellen ≥ Ausbreitung der Rechnung je Schritt).
- **Lesart.** Marcs Fall „erst schreiben, dann weiterlesen“ wird auf der Spirale zur Rückkopplung mit wachsender Verzögerung. Das ist
  die Stelle, an der aus der beschränkten Schleife ein unbeschränktes Band wird. Die Naht entspricht dem Nahtdefekt des Kegels aus
  H309: Dort war sie ein Fehler, hier ist sie der Ort, an dem neuer Speicher entsteht.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt oder nachgerechnet):** Kreuzungsgleichung und Schwellen; je ein Kanal zu jedem Lesekopf für jedes λ;
  Selbstkreuzung genau für λ < 1; Verzögerungen ≤ 2R/v; Winkelzellen geben einen endlichen Automaten.
- **Gesetzt:** gerade Linien und gleichmäßiger Vorschub in Teil C; Zellengröße und Zeitschritt des Rasters; auf der Spirale die Länge
  je Zelle, die Naht und ihr Ort, leere neue Zellen; „Windung = Zeitschritt“.
- **Nachträglich:** die Erklärung, warum im Raster nichts gehalten wird; die Fenster aus k534c; die Ungleichheit der zwei Leseköpfe.
- **Nicht gezeigt:** S₅ für den Companion; dass der Bestand eine Länge je Zelle oder eine Naht vorgibt (H283: die Ganghöhe der
  gekräuselten Wand ist keine eigene Länge).

## Bilanz der Setzungen H309/H310 (zwei Runden „trägt teilweise“ zu Paket V)
| Runde | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H309 | Vorschub oder Rollen | Drehung allein ist beschränkt; Rollen ist auf flacher Fläche wegunabhängig | von „Schleife“ zu „Vorschub“ |
| H310 | Länge je Zelle, Naht | Spirale macht aus der Drehung den Vorschub; Übergabe durch Drehung hält Daten nur in Fenstern | von „Vorschub“ zu „Länge und Naht“ |

Das Ziel selbst (S₅ für den Companion) ist keine gemessene Eingabe, aber auch nicht Gegenstand dieser Rechnungen: Geprüft ist ein
Modell, nicht der Transport des Companion in das Modell. Die Frage „woher kommt die Unbeschränktheit“ entsteht in jeder Zerlegung;
sie endet hier bei einer Länge je Zelle. **Weggabel für Marc:** (1) Strang hier anhalten und als Erkundung stehen lassen
(Empfehlung, solange der Bestand keine Zellenlänge hergibt); (2) im Bestand gezielt nach einer Länge je Zelle suchen (Kandidat:
Flächenquant, Zählregel j + ½) und damit die Ganghöhe in Zellen festlegen; (3) die Fenster der Übergabe mit einer Rechnung ohne
Zeitschritt (Ereignisse statt Raster) sauber bestimmen.

## Grenzen
Ein Bit je Zelle, klassische Regeln. Teil C2 und k534c hängen am Zeitschritt. Die Spirale ist als wachsender Ring gerechnet, nicht
als Geometrie mit drei Köpfen; ein Start, eine Regel (110).
