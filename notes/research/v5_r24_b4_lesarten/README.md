# v5-r24: Lesarten hinter B4, Sektor-Transport, S8 im Re-Sektor, Strom oder Feld, Bahn gegen Spiegel (H455–H459)

Runde ohne eigene Rechnung. Festgehalten werden fünf Tests vom 05.12.2026, jeder mit Vorab-Notiz vor der Rechnung (Commits f89083a2 für H455, 24a19f94 für H456, ba2fd1a1 für H457, ac075d9e für H458, f1ce2942 für H459), und eine Bilanz. Register v5.9.0 und v5.10.0 unverändert. Seed-Liste: **6 Zahlen, 1 Bit, 9 strukturelle Setzungen** (unverändert; kein Eintrag sinkt). Rundentext: `rounds/v5_r24_round.tex` (Label `sec:v5-r24-b4-readings`, Theoremlets v5-r24.1 bis v5-r24.5).

Ordner der Tests: `notes/research/hilbert_shift_felder_2026_11_24/<ordner>/` (je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe).

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r24.1 | H455 (k685) | `t_null_sektor_transport_h455` | Kein Sektor-Transport aus dem Bestand (C-Spiegel, Winkelabbildung, Sektortausch L_j, J_B, gemeinsamer Versatz) legt t fest: jeder zulässige Transport erhält t; J_B unzulässig (nur Hälfte der Familie, ändert t); t = 0 nur mit Kopie nach Index und S8 als festem Wert | widerlegt (teilweise nicht blind) |
| r24.2 | H456 (k686) | `s8_re_sektor_h456` | S8 mit einem i gibt im Re-Sektor die Beziehung „Vorzeichen von x = Vorzeichen der Ablesung von Kopie 0“ (S8-R), nicht das feste Im-Vorzeichen −1; sie wählt den Zweig, nicht die Klasse; der Bestand zählt nach Massenrang; t ∈ {0, 1, 2} wörtlich, {0, 2} mit Zweig + | widerlegt |
| r24.3 | H457 (k687) | `strom_feld_ablesung_h457` | R_C1 (Im Feld, Re Strom) reproduziert den Im-Sektor, R_FF (beide Feld) ebenso; „Re liest den Strom“ folgt nur aus W1; S3 im Wortlaut ist zweigblind (Zweig + ⇔ einheitlicher Z₃-Versatz, W2); t = 0 eindeutig nur mit W4 („Ort 0 trägt die schwerste Kopie“) | widerlegt |
| r24.4 | H458 (k688) | `feld_lesart_t2_h458` | Feld-Lesart (t = 2, Reihenfolge g, Lage +88,87°) liegt ≥ 7,5σ neben der Messung; (t, ε, s_b) = (2, −, −1) ist die gespiegelte Z01 (δ_CP 258,5°); mit der Bahn (schließt ε = − aus) bleibt t = 0, rückwärts bestimmt | trägt teilweise (nach Wortlaut), weitgehend nicht blind |
| r24.5 | H459 (k689) | `bahn_spiegel_h459` | Die Bahn trennt g und g⁻¹ allein über das Vorzeichen von G im ψ-Faktor (16128 von 16128 Zeilen), nicht über die Zeitrichtung; die gespiegelte Lösung ist das K-Bild des −G-Partners (H434), nicht von Z01 | trägt teilweise (von der Vorab-Regel nicht abgedeckt), weitgehend nicht blind |

Kern (Bilanz im Rundentext, Unterabschnitt „balance of the strand H455--H459“):
- B4 (t ∈ ℤ₃) ist eine echte Setzung: Kein Sektor-Transport legt t fest; S8 mit einem i gibt die Ablesebeziehung (nicht das feste Im-Vorzeichen), gezählt wird nach Massenrang; Objekt der Ablesung (Strom oder Feld) und Zweig bleiben offen; t = 0 nur über Übertragungen, die Z5/H263 zurückgeben.
- Die Feld-Lesart (t = 2) ist durch Daten und Bahn ausgeschlossen, damit ist t = 0 **rückwärts bestimmt**, keine Herleitung.
- Der Bahn-Ausschluss von g⁻¹ ruht auf der Hand von G im ψ-Faktor (H300) und auf B4, nicht auf S6 allein; die gespiegelte Lösung (δ_CP 258,5°) ist das K-Bild des −G-Partners. Die Streichung von B2 bleibt mit diesem Vermerk.
- Seed-Liste unverändert (6 Zahlen, 1 Bit, 9 Setzungen). Register unverändert, OP4 offen.

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r25.
