# v5-r19: Vierter Bereich, Bit B2 und Energie-Leck M↔T (H421–H440)

Runde ohne eigene Rechnung. Festgehalten werden zwanzig Tests vom 04.12.2026, jeder mit Vorab-Notiz vor der Rechnung (Commits im Rundentext und in den Ordnern). Register v5.9.0 und v5.10.0 (v5-r18) unverändert. Seed-Liste durch die ganze Runde unverändert: **7 Zahlen, 2 Bits, 9 strukturelle Setzungen**; seit H406 ist kein Eintrag gefallen. Rundentext: `rounds/v5_r19_round.tex` (Label `sec:v5-r19-b2-leak`, Theoremlets v5-r19.1 bis v5-r19.20). H438, H439 und H440 stammen aus dem parallelen Thread (PR #700, gemergt); ihre Ordner liegen auf main.

Ordner der Tests: `notes/research/hilbert_shift_felder_2026_11_24/<ordner>/`.

## Strang 1: vierter Bereich, 45°-Brücke, Klammerungs-Bit

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r19.1 | H421 (k651) | `bruecke_45_h421` | Brücke „Dreierprodukt am Baum π/12 trägt Kernwinkel 45°“ exakt; τ dreht R₄ um 120°, alle Bahnsummen 0; symmetriefest nur die H293-Menge; Startgeneration bleibt gesetzt | trägt teilweise |
| r19.2 | H422 (k652) | `masse_waehlt_generation_h422` | Massenordnung der Kopien legt den Start fest (U₀ schwerste im Fenster); C ist τ-symmetrisch; es bleibt ein Klammerungs-Bit | trägt teilweise |
| r19.3 | H423 (k653) | `vierte_richtung_e7_h423` | generationsblinde Ladung ⇔ n₃ = ±e₇ in (N), auch Geraden ohne e₇ in (G); keine Regel im Bestand; S4 folgt nicht | trägt teilweise |
| r19.4 | H424 (k654) | `hand_klammer_h424` | Hand von G legt das Klammerungs-Bit nicht fest (Spiegelung bildet jede Klasse auf sich ab) | widerlegt |
| r19.5 | H425 (k655) | `zeitordnung_s6_h425` | Zeitordnung ordnet die Generationen; Bit wandert in sign(c) mit Lesart „Ankunft“ | trägt teilweise |

## Strang 2: Bit B2 und Vorzeichen von δ_CP

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r19.6 | H426 (k656) | `vorzeichen_c_h426` | nur sign(δ_I) zählt, sign(c) fällt heraus; Kette trifft nur +π/12 | trägt teilweise |
| r19.7 | H427 (k657) | `baum_gegen_dcp_h427` | Vorzeichen des Im-Baums und von δ_CP sind getrennte Bits; B2 dreht sin δ_CP bei gleichen Winkeln | widerlegt |
| r19.8 | H428 (k658) | `zweig_b2_masse_h428` | B2 = R∘K (Ort-Spiegelung mit Konjugation), spektrum-invariant | widerlegt |
| r19.9 | H429 (k659) | `versatz_brannen_h429` | Versatz j = k + 1 ist die Z₃-Klasse von δ_e, rückwärts bestimmt | trägt teilweise |
| r19.10 | H430 (k660) | `versatz_woerterbuch_h430` | Klasse und Versatz hergeleitet aus T ↔ g, Elektron auf g-fester Richtung, τ = ψ∘g, S8 (Versatz = ψ) | trägt |
| r19.11 | H431 (k661) | `b2_bahn_woerterbuch_h431` | Bahn-Wörterbuch baut nur Zirkulanten; Drehsinn von N̂ ist s_b; B2 = gemeinsame Umkehr | widerlegt |
| r19.12 | H432 (k662) | `re_sektor_woerterbuch_h432` | Re-Fluss: Reihenfolge g, Faktor 1; Klasse j frei; beide s_b passen | widerlegt |
| r19.13 | H433 (k663) | `re_liest_im_baum_h433` | nur Lesart C1 trifft Z01, Klasse j offen; B2 = relative Orientierung Re gegen Im | widerlegt |
| r19.14 | H434 (k664) | `chirale_kopplung_h434` | +G und S6 schließen den exakten Partner aus; offen C1 und Klasse j | trägt teilweise |
| r19.15 | H435 (k665) | `lesart_c1_h435` | Faktor ½ in Z01 = Feld gegen Strom; Ebenen-Zuordnung je Sektor nur im Re-Sektor | trägt teilweise |
| r19.16 | H437 (k667) | `neutral_als_strom_h437` | Ströme der geladenen Felder liegen auf einer Fano-Geraden, die Kopien nicht; neutrale Felder sind keine Ströme | widerlegt |

Kern: B2 = R∘K; Klasse des geladenen Sektors hergeleitet (H430); +G und S6 schließen den exakten Partner aus (H434); offen bleiben die Ebenen-Zuordnung je Sektor und die Klasse j im Re-Sektor. Messbar am Vorzeichen von sin δ_CP (Basis −0,980, Nachbar +0,982).

## Strang 3: Energie-Leck M ↔ T (H436, H438, H439, H440)

| Teil | Test (Skript) | Ordner | Inhalt | Urteil |
|---|---|---|---|---|
| r19.17 | H436 (k666) | `leck_m_t_h436` | Leck = Dualitätsdrehung, im Fluss unsichtbar, Rückleck = S1-Bild, Energie exakt erhalten, keine Skala | widerlegt |
| r19.18 | H438 (k668) | `jb_sprung_austausch_h438` | J_B = D ∘ Schub(2η_M), tauscht Impuls b₃u im J_B-Paar; weder Vorzeichen noch Skala | widerlegt |
| r19.19 | H439 (k669) | `vorzeichen_lage_h439` | Vorzeichen nur über sign(c)·r_A mit neuem σ; im Mittel keine Kraft (J_B² = 1) | trägt teilweise |
| r19.20 | H440 (k670) | `schwankung_zweite_ordnung_h440` | Schwankungen zweier J_B-Paare binden mit festem Vorzeichen (−J²/(4Γ) + …, unabhängig von σ), kein mittlerer Impuls; Kraft braucht Abstandsprofil, Skala braucht Γ und Volumen (gesetzt) | trägt teilweise |

H438, H439 und H440 stammen aus dem parallelen Thread (PR #700, gemergt); ihre Ordner liegen unter `hilbert_shift_felder_2026_11_24/` auf main.

Bilanzen der Setzungen (H418–H423, H432–H435, B2 H426–H437, Leck H436/H438/H439/H440) im Rundentext, Unterabschnitt „balance of the settings“.
Hergeleitet / gesetzt / nachträglich: Tabelle im Rundentext. Nur H430 trägt; kein Seed-Eintrag fällt.
Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r20.
