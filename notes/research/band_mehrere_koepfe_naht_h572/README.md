# H572 (k845): Band als Spirale mit mehreren Köpfen und einfügender Naht

Stand 11.12.2026. Anschluss an H563, H310 und H568. Urteil: **nur umbenannt** für k, **negativ** für den Drehsinn (a erfüllt, b und c nicht erfüllt). Teil a und b exakt und nicht blind, Teil c blind, aber der gesetzte Automat stirbt in allen Läufen aus (nur der Anfang wird gemessen).

| Datei | Inhalt |
|---|---|
| `Vorab_H572_Band_mehrere_Koepfe_Naht.md` | Vorab-Notiz mit Kriterien und Urteilsregel, vor der Rechnung committet (8ea48b50) |
| `k845_test_h572.py`, `k845_out.txt` | Rechnung (Python), 13 PASS, 0 FAIL |
| `k845b_gegenprobe.wl`, `k845b_out.txt` | Gegenprobe in Wolfram (Teil a und b) |
| `Ergebnis_H572_Band_mehrere_Koepfe_Naht.md` | Ergebnis, Lesart, Bilanz |

Kern: δ_n(k, s) = (k + s·c)/n mod 1 hat Periode n in k, hängt von s ab und ist nie 0, ¼, ½. Neu: ‖δ_n(k, s)‖ = ‖δ_n(n − k, −s)‖, für k ≡ 0 mod n sind s = ±1 gleich, Köpfe im Winkelabstand trennen s nie von k. Trefferzahl 0 von 9 (p_b = 1,0). k = 4 nur als „kleinste Windung der Klasse 0 mod 4 bei n = 4“, also die Setzung „vier Köpfe“. Teil c: Bevorzugung +1 in 8, −1 in 3, gleich in 7 von 18 Läufen, Kontrolle 14 zu 6 (folgt |c′|); k_dev(+1) = 4 in 8 von 18, in 0 von 20 Kontrollen. Mangel der Vorab-Notiz: „eindeutiges Minimum“ war wegen der Symmetrie unerfüllbar. Möglicher Folgetest: ein mitwachsender Automat wie in H310. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 bis OP5 offen. Nächste freie Nummern voraussichtlich H573, k846.
