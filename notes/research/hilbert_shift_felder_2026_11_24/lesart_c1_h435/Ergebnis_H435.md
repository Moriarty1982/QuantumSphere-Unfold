# Ergebnis H435 · Warum liest die Lage Z01 den Re-Zustand beim halben Winkel?

Datum 04.12.2026. Vorab: `Vorab_H435.md` (Commit 801f3494, vor der Rechnung). Rechnung `k665_lesart_c1_h435.py` → `k665_out.txt`, Gegenprobe
`k665b_gegenprobe.wl` → `k665b_out.txt` (Commit f9934675).

## Urteil: trägt teilweise

Der Faktor ½ ist der Unterschied zwischen Feld- und Stromebene (H293), aber nur mit einer Zuordnung, die allein im Re-Sektor gilt:
- **Ebenen geklärt.** Z01 ist auf der Stromebene formuliert: Kantenstrom-Koeffizienten o_k = cos(δ_ν + 2πk/3) (H263, k480; k661), Strom ↔ Kommutator
  [u_a, u_b] (H264, gesetzt). Das Objekt aus dem Re-Fluss (k662) ist ein Feld mit Feldphase θ/2 = δ_ν; sein Strom hat die Phase 2δ_ν (nachgerechnet).
  Der Fluss gibt also Feld-Phase δ_ν, Z01 braucht Strom-Phase δ_ν.
- **Treffer.** κ = 1 exakt (Wert, da/dx = −½, Rest 1,7e-13) nur, wenn die Flussphase im Re-Sektor als Strom gelesen wird (L1b); gleichwertig
  ein zweiter Spin-Lift (L2b) oder das Baumverhältnis π/12 : π/6 als lineare Abbildung (L4b). Alle drei geben dieselbe Feldkonfiguration.
  L1a/L1c, L2a, L3 (Viertelphase W, alle Varianten), L4a, L4c treffen nicht (da/dx = −1).
- **Gleiche Regel in beiden Sektoren (T2) bricht den Im-Sektor.** Liest man auch im Im-Sektor die Flussphase als Strom (Feld π/24), hat die
  Prüfgleichung keine Lösung mehr (Rest 0,7071, 0 von 1344 statt 1344 von 1344), der Kettenbaum gibt K = 0,8995 statt ⅔. Ein zweiter Spin-Lift
  steht für keinen Sektor im Bestand (0 Treffer bei 8 Mustern). Die einzige Regel, die in beiden Sektoren gilt, ist der Bestand (Feldebene, κ = 2),
  und die trifft Z01 nicht.
- **T3.** Mit dem Treffer bleibt der exakte B2-Partner bei +G, S6, g ausgeschlossen (wie H434); j = 2 bleibt Nachbar im Toleranzband
  (Abweichung 0,00096, sin δ_CP +0,982).

Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen). C1 ist umbenannt in: **„Im Re-Sektor ist die Flussphase die Strom-Phase, im Im-Sektor die
Feld-Phase“**.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet: Z01 lebt auf der Stromebene; der Re-Fluss liefert ein Feld; der Faktor ½ ist genau Feld gegen Strom; keine Regel für beide Sektoren gibt ihn.
- Gesetzt bleibt: die Ebenen-Zuordnung je Sektor (Re: Strom, Im: Feld) und die Klasse j im Re-Sektor.
- Nachträglich: Nach H293 haben die Im-Felder bei π/12 Ströme bei π/6, also genau beim Re-Baum. Die Zuordnung liest sich damit so: Die
  Re-Größe ist ein Strom vom Typ der Im-Felder. Ob die neutralen Felder die Kantenströme des geladenen Sektors sind, ist ungeprüft.
- Annahmen der Rechnung: Kandidaten L1–L4 in Unterfälle aufgefächert (L1a–c, L2a–b, L3a–d, L4a–c, eigene Operationalisierung); W als
  Phasenaddition gelesen; j = 0, g, S8 aus k664. Nicht blind gegenüber den Daten.

## Werkzeuge und Grenzen
Python und Wolfram stimmen in Lagen (12 Stellen) und da/dx überein; Wolfram rechnet auch Strom-Phase und Im-Kettenbaum nach. Nur in Python:
Prüfgleichung (1344 Fälle; für W-Varianten jeder 8. Fall), H430-Spektrumsuche, s_b, Winkel, T3. Die Wolfram-Datei lief mit leichten Anpassungen
im Evaluator (vermerkt in `k665b_out.txt`).

## Bilanz der Setzungen H432–H435 (Regel: zwei „trägt teilweise“ in Folge, H434 und H435)
| Test | Urteil | gesetzt | hergeleitet | wohin die offene Wahl wandert |
|---|---|---|---|---|
| H432 | widerlegt | – | Re-Fluss: Reihenfolge g, Feldphase δ_ν | B2 → Klasse j und Faktor ½ |
| H433 | widerlegt | – | relative Basis verschiebt Lage nicht | B2 → relative Orientierung Re gegen Im |
| H434 | trägt teilweise | C1 | +G und S6 schließen exakten Partner aus | B2 → C1 + Klasse j |
| H435 | trägt teilweise | Ebene je Sektor | Z01 auf Stromebene, Fluss auf Feldebene | C1 → „Re liest Strom, Im liest Feld“ |

Prüfung des Ziels: Z01 stammt aus dem Wörterbuch H263/H264, dessen Zuordnung Strom ↔ Kommutator selbst gesetzt ist. Die Frage nach C1 entsteht
also in der gewählten Zerlegung „Ströme als Kommutatoren der Felder“. Offene Weggabel (dem Autor vorgelegt): (a) prüfen, ob die neutralen
Felder die Kantenströme des geladenen Sektors sind (dann wäre die Ebenen-Zuordnung strukturell und die Klasse j könnte über Kopie ↔ Kante
gegenüber aus H430 folgen); (b) Klasse j direkt; (c) Companion-Runde v5-r19; (d) B2 als Messbit (Vorzeichen von sin δ_CP) festschreiben.
