# Ergebnis H517: Nullteiler tragen Vierer-Umläufe, die halb zurückkehren, aber nie die ganze Bahn

**06.12.2026. Vorab-Notiz `Vorab_H517.md` (Commit 6464edb). Skript `k748_nullteiler_drehung_h517.py`, Ausgabe `k748_out.txt`; Gegenprobe `k748b_gegenprobe.wl`,
Ausgabe `k748b_out.txt`; Nachtrag (nach der Rechnung) `k748c_muster.py`, Ausgabe `k748c_out.txt`. Status: K1 erfüllt, K2 nicht erfüllt (nach Wortlaut, siehe unten),
K3 nicht erfüllt ⇒ widerlegt (nach Vorab-Regel, K1 allein).**

## Kontrollen
- L(e_k)² = −1 und R(e_k)² = −1 für k = 1..15; jede Assessor-Kante bildet e_p auf ±e_q ab; 84 Nullteiler-Diagonalen, 42 Assessoren, 14 Einheiten (wie Punkt 13).
- H ist für jeden Kreis diagonal (Python und Wolfram).
- Wolfram (unabhängiges Cayley-Dickson-Produkt): Assessor-Graph bipartit, 0 Dreiecke, 210 Vierer-Kreise; Muster gleich (siehe unten).

## Ergebnis (Kanten links, Vierteldrehungen L(e_{p⊕q}))
| Länge | Assessor-Kreise | Austritt = Eintritt | ganze Bahn +1 | vollständiger Graph (14 Einheiten): Kreise, Austritt = Eintritt, ganze Bahn +1 |
|---|---|---|---|---|
| 3 | 0 | – | – | 364, 182 (0,500), 98 |
| 4 | 210 | 84 (0,400) | 0 | 3003, 1386 (0,462), 350 |

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 es gibt sie | 84 von 210 Vierer-Kreisen | ≥ 1 | erfüllt |
| K2 Nullteiler wählen aus | Länge 4: 0,400 gegen 0,462 (Abstand 0,062); Länge 3: keine Assessor-Kreise | Abstand ≥ 0,10 | nicht erfüllt |
| K3 ganze Bahn zurück | 0 von 210 | ≥ 1 | nicht erfüllt |

**Zur Entscheidung K2.** Das Skript zählt den Anteil einer leeren Menge als 0 und meldet daher für Länge 3 „0,000 gegen 0,500“ und das Urteil „trägt teilweise“.
Nach dem Wortlaut der Vorab-Notiz („Anteil … unter den Assessor-Kreisen“) gibt es bei Länge 3 keinen Anteil, weil der Assessor-Graph keine Dreiecke hat. Gezählt wird
also nur Länge 4, und dort ist der Abstand 0,062 < 0,10. Das Urteil folgt dem Wortlaut: **widerlegt**. Die Skript-Zeile bleibt unverändert, damit die Ausgabe
nachvollziehbar ist.

## Struktur (Nachtrag, nach der Rechnung, `k748c_out.txt`)
- Der Assessor-Graph ist **bipartit**: jede Kante verbindet eine untere Einheit (1–7) mit einer oberen (9–15), jede Einheit hat Grad 6. Deshalb gibt es keinen
  Umlauf über drei Sonden; der kürzeste ist ein Vierer.
- Die 210 Vierer-Kreise zerfallen in zwei Sorten:
  - 42 Kreise mit nur zwei Kanten-Indizes (k, k′, k, k′): H = −1 auf allen 16 Richtungen, wie die einseitigen Umläufe in Punkt 29.
  - 168 Kreise mit vier verschiedenen Kanten-Indizes: H = +1 auf genau 8 der 16 Richtungen; auf dem Kreis selbst im Muster (+, −, +, −). Es kehren genau die zwei Sonden
    einer Seite (beide unten oder beide oben) in Eintrittsrichtung zurück, die zwei der anderen Seite umgekehrt. Die 84 Kreise mit „Austritt = Eintritt“ sind genau
    die Hälfte davon, je nachdem, auf welcher Seite der Umlauf beginnt.
- Nachträglich: alle Kanten rechts gibt dasselbe (84/210, ganze Bahn 0). Abwechselnd links/rechts kehren auf 18 Kreisen alle vier Sonden zurück (ganze Bahn +1); das ist die
  gemischte Lesart, die Punkt 31 zugunsten „Kanten links“ verlassen hat.

## Lesart
- Marcs Bild „Drehung über ≥ 3 Sonden mit Austritt = Eintritt“ wird von den Nullteilern so getragen: ja als Vierer-Umlauf zwischen unterer und oberer Hälfte, nie über drei
  Sonden. Mit linken Kanten kommt aber immer nur eine Seite in Eintrittsrichtung zurück, die andere umgekehrt; „Sonden treffen sich nicht“ ist erfüllt (kein Bahnpartner
  im Kreis).
- Die Halb-Rückkehr passt zu Punkt 16/17 (Assessor-Doppeldrehungen mit Eigenwerten +1 und −1 je zur Hälfte, 8 zeitfreie Richtungen); das wird hier nicht weiter
  hergeleitet (Lesart).

## Vorwissen (Nachtrag)
Neben den in der Vorab-Notiz genannten Stellen behandeln Punkt 16 (`k_viertel_out.txt`) und Punkt 17 (`k_zeit_kuerzen_out.txt`) die Assessor-Doppeldrehungen
L(e_i)L(e_j); die Umläufe über Assessor-Kreise waren dort nicht gerechnet.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.11.0 unverändert, OP1–OP5 offen.
