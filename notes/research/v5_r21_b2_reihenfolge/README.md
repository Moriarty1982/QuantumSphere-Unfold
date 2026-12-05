# v5-r21: Reihenfolge der Re-Phasen, Prüfgleichung im Re-Sektor, Spannung κ aufgelöst, Bit B2 gestrichen (H446–H449)

Runde ohne eigene Rechnung. Festgehalten werden vier Tests vom 04./05.12.2026, jeder mit Vorab-Notiz vor der Rechnung (Commits im Rundentext und in den Ordnern), und die Entscheidung des Autors vom 05.12.2026, das Bit B2 aus der Seed-Liste zu streichen. Register v5.9.0 und v5.10.0 unverändert. Seed-Liste: **7 Zahlen, 1 Bit, 9 strukturelle Setzungen** (B2 entfallen; H446–H449 selbst lassen die Liste unverändert). Rundentext: `rounds/v5_r21_round.tex` (Label `sec:v5-r21-b2-order`, Theoremlets v5-r21.1 bis v5-r21.7).

Ordner der Tests: `notes/research/hilbert_shift_felder_2026_11_24/<ordner>/` (je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe).

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r21.1 | H446 (k676) | `strom_gerade_sa_h446` | B2 hängt nicht an SÂ (S4): Lage a(φ) und s_b in (N) und (G) gleich und unabhängig von der Fano-Geraden; kein exakter Z01-Treffer gibt den Partner | trägt teilweise (schwach) |
| r21.2 | H447 (k677) | `reihenfolge_re_stroeme_h447` | Klasse j = Zuordnung Kopie ↔ Kante, mit H263 j = 0; Umkehr der Reihenfolge = K ∘ (G → −G) ∘ (j → −j); genau eine Konfiguration (S, κ = 1, +G, g, j = 0), s_b = +1 | trägt teilweise |
| r21.3 | H448 (k678) | `h264_vorzeichen_re_h448` | Prüfgleichung legt im Re-Sektor nur das Strom-Vorzeichen s_J fest (für die Lage unsichtbar); die Reihenfolge g/g⁻¹ der Phasen bleibt frei | widerlegt |
| r21.4 | H449 (k679) | `spannung_kappa_h449` | Mit den echten Kommutator-Strömen sind Feld- und Stromebene der Prüfgleichung eine Gleichung; die Spannung κ = 1 gegen κ = 2 war ein Artefakt; unter S6, S8, H263 nur g, s_b = +1, kein Partner | trägt teilweise (Wortlaut des Kriteriums), Spannung aufgelöst |
| r21.5 | Berichtigung zu H446 Befund 1 | (H449 T2, T4) | Der Re-Sektor muss nicht auf einer Fano-Geraden liegen | Berichtigung |
| r21.6 | Berichtigung der Lesart von H447 | (H448, H449 T1) | B2 ist nicht das H264-Vorzeichen; Kommutator kehrt den Umlauf nicht um | Berichtigung |
| r21.7 | Entscheidung des Autors 05.12.2026 | `notes/research/Seed_Liste.md` | B2 gestrichen (7 Zahlen, 1 Bit, 9 Setzungen); Lesarten: Prüfgleichung im Re-Sektor, Lesart C1 (offen benannt) | Folgerung, rückwärts geprüft, nicht blind |

Kern: B2 ist von S4 getrennt (H446), die Klasse j folgt aus H263 (H447), das Strom-Vorzeichen ist unsichtbar (H448), die κ-Spannung war ein Artefakt unabhängiger Wahl von Ebene und κ (H449). Unter S6, S8, Z5/H263 mit der Prüfgleichung im Re-Sektor und der Lesart C1 bleibt nur die Reihenfolge g mit s_b = +1 (sin δ_CP = −0,980); der Partner braucht −G oder eine andere Kopie-Kante-Zuordnung. Das Vorzeichen von δ_CP ist Folgerung, rückwärts geprüft und nicht blind gegenüber den Daten. Die beiden Lesarten (Prüfgleichung im Re-Sektor, Lesart C1) zählen als Bestand und stehen offen vermerkt; OP4 bleibt offen.

Bilanz H446–H449 im Rundentext, Unterabschnitt „balance of the strand H446--H449 and the strike of B2“. Hergeleitet / gesetzt / nachträglich: Tabelle im Rundentext.
Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r22.
