# v5-r26: S9 nach der Streichung von B2, Ein-Feld-Zeile H176, Berichtigungen zu H458 und zum Register-Quadranten (H468, H469)

Runde ohne eigene Rechnung. Festgehalten werden zwei Tests vom 05.12.2026, jeder mit Vorab-Notiz vor der Rechnung (H468 Commit 671de28a, H469 Commit b6be2689; Merges #739 f2366d39, #740 6ae50eab), die Entscheidung des Autors (Karte „Ja, S9 mit Vermerk streichen“; Merge #741 d3201461) und zwei Berichtigungen. Register v5.9.0 und v5.10.0 unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (S9 gestrichen). Rundentext: `rounds/v5_r26_round.tex` (Label `sec:v5-r26-s9-bridge`, Theoremlets v5-r26.1 und v5-r26.2).

Ordner der Tests: `notes/research/hilbert_shift_felder_2026_11_24/<ordner>/` (je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe). Maßgeblich ist je Ergebnis-Notiz der Abschnitt „## Urteil“.

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r26.1 | H468 (k698) | `s9_doppelzaehlung_h468` | sin δ_CP = −0,97989 (258,49°) aus S6, S8, B4 ohne S9 (Rest 2·10⁻¹⁵ Python/Wolfram); S9 hat keine zweite Rolle; Zeile H176 nur mit übertragener S8-Ablesung | trägt teilweise |
| r26.2 | H469 (k699) | `h176_vorzeichen_h469` | Ein-Feld-Form keine Stellung des vollen Modells (1/6 außerhalb der Ebene, a = −39,23°, Rest 0,4387); Vorzeichen nur mit übertragener S8-Ablesung; Zeile = abgelöster Fit-Kandidat (k373) | widerlegt |

Kern:
- Entscheidung des Autors 05.12.2026: S9 gestrichen (Doppelzählung zu B4); S9 bleibt Brückenaussage zur Quarkseite (J_CKM > 0, gemessen > 0, nicht blind); Vermerk: Ein-Feld-Zeile H176 vorzeichenoffen.
- Berichtigung zu H458: Etikett „Zweig sin δ < 0 von H125“ gilt nur in Konvention F von k688; in der Ketten-Konvention ist dieselbe Konfiguration der Partner (sin δ = +0,97989).
- Berichtigung: Quadrant „≈ 282°“ im Register v5.10.0 ist falsch (Modellwert 257,71°); Register selbst nicht geändert.

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r27.
