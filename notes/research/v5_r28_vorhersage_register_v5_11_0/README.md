# v5-r28: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.11.0 (Stand 5.12.2026)

Register-Runde ohne Rechnung, Nachfolger des Registers von v5.10.0 (v5-r18, 4.12.2026, DOI 10.5281/zenodo.24830837).
r75, r80/r81.8, r85/r86.14, v5-r05 und v5-r18 bleiben sichtbar und unverändert; für Messungen vor der Veröffentlichung von v5.11.0 bleibt das Register von v5.10.0 der Test.
Zwischen v5.10.0 und v5.11.0 liegen die Runden v5-r19 bis v5-r27 (H421–H477). Keine von ihnen hat einen Vorhersagewert geändert. **Eine gedruckte Zahl war falsch und wird berichtigt** (Fehler, v5-r26.2/H469).
Keine Messung nach dem 04.12.2026 benutzt, kein Wert verschoben. Kompakte Tabelle: `register_v5_11_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| v5-r28.1 | Regel r80.1 unverändert; Nachfolge r75 → r80/r81.8 → r85/r86.14 → v5-r05 → v5-r18 → v5-r28 (sechstes Register) |
| v5-r28.2 | Eingaben: Seed-Liste jetzt 6 Zahlen, 1 Bit (B4), 8 Setzungen; Zählregel S2 als Gewicht w (H471–H476); K = ⅔ in der Ebene (1, J) (H471, H472); S11 gegen B4 (H470); B4 (Zuordnung Generation → Kopie, relative Orientierung); Vorzeichen von δ_CP im vollen Modell aus S6, S8, B4 (H468) |
| v5-r28.3 | 26 von 27 Vorhersagezeilen unverändert; eine Zeile (H125-sign-delta) im Wortlaut berichtigt; neu festgehalten, nicht registriert: Vorzeichen im vollen Modell ohne S9, H176 als abgelöster Fit-Kandidat, Energie-Leck M↔T |
| v5-r28.4 | jede Änderung mit Begründung; Berichtigung „≈ 282°“ → „≈ 258° (257,71°)“ mit Grund **Fehler** (360° − 77,7° war der Arkussinus-Quadrant mit cos δ > 0); sonst nur Beschreibungen (Modellfortschritt) |

## Geänderte Zeilen gegenüber v5.10.0

| Zeile oder Eingabe | v5.10.0 (v5-r18) | v5.11.0 (v5-r28) | Begründung |
|---|---|---|---|
| H125-sign-delta (Quadrant) | sin δ < 0; zusammen mit H176 etwa 282° | sin δ < 0; etwa 258° (257,71° der Ein-Feld-Form); Kriterium, Datum unverändert | **Fehler** (v5-r26.2, H469); Korrektur C-v5r26-quadrant |
| Vorzeichen von sin δ_CP (B2) | nicht festgelegt; Bit B2 | folgt aus S6, S8, B4 (−0,97989; 258,49°), rückwärts geprüft, nicht blind; B2 gestrichen | Modellfortschritt (v5-r21, v5-r26) |
| Seed-Liste | 7 Zahlen, 2 Bits, 9 Setzungen | 6 Zahlen, 1 Bit (B4), 8 Setzungen | Entscheidungen des Autors 05.12.2026 (B2, B1, Z5 → B4, S9) |
| Zählregel (S2) | Postulat; Laplace-Moden S³ | Postulat; Gewicht w der Kern-Moden, Zahl 2 hergeleitet, „nur der Kern“ gesetzt | Modellfortschritt (v5-r27) |
| K = ⅔ (Z2) | Postulat J | unverändert; Darstellung in der Ebene (1, J) | Modellfortschritt (v5-r27) |
| N̂ reell (S11) | Setzung mit zwei Rollen | unverändert; Zweig-Rolle ≠ B4 | Modellfortschritt (v5-r27) |
| alle übrigen 26 Zeilen, alle Abhängigkeitszeilen | wie gedruckt | unverändert | — |

v5.11.0 bringt keine neue Vorhersage. Volle-Modell-Zeilen bleiben nicht blind und zählen nur gegen Daten nach v5.7.0.
Seed-Liste: 6 Zahlen, 1 Bit, 8 Setzungen (Register-Runde ohne Test; die Absenkung stammt aus v5-r21, v5-r22, v5-r23, v5-r26).

Rundentext: `rounds/v5_r28_round.tex`, angehängt an `sources/research/parts/v5-research-layers.tex` (Label `sec:v5-r28-register`).
Maschinenprüfbare Kopie: `qam/recipes/data/register_v5_11_0.json` (26 Einträge und alle Abhängigkeitszeilen gleich v5.10.0; Eintrag H125-sign-delta `changed`; Korrektur in `register_corrections.json`). Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.
Guards unverändert, OP1–OP5, C5, C6/T2 offen.
