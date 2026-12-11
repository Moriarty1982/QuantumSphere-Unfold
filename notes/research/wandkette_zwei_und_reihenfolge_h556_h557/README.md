# Die zwei „2“ und das Drehsinn-Bit: H556 und H557 (11.12.2026)

Folgetests zu H554 und H546, Auftrag des Autors. Vorab-Notizen vor der Rechnung committet (ccb576a9).

| Test | Frage | Urteil | Dateien |
|---|---|---|---|
| H556 (k825) | Ist die „2“ längs der Tiefe (Wandkette) dieselbe wie die „2“ quer (Feldgleichung)? | **trägt teilweise:** D_θ enthält die Wandalgebra sechsfach auf zwölf Richtungen, beide „2“ sind der Kehrwert des Gewichts ½; die Richtungen sind verschieden, die Kette (κ² = 5 oder 8) liegt nicht auf κ = 2 | `Vorab_H556…`, `Ergebnis_H556…`, `k825_*` |
| H557 (k826) | Legt die Kette fest, ob s ↦ −s eine Umkehr der Reihenfolge ist? | **widerlegt:** Ad(j) (Automorphismus) und Transposition (Umkehr der Reihenfolge) kehren den Drehsinn gleich gut um; im Pfadmodell k788 nur komplexe Konjugation und Inverse | `Vorab_H557…`, `Ergebnis_H557…`, `k826_*` |

Gegenprobe beider Tests: `k825b_k826b_gegenprobe.wl`, `k825b_k826b_out.txt`.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP1 und OP4 offen. Nächste freie Nummern: H558, k827, Punkt 132.
