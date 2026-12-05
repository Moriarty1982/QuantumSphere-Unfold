# Ergebnis H447 · Legt der Bestand die Reihenfolge der Re-Ströme und damit die Klasse j fest?

Datum 04.12.2026. Vorab: `Vorab_H447.md` (Commit 78e514dd, vor der Rechnung). Rechnung `k677_reihenfolge_re_h447.py` → `k677_out.txt`,
Gegenprobe `k677b_gegenprobe.wl` → `k677b_out.txt` (Commit 5d89c758). Python und Wolfram stimmen überein (T1 symbolisch in δ, alle 96 T3-Reste,
Lagen). Die Wolfram-Ausgabe lief mit Genauigkeit 20 statt 30 und gröberem Raster in drei Aufrufen; zwei Zwischenspeicher im Lauf stehen nicht in
der .wl-Datei; beides ist im Kopf von `k677b_out.txt` vermerkt. Einzige Warnung `Symbol::undefined2` (lokale Namen).

## Urteil: trägt teilweise

Nach dem Vorab-Kriterium: T3 und T4 tragen, T1 trägt in anderer Form als vermutet, T2 braucht H264 als Setzung im Re-Sektor, und die Ebene S braucht
die Forderung „Prüfgleichung in beiden Sektoren“, die kein Seed-Eintrag ist. **Die Klasse j fällt als eigene offene Wahl weg; B2 ist auf die
Orientierung der Re-Ströme (Kommutator in g-Folge, H264 im Re-Sektor) zurückgeführt.** Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde

**T1 Identität.** Reihenfolge-Umkehr ist nicht bloß G → −G (Rest 1,0 bzw. 0,52) und keine Ortspermutation (Rest 1,155). Exakt gilt für alle 48
Konfigurationen und alle 1344 (N)-Fälle (Wolfram symbolisch in δ):
K·Feld(s_Re, g, j) = Feld(−s_Re, g⁻¹, −j mod 3), mit K = Konjugation (antilinearer Algebra-Automorphismus, K·u(α, n) = u(−α, n)).
Die Umkehr der Reihenfolge ist also Konjugation zusammen mit Zeitumkehr des Flusses und Spiegelung der Klasse (0 ↔ 0, 1 ↔ 2). Bei fester Hand
(S6) und ℂ-linearem Wörterbuch (S8) ist sie damit eine echte zweite Möglichkeit, keine Umbenennung.

**T2 Reihenfolge.** Unter +G trifft Z01 auf Ebene S nur mit g, auf Ebene F nur mit g⁻¹ (1344 von 1344). H264 (g-Folge) verträgt sich nur mit Ebene S.
Die Reihenfolge folgt nicht aus S6 allein, sondern aus S6 zusammen mit der Paarung Ebene ↔ Reihenfolge.

**T3 Klasse j = Zuordnung Kopie ↔ Kante.** Für alle Ebenen, κ und s_Re ist (Kante k, j) = (gegenüber, j + s) und (Kante k + 1, j) = (gegenüber, j + s')
mit s = 2, s' = 1 bei g (vertauscht bei g⁻¹), Rest 0 (Python und Wolfram, 96 von 96). Klasse und Zuordnung sind **dieselbe Angabe**. Mit H263
(Kopie k ↔ Kante gegenüber, Seed Z5) folgt **j = 0**.

**T4 Gesamtergebnis.** Unter S6, Ebene S, H263, H264 bleibt genau eine Konfiguration: (S, κ = 1, +G, g, j = 0), Lage a = −31,1338° = Z01,
da/dx = −½, **s_b = +1** (Basis, sin δ_CP = −0,980). Kein exakter Partner. Die Toleranz-Nachbarn mit s_b = −1 ((S, 1, g, j = 2), Abw. 0,00096,
sin δ_CP +0,982; (S, 2, g, j = 2), Abw. 0,0085) liegen auf Lage Z01 − 120°, sind keine Z01-Treffer und fallen mit T3 weg. Ohne die g-Folge gibt es
einen exakten Partner (S, 1, +G, g⁻¹, j = 2) bei a − Z01 = −117,7°, ebenfalls kein Z01-Treffer.

**T5 Fallen.** (a) Die Reihenfolge der geladenen Ströme koppelt über J an die der Re-Ströme (1344 von 1344): Im-Reihenfolge g gibt Rest 0 gegen
(g, −G, j = 0) bzw. gegen J^rev mit (g, +G, j = 2); mit g⁻¹ ebenso. Die beiden Reihenfolgen sind also nicht getrennt wählbar, aber die Kopplung
trägt wieder das −G oder j = 2 aus H437. (b) Gemeinsamer Spiegel beider Sektoren lässt s_b gleich (+1). (c) (F, 2, +G, g⁻¹, 0) und (S, 1, +G, g, 0)
haben dieselbe Lage (Δ ≈ 2e-13°) und s_b = +1: Die Ebene ändert s_b nicht, wenn die Reihenfolge passend gepaart ist. (d) 1344 von 1344 Fällen
haben dieselben vier Treffer.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** (1) Klasse j des Re-Sektors = Zuordnung Kopie ↔ Kante; mit H263 j = 0. Die Klasse ist keine eigene Wahl mehr. (2) Reihenfolge-Umkehr
  = K ∘ (G → −G) ∘ (j → −j), exakt. (3) Jede exakte Z01-Konfiguration mit +G hat s_b = +1, auf Ebene S wie auf Ebene F; der Partner tritt nur
  abseits von Z01 auf.
- **Gesetzt bleibt:** die Paarung Ebene ↔ Reihenfolge (S mit g, F mit g⁻¹), also H264 im Re-Sektor („Kommutator zyklisch in g-Folge“); dazu, für die
  Ebene S, die Forderung „Prüfgleichung in beiden Sektoren“ (H446, kein Seed-Eintrag). Damit ist **B2 = Orientierung der Re-Ströme relativ zur Ebene**,
  das H264-Vorzeichen j_ab ↔ ±[u_a, u_b] im Re-Sektor. Das ist eine Umbenennung, kein Wegfall.
- **Nachträglich:** Die Kopplung der Reihenfolgen über J (T5a) zeigt, dass die Orientierung des Re-Sektors an der des geladenen Sektors hängt, aber nur
  mit dem −G bzw. j = 2 aus H437. Ein Bezug zu H293 (dort war das H264-Vorzeichen in Lage und σ aufgegangen) ist naheliegend, aber nicht geprüft.
- Nicht blind: T1 in der Lage (aus der H446-Tabelle). s_b rückwärts aus den Winkeln bestimmt.

## Bilanz B2 nach H446 und H447 (zwei Mal „trägt teilweise“ in Folge)
| Test | Gesetzt | Hergeleitet | Wohin die Wahl wanderte |
|---|---|---|---|
| H446 | S4, S8, H264, Prüfgleichung als Kriterium | B2 unabhängig von SÂ; Re-Sektor auf einer Fano-Geraden (Stromebene) | von „Ebenen-Zuordnung“ zu „Reihenfolge g/g⁻¹ und Klasse j“ |
| H447 | S6, H263 (Z5), H264 im Re-Sektor, Prüfgleichung in beiden Sektoren | j = Zuordnung Kopie ↔ Kante (j = 0 aus H263); Umkehr = K ∘ Zeitumkehr ∘ j-Spiegel | auf das H264-Vorzeichen im Re-Sektor (Orientierung relativ zur Ebene) |

Das Ziel (s_b = +1, sin δ_CP < 0) ist eine Datenforderung, keine Herleitung. Die offene Wahl ist seit H426 von „Zweig“ über „Klasse/Ebene“ zu einer
einzigen Orientierung gewandert. Sie entsteht in der Zerlegung „Re-Sektor als Ströme“; ob die Frage in einer Zerlegung ohne Ströme verschwindet, ist offen.
Diese Weggabel liegt beim Autor.
