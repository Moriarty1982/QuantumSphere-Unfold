# v5-r113: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.14.0 (Stand 15.12.2026)

Register-Runde ohne eigene Rechnung, Nachfolger des Registers von v5.13.0 (v5-r78, DOI 10.5281/zenodo.25072237).
r75, r80/r81.8, r85/r86.14, v5-r05, v5-r18, v5-r28, v5-r43 und v5-r78 bleiben sichtbar und unverändert; für Messungen vor der Veröffentlichung von v5.14.0 bleibt das Register von v5.13.0 der Test.
Zwischen v5.13.0 und v5.14.0 liegen die Runden v5-r79 bis v5-r112 (H545–H603 mit Erkundungen, Berichtigungsrunde v5-r112). **Vier Zeilen des vollen Mischungsmodells ändern ihren Wert durch den Setzungstausch Z4** (Entscheidung des Autors vom 11.12.2026, Runde v5-r83.3, Rechnung k843): λ = 1/√2 statt ⅔. Nicht hergeleitet, nicht blind (Wahl nach Blick auf θ₁₃). Die übrigen 23 Zeilen und alle Abhängigkeitszeilen außer `full-model` bleiben unverändert.
Keine Messung nach dem 11.12.2026 benutzt. Kompakte Tabelle: `register_v5_14_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| v5-r113.1 | Regel r80.1 unverändert; Nachfolge r75 → … → v5-r78 → v5-r113 (neuntes Register) |
| v5-r113.2 | Eingaben: alle Zeilen von v5-r78.2 unverändert, außer der Stärke λ (Z4 getauscht); Seed-Liste unverändert 6 Zahlen, 1 Bit (B4), 8 Setzungen |
| v5-r113.3 | 23 Zeilen unverändert; Full-s12 0,30405 → 0,30288; Full-s13 0,02180 → 0,02236; Full-s23 0,49449 → 0,49410; Full-delta 101,5° (258,5°) → 102,0° (258,0°); keine neue, keine zurückgezogene Zeile |
| v5-r113.4 | Grund: Setzungstausch des Autors, gebucht als „author decision“ (neuer dritter Grund für Wertänderungen neben „model progress“ und „error“, Entscheidung des Autors vom 15.12.2026; Änderung einer gesetzten Eingabe, kein Fehler, keine Herleitung, kein Nachjustieren nach neuer Messung), ausdrücklich nicht blind; Register v5.13.0 bleibt Test der Fassung ⅔ |

Dateien: `rounds/v5_r113_round.tex` (angehängt an `sources/research/parts/v5-research-layers.tex`, Label `sec:v5-r113-register`), `register_v5_14_0.md`, `make_register_v5_14_0.py` (erzeugt `qam/recipes/data/register_v5_14_0.json` aus `register_v5_13_0.json`). Maschinenprüfbar: `python -m qam.recipes.prediction_register verify` grün, Vergleich v5.13.0 → v5.14.0 konsistent (23 unverändert, 4 geändert, Abhängigkeitszeile `full-model`). Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.

Modell: Claude Opus 5.5 (Cloud-Thread „Version v5.14.0 vorbereiten“), Denktiefe nicht dokumentiert. Guards unverändert, OP1–OP5, C5, C6/T2 offen.
