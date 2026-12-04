# Ergebnis H433 · Liest der Re-Sektor den Im-Baum?

Datum 04.12.2026. Vorab: `Vorab_H433.md` (Commit cb468b05, vor der Rechnung, mit PR #695 gemergt). Rechnung `k663_re_liest_im_h433.py` →
`k663_out.txt`, Gegenprobe `k663b_gegenprobe.wl` → `k663b_out.txt` (Commit c67c3077).

## Urteil: widerlegt

Nach dem Vorab-Kriterium: Die Konstruktionen aus dem Bestand (C2 Relativphase, C3 Basiswechsel U_e† U_ν) treffen Z01 nicht. Nur die Lesart C1
(Re-Zustand unmittelbar beim Im-Winkel θ = π/6 − x) trifft Z01 exakt, lässt aber die Klasse j offen; bei freiem j passen beide s_b, und die
gespiegelte Eingabe liefert den B2-Partner. B2 bleibt. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde (x = φ = 0,03958 rad, Z01 = −31,1338°)

**T1 Lage gegen Z01.**
| Konstruktion | Status | a | da/dx | trifft Z01 |
|---|---|---|---|---|
| C1 Re bei θ = π/6 − x | neue Lesart | −31,1338° | −0,5 | ja (Rest 1e-13) |
| C2 dc_Re − dc_Im | Bestand | −32,2676° | −1 | nein (−x/2 daneben) |
| C3 Basiswechsel U_e† V_Re | Bestand | −2,27° (C3a) bzw. −30° konstant (C3b) | 0 bzw. – | nein |
| C4 Mittel | neue Lesart | Z01 + 15° | −0,5 | nein |
| C5 Kettenprodukt | neue Lesart | +87,73° (C5d +27,73°) | – | nein |

C3: U_e aus der Kette in der Klasse von H430 (d = 225°, Elektron auf der g-festen Richtung) hebt sich in der Lage heraus; die relative Basis
ändert nur eine globale Phase e^{−iδ_ν}. Die Mischung „sieht“ den geladenen Sektor in dieser Lage also nicht.

**T2 Klasse und Reihenfolge.** C1 trifft nur bei (g, j = 0); beides ist als natürliche Beschriftung eingesetzt, nicht hergeleitet. Der
Zustand und der Phasenabzug vertauschen mit dem Z3-Zyklus; j ist eine additive Konstante, die nichts festlegt.

**T3 s_b.** C1, j = 0: nur s_b = +1, sin δ_CP = −0,980. C1, j = 2: nur s_b = −1 (Abweichung 0,00096), sin δ_CP = +0,982.

**T4 B2-Partner.** Nicht ausgeschlossen, nur mitgedreht: In C1 gibt die gespiegelte Re-Eingabe (g, s_Re = −1, j = 1) oder (g⁻¹, +, j = 2) die Lage
180° − Z01 + 240° = −148,87° mit s_b = −1 und sin δ_CP = +0,980, mit den Registerwinkeln. Der Vollspiegel beider Sektoren gibt die Basis zurück.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet: Die relative Basis U_e† U_ν verschiebt die Lage nicht (C3); die Relativphase hat die doppelte x-Steigung (C2). Der Faktor ½ und
  der Im-Winkel in Z01 haben damit keinen Grund in der Relativbildung.
- Gesetzt bleibt: Lesart C1 für Z01 und die Klasse j im Re-Sektor; B2 = gemeinsame Wahl (Reihenfolge, Phasenvorzeichen, Klasse) im Re-Sektor.
- Nachträglich: Nur die Spiegelung eines Sektors allein erzeugt den Partner; der gemeinsame Spiegel beider Sektoren ist die Symmetrie
  (c, δ) ↦ (−c, −δ) aus H426. B2 ist damit genau die relative Orientierung des Re-Sektors gegen den Im-Sektor.
- Nicht blind gegenüber den Daten.

## Werkzeuge und Grenzen
Python und Wolfram stimmen in Lagen (30 Stellen), Ableitungen, Klassen und V_rel überein. Massenfit, Winkel und s_b nur in Python.
C3 und C5 sind nicht eindeutig gebaut (Varianten im Skript: C3a/C3b, C5a–d); keine Variante trifft. dc_Im = π/12 x-unabhängig angesetzt.
Toleranz Winkel 0,01 wie k661/k662; Treffer für Z01 auf 2e-6° im Wert und 2e-5 in der Ableitung.

## Bilanz H426–H433
B2 ist über acht Tests eingegrenzt: kein eigenes Vorzeichen von c (H426), nicht der Kettenbaum (H427), nicht die Massen (H428, B2 = R∘K), die
Z3-Klasse des geladenen Sektors ist hergeleitet (H430), N̂ hat Drehsinn s_b (H431), weder Re-Fluss (H432) noch relative Basis (H433) legen
ihn fest. Stand: **B2 ist die relative Orientierung des Re-Sektors gegen den Im-Sektor** (Spiegel eines Sektors allein). Das Ziel selbst ist
eine Orientierung, also eine Wahl zwischen zwei gleichwertigen Spiegelbildern; eine Herleitung bräuchte einen Term, der beide Sektoren
chiral koppelt (vgl. gemeinsame Hypothese 29.11.: G bricht Sektortausch und Seitentausch). Messbar ist B2 über das Vorzeichen von sin δ_CP.
