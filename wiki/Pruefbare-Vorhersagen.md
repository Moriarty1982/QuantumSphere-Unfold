# Prüfbare Vorhersagen nach Experiment

**Register vom 26.12.2026** · [Quantum Sphaera Companion v5.17.0](https://doi.org/10.5281/zenodo.25666594) · [27 Vorhersagen mit Abhängigkeiten](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/v5.17.0/qam/recipes/data/register_v5_16_0.json)

Runde v5-r136 untersucht zwei Sonden am Heisenberg-Kompensator. Die mittlere Kontaktstärke bei gleichverteilter Phase beträgt die Hälfte des Spitzenwerts. Daraus folgt keine feste Restkohärenz. Das Register v5-r137 übernimmt alle 27 Vorhersagen und ihre Abhängigkeiten aus v5-r135. Die sechs Zahlen, ein Bit und acht Setzungen bleiben unverändert. OP1 bis OP5, C5 und C6/T2 bleiben offen.

**Stand:** 04.12.2026. Diese Seite ordnet die offenen, festgeschriebenen Vorhersagen nach den Experimenten, die sie prüfen. Die verbindlichen Kriterien
stehen in den Vorab-Notizen und auf [Vorhersagen und Tests](Vorhersagen-und-Tests). Die Empfindlichkeiten der Experimente sind **Richtwerte aus der
Literatur** (Planungsangaben der Kollaborationen), im Repo nicht nachgerechnet. Ehrlicher Status: OP1 bis OP5 bleiben offen. φ = 0,0396 ist eine gemessene
Eingabe, die Vorhersagen hängen an den Setzungen der jeweiligen Notiz (K = ⅔, Brannen-Form H99 und andere). Das Zweigvorzeichen gilt seit Runde r76 als Folge von √m ≥ 0 und N̂ reell (Autor, 28.11.2026, 22:37) und nicht mehr als eigene Setzung; kein vorhergesagter Wert ändert sich.

**Verbindliches Register:** Companion-Runde v4.10.0-r80 mit Nachtrag r81.8 (Stand 29.11.2026, gilt für Version v5.7.0, veröffentlicht am 29.11.2026, DOI 10.5281/zenodo.24648448). Das Register r75 (Stand 28.11.2026, Version v5.6.0, DOI 10.5281/zenodo.24632437) bleibt sichtbar und ist für Messungen, die vor dem 29.11.2026 erschienen, der Test. Regel des Autors: Jede öffentliche Version hält ihre Vorhersagen datiert fest; Korrekturen nur in einer neuen Version mit Begründung, nie Nachjustieren nach einer Messung; als Test zählt die vor der Messung festgeschriebene Version.

**Änderungen r75 → r80:** (1) Strukturlesart sin²θ₁₂ nur noch Minimalwert 0,3195 mit K₂ allein (0,3198 mit Stärke tan φ); der „Boden“ 0,3155 und die θ₁₂–CP-Korrelation aus H208 sind **zurückgezogen** (Grund: Fehler, H208 hatte nur Einzelrichtungen und Paare abgesucht; Korrektur in r77.1a durch H246). (2) **Neu, volles Mischungsmodell** (Grund: Modellfortschritt, θ₁₂-Strang H254–H269, r77/r78): sin²θ₁₂ = 0,30405, sin²θ₁₃ = 0,02180 (jetzt Vorhersage, keine Eingabe mehr), sin²θ₂₃ = 0,49449, |δ_CP| = 101,5° (Vorzeichen vom Modell nicht festgelegt; mit H125 ≈ 258,5°). Gesetzt: Ebene G_anti, Wörterbuch Kopie↔Kante, „Kopie = Generation“, Kopien-Anteil 2/3; das Vorzeichenbit ist offen und von heutigen θ₁₃-Daten gewählt. Diese Zeilen sind **nicht blind** und zählen nur gegen Daten nach v5.7.0. Kriterium: Abweichung > 3σ (in r80 festgelegt). Alle übrigen Zeilen, auch H227, unverändert.

**Nachtrag r81 (29.11.2026, vor der Veröffentlichung von v5.7.0):** (3) Das Vorzeichenbit ist jetzt die benannte **Setzung SÂ** (das nach wachsendem Überlapp geordnete Produkt der drei Kopien-Anteile steht gleichgerichtet zum Kern, Â = +1). Grund: Modellfortschritt (H272: Spektrum blind, kein Spiegel der Feldgleichung, eine einzige Invariante) und Entscheidung des Autors. Der Wert ist **gesetzt und nachträglich** an den Daten abgelesen; messbare Form |U_e1|² = 0,68078 (anderer Zweig 0,64902), kein eigener Test. Kein Wert ändert sich. (4) **m_W bleibt beim Zählpostulat** (80,3615 ± 0,0018 GeV). Die Rapiditätslesart β = artanh ½ = ½ ln 3 (m_W = 80,3572 GeV, 4,3 MeV darunter) ist nur als Alternativlesart festgehalten, nicht registriert: H271, H275 und H276 tragen teilweise, die Lesart braucht die Setzungen u² = 0 an der Wand zu M (eine Wand ohne Rückweg, für die H277 im Bestand keinen Grund findet und die auch der Kopienwechsel-Erzeuger G nicht erzwingt, H278, und die eine gekräuselte Wand nur bei der gesetzten Drehrate K = 2 gibt, H280) und Spiegel-Lesart ½.

**Schicht r82 (29.11.2026, nach der Veröffentlichung von v5.7.0):** keine Änderung am Register, keine Zeile und kein Wert bewegt sich. Festgehalten ist nur eine Lesart der Setzung SÂ: Unter den Voraussetzungen „Ströme sind Kommutatoren der Generationsfelder“ und „ℂ-lineares Wörterbuch“ ist s = +1 gleichbedeutend mit „die Generationen stehen nicht auf einer Geraden“ (H293, H295). Die Lage ist gesetzt und an denselben Daten abgelesen; sie zählt nicht als bestandene Vorhersage.

**Register v5.14.0 (Runde v5-r113, Stand 15.12.2026, veröffentlicht am 15.12.2026 mit Companion v5.14.0, DOI 10.5281/zenodo.25220578):** Alle 27 Zeilen und alle Abhängigkeitszeilen von v5.13.0 bleiben unverändert; keine Zeile kommt dazu, keine fällt weg, keine wird berichtigt. Der in v5-r83 angekündigte Setzungstausch Z4 (λ = 1/√2) ist nach Entscheidung des Autors vom 15.12.2026 nicht angewandt, Z4 bleibt ⅔; die Werte mit 1/√2 sind nur aufgezeichnet, nicht registriert. Seed-Liste 6 Zahlen, 1 Bit, 8 Setzungen. Das Register v5.13.0 (veröffentlicht 11.12.2026, DOI 10.5281/zenodo.25072237) bleibt der Test für Messungen vor der Veröffentlichung von v5.14.0 (15.12.2026). [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r113_vorhersage_register_v5_14_0/README.md), [Release-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/release/v5.14.0/README.md).

**Register v5.13.0 (Runde v5-r78, Stand 10.12.2026, veröffentlicht am 11.12.2026 mit Companion v5.13.0, DOI 10.5281/zenodo.25072237):** Alle 27 Zeilen und alle Abhängigkeitszeilen von v5.12.0 bleiben unverändert; keine Zeile kommt dazu, keine fällt weg, keine wird berichtigt, keine Eingabenbeschreibung wird neu gefasst. Die Runden v5-r44 bis v5-r77 (H530–H543 mit den Erkundungen, Punkte 69–131, k-Kette k771–k813, unabhängige Gegenproben in SymPy und Wolfram) haben keinen Vorhersagewert geändert; festgehalten, aber nicht registriert: die drei Beine von ε* = 0.240736559995722 (k811, keine dokumentierte Skala) und die Stellen-, Bomben- und Zielfüllungs-Erkundungen (k771–k813). Keine Messung nach dem 07.12.2026 benutzt. Das Register v5.12.0 (veröffentlicht 7.12.2026, DOI 10.5281/zenodo.24949080) bleibt der Test für Messungen vor der Veröffentlichung von v5.13.0 (11.12.2026). [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r78_vorhersage_register_v5_13_0/README.md), [Release-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/release/v5.13.0/README.md).

**Register v5.12.0 (Runde v5-r43, Stand 07.12.2026, veröffentlicht 7.12.2026, DOI [10.5281/zenodo.24949080](https://doi.org/10.5281/zenodo.24949080)):** Alle 27 Zeilen und alle Abhängigkeitszeilen von v5.11.0 bleiben unverändert; keine Zeile kommt dazu, keine fällt weg, keine wird berichtigt. Nur Beschreibungen der Eingaben sind nachgezogen (Modellfortschritt): Wortlaut von Z1 und Zählregel S2 (H518–H523, H528), ½ ln 3 als Alternativlesart (H491–H496), „nur Ströme“ (H497–H511), OP5-Erkundung ohne Wert. Keine Messung nach dem 05.12.2026 benutzt. Das Register v5.11.0 bleibt der Test für Messungen vor der Veröffentlichung von v5.12.0. [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r43_vorhersage_register_v5_12_0/README.md), [Release-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/release/v5.12.0/README.md).

**Register v5.11.0 (Runde v5-r28, veröffentlicht 5.12.2026, DOI [10.5281/zenodo.24867351](https://doi.org/10.5281/zenodo.24867351)):** 26 von 27 Zeilen und alle Abhängigkeitszeilen von v5.10.0 bleiben unverändert; keine Zeile kommt dazu, keine fällt weg. **Eine gedruckte Zahl wird berichtigt (Grund: Fehler):** Die Zeile zum Vorzeichen von sin δ_CP (H125) nannte zusammen mit H176 „etwa 282°“; das war der Arkussinus-Quadrant 360° − 77,7°, der Modellwert der Ein-Feld-Form ist 257,71°, die Zeile lautet jetzt „etwa 258°“ (sin δ < 0, Kriterium und Datum unverändert; H469, Korrektur C-v5r26-quadrant). Sonst nur Beschreibungen (Modellfortschritt): Seed-Liste 6 Zahlen, 1 Bit (B4), 8 Setzungen; das Vorzeichen von δ_CP im vollen Modell (−0,97989; 258,49°) folgt aus S6, S8, B4, rückwärts geprüft, nicht blind; Zählregel als Gewicht der Kern-Moden (H471–H476). Das Register v5.10.0 bleibt der Test für Messungen vor der Veröffentlichung von v5.11.0. [Notizen](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r28_vorhersage_register_v5_11_0/README.md), [Release-Notiz](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/release/v5.11.0/README.md).

**Register v5.10.0 (Runde v5-r18, veröffentlicht 4.12.2026, DOI [10.5281/zenodo.24830837](https://doi.org/10.5281/zenodo.24830837)):** Das Register übernimmt **alle 27 Zeilen von v5.9.0 unverändert**, auch alle Abhängigkeitszeilen; keine Zeile kommt dazu, keine fällt weg, kein Wert bewegt sich. Geändert sind nur Beschreibungen mit Begründung (Modellfortschritt): Die normale Massenordnung ist keine eigene Wahl, sie folgt aus K = ⅔, φ, den Bäumen mit Versatz und N̂ reell (H357); Seed-Liste als Buchführung; Zählregel, K = ⅔, N̂ reell, Lage (N), Vorzeichen von δ_CP und Ladungsachse e₈ mit den Befunden aus v5-r06 bis v5-r17. Bis zur Veröffentlichung von v5.10.0 bleibt das Register v5.9.0 der Test ([Tabelle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r18_vorhersage_register_v5_10_0/register_v5_10_0.md)).

**Register v5.9.0 (Runde v5-r05, veröffentlicht 2.12.2026, DOI 10.5281/zenodo.24749833):** Das Register übernimmt **alle 27 Zeilen von v5.8.0 unverändert**, auch alle Abhängigkeitszeilen; keine Zeile kommt dazu, keine fällt weg, kein Wert bewegt sich. Geändert sind nur Beschreibungen der Eingaben: γ_L als gegenseitiger Lorentz-Faktor von M und M̄ (Grund: Fehler der Benennung, v5-r01); Vorzeichen von δ_CP nach H325, Ω_M = β² nur heute, K = ⅔ unter dem Tausch, drei Generationen (Grund: Modellfortschritt). Festgehalten, nicht registriert: sin δ_CP < 0 (258,49°) relativ zur Zeitrichtung des eigenen Zweigs (H325, drei Setzungen). Die Vermutung H333 (K_Down = ¾, K_Up = 8/9) steht nicht im Register. Bis zur Veröffentlichung von v5.9.0 bleibt v5.8.0 der Test. [Runde v5-r05](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r05_vorhersage_register_v5_9_0/README.md)

**Register v5.8.0 (Runde r85, Stand 30.11.2026; veröffentlicht mit Companion v5.8.0, DOI [10.5281/zenodo.24685167](https://doi.org/10.5281/zenodo.24685167)):** Das Register der nächsten Version übernimmt **alle Zeilen von v5.7.0 unverändert**; keine Zeile kommt dazu, keine fällt weg, kein Wert bewegt sich. Geändert sind nur Beschreibungen der Eingaben (Grund: Modellfortschritt, Umformulierung): SÂ ist gleichwertig zur Lage „keine Gerade“ der Generationen und bleibt gesetzt; die Orthonormalität der Generationsrichtungen folgt numerisch; die Achse von Konvention F ist Konvention; φ bleibt gemessen. Die Ablesungen aus H282 (von P β = 0,548959, m_W = 80,3421 GeV; von einer Seite 0,537511) sind festgehalten, nicht registriert. Nachtrag r86.14 (H301–H310, k525–k527): wieder keine Zeile geändert; m_H = √γ_L·m_Z = 124,52 GeV, β aus k527, χ² = 9,14 (H308) und die Frame-Planck-Längen (H304) sind festgehalten, nicht registriert. Als Test zählt ab jetzt v5.8.0 (veröffentlicht am 30.11.2026); für Messungen davor bleibt v5.7.0 maßgeblich. [Runde r85](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_r85_vorhersage_register_v5_8_0/README.md)

**Schicht v5-r24 (05.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H455–H459 betreffen Lesarten hinter B4 (Sektor-Transport, S8 im Re-Sektor, Strom oder Feld, Feld-Lesart t = 2 gegen die gemessene Mischung, Bahn gegen Spiegel); t = 0 ist rückwärts bestimmt, keine Herleitung und keine neue Vorhersage. Die Seed-Liste bleibt bei 6 Zahlen, 1 Bit, 9 Setzungen; OP4 bleibt offen.

**Schicht v5-r25 (05.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H460–H467 betreffen die relative Orientierung von Re- und Im-Sektor hinter B4 (Drehrichtung in ψ, Hand von G, Kopplung W, Energiezweig, Wörterbuch, positive Energie, Auswahlregel, Überlapp-Energie); keine Vorhersage, kein Test gegen Messdaten. Die Seed-Liste bleibt bei 6 Zahlen, 1 Bit, 9 Setzungen; OP4 bleibt offen.

**Schicht v5-r27 (05.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H470–H477 betreffen die Zählregel S2 (β_sym), den Koide-Wert Z2, S11/B4 sowie Zeitpfeil und Generationen; keine neue Vorhersage, keine Zahl verschoben. Die Seed-Liste bleibt bei 6 Zahlen, 1 Bit, 8 Setzungen; OP1 und OP3 bleiben offen.

**Schicht v5-r29 (06.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). Die Tests H478–H490 betreffen die Setzungen Z2, C1 und u² = 0, die Zählregel S2 (β_sym; ½ ln 3 nur als Alternativlesart, nicht blind, H271), S6 in der Spiegel-Lesart und die Einbahn-Wand; keine neue Vorhersage, keine Zahl verschoben. Die Seed-Liste bleibt bei 6 Zahlen, 1 Bit, 8 Setzungen; OP1 bleibt offen.

**Schicht v5-r30 (06.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). Die Tests H491–H496 betreffen die Trennung von Zählpostulat und Alternativlesart ½ ln 3 (nur m_W trennt, 4,318 MeV, nicht blind, H271), die Tau-Beziehung H102 ohne Zählung, den Abstand der Lepton-Phase zu 2/9 und ρ im vollen Modell; keine neue Vorhersage, keine Zahl verschoben (die gedruckte Zahl der Zeile H9 liegt innerhalb ihrer Unsicherheit, eingefroren). Die Seed-Liste bleibt bei 6 Zahlen, 1 Bit, 8 Setzungen; OP1 bleibt offen.

**Schicht v5-r31 (06.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). Die Tests H497–H502 betreffen die Begründung von Z2 für die volle Massenmatrix der geladenen Leptonen, die Störung P als Drehung von C, ihren Erzeuger, die additive Kopplung, die Wahl „nur Ströme“ aus drei Geraden und die Zeitumkehr der Kopplung (H497 und H500 und H502 widerlegt, H498, H499 und H501 tragen teilweise); keine neue Vorhersage, keine Zahl verschoben (die Mischung der Drehungsform liegt höchstens 0,048σ vom Register, das Register bleibt eingefroren). Die Seed-Liste bleibt bei 6 Zahlen, 1 Bit, 8 Setzungen; OP1, OP3 und OP4 bleiben offen.

**Schicht v5-r32 (06.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). Die Tests H503–H511 betreffen die Wahl „nur Ströme“ (Verschiebung der Sektoren, gemeinsamer Rahmen, Kanten-Wörterbuch H263, Produkte der Generationsfelder, Feldgleichung, Strom-Strom-Wirkung, Hintergrund und Kern-Gleichung); H506, H509 und H511 widerlegt, H503, H504 (mit Nachtrag), H505, H507, H508 und H510 tragen teilweise; keine neue Vorhersage, keine Zahl verschoben. Die Seed-Liste bleibt bei 6 Zahlen, 1 Bit, 8 Setzungen („nur Ströme“ ohne eigenen Eintrag); OP1, OP3 und OP4 bleiben offen.

**Schicht v5-r33 (06.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). Die Punkte 39–45 und die Tests H512–H514 betreffen das OP5-Vergleichsmodell im Sonden-Raum (Zeitmatrix T als Kopplung, Kern-Sonde als dritte Mode, e₈ als übernehmende Kern-Sonde); keine neue Vorhersage, kein Wert für Λ.

**Schicht v5-r34 (06.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). H515 und H516 sind widerlegt, Punkt 48 ist eine Erkundung; keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r35 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). H518 bis H522 sind widerlegt (H519 und H522 nur Umbenennungen); keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r36 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). H517 ist widerlegt; die Punkte 49, 50, 52, 53 sind Erkundungen (λ-Fenster der Kern-Sonde, Nullteiler-Kreise); keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r37 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). H523 und H525 sind widerlegt; k754 ist eine Erkundung (Zufallscheck zu μ ≈ ¾, nicht blind, kein Urteil); keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r38 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). H524 und H526 sind widerlegt, Punkt 55 ist eine Erkundung (Zeitumkehr des Nullteiler-Umlaufs, Drehungen durch die Zeit); keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r39 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). H527 trägt (Drehung durch die Zeit aus sechs Nullteiler-Vierteldrehungen, innere Mathematik), Punkte 57 und 58 sind Erkundungen (ω-Fenster und Frequenzformel im OP5-Lauf); keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r40 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). Die Punkte 60 bis 63 sind Erkundungen ohne Vorab-Notiz (Struktur des Nullteiler-Wortes, Kern-Ebene, W₈ als Konjugat der Länge 18 mit Berichtigung der Einordnungen in Punkt 61 und 62); keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r41 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0 noch v5.11.0). H529 (W_k als Takt im OP5-Lauf, trägt teilweise, Δ = π/2 gesetzt) ist ein Test mit Vorab-Notiz an der inneren Rechnung des OP5-Vergleichslaufs, keine Vorhersage über Messdaten; die Punkte 65 und 66 sind Erkundungen ohne Vorab-Notiz (Regel der t₀-Stufen, Symmetrie der Zeitmatrix); keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r44 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0 noch v5.12.0). H530 bis H534 (Wahlregeln und Zeitpfeil im OP5-Sonden-Lauf: H530 trägt nach Vorab-Regel mit Einschränkungen, H531 trägt, H532 und H533 widerlegt, H534 trägt) sind Tests mit Vorab-Notiz an der inneren Rechnung des OP5-Vergleichslaufs, keine Vorhersagen über Messdaten; die Punkte 69 und 70 sind Erkundungen ohne Vorab-Notiz; Wahlregel und Δ sind gesetzt; keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r45 (07.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0 noch v5.12.0). H535 (trägt teilweise) und H536 (trägt) sind Tests mit Vorab-Notiz an der inneren Rechnung des OP5-Vergleichslaufs (gezielte Drehung in den Kegel m > 0), keine Vorhersagen über Messdaten; die Punkte 76, 77 und 78 sind Erkundungen ohne Vorab-Notiz; Wahlregel, Δ und Erzeuger sind gesetzt; keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r46 (08.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0 noch v5.12.0). H537 (trägt teilweise) ist ein Test mit Vorab-Notiz an der inneren Rechnung des OP5-Vergleichslaufs (Richtung des zweiten Takts), keine Vorhersage über Messdaten; die Punkte 81 bis 88 sind Erkundungen ohne Vorab-Notiz; Wahlregel, Δ, Erzeuger, Richtung und der Ansatz a³ = λJ/t sind gesetzt; keine neue Vorhersage, Seed-Liste gleich.

**Schicht v5-r79 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H545 bis H552 sind Tests mit Vorab-Notiz an der Wandkette hinter β (Operator D₋ auf der Wand, Wand-Bit gegen relative Orientierung, Blattvertauschung und Kern, Ganzzahligkeit der Ringrate, Auswahl k = 4, Drehsinn, Zustandswirkung der Monodromie, Rate der Rang-1-Bedingung), keine Vorhersagen über Messdaten; k = 4 und der Drehsinn bleiben vom m_W-Fenster gewählt (rückwärts bestimmt, nicht blind); Berichtigung zu k795 (Zirkularität von w = K·r/2) und Präzisierungen zu H547, H548, H549 betreffen die Wandkette, keine Registerzeile; keine neue Vorhersage, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r80 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H553 bis H557 sind Tests mit Vorab-Notiz an der Wandkette und an der Feldgleichung D_θ (Kern-Kanal des Ring-Operators, Bindung der Raten, lichtartige Richtung, die zwei „2“ längs und quer zur Tiefe, Reihenfolge-Lesart des Drehsinn-Bits), keine Vorhersagen über Messdaten; k = 4 und der Drehsinn bleiben vom m_W-Fenster gewählt (rückwärts bestimmt, nicht blind); H553 ist nur umbenannt, H554, H555 und H557 sind widerlegt, H556 trägt teilweise; keine neue Vorhersage, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r81 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H558 bis H560 sind Tests mit Vorab-Notiz an der Wandkette, an der Feldgleichung D_θ und an der Stelle (Tiefe als dritte Querrichtung, die Stelle am H74-Deckel als Wand u² = 0, Wörterbuch Kette ↔ Stelle), keine Vorhersagen über Messdaten; η bleibt ungebaut (H543 offen), k = 4 und der Drehsinn bleiben vom m_W-Fenster gewählt (rückwärts bestimmt, nicht blind); H558 und H560 sind nur umbenannt, H559 trägt teilweise; keine neue Vorhersage, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r82 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H561 bis H566 sind Tests mit Vorab-Notiz an der Wandkette, an der Feldgleichung D_θ, an der Stelle, am Band und am Weil–Deligne-Paar (Wandprofil, ein Potential am Summenfeld, ein Band mit einem Kopf, Weil–Deligne-Anbindung, das Band rückwärts, Kopien als zahme Trägheit), keine Vorhersagen über Messdaten; η bleibt ungebaut (H543 offen), k = 4 und der Drehsinn bleiben vom m_W-Fenster gewählt (rückwärts bestimmt, nicht blind); die in H565 gefundene Zahl x = n/2 + ¼ ist rückwärts bestimmt und keine Vorhersage; H561, H562, H563 und H565 tragen teilweise, H564 ist nur umbenannt, H566 widerlegt; keine neue Vorhersage, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r84 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H567 und H568 sind Tests mit Vorab-Notiz an der Wand und am Band, keine Vorhersagen über Messdaten. H567 ist nur umbenannt (Viertelzelle = Wahl des Wörterbuchs, B liest die Monodromie, die Kopplung „OP2 und OP3 eine Bedingung“ gilt im Bestand nicht), H568 ist widerlegt (eine zweite freie Zahl am Band ist nur ein Fitparameter, alles Gefundene rückwärts bestimmt); die Zahl x = n/2 + ¼ aus H565 und die zwei Lösungen aus H568 sind rückwärts bestimmt und keine Vorhersagen; k = 4 und der Drehsinn bleiben vom m_W-Fenster gewählt, η bleibt ungebaut (H543 offen). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r85 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H570, H571 und H574 sind Tests mit Vorab-Notiz am Heisenberg-Kompensator und an den Kopienschritten, k841 und k842 Erkundungen ohne Urteil; keine Vorhersagen über Messdaten. H570 trägt teilweise (Kompensator als Mittelung über die Klein-Gruppe, Abschluss am Strahl des Zustands gibt ±45° auf dem Kern; D1 bis D3 gesetzt, Z2 auf D2 umgeschrieben, nicht hergeleitet), H571 trägt teilweise nach Wortlaut (der Kopienschritt mit L8 allein bleibt gesetzt, der Bestand hat nur Kernladung c = −3 und c = 0), H574 ist nur umbenannt (R8 und L8 allein lassen eine Trägheit zu, wählen aber weder q noch die Ordnung). Die Biegungen aus k842 enthalten am gemessenen δ die Phase φ und sind rückwärts bestimmt, keine Vorhersagen. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r86 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H572 und H573 sind Tests mit Vorab-Notiz am Band der Wandkette (Spirale mit mehreren Köpfen, mitwachsender Automat); keine Vorhersagen über Messdaten. H572 ist für k nur umbenannt und für den Drehsinn negativ (die Köpfe im Winkelabstand trennen s nie von k; k = 4 nur als Setzung „vier Köpfe“), H573 trägt teilweise nach Wortlaut der Vorab-Regel und ist für OP1 negativ (die Maschine lebt auf der Spirale, sieht die Kette aber nicht; weder k = 4 noch der Drehsinn werden ausgezeichnet). Nichts rückwärts bestimmt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r88 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H575 und H577 sind Tests mit Vorab-Notiz im Strang Z2 (Wörterbuch der Kern-Achse D1 gegen DW; Wörterbuch auf Kern und Richtungen); keine Vorhersagen über Messdaten. Beide nur umbenannt: D1 gegen DW ist die Wahl J_B gegen G auf der Wand, C trennt nicht; das 16-dimensionale Wörterbuch kennt drei Kern-Typen (Spiegel/Dreh/singulär), keine Bestandsaussage wählt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Z2 bleibt gesetzt, Register v5.13.0 unverändert.

**Schicht v5-r87 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H576 ist ein Test mit Vorab-Notiz im Strang Z2 (Marken der Kernwörter gegen die Kopien-ℤ₃); keine Vorhersage über Messdaten. H576 ist widerlegt: die Marken 0°, 60°, 120° sind keine Bahn der Kopien-ℤ₃ (Kopien-Operationen lassen alle 414 Kernwörter in ihrer Klasse; die Marken sind die Differenz a − b mod 3), die Zuordnung Bein ↔ Marke und der Schritt der Kernachse bleiben gesetzt. Nichts rückwärts bestimmt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r89 (11.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H579 und H580 sind Tests mit Vorab-Notiz im Strang Z2 (HC-Messung, Zeitumkehr auf der Wand); keine Vorhersagen über Messdaten. H579 trägt teilweise nach der Vorab-Regel, in der Sache ist D2 nur umbenannt (D2 ist die Aussage „die nicht selektive HC-Messung stört den Zustand nicht“; das Wörterbuch der Zustände und der Kanal J_B bleiben gesetzt). H580 ist nur umbenannt („C als Blattwechsel“ gegen „C kehrt den Drehsinn um“ ist die Wahl des Wörterbuchs; Art M oder Art U). Nichts rückwärts bestimmt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r90 (12.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H581 ist ein Test mit Vorab-Notiz im Strang Z2 (Zeitumkehr C auf der Wand, Urbild der Kräuselung); keine Vorhersagen über Messdaten. H581 ist nur umbenannt und eine Doppelung zu H580: „C ist die Monodromie“ (Ad(i), V_i) gegen „C kehrt den Drehsinn um“ (Ad(k), V_k) ist die Wahl, ob C oder C·J_L die Zeitumkehr der Wand heißt, bzw. aus welcher Hälfte (a = 1…7 oder 9…15) die Kräuselung ihr Urbild nimmt; der Bestand wählt nicht. Nichts rückwärts bestimmt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r91 (12.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H582 ist ein Test mit Vorab-Notiz im Strang Z2 (trägt der komplexe Kern die vier Frames, Höhen-Wörterbuch Kern-Dublett ↔ Feld-Dublett); keine Vorhersagen über Messdaten. Das Höhen-Wörterbuch ist mit dem Bestand verträglich (Höhen und die Wirkungen von J_B, Dualitätsdrehung und Zeitumkehr exakt und nicht blind); der Schub bleibt die gesetzte Maske r66.2(b) mit der gesetzten Entphasung r66.4(b); Z2 bleibt eigenes Bit neben der Meridian-Lesart (k852c). Nichts rückwärts bestimmt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r92 (12.12.2026):** keine Änderung am Register (weder v5.9.0, v5.10.0, v5.11.0, v5.12.0 noch v5.13.0). H583 ist ein Test mit Vorab-Notiz im Strang Z2 (kann die Meridian-Lesart den Schub als Drehung deuten); keine Vorhersagen über Messdaten. Der Schub bleibt die gesetzte Maske r66.2(b) mit der gesetzten Entphasung r66.4(b); nur b_3-Drehungen existieren im Bestand auf V, der Schub braucht eine b_S-Drehung; Z2 bleibt eigenes Bit neben der Meridian-Lesart. Nichts rückwärts bestimmt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Schicht v5-r26 (05.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H468 und H469 betreffen das Vorzeichen von sin δ_CP ohne S9 und die Ein-Feld-Zeile H176; Berichtigung: der Quadrant „≈ 282°“ der Registerzeile ist im Modell 257,71° (Register eingefroren, Zeile „full model“ nicht betroffen). Keine neue Vorhersage. Die Seed-Liste steht nach Streichung von S9 bei 6 Zahlen, 1 Bit, 8 Setzungen; OP4 bleibt offen.

**Schicht v5-r23 (05.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H452–H454 betreffen die Lesart C1, die Re-Klasse j und die Zuordnung Generation → Kopie; Z5 (a₀ = 30°) wird als Bit B4 geführt (diskrete Wahl t ∈ ℤ₃, kein Test), es entsteht keine neue Vorhersage. Die Seed-Liste steht bei 6 Zahlen, 1 Bit, 9 Setzungen; OP4 bleibt offen.

**Schicht v5-r22 (05.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H450 und H451 betreffen die Ebene der θ₁₂-Störung und die Versatz-Lesart der Kopplung (Kopplung an Δo statt Kraft, Knotenkopie oder ganzes o); das Bit B1 ist aus der Seed-Liste gestrichen (Doppelzählung zu Z5, Folgerung aus Z5, Z4, S3), es entsteht keine neue Vorhersage. Die Seed-Liste steht bei 7 Zahlen, 0 Bits, 9 Setzungen; OP4 bleibt offen.

**Schicht v5-r21 (05.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H446 bis H449 betreffen die Reihenfolge der Re-Phasen und das Vorzeichen von δ_CP; das Bit B2 ist aus der Seed-Liste gestrichen (Folgerung aus S6, S8, Z5/H263 mit Prüfgleichung im Re-Sektor und Lesart C1, rückwärts geprüft, nicht blind), es entsteht keine neue Vorhersage. Die Seed-Liste steht bei 7 Zahlen, 1 Bit, 9 Setzungen; OP4 bleibt offen.

**Schicht v5-r20 (04.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H441 bis H445 betreffen das Leck M↔T auf Spinor-Ebene: chirale Drehung = Dualitätsdrehung, Masse = Sprungamplitude eines Chiralitätssprungs, die Ladung sieht den Sprung nicht, die Dipol-Bindung ist abstoßend (∝ r⁻⁶); es folgt keine anziehende Leck-Kraft und keine neue Vorhersage. Die Seed-Liste bleibt bei 7 Zahlen, 2 Bits, 9 Setzungen; OP5 bleibt offen (r56).

**Schicht v5-r19 (04.12.2026):** keine Änderung am Register (weder v5.9.0 noch v5.10.0). Die Tests H421 bis H440 betreffen den vierten Bereich, das Bit B2 und das Energie-Leck M↔T. Das Vorzeichen von sin δ_CP ist an B2 gebunden: B2 = R∘K, die Z₃-Klasse des geladenen Sektors ist hergeleitet (H430), offen bleiben die Ebenen-Zuordnung je Sektor und die Klasse j im Re-Sektor (Basis −0,980, Nachbar +0,982). Das Leck M↔T gibt weder Vorzeichen noch Skala noch mittlere Kraft; nur Schwankungen zweiter Ordnung binden mit festem Vorzeichen (H440). Die Seed-Liste bleibt bei 7 Zahlen, 2 Bits, 9 Setzungen; keine Zeile und kein Wert des Registers bewegt sich.

**Schicht v5-r17 (04.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die Tests H418 bis H420 zeigen, dass die vierte Komplement-Richtung nur ein Etikett für die Lage S4 ist (trägt teilweise), dass Lage und Vorzeichen von δ getrennte Bits sind (widerlegt) und dass der vierte Bereich die Dreierprodukte der Generationen trägt, ohne Seed-Einträge festzulegen (trägt teilweise); die Seed-Liste bleibt bei 7 Zahlen, 2 Bits, 9 Setzungen; keine Zeile und kein Wert des Registers bewegt sich. [Runde v5-r17](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r17_vierte_richtung/README.md)

**Schicht v5-r16 (04.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die Tests H416 und H417 zeigen, dass kein Stabilitätsprinzip mit Bestandsvorzeichen die Bits Z2, S4, Zweig von S11 und B2 wählt (widerlegt), und dass der Seed einer von 85 Welten aus acht diskreten Wahlen ist, ohne Maß über die Landschaft; im Datenfenster trennt δ_CP (91° gegen 269°) zwei der vier Klassen teilweise, ein Registerwert ist das nicht; die Seed-Liste bleibt bei 7 Zahlen, 2 Bits, 9 Setzungen; keine Zeile und kein Wert des Registers bewegt sich. [Runde v5-r16](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r16_stabilitaet_landschaft/README.md)

**Schicht v5-r15 (04.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die Tests H414 und H415 fassen S11 als Wahl des Trägers s (kein Angriff durch eine antilineare Symmetrie) und zeigen S10 und S2 nur bei m = 0 verträglich; die Seed-Liste bleibt bei 7 Zahlen, 2 Bits, 9 Setzungen, seit H406 fiel kein Eintrag; keine Zeile und kein Wert des Registers bewegt sich. [Runde v5-r15](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r15_traeger_kette/README.md)

**Schicht v5-r14 (04.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die Tests H412 und H413 schließen ein überlichtschnelles Graviton im Bestand aus (GW170817, μ ≲ 10⁻²⁰ eV) und fassen S11 als zwei Rollen; die Seed-Liste bleibt bei 7 Zahlen, 2 Bits, 9 Setzungen; keine Zeile und kein Wert des Registers bewegt sich. [Runde v5-r14](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r14_graviton_baum_rand/README.md)

**Schicht v5-r13 (03.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die Tests H407 bis H411 leiten die Ladungsachse e₈ aus der Ladungserhaltung her und verkleinern den Gegenterm CT-003 auf ein Bit (geladenes Lepton im Kern); die Seed-Liste bleibt bei 7 Zahlen, 2 Bits, 9 Setzungen; keine Zeile und kein Wert des Registers bewegt sich. [Runde v5-r13](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r13_ladungsachse_uhr/README.md)

**Schicht v5-r12 (03.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die Seed-Liste sinkt auf 7 Zahlen, 2 Bits, 9 Setzungen (S7 folgt aus S6, S5 entfällt; H404–H406, Urteile an vorab festgelegte Abgrenzungen gebunden); keine Zeile und kein Wert des Registers bewegt sich. [Runde v5-r12](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r12_seed_liste_elf_auf_neun/README.md)

**Schicht v5-r11 (03.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. W steht nicht im Register; sein Ziel (3g, −g) ist gesetzt (H379, H380), der Strang ist angehalten, außerhalb der W-Kette hängt kein Ergebnis an W (H393–H403). [Runde v5-r11](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r11_w_strang_angehalten/README.md)

**Schicht v5-r10 (03.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Z2 (K = ⅔) bleibt gesetzt, als ein Bit (Vorzeichen β); der Wert ⅔ ist seit H386 nicht angepasst; W steht nicht im Register (H382–H392). [Runde v5-r10](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r10_w_vermittler_kompensator_z2/README.md)

**Schicht v5-r09 (03.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Z2 (K = ⅔) bleibt gesetzt; die Viertelphase W steht nicht im Register (H379–H381, Erkundungen). [Runde v5-r09](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r09_faire_haelfte_viertelphase/README.md)

**Schicht v5-r08 (03.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die Lesart β = ½ ln 3 steht nicht im Register; β = η lässt sich im x₈-Fluss nicht unterbringen (H377). [Runde v5-r08](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r08_wandfluss_zweig/README.md)

**Schicht v5-r07 (02.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die Lesart β = ½ ln 3 steht nicht im Register; an einer Massenwand von G ist sie nur über β = η erreichbar (H375, H376). [Runde v5-r07](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r07_tiefe_wand_kern/README.md)

**Schicht v5-r06 (02.12.2026, nach der Veröffentlichung von v5.9.0):** keine Änderung am Register. Die normale Ordnung der Neutrinomassen (H227) ist jetzt aus K = ⅔, den Bäumen und N̂ hergeleitet (H357), kein eigenes Bit mehr; Σm_ν = 59,30 meV unverändert. [Runde v5-r06](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v5_r06_seed_zaehlregel_sphaere/README.md)

**Schichten v5-r03 und v5-r04 (02.12.2026, nach der Veröffentlichung von v5.8.0):** keine Änderung am Register. H125 bleibt unverändert; H325 gibt sin δ_CP < 0 relativ zur Zeitrichtung des eigenen Zweigs nur unter drei Setzungen (Zufallsquote ½). Die Vermutung aus H333 (K_Down = ¾, K_Up = 8/9 bei M_Z) steht in Spannung (p = 0,017), nicht im Register; neu entschieden, sobald eine Unsicherheit halbiert ist, spätestens am 31.12.2030. Die Lichtablenkung 4m/b ist keine Vorhersage der Sphaera (γ = 1 gesetzt über Einstein–Cartan).

**Schicht v5-r02 (02.12.2026, nach der Veröffentlichung von v5.8.0):** keine Änderung am Register. Die Tests H335 bis H338 geben keine Zahl für die Koide-Größen der Quarks; die Vermutung aus H333 (K_Down = ¾, K_Up = 8/9 bei M_Z) steht nicht im Register und bleibt unverändert.

**Schicht r84 (30.11.2026):** keine Änderung am Register. Die Lage der Generationen „keine Gerade“ (gleichwertig zur Setzung SÂ) ist in drei Tests nicht begründet worden und bleibt gesetzt (H298, H299, H300); der Strang ist angehalten.

**Schicht r83 (29.11.2026):** keine Änderung am Register. Festgelegt ist nur eine Konvention (Frames elektrisch bzw. magnetisch dominant, Port der Frames ½(1 + T)); sie ist die Wahl des Dualitätsrahmens und legt keinen Wert fest (H296, H297).

## Auf einen Blick
| Größe | Vorhersage | heute | prüft | was sie trennt |
|---|---|---|---|---|
| Massenordnung | normal (umgekehrt im Modell −16σ, H213) | normal leicht bevorzugt | JUNO, DUNE, Hyper-K, Kosmologie | umgekehrte Ordnung mit 3σ widerlegt H227 und H176 |
| Σm_ν | **59,30 ± 0,24 meV** (H227) | < 64,2 meV (DESI DR2 + CMB, 95 %) | DESI DR3, Euclid, CMB-S4 (σ ≈ 15–20 meV) | Σm < 58 meV widerlegt; der Abstand zum Minimum der normalen Ordnung (≈ 58,7 meV) ist kleiner als jede geplante Messung |
| m₁, m₂, m₃ | 0,379 / 8,81 / 50,11 meV (H227) | — | indirekt über Σm | — |
| m_β | 8,87 ± 0,04 meV (H227) | < 450 meV (KATRIN) | KATRIN (≈ 300 meV), Project 8 (Ziel ≈ 40 meV) | Ein Nachweis oberhalb ≈ 40 meV widerlegt |
| m_ββ | 1,3 bis 4,0 meV (H227; 3,49 meV in der Brannen-Lesart) | < 28–122 meV (KamLAND-Zen) | LEGEND-1000, nEXO (≈ 9–20 meV) | Vorhersage: **kein Signal** in der nächsten Generation; ein Signal oberhalb ≈ 10 meV widerlegt |
| R = Δm²₂₁/Δm²₃₁ | 0,030839 (H99/H100 A) | 0,030016 ± 0,000457 (+1,8σ) | nächster NuFIT-Fit, JUNO | H100: Varianten A, B, C trennen |
| sin²θ₂₃ | 0,494–0,495 (H176, H207); ≤ 0,54 (H42); [0,49; 0,50] (H46) | 0,470 mit SK, 0,561 ohne | DUNE, Hyper-K, globale Fits | 0,45 oder 0,55 mit Fehler 0,01 widerlegt H176 und H46 |
| sin²θ₁₂ | vier Lesarten, siehe unten (volles Modell r80: 0,30405) | 0,3036 ± 0,0064 | **JUNO** (Ziel σ ≈ 0,002) | JUNO trennt die Lesarten |
| sin²θ₁₃ | 0,0223 (H176); 0,0216 ohne Parameter (H207); 0,02180 volles Modell (r80) | 0,02248 ± 0,00056 | Reaktoren, globale Fits | 3σ-Kriterium in H176 |
| δ_CP | \|sin δ\| ≈ 1 (H176: ±77,7°), sin δ < 0 (H125), zusammen ≈ 282°; volles Modell (r80) \|δ\| = 101,5° | NuFIT (normal) um 212° ± 34°, nicht gaußisch | DUNE, Hyper-K (σ ≈ 10–20°) | \|sin δ\| < 0,8 mit 3σ widerlegt H176; sin δ > 0 mit 3σ widerlegt H125 |
| Ω_m | 0,30185 = β_sym² (H96) | DESI/Planck um 0,30–0,31 | DESI DR3 (BAO allein), Euclid | Abweichung > 2σ |
| m_W | 80,3615 ± 0,0018 GeV (H15) | PDG 2026: 80,3625 ± 0,0077 | nächste Weltmittelung | Kriterium in der Vorab-Notiz |
| m_τ | 1776,969 MeV (Koide, H227) gegen 1777,134 MeV (H102) | 1776,93 ± 0,09 | Belle II, BESIII, später STCF | trennt erst bei σ ≲ 0,05 MeV |

## Korrektur (r77/r80, 29.11.2026)
Der folgende Abschnitt gibt den Stand von r75 wieder und bleibt als Teil der Fassung v5.6.0 stehen. Die darin beschriebene Korrelation und der Boden 0,3155 sind seit H246 zurückgezogen: Mit mehr als zwei Richtungen ist der zentrale Wert 0,3036 bei erhaltenen Massen und |sin δ| = 0,98 erreichbar. Als vierte Lesart kommt das volle Modell (0,30405, r80) hinzu; Minimalwert (Winkel a = 0) und volles Modell (a = −31,13°) sind zwei Punkte derselben Familie.

## Die θ₁₂-CP-Korrelation (JUNO und DUNE zusammen)
Im Repo stehen drei Lesarten für sin²θ₁₂. Sie schließen sich gegenseitig aus, deshalb entscheidet JUNO zwischen ihnen:
1. **H9:** sin²θ₁₂ = β_sym²/cos²θ₁₃ = 0,3086 (nachträglich gefunden, nicht blind).
2. **H176** (Ein-Zahl-Kandidat, festgeschrieben): 0,3019, zusammen mit sin²θ₂₃ = 0,4954, sin²θ₁₃ = 0,0223 und δ_CP = ±77,7°.
3. **Strukturlesart H206–H208** (Richtung K₂, ohne angepassten Parameter): Die feste Spalte v₀ gibt |U_e1|² = ⅔ exakt, also nahe TM1:
   sin²θ₁₂ ≈ 0,318 bis 0,3195. Mit einem erlaubten, nicht hergeleiteten Zusatzterm sinkt der Wert auf 0,3155, aber nur bei maximaler CP-Verletzung.
   Das ergibt eine **Korrelation**: Entweder ist sin²θ₁₂ ≳ 0,315 und |sin δ| ≈ 1, oder sin²θ₁₂ liegt nahe 0,304 und |sin δ| ist deutlich kleiner (≈ 0,65).
   Die Korrelation wurde nachträglich gefunden (H208).

Ausgang nach Messung:
- **JUNO bei ≈ 0,318:** Die Strukturlesart trägt, H176 und H9 fallen. DUNE müsste dann |sin δ| ≈ 1 finden.
- **JUNO bei ≈ 0,302:** H176 bleibt verträglich, die Strukturlesart mit maximaler CP fällt. DUNE müsste dann |sin δ| ≈ 0,98 (H176) finden. Eine submaximale CP-Phase würde
  die Strukturlesart ohne Maximalbedingung retten, H176 aber nicht.
- **JUNO bei ≈ 0,309:** H9 trägt, die beiden anderen fallen.

## Neutrinomassen (Kosmologie, Beta-Zerfall, doppelter Beta-Zerfall)
- **Σm_ν = 59,30 ± 0,24 meV** ist die schärfste Zahl. Sie liegt knapp über dem Minimum der normalen Ordnung, weil m₁ = 0,38 meV sehr klein ist. Kosmologie trennt
  diesen Wert in den nächsten Jahren nicht vom Minimum. Sie kann aber die umgekehrte Ordnung (Σm ≳ 100 meV) und jede Messung Σm < 58 meV ausschließen. Hinweis
  (H227): DESI DR2 bevorzugt im ΛCDM-Fit sehr kleine Σm. Erhärtet sich das, gerät jede normale Ordnung mit m₁ ≈ 0 unter Druck, auch diese.
- **m_β = 8,87 meV** liegt weit unter allen geplanten Empfindlichkeiten. Das Bild sagt für KATRIN und Project 8 ein Nullergebnis voraus.
- **m_ββ = 1,3 bis 4,0 meV:** Ein Nullergebnis von LEGEND-1000 und nEXO ist vorhergesagt. Ein Signal würde das Bild widerlegen (oder umgekehrte Ordnung bedeuten).

## Zeitachse (Richtwerte)
| bis | erwartete Daten | betroffene Vorhersagen |
|---|---|---|
| 2027 | neuer NuFIT-Fit, erste JUNO-Präzision für θ₁₂ und Δm²₂₁ | H100 (R), θ₁₂-Lesarten (erste Trennung), H176 |
| 2028–2030 | JUNO nach etwa 6 Jahren (θ₁₂ sub-%, Ordnung ≈ 3σ), DESI DR3, Euclid | θ₁₂-Korrelation, Massenordnung, H96, Σm |
| 2030–2035 | DUNE, Hyper-K (δ_CP, Oktant), CMB-S4, LEGEND-1000 | δ_CP (H176, H125), θ₂₃ (H42, H46), Σm, m_ββ |

## Was eine Widerlegung träfe
- **Umgekehrte Ordnung oder Σm < 58 meV:** Die Leptonenmassen-Bilanz H227 fällt und mit ihr die Brannen-Form für Neutrinos (H99).
- **sin²θ₁₂ fern von 0,302, 0,309 und 0,318 (über 3σ):** Alle drei Mischungslesarten fallen. Die feste Spalte v₀ (exakt hergeleitet) stünde dann gegen die Daten.
- **|sin δ| < 0,8 mit 3σ:** H176 fällt; die Strukturlesart bliebe nur ohne die Bedingung maximaler CP-Verletzung.
- **Ω_m weit neben 0,302:** Die Λ-Auslesung H96 fällt, das berührt die Zählregel (Postulat).

Quellen: Ergebnis-Notizen H227 (`massen_bilanz_h227/`), H176 (`mischung_h176/`), H206–H208 (`theta12_tm1_h208/` und Nachbarordner), H213, sowie die Tabelle
„Offene Vorhersagen“ auf [Vorhersagen und Tests](Vorhersagen-und-Tests). Alle unter `notes/research/hilbert_shift_felder_2026_11_24/`.

**Nachtrag vom 12.12.2026, v5-r93.** H584/H585 (Vorab 6d46462e) als Runde v5-r93 im Companion: keine neue testbare Vorhersage — keine Register-Zeile ist sensitiv auf die Intervall-Breite 1,11·10⁻⁴ (m_W-Spreizung 7,91 MeV < 13 MeV σ_PDG; Ω_M 1,22·10⁻⁴ << 7,5·10⁻³ σ_DESI). Neue Auflösungsgrenze notiert: FCC-ee (±1 MeV bei m_W) würde die m_W-Zeile innerhalb des Intervalls auflösen. Register v5.13.0 unverändert.

**Nachtrag vom 12.12.2026, v5-r94.** H586 (k859/k859b) als Runde v5-r94 im Companion: keine neue testbare Vorhersage — strukturelle Aussage (Brücke zu externen Sedenion-Papieren ja, kanonische Bijektion nein). Register v5.13.0 unverändert.

**Nachtrag vom 12.12.2026, v5-r95.** H587 (k860) als Runde v5-r95 im Companion: keine neue testbare Vorhersage — strukturelle Aussage (Idempotent-Spaltung lebt in C⊗S, Kernprojektor ist reell Rang 1 auf V). Register v5.13.0 unverändert.

**Nachtrag vom 12.12.2026, v5-r96.** H588 (k861) als Runde v5-r96 im Companion: keine neue testbare Vorhersage — strukturelle Aussage (Assoziator lokalisiert: assoziativ bis ℍ und auf V, alternativ in 𝕆, sonst in 𝕊). Register v5.13.0 unverändert.

**Nachtrag vom 12.12.2026, v5-r97.** H589 (k862) als Runde v5-r97 im Companion: keine neue testbare Vorhersage — strukturelle Aussage (Wandtiefe = artanh(1/dim Kern)). Register v5.13.0 unverändert.

**Nachtrag vom 12.12.2026, v5-r98.** H590 (k863) als Runde v5-r98 im Companion: keine neue testbare Vorhersage — Konsistenz-Aussage (k_eff = 4 + 0,19σ). Register v5.13.0 unverändert.

**Nachtrag vom 12.12.2026, v5-r99.** H591 (k864) als Runde v5-r99 im Companion: keine neue testbare Vorhersage — Verifikation des algebraischen Kerns in Lean. Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r100.** H592 (k865) als Runde v5-r100 im Companion: keine neue testbare Vorhersage — strukturelle Aussage (HC-Potential: Rang 1, kein Deckel). Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r101.** H593 (k866) als Runde v5-r101 im Companion: keine neue testbare Vorhersage — strukturelle Aussage (Richtung der Kräuselung: Hälfte = Art M/U, nicht vom Bestand gewählt). Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r102.** H594 (k867) als Runde v5-r102 im Companion: keine neue testbare Vorhersage — strukturelle Aussage (die Mode negativer Energie im mitdrehenden Rahmen ist nicht die T-Mode der Stelle). Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r103.** H595 (k868) als Runde v5-r103 im Companion: keine neue testbare Vorhersage — strukturelle Aussage (Phasenformel der Kernwörter in Grad 8 bestätigt, kein Kernwort der Lage (N) bei 45°). Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r104.** H596 (k869) als Runde v5-r104 im Companion: keine neue testbare Vorhersage (J_B gibt das Vorzeichen der Wirkung, nicht der Energie; nur umbenannt). Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r105.** H597 (k870) als Runde v5-r105 im Companion: keine neue testbare Vorhersage (T als negativer Zweig von D_θ nur bei θ = 0 und π über J_B; nur umbenannt). Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r106.** H598 (k871) als Runde v5-r106 im Companion: keine neue testbare Vorhersage (T unter der Bestandszeit S6 kein eigenes Feld; widerlegt). Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r107.** H599 (k872) als Runde v5-r107 im Companion: keine neue testbare Vorhersage (die Stelle steht nur in der Feldzeit Z2; trägt teilweise, Paarform und Stärke gesetzt). Register v5.13.0 unverändert.

**Nachtrag vom 14.12.2026, v5-r108.** H600 (k873) als Runde v5-r108 im Companion: keine neue testbare Vorhersage (die Stelle liegt bei einer Strafe auf das Feld exakt auf dem Deckel, die Strafe selbst ist gesetzt; trägt teilweise). Register v5.13.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r109.** H601 (k874) als Runde v5-r109 im Companion: keine neue testbare Vorhersage (widerlegt: das Mittelfeld um ein Kondensat gibt die Strafform nur mit instabiler Radialmode; die Strafe auf das Feld bleibt gesetzt). Register v5.13.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r110.** H602 (k875) als Runde v5-r110 im Companion: keine neue testbare Vorhersage (widerlegt: die mitgedrehte Strafe ist nur der feste J_B im gedrehten Rahmen und verträgt sich beim Bestandswinkel nicht mit der Klein-Gruppe). Register v5.13.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r111.** H603 (k876) als Runde v5-r111 im Companion: keine neue testbare Vorhersage (trägt teilweise, in der Sache nur verschoben: der Winkel der Stelle wird zur Lesart „Stelle längs der Tiefe“). Register v5.13.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r112.** Berichtigungsrunde v5-r112 (H219, H194, H466) im Companion: keine neue testbare Vorhersage, keine Urteilsänderung. Register v5.13.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r114.** H604 (k877) als Runde v5-r114 im Companion: keine neue testbare Vorhersage (nur umbenannt: die Strafe mit der Zeitumkehr C ist die um π/2 gedrehte J_B-Strafe, der Winkel der Stelle bleibt gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r115.** H605 (k878) als Runde v5-r115 im Companion: keine neue testbare Vorhersage (nur umbenannt: der Rand des stabilen Bands der Strafe ist sin θ* = 1/(4λ), die Stärke λ und der Winkel der Stelle bleiben gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r116.** H606 (k879) als Runde v5-r116 im Companion: keine neue testbare Vorhersage (nur umbenannt: λ = ½ heißt „T-Zweig ruht“ bzw. „Rand = Jordan-Punkt bei Frequenz 0“, die Stärke λ und der Winkel der Stelle bleiben gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r117.** H607 (k880) als Runde v5-r117 im Companion: keine neue testbare Vorhersage (in der Sache nur umbenannt: mit t = μ/|k| ist „T-Zweig ruht“ der Lichtpunkt P; die Stärke λ, das Wörterbuch und der Winkel der Stelle bleiben gesetzt, die β-Werte werden nicht getrennt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r118.** H608 (k881) als Runde v5-r118 im Companion: keine neue testbare Vorhersage (nur umbenannt: λ = ¼ ist das Einheitsgewicht des Kompensator-Projektors; die Stärke λ in Einheiten der Frequenz bleibt gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r119.** H609 (k882) als Runde v5-r119 im Companion: keine neue testbare Vorhersage (nur umbenannt: die Koch-Lesart der Strafe bei λ = ¼ ist gesetzt; die Stärke λ in Einheiten der Frequenz bleibt gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r120.** H610 (k883) als Runde v5-r120 im Companion: keine neue testbare Vorhersage (nur umbenannt: die Koch-Kräuselung als Zählart trägt dieselbe Regel (Gewicht 2) und trifft das Fenster von m_W nicht; das Zählpostulat bleibt gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r121.** H611 (k884) als Runde v5-r121 im Companion: keine neue testbare Vorhersage (widerlegt: die Julia-Dimension bei γ = 0 trifft das Fenster von m_W in keiner Lesart; das Zählpostulat bleibt gesetzt; Berichtigung zu H609/H610 Kriterium c). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r122.** H612 (k885) als Runde v5-r122 im Companion: keine neue testbare Vorhersage (trägt teilweise nach Wortlaut, nur umbenannt: die Julia-Rate liefert ¼ nur als die Vier aus H609; die Rate der Strafe bleibt gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r123.** H613 (k886) als Runde v5-r123 im Companion: keine neue testbare Vorhersage (widerlegt: der γ_T-Treffer der Julia-Rate ist Zufall im Rahmen des Nullmodells, p_global = 0,0108; die Rate der Strafe bleibt gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r124.** H614 (k887) als Runde v5-r124 im Companion: keine neue testbare Vorhersage (widerlegt: die P-Zählung gibt keine Rate der Strafe; die Rate bleibt gesetzt). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r125.** H615 (k888) als Runde v5-r125 im Companion: keine neue testbare Vorhersage (nur umbenannt: „drei Kopien“ ist eine Aussage über die Fläche, kein Ziel getroffen). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r126.** H616 (k889) als Runde v5-r126 im Companion: keine neue testbare Vorhersage (trägt teilweise nach Wortlaut, in der Sache kein Befund: γ_P ≈ β_sym/2 bleibt eine Zahlennähe ohne Herleitung). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r127.** H617 (k890) als Runde v5-r127 im Companion: keine neue testbare Vorhersage (trägt teilweise nach Wortlaut, in der Sache widerlegt: die Leiter γ_s = (β_sym/2)(√3/2)^{1−s} trifft außerhalb der Anker nicht). Register v5.14.0 unverändert.

**Nachtrag vom 15.12.2026, v5-r129.** H619 (k892) als Runde v5-r129 im Companion: keine neue testbare Vorhersage (trägt: Quasikristall-Struktur der Naht-Kreuzungen, kinematisch vom Nahtwinkel getragen); Register v5.14.0 und Seed-Liste unverändert.

**Nachtrag vom 15.12.2026, v5-r128.** H618 (k891) als Runde v5-r128 im Companion: keine neue testbare Vorhersage (nur umbenannt: die Kern-Leiter harmonischer Moden wählt d = 2 nicht aus). Register v5.14.0 unverändert.

**Nachtrag vom 21.12.2026, v5-r138.** H620 (k893) als Runde v5-r138 im Companion: keine neue testbare Vorhersage (widerlegt nach Wortlaut der Vorab-Regel; aus dem Befund folgt keine Messvorschrift für OP5, kein Wert für $r$ als Restkohärenz und kein $\tfrac12\ln3$ als $\beta$). Register v5.16.0 und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r139.** H621 (k898) als Runde v5-r139 im Companion: keine neue testbare Vorhersage (widerlegt nach Wortlaut der Vorab-Regel; aus dem Befund folgen weder $\tfrac12\ln3$ als $\beta$ noch ein Wert für eine Restkohärenz oder eine Messvorschrift für OP5). Register v5.16.0 und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r140.** H622 (k896) und H623 (k897) als Runde v5-r140 im Companion: keine neue testbare Vorhersage (beide widerlegt nach Wortlaut der Vorab-Regel; $\tfrac12+4\,\mathrm{Rest}=0{,}54950$ ist nur ein weiterer Kandidat im $m_W$-Fenster ohne Grund). Register v5.16.0 und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r141.** H624 (k899) als Runde v5-r141 im Companion: keine neue testbare Vorhersage (widerlegt nach Wortlaut der Vorab-Regel; aus dem Befund folgen weder ein Wert für Λ noch eine Epoche). Die Zeile zu $\Omega_M=\beta^2$ bleibt wie im Register v5.16.0, die Epoche bleibt gesetzt; Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r142.** H625 (k900) als Runde v5-r142 im Companion: keine neue testbare Vorhersage (nur umbenannt nach Wortlaut der Vorab-Regel; $\Omega_M=\beta^2$ aus der Bilanz an der Zählfläche folgt nur über die Definition von $\beta_{\mathrm{sym}}$). Register v5.16.0 und Seed-Liste unverändert, die Epoche bleibt gesetzt.

**Nachtrag vom 22.12.2026, v5-r143.** H626 (k901) als Runde v5-r143 im Companion: keine neue testbare Vorhersage (nur umbenannt nach Wortlaut der Vorab-Regel; $\beta^2$ erscheint an der Wand mit Fläche und Temperatur nur über die Definition von $\beta_{\mathrm{sym}}$). Register v5.16.0 und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r144.** H627 (k902) als Runde v5-r144 im Companion: keine neue testbare Vorhersage (nur umbenannt nach Wortlaut der Vorab-Regel; der Wärmestrom gibt $\beta^2$ und $\beta$ nur über Identitäten mit gesetztem Temperaturverhältnis). Register v5.16.0 und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r145.** H628 (k903) als Runde v5-r145 im Companion: keine neue registrierte Vorhersage (widerlegt nach Wortlaut der Vorab-Regel; gleiches relatives Defizit mit 16,8σ ausgeschlossen, der gemeinsame absolute Versatz S3 bleibt mit 1,78σ verträglich). Mit den JUNO-Zielen (nicht am Original geprüft) wäre $q=1$ beim heutigen Zentralwert bei 7,5σ prüfbar; nachträglich, kein Befund: mit $x_C$ liegt der Versatz bei 1,00σ. Eine Vorhersage dazu ist nicht festgeschrieben. Register v5.16.0 und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r146.** H629 (k904) als Runde v5-r146 im Companion: keine neue testbare Vorhersage (nur umbenannt nach Wortlaut der Vorab-Regel; eine globale Bedingung auf dem Ring wählt $k=4$ nicht, $k=4$ und der Drehsinn bleiben durch das $m_W$-Fenster rückwärts bestimmt). Register v5.16.0 und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r147.** H630 (k905) als Runde v5-r147 im Companion: keine neue registrierte Vorhersage (widerlegt nach Wortlaut der Vorab-Regel; weder Bestand noch Daten legen den Versatz im Re-Sektor (neutrale Leptonen) fest). Das Register v5.16.0 bleibt bei $x_A$ (H227-Zeilen, H100-R); die Werte mit $x_C$ (z. B. $\Sigma m=59{,}24$ meV statt 59,30 meV) sind nur aufgezeichnet. Register und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r148.** H631 (k906) als Runde v5-r148 im Companion: keine neue registrierte Vorhersage (nur umbenannt in der Sache; $P$ und $\hat N$ tragen nach der Bauregel dieselbe Zahl, deren Wert gesetzt bleibt). Das Register v5.16.0 bleibt bei $x_A$. Ein möglicher Folgetest (JUNO: $R$ aus $x_A$ gegen $R$ aus dem Fixpunkt $x_S$) ist nicht festgeschrieben. Register und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r149.** H632 (k907) als Runde v5-r149 im Companion: keine neue registrierte Vorhersage (widerlegt nach Wortlaut der Vorab-Regel). Das Register v5.16.0 bleibt beim Zählwert; $\tfrac12\ln3$ bleibt nicht registrierte Alternativlesart. Die Trennung der zwei Werte in $m_W$ bei FCC-ee-Genauigkeit ist schon festgehalten (H491); die Zahlen aus Teil e beruhen auf angenommenen Fehlern und sind kein festgeschriebener Test. Register und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r150.** H633 (k908) als Runde v5-r150 im Companion: keine neue registrierte Vorhersage (nur umbenannt nach Wortlaut der Vorab-Regel). $m_\tau$ aus H102 bleibt mit dem Zählwert unverändert registriert (1777,134 MeV, +2,27σ); die Bindung bleibt gesetzte Relation, $\tfrac12\ln3$ nicht registrierte Alternativlesart. Register und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r151.** H634 (k909) als Runde v5-r151 im Companion: keine neue registrierte Vorhersage (widerlegt nach Wortlaut der Vorab-Regel). $x=\gamma(\tfrac12\ln3)/6$ ist bei $K=\tfrac23$ mit 5065σ ausgeschlossen und wird nicht registriert; $m_\tau$ aus H102 bleibt mit dem Zählwert unverändert (1777,134 MeV, +2,27σ). Berichtigt ist der L2-Zug aus H633 (−29620 bzw. −5065). Register und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r152.** H635 (k910) als Runde v5-r152 im Companion: keine neue registrierte Vorhersage (nur umbenannt nach Wortlaut der Vorab-Regel). Kein Bruch der Erhaltung trifft einen bekannten Rest; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r153.** H636 (k911) als Runde v5-r153 im Companion: keine neue registrierte Vorhersage (widerlegt nach Wortlaut der Vorab-Regel). Die nötigen Verhältnisse q* sind rückwärts bestimmt und werden nicht registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 22.12.2026, v5-r154.** H637 (k912) als Runde v5-r154 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel, zur Zahl drei nur umbenannt). Die Zählung der Kopien im Turm ist ein algebraischer Befund ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 23.12.2026, v5-r155.** H638 (k913) als Runde v5-r155 im Companion: keine neue registrierte Vorhersage (trägt nach Wortlaut der Vorab-Regel). Der Satz zur Zahl der Kopien im Turm ist ein algebraischer Befund ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 23.12.2026, v5-r156.** H639 (k914) als Runde v5-r156 im Companion: keine neue registrierte Vorhersage (trägt nach Wortlaut der Vorab-Regel). Die Lean-Prüfung des Satzes zur Zahl der Kopien im Turm ist ein algebraischer Befund ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 23.12.2026, v5-r157.** H640 (k915) als Runde v5-r157 im Companion: keine neue registrierte Vorhersage (trägt nach Wortlaut der Vorab-Regel). Der Satz zu den Sorten von Kopien im Turm (1, 2, 7, 111, 561 431 für n = 4 bis 8) ist ein algebraischer Befund ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 23.12.2026, v5-r158.** H641 (k916) als Runde v5-r158 im Companion: keine neue registrierte Vorhersage (trägt nach Wortlaut der Vorab-Regel). Der eigene Beweis von Morenos Satz über alternative Elemente ist ein algebraischer Befund ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 23.12.2026, v5-r159.** H642 (k917) als Runde v5-r159 im Companion: keine neue registrierte Vorhersage (trägt nach Wortlaut der Vorab-Regel). Der eigene Beweis des Satzes über die volle Automorphismengruppe ist ein algebraischer Befund ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 23.12.2026, v5-r160.** H643 (k918) als Runde v5-r160 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel). Die Klärung von Wilmots Widerspruch zu den Automorphismen der Sedenionen ist ein algebraischer Befund ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 23.12.2026, v5-r161.** H644 (k919) als Runde v5-r161 im Companion: keine neue registrierte Vorhersage (trägt nach Wortlaut der Vorab-Regel). Die Prüfung von drei Sätzen über den Turm in Lean ist ein algebraischer Befund ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 24.12.2026, v5-r162.** H645 (k920) als Runde v5-r162 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel, in der Sache trägt der Satz). Der Satz zur Sperre der Rückwirkung im OP5-Sonden-Lauf ist eine Aussage über das Vergleichsmodell ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 24.12.2026, v5-r163.** H646 (k921) als Runde v5-r163 im Companion: keine neue registrierte Vorhersage (trägt nach Wortlaut der Vorab-Regel). Die Energie-Identität der Rückwirkung und der Grund, warum J nicht unter den Startwert fällt, sind Aussagen über das Vergleichsmodell ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 24.12.2026, v5-r164.** H647 (k922) als Runde v5-r164 im Companion: keine neue registrierte Vorhersage (trägt nach Wortlaut der Vorab-Regel). Dass die Expansion unter der Rückwirkung nicht anhält, ist eine Aussage über das Vergleichsmodell ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 24.12.2026, v5-r165.** H648 (k923) als Runde v5-r165 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel). Ob die Rückwirkung aus der deklarierten Wirkung folgt, ist eine Aussage über das Vergleichsmodell ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 24.12.2026, v5-r166.** H649 (k924) als Runde v5-r166 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel, in der Sache nur umbenannt). Ob der Turm der Kopien die Wahl hinter B4 festlegt, ist eine algebraische Aussage ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 24.12.2026, v5-r167.** H650 (k925) als Runde v5-r167 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel). Ob der Kompensator die Sperre im Vergleichsmodell trägt, ist eine Aussage ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 24.12.2026, v5-r168.** H651 (k926) als Runde v5-r168 im Companion: keine neue registrierte Vorhersage (widerlegt nach Wortlaut der Vorab-Regel). Ob der Rest zwischen Zählwert und ½ ln 3 aus einer relationalen Ablesung folgt, ist eine Aussage ohne neue Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 24.12.2026, v5-r169.** H652 (k927) als Runde v5-r169 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel). Ob die Sperre im Vergleichsmodell bei eigener Kinetik des Kompensators bleibt, ist eine Aussage ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 25.12.2026, v5-r170.** H653 (k928) als Runde v5-r170 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel). Ob die Sperre im Vergleichsmodell mit dem Spannungstensor der Kompensator-Kinetik bleibt, ist eine Aussage ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 25.12.2026, v5-r172.** H655 (k930) als Runde v5-r172 im Companion: keine neue registrierte Vorhersage (nur umbenannt nach Wortlaut der Vorab-Regel). Die Suche nach einer Regel Sektor ↔ Faktor auf Stufe 5 ist eine Aussage ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 25.12.2026, v5-r171.** H654 (k929) als Runde v5-r171 im Companion: keine neue registrierte Vorhersage (nicht entschieden nach Wortlaut der Vorab-Regel). Der bedingte Satz zur Sperre im Vergleichsmodell ist eine Aussage ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 25.12.2026, v5-r174.** H659 (k934) als Runde v5-r174 im Companion: keine neue registrierte Vorhersage (widerlegt nach Wortlaut der Vorab-Regel; in der Sache kein Satz widerlegt). Die Sätze zur Sperre im Vergleichsmodell sind Aussagen ohne Messgröße; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 25.12.2026, v5-r173.** H656, H657, H658 (k931 bis k933) als Runde v5-r173 im Companion: keine neue registrierte Vorhersage (alle drei widerlegt nach Wortlaut der jeweiligen Vorab-Regel). Der Zahlentreffer 1 : 4 : 16 der Kopplungen bei M_Z wird nicht registriert; die m_W-Zeile P7 bleibt unverändert. Register und Seed-Liste unverändert.

**Nachtrag vom 25.12.2026, v5-r175.** H660 (k935) als Runde v5-r175 im Companion: keine neue registrierte Vorhersage (nur umbenannt nach Wortlaut der Vorab-Regel). Die Frage, ob die Kopienzahlen des Turms die Zählregel festlegen, ändert keinen Registerwert; nichts wird registriert. Register und Seed-Liste unverändert.

**Nachtrag vom 26.12.2026, v5-r176.** H661 (k936) als Runde v5-r176 im Companion: keine neue registrierte Vorhersage (trägt teilweise nach Wortlaut der Vorab-Regel — Guard-Klärung, kein Registerwert bewegt sich). Register und Seed-Liste unverändert.
**Nachtrag vom 26.12.2026, v5-r177.** H662 (k937) als Runde v5-r177 im Companion: keine neue registrierte Vorhersage (trägt, teilweise blind — numerischer Beleg für Satz 7 aus H659, die Ausnahmefamilie J = a·τ^{4/(q+2)} für alle s). OP5 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.
**Nachtrag vom 26.12.2026, v5-r178.** H663 (k938) als Runde v5-r178 im Companion: keine neue registrierte Vorhersage (trägt, teilweise blind — komplementärer numerischer Beleg: D_T > 0 ist die Existenzschwelle der tangentialen Familie aus Satz 7). OP5 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.
**Nachtrag vom 26.12.2026, v5-r179.** H664 (k939) als Runde v5-r179 im Companion: keine neue registrierte Vorhersage (nicht entschieden nach Wortlaut — a, b erfüllt, c offen; in der Sache trägt die lokale Schließung). OP5 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.
**Nachtrag vom 26.12.2026, v5-r180.** H665 (k940) als Runde v5-r180 im Companion: keine neue registrierte Vorhersage (trägt, teilweise blind — globaler Schluss OP5: Sperre fast überall, Ausnahmen = Satz-4/7-Familien, Maß null; OP5 bleibt offen). Seed-Liste und Register v5.16.0 unverändert.
**Nachtrag vom 26.12.2026, v5-r181.** H666 (k941) als Runde v5-r181 im Companion: keine neue registrierte Vorhersage (trägt, teilweise blind — C5 bleibt offen; beantwortet ist die Schwellenfrage im Sondenmodell: Detektorschwelle entscheidet, exaktes Nullwerden nur auf Maß-null-Familien). Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 26.12.2026, v5-r182.** H667 (k942) als Runde v5-r182 im Companion: keine neue registrierte Vorhersage (trägt teilweise, teilweise blind — H666-Abschlussbedingung auf der Ring-Zählgleichung verträglich, selektiert nichts, k=4 nicht getroffen). OP1 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r183.** H668 (k943) als Runde v5-r183 im Companion: keine neue registrierte Vorhersage (trägt teilweise, teilweise blind — Zählregeln unter H666-Bedingung generisch, β_pair stimmt mit β_sym nur bis zur Register-Rundung). OP1 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r184.** H669 (k944) als Runde v5-r184 im Companion: keine neue registrierte Vorhersage (trägt teilweise, teilweise blind — OP1-Restdefekt-Inventur: lokal geschlossen im erklärten Rahmen M+Horizon/S2/C1, 13 Rest-Setzungen; global offen). OP1 bleibt global offen; Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r185.** H670 (k945) als Runde v5-r185 im Companion: keine neue registrierte Vorhersage (trägt teilweise, teilweise blind — Φ_e-Bindung an γ_M nicht getragen, d = 7,1785σ > 3σ; Ersatz-Scan 0 Treffer; P8 bleibt gesetzt, Z3 bleibt Messzahl). OP1 bleibt global offen (lokal geschlossen im erklärten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r186.** H671 (k946) als Runde v5-r186 im Companion: keine neue registrierte Vorhersage (widerlegt, teilweise blind — kein Readout des r28.2(c)-Attraktors trifft β_sym/γ_L/η innerhalb ±5e-8 an einem ausgezeichneten Winkel; nächster artanh(½), |d|=9,946e-5; Zufallskontrolle auf Zufallsniveau). OP1 bleibt global offen (lokal geschlossen im erklärten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r187.** H672 (k947) als Runde v5-r187 im Companion: keine neue registrierte Vorhersage (widerlegt, teilweise blind — 84 Hopf-Generatoren treffen β_sym/γ_L/η nicht innerhalb ±5e-8; nächster √((15/8−1)/(15/8+1)), |d|=2,272e-3). OP1 bleibt global offen (lokal geschlossen im erklärten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r188.** H673 (k948) als Runde v5-r188 im Companion: keine neue registrierte Vorhersage (trägt teilweise, teilweise blind — Z3 ≈ γ_W/6 numerisch bei 1,2274σ getroffen, aber γ_W nicht registriert und Zählgleichung verletzt um 4,72e-4; Zufallskontrolle p_obs=2,5e-4). OP1 bleibt global offen (lokal geschlossen im erklärten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r189.** H674 (k949) als Runde v5-r189 im Companion: keine neue registrierte Vorhersage (widerlegt, teilweise blind — gewichtete Ring-Zählung selektiert kein k*, nächster β(k*) mit |d|=8,78e-2; min|k*−n|=0,0563 generisch; MC 0/384). OP1 bleibt global offen (lokal geschlossen im erklärten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r190.** H675 (k950) als Runde v5-r190 im Companion: keine neue registrierte Vorhersage (trägt teilweise, teilweise blind — β_sym m_W-optimal bei z_W=−0,13, aber z_τ=+2,27σ außerhalb des m_τ-2σ-Korridors; Schnitt m_W∩m_τ enthält nur ln3/2, Fixpunkt, 2^(1−γ_L), keine registergetragen). OP1 bleibt global offen (lokal geschlossen im erklärten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r191.** H676 (k951) als Runde v5-r191 im Companion: keine neue registrierte Vorhersage (trägt teilweise, teilweise blind — D₋ unabhängig selbstadjungiert bestätigt wie H270, aber Spektrum liest keine Register-Zahl aus: 0 Treffer bei 5e-8, min|ev−β_sym|=5,2e-4; Versatz ½). OP2 bleibt offen (D3), OP1 unverändert; Seed-Liste und Register v5.16.0 unverändert.

**Nachtrag vom 27.12.2026, v5-r192.** H677 (k952) als Runde v5-r192 im Companion: keine neue registrierte Vorhersage (widerlegt, teilweise blind — m_τ-Korridor registerweit leer: 0 von 83 Werten, 0 derived; darin nur ln3/2/Fixpunkt/2^(1−γ_L), β_sym oberhalb der Kante mit z_τ=+2,27σ). OP1 bleibt global offen (lokal geschlossen im erklärten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r193.** H678 (k953) als Runde v5-r193 im Companion: keine neue registrierte Vorhersage (widerlegt, teilweise blind — phasenverschobener Ueberlapp 2-4 Wurzeln im m_tau-Korridor erreicht beta_sym nicht: 0 Treffer bei 5e-8, naechster Abstand 1,76e-5 an der Kante). OP1 bleibt global offen (lokal geschlossen im erklaerten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unveraendert.


**Nachtrag vom 27.12.2026, v5-r194.** H679 (k954) als Runde v5-r194 im Companion: keine neue registrierte Vorhersage (widerlegt, teilweise blind — Kaskaden-Attraktor erreicht γ_L/β_sym nicht an ausgezeichnetem (θ,α): 0 Treffer, 2D-Min 6,1e-8 an nicht ausgezeichnetem Winkel). OP1 bleibt global offen (lokal geschlossen im erklärten Rahmen, v5-r184); Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r195.** H680 (k955) als Runde v5-r195 im Companion: keine neue registrierte Vorhersage, aber Herleitungsbeleg (trägt, teilweise blind — β_pair = β_sym_voll auf 2,55e-11; γ_L auf 9,4e-12; spezifisch für Gewicht 2 + Fläche √(j(j+1))). OP1: lokal geschlossen (v5-r184), globale Kette β_sym = β_pair(γ_M/γ_T) dokumentiert; Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r196.** H681 (k956) als Runde v5-r196 im Companion: keine neue registrierte Vorhersage (widerlegt, teilweise blind — β_sym ist nicht das gemeinsame Massen-χ²-Optimum: β* = 0,5492775, Δχ²(β_sym) = 4,34). OP1 bleibt global offen (H680-Kette dokumentiert; lokal geschlossen v5-r184); Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r197.** H682 (k957) als Runde v5-r197 im Companion: keine neue registrierte Vorhersage (trägt, teilweise blind — H680-Kette NJ-konvergent: β_pair(∞) = β_sym_voll auf 2,55e-11, δ* ≈ 1,2e-7/4,8e-7). OP1 bleibt lokal geschlossen (v5-r184); Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r198.** H683 (k958) als Runde v5-r198 im Companion: keine neue registrierte Vorhersage (trägt, teilweise blind — Zählregel gezwungen: Casimir-Fläche, Gewicht 2, Bit j=½ eindeutig). OP1: Abhängigkeitskette bis β_sym dokumentiert, formal lokal geschlossen (v5-r184); Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r199.** H684 (k959) als Runde v5-r199 im Companion: keine neue registrierte Vorhersage (trägt teilweise, teilweise blind — Versatz ½ = Bit j₀=½ gezwungen, aber keine Spektralauslesung von β_pair: 0 Treffer bei 5e-8). OP2 bleibt offen (D3 teilweise); Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r200.** H685 (k960) als Runde v5-r200 im Companion: keine neue registrierte Vorhersage (widerlegt, teilweise blind — Biegung π/4−2/3 ≠ γ_M/2 auf 5e-8, |d| = 3,5e-5; Koide-Dictionary 0 Treffer). OP3 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r201.** H686 (k961) als Runde v5-r201 im Companion: H9 (sin²θ₁₂ = β_pair²/cos²θ₁₃ = 0,308646) verträglich mit JUNO bei 0,79σ, aber nicht entscheidend (σ > 0,004); H46 unentschieden; cot θ_W = γ_L widerlegt (z = 201). OP4 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r202.** H687 (k962) als Audit-Runde v5-r202 im Companion: keine neue registrierte Vorhersage (trägt — Nullregister dokumentiert als Annahmen ohne Belege). OP5 bleibt offen (lokal geschlossen in der deklarierten Grammatik); Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 27.12.2026, v5-r203.** H688 (k963) als Audit-Runde v5-r203 im Companion: keine neue registrierte Vorhersage (trägt — C6/T2-Obstruktion dokumentiert, keine verbotene Schliessung behauptet). C6/T2 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 28.12.2026, v5-r204.** H689 (k964) als Test-Runde v5-r204 im Companion: D3-Rest-Scan (trägt teilweise — Kandidat ½+Rest=β_sym widerlegt, Inventur bestätigt v5-r184). OP2/OP1 bleiben offen; Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 28.12.2026, v5-r205.** H690 (k965) als Folgetest-Runde v5-r205 im Companion: H9 mit kombiniertem JUNO+NuFIT (trägt teilweise — z_comb = 0,917 verträglich, nicht entscheidbar; cot θ_W widerlegt). OP4 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 28.12.2026, v5-r206.** H691 (k966) als Folgetest-Runde v5-r206 im Companion: Biegung-Dictionary + H102-Interim (trägt teilweise — 0 Treffer, H102 interim z = 2,28). OP3 bleibt offen; Seed-Liste und Register v5.16.0 unverändert.


**Nachtrag vom 28.12.2026, v5-r207.** H692 (k967) als Audit-Runde v5-r207 im Companion: Restdefekt-Graph (trägt — 7 load-bearing set-Items der β-Kette dokumentiert). OP1 lokal geschlossen (v5-r184)/global offen; Seed-Liste und Register v5.16.0 unverändert.