# k631 · Katalog A (H403): Verwendungen von W, Arbeitspunkt (3g, −g), z = 3g, v ∝ (1, 1, √2), χ = √2 g und „3:1“-Kanalstärken im Bestand

03.12.2026, Katalog ohne Urteil. Suche: `git grep -a -n` in `sources/`, `notes/`, `analysis/`, `wiki/`, `paper/`, `llm/`, `audits/`, `release/` mit den Stichworten „W-Vermittler“, „W mediator“, „working point“, „Arbeitspunkt“, „z = 3g“, „(3g“, „√2 g“, „sqrt2 g“, „3:1“, „3 : 1“, „(1, 1, √2)“, „Zweikanal“, „two-channel“, „Viertelphase“, „quarter phase“, „¼, ¼, ½“; danach Treffer einzeln gelesen. Zeilennummern nach dem Stand von `claude/project-thread-cfwpvo`. Binärtreffer (PDF, PNG) sind Fehltreffer.

**Was „W“ hier ist.** W ist der Viertelphasen-Operator W = P₊ − iP₋ = diag(1, −i) in der Koide-Portbasis (HC-Viertelphase; Companion v5-r09, `sources/research/parts/v5-research-layers.tex` Z. 2804, 2851–2870). Die Größen dieser Liste (Arbeitspunkt (3g, −g), Kreuzblock M = {{3, −3}, {−1, −1}} mit Singulärwerten 3√2 : √2, Vektor v = (1, 1, √2)/2, χ = √2 g) sind Anforderungen an einen Vermittler, der W liefern würde. Sie stehen nur in der W-Kette.

**Kette** = Erkundungen W-Vermittler/HC-Viertelphase, H379–H402, Runden v5-r09/v5-r10 samt Rundenkopien. **Außerhalb** = alles andere.

## 1. Zählung

| Gruppe | Dateien mit Treffer | Hängt ein Ergebnis außerhalb der Kette an W? |
|---|---|---|
| Kette (Abschnitt 2) | 90 (85 in den Testordnern H379–H402 einschl. Skripten und Ausgaben, 5 in Rundenquellen) | – |
| Außerhalb, Wiedergabe der Kette (Abschnitt 3) | 17 (8 Wiki-Seiten, 6 Paper-Dateien, `Seed_Liste.md`, `llm/Uebergabe.md`, `AGENTS.md`) | nein, nur Berichtsform |
| Außerhalb, anderer Gegenstand (Abschnitte 4, 5) | OP5-Triadenblock (6 Stellen), ein OP5-Beispiel, G-Verhältnis 3:1 (≈ 20 Dateien) | nein |

Ergebnis des Katalogs: Außerhalb der W-Kette gibt es **keine** Stelle, die den Arbeitspunkt (3g, −g), z = 3g, v ∝ (1, 1, √2), χ = √2 g oder die W-Kanalstärken 3:1 als Eingabe für ein eigenes Ergebnis verwendet. `wiki/Pruefbare-Vorhersagen.md:22`: die Viertelphase W steht nicht im Vorhersage-Register; `notes/research/Seed_Liste.md`: kein Eintrag hängt an W (alle Zeilen „Zahl gleich“).

## 2. Innerhalb der W-Kette

Spalten: Stelle | Größe, die gebraucht wird | wofür. „sig.“ = der Quotient wird mit Vorzeichen gebraucht, „unsig.“ = nur als Betrag.

| # | Fundstelle (Datei:Zeile) | gebrauchte Größe | wofür / was hängt daran | sig. |
|---|---|---|---|---|
| K1 | `kern_hc_halb_h380/Erkundung_HC_Viertelphase.md:1–20` | W = diag(1, −i) selbst (Ziel); bedingte Schaltung 4,85 % | Konstruktion von W im Schaltungsmodell | – |
| K2 | `kern_hc_halb_h380/Erkundung_W_Vermittler.md:3–17` | Kreuzblock M = {{3,−3},{−1,−1}}, Rang 2, Singulärwerte 3√2 : √2 (**3:1 unsigniert**), Kreuzquotient K = −1 | Rangbedingung für Vermittlung (mindestens 2 separable Beiträge) | nein (Singulärwerte), Kreuzquotient −1 signiert |
| K3 | dieselbe Datei, Z. 23–27 (Z. 27 „Verhältnis der Singulärwerte 3:1“) | 3:1 als Verhältnis der Singulärwerte | Prüfsignatur für den Zwei-Sonden-Zeugen | nein |
| K4 | dieselbe Datei, Z. 36–43 („M R = diag(3√2, −√2)“, Z. 38/43) | **signiert** (3√2, −√2) | zwei Austauschkanäle, Zeitentwicklung bei t = π/(4√2) | ja |
| K5 | dieselbe Datei, Z. 62 („Kanalstärken … gegen 3:1 prüfen“; Z. 59–63 Polpaarmodell) | zwei vermittelte Kanalstärken g²/d gegen **3:1** | Diagnose am symmetrischen Polpaarmodell (Prüfvorschlag, keine Messreihe im Bestand) | nein (Stärken positiv) |
| K6 | dieselbe Datei, Z. 77–82 (Schur diag(g + v²/(z−ε), −g); Z. 79: (3g, −g) bei v²/(z−ε) = 2g; Z. 82 Ausgabe {{3g,0},{0,−g}}) | **signierter Zweikanalquotient (3g, −g)**, Arbeitspunkt z = 3g | effektiver Zweikanalblock der Sonden | ja |
| K7 | dieselbe Datei, Z. 84–89 (Dreisonden-H, Vektor (1, 1, 2) Z. 86, det(3g − H) = 8g²(2g − ε) Z. 89); Z. 91–93 (Nullmode, ε = 2g, Eigenwerte 3g und 0) | Arbeitspunkt z = 3g als Eigenwert, ε = 2g, Gewichte (⅓, ⅓, ⅔-Norm) | Diagonalenergie der dritten Sonde | ja (3g, −g) |
| K8 | `sources/research/parts/v5-research-layers.tex:2864–2873` (v5-r09.4) | Kreuzblock 3:1; Schur (3g, −g); det(3g − H); Nullmode ε = 2g | Rundentext der Erkundung | gemischt |
| K9 | `w_nullmode_koframe_h381/Vorab_H381.md:1,10,11,15,18,19,28,32,40`; `Ergebnis_H381.md:1,13,20,27,45,55`; `k609_test_h381.py` (3), `k609_out.txt` (2), `k609b_*` | Nullmode ε = 2g des W-Vermittlers; (3g, −g) als Ziel | H381: legt die Sonden-Koframe ε = 2g fest? (Befund: nein) | ja |
| K10 | `zwei_drittel_h379/k607b_out.txt` (1 Treffer); H379/H380-Ergebnisse (`kern_hc_halb_h380/`) | Ursprung des Arbeitspunkts: „aus H379/H380 übernommen“ (Z. 3064 der Runde) | Einstellung der Zielgröße | ja |
| K11 | `w_spinbilanz_triade_h382/Vorab_H382.md:1,10,11,18,30,36,37,45,52`; `Ergebnis_H382.md:1,13,19,20,22,27,36,44–46,49,50`; `k610_test_h382.py` (15), `k610_out.txt` (14), `k610b_*`, `k610c_*` | z = 3g gegen z = g + √2 χ; ε = g aus Spinbilanz; **χ = √2 g**; W-Kurve χ² = g(3g − ε); v = (1, 1, √2)/2, Ω_△ = −g + 4g\|v⟩⟨v\| (nachträglich) | Schnittpunkt (ε, χ) = (g, √2 g) der Entartungskurve mit der W-Kurve | ja (Arbeitspunkt z = 3g) |
| K12 | `w_rang_eins_vermittler_h383/Vorab_H383.md:7,8,12,27,41,44`; `Ergebnis_H383.md:1,9,11,14,17,18,20,52,53`; `k611_test_h383.py`, `k611_out.txt`, `k611b_*` | W-Kanalquotient erzwingt b² = 2a² (Rang eins, w = (a, a, b)); v ∝ (1, 1, √2) | Frage, ob der Bestand die Rang-eins-Form liefert | ja |
| K13 | `w_vektor_quelle_h384/Vorab_H384.md:1,7,22,23`; `Ergebnis_H384.md:1,49`; `k612_*` | v = (s + e₃)/√2 = 45°-Zustand der geraden Triaden-Ebene; Kanalrest −λ² cos²κ cos 2κ | Vergleich mit Z2-Spiegel (Kern-45°) | ja |
| K14 | `z2_w_gemeinsam_h385/Vorab_H385.md:35`; `Ergebnis_H385.md:52`; `z2_frame_tausch_h386/Ergebnis_H386.md:32`; `z2_vorzeichen_kondensation_h387/k615_out.txt` (11); `kompensator_j_lesart_h388/k616_*`; `kanal_symmetrie_h390/k618b_out.txt` | Verweise auf das W-Ziel/Arbeitspunkt; Kernspiegel L8·C gegen Triaden-Spiegel | Strang Z2/Kompensator; W nur als Gegenstück | teils |
| K15 | `kern_triade_abbildung_h393/Vorab_H393.md:8,25,28`; `Ergebnis_H393.md:34,57`; `k621_katalog.md` | C ↔ S, L8·C ↔ J_v; v = 45°-Zustand | Abbildung Kern → Triade | – |
| K16 | `austauschslots_op5_h394/Vorab_H394.md:12,34,46,52,55,63,64`; `Ergebnis_H394.md:12,13,15,39,43,64,71,72,77,83,87,96,106`; `k622_katalog.md` (2); `k622_test_h394.py` (6); `k622_out.txt` (23) | χ/g = √2, ε = (n−1)g, Spektrum {3g, −g (N−1 mal)}; v als Gleichvektor mit zwei zusammengelegten Moden | native Quelle für χ/g; W-Punkt ⇔ dim Ψ_⊥ = 2 | ja |
| K17 | `psi_perp_kern_h395/Vorab_H395.md:7,17,19,30,32,36,37,44`; `Ergebnis_H395.md:11,20,21,26,29,30,36,37,47,49,54,71,74,90`; `k623_test_h395.py` (23), `k623_out.txt` (67) | w ∝ (1, 1) = Kern-45° aus J_B; Gewichte ¼, ¼, ½; ε = g; W-Punkt bei 0° (C) | Ψ_⊥ = Kern, innerer Block g·J_B | ja |
| K18 | `mehrkern_ablesung_h396/Vorab_H396.md:1,7,10,19,27,31,40`; `Ergebnis_H396.md:1,12,14,34,52,62,74,84`; `k624_katalog.md`, `k624_test_h396.py`, `k624_out.txt` (29), `k624b_*` | g(J₄ − 1) = Spektrum (3g, −g, −g, −g) auf vier Moden; W-Punkt | Mehrkern-Bilinearform | ja |
| K19 | `vierheit_kopien_w_h397/Vorab_H397.md:1,30`; `Ergebnis_H397.md:1,18,48,78,97`; `k625_*` | Gewichte (¼, ¼, ½) aus dem Führungsvektor (1, 1, 1, 1)/2 nach Zusammenlegen eines Paares | vier Kopien = zwei Sonden + Kerndublett? | ja |
| K20 | `dublett_kern_einbettung_h398/*` (Ergebnis 54,56,71; Vorab 47); `d4_s4_kopien_h399/*` (Ergebnis 67,72,74,92,100; Vorab 69; `k627_out.txt` 1) | Verweise auf W-Punkt/Vierheit | Einbettung des H147-Dubletts; D4 → S₄ | – |
| K21 | `eigenanteil_spurfrei_h400/Ergebnis_H400.md:16,68–70,75,84,87,89,110`; `Vorab_H400.md:7,14,15,19,33,34,40,57,59,70,72,83`; `k628_test_h400.py:115,269`; `k628_out.txt:173` | **W-Spektrum ½(3, −1, −1, −1) = L(e₈)·G, spurfrei**; W-Quotient 3 : −1 = 3:1 von G **in der L-Lesart** | Abzug des Eigenanteils = Spurfreiheit des Erzeugers | ja (nur L) |
| K22 | `l_statt_r_h401/Ergebnis_H401.md:27,67,73,75,81,84,95`; `Vorab_H401.md:7,22,27,30,61` | signierter Quotient −3 nur relativ zu L; relativ zu R (Uhr von G, H345) +3 (Lesart A/B, H267) | L statt R bei der Ablesung von G; S7-Spannung | ja |
| K23 | `kern_zuordnung_w_h402/Ergebnis_H402.md:61,67,69,80,89`; `Vorab_H402.md:9,32,57`; `k630_katalog.md` | Lesart (I) Vier-Moden gegen (II) Kern + 3 Generationen: unverträglich; (3g, −g) „aus H379/H380“ | Zuordnung von W | ja |
| K24 | `v5_r09_faire_haelfte_viertelphase/README.md:3,11,15`; `rounds/v5_r09_round.tex:12,13,79,82,92,94,98–101,123,126,128,163,181,198` | Rundenwiedergabe von K1–K9 | Runde v5-r09 | gemischt |
| K25 | `v5_r10_w_vermittler_kompensator_z2/README.md:1,4,8`; `rounds/v5_r10_round.tex:3–5,9–11,32,43,49,50,53,60,61,63,84,205,229,248` | Rundenwiedergabe K11–K14 | Runde v5-r10 | gemischt |
| K26 | `sources/research/parts/v5-research-layers.tex`: 2775–2785 (Zweck), 2804 (xxxiv), 2851–2873 (r09.3/r09.4), 2895–2900 (r09.5/H381), 2935, 3035–3043, 3062–3098 (Einstellung xxxvi, r10.1(a–d): z = 3g, χ = √2 g, Ω_△ = −g + 4g\|v⟩⟨v\|), 3100–3125 (r10.3), 3237 (Tabelle), 3261, 3280 | Arbeitspunkt (3g, −g) „gesetzt, aus H379/H380 übernommen“ (Z. 3064); Zeile 2953 Tabelle (3:1, rank 2) | Companion-Text der Kette | gemischt |

Die Gewichts- und Arbeitspunktgrößen kommen ausschließlich in K6–K8, K11–K13, K16–K19, K21–K23 vor. Der **unsignierte** Quotient 3:1 erscheint in K2, K3, K5 (Singulärwerte bzw. Kanalstärken) und in K21 (3:1 von G).

## 3. Außerhalb der Kette: Wiedergabe

Diese Stellen geben die Kette im Bericht wieder. Sie verwenden W, (3g, −g), z = 3g, χ = √2 g oder v nicht als Eingabe für ein eigenes Ergebnis.

| # | Fundstelle (Datei:Zeile) | gebrauchte Größe | wofür | sig. |
|---|---|---|---|---|
| A1 | `wiki/Forschungsstand.md:29,33,37,41,77,79,81,83,85,89,99–109,114–118` | Arbeitspunkt, χ = √2 g, ε = g, v, Viertelphase W, ε = 2g | Wiedergabe von H381–H396 | wie Quelle |
| A2 | `wiki/Offene-Probleme.md:13,19,25,29,35` | ε = g, χ = √2 g, Vermittler-Setzung | Stand der offenen Probleme (OP1, OP4, OP5) | – |
| A3 | `wiki/Inhalt.md:3,5`; `wiki/Forschungslinie.md:3,5`; `wiki/Content-overview.md:3,5`; `wiki/Vorhersagen-und-Tests.md:3,5` | W-Vermittler, W-Arbeitspunkt | Nachträge v5-r09/r10 | – |
| A4 | `wiki/Pruefbare-Vorhersagen.md:22` | „Viertelphase W steht nicht im Register“ | Register unverändert | – |
| A5 | `wiki/Versionen-und-Quellen.md:9` | Verweis auf v5-r09/r10 | Quellenliste | – |
| A6 | `paper/physics-standalone/sections/06-beta.tex:369,379,380` | W = diag(1, −i), Vermittler, Arbeitspunkt, χ = √2 g | englischer Artikelabschnitt (Stand bis H385) | – |
| A7 | `paper/physics-standalone/sections/C-changes.tex:65` | W bedingt konstruierbar | Anhang Änderungen | – |
| A8 | `paper/preprint-de/sections/08-tests.tex:236–250`; `d-aenderungen.tex:23,61,67,68`; `article.tex:87,353`; `README.md:202` | wie A6 | deutscher Preprint | – |
| A9 | `notes/research/Seed_Liste.md:87,88,103–113` | „W-Setzung“, Arbeitspunkt, χ = √2 g, „Zahl gleich“ | Bilanz (kein Eintrag fällt) | – |
| A10 | `llm/Uebergabe.md:25,43,55,141,152,165,166,175,182,198–201` | wie Kette | Übergabe | – |
| A11 | `AGENTS.md:11` | Rundenliste v5-r09/r10 (nennt W nicht als Größe) | Repo-Stand | – |

## 4. Außerhalb: anderer Gegenstand, ähnliche Größen

| # | Fundstelle | Größe | Befund | sig. |
|---|---|---|---|---|
| B1 | `sources/research/parts/v470/10_sphaera_and_physics.tex:2160–2192` (prop:triadic-two-probe); `generation-coupling.tex:300–302`; `native-operator-link.tex:182,192`; `analysis/OP5_QAM_Residual_Lift.tex:4999–5075, 6325–6390`; `analysis/OP5_Common_Operator_Representation.md:47,100–125` (nach `austauschslots_op5_h394/k622_katalog.md:20–26`) | Triadenblock Ω_△ mit Symbolen g_Y, χ, ε | χ nur als Symbol, kein Wert; ein Wert χ/g = √2 steht nirgends (H394). Vorläufer von K11/K16, selbst kein W | – |
| B2 | `analysis/OP5_QAM_Residual_Lift.tex:6836–6852` | H = g·{{0,0,1},{0,0,1},{1,1,0}}, Frequenz √2 g, y(t) mit cos(√2 g t) | Diagnosemodell ohne direkten 1/2-Vertex; Spektrum ±√2 g, 0, nicht (3g, −g). Kein W | – |
| B3 | `notes/research/op5_bifocal_response_2026_11_18/OP5_J_*.md`, `Higgsportal.md`, `Kanalauswahl_Vorab.md`, `Thermisches_Leck*.md`; `analysis/HC_Hard_Closure_Transport.md:3,112`; `analysis/Generation_Closure_Coupling.md:107`; `analysis/Coupling_Scale_Determination.md:33` | „Zweikanal“ (A/J-Wellenkanäle, Zweikanalwand, 2×2-Generationsmatrix) | Fehltreffer: anderes Zwei-Kanal-Bild, keine Größe von W | – |
| B4 | `notes/research/qam_hc_flaechenquantum_2026_11_07.md:526–554,768,793`; `wiki/QAM.md:717,857,969` | „Zweikanalmodell“, Verhältnis 2:1 der Flussbelegung | Fehltreffer | – |
| B5 | `notes/research/hilbert_shift_felder_2026_11_24/setzungen_k262/README.md:26` | (¼, ¼, ½) als Gewichte einer Neutrino-Konfiguration | Fehltreffer, kein Bezug zu W | – |
| B6 | `notes/research/op3_hopf_octant_2026_11_13.md:28`; `sources/research/parts/coupling-scale-candidate.tex:178` | „√2 g“ als Vektor g bzw. √2 G_F | Fehltreffer (Name g bzw. Fermi-Konstante) | – |

## 5. Außerhalb: andere 3:1 (G-Verhältnis, Wände), gesondert markiert

Das 3:1 von G ist das Verhältnis der Ladungen/Eigenwerte 3/2 : ½ (Kern : Richtungen). Es berührt W erst durch H400 (K21): dort ist der W-Quotient 3 : −1 in der L-Lesart „dieselbe Zahl“ wie das 3:1 von G. Die folgenden Stellen verwenden W nicht.

| # | Fundstelle | Verwendung | sig. |
|---|---|---|---|
| C1 | `hand_feldgleichung_h267/README.md:3–5`; `Ergebnis_H267_Hand_Feldgleichung.md:19` | G = −(3/2)L(e₈) auf dem Kern, +(1/2)L(e₈) auf den Richtungen; **−3:1 (Hand L)**, Händigkeitsregel +3:1; Lesart A/B | ja (−3 in L, +3 in R) |
| C2 | `eingabe_halb_h288/Ergebnis_H288_Eingabe_Halb.md:47,49,61`; `Vorab:16,30`; `k505_out.txt:15` | Ladungen 3/2 : ½ = Stufe 3:1, e^{2p₀} = 3, tanh p = ½ | unsig. |
| C3 | `einbahn_g_h278/*` (Ergebnis 17,34; Vorab 11,32,37); `bit_spiegel_h272/Ergebnis_H272_Bit_Spiegel.md:98`; `gewicht_zwei_g_h363/Ergebnis_H363:32`, `Vorab:21` | −3:1 Linksasymmetrie von G; wörtliche Lesart „Hinweg : Rückweg = −3:1“ | ja |
| C4 | `rapiditaet_wand_h275/Ergebnis_H275_Rapiditaet_aus_Wand.md:29,36,68,88` | Wand 3:1, r = ½, Amplitude 1/√3, η = ½ ln 3 | unsig. |
| C5 | `massenwand_nullmode_h375/Ergebnis_H375.md:8,26,31`; `wandpaar_spalt_h376/Ergebnis_H376.md:10,25,29`; `v5-research-layers.tex:2460,2522,2523` | Abklingraten bzw. Abstandsexponenten 3:1 (H375/H376) | unsig. |
| C6 | `delta_cp_vorzeichen_h325/Ergebnis_H325_Delta_CP_Vorzeichen.md:37,81`; `generation_bildraum_h341/Ergebnis_H341_Generation_Bildraum.md:85`; `hc_zwei_haelften_h311/Ergebnis_H311_HC_Zwei_Haelften.md:81`; `chiralitaet_orientierung_h251/Vorab_H251_Chiralitaet_Orientierung.md:5`; `v5-research-layers.tex:447,520,1316,1334` | Vorzeichen wie −3:1 aus H267; Spinor-Ladung 3:1 | gemischt |
| C7 | `paper/preprint-de/sections/08-tests.tex:183,264,266,803,830`; `paper/physics-standalone/sections/06-beta.tex:394,396`; `Seed_Liste.md:82` | Wiedergabe von C1–C5 | – |

## Befunde (ohne Urteil)
- Der Arbeitspunkt (3g, −g) bei z = 3g, χ = √2 g und das Gewichtstripel (¼, ¼, ½) kommen nur in der W-Kette und ihrer Wiedergabe vor. Der Arbeitspunkt steht im Companion als „gesetzt, aus H379/H380 übernommen“ (Z. 3064).
- Der zentrale Quotient der Kette ist an zwei Stellen signiert verlangt (K4, K6/K7: (3g, −g)) und an drei unsigniert (K2, K3, K5: Singulärwerte bzw. Kanalstärken 3:1). Die Diagnose „gegen 3:1 prüfen“ (K5) ist ein Prüfvorschlag; die Erkundung nennt keine vorhandene Messreihe.
- Außerhalb der Kette hängt kein Ergebnis des Bestands an W. Eine Rückwirkung von W auf Register oder Seed-Liste gibt es nicht (A4, A9).
- Grenzen: `release/` (frühere Companion-Fassungen) und `audits/` hatten keinen Treffer auf „Viertelphase/quarter phase“; ältere Veröffentlichungen enthalten W nicht. Rechnungsausgaben mit vielen Treffern (`k623_out.txt`, `k624_out.txt`, `k622_out.txt`) sind je als Datei gezählt, nicht je Zeile.
