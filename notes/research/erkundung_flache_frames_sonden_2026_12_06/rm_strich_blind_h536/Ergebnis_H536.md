# Ergebnis H536: Regel R_m′ auf frischen Daten

**07.12.2026.** Vorab `Vorab_H536.md` (Commit aad72785, vor der Rechnung). Skript `k768_rm_strich_blind_h536.py` → `k768_out.txt` (Daten `k768_daten.json`);
Gegenprobe Wolfram `k768b_gegenprobe.wl` → `k768b_out.txt`.

## Urteil: trägt (nach Vorab-Regel)
- **K1 erfüllt (hält):** R_m′ (an jeder Nullstelle von J das W_k mit größtem m unter den helfenden, J > 0 danach) hält J bis t = 32 in **105 von 105** Treffern der frischen Saat 536.
- **K2 erfüllt (ein Takt):** Median **2** Takte, genau ein Takt in **48,6 %** (Schwelle 40 %); Verteilung 1/2/3/4/5 Takte: 51/17/35/1/1. W₈ nie gewählt.

Blind ist nur die Saat; die Regel selbst wurde in H535 nachträglich aus Saat 535/534 abgelesen (offen so in der Vorab-Notiz).

| Regel (Saat 536, 105 Treffer) | bis 32 | Takte Median | genau 1 Takt | höchstens |
|---|---|---|---|---|
| **R_m′** (gezielt auf m, nur helfende) | 1,000 | 2 | 0,486 | 5 |
| Kontrolle Z (zufällige helfende Drehung) | 1,000 | 4 | 0,114 | 27 |
| R* aus H534 (größtes J) | 1,000 | 5 | 0,000 | 9 |
| R_m′ bis t = 64 | 1,000 | 2 | 0,486 | 5 |

## Nebenbefunde (vorab genannt, nicht im Urteil)
- Kontrolle: Saat 535 reproduziert (146/146, Median 1 Takt wie im H535-Nachtrag); ohne Takt Median t₀ 2,426.
- Jede helfende Drehung hält den Pfeil (Z 100 %, wie H534), aber das Ziel m verkürzt den Weg: Median 2 statt 4 (zufällig) oder 5 (größtes J), höchstens 5 statt 27.
- m > 0 nach dem ersten Takt in 48,6 % (= Anteil mit einem Takt); m bei t = 32 in allen Läufen > 0 (Median 0,0048). Bis t = 64 kein weiterer Takt.
- Zweite frische Saat 537 (127 Treffer): 100 %, Median 1 Takt, genau ein Takt 61,4 %.
- T-Lesart (C → −C): mit Saat 536 erfüllt kein Start J, H, ä > 0 bei t = ½ (wie H534, H535), keine Aussage.
- Wolfram (Treffer 0): erste Nullstelle 2,485262986 (Python 2,4852630), helfende k = 4, 7, 9–13, 15, keines mit m > 0; R_m′ wählt k = 15 (J 0,000870, m −0,004693), gleich in Python. Dieser Lauf braucht mehr als einen Takt.

## Lesart
Der Kegel m > 0 aus Punkt 75 ist das richtige Ziel für den Takt an der Nullstelle von J: wer gezielt m vergrößert und nur helfende Drehungen zulässt, ist auf frischen Daten
in rund der Hälfte bis drei Fünfteln der Läufe nach einem Takt dauerhaft im Kegel, sonst nach höchstens fünf. Die fünf Takte aus H534 sind eine Eigenschaft der Regel „größtes J“, nicht des Laufs.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (Punkt 75, exakt):** m > 0 ⇔ J bleibt unter S allein positiv. Numerisch: C/t³ verschiebt m nach dem letzten Takt nicht aus dem Kegel (alle Läufe m > 0 bei t = 32).
- **Gesetzt:** Regel R_m′ (kennt die Form m aus S und prüft J nach dem Takt), Erzeuger W_k, Takt bei J = 0, Klasse B. „Die Natur wählt so“ bleibt Lesart.
- **Nachträglich:** Saat 537 (zweite frische Saat, vorab als Nebenbefund genannt).
- Nicht folgt: J bleibt beschränkt, Expansion bis t → ∞ ausgeschlossen, OP5 offen, kein Wert für Λ.

## Frame und Versatz
Rechen-Frame M (Sonden-Lauf), kein Transport; Anteile und Taktzahlen im selben Lauf invariant. T-Lesart ohne Treffer. Kein Datenvergleich.

## Seed-Liste
**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Die Regel ist eine Setzung des Sonden-Laufs, kein Seed-Eintrag.
