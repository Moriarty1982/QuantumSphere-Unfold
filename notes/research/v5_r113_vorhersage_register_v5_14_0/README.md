# v5-r113: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.14.0 (Stand 15.12.2026)

Register-Runde ohne eigene Rechnung, Nachfolger des Registers von v5.13.0 (v5-r78, DOI 10.5281/zenodo.25072237).
r75, r80/r81.8, r85/r86.14, v5-r05, v5-r18, v5-r28, v5-r43 und v5-r78 bleiben sichtbar und unverändert; für Messungen vor der Veröffentlichung von v5.14.0 bleibt das Register von v5.13.0 der Test.
Zwischen v5.13.0 und v5.14.0 liegen die Runden v5-r79 bis v5-r112 (H545–H603 mit Erkundungen, Berichtigungsrunde v5-r112). **Alle 27 Zeilen und alle Abhängigkeitszeilen bleiben unverändert.** Der in v5-r83.3 angekündigte Setzungstausch Z4 (λ = 1/√2 statt ⅔, k843) wird nach Entscheidung des Autors vom 15.12.2026 nicht angewandt, weil es keinen zwingenden Grund für den Wechsel gibt (H569: keiner der beiden Werte folgt aus dem Bestand; 1/√2 wäre nach Blick auf θ₁₃ gewählt). Die Werte mit 1/√2 sind aufgezeichnet, nicht registriert.
Keine Messung nach dem 11.12.2026 benutzt. Kompakte Tabelle: `register_v5_14_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| v5-r113.1 | Regel r80.1 unverändert; Nachfolge r75 → … → v5-r78 → v5-r113 (neuntes Register) |
| v5-r113.2 | Eingaben: alle Zeilen von v5-r78.2 unverändert, auch die Stärke λ = ⅔ (Z4); Seed-Liste unverändert 6 Zahlen, 1 Bit (B4), 8 Setzungen |
| v5-r113.3 | alle 27 Zeilen unverändert; keine neue, keine zurückgezogene Zeile; aufgezeichnet, nicht registriert: volles Modell mit λ = 1/√2 (0,30288; 0,02236; 0,49410; 102,0°) |
| v5-r113.4 | Z4-Tausch aus v5-r83.3 nicht angewandt (Entscheidung des Autors vom 15.12.2026, Änderung ohne Wertänderung); Runden v5-r79 bis v5-r112 ohne Wertänderung |

Dateien: `rounds/v5_r113_round.tex` (angehängt an `sources/research/parts/v5-research-layers.tex`, Label `sec:v5-r113-register`), `register_v5_14_0.md`, `make_register_v5_14_0.py` (erzeugt `qam/recipes/data/register_v5_14_0.json` aus `register_v5_13_0.json`). Maschinenprüfbar: `python -m qam.recipes.prediction_register verify` grün, Vergleich v5.13.0 → v5.14.0 konsistent (27 unverändert, keine Abhängigkeitszeile geändert). Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.

Modell: Claude Opus 5.5 (Cloud-Thread „Version v5.14.0 vorbereiten“), Denktiefe nicht dokumentiert. Guards unverändert, OP1–OP5, C5, C6/T2 offen.
