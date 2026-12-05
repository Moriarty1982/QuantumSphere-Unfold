# v5-r25: Relative Orientation hinter B4, Drehrichtung in ψ, Hand von G, Kopplung W, Energiezweig, Wörterbuch, positive Energie, Auswahlregel, Überlapp-Energie (H460–H467)

Runde ohne eigene Rechnung. Festgehalten werden acht Tests vom 05.12.2026, jeder mit Vorab-Notiz vor der Rechnung (H460 Commit ff46d35c; H461 bis H467 stehen erstmals auf `main` in 12a1fda3, 0f234a5d, ce5dea22, ce5dea22, d6a3b7f8, def1f0d9, da39cb32), und eine Bilanz. Register v5.9.0 und v5.10.0 unverändert. Seed-Liste: **6 Zahlen, 1 Bit, 9 strukturelle Setzungen** (unverändert; kein Eintrag sinkt). Rundentext: `rounds/v5_r25_round.tex` (Label `sec:v5-r25-b4-orientation`, Theoremlets v5-r25.1 bis v5-r25.8).

Ordner der Tests: `notes/research/hilbert_shift_felder_2026_11_24/<ordner>/` (je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe). Maßgeblich ist je Ergebnis-Notiz der Abschnitt „## Urteil“, nicht der darunterstehende „Urteilsvorschlag“.

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r25.1 | H460 (k690) | `psi_drehrichtung_h460` | Drehrichtung +2π/3 im ψ-Faktor: σ = a·b einzige Invariante; G₂-Automorphismus A vertauscht beide Orientierungen; im Im-Sektor verdeckte Wahl (Etikett), sichtbar nur relativ Re gegen Im (B4) | widerlegt |
| r25.2 | H461 (k691) | `hand_g_orientierung_h461` | Gemeinsame Hand +G: σ_rel = b_R·b_I, +1 genau bei einem gemeinsamen g (Inhalt von B4); W, Kernanteil, Querströme trennen exakt, brauchen aber eine eigene Auswahl | trägt teilweise |
| r25.3 | H462 (k692) | `kopplung_w_h462` | W[G] = −(i/2)Σ⟨R_m, I_m⟩; „W ≠ 0“ ist „ein g“ umgeschrieben; Energie-Regel je nach Zweig für oder gegen W ≠ 0 | widerlegt |
| r25.4 | H463 (k693) | `energiezweig_h463` | Kein Energiezweig für (Re, Im) im Bestand; Z-a (+1,106) gegen Z-b (−0,5) für dasselbe Objekt; Berichtigung durch H465 (S6 übersehen), Urteil bleibt | widerlegt |
| r25.5 | H464 (k694) | `woerterbuch_sektor_teilchen_h464` | Wörterbuch Sektor ↔ Teilchen nicht ohne Wahl: Spin ohne Gegenstück, zwei Chiralitäts-Kandidaten; nachträglich: Lesart „positive Energie“ gäbe σ_rel = −1 tiefer (nicht nachjustiert) | widerlegt |
| r25.6 | H465 (k695) | `positive_energie_h465` | „Positive Energie“ nur als S6 im Ein-Teilchen-Raum; σ_rel = ±1 getrennte Hamiltonoperatoren, Energie wählt nicht; Berichtigung zu H463 | widerlegt |
| r25.7 | H466 (k696) | `auswahlregel_diskret_h466` | Keine Auswahlregel des Bestands (12 Zellen: 0 wirken, 9 nicht, 3 bedingt mit neuer Regel); (σ_rel, j) = relatives S₃-Element der Zuordnung Generation → Kopie | widerlegt |
| r25.8 | H467 (k697) | `ueberlapp_grundenergie_h467` | ov = −Re S_K, W = (i/2)S_K; Formen wählen verschieden; Minimum (+1, 0) = Phasengleichheit = Register-Konfiguration umgeschrieben; K4 für Z01 erfüllt | widerlegt |

Kern (Bilanz im Rundentext, Unterabschnitt „balance of the strand H460--H467“):
- Relative Orientierung Re/Im und Klasse j bilden ein relatives S₃-Element der Zuordnung Generation → Kopie; keine der acht Prüfungen legt es aus dem Bestand fest; B4 bleibt die Wahl eines relativen S₃-Elements.
- Strukturbefunde: W[G] = −(i/2)Σ⟨R_m, I_m⟩ = (i/2)S_K, Überlapp ov = −Re S_K. Im Zweig ++ mit Spinmittel liegt σ_rel = −1 tiefer, aber die Orientierungen sind getrennte Hamiltonoperatoren (unter dem G-Fluss erhalten); die Energie wählt nicht, kein Widerspruch zu Z01.
- Die Streichung von B2 bleibt und ruht auf B4 in dieser Lesart (einschließlich „ein g“) und auf der Hand von G in ψ.
- Seed-Liste unverändert (6 Zahlen, 1 Bit, 9 Setzungen). Register unverändert, OP4 offen.

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r26.
