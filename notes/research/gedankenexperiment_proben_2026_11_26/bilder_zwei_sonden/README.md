# Bilder zum Zwei-Sonden-Bild der Gravitation (02.12.2026)

Zeichnungen aus dem Gedankenexperiment des Autors vom 02.12.2026 (H344, H346, H348, H349), auf seinen Wunsch für spätere Verwendung abgelegt.
Alle Bilder sind **schematisch** (Erkundung, keine eigenen Tests); die Befunde stehen in den Ergebnis-Notizen der Tests. Jedes Bild wird von
seinem Skript im selben Ordner erzeugt (`python <skript>.py`, schreibt das PNG neben das Skript bzw. ins aktuelle Verzeichnis).

| Bild | Inhalt | Bezug |
|---|---|---|
| `zwei_sonden_bild.png` | erste Fassung: Ebene, Lichtlinie, zwei Sonden | H344 |
| `zwei_sonden_bild_v2.png` | HC zieht die Lichtachse auf, drei Bereiche | H344 |
| `zwei_sonden_bild_v3.png` | fünf Schritte: Punkt, Linie, Tausch J Mitte → Enden, zwei Pole einer Sphäre, Ellipse | H344, r70 |
| `kubisch_45_bild.png` | x³-Bahn bis 45°, Kubikwurzeln, Baum | H346 |
| `korridor_bild.png` | Verengen des Korridors (Aberration gegen HC-Stauchung) | Erkundung |
| `ec_linie_bild.png` | Linie als Quelle in Einstein–Cartan: Keil, Schraube, zwei Ankunftszeiten | H348 |
| `sphaere_3d_bild.png` | Sphäre in 3D: Pole = Enden, Äquator = Licht, R/M/P/T auf dem Meridian, Ellipse, drei Richtungen | r70/H285, H346 |
| `spinorband_bild.png` | x³-Lichtlinie an den Enden verklebt: Naht, drei Klebungen, Spinorband mit J | H349 |
| `frames_sphaeren_bild.png`, `frames_sphaere_{R,M,T,P}.png` | die gebogene Lichtlinie auf der Sphäre aus Sicht von R, M, T, P | H285, H319, H349 |
| `naht_epsilon_bild.png`, `naht_epsilon_out.txt` | Schub zum Gegenpunkt von P: Enden stoßen bis auf ε zusammen (ε = 0,05 bei η = 2,19; Abstand ≈ e^(−2η)), Linie fällt auf den Lichtkreis | H285, H349 |
| `sphaere_gebogen_bild.png`, `sphaere_gebogen_out.txt` | Geometrie geändert statt Schub (Erkundung): Sphäre entlang der Enden A, B (gegenüberliegend) um K = 4 gestreckt und zum Ring gebogen; Spalt A–B im Raum frei wählbar (ε = 0,05 bei 357,8°), Länge der Linie auf der Fläche bleibt endlich (≈ 13); die Linie läuft unter 129° in die Spitzen, nicht gerade gegeneinander | H349, I8 |
| `naht_klebungen_bild.png`, `naht_klebungen_out.txt` | Naht des Rings, Blick durch den Hals: Linie läuft bei A unter −arctan(3/√2) = −64,76° ein, B verlangt +64,76°; direkt Knick 129,5°, J (180°) Knick 50,5°, Drehung um 129,5° glatt (Torus), Spiegelung glatt für jede Streckung und Biegung (Klein'sche Flasche) | H349, I8 |
| `ring_klebungen_3d_bild.png` | dieselben vier Klebungen als 3D-Ring mit Hals (oben ganzer Ring, unten Nahaufnahme): Verdrehung des Schlauchs 0°, 180° (J), 129,5° bzw. Spiegelstelle im Hals; blau = Knick | H349, I8 |

Hinweise:
- `frames_sphaeren_bild`: Annahme des Autors, dass das x³-Bild die Sicht des Materie-Frames M ist. Frame-Wechsel als Schub
  f_b(w) = (w − b)/(1 − b w) auf der stereographischen Koordinate (H285); der Äquator (Licht) bleibt in jedem Frame fest (H319). T-Sicht = M-Sicht
  nach J: w ↦ −1/w (Drehung um 180°, H349). P ist kein erreichbarer Frame; gezeichnet ist der Grenzfall eines starken Schubs (b = 0,9).
- `sphaere_3d_bild`: J ist seit H349 als t ↦ −1/t (Drehung) beschriftet; die erste Fassung vom 02.12. schrieb fälschlich t ↦ 1/t.
- `ec_linie_bild`: Formeln dort sind in H348 nachgerechnet.

## Für die Paper vorgesehen (Marc, 02.12.2026)
`ring_klebungen_3d_de.pdf` (deutscher Preprint) und `ring_klebungen_3d_en.pdf` (One Object, Three Frames), erzeugt mit
`python ring_klebungen_3d_bild.py --paper`. Vor der Aufnahme in ein Paper muss der Inhalt als Companion-Runde stehen (Hauptpaper bleibt Quelle);
bisher ist es eine Erkundung.

Bildunterschrift (de): *Die x³-Lichtlinie auf der zum Ring gebogenen Sphäre, Enden A und B durch einen Hals verbunden. Die Linie läuft an den Spitzen
unter ∓arctan(3/√2) = ∓64,76° um die Achse ein. (a) direkte Klebung: Knick 129,5°; (b) Drehung um 180° (J): Knick 50,5°; (c) Verdrehung um 129,5°: glatt,
Torus; (d) Spiegelung: glatt für jede Streckung und Biegung, Klein'sche Flasche. Unten jeweils der Hals; blau der Knick.*

Caption (en): *The x³ light line on the sphere bent into a ring, with ends A and B joined by a neck. At the tips the line enters at ∓arctan(3/√2) = ∓64.76°
about the axis. (a) direct gluing: kink 129.5°; (b) rotation by 180° (J): kink 50.5°; (c) twist by 129.5°: smooth, torus; (d) reflection: smooth for every
stretch and bend, Klein bottle. Bottom row: the neck; blue marks the kink.*
