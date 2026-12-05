# v5-r23: Lesart C1, Klasse j ohne Z5, Z5 als Bit B4 (H452–H454)

Runde ohne eigene Rechnung. Festgehalten werden drei Tests vom 05.12.2026, jeder mit Vorab-Notiz vor der Rechnung (Commits 9bb476fe für H452, 182bbfa8 für H453, 9b02ba3c für H454), und die Entscheidung des Autors vom 05.12.2026, Z5 (a₀ = 30°) als Bit B4 zu führen. Register v5.9.0 und v5.10.0 unverändert. Seed-Liste: **6 Zahlen, 1 Bit, 9 strukturelle Setzungen** (Zahl der Einträge unverändert, Einordnung berichtigt; H452–H454 selbst lassen die Liste unverändert). Rundentext: `rounds/v5_r23_round.tex` (Label `sec:v5-r23-copy-assignment-b4`, Theoremlets v5-r23.1 bis v5-r23.4).

Ordner der Tests: `notes/research/hilbert_shift_felder_2026_11_24/<ordner>/` (je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe).

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r23.1 | H452 (k682) | `lesart_c1_begruenden_h452` | Ebenen-Zuordnung der Lesart C1 (Im Feld, Re Strom) folgt aus Prüfgleichung auf Stufe 0, S3 und H264, eindeutig für alle Kommutatorstufen bis 4; K1–K3, K5 erfüllt; K4 verletzt: drei Re-Klassen j_eff, nur j_eff = 0 trifft Z01 (s_b = +1), j_eff = 2 ist der Partner s_b = −1 | widerlegt nach dem Wortlaut (K4), weitgehend nicht blind |
| r23.2 | H453 (k683) | `klasse_j_ohne_z5_h453` | (t, ε) ↦ j_eff eindeutig und injektiv (6 von 6); die Bahn aus H430 schließt ε = − aus, legt j nicht fest; ohne Wahl der Re-Generation auf F′ ist t in 0 von 9 Varianten eindeutig; j_eff = 0 nur mit zwei Wahlen im Re-Sektor | widerlegt |
| r23.3 | H454 (k684) | `z5_zuordnung_h454` | a₀ Vielfaches von 30° (12 Zuordnungen aus H258), je Zuordnung dim 1, keine Mischung äquivariant (0 von 66); nach der Bahn 3 Möglichkeiten (t ∈ ℤ₃), 1 im Datenfenster | trägt teilweise (weitgehend nicht blind) |
| r23.4 | Entscheidung des Autors 05.12.2026 | `notes/research/Seed_Liste.md` | Z5 → Bit B4 (diskrete Wahl t ∈ ℤ₃, log₂3 ≈ 1,58 Bit); 6 Zahlen, 1 Bit, 9 Setzungen | Umordnung, keine Herleitung |

Kern: Die Ebenen-Zuordnung von C1 folgt aus Prüfgleichung, S3 und H264; die Klasse j im Re-Sektor legt der Bestand ohne Z5 nicht fest (0 von 9 Varianten). Z5 ist keine stetige Zahl, sondern eine diskrete Wahl aus drei Zuordnungen (a₀ = 30°, 150°, 270°); nur t = 0 liegt im rückwärts bestimmten Datenfenster (Verträglichkeit, kein Test). Die Streichungen von B1 und B2 hängen an dieser Wahl (t = 0). Die Wahl t = 0 ist nicht aus dem Bestand hergeleitet; OP4 bleibt offen.

Bilanz H452–H454 im Rundentext, Unterabschnitt „balance of the strand H452--H454 and the carry of Z5 as B4“. Hergeleitet / gesetzt / nachträglich: Tabelle im Rundentext.
Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r24.
