# Ergebnis H572 (k845): Mehrere Köpfe auf der Spirale sehen k nur modulo n und trennen den Drehsinn nicht

**11.12.2026. Vorab-Notiz `Vorab_H572_Band_mehrere_Koepfe_Naht.md` (Commit 8ea48b50, vor der Rechnung, unverändert). Skript `k845_test_h572.py`, Ausgabe `k845_out.txt` (13 PASS, 0 FAIL, 15 GB RAM frei). Gegenprobe `k845b_gegenprobe.wl`, Ausgabe `k845b_out.txt` (Wolfram, nur Teile a und b; Teil c nicht in Wolfram gerechnet).**

**Urteil: nur umbenannt für k, für den Drehsinn negativ.** Teil a ist erfüllt, Teil b und Teil c sind nicht erfüllt. Teil a und b sind exakt und nicht blind, Teil c ist blind, trägt aber wegen einer Grenze des gesetzten Automaten (siehe unten) nur den Anfang der Rechnung.

## Aufbau (nach der Vorab-Notiz)
Die Ringe (k, s) der Kette sind die Windungen k = 1, 2, 3, … einer Spirale mit ℓ_k = k + s·c Zellen (Zelle = Ganghöhe π, c = τ₀/2π = −0,359781101). n Köpfe stehen im Winkelabstand 1/n eines Umlaufs. Teil a: Versatz δ_n(k, s) = (k + s·c)/n mod 1. Teil b: Abstand D_{n,t} = | ‖δ_n‖ − t | für n ∈ {2, 3, 4}, t ∈ {0, ¼, ½}. Teil c: Automat (Regel 110, einfügende Naht als unbegrenztes Band, Köpfe mit Fenster einer Zelle), n ∈ {1, 2, 3, 4}, zwei Starts, drei Schwellen, T = 4000 Schritte.

## Befunde
**H572a erfüllt (exakt, zwei Werkzeuge).** cos τ₀ = −7/11 exakt, 2·cos τ₀ = −14/11 ∉ {−2, …, 2}, also ist τ₀/π und damit c irrational (Niven). δ_n(k, s) hat die Periode n in k (n = 2 bis 12, k < 3n, beide s), hängt von s ab (für alle n = 2, 3, 4 und k = 1 … n verschieden) und von k mod n (die n Werte je s sind paarweise verschieden), und ist nie 0, ¼, ½. Der Mindestabstand zu {0, ¼, ½, ¾} über n ≤ 12, k ≤ 50, s = ±1 ist 0,0099801 bei n = 11, k = 47, s = +1, t = ¼. Wolfram bestätigt a1 bis a5 und den Mindestabstand 0,009980100091.

**Neu und exakt, nachträglich bemerkt (in der Vorab-Notiz übersehen): Symmetrie.** Es gilt ‖δ_n(k, s)‖ = ‖δ_n(n − k, −s)‖. Die Umkehr des Drehsinns ist für gleichabständige Köpfe dasselbe wie die Spiegelung der Windungsnummer in ihrer Klasse mod n. An den Windungen k ≡ 0 mod n, wo die Köpfe dem Raster am nächsten stehen (Abstand |c|/n, bei n = 4 also 0,0899453), sind s = +1 und s = −1 exakt gleich: gerade dort ist der Drehsinn für die Köpfe unsichtbar. Köpfe im Winkelabstand können s nie von k trennen. Die Tabellen in `k845_out.txt` zeigen das an allen neun Ablesungen (jedes D-Minimum steht bei einem Paar (k, +) und (n − k, −) oder bei beiden Vorzeichen).

**H572b nicht erfüllt.** Bei keiner der neun Ablesungen (n, t) gibt es ein eindeutiges Minimum bei (4 mod n, +1): Trefferzahl 0 von 9, Kontrolle p_b = 1,0000 (2000 zufällige c′, Saat 572, alle Trefferzahl 0). Handwerte der Vorab-Notiz bestätigt: ‖(4 + c)/n‖ = 0,1799 (n = 2), 0,2134 (n = 3), 0,0899 (n = 4); kleinster Abstand der neun Ablesungen bei (4 mod n, +1) 0,0365937 (n = 3, t = ¼), über der Schwelle 0,02. Bei n = 4, t = 0 ist s = +1 gleich s = −1 (Gleichstand).

**Mangel der Vorab-Notiz, offen benannt:** das Kriterium „eindeutiges Minimum“ war wegen der Symmetrie von vornherein unerfüllbar (wie bei H553 die Parität). Lehre: bei Kriterien mit „eindeutig“ vorher die Symmetrien der Messgröße ausnehmen. Der Befund ändert das Urteil nicht, denn die Symmetrie ist selbst das Ergebnis (Köpfe trennen s nicht von k).

**k = 4 als Auszeichnung.** Gleichabständige Köpfe zeichnen k = 4 nur als „kleinste Windung der Klasse 0 mod n bei n = 4“ aus. Das ist die Setzung „vier Köpfe“ (vier Blätter des Strangs, H551) unter anderem Namen: nur umbenannt.

**H572c-s (Drehsinn) nicht erfüllt.** In den 18 Läufen mit n ≥ 2 hat +1 das strikt kleinere H in 8, −1 in 3, gleich in 7 (nicht einheitlich); die Bevorzugung hängt von der Schwelle ab (z. B. n = 2, S2: +1 bei 0,4 und 0,5, −1 bei 0,6). Kontrolle (20 zufällige |c′| ∈ (0,05; 0,45), Saat 572, n = 3, Schwelle 0,5, S2): +1 in 14, −1 in 6. Die Bevorzugung folgt der Größe von |c′| (Teilzelle), nicht der Kette: |c′| bis 0,37 geben durchweg +1, ab 0,39 durchweg −1. H liegt in allen 18 Läufen zwischen 0,0000 und 0,0010.

**H572c-k (Windung 4) nicht erfüllt.** k_dev(+1) = 4 in 8 von 18 Läufen (3 in 2, 5 in 1, keine Abweichung in 7), in 0 von 20 Kontrollen. Das Kriterium verlangte alle 18.

**Bericht ohne Wertung (n = 1 und n = 4).** n = 1: alle sechs Läufe H = 0 und gleich (wie H563). n = 4: Bevorzugung +1 in 3, −1 in 0, gleich in 3; k_dev(+1) = 4 in 4 von 6 Läufen (in den übrigen zwei keine Abweichung).

**Nachträglich, kein Befund:** n = 4 hatte nie −1 als Bevorzugung und k_dev(+1) = 4 in 4 von 6 Läufen. Keine Kriteriumsgröße, kleine Zahlen, schwellenabhängig, keine Kontrolle mit diesem Zuschnitt.

## Grenze von Teil c (deutlich)
Der gesetzte Automat stirbt in allen Läufen aus, auch in der Referenz c = 0: Aktivität 0 von 22 Windungen im letzten Viertel, in allen 24 Läufen und allen Referenzen, H ≤ 0,0010. Kopf 0 läuft nur vorwärts über leere neue Windungen, und Regel 110 auf lauter Nullen bleibt 0. Teil c misst deshalb nur den Anfang (Windungen 3 bis 5) und ist **kein starker Test der Maschine**. Anders als in H310 (dort lief die Rechnung auf allen Zellen je Windung) rechnet hier nur die Spur der Köpfe. Die einfügende Naht selbst (unbegrenztes Band) ist vorhanden, wird von der Rechnung aber nicht genutzt. **Möglicher Folgetest** (neue Vorab-Notiz nötig): ein Automat, der mitwächst, also alle Zellen je Umlauf wie in H310 (Variante Ln) aktualisiert, mit den Köpfen nur als Übergabe.

## Lesart: hergeleitet, gesetzt, rückwärts bestimmt
- **Hergeleitet (exakt):** Teil a (Periode n, Abhängigkeit von s und k mod n, nie 0, ¼, ½, Irrationalität von c) und die Symmetrie ‖δ_n(k, s)‖ = ‖δ_n(n − k, −s)‖.
- **Gesetzt:** Spirale = Folge der Ringe (k als Windungsnummer), Zelle = Ganghöhe π, Winkelabstand der Köpfe, Kopfzahl n, der Automat samt den Details G1 bis G13 aus `k845_out.txt`: G1 Band als eine durchgehende Linie, Köpfe j ≥ 1 ohne Rücksicht auf Windungsgrenzen; G2 Raster nur für Kopf 0, Teilzelle als ein Schritt; G3 Fenster mit gleich langen Nachbarn, links von 0 leer; G4 Kopf j bei a_0 + j·ℓ_k/n, Fensterlänge 1; G5 200 Stützpunkte je Zelle, Mittel ≥ Schwelle gibt das Bit; G6 Schreiben überschreibt das Fenster, Reihenfolge j = 0 … n − 1; G7 Starts S1 und S2 ab Windung 4 (Einheitsintervalle, nicht an der Teilzelle ausgerichtet), Referenz X_4 = 6; G8 H über Windungen 1 … Kc − 1 und Zellen i < min(⌊ℓ_k⌋, k); G9 k_dev; G10 Aktivität im letzten Viertel; G11 Kontrolle mit c′ = −|c′| und beiden Vorzeichen von s, Bevorzugung = strikt kleineres H; G12 Gitter k = 1 … n, „4 mod n“ mit Vertreter in 1 … n, Toleranz 1e-12; G13 frische Saat 572 je Teil.
- **Rückwärts bestimmt:** nichts.

## Kontrollen und Grenzen
Frame und Versatz: Zellen des Bands in Wandeinheiten, keine Abbildung nach M, T, P; das m_W-Fenster geht in kein Kriterium ein. Gegenprobe in Wolfram für a und b mit eigener Zufallsfolge (SeedRandom[572]); Teil c nur in Python (ein Determinismus-Test c0 bestanden). Die Zufallskontrolle von Teil b hat 2000 Sätze, alle Trefferzahl 0, die Schwelle p_b ≤ 0,01 wird wegen Trefferzahl 0 nie erreicht. Ein HDL-Vergleich entfällt (`RUN_TAPE` unberührt).

## Bilanz
- **Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gesenkt; `Seed_Liste.md` nicht geändert. Neu gesetzt (nicht gezählt, Erkundungsstufe): Spirale = Folge der Ringe, Winkelabstand, Kopfzahl n, der Automat.
- Restannahmen der Wandkette unverändert (Verzweigungs-Lesart, „eine Rate“ bzw. Ringrate 2 und Meridianrate, Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4 (Fenster), Drehsinn H540 (Fenster), η nicht gebaut (H543)). Register v5.13.0 unverändert. OP1 bis OP5 offen.
- H572 steht in keiner Runde (eine spätere Runde wäre v5-r85).
- Nächste freie Nummern voraussichtlich H573, k846 (H571 und k844 vergibt der Kompensator-Thread; gegen origin/main und die Remote-Zweige geprüft, H573 und k846 sind nirgends belegt; vor Vergabe erneut prüfen).
- **Rollen:** Hypothese, Kriterium, Vorwissen und Urteil: Claude Fable 5.2; Rechnung, Gegenprobe und Notizen: Claude Sonnet (Subagenten); Cloud-Container, Denktiefe nicht dokumentiert.
