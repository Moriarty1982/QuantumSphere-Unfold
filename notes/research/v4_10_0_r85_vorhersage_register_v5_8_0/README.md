# v4.10.0-r85: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.8.0 (Stand 30.11.2026)

Register-Runde ohne Rechnung, Nachfolger des Registers von v5.7.0 (r80 mit Nachtrag r81.8, 29.11.2026, DOI 10.5281/zenodo.24648448).
r75 und r80/r81.8 bleiben sichtbar und unverändert; für Messungen vor der Veröffentlichung von v5.8.0 bleibt das Register von v5.7.0 der Test.
Zwischen v5.7.0 und v5.8.0 liegen die Runden r82, r83 und r84 (H281–H300). Keine von ihnen hat einen Vorhersagewert geändert.
Keine Messung nach dem 29.11.2026 benutzt, kein Wert verschoben. Kompakte Tabelle: `register_v5_8_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| r85.1 | Regel r80.1 unverändert; Nachfolge r75 → r80/r81.8 → r85 |
| r85.2 | Eingaben: φ gemessen (keine Streuung, keine Phasensumme legt φ fest; H290–H292, H294); SÂ gesetzt ⇔ Lage (N) der Generationen (r82.15; r84 ohne Grund, Strang angehalten); Orthonormalität numerisch Folge (r84.1); Bahn-Lesart der Generationen (r84.6/7); Achse von Konvention F per Konvention (r83.3, V1). Rapiditäts-Lesart ½ ln 3 bleibt keine Eingabe |
| r85.3 | alle Vorhersagezeilen von r80.3/r81.8 unverändert (=); Ablesungen von r82.2 (0,548959 von P, m_W 80,3421 GeV; 0,537511 von der Seite) festgehalten, nicht registriert |
| r85.4 | jede Änderung mit Begründung; nur Beschreibungen, kein Wert |

## Geänderte Zeilen gegenüber v5.7.0

| Zeile | v5.7.0 | v5.8.0 (r85) | Begründung |
|---|---|---|---|
| Vorzeichenbit SÂ | Setzung, nachträglich abgelesen | Setzung; gleichwertig mit Lage (N); kein Grund gefunden | Modellfortschritt (Umformulierung, r82.15, r84); kein Wert |
| Generationsrichtungen | Orthonormalität implizit | folgt numerisch aus der Prüfgleichung (600/600) | Modellfortschritt (r84.1); kein Beweis |
| Achse von Konvention F | offen (r70.2) | per Konvention b_S, Port V1 | Entscheidung des Autors (r83.3); keine Zahl |
| φ | gemessene Eingabe | gemessene Eingabe; vier Ursprünge ausgeschlossen | Modellfortschritt (r82.9–r82.12) |
| m_W, Alternativlesart | ½ ln 3, 80,3572 GeV auf u² = 0 und Spiegel-Lesart ½ | Wert unverändert; u² = 0 ohne Grund (fünf Umbenennungen); ½ = Gewicht des Spin-Lifts in G; r82.2-Ablesungen festgehalten | Modellfortschritt (r82.3–r82.7, r83.2(c)); keine Registerzeile |
| alle Vorhersagezeilen | wie gedruckt | unverändert | — |

v5.8.0 bringt keine neue Vorhersage. Volle-Modell-Zeilen bleiben nicht blind und zählen nur gegen Daten nach v5.7.0.

Rundentext: `rounds/v4100_r85_round.tex`, angehängt an `sources/research/parts/v4100-post-release-layers.tex` (Label `sec:v4100-r85-register`).
Maschinenprüfbare Kopie: `qam/recipes/data/register_v5_8_0.json`. Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.
Guards unverändert, OP1–OP5, C5, C6/T2 offen.
