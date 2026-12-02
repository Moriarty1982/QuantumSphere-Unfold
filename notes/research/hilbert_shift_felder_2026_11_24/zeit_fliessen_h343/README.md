# H343 (k570): Wie kann die Zeit im Modell fließen, und folgen Richtung und Vorzeichen?

Anlass: Autor, 02.12.2026 („t müsste die zeit sein, dann ist halt die frage wie zeit fließen kann“). Urteil: **widerlegt nach der
Vorab-Regel** (K1 und K2 in der festgelegten Form falsch; berichtigte Fassungen nachträglich). OP4 bleibt offen, Register unverändert.

| Datei | Inhalt |
|---|---|
| `Vorab_H343_Zeit_Fliessen.md` | Vorab-Notiz (Commit 31e2083; überwiegend nicht blind) |
| `k570_test_h343.py`, `k570_out.txt` | Python: Strom und Phasenrate, HC-Kette, Polar-Einheiten von acht Erzeugern, Ladung mit reeller Einheit, Bericht zur Mischung |
| `k570b_gegenprobe.wl`, `k570b_out.txt` | Wolfram, exakt |
| `Ergebnis_H343_Zeit_Fliessen.md` | Ergebnis mit Bilanz der Setzungen und Weggabel |

Kurz: Der Strom längs des Flusses von G ist exakt c·z (z = Port-Größe); im reellen Feld (z = 0) fließt keine Zeit. Die Phase läuft im
Mittel mit c·sign(z), nicht mit c·z. Der HC ist der Pfeil (z² wächst, Entropie fällt im Mittel; |z| wächst nur unterhalb von m), in beiden
Zweigen gleich. Das Vorzeichen von δ_CP folgt nur relativ zur eigenen Zeit-Einheit. Das i der Ladung ist nicht die Zeit-Einheit R(e₈).
„Der Fluss von G ist die Zeit“ bleibt Setzung.
