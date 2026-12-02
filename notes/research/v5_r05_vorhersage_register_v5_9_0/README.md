# v5-r05: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.9.0 (Stand 2.12.2026)

Register-Runde ohne Rechnung, Nachfolger des Registers von v5.8.0 (r85 mit Nachtrag r86.14, 30.11.2026, DOI 10.5281/zenodo.24685167).
r75, r80/r81.8 und r85/r86.14 bleiben sichtbar und unverändert; für Messungen vor der Veröffentlichung von v5.9.0 bleibt das Register von v5.8.0 der Test.
Zwischen v5.8.0 und v5.9.0 liegen die Runden v5-r01 bis v5-r04 (Korrektur Chiralitätsbeweis/Einheiten, H311–H346, H348–H354). Keine von ihnen hat einen
Vorhersagewert geändert. Keine Messung nach dem 30.11.2026 benutzt, kein Wert verschoben. Kompakte Tabelle: `register_v5_9_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| v5-r05.1 | Regel r80.1 unverändert; Nachfolge r75 → r80/r81.8 → r85/r86.14 → v5-r05 |
| v5-r05.2 | Eingaben: γ_L = gegenseitiger Lorentz-Faktor von M und M̄ (v5-r01); K = ⅔ unter dem Tausch X als Lesart fest (H317, H322), Zwei in K = 2 aus dem HC (H311); Vorzeichen von δ_CP: H325 unter drei Setzungen, H125 im Dixon-Wörterbuch; Ω_M = β² nur heute (H323); drei Generationen (H339, H340) |
| v5-r05.3 | alle 27 Vorhersagezeilen unverändert (=); neu festgehalten, nicht registriert: sin δ_CP < 0 (258,49°) relativ zur Zeitrichtung des eigenen Zweigs (H325); außerhalb des Registers: Vermutung H333 (K_Down = ¾, K_Up = 8/9) |
| v5-r05.4 | jede Änderung mit Begründung; nur Beschreibungen, kein Wert |

## Geänderte Zeilen gegenüber v5.8.0

| Zeile | v5.8.0 | v5.9.0 (v5-r05) | Begründung |
|---|---|---|---|
| γ_L (H15, H96, H112) | Lesart im Register nicht genannt; Artikel 1.4.0: M gegen T | gegenseitiger Lorentz-Faktor von M und M̄ | Fehler der Benennung (v5-r01); kein Wert |
| Vorzeichen von sin δ_CP | vom Modell nicht festgelegt; S1 (H125) einzige Aussage | nicht festgelegt; H325 relativ zur Zeitrichtung unter drei Setzungen; H125 im Dixon-Wörterbuch | Modellfortschritt (H324–H326, v5-r03.2/3) |
| Ω_M = β² | Identifikation, heute | nur heute (Ausweg a), laufendes β nicht übernommen | Modellfortschritt (H319, H323) |
| K = ⅔ | Postulat J | Postulat J; unter X als Lesart fest; Zwei in K = 2 aus HC | Modellfortschritt (H311, H317, H322) |
| Zahl der Generationen | drei, implizit | drei; vierte widerlegt, steriles Singulett ohne Platz | Modellfortschritt (H339, H340) |
| alle Vorhersagezeilen | wie gedruckt | unverändert | — |

v5.9.0 bringt keine neue Vorhersage. Volle-Modell-Zeilen bleiben nicht blind und zählen nur gegen Daten nach v5.7.0.

Rundentext: `rounds/v5_r05_round.tex`, angehängt an `sources/research/parts/v5-research-layers.tex` (Label `sec:v5-r05-register`).
Maschinenprüfbare Kopie: `qam/recipes/data/register_v5_9_0.json` (Einträge und Abhängigkeitszeilen gleich v5.8.0). Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.
Guards unverändert, OP1–OP5, C5, C6/T2 offen.
