# H642 (k917): Die volle Automorphismengruppe im Turm, selbst bewiesen

Der Test fragt, ob sich der in H640 zitierte Satz über die volle Automorphismengruppe des Cayley–Dickson-Turms (Browns Gruppe enthält ab Stufe 7 alle Automorphismen) im Bestand selbst beweisen lässt. Der gefundene Weg deckt alle Stufen ab 4. Wahl des Autors vom 23.12.2026 auf der Karte nach H641.

**Urteil:** Trägt nach Wortlaut der Vorab-Regel (a, a′, b, c und d erfüllt); überwiegend nicht blind, kein Mensch hat den Beweis geprüft, Seed-Liste gleich.

## Dateien

- `Vorab_H642_Automorphismen_Turm.md`: Vorab-Notiz mit Satz, Beweisweg, Ansagen und Kriterien a, a′, b, c, d (Commit 0a1b87b).
- `beweis_v5_r159.tex`: Satz und Beweis (englisch, erste Fassung 59f0f51, nach dem Gegenlesen e6d17eb), wörtlich Abschnitt v5-r159.2 im Rundentext.
- `Ergebnis_H642_Automorphismen_Turm.md`: Ergebnis-Notiz.
- `gegenlesen/Gegenlesen_1_Beweis.md`, `gegenlesen/Gegenlesen_2_Angriff.md`: Berichte der zwei Gegenleser (Modell-Instanzen) zum Beweis und zum gezielten Angriff; `gegenlesen/Gegenlesen_3_Aenderungen.md`: dritte Instanz zu den geänderten Stellen.
- `gegenlesen/gegenlesen_2_pruefung.py`, `gegenlesen/gegenlesen_2_out.txt`: eigene Prüfung des zweiten Gegenlesers und ihre Ausgabe.
- `k917_automorphismen_turm.py`, `k917_out.txt`, `k917_vektoren.json`: Hauptrechnung in Python, ihre Ausgabe und die an Wolfram übergebenen Vektoren.
- `k917b_gegenprobe.wl`, `k917b_out.txt`: Wolfram-Gegenprobe und ihre Ausgabe.
- `vergleich.json`, `vergleich_werte.json`: Wertevergleich Python gegen Wolfram (128 Paare).
- `k917_bild.py`, `k917_automorphismen.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r159_automorphismen_turm/rounds/v5_r159_round.tex` (Runde v5-r159, Label `sec:v5-r159-full-automorphism-group-tower`).

## Wiederholen (vom Repo-Stamm aus)

```
python notes/research/automorphismen_turm_h642/k917_automorphismen_turm.py > notes/research/automorphismen_turm_h642/k917_out.txt
python notes/research/automorphismen_turm_h642/k917_bild.py
```

Der erste Befehl läuft etwa zehn Minuten und überschreibt `k917_out.txt` und `k917_vektoren.json`, der zweite zeichnet das Bild neu. Die Wolfram-Blöcke in `k917b_gegenprobe.wl` laufen über das MCP-Werkzeug (je Block ein Aufruf).

Werkzeuge: Python (Hauptrechnung), Wolfram Language (Gegenprobe). Qiskit nicht eingesetzt (kein Schaltkreis), kein Lean. Modelle: `llm/Modell-Einsatz.md`.
- `qam/`: QAM-Akte `H642.qam`, MML-Anfrage und MMA-Quittung (Hashes aller Dateien, Wertevergleich Python ↔ Wolfram). Das Rezept nimmt höchstens 64 Wertepaare; `vergleich.json` enthält 64 (die Dimensionen A1, die Zählungen A2 mit der Aufteilung ±u, die 30 von null verschiedenen Alternator-Werte, dazu Werte aus b4), `vergleich_alle.json` alle 128, die das Prüfskript im Ergebnis als gleich ausweist.
