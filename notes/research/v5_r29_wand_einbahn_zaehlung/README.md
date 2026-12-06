# v5-r29: Karte der Setzungen, Wand zu M und ihre Seiten, Fixpunkt P, S6 in der Spiegel-Lesart, Einbahn-Wand und getragene Zustände (H478–H490)

Runde ohne eigene Rechnung. Festgehalten werden dreizehn Tests vom 05. und 06.12.2026, jeder mit Vorab-Notiz vor der Rechnung (H478 46f618b, #757 3a353b9; H479 3bf8672, #758 ad4156f; H480 0affaad, #759 814f954; H481 d8cf50e, #760 cdfe6d2; H482 eaec8d5, #761 443d292; H483 cf1f4b8, #762 e21c149; H484 ea75524, #763 1be02c1; H485 5dd2c3c, #764 3f7226b; H486 ce79ea3, #766 44ed6d7; H487 d142f34, #767 9f55c47; H488 d020c9c, #768 f080ce5; H489 233aa7b, #769 daa461e; H490 1bcb38d, #770 e382344; die Vorab-Hashes von H478 und H479 stehen so in den Ergebnis-Notizen, sind aber im vorliegenden Verlauf kein Objekt, die Squash-Merges sind angegeben), und eine Bilanz. Register v5.9.0, v5.10.0 und v5.11.0 (v5-r28) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: `rounds/v5_r29_round.tex` (Label `sec:v5-r29-wall-oneway-counting`, Theoremlets v5-r29.1 bis v5-r29.13).

Ordner der Tests: `notes/research/hilbert_shift_felder_2026_11_24/<ordner>/` (je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe, ab H484 auch eine Textprüfung der Fundstellen). Maßgeblich ist je Ergebnis-Notiz der Abschnitt „Urteil“.

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r29.1 | H478 (k708) | `setzungen_wurzel_h478` | Karte der Setzungen: drei getrennte Probleme (Z2, C1, u² = 0), kein gemeinsamer Punkt; der 45°-Strahl spielt in K2 und K3 keine Rolle | widerlegt |
| r29.2 | H479 (k709) | `ruhender_strahl_wand_h479` | in D1: W′ ⇔ Z2 und u² = 0, ruhende Strahlen nur ±45°; unter DW ruht kein reeller Kern-Strahl | trägt teilweise |
| r29.3 | H480 (k710, Erkundung k711) | `horizont_seiten_h480` | Casimir und glatt = geometrisches und arithmetisches Mittel beider Seiten; κ tauscht die ruhenden Seiten, kehrt G nur auf dem Kern um; Teil E Tachyon am Horizont (Erkundung) | (a) Herleitung widerlegt, (b) Darstellung trägt |
| r29.4 | H481 (k712) | `seitentausch_frametausch_h481` | „fest unter κ und J_B“ = richtungsneutrale Moden, 2j + 1 mit Zentralisator (β = 0,6045), nicht der Kern | widerlegt |
| r29.5 | H482 (k713) | `multiplett_enden_h482` | an der lichtartigen Wand ruht je Einbahn ein Ende der Leiter, zusammen genau zwei, nur die Kern-Moden harmonisch; für M bleibt „lichtartig“ gesetzt | trägt teilweise |
| r29.6 | H483 (k714) | `fixpunkt_p_h483` | derselbe Frame-Zustand für M und T nur bei P (zwei je Spin); jedes Paar {t, 1/t} gibt Gewicht 2; Kern-Paar = drittes Paar der Vierergruppe (κ, J_B, κ·J_B) | trägt teilweise |
| r29.7 | H484 (k715) | `viertelphase_paare_h484` | V führt P-Paar exakt in Kern-Paar über (J_B ↦ κ·J_B, Q_M ↦ Q_E), keine Symmetrie von Leiter, G, Produkt | trägt teilweise |
| r29.8 | H485 (k716) | `s6_spiegel_lesart_h485` | „positive Frequenz“ ↦ „abklingend“, Partner vom Seitentausch; Abkling-Regel nicht im Bestand | trägt teilweise |
| r29.9 | H486 (k717) | `tiefe_fluss_jb_h486` | Schub von J_B = Schub R → M (nicht D); Zählung mit Abklingraten gibt ½ ln 3 (Summe = 1, Intensität, β = Tiefe gesetzt) | trägt teilweise |
| r29.10 | H487 (k718) | `summe_eins_h487` | Faktor 1/3: Summe = 1 ⇔ Gewicht 2; 1/3 aus der Eingabe ½; zwischen den P-Zuständen nur im Kanal J_B | trägt teilweise |
| r29.11 | H488 (k719) | `wand_kanal_h488` | an der Einbahn wirkt der Kanal des Bestands auf der Kern-Ebene als J_B; ohne Einbahn nur −1 | trägt teilweise |
| r29.12 | H489 (k720) | `einbahn_aus_s6_h489` | Einbahn ⇔ scharfe Frequenz von G (𝕆 ⊗ ℂ, 𝕊 ⊗ ℂ); ruhend ist der Kern-Zustand der anderen Frequenz; 45°-Strahl folgt nicht | trägt teilweise |
| r29.13 | H490 (k721) | `ruhend_getragen_h490` | die zwei getragenen Zustände = Gewicht-2-Paar aus H474; S6 und S1 geben zwei Reihen, Summe 1 | trägt teilweise |

Kern:
- Die „Halb“-Setzungen sind drei Probleme (Spiegelung des Kerns, Kern statt Richtungen, ruhender Strahl der Wand), kein gemeinsamer Punkt (H478). In der Spiegel-Lesart D1 sind Z2 und u² = 0 zusammen W′; unter dem G-verträglichen Wörterbuch DW ruht kein reeller Kern-Strahl; D1 und DW unterscheiden sich um die Viertelphase (H479, H484).
- Casimir und glatte Fläche sind Mittel über beide Seiten, der Unterschied ist das Gewicht; „fest unter Seitentausch und Frame-Tausch“ wählt das ganze Multiplett (H480, H481). An einer lichtartigen Wand ruhen genau die zwei Enden (H482); der gemeinsame Zustand für M und T ist nur bei P eindeutig, die Kern-Moden von C1 sind das dritte Paar (H483, H484).
- Kette H485–H490: Einbahn-Wand, Lesen der getragenen Zustände gegen den ruhenden Bezug, S6 und S1 geben zwei Reihen, Faktor 1/3 aus der Eingabe ½, Summe 1; gesetzt bleiben Bezug, Normierung, β = Tiefe, Spiegel-Lesart D1 bzw. S6 für Wand-Erzeuger, Wahl von J_B.
- ½ ln 3 ist Alternativlesart (nicht blind, H271); das Register bleibt beim Zählpostulat mit Casimir-Fläche (β_sym = 0,5494056). OP1 bleibt offen.
- Berichtigungen: H483 schärft H481 (Urteil bleibt); H486 berichtigt die Suche in H485 K4(c) (der Schub des Beobachters ist im Bestand der Fluss längs J_B); Abweichungen von Vorab-Notizen in H483 (Wörterbuch) und H487 (Verhältnisformel) offen vermerkt, Kriterien unverändert.

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r30.
