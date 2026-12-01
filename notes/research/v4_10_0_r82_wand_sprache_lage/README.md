# v4.10.0-r82: Gründe für die Null-Wand gesucht, komplexe Sprache ℂ ⊕ ℂ⁷, messbare Phasen, Vorzeichenbit als Lage der Generationen (H281–H295)

Runde ohne eigene Rechnung; sie fasst vierzehn am 29.11.2026 nach der Veröffentlichung von v5.7.0 gerechnete Tests und Erkundungen zusammen.
Das Register von v5.7.0 (r80 mit r81.8) ist veröffentlicht und bleibt unverändert: keine Zeile und kein Wert bewegt sich.
Rundentext: `rounds/v4100_r82_round.tex` (an `sources/research/parts/v4100-post-release-layers.tex` angehängt, Label
`sec:v4100-r82-wall-language-position`). Entscheidung des Autors vom 29.11.2026 („weiter“ auf die Empfehlung aus H295).
H283 (Ganghöhe als Skala) lag beim Schreiben noch nicht auf `main` (PR #490) und ist als Nachtrag r82.16 ergänzt.

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r82.1 | H281 (k498) | Sektortausch ist eine Operation der Wand; Im = Verdrehung, Re = Spiegel gibt K = 2 cos 2φ; kein Zusammenhang erster Ordnung zwischen φ und β_sym | trägt teilweise |
| r82.2 | H282 (k499) | zwei Auslesen (von P, von der Seite), Faktor 2 bei u² = 0; mit φ-unabhängiger Auslese 0,548959 (−2,58σ) bzw. 0,537511 | widerlegt |
| r82.3 | H284 (k501) | kein Grund im Bestand für K = 2m; Rand der Stabilität mit Knick nur für die unendlich lange Kreis-Wendel und ein neues Prinzip | trägt teilweise |
| r82.4 | H285 (k502) | Routen aus r70.2(d) als Möbius-Abbildungen auf der Höhenlinie = Wandalgebra; K = 2 ⇔ gleiche Gewichte; Berichtigung zur Notiz H284 | trägt teilweise |
| r82.5 | H286 (k503) | Wandalgebra = Geschwindigkeitsgradienten, Q = −u²; Haftung ⇒ u² = 0; Zähigkeit nicht im Bestand | trägt teilweise |
| r82.6 | H287 (k504) | Nullteiler der Sedenionen = Drehung mit ruhendem Unterraum; blind: M = L_x L_y nilpotent (M³ = 0) für alle 336 Paare; Bilanz H284–H287 | trägt teilweise |
| r82.7 | H288 (k505) | Eingabe ½ = Gewicht des Spin-Lifts, G = −L(e₈)(½ + J), Rapidität ½ ln 3; Gewichte ½ : 1 eindeutig in 28 Wandmustern | trägt teilweise |
| r82.8 | H289 (k506) | Leck-Scherung: sl(2)-Tripel, ruhender Rest = Kern, erzeugt sl(7, ℂ); sieht die Kopien nicht; nicht die Wand zu M | trägt teilweise |
| r82.9 | H290 (k507) | 𝕊 = ℂ ⊕ ℂ⁷ mit Produktformel; Kopien = reelle Formen bei kπ/3; G = −i/2 auf ℂ⁷; Kandidatenmenge für φ leer | trägt teilweise |
| r82.10 | H291 (k508) | Messbarkeits-Satz: sichtbar ist, was die 24 diagonalen Automorphismen ℤ₃ × (ℤ₂)³ fest lassen; Vierer-Summen sind φ-blind | widerlegt (Vermutung), Satz ersetzt sie |
| r82.11 | H292 (k509) | Kern nicht um 45° gestreut: Koide hält ihn auf 0,3° scharf; β_sym keine Wahrscheinlichkeit | widerlegt |
| r82.12 | H294 (k511) | Richtungsphase nicht gemischt: Spektrum der geladenen Leptonen ist ein Eckpunkt | widerlegt |
| r82.13 | H293 (k510) | Ströme als Kommutatoren der Generationsfelder: Rest² = cos² 6δ; keine Gerade σ = +1 (1344/1344), Gerade σ = −1 (336/336) | trägt teilweise |
| r82.14 | H295 (k512) | ℂ-lineares Wörterbuch: σ unabhängig von L/R und von π; K_aK_b = ℓ·exp(6δ·2G)K_c; keine vierte Generation | trägt (verträglich) |
| r82.15 | Bemerkung | s = +1 (Setzung SÂ) ist unter den genannten Voraussetzungen gleichbedeutend mit der Lage „keine Gerade“; diese ist gesetzt, nicht hergeleitet; keine Registeränderung | – |
| r82.16 | H283 (k500), Nachtrag | Ganghöhe der gekräuselten Wand = π × Einheit der Wand (1/Spiegelstärke), keine eigene Länge; 0 von 36 Hierarchie-Vergleichen; r56 bleibt | widerlegt |

Prüfung: Guard-Linter (`scripts/qsc_audit/guard_linter.py`) meldet 18 Treffer, alle vom Muster „W_all“ am Wort „wall“ (falsche Treffer wie in r81 mit 20);
keine der fünf gesperrten Aussagen wird behauptet. Der Bau läuft in der CI („paired-documents“).
Quellen: Ordner `sektor_seite_h281/`, `normierung_lesart_h282/`, `ganghoehe_skala_h283/`, `k_gleich_2_h284/`, `rand_der_stabilitaet_h285/`, `stroemungslehre_h286/`,
`nullteiler_haftung_h287/`, `eingabe_halb_h288/`, `leck_scherung_h289/`, `komplexe_sprache_h290/`, `vierer_summen_h291/`, `kern_streuung_h292/`,
`lage_generationen_h293/`, `richtung_mischung_h294/`, `lage_vertraeglich_h295/` unter `notes/research/hilbert_shift_felder_2026_11_24/`.
Guards unverändert; OP1–OP5, C5, C6/T2 offen.
