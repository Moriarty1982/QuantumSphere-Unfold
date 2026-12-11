# Ergebnis H565 (k834): Eine Viertelzelle je Umlauf bündelt OP2 und OP3, OP1 und φ nicht

**11.12.2026. Vorab-Notiz `Vorab_H565_Band_rueckwaerts.md` (Commit ab562f2e, vor der Rechnung; Rückwärtssuche, Teile a bis f exakt und nicht blind). Skript `k834_test_h565.py`, Ausgabe `k834_out.txt` (15 PASS, 0 FAIL). Der erste Lauf (1 FAIL durch eine zu enge Prüftoleranz einer Selbstkontrolle) ist als `k834_out_lauf1_fehlerhaft.txt` behalten. Gegenprobe `k834b_gegenprobe.wl`, Ausgabe `k834b_out.txt` (Wolfram, Teile a, b, c und e; stimmt überein; die Ausgabe ist von Hand aus dem Evaluator kopiert, der ausgeführte Code wich leicht vom abgelegten Skript ab: Union statt Sort bei B und C′, gleicher Kern).**

**Urteil: trägt teilweise nach dem Wortlaut der Vorab-Regel** (ein x in [1, 10] erfüllt drei der vier Zahlen-Probleme, Zufallsanteil 0,000756 < 0,05). In der Sache ist das Ergebnis für OP1 und OP4 negativ. Die Zahl ist rückwärts bestimmt, keine Herleitung.

## Befunde
**Die Zahl (Teil d).** Die höchste Trefferzahl in [1, 10] ist 3. Sie wird auf 108 Teilintervallen erreicht, die in 18 Häufungen bei x = 1,25; 1,75; 2,25; …; 9,75 liegen (je sechs Intervalle), Gesamtmaß 0,0068 (Anteil 0,000756). Dort gelten OP2 (Ablesung B mit m = 2), OP3 (C′: α = π, Kern-Winkel π/4, |r₁| = ¼) und OP4 (D mit m = 4) zugleich, und OP5 (E, r₁ ≠ 0) ebenfalls. OP1 (A) liegt auf keinem dieser Intervalle. Die Form ist x = n/2 + ¼ (eine Viertelzelle je Umlauf), verschoben um Δx = q·φ/(4α) mit Werten von 0,0016 bis 0,0094. Der Kette am nächsten liegt die Häufung bei x = 3,75; das gibt β = 2/x ≈ 0,533, außerhalb des m_W-Fensters.

**Keine Trefferzahl 4 (Teile c und d).** Im Fenster A (x ∈ [3,6378188; 3,6425228]) erfüllt kein x eine weitere Ablesung; die höchste Trefferzahl dort ist 1. Die nächsten Toleranzintervalle liegen im Abstand 0,0103 (B, m = 4, Zentrum 3,625), 0,0114 (D, m = 3, q = 3, α = π, Zentrum 3,654069), 0,0975 (C′, Zentrum 3,75) und 0,357 (C, x = 4). Erwartete exakte D-Lösungen im Fenster: 80 · 0,00470405 = 0,376, gezählt 0.

**Lösungsmengen (Teil a, exakt, jede durch Einsetzen geprüft).** In [1, 10]: B 63, C 7, C′ 108 Treffer (90 verschiedene x, 18 Doppelungen, weil α = π mit π/12 und α = 2π mit π/6 beide |r₁| = 1/12 geben), D 720. Die Wolfram-Gegenprobe zählt 63 / 7 / 90 verschieden / 720.

**Kontrollpunkt Kette x = 4 + c = 3,6402189 (Teil b).** Reste r₁ = −0,3598, r₂ = +0,2804, r₃ = −0,0793, r₄ = −0,4391. Keine Ablesung außer A und E ist erfüllt. Nächste D-Ablesung: m = 3, α = π, q = 3, relative Abweichung 1,099 (Toleranz 0,01).

**Je Problem die Lösung nächst 4 + c (Teil e).** OP1: im Fenster. OP2: x = 3,625 (β = 0,5517), Abstand 0,0152. OP3: C′ bei x = 3,75 (β = 0,5333), Abstand 0,1098; C bei x = 4, Abstand 0,3598. OP4: x = 3,654069 (β = 0,5473), Abstand 0,0138. Als Zusatz die Abstände zum nächsten Toleranzintervall: 0,0127 / 0,0998 / 0,0137.

**Zufallserwartung (Teil f, Seed 565, 10⁶ x je Bereich).** Fenster: Anteil mit mindestens einer weiteren Ablesung 0; [1, 10]: Trefferzahl 0: 0,7526, 1: 0,2136, 2: 0,0330, 3: 0,000784, 4: 0 (exaktes Maß für ≥ 3: 0,000756). Erwartete Trefferanteile je Ablesung (Zusatz): OP1 0,000523, OP2 0,060, OP3 0,213, OP4 0,00932. Das Raster (9 000 001 Punkte) bestätigt das exakte Maximum 3.

## Einordnung (Urteil des Autors dieser Runde; nachträglich)
1. **OP2 und OP3 sind am Fund eine Bedingung.** |r₁| = ¼ gibt von selbst |r₂| = ½. Eine Viertelzelle je Umlauf ist bei α = π der Winkel 45° und nach zwei Umläufen der Versatz ½. Das ist ein möglicher Zusammenhang zwischen dem Versatz ½ (H270) und dem Kern bei 45° (Z2), als Lesart gesetzt, nicht hergeleitet.
2. **OP4 ist nur umbenannt.** Bei x = n/2 + ¼ ist r₄ = 0; φ wird als kleine Abweichung von der Viertelzelle von Hand eingetragen. Jede kleine Zahl würde dort passen. Mit Toleranz 0 fallen die D-Zentren mit keinem anderen Zentrum zusammen; die höchste Trefferzahl bei Toleranz 0 ist 2 (B und C′ an gemeinsamen Zentren, z. B. x = 1,25 und x = 1,125).
3. **OP1 passt nicht dazu.** Die Kette verlangt 3,6402 Zellen je Umlauf, die Viertelzelle 3,75 (Verhältnis 0,9707 bzw. 1,0302; ohne Wertung).
4. **Das Zufallskriterium der Vorab-Notiz war schwach.** Der Anteil zufälliger x mit der höchsten Trefferzahl ist das Maß der Treffermenge und fast immer klein; er misst nicht, ob der Fund Struktur hat. Künftig als Kriterium: Treffer bei Toleranz 0 bzw. Vergleich mit zufälligen Zielwerten. Deshalb „nach Wortlaut“.

Die Erwartung der Vorab-Notiz („keine gemeinsame Zahl“, B im Fenster ohne Lösung, C nur bei x = 4) traf für das Fenster zu. Die Dreier-Häufung bei der Viertelzelle war nicht erwartet.

## Abweichungen von der Vorab-Notiz
- Obere Fenstergrenze dort gerundet 3,64254, exakt 3,642523 (Selbstkontrolle S5, Abweichung 1,7e-5).
- Auslegung der Toleranzen: B und C′ absolut in r (0,01 Zellen), C absolut in x, D relativ 1 % von q·φ.
- Lauf 1 mit 1 FAIL durch eine zu enge Prüftoleranz einer Selbstkontrolle (behalten als `k834_out_lauf1_fehlerhaft.txt`), Endstand 15 PASS, 0 FAIL.
- Wolfram-Gegenprobe: der ausgeführte Code wich vom abgelegten `.wl` leicht ab (Union statt Sort, gleicher Kern); die Ausgabe ist von Hand kopiert; die Zeile „c: B-Zentren nahe Fenster“ kam nur als gekürzte Anzeige, die Fenster-Schnitte der B-Toleranzintervalle sind leer.
- Zusätze der Rechnung, nicht vorab festgelegt (in der Ausgabe als ZUSATZ markiert): Häufungen, Toleranz-0-Maximum, Abstand zu den Toleranzintervallen, Raster.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:** nichts (Rückwärtssuche; die Zahl ist rückwärts bestimmt). Exakt und nicht blind: die Lösungsmengen (B 63, C 7, C′ 90 verschiedene, D 720 in [1, 10]) und das Maß der Treffermengen.
- **Gesetzt:** die Spirale mit Naht, Zelle = Ganghöhe, die Ablesungen A bis E, die Toleranzen und der Suchbereich [1, 10].
- **Nachträglich:** die Einordnung (1) bis (4) und die Zusätze der Rechnung.

## Bilanz
- **Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gesenkt; `Seed_Liste.md` nicht geändert. Register v5.13.0 unverändert. Restannahmen der Wandkette unverändert. OP1 bis OP5 offen.
- **Mögliche Folgetests (genannt, nicht gerechnet):** (i) die Viertelzelle als gemeinsamen Grund für den Versatz ½ und den Kern bei 45° im Bestand prüfen (führt D₋ aus H270 auf dem Band mit |r₁| = ¼ auf K = ⅔?); (ii) Kette und Viertelzelle verbinden (zwei Zellenlängen, 3,6402 gegen 3,75); (iii) das Band mit einfügender Naht und mehreren Köpfen.
- Nächste freie Nummern: H567, k836 (H566 und k835 hat ein paralleler Thread reserviert), Runde v5-r82 (H561 bis H563 und H565 in keiner Runde; H564 hat ein paralleler Thread vergeben, PR #924).

## Kontrollen und Grenzen
Rechen-Frame sind Zellen und Winkel am Band; nichts wird zwischen M, T und P übersetzt, β = 2/x ist die gesetzte Ablesung aus k581 und das m_W-Fenster geht nur in A ein. Der Suchbereich [1, 10] und die Toleranzen sind gesetzt; ein anderer Bereich oder andere Toleranzen verschieben die Maße. Ein HDL-Vergleich entfällt, `RUN_TAPE` wurde nicht geändert.
