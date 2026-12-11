# Ergebnis H573 (k846): Der mitwachsende Automat lebt auf der Spirale der Kette, sieht die Kette aber nicht

**11.12.2026. Vorab-Notiz `Vorab_H573_Band_mitwachsender_Automat.md` (Commit 39afdbd9, vor der Rechnung, unverändert). Skript `k846_test_h573.py`, Ausgabe `k846_out.txt` (14 PASS, 0 FAIL, 15 GB RAM frei, Gesamtlaufzeit 153 s). Gegenprobe `k846b_gegenprobe.wl`, Ausgabe `k846b_out.txt` (Wolfram: Teil a exakt und ein kleiner Lauf des Automaten, 40 von 40 Windungen stimmen mit Python überein).**

**Urteil: trägt teilweise nach Wortlaut der Vorab-Regel, für OP1 (k = 4, Drehsinn) negativ.** H573a ist erfüllt, H573b ist erfüllt (genau an der Schwelle), H573c-s und H573c-k sind nicht erfüllt. Die Rechnung lebt auf der Spirale der Kette, aber keine Auszeichnung von k = 4 oder des Drehsinns folgt daraus. Teil a ist exakt und nicht blind, Teil b und die Zahlen von Teil c sind blind.

## Aufbau (nach der Vorab-Notiz)
Spirale = Folge der Ringe (k, s) als Windungen mit ℓ_k = k + s·c Zellen (Zelle = Ganghöhe π, c = τ₀/2π = −0,359781101). Windung = Zeitschritt (Regel 110, alle Zellen werden fortgeschrieben wie in H310 Ln), je Umlauf entsteht an der Naht eine leere Zelle. n Köpfe legen je Windung das Raster mit Teilzelle δ_n(k, s) = (k + s·c)/n mod 1 fest (sie übergeben nur). 48 Läufe: s = ±1, n = 1 bis 4, Schwelle 0,4 / 0,5 / 0,6, Start S1 (eine 1-Zelle) und S2 (110100), Startwindung k₀ = 8, T = 600 Windungen. Referenz: ganzzahliger Ring (c = 0, n = 1), also H310 Ln. Die gesetzten Einzelheiten G1 bis G14 stehen im Kopf von `k846_out.txt` und wurden vor dem Lauf festgelegt.

## Befunde
**H573a erfüllt (exakt, zwei Werkzeuge).** cos τ₀ = −7/11 exakt. ℓ_{k+1} − ℓ_k = 1 (k = 1 bis 60, beide s, Differenz < 10⁻⁴⁵). δ_n(k, s) hat die Periode n in k (n = 1 bis 4, k = 1 bis 12), bei n = 1 gilt δ_1(k, s) = f_s für alle k mit f₊ = 0,640218899 und f₋ = 0,359781101, f₊ + f₋ = 1. Die Symmetrie δ_n(k, s) = 1 − δ_n(n − k, −s) gilt (δ ≠ 0), und das Raster des Automaten hat die Teilzellen-Breite δ_n(k, s) (n = 1 bis 4, k = 5 bis 19, beide s). Wolfram bestätigt Periode, Symmetrie, ℓ_{k+1} − ℓ_k = 1 und f₊ + f₋ = 1. Die Kette geht in den Automaten nur über die Teilzellen-Breiten ein.

**H573b erfüllt, genau an der Schwelle.** Die Referenz stirbt in keinem der sechs Fälle aus (Q_Ref = 0,575401 für S1, 0,578848 für S2; Einsen am Ende 350 bzw. 356). Von 48 Läufen erfüllen 32 beide Bedingungen (Q ≥ ½·Q_Ref und wachsende Einsen-Zahl); Schwelle 32. Die Q-Bedingung allein gilt in 32, das Wachstum (Mittel im letzten Achtel größer als im vorletzten) in allen 48. Anders als in H572 stirbt kein Lauf aus (0 von 48). Q liegt bei s = +1 zwischen 0,135021 und 0,575792, bei s = −1 zwischen 0,135057 und 0,578455. Die 16 Läufe, die die Q-Bedingung verfehlen, haben alle n ≥ 2: S1 n = 3 und n = 4 je bei allen drei Schwellen und beiden s (12 Läufe), S1 n = 2, Schwelle 0,6, s = −1 (Q = 0,273814 gegen 0,287700), S2 n = 2, Schwelle 0,6, beide s (0,278929 und 0,275339), S2 n = 4, Schwelle 0,6, s = −1 (0,275941).

**Eigentlicher Befund: bei einem Raster (n = 1) hinterlässt die Kette fast keine Spur.** Die Einsen-Zahlen (Mittel im vorletzten und im letzten Achtel, Zahl am Ende) sind für n = 1 von der Schwelle unabhängig, und es gilt:
- Start S1, beide s, alle drei Schwellen: genau gleich der Referenz (284,813 / 329,253 Zellen, 350 am Ende). Q = 0,575792 (s = +1) und 0,575010 (s = −1) gegen 0,575401; der Unterschied liegt nur an der anderen Windungslänge im Nenner.
- Start S2, s = −1, alle drei Schwellen: ebenfalls gleich der Referenz (286,640 / 331,067, 356 am Ende), Q = 0,578455 gegen 0,578848.
- Start S2, s = +1, alle drei Schwellen: **nicht** gleich. Die Zahlen liegen darunter (277,773 / 321,653, 350,64 am Ende; Q = 0,562034, also 97,1 % von Q_Ref), etwa 2,8 % im letzten Achtel. Die Rechnung lebt, wächst und liegt klar über der Schwelle ½·Q_Ref, folgt aber nicht Zelle für Zelle der Referenz.
Der Befund gilt also wörtlich in 9 der 12 Läufe mit n = 1 (S1 beide s, S2 s = −1) und nicht in den 3 Läufen S2, s = +1. Hier hat die Teilzelle f₊ = 0,640 an der Naht eine kleine, aber messbare Wirkung. Geltung der Aussage: Die Rechnung rechnet auf der Spirale der Kette wie auf dem ganzzahligen Ring, soweit die Zahlen es tragen (Abweichung höchstens etwa 3 % in der Einsen-Zahl), und die Teilzelle ist für die Rechnung nahezu, aber nicht in allen Läufen unsichtbar. Ob die Abweichung bei S2, s = +1 einen Zusammenhang mit der Kette hat, ist nicht geprüft; ein Vergleich mit dem Kontrollwert |c′| gehört nicht zu den Kriterien (siehe c-s).

**Mehr Köpfe (n ≥ 2) senken die Dichte.** Bei S1 liegt Q für n = 2 bei etwa 0,46 (0,464 bis 0,467 bei Schwelle 0,4 und 0,5, 0,27 bis 0,29 bei 0,6), für n = 3 bei etwa 0,19 (0,18 bis 0,19), für n = 4 bei etwa 0,23 (0,135 bei Schwelle 0,6). Bei S2 ist die Senkung schwächer und hängt von s ab: n = 3 und n = 4 geben bei s = +1 Q = 0,56 bzw. 0,42 bis 0,51, bei s = −1 nur 0,37 bzw. 0,28 bis 0,37. Das ist die Störung durch verteilte Teilzellen, wie sie H310 Lv („verteilte Einfügung stört“) kennt; sie ist kein Merkmal der Kette (ein Gegenversuch mit anderem c′ liegt nur für die Zählungen von c-s vor, nicht für Q).

**H573c-s (Drehsinn) nicht erfüllt.** Von 24 Konfigurationen (n, Schwelle, Start) bevorzugt +1 in 7, −1 in 3, gleich in 14 (Unterschied unter 0,01 gilt als gleich). Die sieben mit +1: S1 n = 2 bei Schwelle 0,6 und S2 n = 3 und n = 4 bei allen drei Schwellen. Die drei mit −1: S2 n = 1 bei allen drei Schwellen. Das ist keine einheitliche Bevorzugung (verlangt: 22 von 24). Kontrolle (20 Werte |c′| in (0, ½), Saat 573, c′ = −|c′|): +1 in mindestens 22 von 24 bei 0 von 20, −1 ebenso 0 von 20. Die Kontrolle gibt fast dieselben Zählungen: für alle acht |c′| ≤ 0,0809 genau 7 / 3 / 14, danach 6 bis 7 für +1, 2 bis 5 für −1, 13 bis 15 gleich. Wie vorab erwartet ist s ↦ −s dasselbe wie c ↦ −c; eine Bevorzugung wäre eine Eigenschaft der Schwelle bzw. der Breite f gegenüber 1 − f, nicht der Kette. Die Zählung 7 / 3 / 14 ist schon bei kleinem |c′| vorhanden, trägt also nicht den Wert c = −0,3598.

**H573c-k (Windung 4) nicht erfüllt.** Bedingung für 0 von 9 Paaren (n, Schwelle); Kontrolle: 0 von 20 Werten |c′| erfüllen auch nur ein Paar. Klassenmittel von Q (Start S1, s = +1, k₀ = 3 bis 8):
- n = 2: Klasse 0 (die Klasse von 4 mod 2) liegt vorn, aber mit Abstand nur 0,0039 (Schwelle 0,4 und 0,5) bzw. 0,0141 (0,6) zur Klasse 1, verlangt war über 0,05.
- n = 3: Klasse 1 (die Klasse von 4 mod 3) liegt nie vorn (Mittel 0,1823; 0,1872; 0,0000), vorn liegt bei Schwelle 0,4 Klasse 0 (0,2835) und bei 0,6 Klasse 0 (0,2819), bei 0,5 Klasse 2 (0,2814).
- n = 4: Klasse 0 (die Klasse von 4 mod 4) liegt nie vorn (0,2314; 0,2294; 0,1355), vorn liegt Klasse 3 (0,3087; 0,3021; 0,2086).
Ausgestorbene Einzelläufe in Teil c-k (Q = 0,0000): n = 3, Schwelle 0,6, k₀ = 4 und k₀ = 7; n = 4, Schwelle 0,6, k₀ = 5. Nachträglich, kein Befund: bei n = 4 liegt k₀ = 3 in allen drei Schwellen weit über den übrigen (0,3777; 0,3723; 0,2808 gegen höchstens 0,2397), bei n = 3 liegen k₀ = 3 und k₀ = 5 weit über den übrigen (0,37 bis 0,38 gegen höchstens 0,1925). Das bestimmt die vorn liegende Klasse und ist die Startlage, keine Auszeichnung von k = 4.

## Einordnung
Der starke Test, den H572 Teil c nicht leisten konnte, ist damit gemacht: der Automat stirbt nicht aus, die Rechnung lebt in allen 48 Läufen (Wachstum der Einsen-Zahl in allen 48, Q-Bedingung in 32). Die Maschine lebt auf der Spirale der Kette, aber sie sieht die Kette nicht: bei einem Raster rechnet sie (bis auf höchstens etwa 3 % in drei Läufen) wie der ganzzahlige Ring, bei mehreren Rastern wird sie durch die verteilten Teilzellen nur gestört. Weder k = 4 noch der Drehsinn werden ausgezeichnet. Der „vier Köpfe“-Zug aus H572 (Klasse 0 mod 4) kehrt auch hier nicht als Auszeichnung wieder.

## Lesart: hergeleitet, gesetzt, rückwärts bestimmt
- **Hergeleitet (exakt):** Teil a (ℓ_{k+1} − ℓ_k = 1, Periode n in k, f₊ + f₋ = 1, Symmetrie).
- **Gesetzt:** L1 bis L5 aus der Vorab-Notiz (Spirale = Folge der Ringe, Windung = Zeitschritt, einfügende Naht, Raster der Köpfe, Lesen über ungleiche Zellen), Regel 110, die Schwellen, die Starts, k₀ = 8, T = 600 und die Details G1 bis G14 aus `k846_out.txt`.
- **Rückwärts bestimmt:** nichts.
- **Nachträglich bemerkt:** der Unterschied bei n = 1, S2, s = +1 und die Sonderstellung von k₀ = 3 (beides oben als solche gekennzeichnet).

## Kontrollen und Grenzen
Frame und Versatz: reine Zählung in Zellen der Ganghöhe π auf der Wand (Wandalgebra, kein Frame-Vergleich, keine Abbildung zwischen M, T, P); das m_W-Fenster wird nicht benutzt; der Versatz ½ aus H270 und die Monodromie gehen nicht ein. Werkzeuge: Python für Teil a bis c, Wolfram für Teil a und einen kleinen unabhängigen Lauf (n = 1, s = +1, Schwelle 0,5, S1, k₀ = 8, 40 Windungen: 40 von 40 Einsen-Zahlen und Windungslängen identisch). Implementierungskontrolle: die Referenz (c = 0, n = 1) stimmt über 300 Schritte mit einer direkten Bit-Implementierung von H310 Ln überein (sechs Fälle, keine Abweichung). Grenzen:
- H573b ist nur genau an der Schwelle erfüllt (32 von 48, Schwelle 32); der Befund hängt an der Wahl ½·Q_Ref.
- Periodizität des Laufs wurde nicht geprüft (nur Wachstum der Einsen-Zahl im letzten Viertel).
- T = 600 Windungen, k₀ = 8; ein Automat (Regel 110), eine Lage der Naht (gegenüber der Startwindung, G6).
- Die Zufallskontrolle von c-s und c-k hat 20 Werte (Saat 573); sie ist ein grobes Nullmodell.
- Teil c-k nutzt nur s = +1 und Start S1.
Ein HDL-Vergleich entfällt (`RUN_TAPE` unberührt).

## Bilanz
- **Seed-Liste:** gleich geblieben (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gesenkt; `Seed_Liste.md` nicht geändert. Neu gesetzt (nicht gezählt, Erkundungsstufe): der mitwachsende Automat auf der Spirale samt L1 bis L5.
- Restannahmen der Wandkette unverändert (Verzweigungs-Lesart, „eine Rate“ bzw. Ringrate 2 und Meridianrate, Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4 (Fenster), Drehsinn H540 (Fenster), η nicht gebaut (H543)). Register v5.13.0 unverändert. OP1 bis OP5 offen.
- **Mögliche Folgetests (nur als Möglichkeit):** die Lage der Kern-Achse (D1 gegen DW über die Zeitumkehr C). Am Band selbst ist nach H563, H565, H567, H568, H572 und H573 kein ungeprüfter Kandidat mehr benannt.
- H573 steht in keiner Runde (eine spätere Runde wäre v5-r85).
- Nächste freie Nummern voraussichtlich H575, k848 (H574 und k847 hat der Kompensator-Thread vergeben; vor Vergabe gegen main und offene Zweige prüfen).
- **Rollen:** Hypothese, Kriterium, Vorwissen und Urteil: Claude Fable 5.2; Rechnung, Gegenprobe und Notizen: Claude Sonnet (Subagenten); Cloud-Container, Denktiefe nicht dokumentiert.
