# Erkundung H332 (k559): Rückwärts gesucht hebt sich keine Beziehung zwischen Up und Down vom Zufall ab; auffällig bleibt nur die schon gesehene Stelle K_Up ≈ 8/9, K_Down ≈ 3/4

**Datum:** 2026-12-01. **Das ist eine Erkundung, kein Test.** Plan: `Plan_H332_Erkundung_Rueckwaerts.md` (Commit f467b2ff, vor der Rechnung:
Größen, Kombinationen, Kandidaten, Toleranz und Zufallskontrolle fest). Kein Urteil „trägt“. OP3 bleibt offen, das Register bleibt
unverändert. Die Schwelle aus dem Plan für einen „Kandidaten für einen späteren Test“ ist **nicht** erreicht.

## Werkzeuge und Prüfungen
- `k559_erkundung_h332.py` → `k559_out.txt` (Python, numpy; Massendaten wie k401; Teil D mit der Lösungssuche aus k558). Eine Warnung aus
  k558 (ungültiger Wert in einer Matrixmultiplikation bei einer verworfenen Startstelle des Lösers); kein verwendeter Wert ist betroffen.
- `k559c_nachtrag.py` → `k559c_out.txt` (Nachtrag **nach** der Hauptrechnung: Abhängigkeit der Treffer, Abstand in Standardabweichungen,
  Zufallsquote für T allein).
- `k559b_gegenprobe.wl` → `k559b_out.txt` (Wolfram, Kennzahlen exakt aus den Massen als Brüche, eigene Formeln). Alle Kennzahlen und
  Größen stimmen mit Python überein. Eine Probe-Zeile war im Lauf falsch sortiert (N vor Sort); berichtigt, in der Ausgabedatei vermerkt.
- Qiskit und HDL-Vergleich nicht einschlägig.
- **Grenzen:** Fehler nur aus den in k401 geführten Massenfehlern; die Unsicherheit der Umrechnung auf M_Z ist dort nicht eigens geführt.
  Die Kandidatenliste (37 Werte) und die Toleranz 1 % sind eine Wahl. Teil D hängt am gesetzten Modell aus H331.

## Ergebnis in vier Sätzen
1. Bei M_Z trifft das echte Paar (Up, Down) elf von 32 Größen auf 1 % an einen Kandidaten der Liste. Erfundene Paare treffen im Mittel
   6,3; 8,4 % von ihnen treffen elf oder mehr. Das liegt **unter** der Schwelle des Plans (oberhalb von 95 %).
2. Die elf Treffer sind nicht unabhängig. **Alle folgen aus zwei Zahlen**, T_Up ≈ 3/5 und T_Down ≈ 4/5, gleichbedeutend
   **K_Up ≈ 8/9 und K_Down ≈ 3/4**. Diese Stelle hatte ich in H329 schon gesehen; nach dem Plan zählt sie nicht.
3. Keine der Beziehungen gilt auch bei PDG-Skalen. Das ist kein starkes Gegenargument: Die PDG-Werte stehen bei verschiedenen Skalen und
   bilden keine Verhältnisse bei einer Skala. Es heißt aber, dass die Aussage an den auf M_Z umgerechneten Werten hängt.
4. Bei den (E, B)-Paaren aus H331 hat keine der elf festen Beziehungen in mindestens zwei Fassungen den besten Rang. Dort ist nichts.

## Was gerechnet ist
**Teil A, Kennzahlen (Lesart kleinste Wurzel positiv).**

| Sektor | K | T = 2r² | δ |
|---|---|---|---|
| geladene Leptonen | 0,66666 | 1,00002 | 0,22223 |
| Down bei M_Z | 0,74779 ± 0,00111 | 0,80427 ± 0,00220 | 0,10013 ± 0,00096 |
| Up bei M_Z | 0,88762 ± 0,00082 | 0,60137 ± 0,00090 | 0,05181 ± 0,00048 |
| Down bei PDG-Skalen | 0,73129 | 0,83762 | 0,11012 |
| Up bei PDG-Skalen | 0,84873 | 0,64675 | 0,07456 |

Das stimmt mit k374 überein (Down 0,748; 0,100, Up 0,888; 0,052). Mit negativer kleinster Wurzel: Down 0,83321 (T = 0,66684), Up 0,89670.

**Teil B, Treffer bei M_Z (Lesart + +).** K_Up·K_Down = 0,66375 (⅔), (K − ⅓)_Up/(K − ⅓)_Down = 1,33739 (4/3), (K − ⅔)_Up + (K − ⅔)_Down = 0,30208
(β² = 0,30185), T_Up/T_Down = 0,74773 (¾), T_Up + T_Down = 1,40564 (√2), r_Up/r_Down = 0,86471 (√3/2), r_Up = 0,54835 (β und ½ ln 3), und
vorher gesehen: T_Up = 0,60137 (3/5 und 2β²), T_Down = 0,80427 (4/5). δ trifft nichts: δ_Up/δ_Down = 0,517, δ_Down/δ_e = 0,451,
δ_Up/δ_e = 0,233. Die Halbierung der Phase (k374) gilt also auch hier nur grob, und H177 hat sie bei gemeinsamer Skala schon widerlegt.

**Teil C, Kontrolle.** 2000 erfundene Paare (beide log-Verhältnisse je um −1 bis +1 Dekade verschoben): Mittel 6,32 Treffer, Median 6,
95-%-Punkt 11, größte Zahl 17. Echt: 11; Anteil der erfundenen Paare mit mindestens 11: 0,084.

**Nachtrag k559c.**
- Setzt man T_Up = 3/5 und T_Down = 4/5 exakt ein, folgen K = 8/9 und ¾, das Produkt ⅔, die Verhältnisse 4/3, ¾ und √3/2 exakt; die
  übrigen Treffer kommen daher, dass 7/5 nahe √2, √(3/10) = 0,5477 nahe β = 0,5494 und 11/36 = 0,3056 nahe β² = 0,3018 liegt. Unabhängig sind
  höchstens zwei Aussagen.
- Abstand der Messwerte: K_Up liegt 1,5 Standardabweichungen unter 8/9, K_Down 2,0 unter ¾.
- Zufallsquote für T allein: Bei erfundenen Sektoren liegt T_Up in 17 % der Fälle so nah (0,53 %) an einem Kandidaten, T_Down in 16 %, beide
  zugleich in 3,0 %. Das ist die Quote für eine Größe; die Erkundung hat sechs Größen und vier Verknüpfungen angesehen (dafür gilt Teil C).

**Teil D, (E, B)-Paare.** In den vier Fassungen mit Lösungen: je Beziehung die kleinste Abweichung über alle Paare (Lösung Up, Lösung Down),
verglichen mit acht verschobenen Down-Zielen. Rang 1 kommt zweimal vor (|E_Up/E_Down| = 2 in einer Fassung, B_Up/B_Down = 2 in einer anderen),
nie in zwei Fassungen für dieselbe Beziehung. Bei elf Beziehungen, vier Fassungen und neun Plätzen sind etwa fünf erste Ränge zufällig zu
erwarten.

## Lesart
- **Nichts Neues hebt sich ab.** Was die Liste trifft, ist die Stelle aus H329 in anderen Kleidern.
- **Was an dieser Stelle dran sein könnte und was nicht.** K = ⅔, ¾, 8/9 für geladene Leptonen, Down, Up ist eine einfache Folge, und bei
  M_Z liegen beide Quarkwerte je innerhalb von zwei Standardabweichungen. Dagegen steht: Beide liegen auf derselben Seite (zu klein); die
  Zufallsquote für „beide T nahe an irgendeinem Kandidaten“ ist 3 %, mit der Auswahl der Größe mehr; der Bestand hat keinen Mechanismus, der
  ¾ oder 8/9 verlangt; und es ist nachträglich gesehen. Die Nähe von r_Up zu β und ½ ln 3 folgt aus T_Up ≈ 3/5 und ist keine zweite Stütze.
- **Was man damit ehrlich tun könnte:** die zwei Zahlen als **datierte Vermutung** festschreiben (K_Down = ¾ und K_Up = 8/9 bei gemeinsamer
  Skala) und an genaueren Massen prüfen. Jede der beiden Gleichungen ist eine Beziehung zwischen den drei Massen eines Sektors; mit kleineren
  Fehlern entscheidet sich das von selbst. Das wäre ein Test mit eigener Vorab-Notiz, und weil die Stelle vorher gesehen ist, bliebe sie
  „nachträglich motiviert“. Ohne Mechanismus empfehle ich das nicht als Registerzeile.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Kennzahlen (K, T, δ) je Sektor | aus gemessenen Massen gerechnet |
| 11 Treffer gegen 6,3 im Mittel, Quote 0,084 | Zählung nach festem Plan; **unter** der Schwelle |
| Alle Treffer folgen aus T_Up ≈ 3/5, T_Down ≈ 4/5 | **nachträglich** (k559c) |
| K_Up ≈ 8/9, K_Down ≈ ¾ bei M_Z | **vorher gesehen** (H329), zählt nicht; 1,5 und 2,0 Standardabweichungen daneben |
| (E, B)-Paare: keine Beziehung | Zählung nach festem Plan; nichts |
| Kandidatenliste, Toleranz 1 %, Wahl von M_Z als maßgebliche Skala | **gesetzt** (Plan) |

## Festschreibung (unverändert)
Register v5.8.0 unverändert. Keine Vorhersage, keine Companion-Runde.

## Weggabel für den Autor
1. **Quark-Strang ruhen lassen (Empfehlung).** H328 bis H332 haben einen Strukturbefund gebracht (den Spiegel mit drei Bildern) und für die
   Massen nichts, was über zwei freie Zahlen je Sektor hinausgeht.
2. **K_Down = ¾ und K_Up = 8/9 als datierte Vermutung festschreiben** und an künftigen Massenwerten prüfen (eigene Vorab-Notiz, als
   nachträglich motiviert gekennzeichnet). Nur auf ausdrücklichen Wunsch.
3. Offen bleiben die **Farben-Frage aus H328** und die **Weggabel aus H327**.

## Nummern
H332, k559, k559b, k559c. Nächste freie Nummern: H333, k560 (vor Vergabe gegen `main` und offene Zweige prüfen).
