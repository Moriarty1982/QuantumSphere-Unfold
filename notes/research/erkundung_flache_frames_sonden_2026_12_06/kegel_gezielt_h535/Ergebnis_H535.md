# Ergebnis H535: Gezielte Drehung in den Kegel m > 0

**07.12.2026.** Vorab `Vorab_H535.md` (Commit 42ed3a91, vor der Rechnung). Skript `k767_kegel_gezielt_h535.py` → `k767_out.txt`; Nachtrag `k767c_nachtrag.py` → `k767c_out.txt`
(nachträglich); Gegenprobe Wolfram `k767b_gegenprobe.wl` → `k767b_out.txt`.

## Urteil: trägt teilweise (nach Vorab-Regel)
- **K1 erfüllt (Kegel erreichbar):** An der ersten Nullstelle von J trifft in **58,9 %** der 146 Treffer (Saat 535) mindestens ein W_k den Kegel m > 0 bei J > 0; meist genau eines (Median 1), knapp (bestes m Median 0,0018).
- **K2 nicht erfüllt:** Die Regel R_m (größtes m nach W_k) hält J nur in **65,1 %** bis t = 32 (Schwelle 90 %), dann aber im Median nach **1 Takt** (höchstens 4). R* aus H534 hält auf denselben Treffern 100 %, im Median nach 5 Takten.

Was K2 kippt: In 40 Läufen findet R_m kein W_k mit m > 0 und wählt dann W₈, das J und m im Kern nicht ändert (J bleibt 0). Der Lauf endet nach der Vorab-Regel.
Die Regel „größtes m“ ohne die Bedingung J > 0 ist damit zu eng gefasst; das zeigt der Nachtrag.

| Saat | R_m bis 32 | Takte R_m (Median) | R* bis 32 | Takte R* (Median) |
|---|---|---|---|---|
| 535 (146) | 0,651 | 1 | 1,000 | 5 |
| 534 (126) | 0,659 | 1 | 1,000 (wie H534) | – |

## Nebenbefunde (vorab genannt, nicht im Urteil)
- m > 0 direkt nach dem ersten Takt von R_m: 58,9 % (gleich der Existenz-Quote). Bei R* aus H534 war es 0 % (Punkt 75).
- Taktzahl R_m: 1 Takt in 85, 2 in 4, 3 in 5, 4 in 1 Läufen (der Rest endet). R*: 3 bis 9 Takte.
- Gewählte k unter R_m: W₈ 40-mal (die Abbrüche), sonst vor allem untere Sonden (W₉ … W₁₅ 114-mal, obere 14-mal).
- m bei t = 32 in allen gehaltenen Läufen > 0 (Median 0,0035).
- Teildrehungen R_k(α), α ∈ (0, π] auf einem Gitter, an der ersten Nullstelle (60 Treffer): bestes m > 0 in **90 %** (Median 0,0067). Mit freiem Winkel ist der Kegel fast immer in einem Schritt erreichbar.
- T-Lesart: mit Saat 535 erfüllt kein Start J, H, ä > 0 bei t = ½ (wie H534), keine Aussage.

## Nachtrag (nachträglich, k767c, nicht im Urteil)
R_m′ = größtes m nur unter den helfenden Drehungen (J > 0 nach dem Takt): **100 %** bis 32 auf beiden Saaten, im Median **1 Takt** (Saat 535: höchstens 5, Verteilung 85/19/38/3/1;
Saat 534: höchstens 4), W₈ nie gewählt. Damit trägt die gezielte Wahl, sobald sie auf helfende Drehungen beschränkt ist; das ist nachträglich und nicht blind geprüft.

## Lesart
- Hergeleitet (Punkt 75): m > 0 ⇔ J bleibt unter S allein für immer positiv. Neu: In knapp 60 % der Läufe gibt es an der ersten Nullstelle eine Vierteldrehung e₀ → e_k, die direkt in diesen Kegel führt; mit beliebigem Winkel in 90 %.
- Die fünf Takte von H534 sind also keine Notwendigkeit des Laufs, sondern Folge der Regel „größtes J“: Wer auf m zielt, braucht meist einen Takt.
- Gesetzt bleibt die Regel (sie kennt die Form m aus S) und die Wahl der Erzeuger W_k. J beschränkt, Expansion bis t → ∞ ausgeschlossen, OP5 offen, kein Wert für Λ.

## Frame und Versatz
Rechen-Frame M (Sonden-Lauf), kein Transport; Anteile und Taktzahlen invariant, die OP5-Zeit hat keine Skala. W₈ ändert im Kern-Paar weder J noch m (τ = 0 auf beiden), Zeile
`kern_pfad_e8` bleibt offen. T-Lesart ohne Treffer. Kein Datenvergleich.

## Kontrollen
Formel J(t) unter S allein gegen expm: 1,2·10⁻¹⁴. Ohne Takt Median t₀ 2,408 (Anteil bis 8: 0). R* auf Saat 534: 100 % (wie H534). Wolfram (NDSolve, Treffer 0): erste Nullstelle
2,4609646 (Python 2,460965), alle 15 m-Werte, kein helfendes W_k mit m > 0, größtes m bei W₈ (−0,00124) wie Python.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Zahl **gleich**.
