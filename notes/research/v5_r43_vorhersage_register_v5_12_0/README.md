# v5-r43: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.12.0 (Stand 7.12.2026)

Register-Runde ohne Rechnung, Nachfolger des Registers von v5.11.0 (v5-r28, 5.12.2026, DOI 10.5281/zenodo.24867351).
r75, r80/r81.8, r85/r86.14, v5-r05, v5-r18 und v5-r28 bleiben sichtbar und unverändert; für Messungen vor der Veröffentlichung von v5.12.0 bleibt das Register von v5.11.0 der Test.
Zwischen v5.11.0 und v5.12.0 liegen die Runden v5-r29 bis v5-r42 (H478–H529, Erkundungspunkte 21–66). **Keine von ihnen hat einen Vorhersagewert geändert; keine gedruckte Zahl wird berichtigt.**
Keine Messung nach dem 05.12.2026 benutzt, kein Wert verschoben. Kompakte Tabelle: `register_v5_12_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| v5-r43.1 | Regel r80.1 unverändert; Nachfolge r75 → r80/r81.8 → r85/r86.14 → v5-r05 → v5-r18 → v5-r28 → v5-r43 (siebtes Register) |
| v5-r43.2 | Eingaben: Seed-Liste unverändert 6 Zahlen, 1 Bit (B4), 8 Setzungen; Wortlaut von Z1 (γ_L = γ_M/γ_T, H519, H528) und Zählregel S2 (H518–H523, H528); „nur Ströme“ (H497–H511); ½ ln 3 bleibt Alternativlesart (H491–H496); OP5-Erkundung (Kern-Sonde, Takt, Nullteiler-Wörter, H512–H517, H524–H527, H529) |
| v5-r43.3 | alle 27 Vorhersagezeilen und alle Abhängigkeitszeilen unverändert; keine neue Zeile, keine zurückgezogene; neu festgehalten, nicht registriert: Auftauen der Leiter (H528), OP5-Erkundung |
| v5-r43.4 | jede Änderung nur Beschreibung (Modellfortschritt), keine Berichtigung |

## Geänderte Beschreibungen gegenüber v5.11.0

| Zeile oder Eingabe | v5.11.0 (v5-r28) | v5.12.0 (v5-r43) | Begründung |
|---|---|---|---|
| Z1 / Zählregel (S2) | γ_L aus dem Zählpostulat, zweite Zählung „nur j = ½“ (ABCK) | γ_L = γ_M/γ_T mit eingefrorenem Zustand derselben Leiter; Leiter taut mit wachsendem Horizont auf (D1/D2); nur umbenannt | Modellfortschritt (v5-r35, v5-r42; H518–H523, H528) |
| β = ½ ln 3 (Alternativlesart) | Alternativlesart, von keiner Zeile benutzt | unverändert; nur m_W trennt (H491), keine Ergänzung erfüllt B1–B4 (H492) | Modellfortschritt (v5-r30) |
| Massenmatrix, „nur Ströme“ | Lesart | Wahl S unter drei Geraden, keine Herleitung (H497–H511); B4 und SÂ unverändert | Modellfortschritt (v5-r31, v5-r32) |
| OP5-Sonden-Lauf, Nullteiler | nicht kodiert | Erkundung (Kern-Sonde, Takt, W_k aus Nullteilern, H512–H517, H524–H527, H529); kein Wert, OP5 offen | Modellfortschritt (v5-r33 bis v5-r41) |
| Seed-Liste | 6 Zahlen, 1 Bit, 8 Setzungen | unverändert | — |
| alle übrigen Zeilen, alle Abhängigkeitszeilen | wie gedruckt | unverändert | — |

v5.12.0 bringt keine neue Vorhersage. Volle-Modell-Zeilen bleiben nicht blind und zählen nur gegen Daten nach v5.7.0.
Rundentext: `rounds/v5_r43_round.tex`, angehängt an `sources/research/parts/v5-research-layers.tex` (Label `sec:v5-r43-register`).
Maschinenprüfbare Kopie: `qam/recipes/data/register_v5_12_0.json` (27 Einträge und alle Abhängigkeitszeilen gleich v5.11.0). Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.
Guards unverändert, OP1–OP5, C5, C6/T2 offen.
