# Ergebnis H448 · Geht das H264-Vorzeichen im Re-Sektor wie in H293 in Lage und σ auf?

Datum 05.12.2026. Vorab: `Vorab_H448.md` (Commit 81785e68, vor der Rechnung). Rechnung `k678_h264_vorzeichen_re_h448.py` → `k678_out.txt`,
Gegenprobe `k678b_gegenprobe.wl` → `k678b_out.txt` (Commit 7e4316e0). Python und Wolfram stimmen überein (λ, Rest, σ symbolisch in δ; a(φ), da/dx
auf 30 Stellen). Nur in Python: der Vergleich o = −1 gegen o = +1 über alle 336 Geraden-Tripel (Wolfram prüft zwei kanonische Tripel und das (N)-Tripel).

## Urteil: widerlegt

Nach dem Vorab-Kriterium: λ > 0 lässt beide Reihenfolgen g und g⁻¹ zu. Die Prüfgleichung legt im Re-Sektor das Vorzeichen des Stroms fest, aber nicht
die Reihenfolge der Phasen, und nur diese bestimmt die Lage und damit B2. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde

**Form.** Re-Ströme in der Rolle der Y_ab aus H293/H295 (Zuordnung gegenüber, H263: Y01 = V2, Y12 = V0, Y02 = −V1), Prüfgleichung
[Y_e, Y_f] = λ σ c (2G) Y_g. Getrennt geführt: Strom-Vorzeichen s_J (Reihenfolge im Kommutator, Y → s_J Y) und Positionsreihenfolge g/g⁻¹ der Phasen.
Kontrolle: Die Form reproduziert H293 im Im-Sektor (σ = +1 für (N), −1 für (G), 1344/1344).

**T1.** Für alle 336 Geraden-Tripel (16128 Auswertungen): λ = 2 o s_Re sin 3δ, Rest = |cos 3δ| (Wolfram symbolisch); o = ±1 ist die Orientierung
des Richtungstripels (je 168). Lösbar nur bei κ = 2, x = 0 (λ = ±2). Bei x = φ Rest 0,1185 (wie im Im-Sektor, wo der Rest bei der gemessenen Phase
sin 6φ ist, H293 T7); bei κ = 1 Rest 0,707 bzw. 0,748. σ hängt nur an o und s_Re, nicht an Gerade, Reihenfolge g/g⁻¹ oder j. Regel
σ s_Re ε ℓ_Re = −o: keine feste Konstante. Für die Richtungen aus der Im(N)-Kette ist o = −1 (1344/1344), dann ist die Konstante +1 wie im Im-Sektor.

**T2.** λ > 0 unter +G verlangt s_J = −o, mit den (N)-Richtungen s_J = +1. **g und g⁻¹ bleiben beide, ebenso j = 0, 1, 2.**

**T3.** s_J ändert die Lage nicht (die Lage ist quadratisch in den Strömen). Ebene S, κ = 1, +G, j = 0: g gibt Z01 (−31,1338°, da/dx = −½, s_b = +1),
g⁻¹ gibt +91,13° ohne Treffer. Kein exakter Partner, auch nicht im Toleranzband. Das ist das Ergebnis von H447, unverändert.

**T4.** ε_Re = ε_Im nur für o = −1, also gerade für die Richtungen der Im(N)-Kette; mit der gemischten Paarung (I → −2G) kippt σ in beiden Sektoren.

**T5.** (a) Mit |λ| lösen beide σ; λ = 0 tritt auf Geraden nicht auf. (b) Feldebene: κ = 2, x = 0 Rest 1; aber κ = 1, x = 0 (δ = 15°) lösbar mit
σ = −s_Re (nachträglich, siehe unten). (c) Re ohne Gerade: Rest 1, λ = 0 (1344/1344). (d) Robust über alle 1344 (N)-Fälle.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Im Re-Sektor legt die Prüfgleichung mit λ > 0 das Strom-Vorzeichen s_J fest (s_J = −o; mit den Richtungen der Im(N)-Kette s_J = +1,
  dieselbe Konstante und dasselbe ε wie im Im-Sektor). Das Strom-Vorzeichen ist für die Lage unsichtbar.
- **Berichtigung der Lesart von H447** (H447 selbst bleibt unverändert): B2 ist nicht das H264-Vorzeichen (Kommutator-Orientierung) im Re-Sektor. Dieses
  folgt aus der Prüfgleichung. **B2 ist die Positionsreihenfolge der Re-Phasen (g oder g⁻¹) relativ zur Ebene**; sie ist von s_J getrennt und bleibt frei.
- **Gesetzt bleibt:** die Positionsreihenfolge g im Re-Sektor (H264 „zyklisch in g-Folge“ als Aussage über die Phasen), dazu S6, S8, H263.
- **Nachträglich, Spannung:** Die Prüfgleichung an der Stromebene ist nur bei κ = 2 exakt lösbar, der Z01-Treffer an der Stromebene braucht κ = 1. Auf der
  Feldebene ist es umgekehrt (κ = 1 lösbar bei x = 0, Z01-Treffer bei κ = 2). Die Lesart „Re-Sektor an der Stromebene“ aus H446 und der Z01-Treffer aus
  H447 passen also nicht gleichzeitig zur selben exakten Prüfgleichung. Das ist nicht geprüft, nur beobachtet; es berührt H446 Befund 1.
- Nicht blind: T5(c). s_b rückwärts aus den Winkeln bestimmt.

## Bilanz B2 nach H446–H448
| Test | Urteil | Hergeleitet | Offene Wahl danach |
|---|---|---|---|
| H446 | trägt teilweise (schwach) | B2 unabhängig von SÂ; Re auf einer Fano-Geraden (mit Prüfgleichung) | Reihenfolge g/g⁻¹, Klasse j |
| H447 | trägt teilweise | j = Zuordnung Kopie ↔ Kante (j = 0 aus H263); Umkehr = K ∘ Zeitumkehr ∘ j-Spiegel | „H264-Vorzeichen“ (Lesart hier berichtigt) |
| H448 | widerlegt | Strom-Vorzeichen s_J aus der Prüfgleichung, unsichtbar in der Lage | Positionsreihenfolge g/g⁻¹ der Re-Phasen |

Seit H426 ist B2 auf eine einzige Angabe geschrumpft: die Umlaufrichtung der drei Re-Phasen gegenüber den Kopien. Kein Bestandskriterium (Fluss, Prüfgleichung,
Lage, Klasse, Hand, Zeitrichtung) hat sie bisher gewählt. Dazu kommt die Spannung κ = 1/κ = 2 zwischen Prüfgleichung und Z01. Die Weggabel liegt beim Autor.
