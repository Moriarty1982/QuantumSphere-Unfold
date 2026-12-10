# v5-r78: Datiertes Register des Modellstands und seiner Vorhersagen für Version v5.13.0 (Stand 10.12.2026)

Register-Runde ohne Rechnung, Nachfolger des Registers von v5.12.0 (v5-r43, 7.12.2026, DOI 10.5281/zenodo.24949080).
r75, r80/r81.8, r85/r86.14, v5-r05, v5-r18, v5-r28 und v5-r43 bleiben sichtbar und unverändert; für Messungen vor der Veröffentlichung von v5.13.0 bleibt das Register von v5.12.0 der Test.
Zwischen v5.12.0 und v5.13.0 liegen die Runden v5-r44 bis v5-r77 (H530–H543 mit Erkundungen, Punkte 69–131; k-Kette k771–k813; unabhängige Gegenproben SymPy und Wolfram). **Keine von ihnen hat einen Vorhersagewert geändert; keine gedruckte Zahl wird berichtigt; jede Runde hat „Register v5.12.0 unverändert“ gebucht.**
Keine Messung nach dem 07.12.2026 benutzt, kein Wert verschoben. Kompakte Tabelle: `register_v5_13_0.md` (englisch).

| Teil | Inhalt |
|---|---|
| v5-r78.1 | Regel r80.1 unverändert; Nachfolge r75 → r80/r81.8 → r85/r86.14 → v5-r05 → v5-r18 → v5-r28 → v5-r43 → v5-r78 (achtes Register) |
| v5-r78.2 | Eingaben: alle Zeilen von v5-r43.2 unverändert übernommen, keine Beschreibung neu gefasst; Seed-Liste unverändert 6 Zahlen, 1 Bit (B4), 8 Setzungen; die OP1-Erkundungen (Tunnelweg, Topologie, Stelle, Bomben-Menü und -Waage, Zielfüllung) bleiben außerhalb der Eingaben |
| v5-r78.3 | alle 27 Vorhersagezeilen und alle Abhängigkeitszeilen unverändert; keine neue Zeile, keine zurückgezogene; neu festgehalten, nicht registriert: dreibeiniges ε* = 0.240736559995722 ohne dokumentierte Skala (k811), Stelle/Bomben-Menü/Zielfüllungs-Asymptotik (k771–k813) |
| v5-r78.4 | jede Änderung nur Beschreibung (Modellfortschritt) bzw. unabhängige Verifikation (SymPy 23/23 PASS, Wolfram 10/10 PASS, zwei Dokumentations-Berichtigungen ohne Registerberührung); keine Berichtigung einer Registerzeile |

## Geänderte Beschreibungen gegenüber v5.12.0

| Zeile oder Eingabe | v5.12.0 (v5-r43) | v5.13.0 (v5-r78) | Begründung |
|---|---|---|---|
| Runden v5-r44 bis v5-r61: Tunnelweg, Zeitpfeil, topologische Schließung, Bit- und Registrierungsrunden | nicht kodiert | Erkundungen (e8 als Tunnelweg H530–H534, Wahlregel und Zeitpfeil H535–H538, π-Sprung-Topologie k776–k784, das Bit H540, H542, H543 in v5-r66 berichtigt); kein Wert, keine Zeile | Modellfortschritt (v5-r44 bis v5-r61) |
| Runden v5-r60 bis v5-r77: Stelle, Bomben-Menü und -Waage, Zielfüllung | nicht kodiert | Erkundungen k771–k813 (kein Gleichgewicht aus der Minimalkonstruktion k771–k775, Bomben-Menü k805 und Waage k806 ohne Pinning, ε* = 0.240736559995722 ohne dokumentierte Skala k811, asymptotische Rate 1 − g_n ≈ 1.010408·n^(−0.9332) mit ill-defined Rate k813); kein Wert, OP1 offen | Modellfortschritt (v5-r60 bis v5-r76) |
| Unabhängige Verifikation der Maschinenkonstanten (SymPy, Wolfram) | nicht kodiert | SymPy 23/23 PASS (k807) und 49/55 (k808; die sechs übrigen sind die exakten Werte gegen die dokumentierten Sampling-Werte) und Wolfram 36/36 PASS (check1–check5) bestätigen die dokumentierten Konstanten; zwei Berichtigungen der Skript-Dokumentation (Gate-Lektüre, P5-Zuordnung) berühren keine Registerzeile | Verifikation, keine Modelländerung (v5-r70, v5-r71, v5-r77) |
| Seed-Liste | 6 Zahlen, 1 Bit, 8 Setzungen | unverändert | — |
| alle Vorhersagezeilen, alle Abhängigkeitszeilen | wie gedruckt | unverändert | — |

v5.13.0 bringt keine neue Vorhersage und keine Berichtigung. Volle-Modell-Zeilen bleiben nicht blind und zählen nur gegen Daten nach v5.7.0.
Rundentext: `rounds/v5_r78_round.tex`, angehängt an `sources/research/parts/v5-research-layers.tex` (Label `sec:v5-r78-register`).
Maschinenprüfbare Kopie: `qam/recipes/data/register_v5_13_0.json` (27 Einträge und alle Abhängigkeitszeilen gleich v5.12.0, model_state zeilenweise gleich). Keine Rechnung, kein Qiskit, kein HDL/MMA-Vergleich.
Guards unverändert, OP1–OP5, C5, C6/T2 offen.
