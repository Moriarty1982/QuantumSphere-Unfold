# v5-r18: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.10.0 (Stand 4.12.2026)

Register-Runde ohne Rechnung, Nachfolger des Registers von v5.9.0 (v5-r05, 2.12.2026, DOI 10.5281/zenodo.24749833).
r75, r80/r81.8, r85/r86.14 und v5-r05 bleiben sichtbar und unverändert; für Messungen vor der Veröffentlichung von v5.10.0 bleibt das Register von v5.9.0 der Test.
Zwischen v5.9.0 und v5.10.0 liegen die Runden v5-r06 bis v5-r17 (H347, H355–H420). Keine von ihnen hat einen Vorhersagewert geändert.
Keine Messung nach dem 02.12.2026 benutzt, kein Wert verschoben. Kompakte Tabelle: `register_v5_10_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| v5-r18.1 | Regel r80.1 unverändert; Nachfolge r75 → r80/r81.8 → r85/r86.14 → v5-r05 → v5-r18; Seed-Liste als Buchführung genannt, kein Register |
| v5-r18.2 | Eingaben: Seed-Liste (7 Zahlen, 2 Bits, 9 Setzungen); Zählregel S2 enger gefasst (H360–H364, H367–H370, H415); K = ⅔ aus S1 und einem Vorzeichen (H379, H380, H386–H392); N̂ reell mit zwei Rollen (H378, H413, H414); Lage (N) mit vierter Richtung als Etikett (H416, H418); Vorzeichen von δ_CP als Bit B2 getrennt von S4 (H419); Ladungsachse e₈ hergeleitet, CT-003 ein Bit (H409–H411); S10 (H359) |
| v5-r18.3 | alle 27 Vorhersagezeilen unverändert (=); neu festgehalten, nicht registriert: rückwärts bestimmte Werte H347, rückwärts eingestellte Parameter H358, Seed-Landschaft H417, Graviton H412 |
| v5-r18.4 | jede Änderung mit Begründung; nur Beschreibungen, kein Wert; Zeile Massenordnung: folgt aus K = ⅔, Größe von φ, Bäumen mit Versatz und N̂ reell (H357), nicht aus dem Zweig allein |

## Geänderte Zeilen gegenüber v5.9.0

| Zeile oder Eingabe | v5.9.0 (v5-r05) | v5.10.0 (v5-r18) | Begründung |
|---|---|---|---|
| Massenordnung (H227) | normal; in den Artikeln „folgt aus dem Zweig (H245)“ | normal; keine eigene Wahl, folgt aus K = ⅔, φ, S3 und N̂ reell (H357) | Modellfortschritt (v5-r06) |
| Seed-Liste | nicht geführt | Buchführung: 7 Zahlen, 2 Bits, 9 Setzungen | Modellfortschritt (v5-r06, v5-r12) |
| Zählregel (S2) | Postulat | Postulat, enger gefasst | Modellfortschritt (v5-r06, v5-r07, v5-r15) |
| K = ⅔ (Z2) | Postulat J, unter X als Lesart fest | Postulat J; folgt aus S1 und einem Vorzeichen, Wert nicht mehr angepasst; Strang angehalten | Modellfortschritt (v5-r09, v5-r10) |
| N̂ reell (S11) | Setzung, trägt das Zweigvorzeichen | Setzung mit zwei Rollen; gleichwertig zum Träger s | Modellfortschritt (v5-r08, v5-r14, v5-r15) |
| SÂ ⇔ Lage (N) (S4) | eine Setzung | unverändert; vierte Richtung als Etikett | Modellfortschritt (v5-r16, v5-r17) |
| Vorzeichen von sin δ_CP (B2) | nicht festgelegt; H325 | nicht festgelegt; Bit getrennt von S4 (H419) | Modellfortschritt (v5-r16, v5-r17) |
| Ladungsachse e₈, CT-003 | Platzhalter | Achse hergeleitet, CT-003 ein Bit; von keiner Zeile benutzt | Modellfortschritt (v5-r13) |
| alle Vorhersagezeilen | wie gedruckt | unverändert | — |

v5.10.0 bringt keine neue Vorhersage. Volle-Modell-Zeilen bleiben nicht blind und zählen nur gegen Daten nach v5.7.0.
Seed-Liste: gleich (Register-Runde ohne Test).

Rundentext: `rounds/v5_r18_round.tex`, angehängt an `sources/research/parts/v5-research-layers.tex` (Label `sec:v5-r18-register`).
Maschinenprüfbare Kopie: `qam/recipes/data/register_v5_10_0.json` (Einträge und Abhängigkeitszeilen gleich v5.9.0). Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.
Guards unverändert, OP1–OP5, C5, C6/T2 offen.
