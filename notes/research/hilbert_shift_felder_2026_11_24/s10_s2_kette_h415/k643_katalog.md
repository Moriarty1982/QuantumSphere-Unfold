# k643 Katalog (Teil B, H415): welche Stärke m der Bestand für Zählung und HC benutzt

Stand 04.12.2026. Pfade relativ zu `notes/research/hilbert_shift_felder_2026_11_24/`, außer `Seed_Liste.md` (`notes/research/`).
Gesucht wurde nur nach der Stärke m (auch κ, μ, σ, ε) und nach der Verwendung von S10 und S2. Die Fundstellen stehen vor der Rechnung in Teil C.

## Festlegung der Lesarten K4 (vorab, vor der Ausführung von Teil C)
- (i) Gewichte aus der Erwartung ⟨z⟩: w_j = (1 + m·⟨z_j⟩)/2 mit ⟨z_j⟩ = Erwartung von z über alle Verläufe (Ensemble) vor Schritt j, Rekursion von ⟨z_0⟩ = 0.
- (ii) Zählung über Stromwechsel: T = erster Schritt n ≥ 2, an dem z das Vorzeichen wechselt oder null wird; p_k := P(T = k + 1); zusätzlich die Tail-Summe P(T > k + 1).
- (iii) Zählung über die Norm des Zweigs: Term = Norm² des Verlaufs „k + 1 gleiche Ausgänge“ mit den Norm-Koeffizienten c±² = 1/(2 cosh 2κ) aus H359 A auf dem reellen Feld.
- Unsicher operationalisiert: (iii) war in der Vorab-Notiz nur als „Norm des Zweigs“ benannt; meine Fassung fällt exakt mit K1 zusammen (Born-Gewicht = Normanteil). Eine andere Fassung (Norm in erster Potenz) steht nur als markierter Bericht (iii-b) in der Ausgabe. Auch (ii) (Definition des Stromwechsels) ist meine Wahl.

## 1. Welche Stärke wird benutzt
| Stufe / Ort | Stärke | Fundstelle |
|---|---|---|
| H324, erster Stoß aus HS(0) | jede Stärke m gibt exakt ½ : ½ (z = 0) | `stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md:29` |
| H324, M als Zustand nach einem Ausgang | m = 2ε/(1 + ε²); ε = β_sym gibt m = 0,8440405 (= Relativgeschwindigkeit aus H319); „keine dieser Zahlen ist im Bestand als Stärke eines HC ausgezeichnet“ | `stoss_entscheidung_h324/Ergebnis_H324_Stoss_Entscheidung.md:70`, `:99-101` |
| H324, Alternativlesart ε = ½ | m = ⅘ (nachträglich) | `…H324….md:100-101`, `:115` |
| H343, Schritt des Materie-Frames | m = 2β/(1 + β²) = 0,8440 | `zeit_fliessen_h343/Ergebnis_H343_Zeit_Fliessen.md:36` |
| H345, Rechnung (Skript) | mM = 2·BETA/(1 + BETA²) (BETA = 0,5494056); μ = artanh mM = 2 artanh β_sym; Testwerte m = 0,2 (Kette als Uhr) und 0,6 (Kraus-Probe) | `zeit_feld_hc_h345/k572_test_h345.py:41`, `:159-160`, `:171`, `:212` |
| H345, Feldgleichung | m = tanh(2|κ|), κ = cσ(½ + T₈): Kern κ = +3cσ/2, Richtungen κ = −cσ/2; Tiefe zu M: cσ = 2 artanh β_sym (Richtungen), ein Drittel davon (Kern) | `zeit_feld_hc_h345/Ergebnis_H345_Zeit_Feld_HC.md:29`, `:88` |
| H356, Zählung gegen HC-Kette | Katalog m ∈ {0, β_sym, 2β/(1 + β²), 1/√3, ½, ⅓}; schiefe Kette nur bei m = 0 geschlossen; „Der Bestand enthält keine Regel, die M eine solche Kette zuschreibt.“ | `zaehlregel_hc_shift_h356/Vorab_H356_Zaehlregel_HC_Shift.md:41`; `zaehlregel_hc_shift_h356/Ergebnis_H356_Zaehlregel_HC_Shift.md:22-24`, `:47-49`; `k584_test_h356.py:73` |
| H358 | kein schiefer erster Stoß; V5: m₁ = 0,09881 (rückwärts bestimmt); alle Kraus-Gewichte (1 + mz)/2 liegen ≥ 17 % daneben | `erster_stoss_schief_h358/Ergebnis_H358_Erster_Stoss_Schief.md:36-39`, `:52-53` |
| H359 A/D | Gewichte (1 ± mz)/2 aus Stromerhaltung; in Teil D wird m = 0,5494056 (= β_sym, nicht m_M) gesetzt; μ = artanh m | `hc_gewichte_h359/k587_test_h359.py:218`; `hc_gewichte_h359/Ergebnis_H359_HC_Gewichte.md:14`, `:16`, `:20-22` |
| r67 / H165 | Überlappform: Σ 2β^{4j} bzw. 2β^{2k}, β = β_sym als Überlapp, nicht als HC-Stärke | `v4_10_0_r67_zaehlpostulat/README.md:11`; `…H356….md:24` |
| H380 | HC-Stärken des Bestands als Parameter genannt: m = ⅘ und m = 2β/(1 + β²) | `kern_hc_halb_h380/Vorab_H380.md:39` |

Befund (Katalog, ohne Rechnung): Für die Zählung von M nennt der Bestand **keine** feste Stärke. Er nennt zwei Zahlen für „M als HC-Zustand“, β_sym = 0,5494056 (H356-Liste, H359 D) und m_M = 2β/(1 + β²) = 0,8440405 (H324, H343, H345), und die Kern-Stärke tanh(3·artanh m_M) = 0,99879 (H345/H359, Fassung „wie die Tiefe“; ob 3μ oder μ/3 hängt an der Festlegung der Tiefe σ, H345 Teil F nennt beides). Die Stärke 0 steht nur als „erster Stoß aus z = 0 ist fair“ (H324).

## 2. Wo S10 und wo S2 benutzt werden
| Ort | S10 (Strom erhalten, Gewichte (1 ± mz)/2) | S2 (Gewicht 2 je Spin, Casimir-Fläche) | Fundstelle |
|---|---|---|---|
| Messung / Bornsche Regel | ja: Bornsche Regel „ist dann Folge, nicht Annahme“; Gewicht = Normanteil | nein | `hc_gewichte_h359/Ergebnis_H359_HC_Gewichte.md:21-24` |
| Zählung von M (Register, Z1 = β_sym) | nein | ja: Postulat; Z1 hängt an S2 | `Seed_Liste.md:15`, `:35` |
| Erhaltungssätze der Feldgleichung | geben ½ : ½ (nicht S10) | – | `hc_gewichte_h359/Ergebnis_H359_HC_Gewichte.md:15`, `:30-34` |
| Zählregel gegen HC | nur Vergleich: schiefe Kette schließt nicht | glatte Fassung = faire Kette | `zaehlregel_hc_shift_h356/Ergebnis_H356_Zaehlregel_HC_Shift.md:9-10`, `:22-24` |
| Vorhersage-Register | Register enthält nur das Ergebnis aus S2/Z1 (β_sym); kein Eintrag nutzt S10 (laut Seed_Liste; Register-Datei selbst nicht gelesen) | s. oben | `Seed_Liste.md:15`, `:43` |

## 3. Steht irgendwo eine Regel, welche in welchem Bereich gilt?
Nein, soweit gelesen. Die Spannung ist benannt, aber nicht entschieden: „Faire Kette (glatte Zählregel, H356) gegen stromerhaltende Kette. Beide zugleich gehen nur bei z = 0.“ (`hc_gewichte_h359/Ergebnis_H359_HC_Gewichte.md:63-64`, auch `:30-34`: „Das ist eine Einordnung, keine Herleitung“). H356 sagt ausdrücklich, der Bestand enthalte keine Regel, die M eine HC-Kette zuschreibt (`…H356….md:47-49`). H324 nennt die Stärke des ersten Stoßes „gesetzt“ (`…H324….md:113-114`). Eine Bereichsregel (Zählung bei m = 0, Messung bei m ≠ 0) wurde nicht gefunden.

## Nicht gelesen
- `sources/research/parts/*.tex` (Rundentext r67, r67.P, H165-Notiz im Wortlaut); r67 nur über `README.md:11` und H356 zitiert.
- `register_v5_9_0.json` und die Register-Runde r75/v5-r05; Aussage zum Register nur aus `Seed_Liste.md`.
- H316 (`naehe_casimir_h316/`), H355 (außer einzelnen Zeilen), H360–H364, H367–H370, H373, H386, H387 und das Ergebnis von H380 nur in einzelnen Zeilen; H343 nur Zeilen 25–50.
- `k587b_gegenprobe.wl` nur die Zeilen zur Familie w(η); `k551_test_h324.py` nur Zeilen 26–73.
- Wiki-Seiten, MCP-Server `qsc-qam` (nicht verwendet), Ledger der Runden.
