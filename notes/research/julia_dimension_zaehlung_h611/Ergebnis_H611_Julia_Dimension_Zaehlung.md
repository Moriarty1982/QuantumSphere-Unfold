# Ergebnis H611 (k884): Die Dimension der Julia-Menge bei γ = 0 als Zählung (OP1)

15.12.2026. Vorab-Notiz: [Vorab_H611_Julia_Dimension_Zaehlung.md](Vorab_H611_Julia_Dimension_Zaehlung.md), Commit 5b0071af (vor der Rechnung).
Modell: Claude Opus 5.5 (Cloud-Thread, Denktiefe nicht dokumentiert).

**Urteil: Widerlegt (b1 nicht erfüllt, unabhängig von der Rechenmethode; Kriterium a nach Wortlaut nur teilweise erfüllt, siehe unten).**

## Rechnung
- **Hyperbolie (exakt, zwei Werkzeuge):** F(w) = 1/conj(w² − 1) = conj(h(w)), h(w) = 1/(w² − 1); F∘F = h∘h, J(F) = J(h).
  Kritische Punkte von h sind 0 und ∞, beide liegen im superanziehenden Zyklus 0 → −1 → ∞ → 0. F ist hyperbolisch, die Julia-Menge ist
  kompakt in ℂ (Ausdehnung Re ±1,80, Im ±1,12), die Hausdorff-Dimension ist über den Druck bestimmt (Bowen).
- **Druck (Urbildbaum bis n = 22, 4,2 Mio. Zweige):** Der in der Vorab-Notiz genannte Ein-Schritt-Schätzer log Z_{n+1}/Z_n schwingt mit
  Periode 3 (Folge des superanziehenden 3-Zyklus). Deshalb wurde zusätzlich der Drei-Schritt-Schätzer (log Z_{n+3} − log Z_n)/3 benutzt; das
  ist eine offen vermerkte Abweichung von der Vorab-Notiz. Ergebnis: **δ = 1,2962**, Spannweite der letzten vier Werte beider Startpunkte 0,005.
  Wolfram reproduziert den Schätzer bei n = 13 → 16 für beide Startpunkte auf alle Stellen (1,2882506; 1,2974249).
- **Kastenzählung (Fatou-Phasen auf einem Gitter, Randpixel = Phasenwechsel):** Bei 4096 × 2560 Pixeln ergibt sich 1,2713, bei 8192 × 5120
  Pixeln 1,2629 (Fit über Kästen von 2 bis 64 Pixeln). Die lokalen Steigungen wachsen mit der Kastengröße (1,14 → 1,30), denn bei wenigen Pixeln
  zählt die Pixelkante den Rand zu knapp. Abstand zum Druckwert: 0,025 bzw. 0,033.

## Kriterien
- **a nach Wortlaut nur teilweise erfüllt:** Hyperbolie und Wolfram-Gegenprobe sind erfüllt. Druck und Kastenzählung liegen 0,025 bzw. 0,033
  auseinander, nicht wie verlangt ≤ 0,02. Das feinere Gitter hat den Abstand nicht verkleinert. Als Mangel der Vorab-Notiz bleibt: Fitbereich
  und Kastenverfahren waren nicht festgelegt. Für b1 spielt das keine Rolle (nächster Punkt).
- **b1 nicht erfüllt:** Keine Lesart trifft das Fenster A. J1 gibt D = 1,2962 (β = 0,3592), J2 D = 2,2962 (β = 0,6271), J3 D = 2,5925
  (β = 0,6658), J4 D = 1,5429 (β = 0,4621). Treffer gäbe es nur für δ in J1 [1,8632; 1,8664], J2 [0,8632; 0,8664], J3 [0,9316; 0,9332] oder
  J4 [1,0716; 1,0734]. Beide Schätzungen liegen in [1,0734; 1,8632], also ohne Treffer, egal welche Methode gilt. Zufallskontrolle: 2000 δ aus
  [1, 2], Saat 611, Anteil mit Treffer 0,0035.
- **b2 nicht erfüllt:** Kein Abstand ist kleiner als 10⁻⁴, weder zu γ_L = 1,8646998 noch zu D(½ ln 3) = 1,8642513.
- **c nicht erfüllt:** Der Bestand führt Julia-Bilder nur als Randauslese bzw. Diagnose. Belegstellen: k249, Julia_Frames,
  `prop:holographic-julia-boundary-principle` („do not create a new independent closure axiom“). Keine Stelle nutzt die Dimension einer
  Julia-Menge als Zählung.

## Einordnung
- Die Julia-Menge des Bestands bei γ = 0 ist ein echtes Fraktal mit nicht ganzer Dimension δ ≈ 1,296. Als Zählung gelesen liegt sie weit unter der
  Dimension der Zählregel von M (γ_L = D_M = 1,8647). Die Erwartung der Vorab-Notiz (δ ≈ 1,2–1,4, kein Treffer) trifft zu.
- Hergeleitet ist die Hyperbolie, mit F∘F = h∘h. Gerechnet ist δ, numerisch auf etwa 0,005 genau.
- Gesetzt ist der Übergang „Julia-Dimension = Zähldimension“ (Lesarten J1–J4). γ = 0 ist der parameterfreie Punkt.
- Nichts ist rückwärts bestimmt.
- Für γ ≠ 0 hängt δ stetig von γ ab. Dort ließe sich jeder Zielwert durch Wahl von γ erreichen; das wäre ein Fit und wurde nicht gerechnet.

## Berichtigung zu H609 und H610 (Kriterium c)
H609 c („keine Koch- oder Moran-Struktur … im Bestand“) und H610 c („keine Bestandsstelle liest … als fraktal gekräuselt“, „`thm:fractal`
schließt eine fraktale Dimension aus“) waren zu weit gefasst. Der Bestand enthält selbstähnliche Strukturen:
- die Julia-Mengen von F_c (k249, Julia_Frames, v470/14–15);
- die selbstähnliche Kaskade `thm:fractal` (K̂(L_n) = L_{n−1}).

Beide stehen dort als Randauslese bzw. Diagnose, nicht als Zählregel. Kriterium c bleibt in H609 und H610 deshalb in der Sache nicht erfüllt. Die
Urteile (nur umbenannt) hängen an b1 und b2 und bleiben. Den Hinweis gab der Autor am 15.12.2026.

## Seed-Liste
Gleich: 6 Zahlen, 1 Bit, 8 Setzungen. Das Zählpostulat (Gewicht 2, Casimir-Fläche) bleibt gesetzt, β_sym bleibt Zählpostulat, ½ ln 3 bleibt
Alternativlesart. Register v5.14.0 unverändert, OP1–OP5 offen.

## Dateien
- `k884_test_h611.py`, Ausgaben `k884_out.txt` (Gitter 4096) und `k884_out_fein.txt` (Gitter 8192, Aufruf mit `--fein`).
- `k884b_gegenprobe.wl` mit Ausgabe `k884b_out.txt`.

Python: 2 FAIL nach Kriterien (b1, b2) und ein FAIL beim Methodenabgleich in a. Die Hyperbolie-Prüfung gibt PASS.
