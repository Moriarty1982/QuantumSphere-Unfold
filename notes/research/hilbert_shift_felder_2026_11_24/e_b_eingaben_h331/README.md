# H331 (k558): Elektrisches und magnetisches Feld als zwei Eingaben des Kopplers

Idee des Autors vom 01.12.2026 nach H330. Urteil: **trägt teilweise** (zwei freie Zahlen treffen, keine Vorhersage trifft). OP3 bleibt offen,
Register unverändert.

| Datei | Inhalt |
|---|---|
| `Vorab_H331_E_B_Eingaben.md` | Vorab-Notiz (Commit 76809506), Nachtrag vor dem zweiten Lauf (6156d9f3) und Berichtigung dazu |
| `k558_test_h331.py`, `k558_out.txt` | Python, zweiter Lauf (gültig): Erreichbarkeit, Lichtfall T1, E/B-Spiegel T2, Kontrolle |
| `k558_out_lauf1_unvollstaendig.txt`, `k558c_out_lauf1.txt` | erster Lauf (Suche unvollständig), offen gelegt |
| `k558c_nachtrag.py`, `k558c_out.txt` | Nachtrag: Höchstwerte auf der Lichtgeraden, Liste der Lösungen |
| `k558b_gegenprobe.wl`, `k558b_out.txt` | Wolfram-Stichproben; ein Zielwert war im ersten Aufruf falsch, offen gelegt und berichtigt |
| `Ergebnis_H331_E_B_Eingaben.md` | Ergebnis mit Bilanz H329 bis H331 und Weggabel |

Kurz: Mit A = G + B·X + i·E·Ψ_k (B dreht um die Achse des Kerns, E schiebt in der Richtungsebene; Wörterbuch aus H296) gibt es in vier
Fassungen Felder, die Up treffen, und andere, die Down treffen. Das sind zwei freie Zahlen je Sektor. Im Lichtfall |E| = |B| bleibt m₃/m₂
unter 44 (keine Lösung), und als E/B-Spiegel von Up wird Down in 1152 Vorhersagen nie getroffen (Kontrolle 13,5 je verschobenem Ziel).
