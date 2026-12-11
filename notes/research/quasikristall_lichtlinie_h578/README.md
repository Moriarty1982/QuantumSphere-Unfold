# H578 (k851): Quasikristall aus Zeit und Licht – Naht-Kreuzungen der Lichtlinie auf der Spirale der Kette

11.12.2026. Vorab-Notiz Commit dac52812 vor der Rechnung. **Urteil: trägt** (nach der Vorab-Regel; a und b nicht blind, c(i)/(ii) blind erfüllt).

| Datei | Inhalt |
|---|---|
| `Vorab_H578_Quasikristall_Lichtlinie.md` | Vorab-Notiz (Frage, Aufbau, Vorwissen geprüft, Kriterien, Verdict-Regel, Fenster, Grenzen) |
| `k578_test_h578.py` / `k578_out.txt` | Hauptrechnung Python/mpmath: 10 PASS, 0 FAIL |
| `k578c_gegenprobe.py` / `k578c_out.txt` | lokale Gegenprobe Decimal: identische Werte |
| `k578b_gegenprobe.wl` | Wolfram-Gegenprobe (Cloud-Container; lokal kein Wolfram) |
| `Ergebnis_H578_Quasikristall_Lichtlinie.md` | Ergebnis-Notiz mit Urteil und Bilanz |

Kern: c = arccos(−7/11)/2π irrational (Niven); Rotation {z·c} nie periodisch; Dreier-Satz: bei N = 10 000 genau 3 Lücken (1,517·10⁻⁵ ×9269, 1,175·10⁻³ ×686, 1,190·10⁻³ ×45), größte = Summe der kleineren, kleinste = |731·c − 263|; Diskrepanz D_N = 0,001; Naht-Rückkehr-Abstände = CF-Nenner [25, 114] / [731]. Lichtlinie lichtartig (H555a), Windung = Zeitschritt (H573a) ⇒ quasiperiodische Ordnung in der Zeit, getragen vom Licht.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1–OP5 offen, noch in keiner Runde (v5-r89 wäre die nächste). Nächste freie Nummern voraussichtlich H579, k852.
