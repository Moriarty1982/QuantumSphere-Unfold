# Ergebnis H563 (k832): Ein Band mit einem Kopf sieht von der Wandkette nur den Nahtwinkel

**11.12.2026. Vorab-Notiz `Vorab_H563_Band_ein_Kopf.md` (Commit 434ba524, vor der Rechnung; Teil a exakt und nicht blind, Teil b blind, Teil c teils blind, Teil d nur Bericht). Skript `k832_test_h563.py`, Ausgabe `k832_out.txt` (17 PASS, 0 FAIL; die Kriteriumszeilen stehen getrennt). Der erste Lauf (2 FAIL durch Fehler in den Prüfungen, nämlich Toleranz und Auswahl der Brüche) ist als `k832_out_lauf1_fehlerhaft.txt` behalten. Gegenprobe `k832b_gegenprobe.wl`, Ausgabe `k832b_out.txt` (Wolfram, Teile a, b und d; stimmt überein, a3 dort nur Maschinenpräzision 5,7e-14; die Ausgabe ist von Hand aus dem Evaluator kopiert).**

**Urteil: trägt teilweise nach der Vorab-Regel** (H563a erfüllt, H563b nicht erfüllt, H563c nicht erfüllt, das Band ist aber als Maschine ohne weitere Wahl wohldefiniert). Für OP1 negativ.

## Befunde
**Teil a (exakt, nicht blind, zwei Werkzeuge).** Ist die Zelle gleich der Ganghöhe π, hat der Ring (k, s) genau k + s·c Zellen mit c = τ₀/2π = −0,35978110, irrational (cos τ₀ = −7/11, sympy und mpmath). Der Versatz nach m Umläufen ist der Abstand von m·c zur nächsten ganzen Zahl, unabhängig von k und s (größte Abweichung 6e-49 in mpmath, 5,7e-14 in Wolfram). Für (4, +1) sind es 3,6402189 Zellen je Umlauf, mit vier Blättern (H551) 14,56 Zellen. Der Kopf kehrt nie exakt zurück. Die Rückkehren folgen den Näherungsbrüchen von 4 + c = [3; 1, 1, 1, 3, 1, 1, 6, 1, 2]: 11/3 (Versatz 0,0793), 40/11 (0,0424), 51/14 (0,0369), 91/25 (0,00547), 597/164 (0,00410). Bis N = 400 gibt es 21 Rückkehren unter 0,1 Zellen. Die erste zustandsgeschlossene Rückkehr (m ≡ 0 mod 4) liegt bei N = 102, m = 28 mit Versatz 0,074; die erste mit m gerade bei N = 51, m = 14 mit 0,037. Die besuchten Lagen N·π mod L haben genau drei Lückenlängen (0,0055 / 0,0369 / 0,0424), die größte ist die Summe der beiden kleineren (Drei-Lücken-Satz).

**Teil b (blind): keine Auswahl von k.** Versatz v = |4L/a − N*| in Zellen, für die fünf Zellenlängen und die 18 Gitterpunkte k = 1…9, s = ±1.

| Zellenlänge a | Minimum | Wert bei (4, +1) | Rang von (4, +1) |
|---|---|---|---|
| π | alle 18 gleich, 0,4391 | 0,4391 | 1 (Gleichstand) |
| π/2 | alle 18 gleich, 0,1218 | 0,1218 | 1 (Gleichstand) |
| 2π | alle 18 gleich, 0,2804 | 0,2804 | 1 (Gleichstand) |
| 1 | (8, +1), 0,0098 | 0,2557 | 10 von 18 |
| ½ ln 3 | (2, −1), 0,0157 | 0,2766 | 11 von 18 |

Kein Wert für (4, +1) ist ein eindeutiges Minimum, keiner liegt unter 0,05. Zufallserwartung 0,028. Bei π, π/2 und 2π fallen k und s heraus, wie nach Teil a zu erwarten. Der Kopf sieht von der Kette nur den Nahtwinkel c, die Gitterzahl k fällt heraus. Die in H310 fehlende „Länge je Zelle“ liefert die Kette damit als Ganghöhe π (als Lesart gesetzt), sie wählt aber weder k = 4 noch den Drehsinn.

**Teil c (teils blind): beschränkt oder unbeschränkt.** Das Band der Kette verhält sich im Automaten wie die ganzzahligen Ringe, nicht wie die Spirale (4000 Schritte, nsub 200, Schwelle 0,5, Start S1):

| Fall | Regel 110: Bitfolgen / Periode | Kopierregel |
|---|---|---|
| Kette 4(4 + c) | 43 / 25 | 1 / 1 |
| Ring 14 | 38 / 27 | 1 / 1 |
| Ring 15 | 40 / 28 | 1 / 1 |
| Spirale 14 + n (einfügende Naht) | 76 / keine, wächst | 76 / keine, wächst |

Das „wächst: ja“ der Kette im 4000-Schritte-Lauf ist Einschwingen: im Zusatzlauf mit 40000 Schritten hat die Kette 51 Bitfolgen, Periode 25 und wächst nicht mehr, die Spirale 269 Bitfolgen und wächst weiter (bei der Spirale teils trivial, weil die Bitfolgenlänge selbst wächst). Das Ergebnis hängt an der Schwelle (0,4: 13 Bitfolgen, Periode 3; 0,5: 43 und 25; 0,6: stirbt aus, 1 und 1), die Diskretisierung (nsub 100, 200, 400) ändert nichts. Die Naht der Kette ist eine Phasennaht und fügt keine Zellen ein; unbeschränktes Wachsen braucht weiter die einfügende Naht aus H310 (gesetzt).

**Teil d (nur Befund, keine Wertung).** Eine Zellenlänge a* = 4L/N, die vier Umläufe des Rings (4, +1) zur exakten Rückkehr machte, liegt für N = 29 bei a* = 1,5774, das sind 0,42 % von π/2. Das ist genannt, nicht gewertet, und bei 25 Werten von N und sieben Vergleichslängen kein Befund. N = 4 gibt a* = π(4 + c) = 2π/β₄ exakt und ist eine Identität. Der konjugierte Ring 4 − c hat dieselben Versätze (Rückkehren bei N = 13, 48, 61, 96 mit 0,0793, 0,0424, 0,0369, 0,0848).

## Abweichungen von der Vorab-Notiz
- Zusatzläufe, die nicht vorab festgelegt waren: Start S2 und der Lauf mit 40000 Schritten.
- Das Messraster in b tastet nur floor(14,56) = 14 Zellen ab.
- Bei Gleichstand in b gilt Rang 1 für alle gleichen Werte.
- „Vier Umläufe“ in a ist als m ≡ 0 mod 4 gelesen (und m ≡ 0 mod 2 bis aufs Vorzeichen), wie in der Vorab-Notiz angelegt.
- Lauf 1 hatte 2 FAIL durch Fehler in den Prüfungen (a4a, a4b); behalten als `k832_out_lauf1_fehlerhaft.txt`, Kriterien unverändert.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet (exakt):** Teil a (Zellenzahl k + s·c, Versatz ‖m·c‖ unabhängig von k und s, Rückkehrfolge nach den Näherungsbrüchen, Drei-Lücken-Struktur).
- **Gesetzt:** die Lesart „Entstehung des Bands = eine Spinor-Linie, geschlossen als Ring der Kette“ (im Bestand drei Formen: H309 Ebene der Spinor-Linien, H310 Spirale mit Naht, H349 mit J verklebte Linie; weicht die Definition des Autors ab, ist der Test mit ihr zu wiederholen); Zelle = Ganghöhe π; ein Kopf mit einem Fenster von einer Zelle; der Automat (Regel 110, Kopierregel, Schwelle 0,5, Start S1, Fenstermittelung).
- **Nachträglich, nicht vorab:** Start S2 und der Lauf mit 40000 Schritten; Teil d als Bericht.

## Bilanz
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gesenkt; `Seed_Liste.md` nicht geändert. Register v5.13.0 unverändert.
- **Restannahmen der Wandkette** unverändert. **H543** und OP1 offen.
- **Strang Drei-Kopf-Maschine (H309/H310):** Die Länge je Zelle hat jetzt einen Kandidaten (Ganghöhe π); die einfügende Naht fehlt weiter.
- **Mögliche Folgetests:** der Test mit der Band-Definition des Autors; die Spirale mit einfügender Naht und einem Kopf; das HC-Potential als Träger von Rang 1 (aus H562).
- Nächste freie Nummern: H564, k833, Runde v5-r82 (H561 bis H563 in keiner Runde).

## Kontrollen und Grenzen
Rechen-Frame sind Wandeinheiten der Kette und die Ringkoordinate; der Kopf ist ein Zähler mit Fenster, kein Feld, nichts wird in M, T oder P übersetzt, das m_W-Fenster geht nicht ein. Teil c hängt an der gesetzten Schwelle und an den gesetzten Regeln; „beschränkt“ ist im Automaten gemessen, nicht bewiesen. Das Messraster in b ist grob (14 Zellen). Die Wolfram-Gegenprobe deckt die Teile a, b und d ab, nicht den Automaten in c. Ein HDL-Vergleich entfällt, `RUN_TAPE` wurde nicht geändert.
