# Vorab H447 · Legt der Bestand die Reihenfolge der Re-Ströme (g oder g⁻¹) und damit die Klasse j fest?

Datum 04.12.2026, vor der Rechnung. Auftrag: Marc, Karte „Reihenfolge der Re-Ströme (H447)“ nach H446.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H447, k677 (vom Koordinator bestätigt,
gegen `origin/main` und alle Zweige geprüft).

## Vorwissen geprüft
- H446 (`strom_gerade_sa_h446/`, k676, T3-Tabelle): Vier exakte Z01-Treffer, alle s_b = +1 (Basis): (F, κ = 2, +G, g⁻¹, j = 0), (F, κ = 2, −G, g, j = 0),
  (S, κ = 1, +G, g, j = 0), (S, κ = 1, −G, g⁻¹, j = 0). In der Tabelle sind die Zeilen (Ebene, κ, s_Re, Reihenfolge, j) und (Ebene, κ, −s_Re,
  umgekehrte Reihenfolge, j') paarweise gleich (beobachtet, nicht gezeigt). Mit „Prüfgleichung in beiden Sektoren“ liegt der Re-Sektor an der
  Stromebene S auf einer Fano-Geraden. Der Partner (s_b = −1) erscheint exakt nur in den Zeilen (S, 1, +G, g⁻¹, j = 2) und (S, 1, −G, g, j = 1)
  bzw. (F, 2, ±G, …, j = 1/2), also mit Klasse j ≠ 0; der j = 2-Nachbar in (S, 1, +G, g) liegt im Toleranzband (sin δ_CP +0,982).
- H437 T4: Reihenfolge im Kommutator [U_{k+2}, U_{k+1}] = −J dreht die Lage um 180°; g legt die Reihenfolge nur mit der Setzung „Kommutator zyklisch in
  g-Folge“ (H263/H264) fest. T5(c) in H446: Kopie k ↔ Kante k statt gegenüber verschiebt j (j = 2 bzw. 1) und die Lage um 120°/240°.
- H263 (`kopie_kante_h263/`): Kopie k ↔ Kante gegenüber Ort k; a₀ = 30° (Seed Z5, gesetzt über H263). H264: Kantenstrom ↔ Kommutator (gesetzt).
- H430 (`versatz_woerterbuch_h430/`, trägt): Klasse des geladenen Sektors aus T ↔ g, Elektron auf der g-festen Richtung, τ = ψ∘g, S8.
- H434: +G (S6) in beiden Sektoren schließt den exakten Partner bei gleicher Lesart aus. H432: Re-Fluss gibt Reihenfolge g, lässt j frei.
- H269 (`eine_drehung_h269/`): Prüfgleichung als Kriterium (nicht Teil der Feldgleichung). Seed-Liste: B2, S6, S8, Z5; die Prüfgleichung ist kein
  eigener Eintrag.

## Hypothese
(a) Die Umkehr der Reihenfolge g → g⁻¹ der Re-Ströme ist exakt die Zeitumkehr des Re-Flusses G → −G (dieselben Felder bis auf Umbenennung der Klasse).
Dann ist die Reihenfolge keine eigene Wahl: S6 (+G) legt sie fest, sobald die Ebene feststeht, und H446 legt die Ebene S fest.
(b) Die Klasse j ist die Zuordnung Kopie ↔ Kante (H263): j = 0 ⇔ Kopie k ↔ Kante gegenüber. Dann folgt j = 0 aus H263, und mit (a) bleibt genau
(S, κ = 1, +G, g, j = 0) mit s_b = +1. B2 wäre auf S6, H263 und „Prüfgleichung in beiden Sektoren“ zurückgeführt.

## Tests
- **T1 Identität (a).** Für alle 48 Konfigurationen (Ebene F/S, κ = 1/2, s_Re = ±1, g/g⁻¹, j = 0, 1, 2) bei x = 0 und auf dem x-Raster: Sind die
  Re-Felder bzw. -Ströme von (·, ·, s_Re, g, j) und (·, ·, −s_Re, g⁻¹, π(j)) gleich, und welche Abbildung π der Klassen? Exakt (Wolfram symbolisch in δ)
  oder nur in der Lage a? Ist die Umkehr der Reihenfolge als Operator auf 𝕊 die Zeitumkehr des Flusses (Konjugation mit einem festen Element) oder
  nur eine Gleichheit der Phasen?
- **T2 Reihenfolge aus S6.** Unter +G (S6) und Ebene S: Ist g erzwungen? Welche Rolle spielt H264 „Kommutator zyklisch in g-Folge“: folgt sie aus
  T1 + S6, oder bleibt sie als eigene Setzung? Auch für Ebene F prüfen (dort verlangt +G die Reihenfolge g⁻¹; widerspricht das H264?).
- **T3 Klasse j = Kopie ↔ Kante.** Ist die Klasse j des Re-Sektors dieselbe Angabe wie die Zuordnung Kopie k ↔ Kante (gegenüber, k, k + 1)?
  Für alle drei Zuordnungen und alle drei j: Felder vergleichen (Rest 0?). Folgt j = 0 aus H263, oder verschieben Klasse und Zuordnung unabhängig?
- **T4 Gesamtergebnis.** Mit S6, Ebene S (H446), H263, H264: Liste aller verbleibenden Konfigurationen, Lage a(φ), da/dx, s_b (exakt und Toleranz 0,01).
  Genau eine? Gibt es einen exakten oder Toleranz-Partner (s_b = −1)? Speziell: Wird der j = 2-Nachbar durch T3 ausgeschlossen?
- **T5 Fallen.** (a) Reihenfolge der geladenen Ströme (H437 T4a) gegen Reihenfolge der Re-Ströme: hängen sie über g zusammen oder sind sie getrennt
  wählbar? (b) g ↔ g⁻¹ zugleich in beiden Sektoren (gemeinsamer Spiegel H426) als Kontrolle: muss s_b gleich bleiben. (c) Ebene F mit κ = 2:
  gibt sie unter S6 dasselbe s_b (H446: ja) und braucht sie eine andere Reihenfolge als H264? (d) Robustheit über die 1344 (N)-Fälle.
- Wolfram-Gegenprobe von T1 (Identität symbolisch) und T3 (Rest der Zuordnungen).

## Kriterium
- **trägt:** T1 exakte Identität (Reihenfolge ↔ G-Vorzeichen), T2 Reihenfolge aus S6 bei Ebene S ohne neue Setzung, T3 j ↔ Zuordnung Kopie/Kante mit
  j = 0 aus H263, T4 genau eine Konfiguration mit s_b = +1, kein Partner, und die Ebene S folgt aus Einträgen, die schon in der Seed-Liste stehen.
  Dann ist B2 aus S6, Z5/H263 und vorhandenen Setzungen hergeleitet: **Bits 2 → 1**. s_b ist rückwärts aus den Winkeln bestimmt; das Vorzeichen von
  δ_CP ist Folgerung, nicht blind gegenüber den Daten.
- **trägt teilweise:** T1–T4 tragen, aber die Ebene S braucht die Forderung „Prüfgleichung in beiden Sektoren“, die kein Seed-Eintrag ist (dann ist B2
  in diese Forderung umbenannt, Bits gleich); oder T3 lässt j frei; oder T2 braucht H264 als eigene Setzung, die nicht aus S6 folgt.
- **widerlegt:** T1 ohne Identität (Reihenfolge ist eine von G unabhängige Wahl), oder T4 lässt unter allen Bestandsforderungen beide s_b zu.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Was nicht blind ist
T1 ist aus der H446-Tabelle zu erwarten (Zeilenpaare gleich). Blind: ob die Identität exakt und operatorisch ist, T3, T4 und die Toleranz-Nachbarn.

## Werkzeuge
Python `k677_reihenfolge_re_h447.py` → `k677_out.txt` (baut auf k676/k667 auf); Wolfram `k677b_gegenprobe.wl` → `k677b_out.txt`. Qiskit und
HDL-Vergleich nicht einschlägig.
