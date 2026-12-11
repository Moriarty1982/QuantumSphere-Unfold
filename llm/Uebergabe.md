# Übergabe: Stand der letzten Sitzung

## 11.12.2026 · Runde v5-r89 (H579, H580): HC-Messung und Zeitumkehr auf der Wand · Claude-Thread

- **Modell:** Hypothese, Kriterium, Rechnung, Gegenprobe und Urteil (H579, k852, k852b, k852c; H580, k853, k853b): Claude Fable 5.2 (claude.ai Projekt-Thread „Heisenberg-Kompensator neu designen“, Cloud-Container), Denktiefe nicht dokumentiert; Rundentext und Einbau v5-r89: Claude Sonnet (Subagent) im Auftrag von Claude Fable 5.2, Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeile für v5-r89 ergänzt).
- **Runde v5-r89 (Quellstand, nicht veröffentlicht):** zwei Tests als Companion-Runde eingebaut, ohne eigene Rechnung und ohne neue Befunde: Label `sec:v5-r89-hc-measurement-time-reversal-wall`, Teile v5-r89.1 (H579) und v5-r89.2 (H580) am Ende von `sources/research/parts/v5-research-layers.tex` (hinter v5-r87); Ordner `notes/research/v5_r89_hc_messung_zeitumkehr_wand/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r90“); Wiki (Forschungsstand mit Artikelstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege). **Nummer v5-r88:** vom offenen PR 946 eines anderen Threads belegt (H575, H577), deshalb v5-r89; die Absätze zu H579 und H580 im Forschungsstand und in Offene-Probleme und die Einträge in `Seed_Liste.md` waren schon vorhanden und blieben unverändert.
- **Urteile:** H579 trägt teilweise nach der Vorab-Regel (Vorab 9594402e), in der Sache D2 nur umbenannt: D2 ist die Aussage „die nicht selektive HC-Messung stört den Zustand nicht“ (a erfüllt, exakt, zwei Werkzeuge; b nur mit gesetzten Zutaten Wörterbuch der Zustände und Kanal J_B; c nicht erfüllt, kleinster Abstand zu ⅔ 0,1667); Nachtrag k852c nachträglich, nicht in Wolfram nachgerechnet; achte Fassung desselben Bits Z2. H580 nur umbenannt (Vorab 9ab512c3; a erfüllt, b und c nicht erfüllt): C auf der Wand ist Art M (Monodromie) oder Art U (kehrt den Drehsinn um), der Spiegel-Typ enthält beide (32 und 16 Zuordnungen), keine Bestandsaussage wählt; in Art U wären H540 und das Vorzeichen in Z2 über die Lage der Ruhestelle gekoppelt (H567c, Lage nicht festgelegt).
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Z2 und Bit H540 bleiben gesetzt, `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert (eingefroren), Restannahmen der Wandkette nicht berührt, OP1 bis OP5 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP1 bis OP3) nach der Runde nachzuziehen, soweit noch nicht geschehen.
- **Prüfung:** Der Rundentext wurde im Cloud-Container **nicht mit LaTeX gebaut**; geprüft wurden Klammer- und Umgebungs-Balance, die Eindeutigkeit der Labels und die Existenz aller `\ref`-Ziele, dazu `tools/release_check.py` (Ergebnis im Bericht).
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78 (Preprint und OOTF zusätzlich mit dem Z4-Tausch aus v5-r83 als Anhang zur nächsten Fassung); v5-r79 bis v5-r82, v5-r84 bis v5-r87 und v5-r89 ändern keine Aussage der Artikel und sind in ihnen nicht nachgezogen; Nachzug mit der nächsten Fassung nur auf Entscheidung des Autors.
- **Stand:** Nächste Runde v5-r90; nächste freie Nummern voraussichtlich H581, k854 (vor Vergabe gegen main und offene Zweige prüfen). Mögliche Folgetests (Entscheidung des Autors): Wörterbuch der Zustände Kern-Dublett ↔ Feld-Dublett (H579), Lage der Ruhestelle (H580).

## 11.12.2026 · H580 (k853): C auf der Wand ist Monodromie oder Umkehr des Drehsinns, das Wörterbuch wählt · Claude-Thread

- **Modell:** Claude Fable 5.2 (Claude Code Cloud-Thread „Heisenberg-Kompensator neu designen“), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md`.
- **H580 (Vorab Commit 9ab512c3 vor der Rechnung; nur umbenannt; Folgetest (ii) zu H577, Kartenwahl des Autors „C als Blattwechsel prüfen“):** (a) Erfüllt, exakt, zwei Werkzeuge, nicht blind: in den 48 reellen Spiegel-Wörterbüchern des Rasters aus H577 ist das Wand-Gegenstück von C entweder Ad(i) (Art M: u(s, θ) ↦ u(s, θ + π), die Monodromie aus H551, Drehsinn bleibt) oder Ad(k_χ) (Art U: u(s, θ) ↦ u(−s, 2χ + π − θ), an den Ruhestellen θ = χ ± 90° die Konjugation mit der örtlichen Spiegelrichtung, Drehsinn kehrt um, Stelle bleibt); nie Ad(j_χ); nur diese zwei Arten erhalten die Wandfamilie (Koeffizient (p² + q²)/(p² − q²)). Ruhestellen: 45° bei χ + s·90°, 135° bei χ − s·90° (Strahl-Vorzeichen = s × Lage); beide Arten tauschen 45° und 135°. (b) Nicht erfüllt (nicht blind): 32 Zuordnungen Art M, 16 Art U. (c) Nicht erfüllt (blind): kein Wort aus L8, R8, C ist die Zustandswirkung d(±π) oder die Multiplikation mit k_χ (einfach sind nur J_B und X); das Wand-Gegenstück des Flusses e^{tG} (Frequenzen ½, ½, 3/2, 3/2) ist in keiner Art die Kräuselung. Erster Lauf mit Fehler im Winkelvergleich des Skripts (`k853_out_lauf1_fehlerhaft.txt`).
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Zeile ergänzt; Bit H540, Z2 und die Spiegel-Lesart bleiben gesetzt, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP3 offen. H579 und H580 noch in keiner Runde. Möglicher Folgetest (Entscheidung des Autors): Lage der Ruhestelle (in Art U wären Vorzeichen in Z2 und H540 dann ein Bit); aus H579: Wörterbuch der Zustände Kern-Dublett ↔ Feld-Dublett. Nächste freie Nummern voraussichtlich H581, k854 (vor Vergabe gegen main und offene PRs prüfen). Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/c_blattwechsel_h580/Ergebnis_H580.md`.

## 11.12.2026 · H579 (k852): D2 ist die Aussage „die HC-Messung stört nicht“, nicht hergeleitet · Claude-Thread

- **Modell:** Claude Fable 5.2 (Claude Code Cloud-Thread „Heisenberg-Kompensator neu designen“), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md`.
- **H579 (Vorab Commit 9594402e vor der Rechnung; trägt teilweise nach der Vorab-Regel, in der Sache umbenannt):** gefragt war, ob D2 aus H570 (Abschluss-Sektor = Strahl des Zustands) aus der Messungs-Lesart des HC (r04.3, r27, r70.2) folgt. (a) Erfüllt, exakt, zwei Werkzeuge: Φ_g(ρ) = ½(ρ + gρg) lässt ρ genau bei [g, ρ] = 0 stehen, Störung² = ½·Defekt; die Mittelung über die Klein-Gruppe ist Φ_B∘Φ_X; auf dem Kern Φ_B(P_θ) = p₊P₄₅ + p₋P₋₄₅, p± = (1 ± sin 2θ)/2, der Ausgang hat stets die Gewichte ½, ½. (b) Nur mit gesetzten Zutaten: keine Stelle der festen Quellenliste legt den Kern-Zustand der Massen als Ausgang der HC-Messung fest (alle sprechen über das Feld-Dublett); es fehlt das Wörterbuch der Zustände Kern-Dublett ↔ Feld-Dublett, der Kanal J_B statt J_L bleibt Wahl; ein reeller Kern auf der Höhe von M gäbe K = 0,3615 bzw. 4,2746. (c) Nicht erfüllt: die Anteile der Generationsfelder geben K = ½ bzw. [0,375; 0,5]. Nachtrag k852c (Erkundung): K = 1/(3w₀), Z2 ⇔ b_S = 0, alle Frames aus r70.1 haben b_S = 0 (Meridian-Lesart mit komplexem Kern (1, e^{iχ})/√2, cos χ = b_C). Der erste Lauf von k852 hatte γ_L falsch eingesetzt (`k852_out_lauf1_fehlerhaft.txt`).
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Zeile ergänzt; Z2 bleibt gesetzt (achte Fassung des Bits), Register v5.13.0 unverändert, OP3 offen. H579 noch in keiner Runde. Möglicher Folgetest (Entscheidung des Autors): Wörterbuch der Zustände prüfen (trägt der komplexe Kern die Frames R, M, P, T mit den bekannten Frame-Abbildungen?). Als Nächstes in diesem Thread: H580 (k853), „C als Blattwechsel prüfen“ (Folgetest zu H577). Nächste freie Nummern danach voraussichtlich H581, k854 (vor Vergabe gegen main und offene PRs prüfen). Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/d2_messungs_lesart_h579/Ergebnis_H579.md`.

## 11.12.2026 · H577 (k850): Das Wörterbuch auf Kern und Richtungen kennt drei Kern-Typen, jeder ist eine Wahl · Claude-Thread · PR #945

- **Modell:** Hypothese, Kriterium, Vorwissen, Vorab und Urteil: Claude Fable 5.2 (Claude Code Cloud-Thread), Denktiefe nicht dokumentiert; Rechnung k850, Gegenprobe und Notizen: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **H577 (Vorab Commit acd51bbf vor der Rechnung; nur umbenannt):** gefragt war, ob die Forderung, dass ein einziges Wörterbuch auf Kern und Richtungen (16 Dimensionen) L8, R8 und C trägt, die Lage der Kern-Achse festlegt (Spiegel-Typ D1 gegen Dreh-Typ DW oder D2; Folgetest zu H575). (a) Erfüllt, exakt, zwei Werkzeuge, 63 PASS, 0 FAIL: Klein-äquivariante Wörterbücher haben komplexe Dimension 16 = 1 + 1 + 7 + 7 (Sektoren auf e₊, e₋, n₋, n₊); mit D·C = A″·D Dimension 8 für Ad(k) und auch Ad(i) (Zusatz zur Handrechnung), dann D·L8 = L(j)·A″·D, D·R8 = R(j)·A″·D, D·G = +G_j·A″·D = −A″·G_j·D; mit einfachen Gegenstücken aus H575 auch auf 16 Dimensionen nur D = 0. (b) Nicht erfüllt: von 73 728 Zuordnungen 3072 mit Lösung, 336 Rang 4, 288 Rang 4 und Kern-Rang 2 (alle Dimension 8, Rang 2 auf den Richtungen), Typen Spiegel 96, Dreh 96, „D(1) singulär“ 96 (dritter Eintrag nicht vorgesehen). (c) Nicht erfüllt: reell (ohne i_c, 96 Zuordnungen) Spiegel 48 (W′ bei 45° und 135°), Dreh 16 (e₈ ↦ i, kein W′), singulär 32 (W′ für jeden Strahl). (d) Zusatz: multiplikativ auf einer Quaternionen-Unteralgebra nur im Dreh-Typ mit D(1) ∝ 1 (numerisch, Ausschlüsse exakt). **Lesart:** Spiegel-Typ J_B und X einfach, Dreh-Typ L8, R8, G einfach, keine Klasse J_B und G zugleich einfach: die Wahl aus H575 in neuer Form, keine Bestandsaussage wählt. In allen 288 Zuordnungen erscheint C auf der Wand als Ad(x), x ∈ {i, j, k}, nie als κ (Befund der Rechnung, keine Herleitung). Präzisierung zu H575: „kein Wörterbuch trägt G, C und J_B zugleich“ gilt nur für einfache Gegenstücke, das Urteil von H575 bleibt. Die zwei fehlerhaften Läufe (`k850_out_lauf1_fehlerhaft.txt`: Abbruch bei der sympy-Umwandlung; `k850_out_lauf2_fehlerhaft.txt`: D(1) und D(e₈) falsch gestapelt, Rauschen in der W′-Liste, 75 statt 31 Klassen) bleiben liegen. Nicht in Wolfram nachgerechnet: W′-Strahlen und H577d.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Z2 und die Spiegel-Lesart bleiben gesetzt, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP3 offen. H575 und H577 noch in keiner Runde (eine spätere Runde wäre v5-r88). Mögliche Folgetests nur als Möglichkeit: (i) Steht „reell“ zusammen mit „G auf der Wand ist G_j“ im Bestand als Forderung (dann bliebe der Dreh-Typ ohne W′)? (ii) C als Blattwechsel gegen H546 und H551 lesen (Drehsinn H540). Nächste freie Nummern voraussichtlich H578, k851 (vor Vergabe gegen main und offene PRs prüfen). Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/woerterbuch_kern_richtungen_h577/Ergebnis_H577_Woerterbuch_Kern_Richtungen.md`.

## 11.12.2026 · Runde v5-r87 (H576): Die Marken der Kernwörter sind keine Bahn der Kopien-ℤ₃ · Claude-Thread

- **Modell:** Hypothese, Kriterium, Rechnung, Gegenprobe und Urteil (H576, k849, k849b, k849c): Claude Fable 5.2 (claude.ai Projekt-Thread „Heisenberg-Kompensator neu designen“, Cloud-Container), Denktiefe nicht dokumentiert; Rundentext und Einbau v5-r87: Claude Sonnet (Subagent) im Auftrag von Claude Fable 5.2, Prüfung Claude Fable 5.2 (Claude Code Cloud-Thread), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeile für v5-r87 ergänzt).
- **Runde v5-r87 (Quellstand, nicht veröffentlicht):** der eine Test als Companion-Runde eingebaut, ohne eigene Rechnung und ohne neue Befunde: Label `sec:v5-r87-core-word-marks-copy-z3`, Teil v5-r87.1 (H576) am Ende von `sources/research/parts/v5-research-layers.tex` (hinter v5-r86); Ordner `notes/research/v5_r87_marken_kernwoerter_kopien/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r88“); Wiki (Forschungsstand mit Artikelstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege); der Absatz zu H576 im Forschungsstand (Abschnitt zu H570) und der Eintrag in `Seed_Liste.md` waren schon vorhanden und blieben unverändert. H575 (k848) ist nicht Teil dieser Runde und noch in keiner Runde.
- **Urteil:** H576 widerlegt (Vorab aaccd413; Teil A nicht blind, Teil B und C blind): Kopien-Operationen lassen alle 414 Kernwörter in ihrer Klasse (366 bei 0°, je 24 bei 60° und 120°), nur k → −k tauscht 60° und 120°; mit freien Phasen 366 Wörter Form 0 und je 8 Wörter eine der sechs Formen ±2(α_a − α_b), die drei Kanten gleichen Umlaufsinns fallen am symmetrischen Punkt auf dieselbe Marke (Marken = Differenz a − b mod 3), keine äquivariante Bijektion Kopie ↔ Marke; Kanten-Regel schließt 366 von 414, freie Zuordnung 414; Grad 8 dieselben sieben Formen; Grad 6 mit allen Klammerungen eine vierte Form (Marke ∓6δ). Nachtrag k849c (nachträglich): drei Beine schließen 7506 von 7794 Kernwörtern aller Klammerungen, Präzisierung zu k842 und H571. Gesetzt bleiben Bauart der Beine, Schritt der Kernachse, Zuordnung Bein ↔ Marke und Phase 3δ.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Z2 bleibt gesetzt, `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert (eingefroren), Restannahmen der Wandkette nicht berührt, OP1 bis OP5 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP3) nach der Runde nachzuziehen, soweit noch nicht geschehen.
- **Prüfung:** Der Rundentext wurde im Cloud-Container **nicht mit LaTeX gebaut** (kein pdflatex); geprüft wurden Klammer- und Umgebungs-Balance, ASCII, die Eindeutigkeit des Labels und die Existenz aller `\ref`-Ziele, dazu `tools/release_check.py` (Ergebnis im Commit-Bericht).
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78 (Preprint und OOTF zusätzlich mit dem Z4-Tausch aus v5-r83 als Anhang zur nächsten Fassung); v5-r79 bis v5-r82 und v5-r84 bis v5-r87 ändern keine Aussage der Artikel (kein Seed-Eintrag, keine Vorhersage) und sind in ihnen nicht nachgezogen; Nachzug mit der nächsten Fassung nur auf Entscheidung des Autors.
- **Stand:** Nächste Runde v5-r88; nächste freie Nummern voraussichtlich H578, k851 (H577 rechnet der Wandketten-Thread; vor Vergabe gegen main und offene Zweige prüfen).

## 11.12.2026 · H575 (k848): Die Wahl D1 gegen DW ist die Wahl zwischen J_B und G auf der Wand, C trennt nicht · Claude-Thread · PR #942

- **Modell:** Hypothese, Kriterium, Vorwissen, Vorab und Urteil: Claude Fable 5.2 (Claude Code Cloud-Thread), Denktiefe nicht dokumentiert; Rechnung k848, Gegenprobe und Notizen: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **H575 (Vorab Commit ace0f438 vor der Rechnung; nur umbenannt):** gefragt war, ob G, die Zeitumkehr C und der Frame-Tausch J_B zusammen das Wörterbuch Kern → Wand festlegen (D1 gegen DW; Folgetest zu H479 und H567). (a) Erfüllt, exakt, zwei Werkzeuge, 54 PASS, 0 FAIL: E_G (λ = ±i) komplexe Dimension 2 mit D(1 ∓ i·e₈) = α e±, D(1 ± i·e₈) = β e∓ (DW ist α = β), λ = ±1 Dimension 0; E_C (κ linear) Dimension 4, trennt D1 und DW nicht; J1 verlangt S² = 1 (D1, D3, D(χ), nicht D2 und DW). (b) Nicht erfüllt: von 968 Kombinationen sind 956 der Nullraum, die 12 übrigen (C_w ∈ {L(j), R(j)} antilinear, J_w ∈ {Ad(i), Ad(k), κ}) sind DW mit verdrehter Phase ohne W′, keine Bestands-Gegenstücke; E_G + E_C = Gerade α·DW, mit J1 oder J2 nur D = 0, E_C + J1 enthält D1; kein Rang-2-D trägt G, C und J_B zugleich. (c) Nicht erfüllt: kein Rang-2-D mit E_G und W′; für D1, D3, D(χ) verflicht kein a·L(x) + b·R(x) die Gleichung D∘G_K = Oh∘D (jede Lösung braucht S² = −1, nie W′), D2 löst mit a + b = −3/2 ohne W′. Antilinear als Zusatz: E_C(κ antilinear) gilt für D1, D2, D3, D(χ), nicht DW; mit E_G(±i) nur {0}. **Lesart:** D1 gegen DW = J_B auf der Wand (J1, H276/H488) gegen G auf der Wand (H479), beides Bestands-Gegenstücke, C trennt nicht; Z2 und Spiegel-Lesart bleiben gesetzt. Nachträglich bemerkt (kein Befund der Vorab-Regel): C und J_B antikommutieren auf dem Kern, die Wand-Gegenstücke vertauschen; α = −iβ (E_G + J_w = κ) gegen α = β (E_C) von Hand, nicht in k848. Der erste Lauf `k848_out_lauf1_fehlerhaft.txt` (52 PASS, zwei leere Prüfungen) bleibt liegen, danach korrigiert.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP3 offen. H575 noch in keiner Runde (eine spätere Runde wäre v5-r87). Mögliche Folgetests nur als Möglichkeit: Wörterbuch auf Kern plus Richtungen; ein J_w, das mit κ antikommutiert. Nächste freie Nummern voraussichtlich H576, k849 (vor Vergabe gegen main und offene PRs prüfen). Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/kern_achse_woerterbuch_h575/Ergebnis_H575_Kern_Achse_Woerterbuch.md`.

## 11.12.2026 · Runde v5-r86 (H572, H573): Band mit mehreren Köpfen und mitwachsender Automat · Claude-Thread

- **Modell:** Hypothesen, Kriterien, Vorwissen und Urteile (H572, H573): Claude Fable 5.2 (claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“, Cloud-Container), Denktiefe nicht dokumentiert; Rechnungen, Gegenproben und Ergebnis-Notizen: Claude Sonnet (Subagenten); Rundentext und Einbau v5-r86: Claude Sonnet (Subagent) im Auftrag von Claude Fable 5.2 (Claude Code Cloud-Thread), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeile für v5-r86 ergänzt).
- **Runde v5-r86 (Quellstand, nicht veröffentlicht):** die zwei Tests als eine Companion-Runde eingebaut, ohne eigene Rechnung und ohne neue Befunde: Label `sec:v5-r86-band-heads-growing-automaton`, Teile v5-r86.1 (H572) und v5-r86.2 (H573) am Ende von `sources/research/parts/v5-research-layers.tex` (hinter v5-r85); Ordner `notes/research/v5_r86_band_koepfe_mitwachsender_automat/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r87“); Wiki (Forschungsstand mit Artikelstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege); `Seed_Liste.md` nicht geändert.
- **Urteile:** H572 (k845, Vorab 8ea48b50) nur umbenannt für k, für den Drehsinn negativ: δ_n(k, s) = (k + s·c)/n mod 1 hat Periode n in k, hängt von s und k mod n ab, nie 0, ¼, ½ (a erfüllt, exakt); Symmetrie ‖δ_n(k, s)‖ = ‖δ_n(n − k, −s)‖ nachträglich bemerkt, Köpfe im Winkelabstand trennen s nie von k; b nicht erfüllt (0 von 9, Mangel der Vorab-Notiz: „eindeutiges Minimum“ unerfüllbar); k = 4 nur als Setzung „vier Köpfe“; Teil c schwach (der gesetzte Automat stirbt aus; c-s und c-k nicht erfüllt). H573 (k846, Vorab 39afdbd9) trägt teilweise nach Wortlaut, für OP1 negativ: a erfüllt, b erfüllt genau an der Schwelle (32 von 48), bei n = 1 Einsen-Zahlen in 9 von 12 Läufen gleich der Referenz, c-s und c-k nicht erfüllt; die Maschine lebt auf der Spirale der Kette, sieht die Kette aber nicht.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert (eingefroren), Restannahmen der Wandkette nicht berührt, nichts rückwärts bestimmt, OP1 bis OP5 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP1) nach der Runde nachzuziehen, soweit noch nicht geschehen.
- **Prüfung:** Der Rundentext wurde im Cloud-Container **nicht mit LaTeX gebaut** (kein voller Bau); geprüft wurden Klammer- und Umgebungs-Balance, die Eindeutigkeit des Labels und die Existenz aller `\ref`-Ziele, dazu `tools/release_check.py` (Ergebnis im Commit-Bericht).
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78 (Preprint und OOTF zusätzlich mit dem Z4-Tausch aus v5-r83 als Anhang zur nächsten Fassung); v5-r79 bis v5-r82 und v5-r84 bis v5-r86 sind in den Artikeln nicht nachgezogen (Entscheidung des Autors).
- **Stand:** Nächste Runde v5-r87; nächste freie Nummern voraussichtlich H576, k849 (H575 und k848 sind vergeben; vor Vergabe gegen main und offene Zweige prüfen).

## 11.12.2026 · Runde v5-r85 (H570, k841, k842, H571, H574): Heisenberg-Kompensator neu, Beine und Kopienschritte · Claude-Thread

- **Modell:** Hypothesen, Kriterien, Rechnungen, Gegenproben und Urteile (H570, k841, k842, H571, H574): Claude Fable 5.2 (claude.ai Projekt-Thread „Heisenberg-Kompensator neu designen“, Cloud-Container), Denktiefe nicht dokumentiert; Rundentext und Einbau v5-r85: Claude Sonnet (Subagent) im Auftrag von Claude Fable 5.2, Prüfung und PR Claude Fable 5.2 (Claude Code Cloud-Thread), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeile für v5-r85 ergänzt).
- **Runde v5-r85 (Quellstand, nicht veröffentlicht):** die fünf Stücke aus dem Strang Z2 als eine Companion-Runde eingebaut, ohne eigene Rechnung und ohne neue Befunde: Label `sec:v5-r85-compensator-redesign-legs-copy-step`, Teile v5-r85.1 (H570), v5-r85.2 (k841), v5-r85.3 (k842), v5-r85.4 (H571), v5-r85.5 (H574) am Ende von `sources/research/parts/v5-research-layers.tex` (hinter v5-r84); Ordner `notes/research/v5_r85_kompensator_beine_kopienschritt/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r86“); Wiki (Forschungsstand mit Artikelstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege); der Abschnitt „Z2: Heisenberg-Kompensator neu entworfen“ und die Absätze zu k841, k842, H571 und H574 im Forschungsstand sowie die Einträge in `Seed_Liste.md` waren schon vorhanden und blieben unverändert.
- **Urteile:** H570 trägt teilweise (Vorab 7dd8a244; Kompensator als Mittelung über die Klein-Gruppe, Abschluss am Strahl des Zustands gibt ±45° auf dem Kern, D1 bis D3 gesetzt, Z2 auf D2 umgeschrieben, nicht hergeleitet; Kernwörter der Lage (N) bei 0°, 60°, 120°, nie bei 45°), k841 und k842 Erkundungen ohne Urteil (Vorab 52f71071 und b17099b7; drittes Bein schließt 414 von 414 Kernwörtern, Biegungen s_k = 3δ − 60°·k schließen Wörter und Felder zugleich, gesetzt und am gemessenen δ rückwärts bestimmt), H571 trägt teilweise nach Wortlaut (Vorab 6054bc9b; Kopienschritt mit Kernladung c ≢ 0 mod 3 nötig, Bestand nur c = −3 und c = 0, die Zutat bleibt gesetzt; Berichtigungen zur Vorab-Notiz), H574 nur umbenannt (Vorab fe3822e9; R8 und L8 allein lassen eine Trägheit zu, q = 3 verträgt keine Ordnung 3, nichts ausgewählt).
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Z2 bleibt gesetzt (umgeschrieben), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert (eingefroren), Restannahmen der Wandkette nicht berührt, OP1 bis OP5 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP1 und OP3) nach der Runde nachzuziehen, soweit noch nicht geschehen.
- **Prüfung:** Der Rundentext wurde im Cloud-Container **nicht mit LaTeX gebaut** (kein pdflatex); geprüft wurden Klammer- und Umgebungs-Balance, die Eindeutigkeit des Labels und die Existenz aller `\ref`-Ziele, dazu `tools/release_check.py` (Ergebnis im Commit-Bericht).
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78 (Preprint und OOTF zusätzlich mit dem Z4-Tausch aus v5-r83 als Anhang zur nächsten Fassung); v5-r79 bis v5-r82, v5-r84 und v5-r85 ändern keine Aussage der Artikel (kein Seed-Eintrag, keine Vorhersage) und sind in ihnen nicht nachgezogen; Nachzug mit der nächsten Fassung nur auf Entscheidung des Autors.
- **Stand:** Nächste Runde v5-r86; nächste freie Nummern voraussichtlich H576, k849 (H575 und k848 sind vergeben) (H572/k845 steht noch in keiner Runde und gehört wie H573/k846 dem Band-Thread; vor Vergabe gegen main und offene Zweige prüfen).

## 11.12.2026 · H573 (k846): Der mitwachsende Automat lebt auf der Spirale der Kette, sieht die Kette aber nicht · Claude-Thread · PR #940

- **Modell:** Hypothese, Kriterium, Vorwissen und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k846, Gegenprobe und Notizen: Claude Sonnet (Subagenten). Tabelle: `llm/Modell-Einsatz.md`.
- **H573 (Vorab Commit 39afdbd9 vor der Rechnung; trägt teilweise nach Wortlaut der Vorab-Regel, für OP1 negativ):** gefragt war, ob ein mitwachsender Automat (Regel 110, Windung = Zeitschritt, je Umlauf eine leere neue Zelle an der Naht, wie H310 Ln) auf der Spirale der Kette lebt und ob er k = 4 oder den Drehsinn auszeichnet (Folgetest zu H572). (a) Erfüllt, exakt, zwei Werkzeuge, 14 PASS, 0 FAIL: ℓ_{k+1} − ℓ_k = 1, die Kette geht nur über die Teilzellen-Breiten δ_n(k, s) ein, Periode n in k, f₊ = 0,640219, f₋ = 0,359781 = 1 − f₊; Wolfram stimmt in 40 von 40 Windungen des kleinen Laufs überein. (b) Erfüllt, genau an der Schwelle: 32 von 48 Läufen (Schwelle 32). Anders als in H572 stirbt kein Lauf aus, die Einsen-Zahl wächst in allen 48; die 16 Läufe ohne Q-Bedingung haben alle n ≥ 2. **Eigentlicher Befund:** bei einem Raster (n = 1) sind die Einsen-Zahlen in 9 von 12 Läufen genau gleich der Referenz (S1 beide Drehsinne und alle Schwellen: 284,813/329,253, 350 am Ende; S2 mit s = −1: 286,640/331,067, 356), bei S2 mit s = +1 etwa 3 % darunter (277,773/321,653, 350,64); Q unterscheidet sich bei S1 nur durch die Windungslänge im Nenner (0,575792/0,575010 gegen 0,575401). Die Teilzelle an der Naht ist für die Rechnung nahezu unsichtbar, die Kette hinterlässt bei einem Raster kaum eine Spur (die Aussage „gleich der Referenz“ gilt nicht für S2, s = +1). Mehr Köpfe senken die Dichte (S1: n = 2 etwa 0,46, n = 3 etwa 0,19, n = 4 etwa 0,23), das ist die Störung durch verteilte Teilzellen wie in H310 Lv, kein Merkmal der Kette. (c-s) Nicht erfüllt: +1 in 7, −1 in 3, gleich in 14 von 24; Kontrolle 0 von 20, die Zählungen sind fast dieselben (bei |c′| ≤ 0,081 identisch 7/3/14); s ↦ −s ist dasselbe wie c ↦ −c, eine Bevorzugung wäre eine Eigenschaft der Schwelle. (c-k) Nicht erfüllt: 0 von 9 Paaren, Kontrolle 0 von 20; n = 2 Klasse 0 vorn mit Abstand nur 0,004 bis 0,014, n = 3 Klasse 1 nie vorn, n = 4 Klasse 3 vorn, nicht Klasse 0; ausgestorbene Einzelläufe bei Schwelle 0,6 (n = 3, k₀ = 4 und 7; n = 4, k₀ = 5). Der starke Test, den H572 Teil c nicht leisten konnte, ist damit gemacht. Hergeleitet nur Teil a; gesetzt L1 bis L5, Regel 110, Schwellen, Starts, G1 bis G14; nichts rückwärts bestimmt. Grenzen: H573b genau an der Schwelle, Periodizität nicht geprüft, T = 600, ein Automat, eine Nahtlage. Nachträglich bemerkt: der Unterschied bei n = 1, S2, s = +1 und die Sonderstellung von k₀ = 3 bei n = 3 und n = 4 (kein Befund).
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP5 offen. H573 noch in keiner Runde (eine spätere Runde wäre v5-r85). Mögliche Folgetests nur als Möglichkeit: die Lage der Kern-Achse (D1 gegen DW über die Zeitumkehr C); am Band selbst ist nach H563, H565, H567, H568, H572 und H573 kein ungeprüfter Kandidat mehr benannt. Nächste freie Nummern voraussichtlich H575, k848 (H574 und k847 hat der Kompensator-Thread vergeben; vor Vergabe gegen main und offene Zweige prüfen). Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/band_mitwachsender_automat_h573/Ergebnis_H573_Band_mitwachsender_Automat.md`.

## 11.12.2026 · H572 (k845): Mehrere Köpfe auf der Spirale sehen k nur modulo n und trennen den Drehsinn nicht · Claude-Thread

- **Modell:** Hypothese, Kriterium, Vorwissen und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k845, Gegenprobe und Notizen: Claude Sonnet (Subagenten). Tabelle: `llm/Modell-Einsatz.md`.
- **H572 (Vorab Commit 8ea48b50 vor der Rechnung; nur umbenannt für k, für den Drehsinn negativ):** gefragt war, ob mehrere Köpfe auf der Spirale mit einfügender Naht (Anschluss an H563 und H310) k = 4 oder den Drehsinn auszeichnen. (a) Erfüllt, exakt, zwei Werkzeuge: der Versatz δ_n(k, s) = (k + s·c)/n mod 1 hängt von s und k mod n ab, hat Periode n in k und ist nie 0, ¼, ½ (Mindestabstand bis n ≤ 12, k ≤ 50: 0,00998 bei n = 11, k = 47, s = +1, t = ¼). Nachträglich bemerkt, in der Vorab-Notiz übersehen, exakt: ‖δ_n(k, s)‖ = ‖δ_n(n − k, −s)‖; die Umkehr des Drehsinns ist für gleichabständige Köpfe die Spiegelung der Windungsnummer in ihrer Klasse, bei k ≡ 0 mod n sind s = +1 und s = −1 exakt gleich (n = 4: Abstand |c|/4 = 0,0899), Köpfe im Winkelabstand trennen s nie von k. (b) Nicht erfüllt: Trefferzahl 0 von 9 Ablesungen, p_b = 1,0, kleinster Abstand 0,0366 (n = 3, t = ¼) über 0,02. Mangel der Vorab-Notiz: „eindeutiges Minimum“ war wegen der Symmetrie von vornherein unerfüllbar (wie bei H553 die Parität); Lehre: bei Kriterien mit „eindeutig“ vorher die Symmetrien der Messgröße ausnehmen. k = 4 zeichnen gleichabständige Köpfe nur als „kleinste Windung der Klasse 0 mod n bei n = 4“ aus, das ist die Setzung „vier Köpfe“ (H551) unter anderem Namen. (c-s) Nicht erfüllt: 18 Läufe mit n ≥ 2, +1 kleiner in 8, −1 in 3, gleich in 7, schwellenabhängig; Kontrolle 14 zu 6, die Bevorzugung folgt der Größe von |c′| (Teilzelle), nicht der Kette. (c-k) Nicht erfüllt: k_dev(+1) = 4 in 8 von 18 Läufen, in 0 von 20 Kontrollen (verlangt alle 18). **Grenze von Teil c:** der gesetzte Automat stirbt in allen Läufen aus, auch in der Referenz c = 0 (Aktivität 0 von 22 Windungen im letzten Viertel, H ≤ 0,0010): Kopf 0 läuft nur vorwärts über leere neue Windungen, Regel 110 auf Nullen bleibt 0. Teil c misst nur den Anfang (Windungen 3 bis 5), kein starker Test; anders als in H310 rechnet nur die Spur der Köpfe, die einfügende Naht wird nicht genutzt. Möglicher Folgetest (neue Vorab-Notiz): ein mitwachsender Automat, alle Zellen je Umlauf wie in H310 Ln, Köpfe nur als Übergabe. Nachträglich, kein Befund: n = 4 hatte nie −1 als Bevorzugung und k_dev(+1) = 4 in 4 von 6 Läufen (kleine Zahlen, schwellenabhängig). Hergeleitet: a und die Symmetrie; gesetzt: Spirale = Folge der Ringe, Zelle = Ganghöhe π, Winkelabstand, Kopfzahl n, der Automat (G1 bis G13 in `k845_out.txt`); nichts rückwärts bestimmt.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP5 offen. H572 noch in keiner Runde (eine spätere Runde wäre v5-r85). Nächste freie Nummern voraussichtlich H573, k846 (H571 und k844 vergibt der Kompensator-Thread; gegen origin/main und Remote-Zweige geprüft, H573 und k846 nirgends belegt; vor Vergabe erneut prüfen). Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/band_mehrere_koepfe_naht_h572/Ergebnis_H572_Band_mehrere_Koepfe_Naht.md`.

## 11.12.2026 · Runde v5-r84 (H567, H568): Viertelzelle im Bestand und zwei freie Zahlen am Band · Claude-Thread

- **Modell:** Hypothesen, Kriterien, Gegenproben und Urteile (H567, H568): Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnungen k836 und k837: Claude Sonnet (Subagenten); Rundentext und Einbau v5-r84: Claude Sonnet (Subagent), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeile für v5-r84 ergänzt).
- **Runde v5-r84 (Quellstand, nicht veröffentlicht):** H567 und H568 als eine Companion-Runde eingebaut, ohne eigene Rechnung und ohne neue Befunde: Label `sec:v5-r84-band-quarter-cell-two-numbers`, Teile v5-r84.1 und v5-r84.2 am Ende von `sources/research/parts/v5-research-layers.tex` (hinter v5-r83); Ordner `notes/research/v5_r84_band_viertelzelle_zwei_zahlen/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r85“); Wiki (Forschungsstand mit Artikelstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege); die Absätze zu H567 und H568 in Offene-Probleme waren schon vorhanden und blieben unverändert.
- **Urteile:** H567 nur umbenannt (Kern-Strahl ruht unter D(χ) bei θ ≡ χ ± π/2, 45° oder 135°, K = ⅔, unter DW und D2 nirgends: H479 K2 an der gedrehten Wand, die Viertelzelle ist die Wahl des Wörterbuchs; d(π) wirkt nirgends als −1, der Versatz ½ steht an der ganzen Zelle, die halbe Zelle ist die Monodromie; Präzisierung zu H565: die Kopplung „OP2 und OP3 sind eine Bedingung“ gilt im Bestand so nicht, das Urteil von H565 bleibt; die Kette trifft die Ruhestellen für m = 1…4 nicht), H568 widerlegt (eine zweite freie Zahl am Band ist nur ein Fitparameter; F₄ = 0,0512752 bzw. 0,0544855 Zellen, p₄ = 0,3290 bzw. 0,8505; die zwei Lösungen mit OP1 und zwei Gleichungen sind rückwärts bestimmt, Zufall liefert mindestens so viele in 29,1 % bzw. 82,8 %). Restannahmen der Wandkette unverändert.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert (eingefroren), OP1 bis OP5 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP1 bis OP4) nach der Runde nachzuziehen, soweit noch nicht geschehen.
- **Prüfung:** Der Rundentext wurde im Cloud-Container **nicht mit LaTeX gebaut** (kein pdflatex); geprüft wurden Klammer- und Umgebungs-Balance, die Eindeutigkeit des Labels und die Existenz aller `\ref`-Ziele, dazu `tools/release_check.py` (0 Fehler) und `tools/qs.py` (Ergebnisse im Commit-Bericht).
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78 (Preprint und OOTF zusätzlich mit dem Z4-Tausch aus v5-r83 als Anhang zur nächsten Fassung); v5-r79 bis v5-r82 und v5-r84 ändern keine Aussage der Artikel (kein Seed-Eintrag, keine Vorhersage) und sind in ihnen nicht nachgezogen; Nachzug mit der nächsten Fassung nur auf Entscheidung des Autors.
- **Stand:** Nächste Runde v5-r85; nächste freie Nummern voraussichtlich H572, k845 (H571 und k844 hat der Kompensator-Thread am 11.12.2026 vergeben; vor Vergabe erneut prüfen).

## 11.12.2026 · Setzungstausch Z4 und Runde v5-r83 (Seed-Liste nach Art, H569, k843) · Claude-Thread

- **Modell:** Urteil, Vorgabe und Entscheidungstext (Setzungstausch): Claude Fable 5.2 (claude.ai Projekt-Thread „Setzungen des Modells minimieren“, Cloud-Container); Rundentext v5-r83, README, JSON-Eintrag, Artikel-Nachzug (Preprint, „One Object, Three Frames“), Wiki und Buchführung: Claude Sonnet (Subagent) im Auftrag von Claude Fable 5.2; Rechnungen k838, k839 und k843 wie in den Ordnern vermerkt. Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeile für v5-r83 ergänzt).
- **Setzungstausch Z4 (Entscheidung des Autors vom 11.12.2026):** Ab der nächsten Version gilt λ = 1/√2 (Lie-normierte Kantenströme mit dem Überlapp) statt ⅔ (Anteils-Lesart). **Ausdrücklich nicht hergeleitet und nicht blind:** Die Wahl fiel nach dem Blick auf θ₁₃ (H569 hatte den Wert vorher gegen die Messung gestellt). Werte alt → neu: sin²θ₁₂ 0,304046 → 0,302881, sin²θ₁₃ 0,021797 → 0,022364, sin²θ₂₃ 0,494488 → 0,494101, |δ_CP| 101,51° → 102,04°, |U_e1|² 0,680785 → 0,681529, κ 0,064625 → 0,068545. Die übrigen 23 Registerzeilen hängen nicht an Z4. Register v5.13.0 und frühere unverändert (zählen als Test gegen künftige Messungen); `register_v5_13_0.json` und `k525_modell.py` eingefroren. Seed-Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
- **Runde v5-r83 (Quellstand, nicht veröffentlicht):** Bestandsaufnahme der Seed-Liste nach Art (k838, Erkundung), H569 (k839, widerlegt) und der Setzungstausch Z4 (k843) als eine Companion-Runde eingebaut, ohne eigene Rechnung: Label `sec:v5-r83-seed-order-z4`, Teile v5-r83.1 bis v5-r83.3 am Ende von `sources/research/parts/v5-research-layers.tex`; Ordner `notes/research/v5_r83_seed_ordnung_z4/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r84“, r83-Eintrag vorne eingefügt); Wiki (Forschungsstand, Offene-Probleme (OP4), Wiki-Pflege). H561–H568 und H570 gehören nicht zu dieser Runde.
- **Artikelstand:** Preprint (in Vorbereitung nach 0.12.0): Anhang D neuer oberster Abschnitt „Nächste Fassung (in Vorbereitung), gegenüber Fassung 0.12.0“ (Label `app:changes-next-z4`), Haupttext (Zusammenfassung, Abschnitt zur Stärke mit den neuen Werten, Wert |U_e1|², Setzungsliste, ein Satz im Vorhersagen-Abschnitt), Literatureintrag `layerv5r83` (Commit-Pin folgt mit dem Merge); die Register-Tabellen von 0.12.0 und die Anhänge früherer Register blieben unverändert. „One Object, Three Frames“ (in Vorbereitung nach 1.9.0): Anhang C neuer Abschnitt „Next version (in preparation) against 1.9.0“ (Label `sec:changes-next-z4`), Haupttext (Abstract, Abschnitt Strength, S\hat A-Wert, Ledger-Zeile, ein Satz vor der Registertabelle); Registertabelle und Zeilen zu v5.13.0 unverändert. Fassungsnummern und DOIs unverändert, kein Zenodo-Schritt; QAM-Paper nicht betroffen. Nicht mit LaTeX gebaut (kein pdflatex im Cloud-Container); geprüft: Klammer- und Umgebungs-Balance, Eindeutigkeit der Labels, `python tools/release_check.py` (0 Fehler).
- **Offen:** Preprint-README (`paper/preprint-de/README.md`) und OOTF-README nicht nachgezogen; Commit-Pin des Literatureintrags `layerv5r83`; das nächste Register (mit den neuen Werten) wird bei der Veröffentlichung als eigene Runde gebaut; Issues (OP-Register #17, OP4) nachzuziehen. Nächste Runde v5-r84; nächste freie Nummern H571, k844 (vor Vergabe gegen main und offene Zweige prüfen).

## 11.12.2026 · Runde v5-r82 (H561–H566): Wandkette, Band und Weil–Deligne-Paar · Claude-Thread

- **Modell:** Vorwissen, Hypothesen, Kriterien, Gegenproben und Urteile (H561–H563, H565): Claude Fable 5.2, H564 und H566: Claude Opus 5.5 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnungen k830–k832 und k834: Claude Sonnet (Subagenten), k833 und k835: Claude Opus 5.5; Rundentext und Einbau v5-r82: Claude Sonnet (Subagent) im Auftrag von Claude Opus 5.5, Cloud-Thread, Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeile für v5-r82 ergänzt).
- **Runde v5-r82 (Quellstand, nicht veröffentlicht):** H561 bis H566 als eine Companion-Runde eingebaut, ohne eigene Rechnung und ohne neue Befunde: Label `sec:v5-r82-wall-chain-band-weil-deligne`, Teile v5-r82.1 bis v5-r82.6 am Ende von `sources/research/parts/v5-research-layers.tex`; Ordner `notes/research/v5_r82_wandkette_band_weil_deligne/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r83“, r82-Eintrag vorne eingefügt, Rest der Zeile unverändert); Wiki (Forschungsstand mit Artikelstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege); die Absätze zu H561–H566 in Offene-Probleme waren schon vorhanden und blieben unverändert.
- **Urteile:** H561 trägt teilweise nach Wortlaut (für die Kette negativ: Wandprofil gibt nur Kodimension-2-Punkte, keine Zahl der Kette), H562 trägt teilweise (Deckel als Identität bei einem Potential am Summenfeld, die fehlende Zahl wandert von ε zu k/m), H563 trägt teilweise (für OP1 negativ: das Band sieht von der Kette nur den Nahtwinkel), H564 nur umbenannt (q = 3 = Gewicht ½), H565 trägt teilweise nach Wortlaut (x = n/2 + ¼ rückwärts bestimmt, für OP1 und OP4 negativ), H566 widerlegt (Kopien-Trägheit und HC-Monodromie schließen sich aus). Restannahmen der Wandkette unverändert.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert (eingefroren), OP1 bis OP5 und H543 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP1) nach der Runde nachzuziehen, soweit noch nicht geschehen.
- **Prüfung:** Der Rundentext wurde im Cloud-Container **nicht mit LaTeX gebaut** (kein pdflatex); geprüft wurden Klammer- und Umgebungs-Balance und die Eindeutigkeit des Labels, dazu `python3 tools/release_check.py` und die JSON-Gültigkeit von `qam/editions/v5_research_notes.json`.
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78; v5-r79 bis v5-r82 ändern keine Aussage der Artikel (kein Seed-Eintrag, keine Vorhersage) und sind in ihnen nicht nachgezogen; Nachzug mit der nächsten Fassung nur auf Entscheidung des Autors.
- **Stand:** Nächste Runde v5-r83; nächste freie Nummern H571, k841 (H567–H570 vergeben parallele Threads; vor Vergabe gegen main prüfen). Mögliche Folgefragen (nur Kandidaten, keine Entscheidung): das HC-Potential als Träger von Rang 1 (H562), die Viertelzelle als gemeinsamer Grund für Versatz ½ und Kern bei 45° (H565), ein Bestandsgrund für eine endliche Struktur mit 3 Elementen (H564).

## 11.12.2026 · H569 (k839): λ = ⅔ folgt aus keiner Normierungsregel, 1/√2 ist offene Alternative · Claude-Thread

- **Modell:** Hypothese vor der Rechnung, Vorab-Notiz und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k839 und Wolfram-Gegenprobe: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **H569 (Vorab Commit 9089dfda vor der Rechnung; T1 nicht blind, T2 und T3 blind; widerlegt):** Die Störung ist exakt P = √2·⅔·ΣΔo_k L_k. Ohne Anteil geben die Regeln des Bestands λ = 1 (Knotenkopie, θ₁₃ +7,8σ), 1/√2 (Lie-normierte Ströme mit dem Überlapp, θ₁₃ −0,21σ, alle Winkel innerhalb 2σ) und √2 (Prüfgleichung, +21σ); keine gibt ⅔, die Drehungsform zeichnet ⅔ nicht aus. Rückwärts verlangt θ₁₃ λ ∈ [0,676; 0,754] (1σ), ⅔ liegt bei −1,22σ. Meine Überschlagserwartung (1/√2 bei +3,7σ) war falsch. Ordner `notes/research/staerke_normierung_h569/`.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Z4 bleibt gesetzt, in `Seed_Liste.md` vermerkt; Register v5.13.0 unverändert, OP4 offen. Offen beim Autor: ob λ = 1/√2 („Strom-Störung so groß wie die Verschiebung der Brannen-Matrix“) in einem künftigen Register die Anteils-Lesart ersetzen soll (Tausch der Setzung, nicht blind). Vergeben: H569, k839. Noch in keiner Runde. Artikel nicht nachgezogen.

## 11.12.2026 · Seed-Liste: Bestandsaufnahme gegen das Register und Ordnung nach Art (k838) · Claude-Thread

- **Modell:** Auswertung und Umordnung: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Auszüge (Register-Eingaben, Seed-Digest): Claude Sonnet (Subagenten). Tabelle: `llm/Modell-Einsatz.md`.
- **Auftrag des Autors (11.12.2026):** Zahl der Input-Parameter und Setzungen auf ein Minimum bringen. **Erkundung ohne Vorab-Notiz**, Ordner `notes/research/seed_minimum_2026_12_11/` (PR #927 gemergt): frei stetig sind nur drei Messzahlen (φ, m_τ, Δm²₃₁; m_Z Einheit); Z1, Z2, Z4 sind feste Werte mit gesetzter Lesart; S10 benutzt keine Registerzeile; das Register hängt an 13 Prämissen ohne Seed-Nummer; k838: m_β mit den eigenen Winkeln des vollen Modells 8,826 statt 8,868 meV (keine Wolfram-Gegenprobe).
- **Entscheidung des Autors (Karte, 11.12.2026): „Liste ganz neu ordnen“.** `Seed_Liste.md` hat oben den neuen Abschnitt „Ordnung nach Art“ (A Messzahlen, B Werte mit Lesart, C Bit, D Setzungen, P Prämissen P1–P13, Geltungsbereiche). Die alten Tabellen und das Änderungsprotokoll stehen unverändert darunter.
- **Stand:** Kurzformel gleich (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gefallen, Register v5.13.0 unverändert, OP1 bis OP5 offen. Offen beim Autor: S10 aus dem Geltungsbereich nehmen; m_β und m_ββ im nächsten Register auf eigene Winkel umstellen. Vorgemerkt: Test H569 (k839) zur Anteils-Lesart hinter Z4 (Normierung der Ströme aus den Generationsfeldern, Vorwissen H255, H258, H261, H264, H293, H451). Vergeben: k838. Artikel nicht nachgezogen (kein neuer Befund zur Physik).

## 11.12.2026 · H568 (k837): Eine zweite freie Zahl am Band ist nur ein Fitparameter · Claude-Thread

- **Modell:** Hypothese vor der Rechnung, Vorab-Notiz, Gegenprobe und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k837: Claude Sonnet (Subagent, brach durch ein Nutzungslimit ab, nachdem Skript und Ausgabe fertig waren); Buchführung: Claude Sonnet. Tabelle: `llm/Modell-Einsatz.md`.
- **H568 (Vorab Commit e26e80de vor der Rechnung, Rückwärtssuche, V1 nicht blind; widerlegt nach der Urteilsregel, a, b und c nicht erfüllt):** gefragt war, ob eine zweite freie Zahl am Band (H565) mehr leistet als ein Fitparameter. (a) nicht erfüllt: kein Paar erfüllt alle vier Ablesungen A (OP1), B (OP2), C′ (OP3), D (OP4); Fehlmaß F₄ = 0,0512752 Zellen in V1 (x und Zellenwinkel α frei; am Fensterrand x = 3,6378188, begrenzt durch B mit m = 4; A und B schließen sich aus, kein x = (n + ½)/m im Fenster) und 0,0544855 in V2 (x und Startversatz h frei; θ = π/12, α = π, σ = −1, h = 0,278848, B mit m = 2); Schwelle 10⁻⁶. (b) nicht erfüllt: unter 2000 Sätzen zufälliger Zielwerte (Saat 568) ist das Fehlmaß in 32,9 % (V1) bzw. 85,1 % (V2) mindestens so klein (p₄ = 0,3290 / 0,8505; Schwelle 0,005); in V2 ist der echte Satz schlechter als der Median der Zufallssätze (0,0202). (c) nicht erfüllt: mit OP1 und zwei Gleichungen gibt es je Variante genau eine Lösung vom Typ (C′, D), keine mit B: V1 θ = π/6, q = 3, m′ = 3, x = 3,6394107824, β = 0,549539505, α = 1,452064427 (83,2°, kein Bestandswinkel); V2 α = 2π, σ = +1, θ = π/6, q = 1, m′ = 4, x = 3,6409885299, β = 0,549301373, h = 0,442344803; Zufall liefert mindestens so viele Lösungen in 29,1 % (V1) bzw. 82,8 % (V2) der Sätze (p₃; Mittel n₃′ 1,16 bzw. 2,98); beide x sind nicht der Kettenpunkt 4 + c = 3,6402189. Einordnung: mit zwei freien Zahlen sind zwei Gleichungen immer erfüllbar, das Fenster A ist ein Intervall, OP2 geht mit OP1 in keiner Variante zusammen; die Rückwärtssuche am Band mit den Ablesungen aus H565 ist ausgeschöpft (eine Zahl bündelt OP2/OP3 ohne OP1, zwei Zahlen fügen nur einen Fit hinzu), die Ablesungen bleiben gesetzte Lesarten (H567: B liest die Monodromie). Alles Gefundene ist rückwärts bestimmt. Methode: das Kontrollverfahren (Toleranz 0, zufällige Zielwerte, dieselben diskreten Wahlen) trennt sauber und ersetzt das schwache Kriterium aus H565. Rechnung 13 PASS, 0 FAIL, 60 s; Wolfram-Gegenprobe bestätigt die zwei Lösungen, das Fehlen von B und F₄(V1), F₄(V2) und die Zufallskontrolle nur in Python; der erste Wolfram-Versuch lief in die Zeitgrenze (in `k837b_out.txt` vermerkt). Frame: Zahlensuche in Zellen, Fenster A = 2σ-Fenster von m_W in β (k358), keine weitere Abbildung.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP5 offen. H568 noch in keiner Runde (v5-r82 enthält H561 bis H566, eine spätere Runde wäre v5-r84 mit H567, H568). Nächste freie Nummern voraussichtlich H571, k844 (vor Vergabe gegen main und offene PRs prüfen). Artikel unverändert (Stand v5.13.0). PR #934. Ergebnis: `notes/research/band_zwei_zahlen_h568/Ergebnis_H568_Band_zwei_Zahlen.md`.

## 11.12.2026 · H567 (k836): Die Viertelzelle ist die Lage der Kern-Achse, nicht eine Folge der Kette · Claude-Thread

- **Modell:** Hypothese vor der Rechnung, Vorab-Notiz und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k836, Gegenprobe und Notizen: Claude Sonnet (Subagenten). Tabelle: `llm/Modell-Einsatz.md`.
- **H567 (Vorab Commit 923b9708 vor der Rechnung, im Kern nicht blind; nur umbenannt nach der Urteilsregel, nur a erfüllt):** gefragt war, ob der Bestand die Viertelzelle aus H565 enthält. (a) erfüllt, exakt (64 PASS, 0 FAIL, Wolfram stimmt überein; der erste Lauf mit 1 FAIL durch Skriptfehler ist als `k836_out_lauf1_fehlerhaft.txt` behalten): an der gekräuselten Wand u(θ) = s·i + cos θ·j + sin θ·k ruht ein reeller Kern-Strahl unter dem Wörterbuch D(χ) genau bei θ ≡ χ ± π/2 (mod 2π), eine Viertelzelle und eine Dreiviertelzelle hinter der Stelle, an der die Spiegelrichtung auf der Kern-Achse liegt; der Strahl ist dort 45° oder 135° (K = ⅔); s = +1 hat 45° bei χ + π/2 und 135° bei χ − π/2, s = −1 umgekehrt; die Monodromie Ad_d(π) tauscht die zwei Stellen und die zwei Strahlen; unter DW und D2 ruht nirgends ein reeller Strahl (det v = 1); Gitterkontrolle 192 Lösungen gleich der vorhergesagten Menge. Das ist H479 K2 an der gedrehten Wand: „Viertelzelle“ heißt „Kern-Achse quer zur Spiegelrichtung“, also die Wahl des Wörterbuchs (D1 gegen D3 ist genau eine Viertelzelle). (b) nicht erfüllt: d(π) wirkt auf keinem Bestandsraum als −1; der Versatz ½ aus H270 (S(2π) = −1) steht an der ganzen Zelle (d(2π) = −1 auf dem Strang, +1 auf dem Paarraum), die halbe Zelle ist die Monodromie (Strang Ordnung 4, Paarraum σ_x); die Ablesung B aus H565 liest also die Monodromie, nicht den Versatz aus H270, und die in H565 als Lesart gesetzte Kopplung „OP2 und OP3 sind eine Bedingung“ gilt im Bestand so nicht (Kern-Ruhe an der Viertelzelle und Seitentausch an der halben Zelle hängen zusammen, der Versatz ½ von OP2 ist eine dritte Stufe, die ganze Zelle); Präzisierung zu H565, dessen Urteil bleibt. (c) nicht erfüllt: cos(m·τ₀ − χ) ≠ 0 exakt für m = 1…4 und χ ∈ {0, π/2}; kleinste Abstände in Zellen 0,030438 (χ = 0, m = 2) und 0,060876 (χ = π/2, m = 4), bis m = 28 0,0064976 (m = 16) bzw. 0,0054725 (m = 25), kein Kriterium; keine Bestandsstelle legt die Lage χ der Kern-Achse gegen die Spiegelrichtung fest (D1 ist gesetzte Spiegel-Lesart aus H276). Hergeleitet (exakt): die Lösungsmenge. Gesetzt: D(χ) samt χ, W′, die Viertelzelle je Umlauf aus H565 (rückwärts bestimmt). Nur umbenannt: Z2 als „Kern steht eine Viertelzelle hinter der Spiegelrichtung“. Nachträglich (kein Befund): im Band-Bild hieße x = n/2 + ¼, dass der Kopf im Vier-Takt abwechselnd an einer ausgeglichenen Stelle und an einer Ruhestelle (45°, dann 135°) liest, vier Umläufe bringen ihn zurück (passend zu H551); die Kette mit 4 + c Zellen tut das nicht. Abweichung von der Vorab-Notiz: d(θ) dreht in der Konvention von k820 als exp(−θ·i/2) statt exp(θ·i/2), das ändert nur den Drehsinn der Zählung, nicht die Lösungsmenge. Frame: rahmenfreie Wandalgebra, keine Abbildung nach M, das m_W-Fenster geht in kein Kriterium ein.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gesenkt, Z2 bleibt, `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP3 offen; Strang Z2 bleibt vom Autor angehalten. H567 noch in keiner Runde (v5-r82 baut ein paralleler Thread, eine spätere Runde wäre v5-r83). Nächste freie Nummern: H568, k837 (H569 und k839 hat ein paralleler Thread reserviert, k838 ist vergeben; vor Vergabe gegen main und offene PRs prüfen). Artikel unverändert (Stand v5.13.0). PR #931. Ergebnis: `notes/research/viertelzelle_kern_ruhe_h567/Ergebnis_H567_Viertelzelle_im_Bestand.md`.

## 11.12.2026 · H565 (k834): Eine Viertelzelle je Umlauf bündelt OP2 und OP3, OP1 und φ nicht · Claude-Thread

- **Modell:** Hypothese vor der Rechnung, Vorab-Notiz und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k834 und Notizen: Claude Sonnet (Subagenten). Tabelle: `llm/Modell-Einsatz.md`.
- **H565 (Vorab Commit ab562f2e vor der Rechnung, Rückwärtssuche, exakt und nicht blind; trägt teilweise nach Wortlaut der Vorab-Regel, in der Sache für OP1 und OP4 negativ):** gesucht war die Zahl x der Zellen je Umlauf des Bands (Zelle = Ganghöhe, Spirale mit Naht), die OP1 (A: β = 2/x im m_W-Fenster), OP2 (B: Versatz ½), OP3 (C, C′: drei Köpfe bzw. Kern bei 45°), OP4 (D: φ = 0,0395773) und OP5 (E: r₁ ≠ 0) zugleich löst. Ergebnis (exakt, Python und Wolfram, 15 PASS, 0 FAIL; der erste Lauf mit 1 FAIL durch zu enge Prüftoleranz einer Selbstkontrolle ist als `k834_out_lauf1_fehlerhaft.txt` behalten): höchste Trefferzahl in [1, 10] ist 3 (Zufallsanteil 0,000756 < 0,05), auf 108 Intervallen in 18 Häufungen bei 1,25; 1,75; …; 9,75, Gesamtmaß 0,0068; dort gelten OP2 (B mit m = 2), OP3 (C′: α = π, Kern-Winkel π/4, |r₁| = ¼) und OP4 (D mit m = 4) zugleich, OP5 ebenfalls; die Zahl ist x = n/2 + ¼ (eine Viertelzelle je Umlauf), verschoben um Δx = q·φ/(4α) (0,0016 bis 0,0094); der Kette am nächsten liegt die Häufung bei x = 3,75 (β = 2/x ≈ 0,533, außerhalb des m_W-Fensters). Keine Trefferzahl 4: im Fenster A (x ∈ [3,6378188; 3,6425228]) erfüllt kein x eine weitere Ablesung; nächste Toleranzintervalle B (m = 4, Zentrum 3,625) 0,0103, D (m = 3, q = 3, α = π, Zentrum 3,654069) 0,0114, C′ (3,75) 0,0975, C (x = 4) 0,357; erwartete exakte D-Lösungen im Fenster 0,376, gezählt 0. Lösungsmengen in [1, 10]: B 63, C 7, C′ 90 verschiedene (108 Treffer), D 720. Kontrollpunkt Kette x = 4 + c: Reste r₁ = −0,3598, r₂ = +0,2804, r₃ = −0,0793, r₄ = −0,4391, keine Ablesung außer A und E erfüllt. Einordnung (nachträglich): (1) OP2 und OP3 sind am Fund eine Bedingung: |r₁| = ¼ gibt von selbst |r₂| = ½; eine Viertelzelle je Umlauf ist bei α = π der Winkel 45° und nach zwei Umläufen der Versatz ½, ein möglicher Zusammenhang zwischen dem Versatz ½ (H270) und dem Kern bei 45° (Z2), als Lesart gesetzt, nicht hergeleitet; (2) OP4 nur umbenannt: bei x = n/2 + ¼ ist r₄ = 0, φ wird von Hand als kleine Abweichung eingetragen, jede kleine Zahl passt, mit Toleranz 0 fallen die D-Zentren mit keinem anderen Zentrum zusammen (höchste Trefferzahl 2); (3) OP1 passt nicht dazu: die Kette verlangt 3,6402 Zellen, die Viertelzelle 3,75; (4) das Zufallskriterium der Vorab-Notiz war schwach (der Anteil zufälliger x mit der höchsten Trefferzahl ist das Maß der Treffermenge, kein Strukturmaß), künftig Treffer bei Toleranz 0 bzw. Vergleich mit zufälligen Zielwerten, deshalb „nach Wortlaut“. Die Erwartung der Vorab-Notiz traf für das Fenster zu, die Dreier-Häufung war nicht erwartet. Hergeleitet: nichts (rückwärts bestimmt); exakt: die Lösungsmengen. Gesetzt: Spirale, Zelle = Ganghöhe, Ablesungen A bis E, Toleranzen, Suchbereich. Nachträglich: Einordnung, Zusätze der Rechnung (als ZUSATZ markiert). Abweichungen von der Vorab-Notiz: obere Fenstergrenze dort gerundet 3,64254, exakt 3,642523; Toleranzen B, C′ absolut in r, C absolut in x, D relativ 1 %; Wolfram: ausgeführter Code mit Union statt Sort, Ausgabe von Hand kopiert.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), kein Eintrag gesenkt, `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP5 offen. Mögliche Folgetests: (i) die Viertelzelle als gemeinsamer Grund für Versatz ½ und Kern 45° im Bestand prüfen (führt D₋ aus H270 auf dem Band mit |r₁| = ¼ auf K = ⅔?); (ii) Kette und Viertelzelle verbinden (zwei Zellenlängen, 3,6402 gegen 3,75); (iii) das Band mit einfügender Naht und mehreren Köpfen. H561 bis H563 und H565 noch in keiner Runde (nächste Runde v5-r82); H564 und k833 hat ein paralleler Thread vergeben (Weil–Deligne-Anbindung, PR #924). Nächste freie Nummern: H567, k836 (H566 und k835 hat ein paralleler Thread reserviert), Punkt 132. Artikel unverändert (Stand v5.13.0). PR #925. Ergebnis: `notes/research/band_rueckwaerts_h565/Ergebnis_H565_Band_rueckwaerts.md`.

## 11.12.2026 · H570 (k840): Heisenberg-Kompensator neu entworfen (Mittelung über die Klein-Gruppe, Abschluss statt Potential) · Claude-Thread

- **Modell:** Bestandsaufnahme, Entwurf, Vorab-Notiz, Rechnung k840, Wolfram-Gegenprobe k840b und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread „Heisenberg-Kompensator neu designen“, Cloud-Container), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md`.
- **Anlass:** Auftrag des Autors vom 11.12.2026, den Heisenberg-Kompensator von Grund auf neu zu entwerfen; der Autor hat dafür den am 03.12.2026 angehaltenen Strang Z2 wieder aufgenommen („Wieder aufnehmen.“).
- **H570 (Vorab Commit 7dd8a244 vor der Rechnung; Teil A und B nicht blind, Teil C blind; trägt teilweise):** Der Kompensator als Mittelung über die Klein-Gruppe {1, J_B = L8·C, X = R8·C, J_L = L8⁻¹R8} ist der Projektor auf den 45°-Strahl des Kerns; die vier Charakter-Projektoren (Ränge 1, 1, 7, 7) geben Frame-Kompensator, rechten Frame-Kompensator und Kern-Projektor als Summen. Die Abschlussgleichung des Bestands ([𝓜₁₆, P̂] = 0) mit P̂ = Strahl des Zustands gibt auf dem Kern ±45° (K = ⅔); der Defekt cos² 2θ ist ein Normquadrat, Kanalwahl, λ_H > 0 und α₀ > g aus H387 entfallen. Gesetzt bleiben D1 (zweiseitiger Frame-Tausch), D2 (Sektor = Strahl des Zustands), D3 (ein C); Z2 ist auf D2 umgeschrieben (siebte Fassung desselben Bits), nicht hergeleitet. Blind: Die Kernwörter der Lage (N) liegen bei 0°, ab Grad 6 auch bei 60° und 120°, nie bei 45°; in (G) bei −3δ. Rest² der Prüfgleichung (H293) = 16 × Produkt der Feld-Defekte nur als Dreifachwinkel-Formel. Nachträglich: Kern-45° ⇔ δ = π/12 + nπ/6 über einen mitgeführten Kompensator, bekannte Beziehung „Kernphase = 3δ“.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Z2-Verlauf in `Seed_Liste.md` ergänzt, Register v5.13.0 unverändert, OP1 bis OP5 offen, Wandkette und H543 nicht berührt. H570 noch in keiner Runde. `AGENTS.md` (Stand-Absatz) in diesem PR nicht geändert, um Konflikte mit parallelen Threads zu vermeiden. Artikel: kein Abgleich nötig (kein Befund, der in Preprint, OOTF oder QAM-Paper steht, ändert sich). Mögliche Folgetests (Entscheidung des Autors): D2 aus der Messungs-Lesart des HC begründen; 60°/120°-Kernwörter gegen die Kopien-ℤ₃; Entwurf mit Namensregelung als Companion-Runde. Vergeben: H570, k840; nächste freie Nummern nach Prüfung H571, k841 (H565 Band, H566 Shtuka, H567–H569 andere Threads).
- **Erkundung k841 (11.12.2026, Idee des Autors „zwei Kreise, zusätzliches Bein“, vorab Commit 52f71071, kein Urteil, keine H-Nummer):** Kernblock von J_B,t exakt {{sin 3t, cos 3t}, {cos 3t, −sin 3t}}, Periode 120°, der Kopienschritt wirkt im Kern nicht, die drei Stellungen sind nicht die Kopien-ℤ₃. Ein drittes Bein (drei Spiegelungen im Abstand 40°, einseitiger Abschluss, Form 4 sin² 3θ) schließt alle 414 Kernwörter der Lage (N) in einer Stellung (vorher 366). Felder und Kernwörter schließen in keiner Bauart zugleich (Abstand in t 10° am Baum, 5,5° gemessen). Die Beinzahl trennt (N) nicht von (G). Gesetzt: Lesart, Bauarten, Stellung. Seed-Liste gleich. Ordner `notes/research/kompensator_beine_k841/`. Vergeben: k841; nächste freie Nummern nach Prüfung H571, k842.
- **Erkundung k842 (11.12.2026, Auftrag des Autors „Beine verbiegen“, vorab Commit b17099b7, kein Urteil):** Bein mit zwei Parametern J(t, s), Bieger K = (L8 + R8)/2 (null auf den Richtungen, dreht nur den Kern). Felder schließen bei t_k = 2δ + 270° − 240°·k, nötige Biegung s_k = 3δ − 60°·k (Baum 45°, −15°, −75°; gemessen 38,197°, −21,803°, −81,803°); damit 414 von 414 Kernwörtern und 3 von 3 Feldern zugleich. Zerlegung: gemeinsame Kernphase 3δ plus Kopienschritt mit −L8/2 statt G. Gesetzt: Lesart, Bieger, Biegungen; am gemessenen δ rückwärts bestimmt (enthält φ). Seed-Liste gleich. Ordner `notes/research/kompensator_beine_biegen_k842/`. Vergeben: k842; nächste freie Nummern nach Prüfung H571, k844 (k843 und Runde v5-r83 belegt der Setzungs-Thread).
- **H571 (k844, 11.12.2026, Auftrag des Autors „weiter“, vorab Commit 6054bc9b, trägt teilweise; in der Sache bleibt die Zutat gesetzt):** Familie T(a, b) = e^{a·L8 + b·R8}, Kernladung c = (a + b)/(a − b). Die Deckung der Lage (N) (414 von 414 Kernwörtern, 3 von 3 Feldern) verlangt c·120° ≡ ±60° (mod 180°), für ganzes c also c ≢ 0 (mod 3) (exakt, Wolfram k844b). Die Kopienschritte des Bestands haben c = −3 (Fluss von G) und c = 0 (ψ); L8 allein c = +1, R8 allein c = −1. Kein Produkt bis Länge 3 aus zehn Bestands-Operatoren dreht den Kern um ±60° (Kern-Gruppe D4, H392); H477 spricht gegen L(e₈) allein. In der Lage (G) schließen Biegungen 0, 3δ, 6δ alle 546 Kernwörter und 3 Felder (blind), ohne 60°-Schritt. Gesetzt bleiben Bauart, Schritt der Kernachse und Phase 3δ. Seed-Liste gleich, Register unverändert, Z2 und OP3 offen. Ordner `notes/research/kopienschritt_kernladung_h571/`. H571 noch in keiner Runde. Artikel: kein Abgleich nötig. Nächste freie Nummern nach Prüfung H572, k845.
- **H574 (k847, 11.12.2026, Auftrag des Autors „mach das“, vorab Commit fe3822e9, nur umbenannt):** R8 allein als zahme Trägheit zum Weil–Deligne-Paar des HC (J = L8⁻¹R8, H564/H566). Der Raum N = A X C (Dimension 28) hat mit σ_R = e^{(2π/3)R8} einen vertauschenden Teil der Dimension 14, mit σ_L = e^{(2π/3)L8} ebenfalls 14, mit ψ 0. R8 und L8 vertauschen mit J; 1 und J_L lassen σ fest, J_B, C16, X kehren es um, also q ≡ ±1 (mod n). q = 3 (Gewicht ½) verträgt keine Ordnung 3; q = 5 geht, aber für L8 genauso. Keine Ordnung, kein Gewicht ausgewählt. Berichtigung zur Vermutung aus H566/H571: „gleiche Phase auf Kern und Richtungen“ ist nicht nötig. Seed-Liste gleich, Register unverändert, Z1, OP1, OP3 offen. Ordner `notes/research/traegheit_r8_h574/`. H574 noch in keiner Runde. Artikel: kein Abgleich nötig. H572/k845 und H573/k846 gehören dem Band-Thread; nächste freie Nummern nach Prüfung H575, k848.
- **H576 (k849, 11.12.2026, Auftrag des Autors per Karte „60°/120°-Wörter gegen Kopien“, vorab Commit aaccd413, widerlegt; Teil A nicht blind, B und C blind):** Die Marken 0°, 60°, 120° der Kernwörter der Lage (N) sind keine Bahn der Kopien-ℤ₃. Umbenennung k ↦ k + 1, ψ, e^{(2π/3)G} und τ lassen alle 414 Wörter in ihrer Klasse, nur die Spiegelung k ↦ −k tauscht 60° und 120°. Mit freien Phasen tragen 366 Wörter die Form 0 und je 8 eine der sechs Formen ±2(α_a − α_b); die drei Kanten gleichen Umlaufsinns fallen am symmetrischen Punkt auf dieselbe Marke (Marken = Differenz a − b mod 3). Die Kanten-Regel für die Beine schließt 366 von 414, die freie Zuordnung 414; sie bleibt Wahl, die Zutat aus H571 bleibt gesetzt. Blind dazu: Grad 8 ohne neue Marke; bei allen Klammerungen des Grads 6 eine vierte Form ±2(α_0 + α_1 + α_2) (Marke ∓6δ, je 144 Wörter). Nachtrag k849c (nachträglich): die drei Beine aus k842 schließen 7506 von 7794 Kernwörtern aller Klammerungen, Präzisierung zu k842/H571 („414 von 414“ gilt für die genormten Wörter). Seed-Liste gleich, Z2 und OP3 offen. Ordner `notes/research/marken_kopien_h576/`. Noch in keiner Runde. Nächste freie Nummern nach Prüfung H577, k850.

## 11.12.2026 · H563 (k832): Ein Band mit einem Kopf sieht von der Wandkette nur den Nahtwinkel · Claude-Thread

- **Modell:** Hypothese vor der Rechnung, Vorab-Notiz und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k832 und Notizen: Claude Sonnet (Subagenten). Tabelle: `llm/Modell-Einsatz.md`.
- **H563 (Vorab Commit 434ba524 vor der Rechnung, Teil a exakt und nicht blind, Teil b blind, Teil c teils blind; trägt teilweise nach der Vorab-Regel, für OP1 negativ):** H563a erfüllt (exakt, Python und Wolfram, 17 PASS, 0 FAIL; der erste Lauf mit 2 FAIL durch Fehler in den Prüfungen, Toleranz und Auswahl der Brüche, ist als `k832_out_lauf1_fehlerhaft.txt` behalten): Zelle = Ganghöhe π gibt dem Ring (k, s) k + s·c Zellen, c = τ₀/2π irrational (cos τ₀ = −7/11); der Versatz nach m Umläufen ist ‖m·c‖, unabhängig von k und s (größte Abweichung 6e-49); für (4, +1) 3,6402 Zellen je Umlauf, mit vier Blättern (H551) 14,56; nie exakte Rückkehr, die Rückkehren folgen den Näherungsbrüchen von 4 + c = [3; 1, 1, 1, 3, 1, 1, 6, 1, 2] (11/3, 40/11, 51/14, 91/25, …); 21 Rückkehren unter 0,1 Zellen bis N = 400, erste zustandsgeschlossene (m ≡ 0 mod 4) bei N = 102, m = 28, Versatz 0,074; erste mit m gerade N = 51, m = 14, 0,037; genau drei Lückenlängen (0,0055 / 0,0369 / 0,0424). H563b nicht erfüllt (blind): keine der fünf Zellenlängen {π, π/2, 2π, 1, ½ ln 3} zeichnet (4, +1) aus; bei π, π/2, 2π sind alle 18 Werte gleich (0,4391 / 0,1218 / 0,2804), bei a = 1 Minimum (8, +1) 0,0098, (4, +1) Rang 10; bei ½ ln 3 Minimum (2, −1) 0,0157, (4, +1) Rang 11; Zufallserwartung 0,028; der Kopf sieht von der Kette nur den Nahtwinkel c, k fällt heraus. H563c nicht erfüllt (teils blind): das Band der Kette verhält sich im Automaten wie die ganzzahligen Ringe (beschränkt, periodisch: Regel 110 Kette 43 Bitfolgen, Periode 25; Ring 14 38/27; Ring 15 40/28; Spirale mit einfügender Naht 76, keine Periode, wächst; Kopierregel überall 1 außer Spirale); das „wächst: ja“ der Kette im 4000-Schritte-Lauf ist Einschwingen (Zusatzlauf 40000 Schritte: 51 Bitfolgen, Periode 25, kein Wachstum; Spirale 269 und wachsend, teils trivial wegen wachsender Bitfolgenlänge); Ergebnis schwellenabhängig (0,4: 13/Periode 3; 0,5: 43/25; 0,6: stirbt aus), Diskretisierung ohne Einfluss; die Naht der Kette ist eine Phasennaht, sie fügt keine Zellen ein. H563d (nur Befund): N = 29 gibt a* = 1,5774 (0,42 % von π/2), keine Wertung; N = 4 ist Identität; der konjugierte Ring 4 − c hat dieselben Versätze. Warum teilweise: a erfüllt, b und c nicht, aber das Band ist als Maschine ohne weitere Wahl wohldefiniert. Die fehlende „Länge je Zelle“ aus H310 liefert die Kette als Ganghöhe π (Lesart gesetzt), aber weder k = 4 noch den Drehsinn; die einfügende Naht aus H310 fehlt weiter. Hergeleitet (exakt): a. Gesetzt: die Lesart „eine Spinor-Linie, geschlossen als Ring der Kette“ (im Bestand drei Formen: H309, H310, H349; mit der Definition des Autors ist der Test zu wiederholen, falls sie abweicht), Zelle = Ganghöhe π, ein Kopf mit Fenster einer Zelle, Automat (Regel 110, Kopierregel, Schwelle 0,5, Start S1, Fenstermittelung). Nachträglich, nicht vorab: Start S2, 40000-Schritte-Lauf. Abweichungen von der Vorab-Notiz: Zusatzläufe S2 und 40000 Schritte; das Messraster tastet nur floor(14,56) = 14 Zellen ab; bei Gleichstand in b gilt Rang 1 für alle; „vier Umläufe“ in a als m ≡ 0 mod 4 gelesen. Wolfram-Gegenprobe stimmt überein (a3 dort nur Maschinenpräzision 5,7e-14; Ausgabe von Hand aus dem Evaluator kopiert; deckt Teile a, b, d, nicht den Automaten).
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, H543 und OP1 bis OP5 offen. Mögliche Folgetests: Test mit der Band-Definition des Autors; Spirale mit einfügender Naht und einem Kopf; HC-Potential als Träger von Rang 1 (aus H562). H561 bis H563 noch in keiner Runde (nächste Runde v5-r82). Nächste freie Nummern: H564, k833, Punkt 132. Artikel unverändert (Stand v5.13.0). PR #923. Ergebnis: `notes/research/band_ein_kopf_h563/Ergebnis_H563_Band_ein_Kopf.md`.

## 11.12.2026 · H562 (k831): Ein Potential am Summenfeld macht den Deckel der Stelle zur Identität, η bleibt offen · Claude-Thread

- **Modell:** Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k831: Claude Sonnet (Subagent); Buchführung: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **H562 (Vorab Commits 4ef6c4e1 und 21486386 vor der Rechnung, Teil a exakt und nicht blind, Teil b Wortlaut-Prüfung, Teil c blind bis auf sechs genannte Handwerte; trägt teilweise):** H562a erfüllt (exakt, sympy und Wolfram, 30 PASS, 0 FAIL; der erste Lauf mit 4 FAIL aus Vergleichsfehlern im Prüfcode ist als `k831_out_lauf1_fehlerhaft.txt` behalten): haben M- und T-Bild gleiches k und gleiche Masse m und wirkt der Massenterm als ein Potential ½m²(a q_M + b q_T)², ist u² = m⁴(a² − b²)²/4 ≥ 0, die Resonanz-Instabilität aus H74 (u² < 0) kommt nicht vor; bei |a| = |b| liegt die Stelle für jedes k und m genau auf dem Deckel (ε = ±m² = Δ/2, Rang 1, Jordan-Block, ω_w = k, die Masse fällt aus der Frequenz, passend zu „u² = 0 ist der Lichtkegel“, H318, H558); getrennte Potentiale (H77 wörtlich) geben ε = 0; in Φ = q_M + i q_T spürt nur die 45°-Quadratur die Masse. H562b teilweise: gleiche Gewichte stehen im Bestand (H77 Lesart B, dazu S1), Rang 1 („ein gemeinsames Feld“) steht nirgends (H77 führt zwei getrennte Bilder, H74 führt ε frei); die 45°-Stellen (H380, k778, H297) betreffen andere Objekte; Belege in `k831_belege_teil_b.md`. H562c nicht erfüllt: 260 Gleichungen (fünf Längen, U1/U2, beide Vorzeichen, n = 0…12), 189 Lösungen im Bereich der Rechnung, kein Treffer im Fenster, Zufallserwartung 0,14 (global) bzw. 0,16 (lokal); nächste Lösungen Ring U1 s=+ n=7 β = 0,547516 und Meridian U1 s=+ n=4 β = 0,547102 (außerhalb, kein Befund); die sechs Handwerte sind reproduziert. Lesart: verschoben, nicht gesenkt: vorher „Deckel (braucht Dämpfung) + freies ε“, jetzt „ein Potential am Summenfeld (gesetzt) ⇒ Deckel als Identität, ohne Dämpfung“ + freies k/m (am Kettenpunkt k/m = 1,344369, x = 1,807329); die Zahl der fehlenden Zahlen bleibt eins; neu gesetzt: gemeinsames k und m für beide Bilder, Rang 1 des Potentials; für die Wand der Kette nichts Neues (u² = 0 bleibt Restannahme), gewonnen ein zweiter Satz für u² = 0 ohne Relaxation. Nachträglich (kein Befund, nicht gerechnet): das HC-Potential η(B − μ₀²A)² (`wiki/Forschungsstand.md`) hat dieselbe Form, gilt aber für die HC-Kreisanteile A, B; ein Wörterbuch (A, B) ↔ (M-Bild, T-Bild) wäre ein möglicher Folgetest. Grenzen: Teil b nur Wortlaut an den vorab genannten Stellen, `op_stelle_aufbau_2026_12_09/` für k776/k778 nicht einzeln durchsucht; Wolfram deckt Teil a und sechs Fälle aus c.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, H543 offen ((C), (T_U) nur nebeneinandergestellt), OP1 bis OP5 offen. Offene Kandidaten: HC-Potential als Träger von Rang 1, ein Grund für k/m, Messvorschriften V8 und V10 (Experiment). H561 und H562 noch in keiner Runde (nächste Runde v5-r82). Nächste freie Nummern: H563, k832, Punkt 132. Artikel unverändert (Stand v5.13.0). PR #922. Ergebnis: `notes/research/stelle_summenfeld_h562/Ergebnis_H562_Stelle_Summenfeld.md`.

## 11.12.2026 · H561 (k830): Wandprofil in der Feldgleichung D_θ, die Kette ist auch mit Profil kein Lösungstyp · Claude-Thread

- **Modell:** Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k830: Claude Sonnet (Subagent); Buchführung: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **H561 (Vorab Commit f6d36f4b vor der Rechnung, Teil a im Kern nicht blind, Teile b und c blind; trägt teilweise nach Wortlaut der Vorab-Regel):** H561a erfüllt (numerisch im 16-dimensionalen Raum, Reste ≤ 2,3·10⁻¹⁴, im 2×2-Bild exakt mit Wolfram): der Unterraum U hängt nicht vom Profil ab, auf U gilt M(ρ) = (ω + iΘ′(ρ)/2)·J_m + (κ/2)·I_w, der Θ′-Term ist −Θ′·G mit G = ½·L₈ auf U, S(θ) wirkt als diag(e^{−iθ/2}, e^{+iθ/2}), S(2π) = −1; das Tiefenprofil steht als ortsabhängiger Imaginärteil der Frequenz in der Wandalgebra, Rest (4-dim) und Kern tragen keine Wand. H561b erfüllt, mit zwei offen genannten Einschränkungen: (1) W1 war in der Vorab-Notiz unscharf benannt; wörtlich „Reflexionskoeffizient null“ (Lesart A) hat für kein Profil eine Lösung mit Δ ≢ 0 (P1 exakt: Reflexion ∝ sin(Δ/2)), die Handformel Δ = 2·arctan(μ/ω) gehört zur Bedingung „Zweigwechsel“ (Lesart B; für ω > κ/2 die beidseitig abklingende Lösung), Berichtigung der Benennung, Kriterien nicht geändert, beide Lesarten berichtet; (2) W2 in der rohen Form ist bei P3 und P4 von der Intervalllänge abhängig, zentriert (D1) nicht. Unter B und W2 haben P2 bis P4 alle Lösungen mit Δ ≢ 0 und κ ≠ 2ω, wortgetreu (A oder rohes W2) 2 von 3; alle Lösungsmengen Kodimension 2 (Rang 2 an 40 Nullstellen), bei festem (ω, κ) isolierte Punkte; für ω > κ/2 keine beidseitig abklingende Lösung in den abgesuchten Fällen. H561c nicht erfüllt: bei ω = 1, κ² ∈ {5, 8}, K_ρ = 2 erfüllt keine Tiefe d ∈ (0,05; 4π] eine Bedingung (0 Nullstellen, Wolfram-Minima 0,07 bis 1,1), c1 bei d = ½ ln 3 kein Treffer (|r| zwischen 0,185 und 5,40; relative Diskriminante 0,0026 bis 0,126), c3 0 Nullstellen; Zufallserwartung 0 (strukturell: ein freier Parameter, Kodimension-2-Bedingung); die Rampe löst bei K_ρ = ±0,2138 (κ² = 5, d = 7,9296) und ±0,8128 (κ² = 8, d = 3,8425). Bericht: P1 0,9273 und π/2 wie vorab, 2·arctan wie bei τ₀, aber μ/ω = 3/√2 hieße κ² = 22ω², kein Punkt der Kette; am Null-Punkt κ = 2ω läuft die P1-Lösung gegen Δ = 0; elliptische Lesart ohne Jordan-Block; ω frei bei K_ρ = 2: Lösungen bei ω ≈ 0,24 bis 0,93 (zählt nicht). Folge: Der letzte offene Kandidat innerhalb von D_θ ist geprüft; H554, H556, H558, H561 zusammen: D_θ trägt die Wandalgebra, aber nicht die Kette (weder mit linearem Winkel noch mit Profil). Grenzen: Raster P3/P4 grob (96 × 10), „leer“ nur im abgesuchten Bereich, ω > κ/2 nur an wenigen Punkten, Teil a im vollen Raum nur numerisch (`k830b_gegenprobe.wl` nicht ausgeführt, ausgeführt `k830b_gegenprobe_kurz.wl`), zwei fehlerhafte erste Läufe aufbewahrt (`k830_out_lauf1_fehlerhaft.txt`, `k830_out_lauf2_fehlerhaft.txt`; Wurzelsuche ohne Gebietsgrenzen bzw. gerundete Wurzel), Kriterien unverändert.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP5 und H543 offen. Offene Kandidaten außerhalb von D_θ: Grund für ε (H559, H560), Messvorschriften V8 und V10 (Experiment). H561 noch in keiner Runde (H558 bis H561 noch nicht eingebaut; nächste Runde v5-r82). Nächste freie Nummern: H562, k831, Punkt 132. Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/wandprofil_feldgleichung_h561/Ergebnis_H561_Wandprofil_in_der_Feldgleichung.md`. PR #921.

## 11.12.2026 · Runde v5-r81 (H558–H560): Wandkette und Stelle · Claude-Thread

- **Modell:** Vorwissen, Hypothesen, Kriterien, Wolfram-Gegenproben und Urteile (H558–H560): Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnungen k827–k829: Claude Sonnet (Subagenten); Rundentext und Einbau v5-r81: Claude Sonnet (Subagent), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeile für v5-r81 ergänzt).
- **Runde v5-r81 (Quellstand, nicht veröffentlicht):** H558, H559 und H560 als eine Companion-Runde eingebaut, ohne eigene Rechnung und ohne neue Befunde: Label `sec:v5-r81-wall-chain-site`, Teile v5-r81.1 bis v5-r81.3 am Ende von `sources/research/parts/v5-research-layers.tex`; Ordner `notes/research/v5_r81_wandkette_stelle/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r82“, die Einschübe „danach H558/H559/H560“ in den r81-Eintrag überführt); Wiki (Forschungsstand mit Artikelstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege); die Absätze zu H558–H560 in Offene-Probleme waren schon vorhanden und blieben unverändert.
- **Urteile:** H558 nur umbenannt (drei Querrichtungen, ω frei: nur die Dispersionsbeziehung ω = κ₃/2, keine Auswahl von Meridianrate oder k), H559 trägt teilweise (der H74-Deckel der Stelle ist exakt die Wand u² = 0, η bleibt offen: eine Gleichung für η und ε), H560 nur umbenannt (Wörterbuch Kette ↔ Stelle: ε = „Wandeinheit in Einheiten von ω_T“, (T_U) in keiner von 20 Gleichungen im Fenster, keine zweite Gleichung für η). Restannahmen der Wandkette unverändert: Verzweigungs-Lesart, „eine Rate“ bzw. Ringrate 2 und Meridianrate, Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4 (Fenster), Drehsinn H540 (Fenster), η nicht gebaut (H543).
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert (eingefroren), OP1 bis OP5 und H543 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP1) nach der Runde nachzuziehen, soweit noch nicht geschehen. Vorab-Commit von H558 ist nach dem Squash-Merge a382e0ef nicht mehr im Verlauf von `main` (im Rundentext so vermerkt).
- **Prüfung:** Der Rundentext wurde im Cloud-Container **nicht mit LaTeX gebaut** (kein pdflatex); geprüft wurden Klammer- und Umgebungs-Balance und die Eindeutigkeit des Labels, dazu `tools/release_check.py` und `tools/qs.py` (Ergebnisse im Commit-Bericht).
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78; v5-r79, v5-r80 und v5-r81 ändern keine Aussage der Artikel (kein Seed-Eintrag, keine Vorhersage) und sind in ihnen nicht nachgezogen; Nachzug mit der nächsten Fassung nur auf Entscheidung des Autors.
- **Stand:** PR #920. Nächste Runde v5-r82; nächste freie Nummern H561, k830, Punkt 132. Mögliche Folgefragen (nur Kandidaten, keine Entscheidung): ein Bestandsgrund für ε (= Verhältnis von Wandeinheit und ω_T), ein Wandprofil in der Feldgleichung (Winkel nicht linear), Vermittler am Deckel.

## 11.12.2026 · H560 (k829): Wörterbuch Wandkette ↔ Stelle, keine zweite Gleichung für η · Claude-Thread

- **Modell:** Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k829: Claude Sonnet (Subagent); Buchführung: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`. Berichtigung: PR #918 (H559) ist gemergt (7b5da353).
- **H560 (Vorab Commit 3e5fdbee vor der Rechnung, Teil a nicht blind, Teile b und c blind; nur umbenannt):** In der allgemeinen Zwei-Moden-Stelle ist die Verstimmung j, die symmetrische Kopplung k (k771) und die antisymmetrische Kopplung i (H74, T-Mode negativ) der Wandalgebra, u² = Δ²/4 + ε_s² − ε_a²; der Blattwechsel Ad_d(π) entspricht dem Tausch von M- und T-Mode. Die Gleichsetzung der Spiegelstärken nennt ε nur um in „Wandeinheit in Einheiten von ω_T“. Mit den umgerechneten Längen der Kette (fünf Längen, zwei Umrechnungen, zwei Frequenzen) hat (T_U) aus H543 in keiner von 20 vorab festgelegten Gleichungen eine Lösung im m_W-Fenster (Zufallserwartung 0,21), und kein Gitterpunkt der Kette (k = 3, 4, 5, beide Drehsinne) wird ausgezeichnet. Es gibt keine zweite Gleichung für η; es fehlt weiter genau eine Zahl ε. Gesetzt bleiben die Gleichsetzung der Spiegelstärken, das negative Energie-Vorzeichen der T-Mode, ε und die Restannahmen der Wandkette. 7 von 8 Prüfungen bestanden (die achte ist das nicht erfüllte Kriterium H560b), Wolfram stimmt in den Teilen a und b überein.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 offen, H543 offen. H558, H559 und H560 noch in keiner Runde. Nächste freie Nummern: H561, k830, Runde v5-r81, Punkt 132. Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/kette_stelle_woerterbuch_h560/Ergebnis_H560_Woerterbuch_Kette_Stelle.md`. PR #919.

## 11.12.2026 · H559 (k828): Die Stelle am H74-Deckel ist die Wand u² = 0 · Claude-Thread

- **Modell:** Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k828: Claude Sonnet (Subagent); Buchführung: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`. Berichtigung: PR #917 (H558) ist gemergt (a382e0ef).
- **H559 (Vorab Commit 9f5fb9e0 vor der Rechnung, überwiegend nicht blind; trägt teilweise):** Die Bewegungsmatrix des M–T-Paars der Stelle (T-Mode negativer Energie, Lage H74) ist ein Element der Wandalgebra, D = (S/2)·1 + u mit u = (Δ/2)·j + ε·i und u² = Δ²/4 − ε². Der H74-Deckel ε = ½ sinh² 2η ist exakt u² = 0 (Rang 1, Jordan-Block, lineares Wachstum); dort heben sich die Nullpunktsenergien der zwei gekoppelten Moden auf, und der Druck der Stelle zeigt zum Deckel (auch mit Vermittler ist der Rand ein Jordan-Punkt, seine Lage hängt am Vorzeichen von V). η bleibt offen: Der Deckel gibt eine Gleichung für η und ε, die zweite Beziehung fehlt (c1 β = 0,5176 und c2 β = 0,7287 außerhalb des Fensters, die Raste wählt k = 4 nur für ε ∈ (0,5604; 1,2387], 0 Treffer bei 1755 Vergleichen). Gesetzt bleiben das negative Energie-Vorzeichen der T-Mode, eine Dämpfung (nicht im Bestand) und ε (frei). 14 von 15 Prüfungen bestanden (die fünfzehnte ist das nicht erfüllte Kriterium H559c), Wolfram stimmt in den exakten Teilen überein.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 offen, H543 offen. H558 und H559 noch in keiner Runde. Nächste freie Nummern: H560, k829, Runde v5-r81, Punkt 132. Artikel unverändert (Stand v5.13.0). Ergebnis: `notes/research/stelle_am_deckel_wand_h559/Ergebnis_H559_Stelle_am_Deckel_als_Wand.md`. PR #918.

## 11.12.2026 · H558 (k827): Tiefe der Wandkette als dritte Querrichtung, ω frei · Claude-Thread

- **Modell:** Vorwissen, Hypothese, Kriterien, Wolfram-Gegenprobe und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k827: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **H558 (Vorab vor der Rechnung committet, überwiegend nicht blind; nur umbenannt, zählt als widerlegt):** Mit drei Querrichtungen (Tiefe ρ, Ring, Meridian) gilt in D_θ exakt M² = ω² − κ₃²/4 (zwölffach) und ω² + 3κ₃²/4 (vierfach), κ₃² = K_ρ² + K² + K_perp², auch für nicht assoziative Tripel; Wandalgebra auf U wie in H556. Null-Bedingung κ₃ = 2ω: (2, 2, 1) bei ω = 3/2, (2, 2, 2) bei ω = √3. Der Aufbau legt ω nicht fest (Rest ohne Nullmode, P_U unabhängig von ω, M exakt homogen), also nur die Dispersionsbeziehung (Lichtkegel H318). ω = 3/2 = |G| auf dem Kern zählt nicht (vorab ausgeschlossen). 64 von 64 Prüfungen, Wolfram stimmt überein.
- **Bilanz H545–H558** steht in `notes/research/wandkette_tiefe_als_querrichtung_h558/Ergebnis_H558_Tiefe_der_Kette_als_Querrichtung.md`: kein „trägt“, keine Restannahme gefallen; mit linearem Winkel ist die Wandkette kein Lösungstyp von D_θ. Offen im Rahmen der Feldgleichung nur noch ein Wandprofil (Winkel nicht linear); außerhalb η (H543) und V8/V10.
- **Stand:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 offen. H558 noch in keiner Runde. Nächste freie Nummern: H559, k828, Runde v5-r81, Punkt 132. Artikel unverändert (Stand v5.13.0; r79/r80 ändern dort keine Aussage).

## 11.12.2026 · H556, H557 (k825, k826) und Runde v5-r80 (H553–H557): Wandkette und Feldgleichung · Claude-Thread

- **Modell:** Vorwissen, Hypothesen, Kriterien, Wolfram-Gegenprobe und Urteile (H556, H557): Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnungen k825, k826: Claude Sonnet (Subagenten, Wolfram-Gegenprobe k825b/k826b); Rundentext und Einbau v5-r80: Claude Sonnet (Subagent), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md` (Zeilen vorhanden, geprüft).
- **H556 (Vorab ccb576a9, Teil d nicht blind; trägt teilweise):** Bei K_ρ = 0 zerfällt der Tiefen-Erzeuger von D_θ exakt; auf einem zwölfdimensionalen Unterraum U (ganz in den Richtungen) ist M|_U = ω·J_m + (κ/2)·I_w, also die Wandalgebra der Kette, sechsfach. Beide „2“ (Rang 1 bei Rate 2; lichtartig bei κ = 2ω) sind der Kehrwert desselben Gewichts ½ (G auf den Richtungen bzw. Spin-Lift); Kriterien a und b erfüllt, c nicht: die Rate liegt in der Kette längs, in der Feldgleichung quer zur Tiefe, die Punkte der Kette haben κ² = 5 oder 8. Nachträglich: der Kern nimmt an der Wandalgebra in D_θ nicht teil.
- **H557 (Vorab ccb576a9, überwiegend nicht blind; widerlegt):** Ad(j) (Automorphismus) und Transposition (Umkehr der Reihenfolge) kehren den Drehsinn auf den reellen Objekten gleich gut um; nach Wortlaut (alle Objekte) ist Σ leer. Im Pfadmodell k788 nur komplexe Konjugation und Inverse. Die Kette entscheidet die in H546 offene Lesart nicht, H540 bleibt Bit.
- **Runde v5-r80 (Quellstand, nicht veröffentlicht):** H553 bis H557 als eine Companion-Runde eingebaut: Label `sec:v5-r80-wall-chain-field-equation`, Teile v5-r80.1 bis v5-r80.5 am Ende von `sources/research/parts/v5-research-layers.tex`; Ordner `notes/research/v5_r80_wandkette_feldgleichung/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r81“); Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege). Urteile: H553 nur umbenannt, H554 widerlegt, H555 widerlegt, H556 trägt teilweise, H557 widerlegt. Kein Test hat die Zahl der Setzungen gesenkt. Restannahmen der Wandkette unverändert: Verzweigungs-Lesart, „eine Rate“ bzw. Ringrate 2 und Meridianrate, Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4 (Fenster), Drehsinn H540 (Fenster), η nicht gebaut (H543). Neu benannt: Widerspruch der Lage der Rate 2 (Kette längs, Feldgleichung quer). Ordner der Tests: `notes/research/wandkette_zwei_und_reihenfolge_h556_h557/`.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert (eingefroren), OP1 bis OP5 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP1, OP2, OP4) nach der Runde nachzuziehen, soweit noch nicht geschehen.
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78; v5-r79 und v5-r80 ändern keine Aussage der Artikel (kein Seed-Eintrag, keine Vorhersage) und sind in ihnen nicht nachgezogen; Nachzug mit der nächsten Fassung nur auf Entscheidung des Autors.
- **Nächster Schritt:** Entscheidung des Autors; mögliche Folgetests: die zwei Lesarten der Zahl 2 zusammenführen (Wand nach H318 mit Drehung nur quer gegen k790, H554/H556), Wörterbuch Ring-Geometrie ↔ Algebra (H550), Pfadmodell k788 mit Partner B′ (H557). Zuletzt vergeben H557, k826; freie Nummern: v5-r81, H558, k827, Punkt 132.

## 11.12.2026 · H554, H555 (k823, k824): „eine Rate“ aus der Feldgleichung, lichtartige Richtung und Lichtlinie · Claude-Thread

- **Modell:** Vorwissen, Hypothesen, Kriterien, Wolfram-Gegenprobe und Urteile: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnungen k823, k824: Claude Sonnet (Subagenten). Tabelle: `llm/Modell-Einsatz.md`.
- **H554 (Vorab 7a02b22b; widerlegt):** D_θ mit θ(x) linear in Tiefe, Ring und Meridian: det M exakt; lichtartiger Tiefenfluss (Jordan-Block) nur in Variante V1 bei K_ρ = 0 und K² + K_perp² = 4ω², in V2 nie. Die Wandbedingung K_ρ = ±2ω wird nicht reproduziert, (2, 2, 2) und (2, 2, 1) liegen nicht auf dem Ort. Die Feldgleichung kennt nur die Quadratsumme der Querraten; „eine Rate“ bleibt gesetzt. Nachträglich: Die Zahl 2 steht in H280/H552 längs der Tiefe, in H318/H554 quer dazu; beide Lesarten sind nicht zusammengeführt.
- **H555 (Vorab 7a02b22b, überwiegend nicht blind; widerlegt):** Lichtartig auf der Schlauchfläche sind die Niveaulinien von θ; wegen c irrational schließt sich keine, die Lichtlinie (1, ±1) hat Δθ/2π = 4,64/2,64 (z = 1) bzw. 5,64/1,64 (z = 2); kein Längentreffer in 450 Vergleichen. Nachtrag aus H552 erledigt.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 offen. H553 bis H555 noch in keiner Companion-Runde (v5-r80). Artikel unverändert auf Stand v5.13.0/v5-r78. Ordner `notes/research/wandkette_eine_rate_lichtrichtung_h554_h555/`.
- **Nächster Schritt:** Entscheidung des Autors; offener Kandidat: Reihenfolge-Umkehr in k787/k788 (H546), dazu die zwei Lesarten der Zahl 2 (Tiefe gegen quer). Zuletzt vergeben H555, k824; frei: H556, k825, v5-r80, Punkt 132.

## 11.12.2026 · H553 (k822): Kern-Kanal des Ring-Operators (Folgetest zu H545) · Claude-Thread

- **Modell:** Hypothese, Kriterium, Wolfram-Gegenprobe und Urteil: Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnung k822: Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **H553 (Vorab cd678643, überwiegend nicht blind; nur umbenannt, zählt als widerlegt):** Der volle Ring-Operator hat die Zweige ±|p| (je sechsfach), ±(p + 2), ±(p − 2) mit derselben Impulsmenge p = (m + d/2)·β für Kern und Richtungen. Die Kern-Lücke ist exakt |τ₀|/L (σ = +1) bzw. (π − |τ₀|)/L (σ = −1), also g/β = |c| = 0,3598 bzw. ½ − |c| = 0,1402 für jedes k; keine Nullmode, kein Formentreffer (44 Vergleiche), Schur-Komplement ohne Neues. Kriterium b war nach Wortlaut über die bekannte Parität σ = ε(−1)^k erfüllt (Mangel der Vorab-Formulierung, in der Ergebnis-Notiz offen gesagt), in der Sache keine Auswahl von k. Ordner `notes/research/kern_kanal_wand_h553/`.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 und OP2 offen. H553 noch in keiner Companion-Runde (v5-r80). Artikel unverändert auf Stand v5.13.0/v5-r78 (v5-r79 und H553 ändern keine Aussage; Autor 11.12.: kein Nachzug nötig).
- **Nächster Schritt:** Entscheidung des Autors; offen gebliebene Kandidaten: „eine Rate“ aus der Feldgleichung, lichtartige Richtung der Wand gegen die Lichtlinie (H552 nachträglich), Reihenfolge-Umkehr in k787/k788 (H546). Zuletzt vergeben H553, k822; frei: H554, k823, v5-r80, Punkt 132.

## 11.12.2026 · H551, H552 (k820, k821) und Runde v5-r79 (H545–H552): Wandkette hinter β, Anschlüsse an OP2–OP4, Restannahmen · Claude-Thread

- **Modell:** Hypothese, Kriterium und Urteil (H551, H552): Claude Fable 5.2 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Rechnungen k820, k821 und Wolfram-Gegenprobe k820b/k821b: Claude Sonnet (Subagenten); Rundentext und Einbau v5-r79: Claude Sonnet (Subagent), Denktiefe nicht dokumentiert. Tabelle: `llm/Modell-Einsatz.md`.
- **H551 (Vorab d99c1aad, überwiegend nicht blind; trägt teilweise):** Die Zustandswirkung der Monodromie ist unter den Kandidaten eindeutig d(±π) (σ_x auf dem Paarraum, Lift von Ad_d(θ), Drehsinn fest); die Blattvertauschung k hat det −1 und wirkt dort als Einheit. Keine Auswahl von k. **Präzisierung zu H549** (Befund „k ungerade“ benutzte die falsche Zustandswirkung; Urteil widerlegt bleibt) und **zu H547** (für Zustände gilt k787 P1).
- **H552 (Vorab d99c1aad, überwiegend nicht blind; widerlegt):** Rang 1 legt nur die Tiefenrate K_ρ = ±2 fest; keine Integrabilitätsbedingung bindet Ring- und Meridianrate; im Bestand nur die Tiefenrate hergeleitet. **Präzisierung zu H548:** „K ∈ ℤ keine eigene Annahme“ gilt für die Ringrate nur unter der gesetzten Lesart „eine Rate in allen Richtungen“. Restannahmen der Wandkette nach H552: Verzweigungs-Lesart, „eine Rate“ bzw. Ringrate 2 und Meridianrate, Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4 (Fenster), Drehsinn H540 (Fenster), η nicht gebaut (H543). Ordner `notes/research/wandkette_monodromie_meridian_h551_h552/`.
- **Runde v5-r79 (Quellstand, nicht veröffentlicht):** H545 bis H552 als eine Companion-Runde eingebaut: Label `sec:v5-r79-wall-chain-residual-assumptions`, Teile v5-r79.1 bis v5-r79.8 am Ende von `sources/research/parts/v5-research-layers.tex`; Ordner `notes/research/v5_r79_wandkette_restannahmen/` (README); JSON-Eintrag in `qam/editions/v5_research_notes.json`; AGENTS.md (Stand-Zeile „Nächste Runde: v5-r80“); Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege). Urteile: H545 widerlegt, H546 trägt teilweise, H547 nur umbenannt, H548 trägt teilweise (Berichtigung zu k795), H549 widerlegt, H550 widerlegt, H551 trägt teilweise, H552 widerlegt. Kein Test hat die Zahl der Setzungen gesenkt.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert (eingefroren), OP1 bis OP5 offen, keine Veröffentlichung, kein Zenodo-Schritt. Issues (OP-Register #17, OP1–OP4) nach der Runde nachzuziehen, soweit noch nicht geschehen.
- **Artikelstand:** Preprint 0.12.0, „One Object, Three Frames“ 1.9.0 und QAM-Paper 1.6.0 auf Stand v5.13.0/v5-r78; v5-r79 ändert keine Aussage der Artikel (kein Seed-Eintrag, keine Vorhersage) und ist in ihnen nicht nachgezogen; Nachzug mit der nächsten Fassung nur auf Entscheidung des Autors.
- **Nächster Schritt:** Entscheidung des Autors; mögliche Folgetests: Rang 1 am Meridian bzw. „eine Rate“ aus einem Bestandsgrund (H552), Wörterbuch Ring-Geometrie ↔ Algebra (H550), Reihenfolge-Umkehr in k787/k788 (H546), Kern-Kanal ±|p ± 2| der vollen D₋-Matrix (H545). Zuletzt vergebene Hypothese H552, k821; freie Nummern: v5-r80, H553, k822, Punkt 132.

## 11.12.2026 · H548–H550 (k817–k819): Restannahmen der Wandkette (Ganzzahligkeit, k = 4, Drehsinn) · Claude-Thread

- **Modell:** Claude Fable 5.2 (claude.ai Projekt-Thread „Restannahmen der Wandkette für OP1 begründen“, Cloud-Container), Denktiefe nicht dokumentiert, für Vorwissen, Hypothesen, Kriterien, Wolfram-Gegenprobe und Urteile; Rechnungen k817, k818, k819 von Claude Sonnet (drei Subagenten parallel). Tabelle: `llm/Modell-Einsatz.md`.
- **H548 (Vorab 5bdf069f, teilweise nicht blind; trägt teilweise):** u_eff² = 1 − K²/4, Rang 1 genau bei K = ±2 (reell, keine Ganzzahligkeit); „K ∈ ℤ“ steckt in „Wand = Verzweigung“. Der K-Scan k793 verlässt für K ≠ 2 die eigene Voraussetzung. **Berichtigung zu k795:** w = K·r/2 ist zirkulär (Blattformel enthält K = 2 fest). Meridianrate K_perp ∈ {1, 2} bleibt gesetzt (k790).
- **H549 (Vorab 5bdf069f, teilweise nicht blind; widerlegt):** Tausch z₁ ↔ z₂ lässt die Verzweigungsdaten nicht fest, Grundbereich χ ≤ 45° ist Wahl. Schließung des ruhenden Vektors: ohne Monodromie k gerade, mit Blattvertauschung k und s = +1 **k ungerade**, mit d(π) nie; auf dem Blatt trennt nichts. k = 4 bleibt vom m_W-Fenster gewählt. Hinweis aus H547 bestätigt: Zustandswirkung der Monodromie (k gegen d(π)) ist ungeklärt.
- **H550 (Vorab 5bdf069f, teilweise nicht blind; widerlegt):** s = σ_K·σ_τ ist relational (ℓ ↦ −ℓ erhält β). σ_K kehrt unter (c, δ) ↦ (−c, −δ) um (exakte Symmetrie, S6 fest), σ_τ unter Spiegelung der Ring-Konstruktion; kein Wörterbuch Ring-Geometrie ↔ Algebra im Bestand. H540 bleibt Bit.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, OP1 bis OP5 offen. H545 bis H550 noch nicht in einer Companion-Runde → Runde v5-r79. Wiki (Offene-Probleme, OP1) nachgezogen. Artikel nicht geändert. Ordner `notes/research/wandkette_restannahmen_h548_h550/`.
- **Nächster Schritt:** Entscheidung des Autors: Runde v5-r79 aus H545 bis H550; mögliche Folgetests: Zustandswirkung der Monodromie klären (H549), Wörterbuch Ring-Geometrie ↔ Algebra (H550), Rang 1 am Meridian (H548). Zuletzt vergebene Hypothese H550; freie Nummern: v5-r79, H551, k820, Punkt 132.

## 11.12.2026 · H547 (k816): Blattvertauschung der Wand und Kern bei 45° (Z2), nur umbenannt · Claude-Thread

- **Modell:** Claude Fable 5.2 (claude.ai Projekt-Thread „OP2 bis OP4 mit neuen Ergebnissen prüfen“, Cloud-Container), Denktiefe nicht dokumentiert, für Hypothese, Kriterium und Urteil; Rechnung k816, Auszählung und Wolfram-Gegenprobe k816b von Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **H547 (Vorab f375627, überwiegend nicht blind; nur umbenannt, nach Wortlaut widerlegt):** Test des Kandidaten aus `op1_topologie_pruefung_2026_12_09/README.md` („Z2 der Kern-Spiegelung als Monodromie hergeleitet statt gesetzt“). (L8, C, J_B) und (R8, C, X) tragen auf 𝕊 die Wandalgebra; invariante Kernstrahlen von J_B sind ±45° (K = ⅔), unter der Lesart e₀ ≙ CC, e₈ ≙ AA die Zustände B±. Gleichwertig mit T1, kein Grund: Zustandswirkung nicht eindeutig (J_B gegen d(π) = −L8, die B± tauscht), Forderung „Kernstrahl eindeutig“ steht nirgends, Kopien-Tripel nicht J_B-invariant. Kompensator-Weggabel und Vorzeichen β > 0 nicht entschieden. Ordner `notes/research/deck_kern_z2_h547/`.
- **Hinweis für die Wandkette (nicht begonnen):** „Blattvertauschung = Konjugation mit k“ (k776 P2) und „Monodromie = Ad_d(π)“ (k787 P1) unterscheiden sich auf k und, als Zustandswirkung gelesen, auf B±. Ein Abgleich wäre eine Präzisierung in einer künftigen Runde.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert, Register v5.13.0 unverändert, OP1 bis OP5 offen; Strang Z2 bleibt angehalten. H545 bis H547 noch nicht in einer Companion-Runde → Runde v5-r79. Wiki (Offene-Probleme, OP3) und Issue #131 nachgezogen. Artikel nicht geändert.
- **Nächster Schritt:** Entscheidung des Autors: Runde v5-r79 aus H545 bis H547, oder Folgetest zu H546 (Reihenfolge-Umkehr in k787/k788). Zuletzt vergebene Hypothese H547; freie Nummern: v5-r79, H548, k817, Punkt 132.

## 11.12.2026 · H546 (k815): Wand-Bit H540 gegen relative Orientierung (B4), trägt teilweise · Claude-Thread

- **Modell:** Claude Fable 5.2 (claude.ai Projekt-Thread „OP2 bis OP4 mit neuen Ergebnissen prüfen“, Cloud-Container), Denktiefe nicht dokumentiert, für Hypothese, Kriterium und Urteil; Rechnung k815 und Wolfram-Gegenprobe k815b von Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **Anlass:** Auftrag des Autors, die zwei übrigen Kandidaten aus dem Abgleich OP2 bis OP4 zu testen (OP4 hier, OP3 als H547 im nächsten PR; Vorab-Notizen beider in f375627).
- **H546 (Vorab f375627, überwiegend nicht blind; trägt teilweise):** In der Einbettung E2 aus H281 kehren die Umkehrungen der Faktor-Reihenfolge (Transposition, Konjugation) genau einen Sektor um, σ_rel wechselt; als Automorphismus (Ad(j), Ad(k)) und auf den Sedenionen (C, J_B; d(θ) = S(θ/3) auf dem Kern) wirkt die Umkehr des Wand-Drehsinns gemeinsam. Erwartung „nie einseitig“ der Vorab-Notiz war falsch. Gleichsetzung H540 = „ein g“ hängt an E2, an der Lesart „Umkehr der Reihenfolge“ und an der Paarung der Werte (alle gesetzt). Ordner `notes/research/wandbit_sigma_rel_h546/`.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), `Seed_Liste.md` nicht geändert (Vermerk-Vorschlag zu B4 in der Ergebnis-Notiz), Register v5.13.0 unverändert, OP1 bis OP5 offen. Noch nicht in einer Companion-Runde → Runde v5-r79. Wiki (Offene-Probleme, OP4) und Issue #11 nachgezogen. Artikel nicht geändert.
- **Nächster Schritt:** H547 (k816, OP3) abschließen. Möglicher Folgetest zu H546: legt k787/k788 fest, ob die konjugierte Familie die Reihenfolge umkehrt? Zuletzt vergebene Hypothese H547; freie Nummern: v5-r79, H548, k817, Punkt 132.

## 11.12.2026 · H545 (k814): Dirac-Operator D₋ auf der geschlossenen Wand, widerlegt · Claude-Thread

- **Modell:** Claude Fable 5.2 (claude.ai Projekt-Thread „OP2 bis OP4 mit neuen Ergebnissen prüfen“, Cloud-Container), Denktiefe nicht dokumentiert, für Abgleich, Hypothese, Kriterium und Urteil; Rechnung k814 und Wolfram-Gegenprobe k814b von Claude Sonnet (Subagent). Tabelle: `llm/Modell-Einsatz.md`.
- **Anlass:** Frage des Autors, ob die Runden v5-r44 bis v5-r78 OP2 bis OP4 lösen. Abgleich ohne Rechnung: kein OP gelöst; die Runden nennen OP2 bis OP4 nicht. Drei Testkandidaten, der Autor wählte den zu OP2.
- **H545 (Vorab baaeec9, teilweise nicht blind; widerlegt nach der Vorab-Regel):** D₋ aus H270 auf dem Ring der Wandkette. Teil a erfüllt (Koeffizienten eindeutig ⇔ K·L ≡ τ₀ mod 2π, kein additives π; nur umbenannt). Teil b: Spin-Lift ε bleibt gesetzt. Teil c nicht erfüllt: A{Γ, G}A = 0, Spektrum ±|p|, β nur über die Ringlänge; kein 2β − 1. D3 bleibt beim Rest von OP1. Ordner `notes/research/dirac_wand_h545/`.
- **Nicht geprüft (Kandidaten aus dem Abgleich):** OP4: Bit H540 = relative Orientierung Re gegen Im aus B4 (H461)? OP3: Blattvertauschung der Wand als zweite 45°-Spiegelung aus H380 (Z2)? Nachträglich aus k814: Kern-Kanal ±|p ± 2| der vollen Matrix.
- **Buchführung:** Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 bis OP5 offen. Noch nicht in einer Companion-Runde → Runde v5-r79. Wiki (Offene-Probleme, OP2) und Issue #189 nachgezogen. Artikel nicht geändert (negativer Befund, kein neuer Stand für den Haupttext).
- **Nächster Schritt:** Entscheidung des Autors, ob einer der zwei übrigen Kandidaten getestet wird. Zuletzt vergebene Hypothese H545; freie Nummern: v5-r79, H546, k815, Punkt 132.

## 11.12.2026 · v5.13.0 veröffentlicht (alle vier Werke) · Claude-Thread

- **Modell:** Claude Opus 5.5 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert; Vermerke von Claude Sonnet (Subagent). Die Prüfung und Berichtigung (PR #905) lief in einem anderen Thread mit Claude Fable (Denktiefe nicht dokumentiert).
- **Ergebnis:** Am 11.12.2026 (Nacht 10./11.12., ca. 23:43 UTC) mit Freigabe des Autors veröffentlicht, gemeinsam und gegenseitig verlinkt: Companion v5.13.0 10.5281/zenodo.25072237 (Concept 10.5281/zenodo.19210728; Runden v5-r44 bis v5-r78; Paketquellstand 4bfe72db7eb1813dbd4e644328e7332bda044675, Merge von PR #905; paired-Bau Run 48673146752, Publish-Run 48675008740), deutscher Preprint 0.12.0 10.5281/zenodo.25072236 (172 Seiten, Run 48675012579, PDF `release/preprint-de-v0.12.0/`, PR #906), „One Object, Three Frames“ 1.9.0 10.5281/zenodo.25072238 (116 Seiten, Run 48675015728, Vorschau geprüft), QAM-Paper 1.6.0 10.5281/zenodo.25072241 (63 Seiten, Run 48675019075, Vorschau geprüft). Register v5.13.0 unverändert gegenüber v5.12.0 (27 Zeilen), Seed-Liste 6 Zahlen, 1 Bit, 8 Setzungen.
- **Nachgezogen (dieser Stand):** AGENTS.md (Baseline v5.13.0), `release/v5.13.0/README.md`, `release/preprint-de-v0.12.0/README.md`, `paper/preprint-de/README.md`, `paper/qam-standalone/README.md`, Wiki (Forschungsstand, Versionen-und-Quellen, Pruefbare-Vorhersagen, Hinweise-fuer-LLMs, Home, Wiki-Pflege), `llm/Modell-Einsatz.md`.
- **Offen:** nichts mehr zur Veröffentlichung. Tags v5.13.0, preprint-de-v0.12.0, physics-paper-v1.9.0, qam-paper-v1.6.0 samt GitHub-Releases am 11.12. auf 4bfe72d gesetzt (Remote Control auf dem Rechner des Autors); Vorschau aller vier veröffentlichten Records geprüft (zenodo-fix-preview Runs 48675538096/48675541671, Papers im Publish-Lauf); OP-Register #17 mit Release-Kommentar nachgezogen, alle OP bleiben offen.
- **Nächster Schritt:** nächste Runde v5-r79 bzw. Forschung (OP1 offen). Freie Nummern: v5-r79, H545, k814, Punkt 132.

## 11.12.2026 · v5.13.0: Neubau nach den Berichtigungen (PR #905), Uploads warten auf Freigabe · Claude-Thread

- **Modell:** Claude Opus 5.5 (claude.ai Projekt-Thread, Cloud-Container), Denktiefe nicht dokumentiert.
- **Anlass:** Fable-Prüfung fand Fehler (Prüfzahlen, γ_L-Werte, Datum); Marc wählte „Vor dem Upload korrigieren“ und das Veröffentlichungsdatum **11.12.2026**. PR #905 (Prüf-Thread) gemergt, main 4bfe72d. Der alte Companion-Bau auf 8ed66fb9 wird NICHT hochgeladen.
- **Neu gebaut auf 4bfe72d:** Companion paired-Bau Run 48673146752 (success), Candidate-Trockenlauf 48673782673 PASS (Deposition 25072237, expected_commit 4bfe72db7eb1813dbd4e644328e7332bda044675). OOTF 1.9.0 (Run 48673356281/48673352897, 116 S., 0 Overfull) und QAM 1.6.0 (63 S., 0 Overfull) per paper-release stage=build. Preprint 0.12.0 lokal mit pdfLaTeX: 172 S. (vorher 171), Datum 11. Dezember 2026, neues PDF + SHA256SUMS in `release/preprint-de-v0.12.0/` (PR #906, Squash 1fe1ce46; dort auch AGENTS-Zeile „Veröffentlichungsdatum 11.12.2026“).
- **Offen (Reihenfolge, jeder Schritt nur mit Freigabe des Autors):** (1) Zenodo-Entwürfe ersetzen: Companion Candidate-Workflow dry_run=false (source_run_id 48673146752); Preprint „Zenodo Release“ production, deposition 25072236, metadata `release/zenodo/metadata_preprint_de_0_12_0.json`, files `release/preprint-de-v0.12.0/*`, replace_files=true, default_preview `Quantum_Sphaera_Preprint_0.12.0.pdf`, dry_run=false; OOTF/QAM „Paper release“ stage=upload execute=true (production). Danach Vorschau prüfen. (2) Entwurfsprüfung durch Marc. (3) Publish, Tags, Releases, Vermerke-PR wie im Eintrag darunter.
- **Buchführung:** keine neue Nummer; frei bleiben v5-r79, H545, k814, Punkt 132.

## 10.12.2026 · v5.13.0-Veröffentlichung: Stempel und Overfull-Fix gemergt, drei Zenodo-Entwürfe hochgeladen, Companion validiert · Mistral-Vibe-Session

- **Modell:** Mistral Vibe (GLM 5.3 Flash, Mistral Hosted), Denktiefe max.
- **Auftrag:** Veröffentlichung v5.13.0 über die Pipeline (Reservierung →
  Stamping → Uploads → Entwurfsprüfung des Autors → Publish); aktueller
  Zwischenstand auf ausdrücklichen Wunsch in die Übergabe geschrieben.
- **Ergebnis:**
  - **DOI-Stempel gemergt (#902, Squash 49165911):** Vier Version-DOIs als
    unveröffentlichte Produktions-Entwürfe reserviert: Companion v5.13.0 =
    10.5281/zenodo.25072237 (Deposition 25072237), Preprint-de 0.12.0 =
    25072236, OOTF 1.9.0 = 25072238, QAM-Paper 1.6.0 = 25072241. Register
    v5.13.0 neu gefroren: FROZEN 3657a4a07931…a98aad0. Gestempelt: Register
    JSON/.qam, .zenodo.json, CITATION.cff, working-preamble.tex,
    release-info beider Papers, Preprint-Titelseite, AGENTS-„In
    Veröffentlichung“-Zeile.
  - **CI-Zwischenfall paper-Check (behoben):** Die build.sh-Änderung 7f5b0c8a
    setzte TEXINPUTS per `: "${TEXINPUTS:=…}"` — Zuweisung ohne export;
    pdflatex und kpsewhich erbten ein leeres TEXINPUTS und fanden qam.sty
    nicht. Der LaTeX-Fehler erschien nur auf stdout, den build.sh nach
    /dev/null wirft, daher stiller Abbruch in 0,4 s ohne Logzeile.
    Diagnose-Commit 932547b7 (pdflatex-Ausgabe + main.log-Tail bei Fehler),
    Fix da15db50 (`export TEXINPUTS="${TEXINPUTS:-../../qam/tex:}"`); danach
    alle 9 Checks von #902 grün. Lokal war der Fehler unsichtbar, weil
    paper_release.py TEXINPUTS selbst exportiert.
  - **Overfull-Sperre des Verpackers (behoben):** Der erste Companion-
    Candidate (48662759426) brach an `package_v5_documents.py:70` ab
    („Document has unresolved technical findings: full“): der paired-Bau auf
    49165911 meldete genau eine 9,20677 pt zu breite Display-Formel in den
    v5-Layern (r74, X2-Transferformel, Zeile 9588; Overfull-Boxen zählen als
    Findings, jede Zahl > 0 blockiert). Fix #903 (3032eee8): die
    Definitionskette X_{aa}/X_{bb}/κ steht in einer `gathered`-Zweitzeile;
    Formelinhalt, Zahlen und Prosa unverändert. Manifest-Check des
    PR-Baus (48664232966): alle Findings 0, build_complete true.
    Neues main: **8ed66fb9**.
  - **Zenodo-Entwürfe hochgeladen (Produktion, NICHT publiziert):**
    Preprint 0.12.0 → 25072236: PDF 3,76 MB + SHA256SUMS + README, Preview
    gesetzt (Run 48661393429). QAM 1.6.0 → 25072241: PDF, Source-Tarball,
    record.qam, SHA256SUMS (Trockenlauf 48661405872, Upload 48662764389).
    OOTF 1.9.0 → 25072238 (Trockenlauf 48661411367, Upload 48662769519).
  - **Companion v5.13.0 validiert, echter Upload offen:** paired-Bau auf
    8ed66fb9 = Run 48666033025 (success); Candidate-Trockenlauf
    48667767933 PASS (source_run_id 48666033025, expected_commit
    8ed66fb99bb4d77bedc3b76f2eee747644cac431, Deposition 25072237).
- **Offen (Reihenfolge):** (1) Companion-Upload: Candidate-Workflow mit
  dry_run=false (gleiche Parameter, neuer paired-Run nicht nötig). (2)
  **Entwurfsprüfung durch den Autor** über die Vorschau-Links der vier
  Depositionen — Publish erst nach ausdrücklicher Freigabe. (3) Publish je
  Werk: Companion über den Candidate-Workflow (publish=true +
  confirm_publish=true), Preprint über „Zenodo Release“ (publish-Zweig),
  Papers über „Paper release“ stage=publish execute=true confirm_publish=true.
  (4) Tags v5.13.0, preprint-de-v0.12.0, physics-paper-v1.9.0,
  qam-paper-v1.6.0 + GitHub-Releases. (5) Vermerke-PR (Release-Notizen
  „veröffentlicht“, AGENTS-Baseline v5.13.0, Wiki) sowie
  `llm/Modell-Einsatz.md` um die Veröffentlichungsläufe ergänzen.
- **Buchführung:** Keine neue H-, k- oder Runden-Nummer; r79 bleibt frei,
  weitere freie Nummern H545, k814, Punkt 132. Keine Vorhersage berührt; der
  Layout-Fix #903 ändert keine Zahl und keinen Formelinhalt (nur einen
  Zeilenumbruch in einer Display-Formel).

## 10.12.2026 · v5-r77: check5 10/10 PASS + v5.13.0-Veröffentlichungsvorbereitung (Punkt 131) · Mistral-Vibe-Session

- **Modell:** Mistral Vibe (GLM 5.3 Flash, Mistral Hosted), Denktiefe max.
- **Auftrag:** „dann aktualisiere noch wolfram" + „schreibe bitte dazu das du
  seit der letzten version auch aktiv an der sache arbeitest" + Modell-Attribution
  („welches modell in welcher version mit welcher denktiefe benutzt wurde für
  einzelne teile … einmal in eine tabelle schreiben und dann wieder referenzieren").
- **Ergebnis:**
  - **check5 10/10 PASS** (63a6ab84 Vorab-Skript, eafa6d6e Protokoll): Vier Anker
    vorab fixiert (A1 g_119 = 0.988402570270, A2 g_630 = 0.997520970229,
    A3 g_1250 = 0.998724376276, A4 g_5 trunkiert = 0.904131070780); diffs
    7.6e-11 / 6.7e-10 / 1.2e-6 / 9.9e-8; γ_L auf 30 Stellen bestätigt (diff 3e-15);
    V-Block und V5 PASS. NACHHOL_WOLFRAM.md damit vollständig abgeschlossen —
    keine offene Wolfram-Gegenprobe mehr gegen die k80x/k81x-Kette.
  - **Parser-Lehre der fünften Runde:** Query-Gesamtlänge ≈ 200 Zeichen im
    Sum-Kontext ist die eigentliche Grenze (19-Zeichen-Literale und 26+-Zeichen-
    m-Slots waren Schatten dieser Regel). Split-Architektur (S1/S2/AB je eigene
    Query + Combo mit to_wl_number) trägt alle Ziele. Dokumentiert in
    `tools/wolfram-mcp/README.md`, Diagnoseketten diag_check5{,b,c,d,e}.py.
  - **Modell-Attribution:** neue zentrale Tabelle `llm/Modell-Einsatz.md`
    (Modell/Version/Denktiefe je Teil, Zeilen r44–r76; Claude-Thread-Werte als
    „nicht dokumentiert" markiert, nicht geschätzt). Release-Notiz
    `release/v5.13.0/README.md` (DRAFT) mit Aktiv-Vermerk: Mistral Vibe /
    GLM 5.3 Flash arbeitet seit v5.12.0 kontinuierlich an der Sache; Referenz
    auf die Tabelle. AGENTS.md-Regel „Modell-Attribution" neben Vorab-Notizen.
  - **Stand:** 60c9f730 gepusht. Offen für den Autor: DOI-Reservierung,
    DOI-Stamping, Candidate-Build, Publication (Zenodo v5.13.0 als neue Version
    von 10.5281/zenodo.24949080; Concept DOI 10.5281/zenodo.19210728);
    Begleit-Releases: Preprint 0.12.0, OOTF 1.9.0, QAM-Paper 1.6.0.
- **Nächste Runde:** v5-r78; freie Nummern H545, k814, Punkt 132.
  Mögliche Fortsetzung: k814 (α-Drift 1 − g_n = c/n · (1 + d/n^β) präziser
  messen) oder H545/offene Stränge.

## 10.12.2026 · v5-r76: k813 Asymptotik des Ziel-Füllstands — g_n → 1 nur asymptotisch, k812 asymptotisch begründet (Punkt 130) · Mistral-Vibe-Session

- **Auftrag:** „weiter" nach k812 (2cd17e29) — Öffnen der dort notierten
  Grenze n > N_MAX: g_n = B(n, 4γ_L/(n+τ)) für n = 119..1250
  (maschinenintern, keine physikalische Behauptung über Rungs > 120).
  Vorab-Notiz vor dem Lauf committet (38ca7e50). RAM 9,2/31,1 GB.
- **Setup:** an ε_n = 4γ_L/(n+τ) gilt exakt x_n = γ_L (η_e(n) = η_t,
  m_n = γ_L) — die Zielfüllung genau am k812-Zweigrand, kein freier
  Parameter. EXAKT-Methode wie k808–k812, dps 50, keine Imports; Brücke
  n = 119..150 + geometrische Stichprobe {160 … 1250}.
- **Anker 11/11 PASS:** V1a g_119 = 0.988402570270 (k812, ≤ 5e-9), V1b
  g_5 = 0.904131071, V2 B(119, 0.2) (k811-Link), V3 Ab-Identität ≤ 1e-20,
  V4 Eintrittsfähigkeit bis n = 1250.
- **Hauptergebnis:** **1 − g_n ≈ 1.010408 · n^(−0.9332)**, R² = 0.999851
  (42 Punkte); g_n monoton weiter: 0.990549 (n = 150), 0.997521 (n = 630),
  0.998724 (n = 1250, Abstand zu 1 noch 1.28e-3). Lokale Steigungen 0.878
  → 0.975 — effektives α nähert sich 1 von unten, kein reines 1/n.
- **Q3:** c = 1.010408 nächst bei Skala 1 (|diff| 0.0104), aber α-Bias macht
  c ill-defined (n(1 − g_n) wächst 1.38 → 1.59) — **keine Skalen-Identifikation**.
- **Urteil (Alternative (i)):** **g_n → 1** — k812s strukturelle Leere wird
  asymptotisch begründet: für jede ENDLICHE dokumentierte Leiter bleibt
  „Ruhen am Ziel" unerreichbar; die Schranke 0.9885 ist ein
  Endlichkeits-Effekt von N_MAX = 120. OP1 bleibt offen.
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k814, Punkt 131.
  Protokoll: `notes/research/op_stelle_aufbau_2026_12_09/run/k813_zielfuellung_asymptotik_out.txt`.

## 10.12.2026 · v5-r75: k812 Extremalkondition am Ziel — k809s Route strukturell leer, ε*-Klammer kanonisch (Punkt 129) · Mistral-Vibe-Session

- **Auftrag:** „weiter" nach dem k811-Abschluss (ε* dreibeinig, Wolfram-Commit
  c9a42b8b) — vierte, strukturell andere Stufe-3-Route: Supremum statt
  Gleichheit. Vorab-Notiz vor dem Lauf committet (4604273f). RAM 9,1/31,1 GB.
- **Setup:** f(ε) = B(n_z(ε), ε), n_z(ε) = floor(4γ_L/ε + 0.719562)
  (k809-Ziel-Intervall); Zweigzerlegung — k811-Monotonie pro Zweig bestätigt
  (0 Verletzungen über 115 Zweige × 4 Stützpunkte); jeder Zweig enthält
  seinen rechten Rand (η_t exakt am Eintritt, x_n = γ_L) → Zweig-Supremum =
  g_n = B(n, 4γ_L/(n+τ)); Zweig 5 trunkiert bei ε*_b; Einzelpunkt ε_lo.
  EXAKT-Methode wie k808–k811, dps 50, keine Imports.
- **Anker 10/10 PASS:** V1a/V1b/V2 (k808–k810), V3 Ab-Identität, V4
  Zweiggrenzen (n_z(½) = 15, n_z(1) = 8, n_z(ε*_b) = 5), V5 k811-Monotonie.
  Randnotiz: ε_lo liegt exakt auf der Zweiggrenze 119/120 — floor-Float
  liefert 119.999… → 119 (Kantenartefakt dokumentiert; Zuordnung des
  Einzelpunkts über x_120 = γ_L).
- **Hauptergebnis:** g_n streng monoton in n: 0.904131 (n = 5) →
  0.988402570 (n = 119); Supremum inkl. Einzelpunkt: f(ε_lo) =
  B(120, ε_lo) = 0.988487155135. Beide < 1, Abstand ≥ 0.0115.
- **Urteil:** k809s Route „Ruhen am Ziel" ist **strukturell leer** — der
  Füllstand am Ziel erreicht 1 nirgends in der Domain; die Ziel-Routen-Familie
  (k809 Gleichheit + k812 Supremum) ist geschlossen. OP1 bleibt offen.
- **Q4 (Kreuzprobe):** am k811-Kandidaten ε* ist das Ziel-Intervall
  (n_z = 31) zu 96,5 % voll: B(31, ε*) = 0.965125264008 — verträglich, aber
  unabhängig.
- **Q3' (k811-Nachtrag):** Kettenbruch von ε* = [0; 4, 6, 2, 81, …] — 6/25
  und 13/54 sind exakt die benachbarten Konvergenten; die k811/Wolfram-Klammer
  war kanonisch. Nächste Konvergenten 1059/4399 (2,9e-8), 1072/4453 (2,2e-8).
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k813, Punkt 130.
  Protokoll: `notes/research/op_stelle_aufbau_2026_12_09/run/k812_extremum_am_ziel_out.txt`.

## 10.12.2026 · v5-r74: k811 Registerbreiten-Konditionierung — ε* = 0.24073656, keine dokumentierte Skala (Punkt 128) · Mistral-Vibe-Session

- **Auftrag:** „weiter“ nach k810 — dritte, strukturell andere Stufe-3-Route
  (nach k809 „Ruhen am Ziel“ = geleert und Z1/N_gate = offen): Konditionalisierung
  am dokumentierten Leiterende N_MAX = 120 statt am Ziel. Vorab-Notiz vor dem
  Lauf committet (46e45982). RAM 9/31,1 GB.
- **Setup:** g(ε) = B(119, ε) − 1; EXAKT-Methode wie k808/k809/k810 (dps 50,
  keine Imports); Scan 25 lineare ε-Punkte in [4γ_L/(120+τ), ε*_b] + Bisektion
  (tol ε 1e-12).
- **Anker 6/6 PASS:** V1a B(15, ½) = 0.943830104315, V1b B(8, 1) =
  0.926750202388 (≤ 4,3e-9); V2 B(119, 0.2) = 0.999107511088 (k810-Link);
  V3 Ab-Identität ≤ 3,7e-26.
- **Hauptergebnis:** genau EIN Vorzeichenwechsel, g(ε) monoton wachsend:
  ε* = 0.240736559995722 (B(119) = 1.00000000000, g = 1,8e-15);
  η_Ruhe(ε*) ∈ [1.325444403, 1.329695676), Mitte 1.327570040 — am oberen
  Rand des k810-Ruhefensters.
- **Urteil:** Die Route „Leiterende“ ist anders als k809s Ziel-Route NICHT
  leer — wohldefinierter ε-Kandidat, aber ohne strukturelle Identifikation
  (nächste ε-Skala ½, |diff| 0.259; nächste η-Skala π·x_t/2, |diff| 0.485;
  Look-elsewhere 1 × 10 Skalen). OP1 bleibt offen; ε* als Menü-Kandidat
  gebucht. Q3: Schwellenfamilie ε_n = 4γ_L/(n+τ), bester n=16: ε_16 =
  0.4881276 (0.0119 zu ½). Randnotiz: k809 zitiert ε_lo als 0.062538,
  Formelwert 0.0625317 (Rundungsartefakt, kein Anker).
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k812, Punkt 129.
- **Wolfram-Schiene dieser Session (tools/wolfram-mcp, separate Commits
  1262ff23, 3946032a, c0e407a8, 5f0b53f0):** W|A-API-Durchbruch mit
  WOLFRAM_APP_ID (Benutzer-Env), MCP v0.3.0 fertig (5 Werkzeuge), Nachrechnungen
  6/6 (k807-Konstanten) + 2/2 (B-Anker, 12-stellig exakt) + 12/12 (S1-Anker +
  beide Ruhekarte-Kreuzungen) PASS — Merkzettel k808–k810 vollständig
  nachgeholt; CAG (beliebiger WL-Code) weiterhin 401 (Produkt-Freischaltung
  im Developer Portal nötig).

## 10.12.2026 · v5-r73: k810 Ruhekarte — η_Ruhe(ε) ≈ 1.14–1.32, ε-gleitend, keine dokumentierte η-Skala (Punkt 127) · Mistral-Vibe-Session

- **Auftrag:** „weiter“ nach k809 — Abschluss der Hydrostatik-Bilanz: WO
  ruht die Kaskade als Funktion von ε? Descriptive Karte, kein Fit, keine
  Schließungsbehauptung. Vorab-Notiz vor dem Lauf committet (57fba849).
  RAM 9,5/31,1 GB.
- **Setup:** erste Kreuzung B(n, ε) = 1 entlang der Leiter für ε-Gitter
  0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.7, 1, 1.3, 1.6; EXAKT-Methode wie
  k808/k809 (Spaltensummen an den Eintrittspunkten, Ab analytisch, dps 50),
  keine Imports aus k806–k809.
- **Anker 9/9 PASS:** k808-Profilanker (B(48,½) = 0.9988, B(61,½) = 1.001,
  B(19,1) = 0.994, B(33,1) = 1.004, halbe ulp); k809-Referenzen
  0.94383010/0.92675020 (≤ 4,3·10⁻⁹); Ab analytisch ≤ 4,1·10⁻²⁵.
- **Karte:** ε ≤ 0.2: KEIN Ruhen innerhalb der dokumentierten Leiter
  (B(119) = 0.9940/0.9974/0.9991). ε = 0.3 → 1.6: Kreuzung glatt gleitend
  von Intervall 93/94 (η_Ruhe ∈ [1.3112, 1.3167)) zu 13/14 (η_Ruhe ∈
  [1.1372, 1.1771)); Mitte 1.3139 → 1.1571, Streuung 0.157.
- **Urteil:** Ruhefenster der Maschine bei η ≈ 1.14–1.32 — scharf getrennt
  vom Ziel η_t = 0.6175 (Abstand ≥ 0.52) und keine dokumentierte η-Skala
  (nächstliegende π·x_t/2 = 0.8424, k805, noch 0.31 entfernt; Look-elsewhere
  bis zu 10 ε × 5 Skalen). η_Ruhe(ε) gleitet mit ε — glatter Zug, kein
  Pinned-Wert. Die Bombe klassifiziert die Dynamik vollständig (Druckrichtung,
  Kontakt, Füllzustand, Ruhefenster), aber weder η noch ε sind festgelegt —
  OP1 bleibt offen (k809: beide dokumentierten Stufe-3-Routen geleert/offen).
- **Grenzen:** Kreuzung als Intervallpaar (B im Intervall-Index diskret);
  ε-Gitter 10 Werte; N_MAX = 120; ε ≤ ε*_b.
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k811, Punkt 128.
  Wolfram-Merkzettel bleibt stehen.

## 10.12.2026 · v5-r72: k809 Ruhen am Ziel — B = 1 selektiert KEIN ε, die „Ruhen“-Route leert sich (Punkt 126) · Mistral-Vibe-Session

- **Auftrag:** „weiter" nach k808 — Stufe 3 des k806-Urteils, Route „Ruhen“:
  die ε-Bestimmung über die konditionale Schließungsbedingung B(n_z(ε), ε) = 1
  im Ziel-Intervall (KEIN Fit — η_t geht nur als Ort der Bedingung ein).
  Vorab-Notiz vor dem Lauf committet (b9802ec7). RAM 9,4/31,1 GB.
- **Setup:** Zweige n = 5..119, ε ∈ (0.062538, ε*_b], n_z(ε) = floor(4γ_L/ε − τ);
  EXAKT-Methode wie k808 (Spaltensummen an den Eintrittspunkten, Ab
  analytisch, dps 50), SymPy, keine Imports aus k806–k808.
- **Anker 9/9 PASS:** k808-Referenzen B(15,½) = 0.94383010 / B(8,1) =
  0.92675020 (≤ 4,3·10⁻⁹); Zweiggrenzen n_z(½) = 15, n_z(1) = 8,
  n_z(ε*_b) = 5; Ab analytisch = Paar-Termin am Eintritt (≤ 4,1·10⁻²⁵).
- **Hauptergebnis NEGATIV:** kein Vorzeichenwechsel von B − 1 über 115 Zweige
  × 7 Stützstellen (805 Punkte; Bisektionen leer). B(n_z(ε), ε) ∈
  [0.8812, 0.9884] — die Kaskade ruht für KEIN ε im dokumentierten Bereich am
  Ziel; der Füllzustand am Ziel ist ε-unabhängig.
- **Urteil:** die „Ruhen“-Route der Stufe 3 selektiert ε nicht — die Bombe
  ruht erst bei η ≈ 1.2–1.4 (k808), niemals am Ziel. OP1 bleibt über BEIDE
  dokumentierten Stufe-3-Routen offen: N_gate-Zählung gegen die I4-Leiter
  x·u = u_R (Z1 offen, i4_registerbreite.md) und Ruhen (hier geleert). Die
  ε-Bestimmung braucht eine andere Bedingung.
- **Grenzen:** Doppeltreffer unterhalb der Zellauflösung (2·10⁻⁶ bis 3,5·10⁻²
  in ε) nicht ausgeschlossen, aber ohne strukturellen Grund; Zweige n = 3, 4
  (ε > ε*_b) außerhalb des dokumentierten Var-b-Kontexts; N_MAX = 120.
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k810, Punkt 127.
  Wolfram-Merkzettel bleibt stehen.

## 10.12.2026 · v5-r71: k808 SymPy-Gegenprobe der B-Stationarität (k806 L3) — Methode reproduziert, Sampling-Bias quantifiziert, exakte Referenzen korrigiert (Punkt 125) · Mistral-Vibe-Session

- **Auftrag:** „weiter" nach k807 — der ausgeschlossene Umfang von k807
  (B-Stationarität, k806 L3) als SymPy-Gegenprobe. Vorab-Notiz vor dem Lauf
  committet (8876e38b). RAM 10,6/31,1 GB.
- **Methode (zwei Stufen):** EXAKT — Spaltensummen an den Eintrittspunkten
  über die exakt offene Menge, Abwärtsstufe Ab analytisch
  (√(ω²+M²) − (ω+M))/2 mit M = ε/ω, dps 50, kein ±δ-Sampling; SAMPLED —
  Reproduktion des k806-Verfahrens (δ = 1e-9 laut Quelltext).
- **Ergebnis: 49/55 PASS.** SAMPLED-Stufe reproduziert ALLE dokumentierten
  Werte an der Druck-Präzision (B(15,½) 3,9·10⁻⁷; B(8,1) 4,2·10⁻⁷; min/max/
  Mittel beider ε vollständig). Schwellen-Identität symbolisch: λ₋ = 0 exakt
  am Eintritt; Ab analytisch = Paar-Termin am Eintritt (≤ 4,1·10⁻²⁵).
- **Berichtigung (Sampling-Bias):** die 6-stelligen dokumentierten B-Werte
  tragen einen quantifizierten O(√δ)-Bias — k806 bewertete die
  just-eingetretene Mode bei η_e + δ; wegen E_int ~ √(η − η_e) (vertikale
  Tangente) O(√δ) zu hoch → dokumentierte B systematisch minimal unter
  exakt. Gemessen: B(15,½) +6,7·10⁻⁶, B(8,1) +1,1·10⁻⁵, Profil
  3·10⁻⁷…5·10⁻⁶ (fallend mit n).
- **Korrigierte Referenzen (exakt, dps 50):** B(15,½) = 0.94383010
  [Doku 0.943823]; B(8,1) = 0.92675020 [0.926739]; min/Mittel ε=½
  0.86758090/0.99130911; min/Mittel ε=1 0.82029427/0.99693135; max ε=½
  1.00233612; max ε=1 1.00509812.
- **Kalibrierungen (dokumentiert, nicht gefittet):** halber ulp der
  Protokollnotierung (6-stellig 5e-6; 4-stellig 5e-4/5e-5); C0′ 1e-20
  (Singularität verstärkt fp-Pfadunterschied cosh(acosh(x)) vs. ε/ω auf
  ~10⁻²⁵).
- **Urteil:** qualitativ unverändert — B → 1.002–1.005 asymptotisch
  (stationäre Welle), am Ziel B < 1 (Füllzustand); L3 methodenunabhängig
  bestätigt, die 6. Dezimale der B-Werte ist methodenbedingt. B(15,½) = 0.944
  und B(8,1) = 0.927 bleiben weit unter 1 — Füllzustand robust.
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k809, Punkt 126.
  Wolfram-Merkzettel bleibt stehen.

## 10.12.2026 · v5-r70: k807 SymPy-Gegenprobe der k800–k806-Konstanten — 23/23 PASS, zwei Berichtigungen, ein Neuwert (Punkt 124) · Mistral-Vibe-Session

- **Auftrag:** die gemerkten Wolfram-Gegenproben nachholen, nachdem Wolfram
  blockiert bleibt (nur 15.0/1.14.0 überall, Legacy-Auth abgeschaltet);
  Werkzeugwahl per Nutzer-Entscheid: **SymPy** als unabhängige zweite
  Implementierung. Vorab-Notiz vor dem Lauf committet (8568fe3e).
  RAM 11,3/31,1 GB.
- **Unabhängigkeit:** dps 50 statt 30, sympy.diff symbolisch statt rein
  numerisch, 3×3-Eigenwerte über charakteristisches Polynom + nroots statt
  eigsy; keine Imports aus k804/k806-Skripten.
- **Ergebnis: 23/23 PASS** (run/k807_out.txt): P1 Konstanten exakt; P2
  ε*_b = 1.6244387544037189413 symbolisch aus det = 0; P3 η_min; P4
  bare-Slope-Differenz 1.1045058492434585019 symbolisch (2,2·10⁻²⁰); P6
  E_W′ = +2.31302058468/+3.01121679318, η_e(8)/η_e(9) gegen k806 V0-2; P7
  Var-b E_int′/E_tot′ beide Konventionen ≤ 4,7·10⁻⁸; P8 Hierarchie exakt.
- **Berichtigung 1 (Gate-Lektüre):** k806-Kommentar „Gate nie offen“
  irreführt — eta_entry gibt für x < 1 −1 zurück, das Gate ist ab η = 0 offen
  (k800-Gate ω·m > ε dann immer erfüllt). Erste Auswertung ohne diese Gates:
  8 FAILs (E_W′ 2.017/2.820); mit korrekter Arithmetik PASS. Dokumentierte
  Werte k806/k804 unverändert richtig.
- **Berichtigung 2 (P5-Zuordnung):** 0.30311485 ist E_int′ der 3×3 (k771,
  ε=1; P7b PASS 3,9·10⁻⁹), nicht die 2×2-Paar-Ableitung. Paar-Neuwert:
  E_int′(ω=1, ε=1) = 0.1642440641 (symbolisch vs. zentral 1,8·10⁻¹¹;
  Konvergenz d = 1e-3 → 1e-5). Doku-k771-Lücke 0.303185 vs. 0.30311485 =
  7,0·10⁻⁵ (Altnotiz-Präzision).
- **Urteil:** die k800–k806-Konstanten sind implementierungsunabhängig
  bestätigt (SymPy dps 50/charpoly vs. mpmath dps 30/eigsy); kein Befund
  gegen die Maschinen-Definitionen. B-Stationarität (k806 L3) ausgeschlossen
  → k808-Kandidat.
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register
  v5.12.0 unverändert; nächste freie Nummern H545, k808, Punkt 125.
  Wolfram-Merkzettel bleibt stehen (Nachholung, sobald Wolfram einen
  funktionierenden Client liefert).

## 10.12.2026 · v5-r69: k806 Bombe als Waage (Stufe 2) — Balance real, aber sie pinnt nichts; zwei Berichtigungen (Punkt 123) · Mistral-Vibe-Session

- **Auftrag:** „weiter“ nach k805 = Stufe 2 der Bombe: hydrostatische Balance
  („P_Objekt − P_Deckel = W_Halo“) und Stationarität („Zufluss = Abfluss“) auf der
  dokumentierten k771/k804-Maschine — Lagrange am Deckel statt Innen-Extremum.
  Vorab-Protokoll committed VOR dem Lauf (f248f145). RAM 11,2/31,1 GB.
- **V0 (5 Prüfungen, 0 FAIL):** Paar(ω=1) = k771 Var a exakt; η_e(8)/η_e(9) gegen
  k804; E_W′(η_t) = +2.3130/+3.0112 gegen k804; ε*_b analytisch = Bisektion;
  bare-Slope-Differenz analytisch = numerisch (1,1·10⁻¹⁰).
- **L1 (Kernbefund + Berichtigung):** exakte Deckel-Hierarchie: H74 1.2385550 <
  Var-b 1.6244388 (Doku 1.62444 ✓, Diff 1,2·10⁻⁶) < Var-a γ_L 1.8647011. Die
  k774-Prosa „≈ 1,247“ trifft KEINE der exakten Grenzen — berichtigt.
- **L2 (Berichtigung):** k804s Var-b-E_int nutzt bare ½(1+1+2sinh2η), k771/k774
  bare ½(m+1+√(2sinh2η)) — Slope-Differenz exakt 1.1045058. E_tot′(η_t): (i) k804
  +1.2674/+2.2098 (Doku ✓), (ii) k771-getreu +2.3719/+3.3143 — Vorzeichen-Urteil in
  BEIDEN robust; (ii) bestätigt k771 E_int′(ε=1) = +0.3031. Druckrichtung: auf
  kleinere η, d. h. auf die H74-Freigabegrenze η_min = 0.44069/0.57311 (Abstände
  0.17684/0.04442) — die Konfiguration liegt AN (Kontakt).
- **L3 (Stationarität):** Zufluss = Aufwind-Integral je Kaskaden-Intervall, Abfluss
  = Abwärtsstufe; B = Auf/|Ab|. Die Kaskade IST asymptotisch eine stationäre Welle
  (B → 1.002–1.005 nach ~15–20 Intervallen), ABER am Ziel: B = 0.9438 (ε=½) bzw.
  0.9267 (ε=1) — Zufluss deckt die Abflüsse nur zu 92,7–94,4 %; der Halo am Ziel
  ist noch im FÜLLZUSTAND (konsistent mit k804: E_W fällt noch bis η ≈ 1,5–2,5).
- **L4:** Deckel-Folger ε_eff = ½sinh²2η = k774-F3 (c=½): dokumentiert minimumfrei —
  der Kontakt pinnt η nicht; Composite entlang des Folgers kaskaden-zackig, verlässt
  bei η ≈ 0.71–0.75 den gültigen Bereich (keine Minimum-Aussage).
- **Urteil:** die Balance ist REAL (Druckrichtung, Kontakt, exakte Hierarchie,
  asymptotische Stationarität), aber sie pinnt weder η noch h noch ε; ε bleibt das
  offene Datum (OP1-nah). Stufe 3 wäre die ε-Bestimmung selbst (N_gate-Bilanz gegen
  die I4-Leiter x·u = u_R) oder Ruhen.
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
  unverändert; nächste freie Nummern H544, k807, Punkt 124. Protokoll: run/k806_out.txt.

## 10.12.2026 · v5-r68: k805 Bombe-Menü am Halo-Sandwich Stufe 1 — die Parität selektiert die Zwei-Flip-Konvention, exakter ℤ₄-Viertelpunkt-Kanal, Binnen-Stop π·x_t/2; kein Pinning (Punkt 122) · Mistral-Vibe-Session

- **Auftrag:** „weiter“ nach dem Menü-Beschluss = die Turing-Bombe zum ersten Mal
  laufen lassen: das Halo-Sandwich am Ziel η_t als Schleifen-Konsistenztest (Ausschluss
  durch Widerspruch statt Extremum — die k771-Monotonie wird legal umgangen, weil
  nichts minimiert wird). Vorab-Protokoll D1–D10 committed VOR dem Lauf (b344b942).
- **V0 (5 Prüfungen, 0 FAIL):** f(π/2) = 0 exakt für (Δφ=0, n=0) über 400 λ-Werte
  (max 8,5·10⁻³²); Antipoden-Symmetrie f(π−a) = −f(a) (8,9·10⁻¹⁶); Tripel-Merger λ=1
  (Wurzelzahl 3→1, Abstände ~√(1−λ): 0,0775 bei λ=0,999); Tangenzen λ_crit(n) dps 30;
  Flip-Arithmetik 2 Flips ≡ Identität, 2 Rundläufe = 4π = ℤ₄ — konsistent H309 (Δ Ordnung 4).
- **Q1 (Kernbefund):** die Parität (H161, c=1, ungerade) SELEKTIERT die Zwei-Flip-
  Konvention: Δφ=0 hat im ganzen H74-Fenster (λ ∈ (0.4330, 1]) ungerade Kanalzahl
  (1 unter, 3 über λ = 2/π); Δφ=π hat im ganzen Fenster NULL Kanäle (Tangenz 0.33651
  < 0.4330) — AUSGESCHLOSSEN. Die Umkehrwalze wirkt zweimal je Rundlauf: der Deckel
  UND das Objekt reflektieren. Lesung B (λ_B = 0.4873766) bestätigt dasselbe Bild.
- **Q2:** der konsistente Treffpunkt liegt exakt am Viertelpunkt a = π/2 (ℤ₄-Position),
  λ-frei, also unabhängig von jeder Halo-Größe; das geborene Wurzelpaar ist ein
  Antipoden-Paar {a, π−a} — die Umkehrwalze im Kanalbild.
- **Q3:** interner Stop im Fenster: Selbstverlinkungs-Geburt λ = 2/π → h = π·x_t/2 =
  0.84239 (strukturell: Vierteldrehung × Objekt-Ausdehnung, kein η_t-Fit); beim
  Geburts-λ selbst sitzt die Wurzel AUF der Selbstverlinkung (a=0, verboten; Zwilling
  a=π) — Maß-null-Punkt (N=2 dort), die Einstellung als Ganzes verboten.
- **Q4:** Merger an der Objektgrenze λ=1 (h = x_t) — Tripel-Merger am Viertelpunkt,
  Strukturanker zu H310 „eigene Spur bei 1 (exakt)“.
- **Q5:** alle weiteren Schwellen außerhalb (λ_b(n≥1) ≤ 0.2122 ⟹ h ≥ 2.49, jenseits
  beider Deckel); die Δφ=π-Tangenz h = 1.6009 läge nur unter der Var-b-Klammer im
  Fenster — gegenstandslos (Ein-Flip bereits parity-bedingt ausgeschlossen).
- **Urteil:** die Bombe entscheidet zum ersten Mal etwas — Flip-Konvention selektiert,
  ℤ₄-Viertelpunkt-Kanal über das ganze Fenster zertifiziert, Binnen-Stop 0.84239. Aber
  KEIN Pinning von h in Stufe 1 (der π/2-Kanal ist λ-frei). Stufe 2 = hydrostatische
  Balance (P_Objekt − P_Deckel = W_Halo, k774 C_req als Druckmesser) + Stationarität
  (Zuflussrate = Abflussrate, N_gate-Kaskade).
- **Look-elsewhere (D9):** beide Fenster-Stops sind exakte Kompositionen aus x_t mit
  2/π bzw. 1 — η_t-Treffer durch Stops: 0; Restrisiko in der Strukturwahl (D3–D5) selbst.
- **Buchführung:** keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
  unverändert; nächste freie Nummern H544, k806, Punkt 123. Protokoll: run/k805_out.txt.

## 10.12.2026 · v5-r67: k804 Kanal iii Stufe 2 — Wand-Kopplungsenergie steigt am Ziel, minimale Kinematik kann die Stelle nicht schließen (Punkt 121) · Mistral-Vibe-Session

- **Auftrag:** „weiter“ nach k803 = die gebilligte Stufe 2: minimale Kinematik — jede
  Leitermode koppelt mit dem dokumentierten k771-ε an die M-Mode (2×2 je Mode,
  k800-Gate, paarweise Zerlegung als Setzung, da die simultane Mischung kraft k803
  instabil ist; Renormierung shift-invariant; Leiter-Bound n ≤ 120).
- **V0 (5 Prüfungen, 0 FAIL):** die Paar-Maschine mit ω = 1 reproduziert k771 Var a
  E_int(η_t) EXAKT (diff 0,0 — das Paar (M, T) IST die k771-2×2); Gate-Grenzen
  η_e(n=8) = 0,603120 / η_e(n=9) = 0,678261 (k803-n=9-Wert: 1,4·10⁻⁴-Rundungsdifferenz);
  n-Bound 120 vs 200 identisch; Asymptote im Bound-Modell → 0.
- **Q1 (Kernbefund):** E_W STEIGT am Ziel für beide ε: E_W′(η_t) = +2,313 (ε=½) /
  +3,011 (ε=1). Grund: das frisch eingetretene Leitermitglied (n=15 bzw. n=8) ist
  0,026 bzw. 0,014 nach seiner Eintrittsschwelle und relaxiert mit √-Profil nach oben.
  Der Wandterm VERSTÄRKT den k771-Anstieg (+0,303), kompensiert ihn nicht.
- **Q2:** E_tot′(η_t) = +1,268 / +2,211; je ε genau 15 Vorzeichenwechsel von E_tot′ —
  sämtlich Artefakte der Eintritts-Kanten des harten Gates (|E_tot″| ~ 10⁵–10⁶);
  KEIN kink-freies Extremum im gültigen Bereich (Var-b-Kinematik erst ab
  η_pos = 0,09/0,37), (S) gegenstandslos.
- **Q3:** E_W hat KEINE glatte fallende Phase; der Abstieg ist stufenweise an den
  Eintritts-Kanten (−0,292@0,186, −0,278@0,390, −0,256@0,511, −0,234@0,603,
  −0,214@0,678 für ε=1); Profil −0,204 (η=0) → −0,502 (Ziel) → Min ≈ −0,60
  (η ≈ 1,5–2,5) → 0.
- **Urteil:** Kanal iii im minimalen Schema NEGATIV — die Stelle bleibt offen. Der
  Wandterm ist ein „Echo“ desselben Anstiegs. Verbleibende Wege: Kinematik-Varianten
  wären NEUE Setzungen (Beweislast), T_U-Posten, dokumentierte neue Gestalt, oder die
  Stelle ruhen lassen.
- **Dateien:** notes/research/op_stelle_aufbau_2026_12_09/k804_wand_kopplungsenergie.py,
  run/k804_out.txt, README-Nachtrag v5-r67. Nächste freie Nummern: H544, k805, Punkt 122.
- **Nächste Runde:** offen — Nutzer-Entscheid (Stufe-2-Variante als neue Setzung,
  anderer Closure-Weg, oder Ruhen der Stelle).

## 10.12.2026 · v5-r66: H543-Berichtigung vollzogen + k803 Kanal iii Stufe 1 — Wand-Ladder-Profil parameter-frei ohne Treffer, Kaskaden-Klammer (Punkt 120) · Mistral-Vibe-Session

- **Auftrag:** „erst 1 dann 2“ — (1) die H543-Berichtigung, (2) der Aufbau der neuen
  schließenden Struktur (Weg β, Wand-Dynamik).
- **(1) H543-Berichtigung (Commit a0da76a5):** die Schlussregel der H543-Registrierung
  (v5_r61) ist qualifiziert: ein (C)-Treffer legt η als Extremstelle fest, schließbar als
  stabiles Gleichgewicht nur zusätzlich unter der Gestaltbedingung (S) f″/f′(η_t) <
  E_int″/E_int′ = −r (r = 2,062/2,831/3,106/4,468; Belege k799/k801/k802). (C)-ohne-(S)-
  Kandidaten sind als Schließung widerlegt („Stelle-Ortungs-Posten“). (T_U) unverändert.
- **(2) k803 Kanal iii, Stufe 1 (parameter-frei, keine Setzung; V0 7/7 PASS):** die
  dokumentierte Wand-Modenleiter (Blatt-Gitter) ω_n = 4/(n + τ₀/π) gegen die Stelle:
  Familie (M) ω_n = cosh 2η: n=3 bei η* = 0,5808 (p = 0,198); Familie (V) ω_n =
  √(2 sinh 2η) — die k796-NACHTRAG-Mode, von k797-W2 noch nie gegen die Leiter geprüft —
  n=3 bei η* = 0,6079, Abstand 0,0096, **p = 0,074 (rauschkompatibel, nächstgelegene
  Struktur des Profils)**; Eintritts-Kaskade: ε=1 klammert das Ziel (n=8 bei 0,6031 /
  n=9 bei 0,6784), ε=½ ebenso (n=15/n=16). **340 getestete Bedingungen, 0 p-Tor-
  Durchgänge.**
- **Struktur-Befund für Stufe 2:** das Kanal-(iii)-Extrem liegt ZWISCHEN zwei Eintritts-
  Schwellen — die Wand-Energie setzt Moden sequenziell ein (kein glatter Term). Stufe 2
  braucht die Kopplungs-Kinematik als neuen Posten: **welche Mode koppelt mit welcher
  Stärke an welche Lesart-Mode — Registrierung nur auf Nutzer-Entscheidung.**
- **Dateien:** `notes/research/v5_r61_h543_registrierung/README.md (Berichtigung)`,
  `notes/research/op_stelle_aufbau_2026_12_09/{k803_wand_ladder_profil.py,
  run/k803_out.txt, README.md (Nachtrag v5-r66)}`.
- **Buchführung:** keine neue H-Nummer (H543 berichtigt, H544 frei), keine Vorhersage
  berührt, Register v5.12.0 unverändert; nächste freie Nummern H544, k804, Punkt 121.
  AGENTS-Kette vorggerückt auf v5-r67.

## 10.12.2026 · v5-r65: k802 Nullmodell-Behandlung — die Gestalt-Voröffnungen lösen sich auf, kein Bestands-Posten trifft (C) UND (S) (Punkt 119) · Mistral-Vibe-Session

- **Anschluss:** „weiter“ nach v5-r64 — die 16 k801-stabilen C_req(p)-Werte wurden gegen
  den VOLLEN k798-Pool bewertet; k798 dafür als Modul importiert (dieselbe Maschine,
  keine Kopie — Pool-Identität per V0 geprüft).
- **V0 (11 Prüfungen, 0 FAIL):** Pool exakt 3589 Klassen-C-Kandidaten (6854 Dateien,
  652114 Zeilen — Korpus seit k798 unverändert); k798-Anker-Regression 4/4 mit exakten
  p-Werten (0,615/0,305/0,199/0,117); k801-C_req-Regression 16/16; (S)-Flags 16/16.
- **Ergebnis 1 — k801-Voröffnungen aufgelöst:** volle-Pool-nächste Kandidaten sind
  näher als die 4 Anker und rauschkompatibel: Var a ε=½ p=4 → 0,0617 (p = 0,436),
  p=2 → 0,035 (p = 0,537). Die Anker-Abstände 4,91 %/6,98 % waren Anker-Set-Artefakt.
- **Ergebnis 2 — 1 roher p-Tor, erwartungskonform:** Var a ε=1 p=4 (C_req 0,294085):
  0,2941 aus einer Eigenwert-Tabelle (k658_out.txt, H428 — Maschinen-Ausgabe, kein
  Wörterbuch-Posten nach k798-V7); kein Bonferroni-Bestehen (α′ = 0,0031);
  Rausch-Erwartung 0,82 rohe Treffer (0,0513 pro Ziel × 16), beobachtet 1.
  Look-elsewhere: 57 424 Vergleiche; 59 σ-Voröffnungen (Artefakt-Präzedenz).
- **GESAMTURTEIL:** kein Bestands-Posten trifft (C) UND (S) — die zweidimensionale
  Schließungsbedingung ist im Bestand unerfüllt; die H543-Lücke ist in BEIDEN
  Dimensionen geprüft und unbesetzt. Kondensat-Kanal (k796–k800) und Gestalt-Erweiterung
  (k801–k802) sind vollständig negativ abgeschlossen.
- **Offene Nutzer-Entscheidungen:** (a) H543-Berichtigung (Stabilitäts-Zusatz aus k801
  liegt fertig vor); (b) neue schließende Struktur: T_U-Posten, Wand-Dynamik (β) oder
  dokumentierte neue Gestalt — alles Registrierungs-Territorium.
- **Dateien:** `notes/research/op_stelle_aufbau_2026_12_09/{k802_nullmodell_gestalt.py,
  run/k802_out.txt, README.md (Nachtrag v5-r65)}`.
- **Buchführung:** keine H-Nummer, keine Vorhersage berührt, Register v5.12.0 unverändert;
  nächste freie Nummern H544, k803, Punkt 120. AGENTS-Kette vorggerückt auf v5-r66.

## 10.12.2026 · v5-r64: k801 Gestalt-Kriterium — die Schließungsbedingung wird zweidimensional (Größe + Gestalt), zwei Voröffnungen (Punkt 118) · Mistral-Vibe-Session

- **Anschluss:** „weiter“ nach v5-r63 — k799 hatte die H543-Schlussregel als instabil
  entlarvt (gesetztes C erzeugt Maximum); k801 quantifiziert, welche fallenden Terme
  die Stelle überhaupt ALS MINIMUM schließen können.
- **Kriterium (Vorab-Protokoll G1–G8, dps 30, V0 37 Prüfungen 0 FAIL):**
  (C) C_req(f) = E_int′(η_t)/|f′(η_t)| — Schließung; (S) f″/f′(η_t) < E_int″/E_int′ = −r
  — Stabilität. Für sech^p(2η), p = 1..6 ganzzahlig: p_min = (sech² + r·tanh/2)/tanh² =
  **1,6252 / 2,0809 / 2,2438 / 3,0505**. sech selbst (p=1, f″/f′ = −1,007) kann die
  Stelle prinzipiell nie stabil schließen.
- **Near-Invarianz der Größe:** C_req(p)/C_req(1) = sech^{1−p}(2η_t)/p analytisch exakt
  (0,93/1,16/1,62 für p = 2/3/4) — die GESTALT, nicht die GRÖSSE, war das Problem.
  k798 antwortete auf die Größe, k801 auf die Gestalt: zusammen die vollständige
  Schließungsbedingung.
- **Voröffnungen (keine Treffer):** 16 von 24 (Fall, p)-Paaren erfüllen (S); kleinste
  Abstände zu den 4 k798-Anker-Posten: **4,91 %** (Var a ε=½, p=4, gegen H469 0,06463)
  und **6,98 %** (Var a ε=½, p=2, gegen k515 0,038). Nullmodell-Behandlung nach k798
  über den vollen Pool (3589) steht aus — **Rundeneinsatz nach Nutzer-Entscheid**.
  Look-elsewhere: 24 (C,S)-Paare; Grenzfälle Var a ε=1 p=2 ((S) um 4,8 % verletzt),
  Var b ε=1 p=3 (1,9 %).
- **Gestalt-Spannung:** die Anker-Posten liegen mit 0,010–0,63 % praktisch AUF den
  sech-C_req-Werten (p=1, Maximum ✗) — jede stabile Gestalt verschiebt C_req um ≥ 4,9 %
  und gibt die Prozent-Präzision auf.
- **H543:** Lücke bleibt; k801 liefert die exakte Form des Stabilitäts-Zusatzes für eine
  künftige Schlussregel-Berichtigung (Nutzer-Entscheid steht weiterhin aus).
- **Dateien:** `notes/research/op_stelle_aufbau_2026_12_09/{k801_gestalt_kriterium.py,
  run/k801_out.txt, README.md (Nachtrag v5-r64)}`.
- **Buchführung:** keine H-Nummer, keine Vorhersage berührt, Register v5.12.0 unverändert;
  nächste freie Nummern H544, k802, Punkt 119. AGENTS-Kette vorggerückt auf v5-r65.

## 10.12.2026 · v5-r63: k799+k800 Aufbau der schließenden Struktur — gesetztes C erzeugt Maximum, Kondensat-Minima am falschen Ort (Punkt 117) · Mistral-Vibe-Session

- **Anschluss:** „hhm, vielleicht doch weiter aufbauen?“ nach der k798-Inventur — zwei
  Baustellen: das nie geprüfte Stabilitäts-Audit der H543-Schlusslogik und der strukturelle
  Aufbau fallender Terme ohne freien Parameter.
- **k799 Teil 1 (Stabilität, dps 30, V0 4/4 PASS):** das gesetzte C = C_req·sech(2η) erzeugt
  in allen 4 Fällen (Var a/b × ε = ½/1) die Ziel-Extremstelle als **MAXIMUM** (E″ =
  −0,036/−0,300/−0,124/−1,049) — der Term kompensiert die Steigung, nicht die Krümmung.
  Schließung als Minimum braucht im sech-Fall |E_int″(η_t)| < 1,008·E_int′(η_t); gemessen
  2,06/2,83/3,10/4,47. **Die H543-Schlussregel „(C)-Treffer ⇒ OP1 schließbar“ ist ohne
  Stabilitäts-Zusatz ungültig — Berichtigung angezeigt, Entscheidung beim Autor** (die
  k796/k797/k798-Lücke bleibt unberührt).
- **k799 Teil 2 (Zweig-Bilanzen):** die M-Zweig-Anteile fallen mit η; die Kondensat-Bilanzen
  **B3 = E_int + E₊ (Var a)** und **B5 = E_int + E_M-Zweig (Var b)** erzeugen die **ersten
  stabilen inneren Minima des Stellen-Programms** aus ungetunter Struktur (Doppelzählung des
  Kondensat-Zweigs = dokumentierter Setzungs-Preis; die k775-Monotonie-Barriere gilt nur für
  Summen reiner Aufwärtsterme). **Korrektur:** der B5-ε=1-Kandidat 0,3637 lag in der
  instabilen Region (min-EW −0,0004; k799 clippte negative Eigenwerte), korrigiert 1,1064 —
  durch das Instabilitäts-Gate von k800 aufgedeckt.
- **k800 (ε-Scan, dps 25, V0 4/4 PASS, 230 Vergleiche):** Minima wandern mit ε Richtung
  Ziel, aber **kein Zweig kreuzt η_target** in ε ∈ [10⁻³; 10]; bester dokumentierter Fall
  B3 mit ε = 5/4: η = 0,7423, Abstand 0,1247 — die nächste ungetunte Struktur des Programms,
  aber kein Befund. **Der I4-Kondensat-Kanal ist damit vollständig bearbeitet und negativ**
  (Registerbreite PR #899; Besetzung k773/k775; Zweig-Bilanz k799/k800: Struktur ja, Lage nein).
- **Verbleibende Aufbauwege:** (β) Wand-Dynamik u² = 0 mit eigener Kinematik (neuer Posten);
  neuer Wörterbuch-Posten T_U (Nutzer-Entscheidung); fallende Terme mit stärkerer
  Ziel-Krümmung (sech² — neues, noch nicht registriertes Kriterium mit anderer C_req).
- **Dateien:** `notes/research/op_stelle_aufbau_2026_12_09/{k799_aufbau_schliessstruktur.py,
  k800_eps_scan_kondensat.py, run/k799_out.txt, run/k800_out.txt, README.md (Nachtrag v5-r63)}`.
- **Buchführung:** keine H-Nummer, keine Vorhersage berührt, Register v5.12.0 unverändert,
  Seed-Liste gleich (6/1/8); OP1 bleibt offen (Guards stehen); nächste freie Nummern H544,
  k801, Punkt 118. AGENTS-Kette vorggerückt auf v5-r64.


## 10.12.2026 · v5-r62: k798 H543-Kandidaten-Inventur — kein Bestands-Posten trifft (Punkt 116) · Mistral-Vibe-Session

- **Auftrag (H543, v5-r61):** systematische Suche im Bestand nach Posten, die die zwei
  Anforderungswerte der Stelle treffen: (C) C_req = 0,06504/0,33483 ω_T² (Var. b,
  k771-konform) bzw. 0,0379/0,1814 ω_T² (Var. a); (T_U) γ_L·T_U ≡ τ₀ (mod 2π),
  T_U,req(1) = 2,1572 ω_T⁻¹. Prüfgleichungen k797 W4/W5.
- **Skript:** `notes/research/op_stelle_aufbau_2026_12_09/k798_h543_inventur.py`,
  Ausgabe `run/k798_out.txt`. Vorab-Protokoll V1–V7 im Skriptkopf VOR der Auswertung
  fixiert (Korpus, Klassen-Keywords, Extraktion, Tore, Look-elsewhere, Grenzen); nicht
  blind; RAM-Check vor dem Lauf (11,6/31,1 GB frei).
- **Korpus:** 6854 Dateien, 652 114 Zeilen (notes/research, wiki, project_state,
  sources/research, qam). Ausgeschlossen aus Zirkularität: der Stellen-Ordner, v5_r61,
  llm/, run/-Ordner. Einbezogen: `*_out.txt` und Arbeitsnotizen (Negativ gilt erst recht).
- **Kandidaten:** Klasse C 3589 distinkte Werte (13 745 Keyword-Zeilen + k771-ε-Liste +
  k797-W5-Liste + Register v5.12.0 mit Einheiten-Gate); Klasse T_U 2504 (6437 Zeilen +
  W4-Liste; Frequenz-Posten zählen nicht — T_U ist eine Länge).
- **Ergebnis:** Nullmodell-Tor (k797-W3-Muster, p ≤ 0,05): **0 Treffer**. σ-Tor: 24
  Voröffnungen, sämtlich Artefakte (Fremd-σ in der Zeile: Higgs ±0,11 GeV, Σm_ν ±0,24 meV,
  Yb⁺ ±3,0·10⁻⁹; Datum „29.11"; QAM-Zweiring-Kalibrierkoeffizient 0,181447). Nächstgelegene
  C-Kandidaten je Ziel alle rauschkompatibel: 0,06463 (κ(φ)-Ergebnis H469, p = 0,615),
  0,3347 (k742-Ausgabe, p = 0,305), 0,038 (k515, p = 0,199), 0,181447 (QAM, rel 0,026 %,
  p = 0,117 — kein Modell-Posten). T_U: kleinster δ = 0,0066 rad ist ein Datum; bester
  dokumentierter Perioden-Posten bleibt |τ₀| (δ = 0,1927, W4-Stand unverändert).
- **Look-elsewhere:** C 3589 × 4 = 14 356 Vergleiche; T_U 2504 × 1 (konservativ 10 016).
- **Urteil:** kein dokumentierter Bestands-Posten trifft (C) oder (T_U) — **H543 bleibt
  offen**; die k796/k797-Lücke ist nach der erweiterten Inventur unbesetzt. Die Stelle
  braucht den I4-Kanal (Modell-Grund für C) oder einen neuen Wörterbuch-Posten T_U.
- **Grenzen:** zeilenbasierte Extraktion; abgeleitete Ausdrücke (c²/2 = 0,0647, 0,5 % an
  Ziel 1) sind keine Posten; σ-Tor als per-Zeile-Heuristik unbrauchbar (dokumentiert).
  Buchführung: keine H-Nummer, keine Vorhersage berührt, Register v5.12.0 unverändert,
  Seed-Liste 6/1/8; freie Nummern H544, k799, Punkt 117; AGENTS-Kette auf v5-r63
  vorangestellt.

## 10.12.2026 · Tooling: API-Fehler „reasoning_effort 'none'" behoben (Vibe-Config) · Mistral-Vibe-Session

- **Ursache (Log-Verifikation, `~/.vibe/logs/vibe.log`):** alle 5 Vorkommen des Fehlers
  `Status 400 — reasoning_effort 'none' is not supported` (GLM 5.3 Flash, Mistral Hosted,
  akzeptiert nur low/high/max) traten mit `purpose=compaction` auf — die Hintergrund-
  Komprimierung sandte das No-Reasoning-Level, das dieses Modell nicht annimmt. Normaler
  Chat-Verkehr war nicht betroffen; der Fehler wurde im UI sichtbar, weil eine turn-interne
  Komprimierung den ganzen Turn scheitern lässt. Letzter Fehler: 23:31 UTC.
- **Fix:** `~/.vibe/config.toml` (Backup `config.toml.bak` angelegt) um Model-Override
  ergänzt: `[[models]]` mit `alias = "zai-glm-5-3-flash-vibe-free"`,
  `thinking = "max"`, `thinking_levels = ["low", "high", "max"]` (kein „off" in der Liste
  → Vibe sendet nie wieder 'none' für dieses Modell). Gilt global (Desktop + CLI teilen
  `~/.vibe`); neue Sitzungen erben es automatisch.
- **Verifikation:** nach dem Fix (00:48 UTC) keine 'none'-Fehler mehr im Log; die
  Komprimierung, die den Folge-Sitzungskontext erzeugte, lief erfolgreich (nur flüchtige
  DNS/ReadTimeout-Aussetzer mit Retry, Netzwerk-seitig, nicht modellbezogen).

## 10.12.2026 · v5-r61: H543 registriert — der fehlende Bestands-Posten der Stelle · Mistral-Vibe-Session

- **H543 auf Nutzer-Entscheidung registriert** (dritte Registrierung der Erkundungsspur nach
  H540/v5-r52 und H542/v5-r58): Registrierungs-README
  `notes/research/v5_r61_h543_registrierung/README.md`, Vorschlag zuvor in der
  Stellen-README (`op_stelle_aufbau_2026_12_09/README.md`, Abschnitt
  „H543-Registrierungsvorschlag"). Inhalt: die Stelle schließt η_target genau dann, wenn im
  Bestand **(C)** ein geerdeter Koeffizient **C_req = 0,06504/0,33483 ω_T²** (k771-konform,
  Variante b, ε = ½/1) bzw. 0,0379/0,1814 ω_T² (direkt) existiert, oder **(T_U)** ein
  Posten mit **γ_L·T_U ≡ τ₀ (mod 2π)**, **T_U,req(1) = 2,1572 ω_T⁻¹**. Prüfgleichungen:
  k797 W4/W5; jeder Kandidat wird gegen diese zwei Zahlen getestet (Look-elsewhere-Zählung
  je Prüfung); ein verfehlender Kandidat ist als Stellen-Grund widerlegt. Trifft ein
  Posten, legt die Stelle η fest und OP1 kann geschlossen werden.
- **Blinde ChatGPT-Wolfram-Gegenproben (10.12.2026)** bestätigen beide PR-#899-Korrekturen:
  k796 C_req = 0,06504/0,33483 und k774-F2-Minima 1,73413/1,59734/1,43476/1,55912
  (Variante b; Variante a: keine inneren Minima). Die Skripte k796_fall_audit.py und
  k774_laufende_kopplung.py wurden nachkorrigiert (NACHTRÄGE im Kopf; Commits 47362b00
  und 6536246b); historische run/-Ausgaben bleiben erhalten.
- Buchführung: Register v5.12.0 unverändert (eingefroren; H543 ist eine Erkundungs-H-Nummer),
  Seed-Liste gleich (6/1/8); nächste freie Nummern **k798, Punkt 116** (H544 nur bei
  Bedarf); OP1 bleibt offen — geschlossen erst, wenn ein Bestands-Posten die Werte trifft.

## 10.12.2026 · k796-Skript nachkorrigiert + blinde Wolfram-Gegenprobe über den ChatGPT-Connector · Mistral-Vibe-Session

- **Kanal etabliert**: ChatGPTs eigene Wolfram-Instanz (Apps-SDK-Connector
  `wolfram.WolframLanguageEvaluator` — dieselbe Instanz, die PR #899 nutzte) ist über die
  Codex-CLI ansteuerbar: `codex exec -s read-only --skip-git-repo-check "<Auftrag>"` aus dem
  Repo. Mikrotest: N[Pi,30] = 3.14159265358979323846264338328 (exakt). Die Wolfram-Gegenprobe
  ist damit unabhängig von der (weiterhin unaktivierten) lokalen Engine 15.0 möglich.
- **Blinde Gegenprobe zu k796-Variante b bestanden**: ChatGPT-Wolfram berechnete ohne Nennung
  von Erwartungswerten C_req(ε=½) = 0,06504 und C_req(ε=1) = 0,33483 — deckungsgleich mit den
  korrigierten Werten aus PR #899 (0,0650/0,3348). Dabei meldete der Read korrekt, dass das
  Skript noch die alte Kopplung (M–T und T–V) enthielt.
- **k796_fall_audit.py nachkorrigiert**: Koppelmatrix auf k771-Form gepatcht (M–T und M–V
  gekoppelt, T–V = 0), NACHTRAG im Kopf dokumentiert; `run/k796_out.txt` bleibt als
  historische Vor-Korrektur-Ausgabe erhalten.
- **Blinde Gegenprobe zu k774 bestanden**: ChatGPT-Wolfram bestimmte die F2-Minima stetig
  (Ableitung nullsetzen statt Grid-Parabel, ohne Erwartungswerte): Variante b — η = 1,73413
  (c=½), 1,59734 (c=⅔), 1,43476 (c=¾), 1,55912 (c=ln 2) — deckungsgleich mit den korrigierten
  Werten aus PR #899; Variante a: keine inneren Minima (konsistent). Daraufhin
  **k774_laufende_kopplung.py nachkorrigiert**: Parabelschritt um den Faktor Δη ergänzt,
  NACHTRAG im Kopf; historische run/-Ausgaben bleiben erhalten.
- Netzwerk-Diagnose zur lokalen Engine (Nebenprodukt, für spätere Aktivierung): activate./
  licensing./download.wolfram.com sind öffentlich stillgelegt; user.wolfram.com/oauth/
  access_token ist global gestört (check-host.net, 3 Kontinente: Timeout). Lokal war
  zusätzlich die Fritz!Box-DNS-Filterung von user.wolfram.com aktiv (seitens des Nutzers
  behoben). Die Aktivierung der lokalen Engine steht weiterhin aus; Rechnungen laufen
  solange über den ChatGPT-Connector.

## 10.12.2026 · Wolfram-Nachhol abgeschlossen + I4-Erkundung (PR #899 des Autors) · Claude-Thread „OP1: Verhältnis-Herkunft und Stelle aufbauen"

- **Die Wolfram-Nachhol-Liste ist ABGESCHLOSSEN** (10.12.2026, PR #899): Alle Gegenproben
  k771–k797 und k775b liefen mit Wolfram Language 15.0.1 (MCP-Kernel, Linux x86-64; der lokale
  Docker-Container ist dafür nicht nötig). Skripte und Rohdaten liegen in den jeweiligen
  `run/`-Ordnern, Verzeichnis in `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`.
- **Zwei Korrekturen bei der Gegenprobe dokumentiert** (beide vom Wolfram-Lauf bestätigt und
  gegen den Quellcode verifiziert): (1) **k774-Parabelschritt** — im ursprünglichen Schritt
  fehlte der Faktor Δη; die Nullkline und das Minimum-Auffinden sind unberührt, aber die vier
  vorab gesuchten F2-Minima liegen korrekt bei η ≈ 1,73413 / 1,59734 / 1,43476 / 1,55912
  (c = ½, ⅔, ¾, ln 2) — kein Treffer am Zielwert. (2) **k796-Variante b** — das Skript koppelte
  die Kette M–T–V; die k771-Minimalkonstruktion koppelt M–T und M–V. Wolfram reproduziert
  beide: C_req ≈ 0,0708/0,4699 (Kette, wie kodiert) bzw. **0,0650/0,3348 (k771-konform)**. Die
  k796-Schlussfolgerung (C_req klein, positiv, kein Wand-Grund) ist von der Korrektur nicht
  berührt; der k797-W5-Vergleich nutzt die direkte Variante a.
- **k796/k797 von Wolfram vollständig reproduziert**: alle 13 k796-Ableitungen mit den
  klassifizierten Vorzeichen (genau zwei fallende Zeilen), γ_L, C_req, der k797-Blatt-Scan
  (1190 Versuche, bester Nah-Treffer (9, 20) mit 0,00248, ρ = 70, Poisson-p = 0,293) und die
  T_U-Residuen — identisch mit den sympy/mpmath-Werten.
- **I4-Erkundung zur Registerbreite** (`i4_registerbreite.md` + Wolfram-Ausgabe): Auf der
  betrachteten transversalen Boost-Bahn gilt **x·u(η) = u_R exakt** (x = Registerbreite =
  sech 2η, r29.5) — eine Registerbreite-gewichtete Energiedichte ist konstant und liefert
  KEINE Gegensteigung. Der I4-Kanal bestimmt den benötigten Koeffizienten damit **nicht**; ein
  quartisches Modell V = (m² + g·x)h²/2 + λh⁴/4 kann C_req(η) = −g(m² + g·x)/(2λ) nur mit
  gestimmten Parametern treffen — „ein Modellgrund für genau diesen Zusammenhang fehlt".
- **Stand der Stelle:** Alternative (α) hat eine fallende Größe (sech 2η), aber keinen
  Bestands-Grund für ihren Koeffizienten; Alternative (β) hat keine Wand-Bedingung, die η
  festlegt. Die Stelle braucht einen **neuen Bestands-Posten** (geerdetes C oder
  Wörterbuch-Posten T_U). OP1 bleibt offen (Guards stehen). Die Weiche für die nächste Runde
  (Neuer Posten formalisieren? H-Kandidat?) liegt beim Autor.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), keine H-Nummer, keine Vorhersage
  berührt; nächste freie Nummern H543, k798, Punkt 115.

## 10.12.2026 · Runde v5-r60 (Punkt 114, k796 + k797) · Claude-Thread „OP1: Verhältnis-Herkunft und Stelle aufbauen"

- **k796 (sympy/mpmath dps 30, nicht blind, Vorab-Kriterien V1–V5, 5/5 PASS)**: Der
  Fall-Audit — Inventar aller 17 dokumentierten η-Abhängigkeiten des Bestands (mit Quellen),
  Monotonie-Klassifikation sympy-exakt. **Genau eine fallende Funktion im Bestand: sech 2η —
  in zwei dokumentierten Rollen** (|b| = Frame-Versatz, r24.3; φ = Registerbreite/
  Beobachtergröße, r29), beide **NICHT** in der Stellen-Bilanz (k771–k775 nutzen nur
  cosh/sinh — Quelltext-Scan). Existenz-Probe: d/dη [C·sech 2η] < 0 auf η > 0 (sympy) — ein
  φ-Term kann die positive Steigung von E_int prinzipiell kompensieren. Anforderung
  C_req(η_target) = E_int′/(2·sech 2η·tanh 2η): Variante a 0,0379 (ε = ½) bzw. 0,1814
  (ε = 1), Variante b 0,0708 bzw. 0,4699 ω_T². Skript-Fix dokumentiert: versehentlich Σλ
  statt Σ√λ in der Vermittler-Variante (die Spur ist ε-unabhängig — fiel als ε-identische
  Werte auf), vor der Auswertung behoben.
- **k797 (mpmath dps 30, nicht blind, Vorab-Kriterien W1–W5, 5/5 PASS)**: Das Wand-
  Bedingungsprofil — was müsste eine Bedingung an u² = 0 tun, um η festzulegen? W2 exakt:
  **ω_T = 1 ist exakt nicht-resonant** mit dem Blatt-Gitter (4w/(n + τ₀/π) = 1 ⟺ τ₀/π ∈ ℤ,
  Widerspruch zur Irrationalität von τ₀/π = 2c, k793). W3 Blatt-Scan γ_L (1190 Versuche):
  bester Nah-Treffer (w, n) = (9, 20), Abstand 0,00248, **Poisson-p = 0,293 mit dem lokalen
  Nullmodell (ρ = 70/Einheit) — rauschkompatibel, kein Signal** (das naive Uniform-Fenster
  hätte falsch alarmiert; das Gitter ist nicht uniform — die Zeilen sind Skalierungen
  voneinander). W4: keine vorab festgelegte Umlauf-Lesart T_U trifft γ_L·T_U ≡ τ₀ (mod 2π)
  (bester Abstand 0,1927 rad bei |τ₀|); Anforderungsprofil T_U,req(m) = (τ₀ + 2πm)/γ_L —
  **der Wörterbuch-Posten T_U fehlt im Bestand**. W5: C_req trifft keine der 12 dokumentierten
  Wand-Konstanten (Look-elsewhere: 24 Vergleiche).
- **Urteil der Runde:** Die Wand kann η im Bestandsstand **nicht** festlegen — keine
  Widerlegung von Alternative (β), sondern ihre Schärfung: eine Wand-Bedingung für η wäre
  ein **neuer Bestands-Posten** (T_U oder ein Wand-Mod bei γ_L), nicht eine Folgerung. Die
  Stelle braucht entweder einen **Bestands-Grund für C** (Kondensat/Registerbreite — der
  I4-Kanal, jetzt mit der Zahl C_req = 0,04–0,47 ω_T²) oder einen **neuen Wörterbuch-Posten
  T_U** an der Wand. Der I4-Kanal ist der engere. Details: `notes/research/op_stelle_aufbau_2026_12_09/README.md`
  (Nachtrag v5-r60), Ausgaben `run/k796_out.txt`, `run/k797_out.txt`.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), keine H-Nummer, keine Vorhersage
  berührt; OP1 bleibt offen (Guards stehen); Wolfram-Gegenproben k771–k797 ausstehend
  (NACHHOL_WOLFRAM, k796/k797 ergänzt); nächste freie Nummern H543, k798, Punkt 115.

## 10.12.2026 · Abschluss der Topologie-Teilfrage (Autor-Entscheidung, keine Rechnung) · Claude-Thread „OP1: Verhältnis-Herkunft und Stelle aufbauen"

- **Entscheidung des Autors (10.12.2026):** Die Topologie-Teilfrage von OP1 (Auftrag vom
  09.12.2026: „prüfe bitte ob wir evtl. mit topologie weiter kommen könnten“, Rechnungen
  k776–k795) wird **geschlossen** — Urteil: **ja, Topologie hilft; getragen, mit der Grenze
  „Topologie liefert die Wandraten, nicht aber η“**. Die drei gesetzten Eingaben der
  k581-Schließung sind alle bearbeitet: (i-b) Wandeinheit getragen unter Lesart A (k784,
  β = 2/(4+c) exakt); (ii) K = 2 von der Setzung zur Folgerung modulo Ganzzahligkeits-Lesart
  + k-Minimalität auf dem Blatt-Gitter (k793/k795: Identität w = K·r/2, Invariante K·r = 2w,
  (41, 75) blatt-tot ohne Minimalität, erstes Blatt-Mitglied (26, 95)); (iii-a) Drehsinn als
  registriertes, messbares Bit H540 (V8: P = (1+s)/2). Neu seit der Bestandsaufnahme:
  Abkopplung erzwungen (k791/k792), Meridian-Windung als zweites verstecktes ℤ-Bit mit H542
  registriert (k794, V10). **OP1 selbst bleibt offen** — Guards: die Stelle ist nicht gebaut
  (k771–k775 haben die Oszillator-Klasse fünffach widerlegt, Alternativen (α) ω(η)-Kinematik
  als Setzung / (β) u² = 0 als Bedingung benannt), die Wolfram-Gegenproben k771–k795 stehen
  aus (`notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`), K_perp-Richtung
  {1, 2} ist entscheidbar (V10), aber offen, H540 offen, K ∈ ℤ-Lesart, Minimalität nicht aus
  dem Bestand gefolgt. Urteilstext: `notes/research/op1_topologie_pruefung_2026_12_09/README.md`
  (Abschnitt „Abschluss der Topologie-Teilfrage“).
- **Nächste Runde v5-r60:** Aufbau der Stelle (η = 0,6175); State in
  `notes/research/op_stelle_aufbau_2026_12_09/`. Register v5.12.0 unverändert, Seed-Liste
  gleich (6/1/8), keine H-Nummer, keine Vorhersage berührt; nächste freie Nummern H543,
  k796, Punkt 114.

## 09.12.2026 · Runde v5-r48 (Punkte 95–102, H539) · Claude-Thread „OP1: Verhältnis-Herkunft und Stelle aufbauen"

- **k782 (sympy/mpmath, 30 Stellen, nicht blind)**: Robustheits-Check der k777-Eindeutigkeit gegen die k781-Blattkorrektur. Die Blatt-Bedingung (4πw/β ≡ τ₀ mod π, gelifteter Kreis läuft zweimal) ist ein doppelt so dichtes Gitter β = 4w/(n + τ₀/π) und hätte die Eindeutigkeit brechen können. Re-Scan w ∈ 1…10, n ∈ 2…120: **genau ein Treffer** — (w = 1, n = 8) = Basis-(1, 4) = β = 0,5494175090809 (symbolisch verifiziert: 8π/β − 2τ₀ − 16π = 0 exakt). Kein neuer Treffer durch ungerade n. **Near-Miss dokumentiert:** (w = 8, n = 59) liegt mit β = 0,549069313976 genau 6,86·10⁻⁷ unter der Fenster-Unterkante — außerhalb, kein Treffer, aber der zahlmäßige Diskriminator zwischen Basis- und Blatt-Bedingung: nur die Blatt-Bedingung lässt ihn zu; fällt die m_W-Kante unter 0,5490693, erscheint ein zweiter Kandidat und die beiden Bedingungen wären unterscheidbar. Fazit: die k581/k777-Eindeutigkeit ist ROBUST gegen die Blattkorrektur.
- **k783 (sympy, exakt, nicht blind)**: Das k579-Kopien-System unter dem Lift. Alle sechs (1,1)-Kopien haben lk = 1 zum Ring-Kern (ungerade) und liften nach dem k781-Kriterium **einzeln** als EIN Kreis doppelter Länge — **die Monodromie paart keine Kopien** (zusammenhängendes Urbild, Halbverschiebung je Kopie); die k778-Paarbildung (B±) lebt auf Zustandsebene, nicht auf Kopienebene. Die Seifert-Scheibe mit einem K-Schnitt liftet als eine verzweigte Scheibe (Grad 2, π₁-Klassen/2ℤ-Kriterium exakt). **Multiplikativität:** lk(Γᵢ, Γⱼ) = 2·lk(γᵢ, γⱼ) = 2 für alle 15 Paare (der eine Basis-Schnittpunkt hat zwei Urbilder; Γᵢ durchläuft beide, Σⱼ enthält beide), ebenso lk(Γᵢ, K) = 2. **Folge:** Die k579-Hopf-Stabilisierung (15/15, Kriterium |lk| − 1 ≤ 0,180) ist eine Basis-Aussage und liftet nicht als 15/15 — das Blatt trägt das verdoppelte Muster. Rollenverteilung: Basisbild = Kopien-/Stabilisierungsstruktur, Blatt = Zustands-/Phasenstruktur, Monodromie = Halbverschiebung auf beidem.
- **k784 (sympy, exakt, nicht blind — Vorab-Kriterien G1–G5 im Skriptkopf)**: Angriff auf die letzte offene H354-Restsetzung **(i-b) Wandeinheit** von der Wandseite selbst (Kondensat-Seite, topologie-frei, wie in der Bilanz von r48 gefordert). Mechanismus: die Ganghöhe p = 2π/K = π (H283 Teil A, aus K = 2) legt ein Gitter für den Schlauchradius fest, denn der Querschnittsloop ist **klebungsfrei** (die τ₀-Klebung sitzt an der Ringnaht A–B) und das Wandmuster muss in sich übergehen; die Tiefe d = ½ ln 3 (H288) ist nicht verhandelbar. Drei Gitter-Lesarten gerechnet: A volle Perioden (r = z/2), B halbe Perioden (r = z/4), C Monodromie-π additiv (ungerade Viertel). **Ergebnis:** In A ist ½ < ½ ln 3 ⟺ ln 3 > 1 ⟺ 3 > e exakt — die Tiefe liegt in der Lücke (½, 1) und stößt r = ½ aus; der kleinste verträgliche Wert ist **r = 1** → Schließung k = 4, β = 0,549417509080936 (k782-Anker 8π/β − 2τ₀ − 16π = 0 exakt; Blatt-Zeile n = 8 konsistent). B/C: kleinster Wert ¾ → β = 0,5681347 außerhalb des Fensters (C hat bis r = 5 gar keinen Treffer). **Sensitivität exakt:** wäre d ≤ ½, fiele die Wahl auf r = ½ → β = 0,60967, kein Treffer — der k581-Treffer hängt exakt an ln 3 > 1, und r = 1 ist der einzige Gitterwert in [d, 1]. **Urteil: (i-b) von „gesetzt" zu „getragen unter Lesart A"** (Muster schließt in vollen Perioden ohne Blattwechsel — genau die k783-Rollenverteilung; Lesart A selbst bleibt Annahme, Querschnitt ohne Klebung; Tiefe-Schranke nutzt „Schlauch = Wandregion", H352/H348). Damit hängt die k581-Schließung nicht mehr an drei freien Setzungen, sondern an drei getragenen Lesarten plus Auswahl-Minimalität. Nicht blind (β/Fenster Bestand); Wolfram-Gegenprobe in der Nachhol-Liste.
- **Runde abgeschlossen**: Die Topologie-Spur (k776–k781) ist als Runde v5-r48 gebündelt — Runden-README `notes/research/v5_r48_pi_sprung_topologie/README.md` (Tabelle r48.1–r48.8, Kern, Guards), Rundentext in AGENTS.md („Nächste Runde: v5-r49"), Punkte 95–102 (101 = k782+k783, 102 = k784), H539 offen. Register v5.12.0 unverändert (eingefroren), Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen). Nächste Runde v5-r49; nächste freie Nummern ab H540, k785, Punkt 103.
- **H539 (offen, vorab 9d7139e0)**: Der transversale π-Sprung in einem realen interferometrischen Paarkanal — ein Wand-Durchgang kehrt die B−-Amplitude das Vorzeichen (destruktiv in B−, konstruktiv in B+); nur bei kohärenter Rekombination und B±-Auslese sichtbar; der nichtselektive HC-Port und Wahrscheinlichkeitsmessungen sehen ihn nicht (Punkte 97/98). Vorab-Commit = k778 (Vorhersage vor jedem physikalischen Test); die k779-Simulation bestätigt die Vorab-Prognosen V1–V6 exakt, ersetzt den physikalischen Test aber nicht.

## 09.12.2026 · Topologie-Prüfung für OP1 · Claude-Thread „OP1: Verhältnis-Herkunft und Stelle aufbauen“

- Erkundung „kommt Topologie weiter?“ (Auftrag Autor), Ordner `notes/research/op1_topologie_pruefung_2026_12_09/`. Keine Rechnung, keine H-Nummer.
- Befund: Topologie überlebt das Monotonie-Argument der geschlossenen Oszillator-Klasse, weil sie quantisiert statt extremiert; der stärkste Hebel liegt schon im Bestand (H354/k581: Umlauf-Quantisierung K·L ≡ τ₀ mod 2π, Grundbereich χ ≤ 45°, k = 4 ⇒ β = 0,5494175, Abstand 1,2·10⁻⁵ — Strukturbeleg, kein Befund, Auswahlregel nachträglich). Neuer Vorschlag: Wand u² = 0 als Verzweigungskreis einer zweifachen Überlagerung (M/T = Blätter, Monodromie = kanonische Z2) — erfüllt A2 (kein Frame-Transport, Rovelli–Speziale trifft nicht, J_B/H121 unberührt), könnte H277 (Grund für u² = 0) und die Z2 von H478 herleiten; **nicht** η (A1) und nicht die T-Regel (Kramers-Grenze 15./18.11.).
- **k776 (sympy, exakt, nicht blind)**: Fünf vorab festgelegte Strukturprüfungen alle erfüllt — u² = 0 ist die Rang-1-Entartung der Wand-Abbildung (Verzweigungs-Signatur, P1); Blattvertauschung = innere Konjugation mit k = σ_x (P2); 45°-Dualität vertauscht j ↔ k exakt (P3); Sektorachse (σ_z/b_S) und Portachse (σ_x/b_C) sind Dualbilder — die „Offene Stelle“ des Kugelbilds ist strukturell aufgelöst (P4); Monodromie lässt alle Frames fest, Decktransformation statt Frame-Transport (P5, H121-kompatibel). Folge: H277 bleibt (aus dem Bestand folgt u² = 0 nicht), aber die Setzung hat eine strukturelle Rolle (Verzweigung); die Verzweigungs-Lesart B/A = 0 ist genau die mit ½ ln 3 (H316 gilt weiter). Grenzen: keine η, keine T-Regel. k776 in der Wolfram-Nachhol-Liste ergänzt.
- **k777 (nicht blind, Vorab-Kriterien im Skriptkopf)**: P6 exakt — nach einem Umlauf um den Verzweigungskreis ist die Spiegelrichtung −j, und −j = k·j·k ist ihr Deck-Bild: die π-Rückkehr (Blattsicht) und die 2π-Rückkehr (H280, Basissicht) sind dieselbe Aussage, der Achsen-Widerspruch löst sich auf. **(iii-a) Drehsinn aus der Monodromie-Chiralität abgeleitet** (lokales Modell w² = u: Faserphase läuft im selben Sinn wie der Umlauf; Gegensinn β = 0,4587 ist falsche Orientierung, kein Zustand) — unter der Vorab-Annahme „Spiegelrichtung = Faserphase“. **P7 Universalität**: β = 2w/(k + τ₀/2π) trifft im m_W-Fenster über w ∈ 1…5, k ∈ 2…30 genau einmal (w = 1, k = 4, β = 0,5494175 = k581 exakt). Von den drei H354-Restsetzungen bleiben nur noch (i-b) Wandeinheit (metrisch, topologie-frei) und die genannte Identifikation offen. Blinder Test gemäß Bilanz: die Monodromie sagt einen transversalen Phasensprung π voraus; Abgleich gegen Port-Phasen (p₊ = 0,7681) bzw. τ-Diffusion/Oktant-Phasen als erste „zweite, nicht benutzte Größe“ vorgesehen.
- **k778 (sympy, exakt, nicht blind)**: Der transversale π-Sprung ist jetzt eine exakte, räumlich sauber formulierte Vorhersage — **die erste echte Prüfvorhersage der Topologie-Spur**. Raumtrennung (Korrektur des ersten Entwurfs, dokumentiert): B± der Dephasierungs-Notiz sind Paarzustände (CC ± AA)/√2; die Monodromie wirkt im Paarraum als Austausch CC ↔ AA und hat B± als Eigenvektoren mit Eigenwerten +1/−1 = diag(+1, −1), relative Phase π (P8, exakt). Im Strangraum liegen Φ± = (C ± A)/√2 exakt auf b_S (P9); der Port-Weight p₊ = (1 + b_C)/2 ist allgemein invariant, da b_C(σ_x ψ) = ψ†σ_x³ψ = ψ†σ_xψ (P10) — **der in k777 vorgeschlagene Abgleich gegen Port-Phasen (p₊ = 0,7681) entfällt damit als Testgröße**; auch die Paaroperator-Notiz (nur Wahrscheinlichkeiten/Dämpfungsfaktoren) ist π-blind. Der Vorzeichenwechsel lebt ausschließlich in der B−-Amplitude (Kohärenz αβ ↦ −αβ, Besetzungen invariant bzw. paarweise vertauscht, P11) — testbar nur interferometrisch: Wand-Arm gegen wandfreien Arm, Rekombination, Projektion auf B± (destruktiv in B−, konstruktiv in B+). Blinder Test für v5-r48 als Qiskit-Schaltung (zwei Blätter + Wand-Gate, Vorhersage vor dem Lauf), qiskit 2.6.2 installiert. Vorab-Annahmen I1 (Blatt = Sektor-Konfiguration) und I2 (Monodromie = Austausch, nicht Einzelblatt-Phase; Alternative durch k776 P2 ausgeschlossen) im Skriptkopf. k778 in der Wolfram-Nachhol-Liste ergänzt.
- **k779 (qiskit 2.6.2, exakt, blind im Sinne der Vorab-Prognosen)**: Blinder Test als Interferometer-Schaltung — Paar-Register (CC/AA) + Weg-Qubit (wandfrei/Wand), Wand-Gate = kontrollierte Monodromie (= X auf dem Paar-Qubit, k778 P8), H-Rekombination, Port-Auslese in der B±-Basis. Alle sechs Vorab-Prognosen exakt bestätigt: V1 B+ → wandfreier Port trägt B+; V2 B− → Wand-Port trägt B− (destruktive Interferenz am wandfreien Ausgang); V3 CC-Eingang → Wege je ½ mit perfekter Korrelation wandfrei↔B+, Wand↔B− — das Interferometer trennt die Paar-Superpositionen nur wegen des π auf B−; V4 Nullmodell (Wand = Identität) → alles am wandfreien Port, unterscheidbar (der Test kann fallen); V5 ohne Rekombination sind Weg-Wahrscheinlichkeiten π-blind (k778 P11 in der Simulation); V6 in der rohen CC/AA-Basis ist jeder besetzte Port bedingt gleichmischig — die dephasierende HC-Messung sieht nichts, die Information lebt allein in der B±-Kohärenz. **Ehrliche Einordnung: Zweitimplementierung + konkrete Messvorschrift (Ports, Auslese-Basis, Nullmodell), kein physikalisches Experiment** — die Vorhersage bleibt physikalisch offen bis zu einem realen interferometrischen Paarkanal mit Wand-Durchgang in einem Arm.
- **k780 (sympy, exakt über ℤ, nicht blind)**: Hopf-Band-Fall nachgerechnet — README Prüfschritt 3 von „Kandidat" zu „nachgerechnet". P1: Die (1,1)-Kurve auf dem Kern-Randtorus (H352/k579) verschlingt den Kern exakt einmal (Schnittform auf H₁(∂T)) — Kern + Lichtlinie bilden exakt einen Hopf-Link. P2: Maschinenkontrolle det(V + Vᵀ) = Ordnung von H₁(Σ) an Unknoten (→ 0, Σ = S³) und Kleeblatt (→ 3, Σ = L(3,1)). P3: Hopf-Link (Hülsenannulus V = [±1]) → H₁(Σ) = ℤ/2 → **L(2,1) = RP³ = SO(3), der Frame-Raum über der Kugel**. P4: Unlink-Kontrolle → H₁ = ℤ (S² × S¹) — endlich vs. unendlich getrennt, die Verschlingung 1 erzeugt die Torsion. **Grenze:** Die Rechnung entscheidet nicht, OB die Lichtlinie verzweigt — im jetzigen Ansatz (k776, nur der Ring verzweigt) bleibt Σ = S³; die Variante „Lichtlinie trägt Monodromie" wird vom k779-π-Sprung-Test entschieden (Phasensprung an der Lichtlinie gemessen ⇒ RP³-Variante). Kramers-Grenze unverändert.
- **k781 (sympy, exakt, nicht blind)**: Lift der Lichtlinie auf die doppelte Überlagerung — die Vorab-Annahme „Spiegelrichtung = Faserphase" (k777) präzisiert. P1: Da die Lichtlinie den Verzweigungskring ungerade oft schneidet (lk = 1, k780 P1), liftet sie nach dem ℤ₂-Kriterium als **ein** Kreis doppelter Länge, und die Monodromie wirkt als **Halbverschiebung** (Blattwechsel nach der halben Länge), nicht als Austausch zweier Kopien (Kontrolle: lk = 0 → zwei Kreise). P2: Phasenbilanz exakt — π nach einer Basisrunde (e^{iπ} = −1, genau die k778-B−-Eigenphase), 2π ≡ 0 nach zwei (Monodromie² = 1). P3: Auf dem Blatt verdoppelt sich die Schließbedingung (2·K·L ≡ 2·τ₀ mod 2π ⇔ K·L ≡ τ₀ mod π) — der Monodromie-π addiert sich in keiner Form, die k581-Schließung (β = 0,5494175) bleibt unberührt. P4: π ≢ τ₀ (mod 2π) (τ₀ = −2,2605713) — die Trennung ist zahlmäßig echt. **Folge:** Die Annahme betrifft nur den absoluten Kräuselanteil (Restsetzung ii, K-Ansatz); der Monodromie-π lebt relativ (Blattwechsel) — erklärt zugleich, warum der Einzelblatt-Port den π-Sprung nicht sieht (k778 P10/P11); π-Sprung-Test (k779, relativ) und Kräuselung (K = 2, absolut) sind unabhängige Prüfaufträge.
- Nächste Schritte: (1) Rest von Schritt 1: die (nun präzisierte) Identifikation „Spiegelrichtung = Faserphase" im absoluten Anteil (= Restsetzung ii, K-Ansatz); (i-b) Wandeinheit ist seit k784 teilweise getragen (Lesart A = Muster schließt in vollen Perioden ohne Blattwechsel; Lesart A selbst und ihre Wolfram-Gegenprobe bleiben offen) — der blinde topologische Test auf β_sym ist als Messvorschrift spezifiziert (k779) und wartet auf einen realen interferometrischen Paarkanal; Port-Phasen und Wahrscheinlichkeitsmessungen sind ausgeschlossen; die k779-Probe entscheidet zugleich zwischen S³- und RP³-Variante (k780); (4) keine j-Auswahl behaupten.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r48; nächste freie Nummern ab H539, k782, Punkt 95.

## 09.12.2026 · Aufbau der Stelle (k771–k773) · Claude-Thread „OP1: Verhältnis-Herkunft und Stelle aufbauen“

- **Stelle zwischen den Sektoren aufgebaut und verworfen** (Minimalkonstruktion: M-/T-Modus mit Bestands-Kinematik ω_M = cosh 2η, ω_T = 1, Vermittler k185 mit ω_V² = 2m² sinh 2η, Kopplung ε), Ordner `notes/research/op_stelle_aufbau_2026_12_09/`. Keine H-Nummer.
- Dreifaches Negativergebnis: k771 — kein Extremum der Kopplungsenergie in η (strukturell: dK/dη positiv semidefinit, E streng monoton); k772 — Resonanzstellen des Vermittlers treffen η_target nur bei m = 1,0510 ω_T (nächster vorab festgelegter Wert ln 3, Abstand 4,6 %; Nebenbefund: Resonanz mit M bei m = ω_T liefert exakt γ_L = √2); k773 — freie Energie bei endlicher Besetzung ebenfalls ohne innere Extremstelle in der ganzen τ–ε-Wolke.
- Befund: Die Klasse „Moden-Tripel mit konstanter Kopplung“ erzeugt kein Gleichgewicht in η; die Stelle braucht eine zweite, gegenläufig η-abhängige Größe. Kandidaten: laufende Kopplung ε(η) aus dem Kondensat (I4), feste Besetzung statt thermischer Wolke, Wand u² = 0 als Ort statt Moden-Tripel. I1 unberührt.
- **k774 (Umkehrfrage)**: Anforderungsprofil quantitativ — ε muss mit η wachsen (nötige Steigung am Zielwert 0,70–1,68; ε = 2 liegt exakt jenseits der H74-Grenze, ungesuchte Konsistenzprobe). Keine der vorab festgelegten Familien ε = c·sinh 2η / c·cosh 2η / c·cosh² 2η legt ein Minimum auf η_target; nur F2 mit Vermittler hat überhaupt Minima (c ≈ 0,5–0,75, Minimum bei η ≈ 0,97–1,94, nächstliegend 0,968 bei c = 0,7472 ≈ ¾). Verschärftes Profil: die zweite η-abhängige Größe darf keine skalierte Kopie der Bestands-Skalen sein; Kandidaten: Besetzung der V-Moden, Wandbedingung statt Kopplungsstärke.
- **k775/k775b (Besetzung) — Klasse geschlossen**: N_V feste Quanta im Vermittler erzeugen kein inneres Minimum — analytisch, denn E_int (k771, monoton wachsend) plus N_V·ω_V (monoton wachsend) ist eine Summe monoton wachsender Terme; Gegenprobe k775b in sympy/mpmath (30 Stellen) bestätigt beide Monotonien unabhängig (Abweichung von der Wolfram-Vorgabe vermerkt: Engine auf dieser Maschine nicht aktiviert, nachzuholen). **Abschlussurteil**: Die Oszillator-Klasse „Moden-Tripel mit Bestands-Kinematik + beliebiger Kopplung/Wolke/Besetzung" ist mit k771–k775 fünffach widerlegt — kein Verfahren dieser Klasse kann η festlegen. Scharfe Alternative: (α) die ω(η)-Kinematik selbst ist die Setzung (es fehlt eine Größe, die mit η fällt); (β) die Wand u² = 0 als Bedingung statt Moden-Tripel.
- **Wolfram-Nachholpflicht** (Wunsch des Autors, 09.12.2026): Alle Rechnungen k771–k775 warten auf die vorgesehene Wolfram-Gegenprobe (AGENTS.md); Ersatzweise lief k775b in sympy/mpmath. Nachhol-Liste mit Prüfumfang, Wolfram-Fallstricken und Priorität: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`. Container ist gezogen, Aktivierung durch den Autor ausstehend. Erst nach vollständiger Gegenprobe das Urteil über die Oszillator-Klasse als endgültig behandeln.
- Alle Rechnungen nicht blind (η_target = 0,6175 bekannt), vorab festgelegte ε-/τ-/m-Listen in den Skriptköpfen. Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r48; nächste freie Nummern ab H539, k776, Punkt 95 (k771–k775 = Stelle-Aufbau, gegen main prüfen).

## 09.12.2026 · Runde v5-r47 (Punkte 90–94, H538) · Claude-Thread „Runde v5-r47 einbauen“

- **Runde v5-r47** eingebaut: Schicht `sec:v5-r47-taktzeiten-rueckwirkung` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r47.1 H538 / Punkt 90, .2 Punkt 93, .3 Punkt 91, .4 Punkt 92, .5 Punkt 94), Ordner `notes/research/v5_r47_taktzeiten_rueckwirkung/`, Eintrag `layer-v5-r47-taktzeiten-rueckwirkung` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r48), Wiki, Preprint und OOTF.
- Befund in einem Satz: Die Rückwirkung a³ = λJ/t hält J auf frischer Saat 538 in 0 von 148 Läufen bis t = 64 (H538, trägt, blind in Saat, Zeit und Normierungen); der Lauf legt λ nicht fest, H und w_eff hängen exakt nicht von λ ab, gehalten wird in c ∈ [¼, c*] mit c* Median 129, L1 nur als stetiger Anschluss, die 81 % des gemeinsamen λ sind Steifheit und Schwellenstarts (Punkt 93); die Übertragung des Startvorzeichens über zwei Takte zerfällt exakt in X_aa, X_bb und Kreuzterm, die Startauswahl legt φ exakt in den dritten Quadranten, die Takt-Strecke macht X₂ < 0 für jeden zulässigen Start (Punkt 91); t₁ = ½ + arccos(−¼) und s₀ = 1,3181 sind im reinen S-Modell exakt, mit C läuft t₁ über φ von 2,24 bis 2,58 und s₀ je Bahn 1,49–1,67 (Punkt 92); g(t) ist in erster Ordnung geschlossen (Ci/Si, drei Kommutatoren), die Phase wirkt nur über Im g, t₁(φ) mit zweiter Ordnung auf 0,0035 genau, s im Median getragen (Punkt 94).
- H538 und Punkt 93 vom Tunnel-Thread (Vorab 93b79e26), Punkte 91, 92 und 94 vom Frame-Thread; Nummern gegen main geprüft (H539, k771, Punkt 95 frei). Nebenbefund Punkt 93: die Phasenprobe zeigt einen Phaseneffekt bei gleichem J(t₀); die Nachproben (Codex-PR #897) kehren ihre Schwellenintervalle unter regulärer Neu-Parametrisierung um (numerisch nicht belastbar, Diskrepanz im Löser ungeklärt), unter der ursprünglichen Startauswahl bleibt der Phaseneffekt über zusammenhängende zulässige Abschnitte (±10°) erhalten.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r48; nächste freie Nummern ab H539, k771, Punkt 95 (gegen main und offene Zweige prüfen).
- Artikel-Stand: Preprint (0.11.0, Entwurf danach) und OOTF (1.8.0, Entwurf danach) auf v5-r47 nachgezogen (Absatz beim OP5-Lauf, Anhang „Nächste Fassung“, Stand-Zeilen, Bibitem layerv5r47). Keine neue Version, keine DOI geändert.

## 08.12.2026 · Punkt 93 (λ aus dem Lauf) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- Erkundung Punkt 93 (Marc Karte „λ aus dem Lauf bestimmen“), Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/lambda_aus_lauf/`. Keine H-/k-Nummer.
- Exakt: H, w frei von λ; L1 = stetige Kopplung bei t₀; H-Anschluss nur Datenbedingung (2 %). Numerisch: hält für c = ¼–64, obere Schwelle c* Median 129 (99–196), unabhängig von J(½); unter ¼ zu steif. H538-81 % = Rechenzeit + zwei Starts an der Schwelle.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste frei H539, k771, Punkt 95 (94 = Frame-Thread, PR #893). H538 und Punkte 90–94 in keiner Runde (nächste v5-r47).

## 08.12.2026 · Punkt 94 (g(t) in erster Ordnung in C) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- Erkundung Punkt 94, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/g_erste_ordnung/`. Keine H-/k-Nummer.
- Befund: g₁ geschlossen (Ci/Si, Wolfram), Re g = reines S, φ wirkt nur über Im g; t₁ auf 0,015 (erste) bzw. 0,0035 (zweite Ordnung); s nur im Median.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste freie Nummern ab H539, k771, Punkt 95 (H538/Punkt 90 und Punkt 93 Tunnel-Thread; gegen main prüfen). Nächste Runde v5-r47.

## 08.12.2026 · H538 (Rückwirkung blind) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **H538** (k770, Vorab 93b79e26, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/rueckwirkung_blind_h538/`, Punkt 90): trägt. Saat 538 (148): J = 0 in 0 Läufen mit c = 1 bis 64, c = ½ und 2 bis 32 (ohne Rückwirkung 148 von 148, Median 2,40). Rechenzeit-Grenze 300 s je Lauf, kein Abbruch.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste freie Nummern H539, k771, Punkt 91 (Frame-Thread informiert). H538/Punkt 90 in keiner Runde (nächste Runde v5-r47).

## 08.12.2026 · Punkt 92 (Lage von t₁ und s) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- Erkundung Punkt 92, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/lage_t1_s/`. Keine H-/k-Nummer.
- Befund: t₁ = ½ + arccos(−¼) exakt im reinen S-Modell; C verschiebt mit φ (2,24–2,58, numerisch); s folgt aus t₁ und Bahn. Offen: g(t) geschlossen.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste freie Nummern ab H539, k771, Punkt 93 (gegen main prüfen). Nächste Runde v5-r47.

## 08.12.2026 · Punkt 91 (Übertragung über zwei Takte) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- Erkundung Punkt 91, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/uebertragung/` (k_uebertrag.py, _c.py, _b.wl mit Ausgaben, README). Keine H-/k-Nummer.
- Befund: X₂ zerfällt bei festen Takt-Zeiten exakt in X_aa-, X_bb- und Kreuzterm; Startauswahl legt φ exakt in den dritten Quadranten; an den Trefferzeiten X_aa ≈ −0,031, arg κ ≈ −0,18π (numerisch, B-unabhängig) ⇒ X₂ < 0 für jeden zulässigen Start. Offen: Lage der Nullstellen t₁, s.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste freie Nummern ab H539, k771, Punkt 92 (H538/k770/Punkt 90 Tunnel-Thread; gegen main prüfen). Nächste Runde v5-r47.

## 08.12.2026 · Runde v5-r46 (Punkte 81–89, H537) · Claude-Thread „Runde v5-r46 einbauen“

- **Runde v5-r46** eingebaut: Schicht `sec:v5-r46-kick-direction-cross-term` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r46.1 Punkt 81, .2 Punkt 82, .3 Punkt 83, .4 Punkt 84, .5 Punkt 85, .6 Punkt 86, .7 Punkt 87, .8 Punkt 88, .9 H537 / Punkt 89), Ordner `notes/research/v5_r46_takt_richtung_kreuzterm/`, Eintrag `layer-v5-r46-kick-direction-cross-term` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r47), Wiki, Preprint und OOTF.
- Befund in einem Satz: Die Wahlregel aus H534 ist ein Gewichtsvergleich (ΔJ = τ_k (w₀ − w_k)/4, Punkt 81); „größtes m“ ist die Maximin-Regel (Punkt 82); die Familien der Muster hängen an drei Bahnen der Startpaare (Punkt 83); die Rückwirkung a³ = J/t hält J ohne Takt (Punkt 84, Ansatz gesetzt); Takt 2 als W_B⁻¹ bringt den Kegel nach zwei Takten in 87 % und wirkt nur über das Vorzeichen des Kreuzterms X (Punkt 85), X < 0 kommt aus der Startphase und aus Bahn und Takt-Zeiten (Punkte 86–88); die Richtung ist aus Startphase und Bahn vorhersagbar (H537, trägt teilweise, K1 74,2 % gegen 75 %). Regel, Δ, Erzeuger, Richtung gesetzt.
- Punkte 82 und 84 vom Tunnel-Thread (PR #882), Punkte 81 und 83 vom Frame-Thread.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r47; nächste freie Nummern ab H538, k770 (gegen main und offene Zweige prüfen).
- Artikel-Stand: Preprint (0.11.0, Entwurf danach) und OOTF (1.8.0, Entwurf danach) auf v5-r46 nachgezogen. Keine neue Version, keine DOI geändert.

## 08.12.2026 · Punkt 84 (Rückwirkung a³ = J/t) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **Punkt 84** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/rueckwirkung_a3/`): C/t³ → C t/(λ J), λ = t₀⁴/J(t₀); Saat 536: J erreicht 0 in 0 von 105 Läufen bis t = 32 (ohne Rückwirkung 105 von 105), Wolfram-Treffer bis t = 6 bestätigt. λ = 1 zu steif, offen. Zeno-artige Lesart, nicht bewiesen.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben (nächste frei H538, k770). Punkte 81–89 in keiner Runde (nächste Runde v5-r46).

## 08.12.2026 · Punkt 82 (warum „größtes m“) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **Punkt 82** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/warum_m/`): m = min_t J(t) unter S exakt, R_m′ = Maximin; Wahl nach m deckt sich zu 62 % (erster Takt 82 %) mit „kleinste Amplitude“, die gleich gut hält; „größtes a“ 24 %, „größtes J“ 3,5 %. Kein Prinzip des Laufs wählt m.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben (nächste frei H537, k769). Punkte 81 (Frame-Thread) und 82 in keiner Runde (nächste Runde v5-r46).

## 08.12.2026 · H537 / Punkt 89 (Richtung des zweiten Takts) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **H537** (k769, Vorab ba25c93, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/kegel_richtung_h537/`, Punkt 89): **trägt teilweise** (2/3). R_dir (zweiter Takt als W⁻¹ bei Startphase Re(u_B*u₈) < 0, kein CD-Paar, gleiches k) auf Saat 541: Kegel nach Takt 2 74,2 % (K1 < 75 %), J hält 100 % (K2), Richtung 100 % / 77 % (K3). Nebenbefund Saat 542 alle erfüllt (85,7 %). Wolfram-Gegenprobe stimmt. PR #887 (Punkt 88) gemergt (8c698c1).
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Vergeben: H537, k769, Punkt 89 (Tunnel-Thread informiert). Nächste frei H538, k770. Punkte 81, 83, 85–89 in keiner Runde (nächste Runde v5-r46).

## 08.12.2026 · Punkt 88 (Rest von X) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 88** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/rest_x/`): bei gespiegelter Phase hebt sich Spalte 2 fast auf (+0,003), Spalte 1 (e_A) entscheidet (−0,016/−0,017 für S = ±1, CD +0,007); Spalten laufen getrennt, Kopplung nur über Takt-Zeiten; Vorzeichen hängt an t₁, s (numerisch); Mittel über Drehwinkel −227/13500 bzw. −193/13500 (Wolfram exakt). PR #886 (Punkt 87) gemergt (f6db621).
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben. Punkte 81, 83, 85–88 in keiner Runde (nächste Runde v5-r46).

## 08.12.2026 · Punkt 87 (Gegenprobe Startphase) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 87** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/gegenprobe_phase/`): cos φ → −cos φ (und φ → φ + π) ⇒ H > 0 nie, erster Takt t ≈ 1,0; Hauptterm von X kehrt um (+0,035), Rest überwiegt, X < 0 in S = ±1 bleibt (100 %), CD 79 % positiv; Regel wechselt am 2. Takt meist k und trifft den Kegel nach 2 Takten in 76 % (W⁻¹ 8–19 %). PR #885 (Punkt 86) gemergt (1dda731).
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben. Punkte 81, 83, 85–87 in keiner Runde (nächste Runde v5-r46).

## 08.12.2026 · Punkt 86 (Vorzeichen von X) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 86** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/kreuzterm_x/`): X = 4Re⟨P, C̄Q⟩, Hauptterm −(7/15)Re(P₀*Q₈) über C̄[0,8] = −7/60 (Wolfram exakt); Startauswahl H > 0 ⇔ J′ = −Re(u_B*u₈)/(2√15) > 0 ⇒ cos φ < 0 (exakt, alle 49 Paare); Vorzeichen läuft über zwei Takte bis X durch (99–100 %, numerisch). Punkt 84 = Tunnel-Thread.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben. Punkte 81, 83, 85, 86 in keiner Runde (nächste Runde v5-r46).

## 08.12.2026 · Punkt 85 (Hin- und Rückdrehung) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 85** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/hin_rueck/`): Takt 2 als W_B⁻¹ statt W_B ⇒ 87 % nach 2 Takten im Kegel (Bahnen S = ±1 fast alle, CD-Paare nie); exakt W_B⁻¹ = W_B·H_S, m ändert sich nur über Kreuzterm X (Wolfram); X < 0 in 99–100 % (numerisch). Punkte 82, 84 = Tunnel-Thread.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben. Punkte 81, 83, 85 in keiner Runde (nächste Runde v5-r46).

## 08.12.2026 · Punkt 83 (Familie nach S[A,B]) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 83** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/familie_sab/`): 21 Symmetrien von S, C (7:3) machen den Lauf äquivariant (exakt, Wolfram; 40/42 numerisch, Rest Gleichstände). Startpaare in 3 Bahnen: S[A,B] = −1 (21), CD-Paare (7), S[A,B] = +1 (21). K kehrt zurück 91 / 15 / 1 %. Gegenversuch: nur ein Takt als W_B⁻¹ ⇒ Takte heben sich auf, Lauf endet nach 2–3 Takten. Punkt 82 = Tunnel-Thread.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben. Punkte 81, 83 in keiner Runde (nächste Runde v5-r46).

## 08.12.2026 · Punkt 81 (Muster der Wahlregel) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 81** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/wahl_muster/`): ΔJ = τ_k (w₀ − w_k)/4 am Takt exakt (Wolfram), Wahlregel aus H534 = Gewichtsvergleich (1839/1845, Rest Gleichstände). Reines S-Modell ab Takt 1 gibt dieselben Muster (96 %). Takt 1 und 2 drehen die Start-Sonde B (125/126). Familien nach S[A, B]: −1 KKOKOU/KKKOOK (K kehrt zurück), +1 KKU/KKOUO; θ ordnet innerhalb (numerisch).
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben (nächste frei H537, k769). Punkt 81 in keiner Runde (nächste Runde v5-r46).

## 07.12.2026 · Runde v5-r45 (Punkte 76–80, H535, H536) · Claude-Thread „Runde v5-r45 einbauen“

- **Runde v5-r45** eingebaut: Schicht `sec:v5-r45-cone-targeted-kick` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r45.1 Punkt 76, v5-r45.2 Punkt 77, v5-r45.3 Punkt 78, v5-r45.4 H535 / Punkt 79, v5-r45.5 H536 / Punkt 80), Ordner `notes/research/v5_r45_kegel_gezielter_takt/`, Eintrag `layer-v5-r45-cone-targeted-kick` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r46), Wiki, Preprint und OOTF.
- Befund in einem Satz: Kein Coleman-Bounce im Kern-Paar (Punkt 76, exakt, Λ Eingabe); die Stufe bei 6,78 folgt auch mit C/t³ aus der führenden Ordnung (Punkt 77); der Sprung auf etwa 80 % im Kegel m > 0 nach Takt 6 ist das Ende der zwei häufigsten Takt-Muster der Regel aus H534, nicht hergeleitet (Punkt 78, numerisch); eine auf m gezielte Drehung trifft den Kegel an der ersten Nullstelle von J in 58,9 %, die Regel „größtes m“ hält 65 % (W₈-Abbrüche), nachträglich „größtes m unter helfenden Drehungen“ 100 % im Median 1 Takt (H535, trägt teilweise); diese Regel auf frischer Saat 105 von 105, Median 2 Takte (H536, trägt). Regel, Δ und Erzeuger gesetzt.
- **Punkt 78** (Frame-Thread, PR #879 gemergt, 1becdca): Ordner `takt6_sprung/`; Überschrift jetzt „auf ≈ 80 % springt (Saat 534: 82 %)“, wie im Rundentext.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r46; nächste freie Nummern ab H537, k769 (gegen main und offene Zweige prüfen).
- Artikel-Stand: Preprint (0.11.0, Entwurf danach) und OOTF (1.8.0, Entwurf danach) auf v5-r45 nachgezogen. Keine neue Version, keine DOI geändert.

## 07.12.2026 · Punkt 78 (Sprung nach Takt 6) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 78** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/takt6_sprung/`): Der Sprung des Anteils im Kegel m > 0 auf ≈ 80 % nach Takt 6 ist echt (sechs Saaten, 774 Läufe). Er ist das Ende der zwei häufigsten Takt-Muster der Wahlregel aus H534 (KKOKOU, KKKOOK). Takt 3–6 kommen als Schwall in einer Senke von J und bauen m auf; die Phase allein erklärt es nicht. Numerisch, Einzelzustand in Wolfram geprüft.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben. Punkt 78 in keiner Runde (nächste Runde v5-r45). Punkte 79/80 und H535/H536 gehören dem Tunnel-Thread (PR #878).

## 07.12.2026 · Punkt 77 (C/t³ im Kreuzterm) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 77** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/kreuzterm_c/`): Die erste Ordnung in C/t³ ist geschlossen (Ci/Si, Wolfram). Ab dem ersten Takt ändert C die t₀ nur um 0,003, mit erster Ordnung bleibt 1e-4. Die Stufe 6,78 folgt aus der führenden Ordnung (99,9 %). C wirkt vor dem ersten Takt: Das reine Modell trifft 92 %, mit erster Ordnung 98 %.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben (nächste frei H535, k767). Punkt 77 steht in keiner Runde (nächste Runde v5-r45).

## 07.12.2026 · H536 (R_m′ blind) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **H536** (k768, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/rm_strich_blind_h536/`, Punkt 80): trägt. Saat 536 (105): R_m′ 100 % bis 32, Median 2 Takte, ein Takt 48,6 %; zufällige helfende Drehung Median 4, R* 5; Saat 537 Median 1.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Punkte 76, 77, 79, 80 sowie H535, H536 in keiner Runde (nächste Runde v5-r45; Punkt 78 Frame-Thread). Nächste freie Nummern ab H537, k769 (gegen main und offene Zweige prüfen).

## 07.12.2026 · H535 (Kegel m > 0 gezielt) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **H535** (k767, Vorab 42ed3a91, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/kegel_gezielt_h535/`, Punkt 79): trägt teilweise. Saat 535: an der ersten Nullstelle trifft ein W_k den Kegel m > 0 in 58,9 % (freier Winkel 90 %); R_m hält 65 % bis 32, Median 1 Takt (R* 100 %, 5 Takte); nachträglich R_m′ (nur helfende Drehungen) 100 %, Median 1 Takt.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Punkte 76, 77 und 79 und H535 in keiner Runde (nächste Runde v5-r45). Nächste freie Nummern ab H536, k768 (gegen main und offene Zweige prüfen).

## 07.12.2026 · Punkt 76 (Coleman-Bounce) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **Punkt 76** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/coleman_bounce/`, Marc Karte „Coleman-Bounce rechnen“): kein Bounce im Kern-Paar (linear, hermitesch, d⟨H⟩/dτ = −2 Var H), kein falsches Vakuum, euklidischer e₈-Anteil sinh/√cosh ohne e^(−B), keine Zahl für Λ (nur Λ_eff·t² = 1/3, Datenwahl). Keine H-Nummer vergeben (nicht blind).
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Punkt 76 in keiner Runde (nächste Runde v5-r45). Nächste freie Nummern ab H535, k767.

## 07.12.2026 · Runde v5-r44 (H530–H534, Punkte 69–75) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **Runde v5-r44** eingebaut: Schicht `sec:v5-r44-choice-rule-time-arrow` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r44.1 H530 / Punkt 68, v5-r44.2 Punkt 69, v5-r44.3 Punkt 70, v5-r44.4 H531, v5-r44.5 H532, v5-r44.6 H533, v5-r44.7 H534, v5-r44.8 Punkt 75), Ordner `notes/research/v5_r44_wahlregel_zeitpfeil/`, Eintrag `layer-v5-r44-choice-rule-time-arrow` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r45), Wiki.
- Befund in einem Satz: Ein Takt hält den Zeitpfeil im OP5-Sonden-Lauf nur, wenn er gewählt wird (H531, 57,3 % bis 8, trägt) oder an die Nullstellen von J gebunden ist und beide Hälften wählbar sind (H534, 126 von 126 bis 32, trägt); fester Takt mit festem k nur bei J = 0 (H532, 20–28 %) und lokale Regel bei festem Takt (H533, 0 %) halten ihn nicht (beide widerlegt); der Weg zu e₈ wird bei gesetzter Wahlregel erst gewählt, wenn die besseren gewöhnlichen Wege gesperrt sind, W₈ ist ein mittlerer Weg, kein WKB-Gesetz (H530, trägt nach Vorab-Regel mit Einschränkungen); Punkt 69 (Kanäle d₊/d₋ exakt, Einzeltakt-Fenster numerisch) und Punkt 70 (Gleichrichter bei S_B = −1, führende Ordnung exakt) und Punkt 75 (Pfeil hält von selbst genau im Kegel m > 0, exakt; Regel aus H534 erreicht ihn nach im Median 5 Takten) sind Erkundungen. Wahlregel, Δ, Erzeuger gesetzt, „die Natur wählt so“ Lesart.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r45; nächste freie Nummern ab H535, k767 (gegen main und offene Zweige prüfen). Hinweis: `k_kern_kipp_out.txt` (Punkt 70) lag zuerst in `takt_wk_op5_h529/`, seit PR #875 in `kern_kipp/`; H532 nennt in der Kurzfassung 21–28 %, die Ergebnis-Notiz 24–28 % bis 8 (21–23 % bis 32) für die Wahl aus nur einer Hälfte, in der Runde gilt die Ergebnis-Notiz.
- Artikel-Stand: Preprint (0.11.0, Entwurf danach) und OOTF (1.8.0, Entwurf danach) auf v5-r44 nachgezogen (Absatz beim OP5-Lauf, Anhang „Nächste Fassung“, Stand-Zeilen). Keine neue Version, keine DOI geändert.

## 07.12.2026 · Punkt 75 (Warum J hält) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Punkt 75** (Erkundung, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/j_haelt/`): Exakt gilt unter S allein J(t) = a + b cos 2t + c sin 2t; J hält genau dann, wenn m = a − √(b² + c²) > 0 ist. C̄ = (C − ACA)/2 hat die Eigenwerte ±√105/60 und ±√(105/2)/60. Numerisch ist der Takt, der m > 0 setzt, immer der letzte (125/125).
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine H-/k-Nummer vergeben (nächste frei H535, k767). Punkt 75 steht noch in keiner Runde (v5-r44 baut der Tunnel-Thread).

## 07.12.2026 · H534 (Wahl bei J = 0) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **H534** (k766, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/wahl_bei_null_h534/`, Punkt 74): trägt. Mit Saat 534 bleiben 126/126 Läufe bis 32 positiv, wenn an jeder Nullstelle die beste (oder irgendeine helfende) Drehung e₀ → e_k gewählt wird. Mit einer Hälfte sind es 27 %.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. H530 bis H534 und die Punkte 69 bis 75 stehen in keiner Runde (nächste Runde v5-r44). Nächste freie Nummern ab H535, k767.

## 07.12.2026 · H533 (lokale Regel ohne Vorausschau) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **H533** (k765, Vorab f1950b38, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/regel_lokal_h533/`, Punkt 73): widerlegt. Saat 533: R1 „schwerste untere Sonde in den Kern“ 0 % bis 8 (π/2 und π/4); Wahlregel 56/98 %, Zufall 2 %; größter Sprung 37/0 %, größte Steigung 17/0 %.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. H530, Punkt 69, H531, H533 in keiner Runde (nächste Runde v5-r44). H532/k764 vergab der parallele Thread (Punkt 72). H534/k766 vergab ebenfalls der parallele Thread. Nächste freie Nummern ab H535, k767 (gegen main und offene Zweige prüfen).

## 07.12.2026 · H532 (Takt nur bei J = 0) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **H532** (k764, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/takt_nach_regel_h532/`, Punkt 72): widerlegt. Bei Saat 532 hält W_k mit festem k, nur an Nullstellen von J angewandt, 20–28 % der Läufe bis 8 positiv. Nachträglich hält die Wahl des besten k an der Nullstelle 100 % (bis 32), nur mit beiden Hälften.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. H530, H531, H532 und die Punkte 69–72 stehen in keiner Runde (nächste Runde v5-r44). Nächste freie Nummern ab H533, k765.

## 07.12.2026 · H531 (Wahlregel als Zeitpfeil) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **H531** (k763, Vorab 7f2d8c9, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/wahlregel_pfeil_h531/`, Punkt 71): trägt. Saat 531: Wahlregel 57,3 % bis 8 (Zufall 2,4 %), Δ = π/4 97,7 %, bis 16 gleicher Anteil; nur W₉…W₁₅ 100 %; T-Lesart 45 % gegen 0,6 %.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. H530, Punkt 69, H531 in keiner Runde (nächste Runde v5-r44). Nächste freie Nummern ab H532, k764.

## 07.12.2026 · Punkt 69 (Teildrehung um 45°) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **Punkt 69** (Erkundung ohne Vorab-Notiz, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/teildrehung_45/`): exakt d₊ = (e₈ − e₀)/√2 koppelt in S nur oben, d₋ = (e₈ + e₀)/√2 nur unten, R₈(π/4) dreht e₈, e₀ in diese Kanäle (Wolfram). Numerisch: Einzeltakt R₈(α) hält J bis 8 für α ≈ 0,14π–0,33π (bis 72 %), wiederholt nicht; Kanal-Lage allein erklärt das Fenster nicht.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Keine neue H-/k-Nummer vergeben (nächste frei H531, k763). H530 und Punkt 69 in keiner Runde (nächste Runde v5-r44).

## 07.12.2026 · H530 (Weg zu e₈ als Tunnelweg) · Claude-Thread „e8-Weg als Tunnelweg prüfen“

- **H530** (k762, Vorab d4cd17e, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/tunnel_e8_h530/`, Punkt 68): trägt nach Vorab-Regel, mit Einschränkungen. Mit gesetzter Wahlregel (größtes J am nächsten Takt, Δ = π/2) wird W₈ bei allen offenen Wegen nie gewählt, mit 7/11/13/14 gesperrten in 11/34/72/100 %; W₈ ist Rang 5–11 von 16 (mittlerer Weg); kein WKB-Gesetz; stetig läuft e₈ immer mit. Nachträglich: Wahlregel hält J in 59 % bis 8; Teildrehung R₈(α ≈ π/4) allein bis 71 %. Fehler im Hauptskript (Nebenregel nicht übergeben) in k762d berichtigt.
- Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. H530 in keiner Runde (nächste Runde v5-r44). Nächste freie Nummern ab H531, k763 (gegen main und offene Zweige prüfen).
- Artikel-Stand unverändert; H530 kommt mit der nächsten Runde in die Artikel.

## 07.12.2026 · Runde v5-r41 (H529, Punkte 64–66) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Runde v5-r41** eingebaut: Schicht `sec:v5-r41-zero-divisor-clock-symmetry` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r41.1 H529 / Punkt 64, v5-r41.2 Punkt 65, v5-r41.3 Punkt 66), Ordner `notes/research/v5_r41_nullteiler_takt_symmetrie/`, Eintrag `layer-v5-r41-zero-divisor-clock-symmetry` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r42), Wiki.
- Befund in einem Satz: Das Nullteiler-Wort W_k als diskreter Takt (Δ = π/2 gesetzt) verlängert den OP5-Sonden-Lauf (Median t₀ 2,40 → 4,07–4,26, k = 13 6,76), hält J aber in keinem Lauf bis t = 8 positiv (H529, trägt teilweise; nachträglich hält ein einzelner früher Takt J in 11–14 %). Die zwei Stufen der t₀ folgen der Regel S[e_k, e_B] = −1 und A ≠ e_(k−8) (315 von 317; k = 13 Stichprobeneffekt; Punkt 65, Erkundung). Die Zeitmatrix S hat 21 Automorphismen (7:3 in GL(3,2)), Stabilisator ℤ₃, Bahnen = Vorzeichen-Klassen, k fällt heraus (Punkt 66, exakt; Auswahl der Klasse nur numerisch).
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r42; nächste freie Nummern ab H530, k762 (gegen main und offene Zweige prüfen). Offen: ob ein Takt nach einer Regel (etwa nur bei drohendem J → 0) den Pfeil hält; geschlossene Formel für die Klassen-Auswahl.
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r41 nachgezogen. Keine neue Version, keine DOI geändert.

## 07.12.2026 · H529 (W_k als Takt im OP5-Lauf) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **H529** (k761, Vorab 547c201, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/takt_wk_op5_h529/`, Punkt 64): trägt teilweise. W_k als Takt (Δ = π/2) verlängert den OP5-Sonden-Lauf (Median t₀ 2,40 → 4,1, k = 13 6,8), kein Lauf bis t = 8 positiv; nachträglich hält ein einzelner früher Takt J in 11–14 % bis 8.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. H529 in keiner Runde (nächste Runde v5-r41). Nächste freie Nummern ab H530, k762 (gegen main und offene Zweige prüfen).
- Artikel-Stand unverändert (v5-r40); H529 kommt mit der nächsten Runde in die Artikel.

## 07.12.2026 · Runde v5-r40 (Punkte 60–63) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Runde v5-r40** eingebaut: Schicht `sec:v5-r40-zero-divisor-word-core` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r40.1 Punkt 60, v5-r40.2 Punkt 61, v5-r40.3 Punkt 62, v5-r40.4 Punkt 63, alles Erkundungen ohne Vorab-Notiz, keine H-Nummer), Ordner `notes/research/v5_r40_nullteiler_wort_kern/`, Eintrag `layer-v5-r40-zero-divisor-word-core` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r41), Wiki.
- Befund in einem Satz: Die Mitte des Nullteiler-Wortes ist schon eine Halbdrehung durch die Zeit (−1 auf (e₀, ĉ)), gespiegelte Sechser-Wörter geben W_k für alle k ≠ 8 (Indexregel k ∈ V); W₈ entsteht nicht in gespiegelten Wörtern und nicht bis Länge 8, aber exakt als W₈ = c·W₉·c⁻¹ (Länge 18). **Berichtigung** der Einordnungen in Punkt 61 und 62 (Befunde bleiben): Marcs Regel gilt für alle 15 Einheiten.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r41; nächste freie Nummern ab H529, k761 (gegen main und offene Zweige prüfen; H528 gehört einem anderen Thread). Offen: kürzeste Länge von W₈ (zwischen 9 und 18).
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r40 nachgezogen. Keine neue Version, keine DOI geändert.

## 07.12.2026 · Runde v5-r39 (Punkte 57, 58, H527) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Runde v5-r39** eingebaut: Schicht `sec:v5-r39-zero-divisor-time-rotation` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r39.1 Punkt 57 Erkundung, v5-r39.2 Punkt 58 Erkundung exakt, v5-r39.3 H527 trägt), Ordner `notes/research/v5_r39_nullteiler_zeitdrehung/`, Eintrag `layer-v5-r39-zero-divisor-time-rotation` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r40), Wiki.
- Befund in einem Satz: Die Drehung durch die Zeit mit Quadrat gleich der Zeitumkehr des Umlaufs mit Seitenwechsel ist ein Wort aus sechs Nullteiler-Vierteldrehungen (Länge 6, kürzer nicht); Marcs Regel (Punkt 7) hat damit einen exakten Träger in den Nullteilern, nicht in den Vierteldrehungen der Einheiten.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r40; nächste freie Nummern ab H529, k761 (gegen main und offene Zweige prüfen; H528 gehört einem anderen Thread).
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r39 nachgezogen, die v5-r38-Absätze im Haupttext angepasst (H527 als positiver Befund). Keine neue Version, keine DOI geändert.

## 07.12.2026 · H527 Drehung durch die Zeit aus Nullteilerpaaren · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **H527 (k759, trägt):** W_k = Q_L(ẑ₁)Q_L(ẑ₂)Q_L(ẑ₃)·Q_R(ẑ₃)Q_R(ẑ₂)Q_R(ẑ₁) mit Q = exp((π/2)·) der Nullteiler, für alle k = 9–15, Länge 6 (kürzer nicht); W_k² = H_S = L_k R_k (H524). Vorab 7e783bf, Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/nullteiler_drehung_zeit_h527/`. Vorab-Erwartung „L(ẑ)³ = −L(ẑ)“ war falsch (Frequenzen 0, 1, √2), Wortsuche bis 6 statt 8.
- Erkundung Punkte 57 (ω-Fenster der stetigen Drehung, PR #846) und 58 (Frequenzformel exakt, PR #848) gemergt; Punkt 59 = H527.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Punkte 57–59 und H527 stehen in keiner Runde (nächste Runde v5-r39; H528 vom anderen Thread wartet ebenfalls). Nächste freie Nummern H529, k761 (gegen main und offene Zweige prüfen).
- Artikel-Stand: Preprint und OOTF auf v5-r38.

## 07.12.2026 · H528 Auftauen der S2-Leiter seit dem Urknall · Claude-Thread „Auftauen der Spin-Leiter seit dem Urknall prüfen“

- **H528 (k760, trägt teilweise):** γ_L als Zuwachs an Information je Fläche seit dem Urknall. Antrieb ist das Wachsen des Horizonts (Chern–Simons-Abschnitt bzw. endliche Fläche), nicht die Abkühlung (friert ein). Auftauen nach rund 1 t_P (D1) bzw. spätestens 10⁻³⁶ s (D2) fertig, verträglich mit H323, keine Spur. Nenner von Z1 = „Anfangszustand beim kleinsten Horizont“ (Umbenennung). Ordner `notes/research/hilbert_shift_felder_2026_11_24/auftauen_leiter_h528/`.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP1 offen. H528 steht in keiner Runde (nächste Runde v5-r39). H527 bleibt für den Erkundungs-Thread frei; nächste freie Nummern danach H529, k761 (gegen main und offene Zweige prüfen).
- Artikel-Stand: Preprint und OOTF weiter auf v5-r38; H528 kommt mit der nächsten Runde in die Artikel.

## 07.12.2026 · Runde v5-r38 (H524, Punkt 55, H526) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Runde v5-r38** eingebaut (Karte des Autors 07.12.2026): Schicht `sec:v5-r38-side-switch-time-rotation` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r38.1 H524 widerlegt, v5-r38.2 Punkt 55 Erkundung, v5-r38.3 H526 widerlegt), Ordner `notes/research/v5_r38_seitenwechsel_zeitdrehung/`, Eintrag `layer-v5-r38-side-switch-time-rotation` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r39), Wiki.
- Befund in einem Satz: Die Zeitumkehr des Nullteiler-Umlaufs mit Seitenwechsel ist L_k R_k und keine Hälfte einer Drehung aus Vierteldrehungen; die stetige Drehung verkürzt den OP5-Lauf.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen. Nächste Runde v5-r39; nächste freie Nummern ab H527, k759 (gegen main und offene Zweige prüfen).
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r38 nachgezogen. Keine neue Version, keine DOI geändert.

## 07.12.2026 · Seed-Liste: Wortlaut von Z1 nach H519 · Claude-Thread „Zweite Zählung als Tachyon-Restentropie prüfen“

- Entscheidung des Autors (Karte „T-Regel in Seed-Liste umschreiben“): In `notes/research/Seed_Liste.md` nennt Z1 die Zahl im Nenner von γ_L als eingefrorenen Zustand der S2-Leiter (Restentropie je Fläche, nur Grundstufe j = ½) statt als zweite Zählung (ABCK). Nur Umbenennung, Zahl gleich (6/1/8), keine Zahl ändert sich, Register v5.11.0 unverändert, OP1 offen. Kein neuer Test, keine Runde.
- Nummern (berichtigt): H524, H526, k756, k758 und Runde v5-r38 gehören dem Erkundungs-Thread. Nächste freie Nummern H527, k759, nächste freie Runde v5-r39 (vorher gegen main und offene PRs prüfen).

## 07.12.2026 · Runde v5-r37 (k754, H523, H525) · Claude-Thread „Zweite Zählung als Tachyon-Restentropie prüfen“

- **Runde v5-r37** eingebaut (Auftrag des Autors, 07.12.2026): Schicht `sec:v5-r37-mu-three-quarters-desitter-mass` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r37.1 k754 Zufallscheck, Erkundung, nicht blind, kein Urteil; v5-r37.2 H523 widerlegt; v5-r37.3 H525 widerlegt, nur OP5-Vergleichslauf), Ordner `notes/research/v5_r37_mu_dreiviertel_desitter_masse/` (README, `rounds/v5_r37_round.tex`), Eintrag `layer-v5-r37-mu-three-quarters-desitter-mass` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r38), Wiki (Content-overview, Forschungslinie, Forschungsstand, Inhalt, Offene-Probleme, Pruefbare-Vorhersagen, Vorhersagen-und-Tests, Wiki-Pflege).
- Befund in einem Satz: Der Strang μ ≈ ¾ (H519 Teil B) hat keinen offenen Kandidaten; bei μ = ¾ keine Identität (1,48·10⁻⁴), Zufallscheck entscheidet nicht, weder der Bestand (H523) noch der OP5-Lauf (H525) liefert die Masse; μ bleibt rückwärts bestimmt, das Paar DL/ABCK bleibt Setzung (S2, Z1).
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP1 und OP5 offen. Keine Veröffentlichung, kein DOI.
- Nummern: nächste Runde v5-r38; nächste freie Nummern H526, k758 (H524/k756 hat der Erkundungs-Thread; vorher gegen main prüfen; Stand dieser Runde: weder H524 noch k756 auf main vergeben).
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r37 nachgezogen (kurzer Absatz bei den Lesarten für β bzw. beim Tests-Kapitel, Anhang „Nächste Fassung“). Keine neue Version, keine DOI geändert.

## 07.12.2026 · H525 (Masse am de-Sitter-Augenblick) · Claude-Thread „Zweite Zählung als Tachyon-Restentropie prüfen“

- **H525 (k757), widerlegt.** Auftrag des Autors (Karte nach H523). Ordner `notes/research/hilbert_shift_felder_2026_11_24/masse_desitter_augenblick_h525/` (Vorab vor der Rechnung, Python k757, Wolfram k757b).
- Befund: Im OP5-Drei-Moden-Lauf ist der Materieanteil am de-Sitter-Augenblick exakt null; keine Größe des Laufs gibt den für μ ≈ ¾ nötigen Anteil 0,2887 (Besetzung 1/3, 1/6, J = 1/12, Energieanteil ½); die Zeiten und Kurvenpunkte, an denen er angenommen wird, sind nicht ausgezeichnet (0 Treffer). Nachträglich: am Original E = 4/3 = 3H² (Folge des gewählten Datums). Bilanz des Strangs μ ≈ ¾ in der Ergebnis-Notiz.
- Register unverändert, Seed-Liste gleich (6/1/8), OP1 und OP5 offen. H523 und H525 stehen in keiner Runde. Nächste freie Nummern H526, k758 (H524/k756 hat der Erkundungs-Thread; vorher prüfen).
- Artikel-Stand: kein neuer Befund für Preprint/OOTF (Stand v5-r35 bleibt).

## 07.12.2026 · H524, Punkt 55, H526 (Zeitdrehung) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **H524 (k756), widerlegt.** Karte des Autors nach Runde v5-r36. Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/seitenwechsel_start_h524/` (Vorab 1b7fc24), Punkt 54 in `Aufbau_Erkundung.md`.
- Befund: Der Umlauf mit Seitenwechsel am Start ist exakt L_k R_k (−1 auf e₀, e_k); die Kanten des Kreises (Gruppe der Ordnung 64) enthalten keine Vierteldrehung in der Ebene (e₀, e_k) und keine Quadratwurzel des Umlaufs.
- Punkt 55 (Erkundung): Gruppe aller 30 Vierteldrehungen (Ordnung 2¹⁹) enthält weder die Drehung durch die Zeit W_k noch eine Wurzel des Umlaufs.
- **H526 (k758), widerlegt** (Karte „Stetige Drehung im OP5-Lauf“, Ordner `zeitdrehung_op5_h526/`, Vorab d793a89, Punkt 56): stetige Drehung ω X_k im OP5-Sonden-Lauf verkürzt (Median 2,40 → 1,72 bei ω = 1).
- Register unverändert, Seed-Liste gleich (6/1/8), OP5 offen. H524, H526 und Punkte 54–56 stehen in keiner Runde; v5-r37 baut der Thread „Zweite Zählung als Tachyon-Restentropie prüfen“, eine Runde von hier wäre v5-r38. Nächste freie Nummern ab H527, k759 (gegen main und offene Zweige prüfen).
- Artikel-Stand: kein neuer Befund für Preprint/OOTF nötig (Test ohne Runde; Stand v5-r36 bleibt).

## 07.12.2026 · H523 (μ = ¾ aus dem Bestand?) · Claude-Thread „Zweite Zählung als Tachyon-Restentropie prüfen“

- **H523 (k755), widerlegt.** Auftrag des Autors (Karte nach dem Zufallscheck k754). Ordner `notes/research/hilbert_shift_felder_2026_11_24/mu_dreiviertel_h523/` (Vorab vor der Rechnung, Python k755, Wolfram k755b).
- Befund: Mit vier Massen aus dem Bestand und drei Lesarten (T, T⁴, Fläche) gibt die Selbstkonsistenz-Gleichung für β keinen Fixpunkt im m_W-Fenster (0 von 12; nächster 0,54147, 44σ). μ = ¾ ist in Schwarzschild–de Sitter nicht ausgezeichnet (Horizonte Wurzeln von 2x³ − 6x + 3, keine Extrema). Keine Abbildung Horizonte ↔ Frames im Bestand. Nachträglich: M3 ≡ M2 (r_c = 1/H₀ exakt), T_b/T_c = 2 exakt bei μ = 1/√2.
- Register unverändert, Seed-Liste gleich (6/1/8), OP1 offen. H523 steht in keiner Runde. Nächste freie Nummern H525, k757 (H524/k756 hat der Erkundungs-Thread; vorher prüfen); Runde v5-r36 baut der Erkundungs-Thread (PR 838).
- Artikel-Stand: kein neuer Befund für Preprint/OOTF (Stand v5-r35 bleibt).

## 07.12.2026 · Zufallscheck μ ≈ ¾ (k754, Erkundung) · Claude-Thread „Zweite Zählung als Tachyon-Restentropie prüfen“

- Auftrag des Autors (Karte). Ordner `notes/research/hilbert_shift_felder_2026_11_24/zufallscheck_mu_h519/` (Methoden-Notiz vor der Rechnung, k754, Wolfram-Gegenprobe k754b). Rein diagnostisch, keine H-Nummer, kein Urteil.
- Befund: bei μ = ¾ ist T_b/T_c nicht gleich γ_L (relativ 1,48·10⁻⁴ daneben; berichtigt „1,8·10⁻⁴“ in Ergebnis_H519). Zufallsquote 0,13–0,6 % (nur die zwei Wurzeln gezählt), 1,5–7 % (acht Größen), erwartete Treffer 0,11–0,57 über alle 178 Zahlen von k750: der Check entscheidet nicht. Als Lesart gäbe μ = ¾ β = 0,5494668 (m_W +2,65 MeV gegen Register); im Bestand kein Grund, μ bleibt rückwärts bestimmt.
- Register unverändert, Seed-Liste gleich (6/1/8), OP1 offen. Nächste freie Nummern H523, k755 (vorher prüfen); Runde v5-r36 baut der Erkundungs-Thread (H517, Punkte 49–53).

## 07.12.2026 · Runde v5-r36 (Punkte 49–53, H517) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Runde v5-r36** eingebaut (Karte des Autors 07.12.2026): Schicht `sec:v5-r36-lambda-window-zero-divisor-cycles` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r36.1 Punkt 49, v5-r36.2 Punkt 50, v5-r36.3 H517 widerlegt, v5-r36.4 Punkt 52, v5-r36.5 Punkt 53), Ordner `notes/research/v5_r36_lambda_fenster_nullteiler/` (README, `rounds/v5_r36_round.tex`), Eintrag `layer-v5-r36-lambda-window-zero-divisor-cycles` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r37), Wiki (Content-overview, Forschungslinie, Forschungsstand, Inhalt, Offene-Probleme, Pruefbare-Vorhersagen, Vorhersagen-und-Tests, Wiki-Pflege). Aufgebaut auf dem Zweig von v5-r35 (PR #837).
- Befund in einem Satz: λ = 3/2 ist kein Sonderwert (Fenster 1,5–1,7 aus der schnellen Schwingung von J, nur λ = 1 Vierteldrehung); Nullteiler tragen Drehungen mit Austritt = Eintritt nur als Vierer-Kreise, mit linken Kanten nie die ganze Bahn (H517); ein Seitenwechsel kehrt auf den 42 Zwei-Index-Kreisen genau ein Richtungspaar der Untergruppe um.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen.
- Nummern: nächste Runde v5-r37; H523/k755 hält der Thread „Zweite Zählung als Tachyon-Restentropie prüfen“ frei; dieser Thread nimmt H524/k756 (gegen main und offene PRs prüfen).
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r36 nachgezogen (kurzer Absatz beim OP5-Lauf im Sonden-Raum, Anhang „Nächste Fassung“). Keine neue Version, keine DOI geändert.

## 07.12.2026 · Runde v5-r35 (H518–H522) · Claude-Thread „Zweite Zählung als Tachyon-Restentropie prüfen“

- **Runde v5-r35** eingebaut (Auftrag des Autors, 07.12.2026): Schicht `sec:v5-r35-second-count-readings` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r35.1 H518, v5-r35.2 H519, v5-r35.3 H520, v5-r35.4 H521, v5-r35.5 H522, alle widerlegt; H519 und H522 nur Umbenennungen), Ordner `notes/research/v5_r35_zweite_zaehlung_lesarten/` (README, `rounds/v5_r35_round.tex`), Eintrag `layer-v5-r35-second-count-readings` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r36), Wiki (Content-overview, Forschungslinie, Forschungsstand, Inhalt, Offene-Probleme, Pruefbare-Vorhersagen, Vorhersagen-und-Tests, Wiki-Pflege).
- Befund in einem Satz: Das Paar DL/ABCK hinter γ_L bleibt eine Setzung (S2, Z1); weder dritter Frame (H518), Restentropie von T (H519, ABCK = Restentropie der S2-Leiter exakt, aber der eingefrorene Frame ist R), Lorentz-Regel (H520, H521) noch negative Register-Temperatur (H522) ersetzen sie.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP1 und OP5 offen.
- Nummern: nächste Runde v5-r36; nächste freie Nummern H523, k754 (gegen main und offene PRs prüfen). H517 (Nullteiler-Drehung, k748) steht in keiner Runde (nicht Teil von v5-r35).
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r35 nachgezogen (kurzer Absatz bei der Zählregel bzw. den zwei Lesarten für β, Anhang „Nächste Fassung“). Keine neue Version, keine DOI geändert.

## 07.12.2026 · H522 (negative Register-Temperatur von T) · Claude-Thread „Zweite Zählung als Tachyon-Restentropie prüfen“

- H519 gemergt (PR #834). H522 (k753, widerlegt, nur Umbenennung von k182): J_B = Umkehr der Register-Temperatur; gegen k182 passt nur das Vorzeichen von ρ + p; im OP5-Drei-Moden-Lauf ist die Besetzungsumkehr eine exakte Symmetrie, Phantom-Anteil 92,47 % in M- und T-Lesart. Ordner `notes/research/hilbert_shift_felder_2026_11_24/negative_temperatur_t_h522/`. In keiner Runde.
- Register unverändert, Seed-Liste gleich (6/1/8). Artikel: kein neuer Befund für Preprint/OOTF (Stand v5-r34 bleibt). H521/k752 hat der parallele Thread (Zweig `claude/project-thread-f4ooha`) vergeben; nächste freie Nummern H523, k754 (vorher prüfen); nächste Runde v5-r35.

## 07.12.2026 · H519 (Restentropie im Tachyon-Sektor, zwei Horizonte) · Claude-Thread „Zweite Zählung als Tachyon-Restentropie prüfen“

- H519 (k750, widerlegt, nur Umbenennung): γ_T = Restentropie je Fläche der S2-Leiter (exakt), γ_L = σ(Zählpunkt)/σ(eingefroren); Zuordnung zu T folgt nicht (R ist der eingefrorene Frame, T = Besetzungsumkehr von M). Teil B (Schwarzloch- gegen de-Sitter-Horizont) widerlegt. Ordner `notes/research/hilbert_shift_felder_2026_11_24/restentropie_tachyon_h519/`. In keiner Runde.
- Offen als Idee (ungeprüft): negative Register-Temperatur von T und Phantom-Anfang aus H516; nachträglich gesehen μ ≈ ¾ in Schwarzschild–de Sitter (kein Befund ohne Nullmodell).
- Register unverändert, Seed-Liste gleich (6/1/8). Artikel: kein neuer Befund für Preprint/OOTF (Stand v5-r34 bleibt). Nächste freie Nummern H521, k752 (inzwischen vergeben, siehe unten) (H520, k751 hat der parallele Thread vergeben); nächste Runde v5-r35.

## 07.12.2026 · H520 · Claude-Thread „Immirzi-Verhältnis als Lorentz-Faktor allgemein zeigen“

- H520 (k751, widerlegt; Vorab 1cc2bdec; Teil a/b nicht blind, Teil c blind): „Verhältnis zweier Barbero–Immirzi-Werte = Lorentz-Faktor“ ist für jede Zählregel nicht zeigbar. Satz: Matrix der Verhältnisse hat Signatur (1, n − 1), auf der Frame-Linie nur ein Paar. Doppler/Ruhesystem außerhalb des Fensters, Boost der Punktierung kein cosh. Ordner `notes/research/hilbert_shift_felder_2026_11_24/immirzi_lorentz_allgemein_h520/`. In keiner Runde.
- H521 (k752, widerlegt; Vorab 8fbfbbff; Träger-Teil nicht blind): kein Träger für Zählregeln als Frames mit senkrechten Boosts; die Feldkugel aus r70 kennt nur den Lorentz-Faktor quer zum Feld (u/u_R = 2Γ⊥² − 1), senkrecht bewegte Frames sind ein Punkt; keine Kette im Katalog von elf Regeln. Ordner `notes/research/hilbert_shift_felder_2026_11_24/senkrechte_boosts_h521/`. In keiner Runde.
- Register unverändert, Seed-Liste gleich (6/1/8). H519/k750 gehören dem parallelen Thread (Restentropie, Zweig `claude/project-thread-p00gmk`). Nächste freie Nummern H523, k754 (H522/k753 hat der parallele Thread vergeben); nächste Runde v5-r35.
- Artikel: kein neuer Befund für Preprint/OOTF nötig (Negativbefund zu OP1, Stand der Artikel bleibt v5-r34).

## 07.12.2026 · Literatur zum Casimir-Gewicht (PR #831) und H518 · Claude-Thread „Gründe gegen Casimir-Betrag als Gewicht suchen“

- Literatur-Erkundung (gemergt, PR #831): S2 = DL/Meissner-Zählung der LQG; γ_L = Verhältnis zu ABCK, das dort als Unterzählung gilt.
- H518 (k749, widerlegt): zwei zulässige Zählungen über einen dritten Frame geben β_sym nicht; Ordner `notes/research/hilbert_shift_felder_2026_11_24/zwei_zaehlungen_dritter_frame_h518/`. In keiner Runde.
- Register unverändert, Seed-Liste gleich (6/1/8). Nächste freie Nummern H519, k750; nächste Runde v5-r35.

## 06.12.2026 · Runde v5-r34 (H515, H516, Punkte 46–48) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Runde v5-r34** eingebaut (Auftrag des Autors per Karte 06.12.2026): Schicht `sec:v5-r34-core-coupling-i3-desitter` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r34.1 H515 widerlegt, v5-r34.2 H516 widerlegt, v5-r34.3 Erkundung Punkt 48 de-Sitter-Augenblick), Ordner `notes/research/v5_r34_kern_kopplung_i3/` (README, `rounds/v5_r34_round.tex`), Eintrag `layer-v5-r34-core-coupling-i3-desitter` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r35), Wiki.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen.
- Nummern: nächste Runde v5-r35; danach vergeben: H517 (k748, widerlegt, Nullteiler-Drehung, Ordner `erkundung_flache_frames_sonden_2026_12_06/nullteiler_drehung_h517/`), in keiner Runde; Punkte 49–50 der Erkundung (λ-Fenster, schnelle Schwingung) in keiner Runde; nächste freie Nummern H518, k749 (gegen main und offene PRs prüfen).
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r34 nachgezogen (Absatz bei der Sondenkoframe, Anhang „Nächste Fassung“). Keine neue Version.

## 06.12.2026 · Runde v5-r33 (Punkte 39–45, H512–H514) · Claude-Thread „Erkundung: Frames im flachen Vier-Sektoren-Bild“

- **Runde v5-r33** eingebaut (Auftrag des Autors per Karte 06.12.2026): Schicht `sec:v5-r33-core-third-mode-clock` am Ende von `sources/research/parts/v5-research-layers.tex` (v5-r33.1–3 Erkundungen Punkte 39–41, v5-r33.4–6 H512–H514, v5-r33.7 Erkundung Punkt 45), Ordner `notes/research/v5_r33_kern_dritte_mode_takt/` (README, `rounds/v5_r33_round.tex`), Eintrag `layer-v5-r33-core-third-mode-clock` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r34), Wiki.
- Register v5.11.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen.
- Nummern: nächste Runde v5-r34; H515 (k746, widerlegt, Ordner `erkundung_flache_frames_sonden_2026_12_06/kern_kopplung_h515/`) vergeben, in keiner Runde; H516 (k747, widerlegt, Idee I3, Ordner `…/i3_staub_spannung_h516/`) vergeben; nächste freie Nummern H517, k748 (gegen main und offene PRs prüfen).
- Artikel-Stand: Preprint (Entwurf nach 0.10.0) und OOTF (Entwurf nach 1.7.0) auf v5-r33 nachgezogen (Absatz bei der Sondenkoframe, Anhang „Nächste Fassung“; Marc Karte 06.12.2026). Keine neue Version.

## 06.12.2026 · Runde v5-r32 (H503–H511) · Claude-Thread „Companion-Runde v5-r32“

- **Runde v5-r32** eingebaut (committet auf dem Thread-Zweig, nicht gepusht, kein PR): Schicht `sec:v5-r32-currents-only-kernel` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r32.1 bis v5-r32.11: H503, H504, Nachtrag zu H504, H505 bis H511, dazu Status), Ordner `notes/research/v5_r32_nur_stroeme_kern/` (README, `rounds/v5_r32_round.tex`), Eintrag `layer-v5-r32-currents-only-kernel` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r33), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege). Auftrag des Autors 06.12.2026.
- **Inhalt:** H503 trägt teilweise (S und T eine Spin-1-Darstellung, Verschiebung der Sektoren mit Drehung des Dubletts um 90° führt S in T über, C unerreichbar, relative Lage bleibt Wahl). H504 trägt teilweise (kein gemeinsamer Rahmen trennt S von T; Kanten-Wörterbuch H263 lässt nur S zu; Lemma E für C; Fall, den die Vorab-Regel nicht vorsah, offen gesagt) mit Nachtrag der zweiten, unabhängigen Rechnung (Antisymmetrie aus Träger plus Abschluss, nicht aus dem Träger allein). H505 trägt teilweise (Produkte orthonormaler Generationsfelder sind Ströme, neu benannte Eingabe). H506 widerlegt (Feldgleichung erster Ordnung koppelt in (N) nicht, C1 nicht hergeleitet). H507 trägt teilweise (Zwei-Kopien-Term nur als Struktur). H508 trägt teilweise (Richtung festgelegt, Winkel braucht „Symbol = Strom“). H509 widerlegt (Teil 2 bringt T und C). H510 trägt teilweise (Kern K_c als festes Feld gibt reine Strom-Kopplung). H511 widerlegt (nur Winkelsumme der Kerne fest). Status: reine Strom-Kopplung ⇔ Symbol der Feldgleichung am Produkt-Kern K_c = U_aU_b, als Hintergrund gehalten; gesetzt sind „Hintergrund“ und die Wahl dieses Kerns.
- **Seed-Liste:** gleich, 6 Zahlen, 1 Bit, 8 Setzungen. „Nur Ströme“ bleibt Wahl ohne eigenen Eintrag (Einordnung Sache des Autors). Register v5.9.0, v5.10.0 und v5.11.0 unverändert, OP1, OP3 und OP4 offen (OP4 nicht als geschlossen dargestellt). Keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.10.0) und „One Object, Three Frames“ (Entwurf nach 1.7.0) auf v5-r32 nachgezogen (v5-r30 bis v5-r32 in Haupttext und Anhang „Nächste Fassung (in Vorbereitung)“; committet, nicht gepusht, kein PR; Prüfbau Preprint 138 S., OOTF 102 S., keine undefinierten Verweise; `release_check.py` 0 Fehler). Merge nur mit Freigabe des Autors.
- Nummern: nächste Runde v5-r33; H503–H511 (k734–k742) stehen jetzt in v5-r32; nächste freie Nummern H515, k746 (H512–H514 vergeben; gegen main und offene PRs prüfen).

## 06.12.2026 · H511 (k742) · Claude-Thread „Kanten-Wörterbuch herleiten (H504–H511)“

- H511 widerlegt: E1 (X_aX_b = ℓ·exp(6δ·2G)X_c) legt im Kopien-Feld-Ansatz nur die Winkelsumme fest (lokale Dim 13 = G₂ 11 + 2 Winkel), allgemein Lösungen außerhalb der Stromrichtung (Dim 16); U zu K_c nicht eindeutig; festes X gibt immer nur Teil 1; Biquaternion kernel nur Definition. Vorab bfe9d4a. Ordner `notes/research/hilbert_shift_felder_2026_11_24/kern_gleichung_h511/`.
- Kette H504–H511 am Endpunkt: reine Strom-Kopplung ⇔ Symbol am Produkt-Kern K_c = U_aU_b als Hintergrund (gesetzt).
- Seed gleich (6/1/8), Register unverändert. H503–H511 in keiner Runde (nächste v5-r32). Artikel auf v5-r29.
- Nächste freie Nummern: H515, k746 (H514/k745 vergeben 06.12.: e₈ als übernehmende Kern-Sonde, trägt teilweise, Ordner …/kern_e8_h514/; H513/k744 vergeben 06.12.: Kern übernimmt Anteil einer Sonde, widerlegt, Ordner …/kern_anteil_sonde_h513/; H512/k743 vergeben 06.12.: Kern-Sonde als dritte OP5-Mode, trägt teilweise, Ordner notes/research/erkundung_flache_frames_sonden_2026_12_06/kern_dritte_mode_h512/, in keiner Runde).

## 06.12.2026 · H510 (k741) · Claude-Thread „Kanten-Wörterbuch herleiten (H504–H510)“

- H510 trägt teilweise: K_c = ½[U_a,U_b] = U_aU_b = u(θ_ab, n_a×n_b) exakt; L(K_c) = Teil 1 aus H509 (S 2/3, Ũ 1/3, äquivariant); als fester Hintergrund kein Teil 2; Bestand (H242) ohne eigene Kern-Gleichung. M2 (dritte Generation) nein; Summe über N Zustände ∝ 1/N. Vorab 6882442. Ordner `notes/research/hilbert_shift_felder_2026_11_24/strom_hintergrund_h510/`.
- Seed gleich (6/1/8), Register unverändert. H503–H510 in keiner Runde (nächste v5-r32). Artikel auf v5-r29.
- Nächste freie Nummern: H511, k742.

## 06.12.2026 · H509 (k740) · Claude-Thread „Kanten-Wörterbuch herleiten (H504–H509)“

- H509 widerlegt: Hesse von g|J|² = Teil 1 („Symbol = Strom“, S + Ũ) + Teil 2 (2gΣvv†, mit T, C bis 0,29/0,18); J = 0 für reelle Amplituden; θ_ab nur mit eigenem θ je Kopie; W1-4f-Term ohne Generationsindex. Vorab 7642192. Ordner `notes/research/hilbert_shift_felder_2026_11_24/strom_strom_wirkung_h509/`.
- Seed gleich (6/1/8), Register unverändert. H503–H509 in keiner Runde (nächste v5-r32). Artikel auf v5-r29.
- Nächste freie Nummern: H510, k741.

## 06.12.2026 · H508 (k739) · Claude-Thread „Kanten-Wörterbuch herleiten (H504–H508)“

- H508 trägt teilweise: J_ab(θ) = ⟨U_a, Γ(θ)U_b⟩ = −cos(θ − θ_ab)(n_a × n_b) exakt (Strom = Projektion auf U_aŪ_b); Richtung folgt aus Kopplung, Winkel θ_ab nur mit Regel „Symbol = Strom“ (nicht im Bestand, Lesart H258). Vorab 7e22205. Ordner `notes/research/hilbert_shift_felder_2026_11_24/stromrichtung_grund_h508/`.
- Seed gleich (6/1/8), Register unverändert. H503–H508 in keiner Runde (nächste v5-r32). Artikel auf v5-r29.
- Nächste freie Nummern: H509, k740.

## 06.12.2026 · H507 (k738) · Claude-Thread „Kanten-Wörterbuch herleiten (H504–H507)“

- H507 trägt teilweise: L(U_a)L(U_b) koppelt in (N) nur auf Kante {a,b}, äquivariant, Strom 5/9 + Ũ 4/9, T/C < 1e-31; Assoziator 0 ⇒ L(U_a)L(U_b) = L(U_aU_b). Im Bestand nur Struktur (H287/H289). Vorab 5cb05ee. Ordner `notes/research/hilbert_shift_felder_2026_11_24/zwei_kopien_term_h507/`.
- Seed gleich (6/1/8), Register unverändert. H503–H507 in keiner Runde (nächste v5-r32). Artikel auf v5-r29.
- Nächste freie Nummern: H508, k739.

## 06.12.2026 · H506 (k737) · Claude-Thread „Kanten-Wörterbuch herleiten (H504, H505)“

- **H506 widerlegt** (Vorab-Regel, S-Anteil null; Anlass: Wahl des Autors nach H505, 11:39 MEZ; Vorab b6d2486): Kompression des Feldgleichungs-Symbols L(V) auf die Generationsfelder in (N) exakt null (Fano), in (G) Strom + Ũ, nicht äquivariant; G, L(e₈), R(e₈) null; kein Operator erzeugt T oder C; in (N) koppelt erst L(U_a)L(U_b) (zweite Ordnung, nicht in D_θ). Ordner `notes/research/hilbert_shift_felder_2026_11_24/c1_feldgleichung_h506/`.
- Nummern: nächste freie H507, k738 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6/1/8), OP4 offen. H503–H506 in keiner Runde (nächste v5-r32). Artikel unverändert (v5-r29).

## 06.12.2026 · H505 (k736) · Claude-Thread „Kanten-Wörterbuch herleiten (H504, H505)“

- **H505 trägt teilweise** (Klausel „neu benannte Eingabe“; Anlass: Wahl des Autors nach H504, 11:02 MEZ; Vorab ff6d3c7; K0, K1 (a) bei δ = 0 nicht blind, sonst blind): Produkte orthonormaler Generationsfelder sind exakt Ströme in der dritten Kopie, Selbstprodukt −1 für alle; Bildraum span{1, J} enthält S, T und C senkrecht (Rest 1) in jeder Fassung aus PR 790. Eingabe „Kopplung aus Produkten der Felder“ neu benannt (Bestand: Lesart C1). Ordner `notes/research/hilbert_shift_felder_2026_11_24/woerterbuch_herleiten_h505/`.
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Opus; Rechnung, Gegenprobe, Fundstellen Sonnet-Subagent.
- Nummern: nächste freie H506, k737 (gegen main und offene PRs prüfen; PR 790 nutzt k735c–e). Register und Seed-Liste unverändert (6/1/8), OP4 offen. H503–H505 in keiner Runde (nächste v5-r32). Artikel unverändert (v5-r29). Mögliche nächste Frage: Gibt die Feldgleichung die Kopplung als Produkt zweier Generationsfelder her (Lesart C1 herleiten)?

## 06.12.2026 · H504 (k735) · Claude-Thread „Gemeinsamen Rahmen der Sektoren prüfen (H504)“

- **H504 trägt teilweise** (nach der Vorab-Regel; Anlass: Wahl des Autors nach H503, 06.12.2026 10:30 MEZ; Vorab ef07ef2 auf dem Thread-Zweig; K0, K1 (F1, F3), K3 (a) nicht blind, K1 (F2), K2, K3 (b) blind): Kein gemeinsamer Rahmen trennt S von T (Kopie = Generation und S8 geben ψ = 0 für alle drei Modelle; H273 ist kein gemeinsamer Erzeuger, X_ν reiner Strom, X 28/72). Das Kanten-Wörterbuch H263 als Trägerbedingung lässt nur S zu; C kann θ₁₂, θ₁₃ nicht verschieben (exakt). Ordner `notes/research/hilbert_shift_felder_2026_11_24/gemeinsamer_rahmen_h504/`.
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Opus; Rechnung, Gegenprobe, Fundstellen Sonnet-Subagent.
- Nummern: nächste freie H505, k736 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen; „nur Ströme“ in H263 enthalten, ohne eigenen Eintrag), OP4 offen. H503, H504 in keiner Runde (nächste v5-r32). Artikel unverändert (v5-r29). Mögliche nächste Frage: Folgt das Kanten-Wörterbuch H263 selbst aus dem Bestand (Oktonionen-Struktur der Kopien, H237/H241)?
- **Nachtrag zu H504 (06.12.2026, Doppelung zweier Threads):** Die zweite, unabhängige Rechnung derselben Frage (eigene Vorab-Notiz, Commit 7dbb0c0, PR #789 ohne Merge geschlossen) liegt unter `notes/research/hilbert_shift_felder_2026_11_24/gemeinsamer_rahmen_h504/nachtrag_traeger_fassungen/` (`Nachtrag_H504_Traeger_Fassungen.md`, README). Urteil von H504 bleibt trägt teilweise. Präzisierung zu K3 (b): „Trägerbedingung schließt T und C aus, Antisymmetrie folgt“ gilt nur mit m·Ũ als gemeinsamem Anteil; mit allen Zirkulanten liegen auch T und C im Block der Kante gegenüber k (Rest 0), mit spurfreiem Block fallen sie wieder (√6/3, √3/3), nur S erfüllt dann den Abschluss. Die Antisymmetrie folgt aus Träger (spurfrei) plus Abschluss, nicht aus dem Träger allein. Erwartung für k735e war bei F2 (nur Ũ und Einheit) falsch (T 0,943, C 1,333 statt 0); F1, F3, F4 trafen zu. Nachtrags-Buchstaben vergeben: k735c (zweite Rechnung, umbenannt), k735d (Wolfram, umbenannt), k735e (nachträglich, nicht blind); Nummern H505 und k736 unverändert. Seed-Liste gleich, Register unverändert, OP4 offen. Mögliche nächste Frage: Folgt „spurfrei im Block“ aus der Algebra-Seite (H264)?

## 06.12.2026 · H503 (k734) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H503 trägt teilweise** (nach der Vorab-Regel, Klausel „es bleibt eine benannte Wahl“; Anlass: Idee des Autors vom 06.12.2026, 09:02 MEZ; Vorab 7c3fb07 auf dem Thread-Zweig, auf main im Squash-Merge a487500 von PR #786; K0, K1 und K3 (a) nicht blind, die Erwartungen trafen zu bis auf eine Präzisierung zu K1; K3 (b1) war blind und trennt C nicht): Ohne Zeitumkehr, nur mit einer linearen Verschiebung der Sektoren gegeneinander, gehen S und T exakt ineinander über: D_χ L_S(u) D_χ† = cos χ · L_S(u) + sin χ · L_T(R(90°) u), D_χ = Phase χ nur auf dem umlauf-neutralen Zustand; bei χ = 90° (Viertelphase zusammen mit einer Drehung des Dubletts um 90°) wird aus S genau T; S und T sind dieselbe Darstellung (Spin 1, Casimir 2). Präzisierung: Die Viertelphase allein genügt nicht, die Drehung des Dubletts gehört dazu; das T-Modell aus H501 K4 (ohne Drehung) ist ein anderer Punkt. Die Mischung des T-Modells ist gleich der des S-Modells mit der verschobenen Neutrino-Seite D_χ† U_ν (größte Abweichung 4,3·10⁻¹³). „S oder T“ ist dieselbe Aussage wie „in welchem Sektor-Rahmen die Kopplung ein Strom ist“. Die geführten Setzungen der Neutrino-Seite (S11 „N̂ reell“ lässt 0° und 180°, Ein-Feld-Form H173a und Spalte (1, 0, 1)/√2 schließen 180° aus) legen im Rahmen der Strom-Kopplung χ = 0 fest, aber das ist keine Herleitung von S: Im T-Modell gelten dieselben Setzungen wörtlich im ursprünglichen Rahmen. Es bleibt die benannte Wahl „der Rahmen der Neutrino-Setzungen ist der Rahmen, in dem die Kopplung ein Strom ist“ (Versatz 0 statt Viertelphase), „nur Ströme“ gegen T in anderer Form (nur umbenannt), jetzt als relative Lage der zwei Sektoren und ohne Zeitumkehr. C fällt nicht: durch keine Verschiebung erreichbar (Spin ½ ⊕ 0, der umlauf-neutrale Zustand, am Registerpunkt das Elektron, bleibt unbeteiligt, exakt Eigenvektor); die Prüfgleichung entscheidet nicht ohne Wahl der Norm (Operatornorm: nur C passt mit r = 2; HS-Norm: keine; die Erwartung, dass sie C von S und T trennt, traf nicht ein); (b2) entscheidet nicht (Spann unter den einzelnen Strömen nicht invariant; Casimir nachträglich ergänzt). Aus der Wahl aus drei (H501) werden zwei benannte Wahlen: Darstellung (Spin 1 oder Spin ½ ⊕ 0) und bei Spin 1 die relative Lage der Sektoren (0 oder Viertelphase); beides bleibt gesetzt, rückwärts bestimmt hat nur χ = 0 den kleinsten Abstand (2,695σ gegen 9,087σ bei χ = 90°). K4 (Lesart, nicht im Urteil): exp(β·L8) gibt Kern +β, Richtungen −β, Unterschied 2β; β = 45° entspräche χ = 90°; der Bestand hat kein Wörterbuch (H497). Der Test benutzt nur lineare Operationen; H312, H473 und H477 sind nicht berührt. Hergeleitet (exakt): die Formel, die Lösungen (χ, J), die Darstellungstypen, die Unerreichbarkeit von C, die Reste der Neutrino-Setzungen als Funktion von χ, die Blockform unter C. Gesetzt: Darstellung (Spin 1), relative Lage 0, Linearität, Stärke (Z4), Zuordnung (B4), Abschluss. Grenzen: Wahlen des kleinen Modells und Fehlläufe (`k734_fundstellen.md`), nachträglich ergänzter Casimir in (b2), Wolfram nur für K1 und K2 (Ausgabe von Hand übertragen), Normwahlen in (b1), Stichwortsuche. Ordner `notes/research/hilbert_shift_felder_2026_11_24/sektor_versatz_h503/` (Vorab, Ergebnis, README, k734, k734b, Fundstellen). **H503 gehört zu keiner Runde** (v5-r31 enthält H497 bis H502; nächste Runde v5-r32).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H504, k735 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen; „nur Ströme“ zerfällt in zwei benannte Wahlen ohne eigenen Eintrag, Einordnung Sache des Autors), OP4 offen. Artikel unverändert auf dem Stand des Eintrags „Artikel-Stand“ im Abschnitt zu v5-r31 (Deutscher Preprint und „One Object, Three Frames“ auf v5-r29, nicht auf v5-r30 und nicht auf v5-r31 nachgezogen). Mögliche nächste Frage: Gibt der Bestand einen Grund, dass beide Sektoren in einem Rahmen stehen (zum Beispiel S8 „ein i“ oder der gemeinsame Versatz H273), sodass die relative Lage 0 folgt; und schließt die Bedingung „alle drei Generationen nehmen teil“ (Zuordnung Kopie k ↔ Kante gegenüber k, H261/H265) die Darstellung Spin ½ ⊕ 0 aus?

## 06.12.2026 · Runde v5-r31 (H497–H502) · Claude-Thread „Companion-Runde v5-r31“

- **Runde v5-r31** eingebaut (Arbeitsbaum, noch nicht committet, kein PR): Schicht `sec:v5-r31-full-matrix-current-coupling` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r31.1 bis v5-r31.6: H497 bis H502, dazu Bilanz), Ordner `notes/research/v5_r31_volle_matrix_strom_kopplung/` (README, `rounds/v5_r31_round.tex`), Eintrag `layer-v5-r31-full-matrix-current-coupling` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r32), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege). Auftrag des Autors 06.12.2026.
- **Inhalt:** H497 widerlegt (der Frame-Tausch J_B trägt Z2 nicht auf die volle Matrix M = C + P: Ströme ganz in den Richtungen, keine feste Parität, Anteil W für keine Lage fest, kein Wörterbuch im Bestand; D1 = Lesart (L) per Konstruktion; Vorab-Regel sah nur ein Wörterbuch vor, zwei Klauseln trafen zu, Urteil mit Begründung). H498 trägt teilweise (P ist in erster Ordnung eine Drehung von C, Drehungsform ρ = 1, K = ⅔, Mischung gleichwertig mit dem Register, höchstens 0,048σ und 0,086°; X ist kein Strom, 28,1 % in G_anti; Bestand nennt P überall additiv ohne Grund). H499 trägt teilweise nach Wortlaut (X = α (b·L) + β {n̂·L, b·L} = ad(C₀)⁻¹ P; reelle Strom-Drehungen exakt μ–τ-symmetrisch; Klasse RΩ nur mit angepassten Phasen, 5 Parameter für 4 Größen, ohne Prüfwert, offen gesagt). H500 widerlegt (volle Matrix exakt auf der Bahn von C₀, geladener Teil = P, 6 Punkte; äquivarianter Raum Dimension 3; kein Grund im Bestand für Linearität, „nur Ströme“, Bahn). H501 trägt teilweise (Abschluss als Lie-Algebra lässt genau drei Geraden S, T, C; „nur Ströme“ = Wahl S, gleichbedeutend mit „ungerade unter K“; **Erwartung der Vorab-Notiz, zwei Geraden, war falsch** (Papierrechnung), offen gesagt). H502 widerlegt (J_B gibt ein J_K, aber der Bestand legt die Übertragung auf die Amplituden nicht fest; vier Übertragungen, zwölf Wirkungen, Raum der verträglichen Kopplungen null; S nur beim Paar (K, −1); nachträglich: Versatz-Vorzeichenwechsel = exakte Ortsspiegelung).
- **Seed-Liste:** gleich, 6 Zahlen, 1 Bit, 8 Setzungen. „Nur Ströme“ (H246) ist eine Wahl aus drei ohne eigenen Eintrag (log₂ 3 ≈ 1,58 Bit); die Einordnung ist Sache des Autors, nichts geändert. Z2 für die volle Matrix bleibt Lesart. Register v5.9.0, v5.10.0 und v5.11.0 unverändert, OP1, OP3 und OP4 offen. Keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.10.0) und „One Object, Three Frames“ (Entwurf nach 1.7.0) stehen weiter auf v5-r29; **nicht auf v5-r30 und nicht auf v5-r31** nachgezogen (Nachzug auf v5-r30/v5-r31 offen, eigener PR, Merge nur mit Freigabe des Autors).
- Nummern: nächste Runde v5-r32; H497–H502 (k728–k733) stehen jetzt in v5-r31; nächste freie Nummern bleiben H503, k734 (gegen main und offene PRs prüfen).

## 06.12.2026 · H502 (k733) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H502 widerlegt** (nach der Vorab-Regel; Vorab 93ba106, K0 und Erwartungen zu K2 und K3 nicht blind, sie trafen zu): J_B induziert auf dem Kopien-Dublett eine wohldefinierte, phasenunabhängige lineare Abbildung J_K, aber der Bestand legt nicht fest, wie θ → −θ − π/2 auf die Amplituden übertragen wird (Einsetzung oder feldweise; Phase θ oder Brannen δ = θ/2): vier Varianten (Spiegelungen mit Achsen 150°, 105°; Drehungen um −90°, −45°), keine ein Element der Kopien-S₃ oder ±1; feldweise ist J_K nicht von der Ordnung 2, obwohl J_B² = 1. Für alle vier und alle 12 antilinearen Wirkungen A auf M (K und (g, K), unsigniert und signiert) ist der Raum der verträglichen Kopplungen null: weder S noch T noch C. Genau S bliebe nur beim Paar (A = K, J_K = −1), das keine Übertragung von J_B ist (der Zirkulant legt A nicht fest, die Verschiebung um −π/2 bzw. −π/4 realisiert kein A, Abweichung 90° bzw. 45°). Die schwächere Fassung „Versatz ungerade“ gilt mit A = K nur in erster Ordnung in φ (Rest bei S 3,84·10⁻³, relativ 4 Prozent, Ordnung φ²), zählt nicht als Herleitung. Präzisierung zur Erwartung: J_K = R mit (g_s, K) gibt Dimension 3 nur in der signierten Fassung. Nachträglich gefunden: Δo(−φ) = −RS² Δo(φ) exakt für alle φ; die lineare Ortsspiegelung ohne K bildet die Störung der Strom-Kopplung exakt ab, L_S(Δo(φ)) ↦ L_S(Δo(−φ)) und P(φ) ↦ P(−φ), für T und C nicht (Rest 0,094); umgekehrt hält eine lineare Ortsspiegelung das Modell bei gespiegelter Gesamtphase für T und C exakt, für S nicht (0,0624 bzw. 0,0646); keine Bedingung des Bestands (volles M(φ) geht unter keinem A in M(−φ) über, bester Rest 0,15 bei ‖M‖ = 2,45). „Nur Ströme“ bleibt eine Wahl aus drei (H501). Hergeleitet (exakt): J_K-Varianten, Dimensionstabelle, Δo(−φ) = −RS² Δo(φ); gesetzt: Wahl S, Linearität, Stärke (Z4), Zuordnung (B4); nur umbenannt: „nur Ströme“ ↔ „K-ungerade bei J_K = −1“. Grenzen: Wahlen des kleinen Modells (zwei Übertragungen, zwei Fassungen der Ortsoperationen, ergänzte Spalten), Stichwortsuche, Wolfram-Ausgabe von Hand übertragen (nur K1 und K2 gegengeprüft), Fehlläufe im Bericht. Ordner `notes/research/hilbert_shift_felder_2026_11_24/paritaet_feldregel_h502/` (Vorab, Ergebnis, README, k733, k733b, Fundstellen). H497 bis H502 noch in keiner Runde (nächste Runde v5-r31).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H503, k734 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP4 offen. Artikel unverändert auf dem Stand des Eintrags „Artikel-Stand“ weiter unten (Deutscher Preprint und „One Object, Three Frames“ auf v5-r29, nicht auf v5-r30 nachgezogen). Mögliche nächste Frage: Ist die exakte Ortsspiegelung φ → −φ der Strom-Kopplung eine Symmetrie, die der Bestand an anderer Stelle verlangt (zum Beispiel als Spiegelung der Lage a an −30°, H261), sodass sie S auswählt?

## 06.12.2026 · H501 (k732) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H501 trägt teilweise** (nach der Vorab-Regel; Vorab e482385, K0 und Erwartung zu K1 nicht blind): Der Abschluss als Lie-Algebra mit dem Umlauf (Matrixfassung der Lesart aus H264) lässt von den äquivarianten Kopplungen genau drei Geraden übrig: S (Ströme, f = −2, Drehrate 1), T (Tensor-Dublett aus H499, f = −2, Rate 1), C (|−⟩⟨+|, f = +4, Rate 2); keine Mischung (K1). Die Erwartung der Vorab-Notiz (zwei Geraden) war falsch, die Papierrechnung ist schuld. Die Prüfgleichung in Matrixform gibt nichts darüber hinaus (wörtlich schon für die Ströme unlösbar; mit Umlauf-Anhang m, einer Wahl des kleinen Modells, wieder genau S, T, C; K2). Unter K ist S ungerade, T und C gerade; „ungerade unter K“ lässt nur S übrig, ist aber „P ist ein Strom“ umgeschrieben; C der Kopien (H455) ist die Spiegelung R in Z01, wo alle drei äquivariant sind; „R ↔ reines K“ ließe keine Kopplung zu (K3). K4 (rückwärts): nur S im Fenster, T und C verfehlen sin²θ₁₃ um mehr als 5σ beziehungsweise 14σ. Hergeleitet: drei Geraden, Paritäten, C = R, Tensorteil H499 = T; gesetzt: Wahl S unter drei (= K-ungerade), Linearität, Stärke, Zuordnung; nur umbenannt: „nur Ströme“ ↔ „K-ungerade“. Grenzen: Stichwortsuche, Lesart von (A) mit Faktor i, Wolfram-Ausgabe von Hand verkürzt (Vergleich nur nach Zahl und Art), Warnung Symbol::undefined2, K4 mit σ wie k729. Ordner `notes/research/hilbert_shift_felder_2026_11_24/gsym_ausschluss_h501/` (Vorab, Ergebnis, README, k732, k732b, Fundstellen). H497 bis H501 noch in keiner Runde (nächste Runde v5-r31).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H502, k733 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP4 offen. Vermerk (nichts geändert): „nur Ströme“ (H246) ist genauer eine diskrete Wahl aus drei (log₂ 3 ≈ 1,58 Bit), sobald der Abschluss aus H264 gilt; ob als Bit geführt, Sache des Autors. Mögliche nächste Frage: Folgt die Parität unter der Zeitumkehr aus der Feldregel, zum Beispiel weil der Kopien-Versatz φ unter J_B (H386: J_B G J_B⁻¹ = −G) das Vorzeichen wechselt und die Massenmatrix gerade bleiben muss?

## 06.12.2026 · H500 (k731) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H500 widerlegt** (nach der Vorab-Regel; Vorab 22e2e13, K0 und K1 nicht blind): Die additive Form ist exakt gekennzeichnet (K1): Die volle Matrix des Registers liegt exakt auf der Bahn von C₀, ihr geladener Teil ist exakt P (6 Punkte, je ℤ₃-Klasse und Spiegelung einer). Additive Form und Drehungsform: gleicher ungeladener Teil bis zur dritten Ordnung, Unterschied im geladenen Teil zweiter Ordnung (0,404 κ², fast ganz G_sym), Mischung unter 0,05σ (K2). Der Raum der äquivarianten Abbildungen Kopien-Dublett → spurfreies Herm(3) hat für alle 12 Zuordnungen Dimension 3 (G_anti 1, G_sym 2), „nur Ströme“ folgt nicht aus der Symmetrie (K3); Schranken an den symmetrischen Anteil nur rückwärts. K4: im Bestand keine Herleitung für Linearität (H258, Z4/H261, H260), „nur G_anti“ (H246, H253 widerlegt, H264) und „M auf der Bahn von C₀“ (Lesart (L), H496/H497); alle gesetzt. Hergeleitet: K1, K2, Dimension 3; gesetzt: Linearität, „nur Ströme“, Bahn von C₀, Stärke, Zuordnung; nur umbenannt: „M auf der Bahn von C₀“ = (L); rückwärts bestimmt: Schranken. Grenzen: Wolfram-Erstlauf falsch und verworfen, Ausgabe aus drei Aufrufen von Hand übertragen, fsolve-Warnungen, Eichgleichungen nur 10⁻¹⁶, Basis des symmetrischen Zielraums nur bis auf eine Drehung, Stichwortsuche. Ordner `notes/research/hilbert_shift_felder_2026_11_24/additive_kopplung_h500/` (Vorab, Ergebnis, README, k731, k731b, Fundstellen). H497 bis H500 noch in keiner Runde (nächste Runde v5-r31).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H501, k732 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP3 und OP4 offen. Beobachtung zur Seed-Liste (nichts geändert): Die äquivariante Kopplung H258/H246 hat keinen eigenen Eintrag, nur den Bestandsvermerk in B1 (gestrichen) und H450; „nur G_anti“ (H246) kommt nicht vor, Einordnung Sache des Autors. Mögliche nächste Frage: Schließt eine Bestandsbedingung (zum Beispiel die Prüfgleichung der Ströme aus H293 oder die Umlauffreiheit) die zwei symmetrischen Komponenten aus, sodass „nur Ströme“ folgt?

## 06.12.2026 · H499 (k730) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H499 trägt teilweise** (nach dem Wortlaut der Vorab-Regel; der Sache nach folgt keine eigene Regel; Vorab 7730c7f, K0, K1 und Erwartung zu K2 nicht blind): Der Erzeuger X der Drehungsform hat die exakte Form X = α (b·L) + β {n̂·L, b·L} mit b = B × n̂, α = halbe Differenz, β = Mittel der Kehrwerte der Massenlücken (g₊ = 0,4275, g₋ = 1,8523); Vektorteil = Strom (28,1 Prozent), Tensorteil = symmetrischer Anteil (71,9 Prozent), X = ad(C₀)⁻¹ P. Satz (exakt): Jede Drehung aus Strömen allein gibt sin²θ₂₃ = ½ und |δ_CP| = 90° (μ–τ-Spiegelsymmetrie, Beweis mit Probe an 5000 und 1000 Fällen und 40 Stellen); die Abweichung des Registers (0,4945; 101,5°) kommt allein aus dem Tensorteil. Klasse R erreicht das Fenster nicht (0 von 200000); Drehung mit Ortsphasen nur mit angepassten Phasen (etwa 3-mal H272 B2; fünf Parameter für vier Größen, Kriterium ohne Prüfwert); Punkt ohne Anpassung nicht im Fenster. Folge: Die Drehungsform aus H498 ist die additive Form in erster Ordnung, keine eigene Regel; die Frage, warum P additiv koppelt, bleibt offen. Hergeleitet: geschlossene Form, Satz mit Grund, Zuordnung Vektor/Tensor; gesetzt: additive Form, κ, a, s; nachträglich: Vergleich mit H272 B2. Grenzen: Fehlläufe (ZeroDivision bei β = 0, NameError, SLSQP-Fehlschlag) behoben; bei δ = π ist X nicht eindeutig; K4-Minima nur lokal, Gewichtung eine Wahl; Wolfram-Ausgabe von Hand übertragen. Ordner `notes/research/hilbert_shift_felder_2026_11_24/erzeuger_x_h499/` (Vorab, Ergebnis, README, k730, k730b, Fundstellen). H497 bis H499 noch in keiner Runde (nächste Runde v5-r31).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H500, k731 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP3 und OP4 offen. Mögliche nächste Frage: Gibt es im Bestand einen Grund, dass der Strom additiv an den Massen-Operator koppelt (zum Beispiel als Term derselben Feldgleichung, aus der C kommt), sodass die Brechung der μ–τ-Symmetrie und δ_CP ≠ 90° daraus folgen?

## 06.12.2026 · H498 (k729) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H498 trägt teilweise** (Strom → Massenterm, additiv oder Drehung; Vorab 2f15bd7, K0 und K1 nicht blind): P steht exakt senkrecht auf dem Kommutanten von C (1, T, T²) und ist deshalb in erster Ordnung eine Drehung von C: genau ein hermitesches X senkrecht zum Kommutanten mit i[X, C₀] = P, M_D = e^{iX}C₀e^{−iX} = C₀ + P + O(κ²) (Verhältnis ‖M_D − (C₀ + P)‖/κ² = 0,844). Das erklärt ρ = 0,9993 anders als H496 (die additive Form ändert das Spektrum erst in zweiter Ordnung, ρ² = 1 − κ²/3 gleicht sie aus; nachträgliche Deutung). In der Drehungsform hat die volle Matrix exakt das Spektrum von C₀ (ρ = 1, K = ⅔ für C und die volle Matrix zugleich); die Mischung ist gleichwertig mit dem Register (höchstens 0,048σ und 0,086°; K3 gleichwertig). Aber X ist kein Strom (K2: 28,1 Prozent in G_anti, 71,9 Prozent in G_sym); der Stromanteil allein gibt sin²θ₂₃ = 0,5, δ_CP = 90° exakt und sin²θ₁₃ = 0,020673 (außerhalb des Fensters). K4(b) nicht erfüllt: ad, L und R der Ströme wirken auf dem Spann der Richtungen antilinear bezüglich I = −2G und lassen den Spann nicht invariant, die Konjugation des H300-Operators reproduziert M_D nicht (Abstand 0,0913); der H300-Operator stimmt mit Cmat(1, δ₀) überein (mit D = diag(1, −1, 1)). K4(a): Der Bestand nennt P überall additiv, ohne Begründung; H272 B2 ist eine Umschreibung der Summe. Beide Fassungen sind zwei Fassungen desselben Modells; ob künftig die Drehungsform benutzt wird, entscheidet der Autor, Register v5.11.0 eingefroren. Hergeleitet: K1, Zerlegung von X, Mischung der Drehungsform, antilineare Wirkung; gesetzt: additive Form (im Bestand ohne Begründung), in der Drehungsform die Wahl „X senkrecht zum Kommutanten“, κ, a, s; nachträglich: die Deutung von ρ². Grenzen: Stichwortsuche; Tippfehler im Erstlauf, falscher erster K4(b)-Entwurf (korrigiert); K4(b) nur numerisch in doppelter Genauigkeit, keine Wolfram-Gegenprobe; Lage (G) für die Konjugation nicht gerechnet; Wolfram-Ausgabe von Hand übertragen; dim G_sym 5 gegen 4 (Bruchteile gleich); Messwerte für sin²θ₂₃ und δ_CP aus der alten Tabelle in h126/k257, Aktualität nicht geprüft. Ordner `notes/research/hilbert_shift_felder_2026_11_24/strom_massenterm_h498/` (Vorab, Ergebnis, README, k729, k729b, Fundstellen). H497 und H498 noch in keiner Runde (nächste Runde v5-r31).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H499, k730 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP3 und OP4 offen. Mögliche nächste Frage: Woher kommt der symmetrische Anteil von X (72 Prozent)? Ist X ein Bestandsobjekt (zum Beispiel der Versatz φ als Drehung zwischen den Rahmen der zwei Sektoren, H261 Versatz-Lesart), sodass die Drehungsform doch folgt?

## 06.12.2026 · H497 (k728) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H497 widerlegt** (als Begründung von Z2 für die volle Matrix; Vorab ae4f154, teilweise nicht blind): Der Bestand gibt kein Wörterbuch für M = C + P auf der Algebra-Seite. Bei mehreren Kandidaten treffen dem Wortlaut der Vorab-Regel „trägt teilweise“ (D1) und „widerlegt“ (D2) zugleich zu; entschieden ist „widerlegt“, weil D1 die Form ρ² = 1 − κ²/3 nur per Konstruktion gibt (Kern aus den Eigenwerten von ganz M, also die Lesart (L) aus H496 selbst). Die aus den Teilen des Bestands zusammengesetzte Zuordnung (D2: Kern aus C, P als Kantenströme σ·Y_ab) gibt für den Kern ρ = 1 und für Kern plus Ströme keine Lösung mit κ ≠ 0: Die Ströme liegen ganz in den Richtungen (Kernanteil 0), haben unter J_B keine feste Parität (J_B u(θ, n) = u(−θ − π/2, n)), ihr Anteil ist für keine Lage a fest (strikter Rest 8,2·10⁻³ bis 9,0·10⁻³). D4 (J_B als Konjugation von M) lässt Spektrum und K exakt fest, keine Bedingung. K3 (Quartik) braucht eine Fortsetzung auf P, die der Bestand nicht festlegt, zählt nicht (V1 ρ = 1, V3 Form (i) per Konstruktion, V2 ρ_min = 0,99965). H386 begründet K = ⅔ für den Kernzustand; die Lesart „Z2 für die volle Matrix“ aus H496 bleibt gesetzt (von den Daten verlangt, ohne Grund aus H386). Nebenbefund: Mit freier Phase ist die Kernbedingung leer, Z2 steckt in S1/T1. Offen: keine Regel im Bestand, wie P in die Massenmatrix kommt (P als Strom definiert, H261, im vollen Modell additiv). Hergeleitet: K0, K1, D2 ohne Lösung, D4; gesetzt: Lesart (L), Wahlen W1–W9; nicht blind: K0 und Erwartung (a) zu K1 (eingetroffen). Grenzen: Wolfram-Ausgabe von Hand übertragen, Gegenprobe deckt (G), D3, D4 und V2-Minimierung nicht ab, Raster-Minimum am Rand ρ = 3, Fundstellen nur gelesen; korrigiert: toter Code, Vorzeichenfehler im D3-Text. Ordner `notes/research/hilbert_shift_felder_2026_11_24/z2_volle_matrix_h497/` (Vorab, Ergebnis, k728, k728b, Fundstellen). Noch in keiner Runde (H497 gehört in v5-r31; nächste Runde v5-r31).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H498, k729 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP1 und OP3 offen. Mögliche nächste Frage: Gibt es im Bestand eine Regel, die P in die Massenmatrix bringt (Strom → Massenterm), und legt sie fest, ob der Kern aus C oder aus M gelesen wird? Alternativ: Gilt die Koide-Bedingung für die Neutrinos (Re-Sektor) im vollen Modell ebenfalls für die volle Matrix?

## 06.12.2026 · Runde v5-r30 (H491–H496) · Claude-Thread „Companion-Runde v5-r30“

- **Runde v5-r30** eingebaut (Zweig `claude/project-thread-wivypz`, Arbeitsbaum, noch nicht committet, kein PR): Schicht `sec:v5-r30-two-readings-tau-full-model` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r30.1 bis v5-r30.6: H491 bis H496, dazu Bilanz), Ordner `notes/research/v5_r30_zwei_lesarten_tau_volles_modell/` (README, `rounds/v5_r30_round.tex`), Eintrag `layer-v5-r30-two-readings-tau-full-model` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r31), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege). Auftrag des Autors 06.12.2026.
- **Inhalt:** H491 trägt teilweise (nur m_W trennt ½ ln 3 vom Registerwert: 4,318 MeV, heute 0,55σ, e⁺e⁻-Maschinen 9–11σ; Ω_m und sin²θ₁₂ nicht; Beobachtung zur gedruckten Zahl in Zeile H9, innerhalb der Unsicherheit, Register unverändert). H492 trägt teilweise (keine der fünf Ergänzungen erfüllt B1–B4; E1 lässt H102 fallen, E4 verletzt die Zählung um 4,7·10⁻⁴). H493 trägt teilweise (Rate k = einseitiger Exponent beider gezählter Zustände, Fläche im Bestand bleibt Casimir, 4 ln 3 = Stufe des Exponenten; Erkundung e^{2s} = −3 nicht blind). H494 trägt teilweise (H102 ohne Zählung sitzt besser, kein Grund im Bestand, Selbstbezug seit H166a bekannt, schließt exaktes Koide bei Polmassen aus). H495 widerlegt (kein bekannter Korrekturterm erklärt den Abstand zu 2/9; Beobachtung ρ = 0,9993). H496 trägt teilweise (ρ² = 1 − κ²/3 = (16 cos φ − 7)/9, Kubik für δ_e, 6 von 24 Lösungen am Zweig ρ = 1; Z2 nur an der ungestörten Form begründet, Lesart für die volle Matrix).
- **Seed-Liste:** gleich, 6 Zahlen, 1 Bit, 8 Setzungen. Register v5.9.0, v5.10.0 und v5.11.0 unverändert, OP1–OP5 offen (OP1 nicht geschlossen), ½ ln 3 nur Alternativlesart (nicht blind, H271). Keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.10.0) und „One Object, Three Frames“ (Entwurf nach 1.7.0) stehen auf v5-r29; **nicht auf v5-r30** nachgezogen (Nachzug folgt als eigener PR, Merge nur mit Freigabe des Autors).
- Nummern: nächste Runde v5-r31; H491–H496 (k722–k727) sind in v5-r30; nächste freie Nummern ab H497, k728 (gegen main und offene PRs prüfen).

## 06.12.2026 · H496 (k727) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H496 trägt teilweise** (Vorab ce45553, teilweise nicht blind): ρ und δ_e des vollen Modells folgen exakt und eindeutig, es fehlt keine Zahl. Weil P spurfrei ist und Spur(CP) = 0 identisch gilt, ist Spur(M²) = 3 + 3ρ² + κ²; K = ⅔ für die volle Matrix M ⇔ ρ² = 1 − κ²/3 = (16 cos φ − 7)/9, also ρ = 0,9993036858 (Rest gegen den Fit an die Seed-Massen 7·10⁻⁴²). Der Fit an die gemessenen Massen gibt 0,9993004; der Unterschied 3,3·10⁻⁶ ist die bekannte Abweichung der Messwerte von Koide (0,43σ in m_τ). δ_e aus einer Kubik ρ³ cos 3δ + (κ²ρ/2) cos δ = cos 3θ, θ = π/12 − φ, Klassen 12,7446°, 107,3378°, 132,6376° (und gespiegelt); Lage a und Vorzeichen s gehen in das Spektrum nicht ein. Eindeutigkeit: von 24 Lösungen hängen genau 6 stetig an ρ = 1 bei abgeschalteter Störung, 18 haben einen negativen Eigenwert und enden bei ρ ≠ 1; außer Klasse (H429) und Spiegelung keine Wahl. Nebenbefund: Das Raster aus H429 mit Startwerten bis 1,5 findet nur 20 der 24, mit ρ₀ = 2 und 2,5 alle. Die Kette (φ aus m_e/m_μ und K = ⅔ an der ungestörten Form, P aus φ, dann ρ und δ_e als Ausgabe) schließt ohne Zirkel. **Vorbehalt (K5):** K = ⅔ gilt im vollen Modell für M (N_M = 0), nicht für C allein (N_C = 1,26·10⁻², K_C = ⅔ − 4,66·10⁻⁴); die Begründungen von Z2 im Bestand (H386, H379, H380, H471, r63.7) beziehen sich auf den Kernzustand bei 45° beziehungsweise die ungestörte Form, die Lesart „Z2 und Z3 gelten für die volle Matrix“ ist eine Umdeutung von Z2 (Sache des Autors, nichts geändert). Für H495: die Beobachtung ρ = 0,9993 ist geklärt, es fehlt keine angepasste Zahl; die Nähe von δ zu 2/9 gehört weiter zur ungestörten Form. Nachträglich: geschlossene Form (16 cos φ − 7)/9, Fixpunkt der Selbstkonsistenz-Variante (0,04138, 4,6 Prozent neben φ, nur berichtet); nicht blind: c = ⅓. Grenzen: Wolfram-Erstlauf FindRoot auf falscher Wurzel (mit Newton behoben), Part::partw, k727b_out.txt aus drei Aufrufen von Hand übertragen und das .wl als Ganzes nicht erneut ausgeführt, berichtigte Zusatzausgaben in Python, erweitertes Startraster, K5-Fundstellen nur Textprüfung. Ordner `notes/research/hilbert_shift_felder_2026_11_24/rho_folge_oder_fit_h496/` (Vorab, Ergebnis, k727, k727b, Fundstellen). Noch in keiner Runde (H491 bis H496 gehören in v5-r30; nächste Runde v5-r30).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H497, k728 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP1 offen. Mögliche nächste Frage: Gilt die Begründung von Z2 aus S1 (H386: Frame-Tausch J_B auf dem Kern) auch für die volle Matrix mit P, das heißt ist P mit dem Tausch verträglich, sodass K = ⅔ für M folgt und nicht nur gelesen wird?

## 06.12.2026 · H495 (k726) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H495 widerlegt** (Vorab de938d4, teilweise nicht blind): Kein Kandidat ohne freien Parameter hat richtiges Vorzeichen und passende Größe für den Abstand 1,75·10⁻⁷ von δ* zu 2/9. C1 und C2 (Massen m_i(m_i)) haben das falsche Vorzeichen (−1,94·10⁻⁵ und −1,08·10⁻⁵ gegen nötig +9,83·10⁻⁶), C3 (gemeinsame Skala) das richtige, ist aber etwa 1900-mal zu groß (H154), C4 (Störung P bei ρ = 1, δ = 2/9) verfehlt die Massen um 2 bis 14 Prozent, in C5 wird ρ = 1 für keine Stärke t erreicht (ρ(t) − 1 überall negativ), kein gemeinsames t*. Für δ allein gibt es in zwei Klassen ein t* (0,039 und 0,046) mit ρ − 1 = −4,4·10⁻⁶, innerhalb der Unsicherheit aus m_τ (7,6·10⁻⁶); rückwärts bestimmt, wandert mit m_τ, zählt nicht. Mit drei frei angepassten Polmassen (ohne P): ρ₀ − 1 = −3,3·10⁻⁶, δ₀ − 2/9 = +2,5·10⁻⁶, beides innerhalb der Unsicherheit aus m_τ. Die Nähe zu 2/9 gehört zu den Polmassen. Für H494: Φ_e = K und Z2 gelten nicht exakt zugleich, keine Korrektur heilt das; φ bleibt Messzahl. **Beobachtung zum vollen Modell (nichts geändert, Sache des Autors):** P wirkt additiv auf die Matrix der geladenen Leptonen; der volle Fit (`solve_charged`) gibt ρ und δ_e frei und liegt bei ρ = 0,9993004 (K der ungestörten Form = ⅔ − 4,66·10⁻⁴) und δ_e 1,65·10⁻³ rad neben 2/9; Z2 und Z3 sind an der ungestörten Form (`phi_from_masses`, ρ = 1) definiert. ρ = 0,9993 steht als Zahl in H246, H272, H429, ist nirgends als Abweichung von K = ⅔ bewertet. Offene Buchführungsfrage: Benutzt das volle Modell zwei angepasste Zahlen (ρ, δ_e) statt der einen Messzahl φ, oder ist K = ⅔ der gemessenen Massen dort eine Folge? Grenzen: Literaturformeln (hep-ph/9803493, 0712.1419, 1910.09525) nur aus Zusammenfassungen, C2-Koeffizient teils aus dem Gedächtnis des Rechners, Hadronen grob, Entkopplung nicht gerechnet, k726b_out.txt von Hand übertragen, K4 Textprüfung. Ordner `notes/research/hilbert_shift_felder_2026_11_24/abstand_zwei_neuntel_h495/` (Vorab, Ergebnis, k726, k726b, Fundstellen). PR #777 gemergt (7785018). Noch in keiner Runde (H491 bis H495 gehören in v5-r30; nächste Runde v5-r30).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H496, k727 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), φ bleibt Messzahl, OP1 offen. Mögliche nächste Frage: Ist K = ⅔ der gemessenen Massen im vollen Modell (mit P) eine Folge oder ein Fit, das heißt lässt sich ρ = 0,9993 aus der Stärke von P herleiten (dann bliebe Z2 an der ungestörten Form eine Setzung mit Folge), oder braucht das volle Modell ρ als weitere angepasste Zahl?

## 06.12.2026 · H494 (k725) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H494 trägt teilweise** (Vorab f95d925, überwiegend nicht blind): Ohne Zählung sitzt H102 besser: Selbstbezug Φ_e = K (G3, γ = π/2 − 4/3, θ_e = 2/9) gibt m_τ = 1776,9665 MeV (+0,41σ), E4 (G2) 1776,9973 MeV (+0,75σ), Register (G1) 1777,134 MeV (+2,27σ); G4 fällt aus (1635,79 MeV). Nicht neu: G3 steht seit H166a im Bestand (δ* = 2/9 − 1,751·10⁻⁷), die Vorab-Notiz hatte H166a und H170 unter „Vorwissen geprüft“ nicht genannt (Lücke der Vorwissen-Prüfung). Bestimmung (ii) ist nicht unabhängig: Z3 ist bei exaktem K = ⅔ aus m_e/m_μ definiert, γ = 6φ ist der Koide-Punkt (m_τ = 1776,9690 MeV). Selbstbezug und exaktes K = ⅔ schließen sich bei Polmassen aus (etwa 438σ). K3: keine Herleitung einer Bindung (γ_M nachträglich, K gesetzt oder nachträglich, E4 ohne Bindung). Zufallsmaß: 264 Versuche, 2 Treffer in 1σ (derselbe Wert, G3), erwartet 0,016, nicht blind. Trennung 3σ: σ(m_τ) ≤ 0,056 (G1 gegen G3), 0,046 (G1 gegen G2), 0,010 MeV (G2 gegen G3), heute 0,09. Der Abstand von G2 zu (ii) ist 2,52σ (σ_φ = 7,8·10⁻⁷) beziehungsweise 1,23σ (1,6·10⁻⁶). H102 bleibt Test gegen künftige Daten. Ordner `notes/research/hilbert_shift_felder_2026_11_24/h102_ohne_zaehlung_h494/` (Vorab, Ergebnis, k725, k725b, Fundstellen). PR #776 gemergt (e4d63bd). Noch in keiner Runde (H491 bis H494 gehören in v5-r30).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H495, k726 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), φ bleibt Messzahl, OP1 offen. Mögliche nächste Frage: Kann der Abstand 1,75·10⁻⁷ zwischen δ* und 2/9 aus einer bekannten Korrektur kommen (Polmasse gegen andere Massendefinition, Maske ε), sodass Φ_e = K und K = ⅔ doch zusammen gelten?

## 06.12.2026 · H493 (k724) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H493 trägt teilweise** (Vorab a58a3d8, überwiegend nicht blind): Die lineare Fläche a = j aus H492 (E1) ist genau die halbe einseitige Rate k (der eine Zustand innen bei w = 0, sein Partner außen bei w = 2, beide Exponent k; exakt für k = 1 bis 8); die Zuordnung ist eindeutig (bei demselben Gewicht innen und außen liegt für kein w in [0, 2] etwas im Fenster, nur „beide k“). Die Fläche der gezählten Zustände im Sinn des Bestands bleibt der Casimir; eine einseitige Fläche steht nur als aufgezählte Lesung in H480. 4 ln 3 folgt als Stufe des Exponenten aus den in H486 gezählten Setzungen ohne weitere Setzung (Bekenstein–Hawking exakt), als Fläche nur mit der Lesung „Fläche = vierfacher Exponent der Zählung“, die C2 ersetzt. Bedingt darauf hat (A) neben m_W eine zweite Aussage (äquidistante Stufen 4 ln 3 und ω_M = ln 3·T_H in M); im Register v5.11.0 keine Zeile zu M, heute nicht messbar. Beobachtung K5 (Erkundung, nicht blind, kein Beleg): T der Kette liegt bei e^(2s) = −3, dem Wert der Quasinormal-Bedingung für Feldspin 0 und 2 (Literatur über Zusammenfassung des Abrufs belegt, nicht gegen den Volltext geprüft); Register −3,4386. Ordner `notes/research/hilbert_shift_felder_2026_11_24/flaeche_einseitige_rate_h493/` (Vorab, Ergebnis, k724, k724b, Fundstellen). PR #775 gemergt (9c87fb8). Noch in keiner Runde (H491 bis H493 gehören in v5-r30).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Fundstellen, Notizen Sonnet-Subagent.
- Nummern: nächste freie H494, k725 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP1 offen. Mögliche nächste Frage: Gibt der Bestand der Stelle T die Rolle der Quasinormalmoden (Leiter 2π(n + ½)·T_H aus den Abklingraten der Kette), oder ist −3 nur das Spiegelbild von +3?

## 06.12.2026 · H492 (k723) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H492 trägt teilweise** (nach dem Wortlaut der Vorab-Regel; Fall „mehrere Ergänzungen mit je einer Verletzung, verschiedene Beziehungen“ war nicht vorgesehen): Die Lesart ½ ln 3 (Kette H485–H490) lässt sich nicht ohne neue Setzung zu einem vollständigen Modellstand ergänzen. Das Verhältnis der Zählungen ist log₂ 3 = 1,585, B4 verlangt 1,864 (für β_A) beziehungsweise 5/3 (für die Geschwindigkeit ½); „β = Tiefe“ ersetzt B4. Weg E1 (lineare Fläche): γ_M = ln 3/π, M-Quant 4 ln 3, aber m_τ = 2082 MeV (H102 fällt) und Casimir ersetzt. Weg E4 (B4 und γ_T): γ_M = 0,237476, m_τ = 1776,997 MeV (z = +0,75), aber Zählung in M um 4,7·10⁻⁴ verletzt. Ein Treffer unter fünf, kein Beleg. Ordner `notes/research/hilbert_shift_felder_2026_11_24/lesart_vollstaendig_h492/` (Vorab cc430d3, Ergebnis, k723, k723b). PR #774 gemergt (0682a5c). Noch in keiner Runde (H491 bis H493 gehören in v5-r30).
- Arbeitsteilung: Hypothese, Kriterium, Vorwissen, Urteil Fable; Rechnung, Gegenprobe, Notizen Sonnet-Subagent.
- Nummern: nächste freie H493, k724 (gegen main und offene PRs prüfen). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen). Mögliche nächste Frage: Trägt H102 eine Lesart, in der γ_M nicht aus der Zählung kommt, oder ist die lineare Fläche von E1 die einseitige Rate aus H486?

## 06.12.2026 · H491 (k722) · Claude-Thread „OP1 als Innen- und Außenseite des Horizonts“

- **H491 trägt teilweise:** Zwischen Zählpostulat (β_sym = 0,5494056, m_W = 80,3615 GeV) und Alternativlesart ½ ln 3 (80,3572 GeV) trennt absehbar nur m_W (Abstand 4,3 MeV, heute 0,55σ; e⁺e⁻-Beschleuniger 9 bis 11σ). Ω_m und sin²θ₁₂ unterscheiden sich um 1,1·10⁻⁴. Die Kette H485–H490 legt außer β nichts fest. Ordner `notes/research/hilbert_shift_felder_2026_11_24/trennung_zwei_zahlen_h491/`. PR #773 gemergt (4b024d6). Noch in keiner Runde (nächste v5-r30).
- Beobachtung: Registerzeile H9 druckt 0,30862 (älteres β); mit β_R ergibt die Formel 0,308684 (innerhalb ± 0,00018). Register eingefroren, nicht geändert.
- Nummern: H492 und k723 inzwischen vergeben (siehe oben). Register und Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen).

## 06.12.2026 · Runde v5-r29 (H478–H490) · Claude-Thread „Companion-Runde v5-r29“

- **Runde v5-r29** eingebaut (Zweig `claude/project-thread-wivypz`, PR #771 gemergt als c82bfa8): Schicht `sec:v5-r29-wall-oneway-counting` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r29.1 bis v5-r29.13: H478 bis H490, dazu Bilanz), Ordner `notes/research/v5_r29_wand_einbahn_zaehlung/` (README, `rounds/v5_r29_round.tex`), Eintrag `layer-v5-r29-wall-oneway-counting` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r30), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege). Auftrag des Autors 06.12.2026.
- **Inhalt:** H478 widerlegt (Karte der Setzungen: drei getrennte Probleme, kein gemeinsamer Punkt). H479 trägt teilweise (in der Spiegel-Lesart D1 gilt W′ ⇔ Z2 und u² = 0; unter DW ruht kein reeller Kern-Strahl). H480 (a) Herleitung widerlegt, (b) Darstellung trägt (Casimir und glatt = Mittel über beide Seiten; Seitentausch = Konjugation; Teil E Tachyon am Horizont nur Erkundung). H481 widerlegt (richtungsneutrale Moden, 2j + 1, nicht der Kern). H482 bis H490 tragen teilweise (lichtartige Wand: zwei Enden; Fixpunkt P und Vierergruppe; Viertelphase keine Symmetrie; S6 als „abklingend“; Tiefe = Schub R → M, ½ ln 3 als Zählung mit Abklingraten; Summe 1 ⇔ Gewicht 2 bei Faktor 1/3; Einbahn-Wand, Einbahn ⇔ scharfe Frequenz von G; getragene Zustände = Gewicht-2-Paar). Gesetzt bleiben Bezug, Normierung, β = Tiefe, Spiegel-Lesart D1 bzw. S6 für Wand-Erzeuger, Wahl von J_B.
- **Seed-Liste:** gleich, 6 Zahlen, 1 Bit, 8 Setzungen. Register v5.9.0, v5.10.0 und v5.11.0 unverändert, OP1–OP5 offen (OP1 nicht geschlossen), ½ ln 3 nur Alternativlesart (nicht blind, H271). Keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.10.0) und „One Object, Three Frames“ (Entwurf nach 1.7.0) auf v5-r29 nachgezogen (Anhang „Nächste Fassung (in Vorbereitung)“ je Artikel neu angelegt; Artikel-PR, Merge nur mit Freigabe des Autors; Prüfbau Preprint 138 S. (0.10.0: 136), OOTF 101 S. (1.7.0: 99), je 0 Overfull, keine undefinierten Verweise; `release_check.py` 0 Fehler).
- Nummern: nächste Runde v5-r30; H478–H490 (k708–k721, dazu Erkundung k711) sind in v5-r29; nächste freie Nummern ab H491, k722 (gegen main und offene PRs prüfen). Die Vorab-Hashes von H478 (46f618b) und H479 (3bf8672) stehen so in den Ergebnis-Notizen, sind im Verlauf von main aber kein Objekt (Squash-Merges #757, #758).

## 05.12.2026 · Runde v5-r27 (H470–H477) · Claude-Thread „Zählregel S2 begründen (Opus)“

- **Runde v5-r27** eingebaut (Zweig `claude/project-thread-j6esit`): Schicht `sec:v5-r27-counting-weight-time` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r27.1 bis v5-r27.8: H470, H471, H472, H474, H475, H476, H473, H477, dazu Bilanz), Ordner `notes/research/v5_r27_zaehlregel_zeit/` (README, `rounds/v5_r27_round.tex`), Eintrag `layer-v5-r27-counting-weight-time` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r28), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege). Auftrag des Autors 05.12.2026 („baue beide offenen sachen in eine runde“).
- **Inhalt:** H470 widerlegt (S11-Zweig ≠ relative Orientierung B4). S2-Strang: H471 (Herleitung widerlegt, Darstellung trägt: Gewicht w, Koide lichtartig in (1, J)), H472 trägt teilweise (w ↦ 2 − w = Viertelphase, Z2), H474 trägt teilweise (Zahl 2 hergeleitet), H475 und H476 widerlegt (C1 = Seite (1 + J)/2 des Lichtrands). Zeit: H473 widerlegt (Zeit sperrt nur HS(0)), H477 trägt teilweise (zwei Zeitstufen, drei Kopien aus derselben Ursache).
- **Seed-Liste:** gleich, 6 Zahlen, 1 Bit, 8 Setzungen. Register v5.9.0 und v5.10.0 unverändert, OP1–OP5 offen, keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.9.0) und „One Object, Three Frames“ (Entwurf nach 1.6.0) auf v5-r27 nachgezogen (Artikel-PR, Merge nur mit Freigabe des Autors; Prüfbau Preprint 129 S., OOTF 97 S., 0 Overfull).
- Nummern: nächste Runde v5-r28; H470–H477 (k700–k707) sind in v5-r27; nächste freie Nummern ab H478, k708 (gegen main und offene PRs prüfen).

## 05.12.2026 · H477 Zeitstufen und drei Generationen · Claude-Thread „Drei Generationen aus den Zeitstufen herleiten (Opus)“

- **H477** (k707, Vorab 0d35c2e + Nachtrag e549f71, teilweise nicht blind, trägt teilweise): Stufen mit gemeinsamer Zeitrichtung sind zwei (1 + 1, 3 + 1), nicht drei; Zeitrichtungen = Kugel bzw. eine Einheit (S6); keine natürliche Bijektion zu den Kopien (0 Treffer). Die drei Kopien sind die drei Stellen je Umlauf, an denen der Fluss von G eine Symmetrie ist (t = 0, 4π/3, 8π/3; mit R(e₈), L(e₈) allein nur t = 0), und entstehen am ersten Schritt über 3 + 1 hinaus aus derselben Ursache (yx ≠ xy) wie das Ende der gemeinsamen Zeit. Seed-Liste gleich (6/1/8). Ordner `notes/research/hilbert_shift_felder_2026_11_24/zeitstufen_generationen_h477/`.
- Nummern: H477, k707 vergeben (H476/k706 im parallelen Zählregel-Thread). Noch in keiner Runde. Nächste freie ab H478, k708 (gegen parallele Threads prüfen).
- Mögliche nächste Frage: Für welche Mischungen a·L(e₈) + b·R(e₈) hat der Zeitfluss eine Symmetrie der Ordnung 3 (Bezug zu den Gewichten ½ : 1 von G, H288)?

## 05.12.2026 · H473 Zeitpfeil als Grenze bei 3 + 1 · Claude-Thread „Zeitpfeil als Grenze bei 3+1 Dimensionen prüfen (Opus)“

- **H473** (k703, Vorab e52b107, teilweise nicht blind, widerlegt): Zeitstrom und HC-Pfeil ab HS(1), Holonomie ab HS(2); kein Kriterium (S6, S10, drei Entropien) sperrt genau 3 + 1 → 1 + 1, die Zeit sperrt nur den Abstieg in HS(0). Nachträglich: 3 + 1 ist in der strengen Linkseinheit-Fassung die höchste Stufe mit gemeinsamer Zeitrichtung. Ordner `notes/research/hilbert_shift_felder_2026_11_24/zeitpfeil_dimension_h473/`. Seed-Liste gleich (6/1/8).
- Nummern: H473, k703 vergeben (H472/k702 im parallelen Thread „Zählregel S2“). Noch in keiner Runde (Kandidat v5-r27 mit H470–H472). Nächste freie Nummern ab H475, k705 (H474/k704 im Thread „Zählregel S2“; gegen parallele Threads prüfen).

## 05.12.2026 · Runde v5-r26 (H468, H469, S9 gestrichen) · Claude-Thread „Companion-Runde v5-r26“

- **Runde v5-r26** eingebaut (Zweig `claude/project-thread-co2g5b`, noch ohne PR): Schicht `sec:v5-r26-s9-bridge` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r26.1 und v5-r26.2: H468, H469, dazu Entscheidung, Berichtigungen, Bilanz), Ordner `notes/research/v5_r26_s9_bruecke/` (README, `rounds/v5_r26_round.tex`), Eintrag `layer-v5-r26-s9-bridge` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r27), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege).
- **Inhalt:** H468 trägt teilweise (sin δ_CP = −0,97989, 258,49° aus S6, S8, B4 ohne S9; Zeile H176 nur mit übertragener S8-Ablesung), H469 widerlegt (Ein-Feld-Form keine Stellung des vollen Modells; abgelöster Fit-Kandidat k373). Entscheidung des Autors 05.12.2026: S9 gestrichen, Brückenaussage zur Quarkseite. Berichtigungen: Etikett in H458 nur in Konvention F; Quadrant „≈ 282°“ im Register v5.10.0 ist 257,71°.
- **Seed-Liste:** 6 Zahlen, 1 Bit, 8 Setzungen (`Seed_Liste.md` bereits aktuell). Register v5.9.0 und v5.10.0 unverändert, OP4 offen, keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.9.0, 126 S.) und „One Object, Three Frames“ (Entwurf nach 1.6.0, 96 S.) stehen auf v5-r26 (H468, H469, S9 gestrichen und als Brückenaussage zur Quarkseite geführt, Seed-Liste 6/1/8, Ein-Feld-Zeile H176 keine Stellung des vollen Modells, Quadrant ≈ 282° berichtigt auf 257,71°, Berichtigung zu H458; Absatz „Die Setzung S9 als Brückenaussage …“ im Tests- bzw. Beta-Teil, Seed-Listen-Stellen, Anhang „Nächste Fassung“, Literatureintrag `layerv5r26` gepinnt auf d61ccde0 im Preprint); Versionen, DOIs und Register unverändert. Wiki: Abschnitt „Artikelstand v5-r26“ in `Forschungsstand`.
- Nummern: nächste Runde v5-r27; H468, H469 (k698, k699) sind in v5-r26; H470 (k700, S11-Zweig gegen B4, widerlegt) und H471 (k701, Casimir/glatt als ko-/kontravarianter Versatz und Koide als Tensor; Herleitung widerlegt, Darstellung trägt) sowie H472 (k702, zwei Gewichte w = 0/1, trägt teilweise) und H474 (k704, Gewicht 2 aus S1/S6, trägt teilweise; H473/k703 im Thread Zeitpfeil) sowie H475 (k705, nur der Kern zählt, widerlegt) und H476 (k706, Höchstgewicht als Lichtrand, widerlegt) noch in keiner Runde; H477/k707 im Thread „Drei Generationen aus den Zeitstufen“; nächste freie Nummern ab H478, k708 (gegen parallele Threads prüfen).

## 05.12.2026 · Runde v5-r25 (H460–H467, relative Orientierung hinter B4) · Claude-Thread „Companion-Runde v5-r25“

- **Runde v5-r25** eingebaut (Zweig `claude/project-thread-co2g5b`, noch ohne PR): Schicht `sec:v5-r25-b4-orientation` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r25.1 bis v5-r25.8: H460 bis H467, dazu Bilanz), Ordner `notes/research/v5_r25_b4_orientierung/` (README, `rounds/v5_r25_round.tex`), Eintrag `layer-v5-r25-b4-orientation` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r26), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege).
- **Inhalt:** H460 widerlegt (Drehrichtung in ψ verdeckte Wahl, nur relative Orientierung sichtbar), H461 trägt teilweise (σ_rel = b_R·b_I, +1 nur mit „ein g“ = Inhalt von B4), H462 widerlegt (W ≠ 0 = „ein g“ umgeschrieben), H463 widerlegt (kein Energiezweig für (Re, Im)), H464 widerlegt (Wörterbuch nicht ohne Wahl), H465 widerlegt (positive Energie nur S6; getrennte Hamiltonoperatoren; Berichtigung zu H463, Urteil bleibt), H466 widerlegt (keine Auswahlregel; Orientierung und Klasse j = relatives S₃-Element), H467 widerlegt (Überlapp-Minimum = Phasengleichheit umgeschrieben; K4 für Z01 erfüllt).
- **Bilanz:** Keine der acht Prüfungen legt das relative S₃-Element aus dem Bestand fest; B4 bleibt die Wahl eines relativen S₃-Elements; Streichung von B2 bleibt und ruht darauf. Seed-Liste **6 Zahlen, 1 Bit, 9 Setzungen** unverändert. Offen für den Autor: die Wörter „trägt teilweise“ bei H461 sowie „widerlegt“ bei H460/H465 gegen die Vorschläge „trägt teilweise“ der Vorab-Regeln.
- Register v5.9.0 und v5.10.0 unverändert, OP4 offen, keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.9.0, 125 S.) und „One Object, Three Frames“ (Entwurf nach 1.6.0, 95 S.) stehen auf v5-r25 (H460–H467, B4 als relatives S₃-Element, Seed-Liste 6/1/9; Absatz „Relative Orientation hinter B4“ im Tests- bzw. Beta-Teil, Seed-Listen-Stellen, Anhang „Nächste Fassung“, Literatureintrag `layerv5r25` gepinnt auf d9b92163 im Preprint); Versionen, DOIs und Register unverändert. Wiki: Abschnitt „Artikelstand v5-r25“ in `Forschungsstand`.
- Nummern: nächste Runde v5-r26; H460–H467 sind in v5-r25 enthalten; H468 (k698, S9 nach B2-Streichung, trägt teilweise; Streichung von S9 beim Autor) und H469 (k699, Ein-Feld-Zeile H176 ohne S9, widerlegt; Vorbehalt bleibt; danach S9 durch Entscheidung des Autors gestrichen, Seed-Liste 6/1/8) noch in keiner Runde; nächste freie Nummern ab H470, k700 (gegen parallele Threads prüfen).

## 05.12.2026 · Runde v5-r24 (H455–H459, Lesarten hinter B4) · Claude-Thread „Companion-Runde v5-r24“

- **Runde v5-r24** eingebaut (Zweig `claude/project-thread-co2g5b`, noch ohne PR): Schicht `sec:v5-r24-b4-readings` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r24.1 bis v5-r24.5: H455 bis H459, dazu Bilanz), Ordner `notes/research/v5_r24_b4_lesarten/` (README, `rounds/v5_r24_round.tex`), Eintrag `layer-v5-r24-b4-readings` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r25), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege).
- **Inhalt:** H455 widerlegt (kein Sektor-Transport aus dem Bestand legt t fest, jeder zulässige erhält t, J_B unzulässig), H456 widerlegt (S8 mit einem i gibt im Re-Sektor die Ablesebeziehung, nicht das feste Im-Vorzeichen; Zweig, nicht Klasse; gezählt wird nach Massenrang), H457 widerlegt (Objekt der Ablesung Strom/Feld und Zweig folgen nicht aus dem Bestand; t = 0 eindeutig nur über „Ort 0 trägt die schwerste Kopie“, das Z5/H263 zurückgibt), H458 trägt teilweise nach Wortlaut (Feld-Lesart t = 2 mit Reihenfolge g ≥ 7,5σ daneben; (2, −, s_b = −1) ist die gespiegelte Z01, δ_CP 258,5°; mit der Bahn bleibt t = 0, rückwärts bestimmt), H459 trägt teilweise (von der Vorab-Regel nicht abgedeckt; die Bahn trennt g/g⁻¹ allein über das Vorzeichen von G in ψ; die gespiegelte Lösung ist das K-Bild des −G-Partners, nicht von Z01).
- **Bilanz:** B4 (t ∈ ℤ₃) ist eine echte Setzung; t = 0 nur über Übertragungen, die Z5/H263 zurückgeben; Feld-Lesart durch Daten und Bahn ausgeschlossen, t = 0 rückwärts bestimmt; der Bahn-Ausschluss von g⁻¹ ruht auf der Hand von G im ψ-Faktor (H300) und auf B4, nicht auf S6 allein; Streichung von B2 bleibt mit diesem Vermerk. Seed-Liste **6 Zahlen, 1 Bit, 9 Setzungen** unverändert. Offen für den Autor: die Wörter „trägt teilweise“ bei H458 (strenge Lesart von K2 gäbe „widerlegt“) und H459 (Fall von der Regel nicht abgedeckt).
- Register v5.9.0 und v5.10.0 unverändert, OP4 offen, keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.9.0, 124 S.) und „One Object, Three Frames“ (Entwurf nach 1.6.0, 93 S.) stehen auf v5-r24 (H452–H459, Z5 als Bit B4, B4 echte Setzung, t = 0 rückwärts bestimmt, Seed-Liste 6/1/9; Absatz „Z5 als Bit B4 und die Lesarten dahinter“ im Tests- bzw. Beta-Teil, Seed-Listen-Stellen, Anhang „Nächste Fassung“, Literatureinträge `layerv5r23` (gepinnt auf 2c9a65fa) und `layerv5r24` (gepinnt auf 1f7fa765, Merge von PR #726) im Preprint); Versionen, DOIs und Register unverändert, 0 Overfull, keine undefinierten Verweise. Wiki: ein Abschnitt „Artikelstand v5-r24“ in `Forschungsstand`.
- Nummern: nächste Runde v5-r25; H455–H459 sind in v5-r24 enthalten; H460 (k690, Drehrichtung in ψ, widerlegt; relative Orientierung gehört zu B4) und H461 (k691, gemeinsame Hand G, trägt teilweise; relative Orientierung = ein g = B4) und H462 (k692, Kopplung W ≠ 0, widerlegt; W ≠ 0 = ein g) und H463 (k693, Energiezweig, widerlegt; Bilanz: relative Orientierung = Teil von B4) und H464 (k694, Wörterbuch Sektor ↔ Teilchen, widerlegt; Spannung in Lesart positive Energie) und H465 (k695, positive Energie, widerlegt; Energie keine Auswahlregel, Berichtigung zu H463) und H466 (k696, Auswahlregel diskrete Wahlen, widerlegt; Orientierung + j = S₃-Element) und H467 (k697, Überlapp-Grundenergie, widerlegt; Bilanz H460–H467) vergeben, noch in keiner Runde; nächste freie Nummern ab H468, k698 (gegen parallele Threads prüfen).

## 05.12.2026 · Runde v5-r23 (H452–H454, Z5 als Bit B4) · Claude-Thread „Companion-Runde v5-r23“

- **Runde v5-r23** eingebaut (Zweig `claude/project-thread-co2g5b`, noch ohne PR): Schicht `sec:v5-r23-copy-assignment-b4` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r23.1 bis v5-r23.4: H452, H453, H454, Führung von Z5 als B4), Ordner `notes/research/v5_r23_zuordnung_b4/` (README, `rounds/v5_r23_round.tex`), Eintrag `layer-v5-r23-copy-assignment-b4` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r24), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege).
- **Inhalt:** H452 widerlegt nach dem Wortlaut (K4; Ebenen-Zuordnung von C1 folgt aus Prüfgleichung auf Stufe 0, S3, H264; drei Re-Klassen j_eff, nur j_eff = 0 trifft Z01), H453 widerlegt (ohne Z5 ist t in 0 von 9 Varianten eindeutig), H454 trägt teilweise (Z5 ist eine diskrete Wahl t ∈ ℤ₃, 3 Möglichkeiten nach der Bahn, 1 im Datenfenster). Entscheidung des Autors: Z5 als Bit B4, Seed-Liste **6 Zahlen, 1 Bit, 9 Setzungen**; Vorbehalt: t = 0 nicht aus dem Bestand hergeleitet, Streichungen von B1 und B2 hängen daran; OP4 offen.
- Register v5.9.0 und v5.10.0 unverändert, keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint und „One Object, Three Frames“ stehen auf v5-r22; damals noch nicht auf v5-r23 (inzwischen auf v5-r24, siehe oben).
- Nummern: nächste Runde v5-r24; H452–H454 sind in v5-r23 enthalten; H455 (k685, Sektor-Transport und t = 0, widerlegt; B4 bleibt) und H456 (k686, S8 und Zählung im Re-Sektor, widerlegt; Feld-Lesart gäbe t = 2) und H457 (k687, Strom oder Feld, widerlegt; B4 echte Setzung) und H458 (k688, Feld-Lesart t = 2 gegen Daten, trägt teilweise; t = 0 rückwärts bestimmt) und H459 (k689, Bahn gegen Spiegel, trägt teilweise; Ausschluss g⁻¹ ruht auf Hand von G und B4) vergeben, noch in keiner Runde; nächste freie Nummern ab H460, k690 (gegen parallele Threads prüfen).

## 05.12.2026 · Runde v5-r22 (H450–H451, B1 gestrichen) · Claude-Thread „Companion-Runde v5-r22“

- **Runde v5-r22** eingebaut (Zweig `claude/project-thread-co2g5b`, PR): Schicht `sec:v5-r22-plane-b1` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r22.1 bis v5-r22.3: H450, H451, Streichung B1), Ordner `notes/research/v5_r22_ebene_b1/` (README, `rounds/v5_r22_round.tex`), Eintrag `layer-v5-r22-plane-b1` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r23), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege).
- **Inhalt:** H450 trägt teilweise (teils nicht blind; Ebene = S₃-Dublett von G_anti, jede äquivariante Kopien-Kopplung liegt darin, keine exakt bei a ≡ 0; K5 nicht erfüllt), H451 trägt (nicht blind; Versatz-Lesart folgt aus Z4 und S3, Kraft braucht V = cos 6δ, Knotenkopie nicht affin, ganzes o verletzt den Baum um ≥ 20σ). Entscheidung des Autors: B1 gestrichen, Seed-Liste **7 Zahlen, 0 Bits, 9 Setzungen**; Vorbehalt P(o_Baum) = 0 als Form von S3 offen benannt; OP4 offen.
- Register v5.9.0 und v5.10.0 unverändert, keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.9.0, 122 S.) und „One Object, Three Frames“ (Entwurf nach 1.6.0, 93 S.) stehen auf v5-r22 (H450, H451, B1 gestrichen, Seed-Liste 7/0/9; je ein Absatz im Tests- bzw. Beta-Teil, Seed-Listen-Stellen, Anhang „Nächste Fassung“, Literatureintrag `layerv5r22` im Preprint, gepinnt auf 9f769d6a); Versionen, DOIs und Register unverändert, 0 Overfull, keine undefinierten Verweise. Wiki: ein Satz in `Forschungsstand`.
- Nummern: nächste Runde v5-r23; H450 und H451 sind in v5-r22 enthalten; H452 (k682, Lesart C1, widerlegt nach Wortlaut K4, Ebenen-Zuordnung hergeleitet) und H453 (k683, Klasse j ohne Z5, widerlegt) und H454 (k684, Z5 ist diskrete Wahl t ∈ ℤ₃, trägt teilweise; Marc 05.12.: Z5 jetzt Bit B4, Seed-Liste 6/1/9) vergeben, noch in keiner Runde; nächste freie Nummern ab H455, k685 (gegen parallele Threads prüfen).

## 05.12.2026 · Runde v5-r21 (H446–H449, B2 gestrichen) · Claude-Thread „Companion-Runde v5-r21“

- **Runde v5-r21** eingebaut (Zweig `claude/project-thread-co2g5b`, Draft-PR): Schicht `sec:v5-r21-b2-order` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r21.1 bis v5-r21.7: H446–H449, zwei Berichtigungen, Streichung B2), Ordner `notes/research/v5_r21_b2_reihenfolge/` (README, `rounds/v5_r21_round.tex`), Eintrag `layer-v5-r21-b2-order` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r22), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege).
- **Inhalt:** H446 trägt teilweise (schwach; B2 hängt nicht an SÂ), H447 trägt teilweise (j = Zuordnung Kopie ↔ Kante, j = 0 mit H263), H448 widerlegt (Prüfgleichung legt nur das Strom-Vorzeichen fest, Reihenfolge g/g⁻¹ bleibt), H449 trägt teilweise (Spannung κ aufgelöst, unter S6, S8, H263 nur g, s_b = +1). Berichtigt: H446 Befund 1, Lesart von H447. Entscheidung des Autors: B2 gestrichen, Seed-Liste **7 Zahlen, 1 Bit, 9 Setzungen**; Lesarten offen benannt (Prüfgleichung im Re-Sektor, Lesart C1); Status Folgerung, rückwärts geprüft, nicht blind; OP4 offen.
- Register v5.9.0 und v5.10.0 unverändert, keine Veröffentlichung, kein Zenodo-Schritt.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.9.0, 121 S.) und „One Object, Three Frames“ (Entwurf nach 1.6.0, 92 S.) auf Stand v5-r21 (H446–H449, Seed-Liste 7/1/9, B2 gestrichen, Berichtigungen H446/H447; je Absatz im Tests- bzw. Beta-Teil, Seed-Listen-Stellen, Anhang „Nächste Fassung“, Literatureintrag `layerv5r21` im Preprint); Versionen, DOIs und Register unverändert, 0 Overfull, keine undefinierten Verweise. Wiki: ein Satz in `Forschungsstand`.
- Nummern: nächste Runde v5-r22; H449 ist in v5-r21 enthalten; H450 (k680, Ebene B1, trägt teilweise) und H451 (k681, Versatz gegen Kraft, trägt) vergeben, B1 auf Entscheidung des Autors gestrichen (Seed-Liste 7 Zahlen, 0 Bits, 9 Setzungen), noch in keiner Runde; nächste freie Nummern ab H452, k682 (gegen parallele Threads prüfen).

## 05.12.2026 · B2 gestrichen (Entscheidung des Autors nach H449) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **Seed-Liste neuer Stand: 7 Zahlen, 1 Bit, 9 Setzungen** (B2 gestrichen). B2 folgt aus S6, S8, Z5/H263 mit Prüfgleichung im Re-Sektor und Lesart C1 (beide als Bestand gezählt, offen vermerkt). sin δ_CP = −0,980 ist Folgerung, rückwärts geprüft, nicht blind; Partner nur mit −G oder anderer Kopie-Kante-Zuordnung. OP4 bleibt offen.
- Wiki nachgezogen (Offene-Probleme, Forschungsstand); Seed-Liste im Commit davor. Keine Companion-Runde, Register unverändert, kein Zenodo-Schritt.
- **Nächste freie Nummern H450, k680** (gegen parallele Threads prüfen). H446–H449 und die B2-Streichung stehen noch in keiner Companion-Runde; nächste Runde v5-r21.
- **Nächster Schritt:** Runde v5-r21 mit H446–H449 und der B2-Streichung einbauen (Seed-Liste dort: 7 Zahlen, 1 Bit, 9 Setzungen).

## 05.12.2026 · H449 (k679) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H449** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/spannung_kappa_h449/`, `Vorab_H449.md` vor der Rechnung, `Ergebnis_H449.md`, Skripte `k679_spannung_kappa_h449.py`, `k679b_gegenprobe.wl`): trägt teilweise. Mit echten Kommutator-Strömen sind Feld- und Stromebene der Prüfgleichung dieselbe Gleichung, die Spannung κ = 1/κ = 2 ist aufgelöst (Artefakt); H446 Befund 1 berichtigt (Gerade nicht erzwungen). Unter S6, S8, H263 und Prüfgleichung nur Reihenfolge g, s_b = +1, kein Partner. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen); Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Stand B2 nach H449:** Der Partner (s_b = −1) braucht −G oder eine andere Kopie-Kante-Zuordnung als H263. B2 ist keine Wahl neben S6 und Z5/H263 mehr, wenn die Prüfgleichung im Re-Sektor (wie hinter S4) und die Lesart C1 (Re-Felder mit Phase δ_ν/2, Ströme als Kommutatoren) als Bestand zählen. Bilanz H446–H449 in `Ergebnis_H449.md`.
- **Nächster Schritt:** Entscheidung bei Marc: B2 als hergeleitet zählen (Bits 2 → 1) oder nicht?
- Zuletzt vergeben H449, k679; **nächste freie Nummern H450, k680** (gegen parallele Threads prüfen). H446–H449 noch in keiner Companion-Runde; nächste Runde v5-r21.

## 05.12.2026 · H448 (k678) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H448** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/h264_vorzeichen_re_h448/`, `Vorab_H448.md` vor der Rechnung, `Ergebnis_H448.md`, Skripte `k678_h264_vorzeichen_re_h448.py`, `k678b_gegenprobe.wl`): widerlegt. Die Prüfgleichung (λ > 0) legt im Re-Sektor nur das Strom-Vorzeichen fest (unsichtbar in der Lage), nicht die Positionsreihenfolge g/g⁻¹. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen); Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Stand B2 nach H448:** B2 = Positionsreihenfolge der Re-Phasen relativ zur Ebene (berichtigt die Lesart von H447: nicht das H264-Vorzeichen). Bilanz H446–H448 in `Ergebnis_H448.md`; offen zusätzlich die Spannung κ = 1 (Z01) gegen κ = 2 (Prüfgleichung an der Stromebene), nur beobachtet.
- **Nächster Schritt:** Weggabel bei Marc (ob die Frage in einer Zerlegung ohne Umlaufrichtung verschwindet oder B2 als Bit bleibt; Spannung κ prüfen oder nicht).
- Zuletzt vergeben H448, k678; **nächste freie Nummern H449, k679** (gegen parallele Threads prüfen). H446–H448 noch in keiner Companion-Runde; nächste Runde v5-r21.

## 04.12.2026 · H447 (k677) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H447** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/reihenfolge_re_stroeme_h447/`, `Vorab_H447.md` vor der Rechnung, `Ergebnis_H447.md`, Skripte `k677_reihenfolge_re_h447.py`, `k677b_gegenprobe.wl`): trägt teilweise. Klasse j = Zuordnung Kopie ↔ Kante, mit H263 j = 0 (keine eigene Wahl mehr); Umkehr der Reihenfolge = Konjugation ∘ Zeitumkehr ∘ Klassen-Spiegel; unter S6, Ebene S, H263, H264 genau eine Konfiguration mit s_b = +1, kein exakter Partner. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen); Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Stand B2 nach H447:** B2 = Orientierung der Re-Ströme relativ zur Ebene (H264-Vorzeichen im Re-Sektor), Umbenennung, kein Wegfall. Bilanz H446/H447 (zweimal „trägt teilweise“ in Folge) steht in `Ergebnis_H447.md`; das Ziel s_b = +1 ist eine Datenforderung.
- **Nächster Schritt:** Weggabel bei Marc (ob die Frage in einer Zerlegung ohne Ströme verschwindet oder B2 als Bit bleibt).
- Zuletzt vergeben H447, k677; **nächste freie Nummern H448, k678** (gegen parallele Threads prüfen). H446 und H447 noch in keiner Companion-Runde; nächste Runde v5-r21.

## 04.12.2026 · H446 (k676) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H446** (Marc Karte „Ströme auf Fano-Geraden gegen SÂ“; Vorab `Vorab_H446.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/strom_gerade_sa_h446/`, `Ergebnis_H446.md`, Skripte `k676_strom_gerade_sa_h446.py`, `k676b_gegenprobe.wl`): trägt teilweise (schwach). B2 hängt nicht an SÂ (S4): Lage a(φ) und s_b sind in (N) und (G) gleich, jede Fano-Gerade wirkt gleich; mit der Prüfgleichung in beiden Sektoren liegt der Re-Sektor an der Stromebene auf einer Fano-Geraden, der Im-Sektor an der Feldebene in (N). Der Partner ist in keiner der 48 Konfigurationen ein exakter Treffer. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen); Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Stand B2 nach H446:** offen genau die Reihenfolge der Re-Ströme g/g⁻¹ (an die Ebene gekoppelt) und die Klasse j im Re-Sektor.
- **Nächster Schritt:** Weggabel bei Marc (Entscheidung, wie B2 weiter angegangen wird).
- Zuletzt vergeben H446, k676; **nächste freie Nummern H447, k677** (gegen parallele Threads prüfen). H446 noch in keiner Companion-Runde; nächste Runde v5-r21.

## 04.12.2026 · Runde v5-r20 (H441–H445) · Claude-Thread „Companion-Runde v5-r20“

- **Runde v5-r20** eingebaut (Zweig `claude/project-thread-y8yvuo`): Schicht `sec:v5-r20-leak-chiral` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r20.1 bis v5-r20.5), Ordner `notes/research/v5_r20_leck_chiral/` (README, `rounds/v5_r20_round.tex`), Eintrag `layer-v5-r20-leak-chiral` in `qam/editions/v5_research_notes.json`, AGENTS.md (nächste Runde v5-r21), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Wiki-Pflege).
- **Inhalt:** H441 trägt teilweise (Profil 1/r nur mit Lesart Punktquelle, Länge nur mit Γ), H442 widerlegt (Γ = m nur in der Chiralitätsbasis; chirale Drehung = Dualitätsdrehung), H443 trägt teilweise (Chiralitätssprung, Γ = m keine Setzung, Bindung zweiter Ordnung bei positiver Energie abstoßend), H444 trägt teilweise (Paar bindet im Triplett aus erster Ordnung; Felder sind Dipol-Bilinear), H445 trägt teilweise (Ladung sieht den Sprung nicht, Dipol-Bindung abstoßend ∝ r⁻⁶, Länge ~ α^{1/3}/m; Lesart „Punktquelle mit κ = α“ abgelöst, 1,41 fm entfällt). Keine anziehende Leck-Kraft zwischen Teilchen positiver Energie; OP5 offen (r56).
- Register v5.9.0 und v5.10.0 unverändert, Seed-Liste unverändert (7 Zahlen, 2 Bits, 9 Setzungen), keine Veröffentlichung, kein Zenodo-Schritt.
- **Prüfung:** Guard-Linter 0 Treffer; kein pdflatex in dieser Umgebung, LaTeX-Build offen (nur Klammer-/Umgebungs-/Referenzprüfung); CI-Build auf dem Zweig starten.
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.9.0) und „One Object, Three Frames“ (Entwurf nach 1.6.0) auf Stand v5-r20 (H441–H445; v5-r19 bereits enthalten), je Anhang „Nächste Fassung (in Vorbereitung)“, inkl. Korrektur der Anziehung/Länge aus H440/H441 (H445); Versionen, DOIs und Register unverändert, kein Zenodo-Schritt. QAM-Paper nicht betroffen.
- Nummern: nächste Runde v5-r21; H445 ist in v5-r20 enthalten, H446 nicht; k675 ist die letzte vergebene k-Nummer dieses Strangs.

## 04.12.2026 · Runde v5-r19 (H421–H440) · Claude-Thread „Companion-Runde v5-r19“

- **Runde v5-r19** eingebaut (Zweig `claude/project-thread-co2g5b`, Draft-PR): Schicht `sec:v5-r19-b2-leak` am Ende von `sources/research/parts/v5-research-layers.tex` (Theoremlets v5-r19.1 bis v5-r19.19), Ordner `notes/research/v5_r19_b2_leck/` (README, `rounds/v5_r19_round.tex`), Eintrag `layer-v5-r19-b2-leak` in `qam/editions/v5_research_notes.json`, AGENTS.md (Rundenliste, nächste Runde v5-r20), Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege).
- **Inhalt in drei Strängen:** (1) vierter Bereich H421–H425 (Brücke 45° exakt, Massenordnung legt Start fest, ein Klammerungs-Bit ⇔ sign(c) mit Lesart „Ankunft“); (2) Bit B2 und Vorzeichen von δ_CP H426–H435, H437 (B2 = R∘K, Klasse des geladenen Sektors hergeleitet H430, +G und S6 schließen den exakten Partner aus, offen Ebenen-Zuordnung je Sektor und Klasse j im Re-Sektor); (3) Leck M↔T H436, H438, H439, H440 (Dualitätsdrehung unsichtbar, J_B-Sprung tauscht Impuls, kein Vorzeichen ohne σ, keine mittlere Kraft erster Ordnung; Schwankungen zweiter Ordnung binden mit festem Vorzeichen, Kraft und Skala brauchen gesetzte Γ und Profil).
- Register v5.9.0 und v5.10.0 unverändert, Seed-Liste unverändert (7 Zahlen, 2 Bits, 9 Setzungen), keine Veröffentlichung, kein Zenodo-Schritt. H438–H440 stammen aus PR #700 (inzwischen gemergt, die Ordner liegen auf main und werden in der Runde nur zitiert).
- **Artikel-Stand:** Deutscher Preprint (Entwurf nach 0.9.0, 120 S.) und „One Object, Three Frames“ (Entwurf nach 1.6.0, 90 S.) auf Stand v5-r19 (H421–H440), je Anhang „Nächste Fassung (in Vorbereitung)“; Versionen, DOIs und Register unverändert, kein Zenodo-Schritt. QAM-Paper nicht betroffen.
- Nummern: nächste Runde v5-r20; H440 ist in v5-r19 enthalten, H441 nicht; H-/k-Nummern gegen `origin/main` und parallele Zweige prüfen.

## 04.12.2026 · H445 (k675) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H445** (Marc Karte „Ladung und Dipol trennen“; Ordner `notes/research/hilbert_shift_felder_2026_11_24/ladung_dipol_h445/`): trägt teilweise. Gordon: Ladung vertauscht mit H = mX (kein Leck), nur Polarisation P verbindet Energiezweige; Dipol-Bindung 2. Ordnung abstoßend +3α²/(16m₁²m₂²(m₁+m₂)r⁶); Länge r*³ = α/(m₁m₂(m₁+m₂)) (e 59 fm), 1,41 fm entfällt; Lesart Punktquelle κ = α abgelöst. Bilanz H436–H445 im Ergebnis. Seed-Liste gleich. H441–H445 gehören in Runde v5-r20.
- Zuletzt hier vergeben H445, k675; **nächste freie Nummern ab H446, k676** (gegen parallele Threads prüfen).

## 04.12.2026 · H444 (k674) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H444** (Marc Karte „Teilchen-Antiteilchen-Paar“; Ordner `notes/research/hilbert_shift_felder_2026_11_24/teilchen_antiteilchen_h444/`): trägt teilweise. Triplett bindet (Dirac-See −2α/r, C −α/r), Singulett abgestoßen; Leck in der Summe sichtbar (u₁ = u₂ Gleichtakt). Nachträglich: Tensor-Bilinear = Dipolfeld, Lesart Punktquelle κ = α passt nicht. Seed-Liste gleich. H441–H444 gehören in Runde v5-r20.
- Zuletzt hier vergeben H444, k674; **nächste freie Nummern ab H445, k675** (gegen parallele Threads prüfen).

## 04.12.2026 · H443 (k673) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H443** (Marc Karte „Chiralitätssprung statt J_B“; Ordner `notes/research/hilbert_shift_felder_2026_11_24/chiralitaetssprung_h443/`): trägt teilweise. E = −Y⊗σ, B = X⊗σ, Kopplung (κ/r)(X₁X₂+Y₁Y₂)(σ₁·σ₂); Γ = m ohne Setzung, Länge α/(m₁+m₂); Bindung 2. Ordnung bei positiver Energie abstoßend, anziehend nur im Paarzweig; Leck sichtbar in u. Seed-Liste gleich. H441–H443 gehören in Runde v5-r20.
- Zuletzt hier vergeben H443, k673; **nächste freie Nummern ab H444, k674** (gegen parallele Threads prüfen).

## 04.12.2026 · H442 (k672) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H442** (Marc Karte „Γ an Massenskala binden“; Ordner `notes/research/hilbert_shift_felder_2026_11_24/gamma_masse_h442/`): widerlegt. Chirale Drehung = Dualitätsdrehung (2θ); Masse = Sprungamplitude nur zwischen Chiralitäten, J_B linear nur als γ⁰e^{iπ/4γ₅}, kein fester Faktor. Nachträglich Klein-Gordon-Form −V²/(2m) bei einem springenden Paar. Seed-Liste gleich. H441 und H442 gehören in Runde v5-r20.
- Zuletzt hier vergeben H442, k672; **nächste freie Nummern ab H443, k673** (gegen parallele Threads prüfen).

## 04.12.2026 · H441 (k671) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H441** (Marc Karte „Abstandsprofil im Bestand suchen“; Ordner `notes/research/hilbert_shift_felder_2026_11_24/abstandsprofil_h441/`): trägt teilweise. Mit Lesart Punktquelle J = κ/r (κ = α), Kraft anziehend, Länge nur ℓ = α/(2Γ). Bilanz H436–H441 in der Ergebnis-Notiz. Seed-Liste gleich; Wiki nachgezogen. PR #700 (H438–H440) gemergt.
- Zuletzt hier vergeben H441, k671; **nächste freie Nummern ab H442, k672** (gegen parallele Threads prüfen).

## 04.12.2026 · H440 (k670) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H440** (Marc Karte „Schwankungen zweiter Ordnung“; Ordner `notes/research/hilbert_shift_felder_2026_11_24/schwankung_zweite_ordnung_h440/`): trägt teilweise. W = 4p₁·p₂ + 4s₁s₂ q₁·q₂, Bindung −J²/(4Γ) immer negativ, kein mittlerer Impuls; Kraft nur mit gesetztem Profil, Γ gesetzt. Bilanz H436–H440 in der Ergebnis-Notiz. Seed-Liste gleich; Wiki nachgezogen.
- Zuletzt hier vergeben H440, k670; **nächste freie Nummern ab H441, k671** (gegen parallele Threads prüfen).

## 04.12.2026 · H439 (k669) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H439** (Marc Karte „Vorzeichen aus der Lage suchen“; Ordner `notes/research/hilbert_shift_felder_2026_11_24/vorzeichen_lage_h439/`): trägt teilweise. Vorzeichen nur als σ·sign(c)·r_A (σ neu), Hand von G scheidet aus, mittlere Kraft null (J_B² = 1). Bilanz H436–H439 in der Ergebnis-Notiz. Seed-Liste gleich; Wiki nachgezogen.
- Zuletzt hier vergeben H439, k669; **nächste freie Nummern ab H440, k670** (gegen parallele Threads prüfen). H436, H438, H439 sollen in die Runde v5-r19 (baut der Seed-Thread).

## 04.12.2026 · H438 (k668) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H438** (Marc Karte „J_B-Sprung als Austausch“; Vorab `Vorab_H438.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/jb_sprung_austausch_h438/`, `Ergebnis_H438.md`, Skripte `k668_jb_sprung_h438.py`, `k668b_gegenprobe.wl`): widerlegt (K1, K2 erfüllt; K3, K4 verfehlt). J_B = D ∘ Schub(2η_M), Austausch b_3·u zwischen M und T = J_B(M), Vorzeichen −cos ϑ frei, Rate gesetzt, keine Länge. Bilanz H436/H438 in der Ergebnis-Notiz. Seed-Liste gleich; Wiki nachgezogen. H437/k667 gehören dem Seed-Thread.
- Zuletzt hier vergeben H438, k668; **nächste freie Nummern ab H439, k669** (gegen parallele Threads prüfen). H418–H438 noch in keiner Companion-Runde.

## 04.12.2026 · H437 (k667) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H437** (Vorab `Vorab_H437.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/neutral_als_strom_h437/`, `Ergebnis_H437.md`, Skripte `k667_neutral_als_strom_h437.py`, `k667b_gegenprobe.wl`): widerlegt. Die Ströme der geladenen Felder bilden ein assoziatives Tripel auf einer Fano-Geraden (Assoziator 0), die Kopien (neutrale Felder) nicht (Assoziator 2); kein Automorphismus, Rest 1. Nur mit Richtungsetikett und −G im Re-Sektor (gegen S6) passt der Phasenvergleich. Bilanz B2 H426–H437 im Ergebnis: zwölf Tests, offen genau Ebenen-Zuordnung je Sektor und Klasse j. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), H437- und B2-Zeile ergänzt. Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- H436/k666 gehört dem Leck-Thread (H438/k668 vergeben auf `claude/project-thread-y8yvuo`). Zuletzt vergeben H437, k667; **nächste freie Nummern H439, k669** (gegen parallele Threads prüfen). H418–H437 (ohne H436) noch in keiner Companion-Runde. Nächste Runde v5-r19.

## 04.12.2026 · H436 (k666) · Claude-Thread „Energie-Leck zwischen Materie- und Dual-Frame prüfen“

- **H436** (Vorab `Vorab_H436.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/leck_m_t_h436/`, `Ergebnis_H436.md`, Skripte `k666_leck_h436.py`, `k666b_gegenprobe.wl`): widerlegt (K1, K2 erfüllt; K3, K4 verfehlt). Leck M ↔ T = Dualitätsdrehung, Rückleck = J_B-Bild (S1), u, E × B und Spannungstensor exakt erhalten, für M zweite Ordnung sichtbar, keine Skala. Seed-Liste gleich; Wiki (Forschungsstand, Offene Probleme) nachgezogen. H435/k665 gehören dem Seed-Thread.
- Zuletzt vergeben H436, k666; **nächste freie Nummern H437, k667** (gegen parallele Threads prüfen). H418–H436 noch in keiner Companion-Runde.

## 04.12.2026 · H435 (k665) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H435** (Vorab `Vorab_H435.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/lesart_c1_h435/`, `Ergebnis_H435.md`, Skripte `k665_lesart_c1_h435.py`, `k665b_gegenprobe.wl`): trägt teilweise. Der Faktor ½ in Z01 ist Feld gegen Strom: Z01 lebt auf der Stromebene, der Re-Fluss liefert ein Feld. κ = 1 trifft nur, wenn der Re-Sektor die Flussphase als Strom liest; dieselbe Regel im Im-Sektor bricht ihn (K = 0,8995 statt ⅔), kein zweiter Spin-Lift im Bestand. C1 umbenannt in „Re-Sektor liest Strom-, Im-Sektor Feldebene“. Offen: Ebenen-Zuordnung je Sektor (Re Strom, Im Feld) und Klasse j. Bilanz H432–H435 im Ergebnis (Pflicht nach zwei „trägt teilweise“ in Folge). Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), B2-Zeile ergänzt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offene Weggabel (dem Autor vorgelegt):** (a) prüfen, ob die neutralen Felder die Kantenströme des geladenen Sektors sind (dann wäre die Ebenen-Zuordnung strukturell, und j könnte über Kopie ↔ Kante gegenüber aus H430 folgen); (b) Klasse j direkt; (c) Companion-Runde v5-r19; (d) B2 als Messbit festschreiben.
- H418–H435 sind noch in keiner Companion-Runde. Zuletzt vergeben H435, k665 (der parallele Thread „Energie-Leck“ hat H436/k666 mit Vorab auf `claude/project-thread-y8yvuo`); **nächste freie Nummern H437, k667**. Nächste Runde v5-r19.

## 04.12.2026 · H434 (k664) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H434** (Vorab `Vorab_H434.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/chirale_kopplung_h434/`, `Ergebnis_H434.md`, Skripte `k664_chirale_kopplung_h434.py`, `k664b_gegenprobe.wl`): trägt teilweise. Gemeinsame Hand +G und S6 schließen den exakten B2-Partner aus (Partner nur mit −G in beiden Sektoren oder einem Sektor allein gespiegelt); K mischt Basis und Partner nicht. Offen nur Lesart C1 und Klasse j im Re-Sektor (der Nachbar j = 2 weicht um etwa 1e-3 ab, in der Toleranz 0,01 passen beide s_b). Kopplungsterm W unterscheidet Basis und Partner nur in der Phase. Bilanz H432–H434: B2 auf „Lesart C1 und Klasse j“ geschrumpft. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), B2-Zeile ergänzt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Folgt die Klasse j im Re-Sektor wie in H430 aus einer g-festen Richtung? Ungeprüft.
- H418–H434 sind noch in keiner Companion-Runde. Zuletzt vergeben H434, k664; **nächste freie Nummern H435, k665**. Nächste Runde v5-r19.

## 04.12.2026 · H433 (k663) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H433** (Vorab `Vorab_H433.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/re_liest_im_baum_h433/`, `Ergebnis_H433.md`, Skripte `k663_re_liest_im_h433.py`, `k663b_gegenprobe.wl`): widerlegt. C2 (Relativphase) und C3 (Basiswechsel U_e† U_ν) treffen Z01 nicht, die relative Basis verschiebt die Lage nicht. Nur die Lesart C1 (Re-Zustand beim Im-Winkel θ = π/6 − x) trifft Z01, lässt aber die Klasse j offen; bei freiem j passen beide s_b, die gespiegelte Eingabe gibt den B2-Partner. Kernaussage: B2 = relative Orientierung des Re-Sektors gegen den Im-Sektor. Bilanz H426–H433: B2 über acht Tests eingegrenzt, keiner legt es fest. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), B2-Zeile ergänzt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Eine Herleitung von B2 bräuchte einen Term, der beide Sektoren chiral koppelt (vgl. gemeinsame Hypothese 29.11.: G bricht Sektortausch und Seitentausch); ungeprüft. Die Weggabel nach H425–H433 liegt bei Marc als Entscheidungskarte.
- H418–H433 sind noch in keiner Companion-Runde. Zuletzt vergeben H433, k663; **nächste freie Nummern H434, k664**. Nächste Runde v5-r19.

## 04.12.2026 · H432 (k662) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H432** (Vorab `Vorab_H432.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/re_sektor_woerterbuch_h432/`, `Ergebnis_H432.md`, Skripte `k662_re_sektor_h432.py`, `k662b_gegenprobe.wl`): widerlegt. Der Re-Zustand liegt auf der Bahn τ^k V₀, der Fluss von G gibt Kettenphase dc = +δ_ν (Faktor 1) und die Reihenfolge g, lässt aber die Klasse j frei und gibt kein s. Bei freiem j passen beide s_b mit entgegengesetztem sin δ_CP (κ = 1: j0/s_b = +1 gibt −0,980, j2/s_b = −1 gibt +0,982). B2 = gemeinsame Wahl aus Reihenfolge, Phasenvorzeichen und Klasse im Re-Sektor. Nachträglich: Z01 braucht den Im-Baum-Winkel θ = π/6 − x und den Faktor ½. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), B2-Zeile ergänzt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Spur „Re-Sektor liest den Im-Baum“ (Kopplung der Sektoren, wäre eine neue Setzung, könnte die Klasse aus H430 übertragen), ungeprüft. Die Weggabel nach H425–H432 liegt bei Marc als Entscheidungskarte.
- H418–H432 sind noch in keiner Companion-Runde. Zuletzt vergeben H432, k662; **nächste freie Nummern H433, k663**. Nächste Runde v5-r19.

## 04.12.2026 · H431 (k661) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H431** (Vorab `Vorab_H431.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/b2_bahn_woerterbuch_h431/`, `Ergebnis_H431.md`, Skripte `k661_b2_bahn_h431.py`, `k661b_gegenprobe.wl`): widerlegt. Das Bahn-Wörterbuch erzeugt nur Zirkulanten und baut N̂ nicht; N̂ braucht eine Drehung φ(δ_ν) ~ √x, deren Drehsinn s_b ist. B2 = gemeinsame Umkehr von s_b, Ortsreihenfolge im Re-Sektor und Z₃-Klasse; keine Einzelwahl dreht B2. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), B2-Zeile ergänzt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Re-Sektor-Wörterbuch nach dem Muster von H430 (Phase der Neutrino-Kopien gegen δ_ν, Halbwinkel, Vorzeichen, Ortsreihenfolge). Die Weggabel nach H425–H431 liegt bei Marc als Entscheidungskarte.
- H418–H431 sind noch in keiner Companion-Runde. Zuletzt vergeben H431, k661; **nächste freie Nummern H432, k662**. Nächste Runde v5-r19.

## 04.12.2026 · H430 (k660) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H430** (Vorab `Vorab_H430.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/versatz_woerterbuch_h430/`, `Ergebnis_H430.md`, Skripte `k660_klasse_woerterbuch_h430.py`, `k660b_gegenprobe.wl`): trägt. Das Wörterbuch (T ↔ g, Elektron auf der g-festen Richtung H174/H300, Bahn τ = ψ∘g, S8) legt die Z₃-Klasse von δ_e auf die Datenklasse (227,36°, j = k + 1; Spiegel j = k − 1); der Versatz 2π/3 ist ψ. Verdeckte Wahl aus H429 hergeleitet. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), Vermerk bei S3 ersetzt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Schließt die Bahn zusammen mit K (S8, Zeit-Einheit) auch R∘K für B2 aus? Die Weggabel nach H425–H430 liegt bei Marc als Entscheidungskarte.
- H418–H430 sind noch in keiner Companion-Runde. Zuletzt vergeben H430, k660; **nächste freie Nummern H431, k661**. Nächste Runde v5-r19.

## 04.12.2026 · H429 (k659) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H429** (Vorab `Vorab_H429.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/versatz_brannen_h429/`, `Ergebnis_H429.md`, Skripte `k659_versatz_h429.py`, `k659b_gegenprobe.wl`): trägt teilweise. Der Versatz j = k + 1 ist die Z₃-Klasse von δ_e (mod 120°); sechs exakte Massenlösungen, nur eine Klasse trifft die Winkel, weil P nicht D-invariant ist. Rückwärts bestimmt, verdeckte Wahl im Startwert `START_D`. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen), Vermerk bei S3. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Legt das Wörterbuch Kopie k ↔ Kante (H263/H264) mit den Massenrängen die Z₃-Klasse fest? Dann hergeleitet, sonst eigenes Bit. B2 gegen das Wörterbuch und die Kettenorientierung (R∘K, H428). Die Weggabel nach H425–H429 liegt bei Marc als Entscheidungskarte.
- H418–H429 sind noch in keiner Companion-Runde. Zuletzt vergeben H429, k659; **nächste freie Nummern H430, k660**. Nächste Runde v5-r19.

## 04.12.2026 · H428 (k658) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H428** (Vorab `Vorab_H428.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/zweig_b2_masse_h428/`, `Ergebnis_H428.md`, Skripte `k658_zweig_masse_h428.py`, `k658b_gegenprobe.wl`): widerlegt. B2 = Ort-Spiegelung R(0 ↔ 2) mit Konjugation K, spektrum-invariant; beide Bijektionen passen zu jeder Massenablesung, keine reine Massengröße legt B2 fest (verschärft H272 A1). Nachträglich: Z₃-Verschiebung j = k + 1 zwischen Brannen-Index und Kopie, unerklärt. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in B2 vermerkt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Festlegen kann B2 nur eine unter R∘K ungerade Größe (Wörterbuch Kopie k ↔ Kante gegenüber Ort k, H263/H264, mit der Zeitorientierung der Kette); ungeprüft. Die Weggabel nach H425–H428 liegt bei Marc als Entscheidungskarte.
- H418–H428 sind noch in keiner Companion-Runde. Zuletzt vergeben H428, k658; **nächste freie Nummern H429, k659**. Nächste Runde v5-r19.

## 04.12.2026 · H427 (k657) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H427** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/baum_gegen_dcp_h427/`, `Ergebnis_H427.md`, Skripte `k657_baum_dcp_h427.py`, `k657b_gegenprobe.wl`, Nachtrag `k657c_b2_zweig.py`, `k657d_gegenprobe.wl`): widerlegt. Das Vorzeichen des Im-Baums und das von δ_CP sind getrennte Bits: Der Zweig B2 dreht bei festem δ_e und Kettenbaum allein sin δ_CP um (gleiche Winkel). Der Kettenbaum ist der Zustand, den der Fluss von G aus dem reellen Feld vorwärts erreicht (Lesart „Ankunft“ = Lesart (a) aus H325). Präzisierung zu H325: δ_CP hängt nur bei festem Zweig allein an δ_e. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in B2 und S3 vermerkt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Ein Grund für den Zweig B2 müsste die Lage a an das Feld oder die Zeitrichtung binden (einziger Weg, B2 zu senken). Die Weggabel nach H425–H427 liegt bei Marc als Entscheidungskarte.
- H418–H427 sind noch in keiner Companion-Runde. Zuletzt vergeben H427, k657; **nächste freie Nummern H428, k658**. Nächste Runde v5-r19.

## 04.12.2026 · H426 (k656) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H426** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/vorzeichen_c_h426/`, `Ergebnis_H426.md`, Skripte `k656_vorzeichen_c_h426.py`, `k656b_gegenprobe.wl`): trägt teilweise. Die Kette H422–H425 hängt nur am Vorzeichen von δ bezüglich I = sign(c)·R(e₈); (c, δ) ↦ (−c, −δ) ist exakt eine Symmetrie (H419). Mit der Lesart „Ankunft“ trifft die Kette nur δ_I = +π/12. Das Vorzeichen des Im-Baums bezüglich I ist das Klammerungs-Bit; sign(c) fällt heraus, das Bit bleibt gesetzt. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in S3 und S6 vermerkt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Offen:** Hängt sign(δ_I) mit dem Vorzeichen von δ_CP (B2) zusammen (Bits 2 → 1, falls hergeleitet)? Warum „Ankunft“? Die Weggabel nach H425/H426 liegt bei Marc als Entscheidungskarte.
- H418–H426 sind noch in keiner Companion-Runde. Zuletzt vergeben H426, k656; **nächste freie Nummern H427, k657**. Nächste Runde v5-r19.

## 04.12.2026 · H425 (k655) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H425** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/zeitordnung_s6_h425/`, `Ergebnis_H425.md`, Skripte `k655_zeitordnung_h425.py`, `k655b_gegenprobe.wl`): trägt teilweise. Die Zeit ordnet die Generationen. Für c > 0 gibt die Kette „Start bei der schwersten, dann im Umlaufsinn der Zeit“ das Wort (U₀U₁)U₂ mit K = ⅔ nur bei π/12; für c < 0 kehrt sich der Umlaufsinn um, und das Wort trifft im Fenster keinen Baum. Das Klammerungs-Bit ist in sign(c) mit der Lesart „Ankunft“ gewandert (Bestand: c > 0 als Konvention, kein Beweis). Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in S3 und S6 vermerkt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Weggabel nach H425 (wird Marc als Entscheidungskarte vorgelegt):** (1) H426: prüfen, ob der Bestand c > 0 festlegt; (2) Companion-Runde v5-r19 mit H421–H425 bauen; (3) Lesart der Masse (Ort/Mode) entscheiden; (4) Strang ruhen lassen.
- Zuletzt vergeben H425, k655; **nächste freie Nummern H426, k656**. Nächste Runde v5-r19.

## 04.12.2026 · H424 (k654) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H424** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/hand_klammer_h424/`, `Ergebnis_H424.md`, Skripte `k654_hand_klammer_h424.py`, `k654b_gegenprobe.wl`): widerlegt. Das Klammerungs-Bit aus H422 hängt nicht an der Hand von G; die Spiegelung K bildet beide Klassen auf sich ab (1344 Fälle). Mit den Gewichten von G gebaute Produkte trennen π/12 und π/4 nicht durch die Hand; das Bit kehrt als Schachtelungsrichtung zurück. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen); in S3 vermerkt. Seed-Liste und Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- **Weggabel nach H424 (wird Marc als Entscheidungskarte vorgelegt):** (1) Zeitordnung aus S6 als Grund für die Schachtelungsrichtung prüfen; (2) Lesart der Masse (Ort/Mode) entscheiden; (3) Companion-Runde v5-r19 mit H421–H424 bauen; (4) Strang ruhen lassen.
- **Regel von Marc (04.12.2026):** Kein Standard-Rat zum Anhalten eines Strangs; jede Weggabel kommt als Entscheidungskarte.
- Zuletzt vergeben H424, k654; **nächste freie Nummern H425, k655**. Nächste Runde v5-r19.

## 04.12.2026 · H422 (k652), H423 (k653) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H422** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/masse_waehlt_generation_h422/`, `Ergebnis_H422.md`, Skripte `k652_masse_generation_h422.py`, `k652b_gegenprobe.wl`): trägt teilweise. Die Massenordnung der Kopien legt die Startgeneration fest (U₀ im Fenster (0°, 60°) am schwersten); (U₀U₁)U₂ trägt 45° bei δ = 15°. Es bleibt ein Klammerungs-Bit (andere Klammerung: 45° bei δ = 45°). C wählt keinen Ort. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen).
- **H423** (Ordner `notes/research/hilbert_shift_felder_2026_11_24/vierte_richtung_e7_h423/`, `Ergebnis_H423.md`, Skripte `k653_e7_h423.py`, `k653b_gegenprobe.wl`): trägt teilweise. Generationsblinde Ladung ([Q_*, τ] = 0) wählt in (N) n₃ = ±e₇, in (G) Geraden ohne e₇; keine Regel im Bestand, wählt die Lage nicht. Seed-Liste: Zahl gleich. Enthält die Bilanz H418–H423.
- **Weggabel bei Marc (aus der Bilanz):** (1) Strang „vierter Bereich“ anhalten (Empfehlung); (2) Klammerungs-Bit aus H422 über die Händigkeit von G (H267) prüfen; (3) die zwei Lesarten der Masse (Ort, Mode) als Weggabel entscheiden.
- **Stand:** PR #685 enthält H421–H423. Die Companion-Runde mit H421–H423 ist noch nicht gebaut. Seed-Liste, Wiki (Forschungsstand, Offene Probleme) nachgezogen.
- Zuletzt vergeben H423, k653; **nächste freie Nummern H424, k654**. Nächste Runde v5-r19 (v5-r18 ist vom Release-Thread belegt, Register v5.10.0).

## 04.12.2026 · H421 (k651) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H421** (Vorab `Vorab_H421.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/bruecke_45_h421/`, `Ergebnis_H421.md`, Skripte `k651_bruecke_h421.py`, `k651b_gegenprobe.wl`): trägt teilweise. Die Brücke ist exakt: (U₀U₁)U₂ trägt am Im-Baum π/12 den Kernwinkel 45° (K = ⅔), 1344/1344 Fälle, auch Lage (G). Sie gilt nur für eine Wahl der Startgeneration; τ dreht R₄ um 120°, jede symmetriefeste Bildung ist 0, die symmetriefeste Fassung ist die H293-Menge. Seed-Liste: Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen).
- **Weggabel bei Marc:** (1) Strang „vierter Bereich“ anhalten (Empfehlung); (2) Grund für eine ausgezeichnete Generation aus dem Massen-Operator C (H300) suchen, neuer Test mit Vorab-Notiz; (3) Beobachtung (ii) aus H420 (n₃ = e₇, Ladungen 0 und 1) prüfen.
- **Artikelstände:** Preprint und Physik-Paper „One Object, Three Frames“ auf dem Stand v5-r17; H421 noch nicht in einer Runde (nächste Runde v5-r18).
- Zuletzt vergeben H421, k651; **nächste freie Nummern H422, k652**. Nächste Runde v5-r18.

## 04.12.2026 · Runde v5-r17 gebaut · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **Runde v5-r17** (H418, H419, H420, vierte Richtung und vierter Bereich; Label `sec:v5-r17-fourth-direction`, Ordner `notes/research/v5_r17_vierte_richtung/`): in `sources/research/parts/v5-research-layers.tex` angehängt, Eintrag in `qam/editions/v5_research_notes.json`. Theoremlets v5-r17.1 H418 (k648, trägt teilweise; vierte Komplement-Richtung existiert genau in Lage (N), Multiplikation mit n₃ schaltet die Lage; Etikett für S4, kein Grund), v5-r17.2 H419 (k649, widerlegt; Lage und Vorzeichen von δ getrennte Bits, gemeinsamer Wechsel = Konjugation über S6), v5-r17.3 H420 (k650, trägt teilweise; R₄ trägt die 18 Dreierprodukte, Betrag 1, Phase a − δ, gleiche Uhr; keine Bestandsbedingung legt Seed-Einträge fest). Register v5.9.0 unverändert, keine Veröffentlichung, kein OP geschlossen.
- **Seed-Liste: 7 Zahlen, 2 Bits, 9 Setzungen**, unverändert.
- **Strang „vierter Bereich“ nicht angehalten** (Marc will weiter). Weggabel: (1) H421 Grund für das Dreierprodukt mit 45° am Baum π/12 (Empfehlung); (2) n₃ = e₇ mit Ladungen 0/1; (3) anhalten.
- **Artikelstände:** Preprint 0.8.0-Entwurf und „One Object, Three Frames“ 1.5.0-Entwurf auf dem Stand v5-r17 (ein Absatz im Tests- bzw. Beta-Teil, Anhang Änderungen, Literatureintrag `layerv5r17`); Versionen, DOIs und Register unverändert. Wiki nachgezogen (Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt, Content-overview, Gesamtbild, Wiki-Pflege). AGENTS.md: Stand-Zeile „Nächste Runde: v5-r18“. Kein LaTeX-Build (pdflatex fehlt in dieser Umgebung).
- **Nummern:** Zuletzt vergeben H420, k650; **nächste freie H421, k651**. Nächste Runde v5-r18.

## 04.12.2026 · H420 (k650) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H420** (Vorab `Vorab_H420.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/vierter_bereich_h420/`, `Ergebnis_H420.md`, Grafik `h420_ergebnis.png`): trägt teilweise. Vierter Bereich trägt genau die Dreierprodukte der Generationen (Betrag 1, Phase a − δ); keine Bestandsbedingung legt Seed-Einträge fest. Marc will den Strang „vierter Bereich“ weiter verfolgen (04.12.2026).
- **Weggabel bei Marc:** (1) Test H421: Grund für das Dreierprodukt mit Phase 45° am Baum π/12 (Empfehlung); (2) n₃ = e₇ mit Ladungen 0, 1; (3) anhalten.
- Zuletzt vergeben H420, k650; **nächste freie Nummern H421, k651**. H418–H420 in die nächste Runde (v5-r17).

## 04.12.2026 · H419 (k649) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H419** (Vorab `Vorab_H419.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/lage_delta_ein_bit_h419/`, `Ergebnis_H419.md`): widerlegt. Lage und Vorzeichen von δ sind getrennte Bits; nur der gemeinsame Wechsel ist die Konjugation (S6). Seed-Liste gleich.
- **Weggabel bei Marc:** (1) Strang „vierte Richtung / Lage“ anhalten (Empfehlung); (2) Maß über die Landschaft (H417).
- Zuletzt vergeben H419, k649; **nächste freie Nummern H420, k650**. H418 und H419 in die nächste Runde (v5-r17) aufnehmen.

## 04.12.2026 · H418 (k648) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H418** (Vorab `Vorab_H418.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/vierte_richtung_seed_h418/`, `Ergebnis_H418.md`): trägt teilweise. Vierte Komplement-Richtung existiert genau in Lage „keine Gerade“ (Assoziator ≠ 0); Multiplikation mit ihr schaltet die Lage um; Auswahl nur als Umbenennung von S4. Seed-Liste gleich.
- **Weggabel bei Marc:** (1) Strang anhalten (Empfehlung); (2) prüfen, ob S4 und das Versatzvorzeichen über L(n₃) dasselbe Bit sind; (3) Maß über die Landschaft (H417).
- Zuletzt vergeben H418, k648; **nächste freie Nummern H419, k649**. Runde v5-r16 baut der andere Thread (H416, H417); H418 dort oder in v5-r17 nachtragen.

## 04.12.2026 · Runde v5-r16 gebaut · Claude-Thread „weitermachen“

- **Runde v5-r16** (H416, H417, Selbststabilisierung, Seed-Landschaft, Einordnung „Seed als Anfangsbedingung“; Label `sec:v5-r16-stability-landscape`, Ordner `notes/research/v5_r16_stabilitaet_landschaft/`): in `sources/research/parts/v5-research-layers.tex` angehängt, Eintrag in `qam/editions/v5_research_notes.json`. Theoremlets v5-r16.1 H416 (k644, widerlegt; Bestandsfluss normerhaltend, Seed neutral stabil, kein Attraktor; drei Dämpfungen mit Bestandsvorzeichen wählen bei Z2, S4, S11-Zweig, B2 nie die Daten, der Abschluss wählt nur bei S4, aber (G); Bits sind Bildpaare unter Bestandssymmetrien), v5-r16.2 H417 (k647, trägt teilweise; 85 Welten aus 8 diskreten Wahlen, 72 datenfrei materiefähig, Baumzuordnung nur anthropisch, ohne Maß keine Vorhersage), v5-r16.3 Einordnung (nur Zusammenfassung beider Ergebnis-Notizen). Register v5.9.0 unverändert, keine Veröffentlichung, kein OP geschlossen.
- **Seed-Liste: 7 Zahlen, 2 Bits, 9 Setzungen**, unverändert; seit H406 ist kein Eintrag gefallen (H407–H417).
- **Angehaltene Stränge:** Selbststabilisierung (Entscheidung des Autors 04.12.2026), S11 (04.12.2026) und Graviton über Licht (H412, ruht).
- **Artikelstände:** Preprint 0.8.0-Entwurf (111 Seiten) und „One Object, Three Frames“ 1.5.0-Entwurf (86 Seiten) auf dem Stand v5-r16 (zwei Absätze in 5.4/Tests bzw. im Beta-Teil, Anhang Änderungen, Literatureintrag `layerv5r16` im Preprint); Versionen, DOIs und Register unverändert. Companion-Prüfbau 1829 Seiten, Overfull 0, undefinierte Referenzen 0. Wiki nachgezogen (Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt, Content-overview, Gesamtbild, Wiki-Pflege). AGENTS.md: Stand-Zeile „Nächste Runde: v5-r17“.
- **Nummern:** Zuletzt vergeben H417, k647 (H416, k644). H418 und k648/k648b gehören dem parallelen Thread (vierte Generationsrichtung); **nächste freie H419, k649** (weitere k-Nummern des H418-Threads vor der Vergabe gegen `origin/main` und die Zweige prüfen). Nächste Runde v5-r17.
- **Weggabeln bei Marc** (aus H416/H417): (1) Maß über die Landschaft suchen (Zählregel S2 oder HC-Gewichte S10 auf den Bits); (2) Seed als Wahl eines Symmetriebruchs führen und prüfen, ob ein Bruch (etwa von C) die vier Bits festlegt; (3) Landschaft auf Quarks ausdehnen; (4) Abschluss gegen Parität (H298) wieder aufnehmen.

## 04.12.2026 · H416 Selbststabilisierung (widerlegt) · Claude-Thread „weitermachen“

- **H416** (k644, Vorab `Vorab_H416.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/selbststabilisierung_h416/`, `Ergebnis_H416.md`): Will sich das System selbst stabilisieren, und legt ein Stabilitätsprinzip mehrere Seed-Einträge zugleich fest? **Widerlegt.** Teil A: Der Bestandsfluss erhält jede Norm, der Seed ist neutral stabil, kein Attraktor (Dämpfung nicht im Bestand). Teil B: Keine der Dämpfungen F1 (Abschluss), F2 (Energie aus S6), F3 (Strom aus S10) wählt Z2, S4, S11-Zweig oder B2 im Sinn der Daten; nur F1 wählt bei S4, aber (G), gegen die Daten (nicht blind, H298). Grund: Die Alternativen sind Bilder unter Symmetrien des Bestands (C, J_B); ein invariantes Funktional trennt sie nicht. Python (k644) + Wolfram (k644b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Seed-Liste und Wiki nachgezogen; Artikel nicht berührt (H416 kommt in Runde v5-r16).
- **Weggabel bei Marc:** (a) Strang anhalten, H416 in Runde v5-r16 aufnehmen (Empfehlung); (b) Seed als Wahl eines Symmetriebruchs führen und prüfen, ob ein einziger Bruch (etwa von C) alle vier Bits festlegt; (c) Abschluss gegen Parität (H298) wieder aufnehmen.
- Zuletzt vergeben H416, k644 (dieser Strang) und H417, k647 (paralleler Thread, Seed-Landschaft); **nächste freie Nummern H418, k648**. Nächste Runde v5-r16 (soll H416 und H417 aufnehmen).

## 04.12.2026 · Runde v5-r15 gebaut – Stand festgehalten · Claude-Thread „weitermachen“

- **Runde v5-r15** (H414, H415, S11 und Träger s, S10 gegen S2, Bilanz; Label `sec:v5-r15-s11-carrier-s10-s2`, Ordner `notes/research/v5_r15_traeger_kette/`): in `sources/research/parts/v5-research-layers.tex` angehängt, Eintrag in `qam/editions/v5_research_notes.json`. Theoremlets v5-r15.1 H414 (k642, widerlegt; keine antilineare Symmetrie des Bestands gibt unter S6 G = ±1; Cayley–Dickson-Involution aus H8 nur bezüglich L(e₇) antilinear; Trägergruppe nur Spiegelungen det −1; R#23 gibt G′ = 1, sin δ_CP = 0; nachträglich S11 ⇔ Träger s), v5-r15.2 H415 (k643, widerlegt; S10-Kette = Gemisch H345, schließt nur bei m = 0; Schluss + Erhaltungssätze s = 0, S10 s = 1; Qiskit k643c), v5-r15.3 Bilanz H407–H415, v5-r15.4 Berichtigungen zu Vorab_H414 (H327-Symmetrien unter S6; Sektor-c ≠ Flussrate c). Register v5.9.0 unverändert, keine Veröffentlichung, kein OP geschlossen.
- **Seed-Liste: 7 Zahlen, 2 Bits, 9 Setzungen.** Bilanz seit H406: H407–H411 verkleinerten CT-003 auf ein Bit, H413–H415 fanden nur Umbenennungen (S11) oder eine gerechnete Spannung (S10/S2); kein Eintrag ist seit H406 gefallen.
- **Offene Weggabel (Marc):** (1) Regel „Zählung vor dem Zweig, Messung im Zweig“ aus S6/H343 prüfen (Strom unter dem Fluss exakt, beim Spalten nur im Mittel); gelingt das, sind S2 und S10 verträglich ohne neuen Eintrag. (2) Z4 (λ = ⅔, Anteils-Lesart) mit Z2 (Variante V8). (3) Träger s aus der Ladung (Majorana ungeladen, Achse e₈) als eigene Frage zu S11.
- **Angehaltene Stränge:** S11 (Entscheidung des Autors 04.12.2026; Fassungen „N̂ reell“, Träger s, CP mit G = 1 sind Umbenennungen) und Graviton über Licht (H412, ruht).
- **Artikelstände:** Preprint 0.8.0-Entwurf und „One Object, Three Frames“ 1.5.0-Entwurf auf dem Stand v5-r15 (Mischung/Seed-Liste, Zählregel/HC, Anhang Änderungen, Literatureintrag `layerv5r15`); Versionen, DOIs und Register unverändert. Wiki nachgezogen. Seitenzahlen siehe PR.
- Zuletzt vergeben H415, k643; **nächste freie Nummern H416, k644**. Nächste Runde v5-r16.

## Projekterinnerung vom 03.12.2026 · Lokales LLM und QAM

Bei lokalen Forschungsversuchen das LLM als Rechenwerk nach dem QAM-Paper einsetzen. Es formuliert Ansätze und MML-Anfragen, MMA führt sie aus. Das Modell liest die Belege und reagiert auf CONTINUE, GUARD oder REJECT. Codex prüft anschließend Mathematik, Prämissenspuren und offene Guards und korrigiert bei Bedarf. Bei der nächsten Übergabe mitnehmen.

OP1 ist der Pilotfall. Das Zählpostulat bleibt offen. Der bekannte Zahlenwert im Systemtext von sphaera-test schließt einen blinden Nachweis aus. Bei Modellvergleichen Zielwerte ausblenden und die tatsächlich eingesparte Prüfarbeit messen.

## 04.12.2026 · H417 (k647) · Claude-Thread „Seed als eine von vielen Startkonfigurationen prüfen“

- **H417** (Vorab `Vorab_H417.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/seed_landschaft_h417/`, `Ergebnis_H417.md`, `Quellen_Multiversum.md`): trägt teilweise. 85 verschiedene Welten aus 8 diskreten Wahlen, 72 datenfrei materiefähig; Baumzuordnung fällt nur anthropisch (m_e 13–23 MeV vertauscht), Rest durch Daten. Seed-Liste gleich.
- **Weggabel bei Marc:** (1) Maß über die Landschaft suchen (Empfehlung); (2) Landschaft auf Quarks ausdehnen; (3) ruhen.
- H416 und k644–k646 gehören dem parallelen Strang „Selbststabilisierung“. Zuletzt vergeben hier H417, k647.

## 04.12.2026 · H415 (k643) · Claude-Thread „weitermachen“

- **H415** (Vorab-Notiz `Vorab_H415.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/s10_s2_kette_h415/`, `Ergebnis_H415.md`): Sind S10 (Stromerhaltung beim Spalten) und S2 (Zählregel) verträglich, und folgt eine aus der anderen? **Widerlegt.** Die stromerhaltende Kette schließt nur bei Stärke m = 0 (Summe − 1 = 4m²/(1 − m²)); der Bestand benutzt für M β_sym oder m_M. Keine folgt aus der anderen (Erhaltungssätze mit Schluss wählen s = 0, S10 wählt s = 1). Die Regel „Zählung vor dem Zweig, Messung im Zweig“ würde beide verträglich machen, steht aber nicht im Bestand und wird nicht übernommen. Python (k643), Wolfram (k643b) und Qiskit (k643c) stimmen überein. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Seed-Liste und Wiki (Forschungsstand, Offene-Probleme, Gesamtbild) nachgezogen. Artikel nicht berührt (H414 und H415 kommen in Runde v5-r15).
- **Bilanz der Seed-Tests H407–H415** steht in `Ergebnis_H415.md`.
- **Weggabel bei Marc:** (a) Runde v5-r15 bauen mit H414, H415 (Empfehlung); (b) Regel „Zählung vor dem Zweig, Messung im Zweig“ aus S6/H343 prüfen; (c) nächster Seed-Eintrag Z4 mit Z2 (V8).
- Zuletzt vergeben H415, k643; nächste freie Nummern H416, k644.

## 04.12.2026 · H414 (k642) · Claude-Thread „weitermachen“

- **H414** (Vorab-Notiz `Vorab_H414.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/s11_cp_g1_h414/`, `Ergebnis_H414.md`): Folgt S11 („N̂ reell“) aus einer antilinearen Symmetrie des Bestands mit G = ±1 (CP-Bedingung)? **Widerlegt.** Unter S6 gibt keine G = ±1: Die ungeraden Elemente der Trägergruppe (k262) wirken als z ↦ A z̄ mit Spiegelungen A (det −1); die Cayley–Dickson-Involution aus H8 ist nur bezüglich L(e₇) antilinear, unter S6 linear. R#23 gibt G′ = 1 in der ℤ₃-Basis mit anderen Messgrößen. Nachträglich: S11 ⇔ Träger s aus k262. Python (k642) + Wolfram (k642b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Seed-Liste und Wiki (Forschungsstand, Offene-Probleme, Gesamtbild) nachgezogen. Artikel nicht berührt (H414 kommt in die nächste Runde v5-r15).
- **Bilanz S11 (H413, H414)** steht in `Ergebnis_H414.md`: Die Wahl wanderte von „N̂ reell“ über „CP mit G = 1“ zum Träger s; hergeleitet ist nichts, jede Fassung ist eine Umbenennung.
- **Weggabel bei Marc:** (a) Strang S11 anhalten, nächster Seed-Eintrag S10 gegen S2 (Empfehlung); (b) Träger s aus der Ladung (Majorana ungeladen mit Ladungsachse e₈, H409/H410); (c) Runde v5-r15 später.
- Runde v5-r14 ist gemergt (PR #668); v5-r15 enthält dann H414. Zuletzt vergeben H414, k642; nächste freie Nummern H415, k643.

## 04.12.2026 · Runde v5-r14 gebaut · Claude-Thread „weitermachen“

- **Runde v5-r14** (H412, H413, Graviton über Licht, Baum und Rand b = 0; Label `sec:v5-r14-graviton-tree-edge`, Ordner `notes/research/v5_r14_graviton_baum_rand/`): in `sources/research/parts/v5-research-layers.tex` angehängt, Eintrag in `qam/editions/v5_research_notes.json`. Theoremlets v5-r14.1 H412 (widerlegt; v > c ⇔ m² < 0, masseloses Graviton fest unter allen Frame-Abbildungen, GW170817, Strang ruht), v5-r14.2 H413 (widerlegt; S11 zwei Rollen, Baum und Rand teilen o = cos(δ + π/3)), v5-r14.3 Berichtigungen (Vorab_H413) und Präzisierung zu H245. Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen. Register v5.9.0 unverändert, keine Veröffentlichung, kein OP geschlossen.
- Artikel auf dem Stand v5-r14 (Entwürfe, Versionen/DOIs/Register unverändert): Preprint 0.8.0-Entwurf und „One Object, Three Frames“ 1.5.0-Entwurf, Wiki nachgezogen. Seitenzahlen siehe PR.
- Nächste Runde v5-r15. Nächste freie Nummern H414, k642.

## 04.12.2026 · H413 (k641) · Claude-Thread „weitermachen“

- **H413** (Vorab-Notiz `Vorab_H413.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/s3_s11_rand_h413/`, `Ergebnis_H413.md`): Ist S11 („N̂ reell“) aus S3 am Rand b = 0 herleitbar? **Widerlegt.** S11 hat zwei Rollen: Zweig (⇔ σ_Re = σ_Im, H378, Umbenennung) und reelle Form (⇔ CP-Bedingung G = 1; Familie 3 bis 4 Dimensionen, ändert θ₁₃, θ₂₃, δ_CP). Nachträglich: Re-Baum π/6 und Rand b = 0 teilen den Faktor cos(δ + π/3), wählt nichts. Berichtigungen zur Vorab-Notiz: φ_Re* = π/6 ist Versatz, nicht Baum; Im-Gegenzweig π/4 + φ. Python (k641) + Wolfram (k641b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen** (S11 genauer gefasst). Seed-Liste, Wiki (Forschungsstand, Offene-Probleme, Gesamtbild) nachgezogen. Artikel nicht berührt (Stand v5-r13).
- **Weggabel bei Marc:** (a) Runde v5-r14 bauen mit H412 und H413 (Empfehlung); (b) S11 als CP-Bedingung G = 1 angreifen; (c) S10 gegen S2.
- Nächste Runde v5-r14 (enthält H412, H413). Zuletzt vergeben H413, k641; nächste freie Nummern H414, k642.

## 04.12.2026 · H412 (k640) · Claude-Thread „weitermachen“

- **H412** (Vorab-Notiz `Vorab_H412.md` vor der Rechnung, Ordner `notes/research/gedankenexperiment_proben_2026_11_26/graviton_ueberlicht_h412/`, `Ergebnis_H412.md`): Was folgt im Bestand, wenn sich das Graviton mit v > c bewegt (Energie bei kaum Masse, negative Masse)? **Widerlegt.** Kinematik: v > c ⇔ m² < 0, E → 0 bei p → μ, negative Energie nur beobachterabhängig, keine rahmenunabhängige negative Masse. Das masselose Graviton ist unter allen sieben geprüften Frame-Abbildungen fest (lichtschnell); Bestandsgeschwindigkeiten 1,30–3,31 c entstehen nur mit von Hand gesetztem m² > 0 und sind durch GW170817 um 14–15 Größenordnungen ausgeschlossen (μ ≲ 1,5·10⁻²⁰ eV bei 100 Hz); Gas tachyonischer Gravitonen hat w ≥ ⅓. Python (k640) + Wolfram (k640b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen** (μ² < 0 wäre ein neuer Eintrag, nicht übernommen). Seed-Liste, Wiki (Forschungsstand, Offene-Probleme, Gesamtbild) nachgezogen. Artikel nicht berührt (Stand v5-r13).
- **Entscheidung Marc (04.12.2026):** Graviton-Strang ruht (Empfehlung (a) angenommen). Keine weitere Rechnung dazu ohne neuen Auftrag. Nicht gewählt: (b) Gravitonmasse ~H₀ als Erkundung; (c) Graviton als Doppelkopie des Photons.
- Nächste Runde v5-r14 (enthält dann H412). Zuletzt vergeben H412, k640; nächste freie Nummern H413, k641.

## 03.12.2026 · Runde v5-r13 gebaut · Claude-Thread „weitermachen“

- **Runde v5-r13** (H407–H411, Ladungsachse aus der Uhr, CT-003 auf ein Bit; Label `sec:v5-r13-charge-axis-clock`, Ordner `notes/research/v5_r13_ladungsachse_uhr/`): in `sources/research/parts/v5-research-layers.tex` angehängt, Eintrag in `qam/editions/v5_research_notes.json`, CT-003 im Gegenterm-Register neu gefasst. Theoremlets v5-r13.1 H407 (widerlegt; Berichtigung zu H406: Q(e₇) = ½ + (i/3)·G₈), v5-r13.2 H408 (Erkundung), v5-r13.3 H409 (trägt teilweise; Achse e₈ aus Ladungserhaltung), v5-r13.4 H410 (trägt teilweise; Typ L aus S6), v5-r13.5 H411 (widerlegt; Berichtigung der H410-Bemerkung zur Massenordnung), v5-r13.6 CT-003 neu = „geladenes Lepton im Kern“ + Bilanz H409–H411. Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen. Register v5.9.0 unverändert, keine Veröffentlichung, kein OP geschlossen.
- Artikel auf dem Stand v5-r13 (Entwürfe, Versionen/DOIs/Register unverändert): Preprint 0.8.0-Entwurf (Abschnitt 5.4/Tests, Anhang D.1 mit „Neu“ und zwei Einträgen unter „Korrigiert“, `layerv5r13`) und „One Object, Three Frames“ 1.5.0-Entwurf (04-particles, 06-beta, 09-open, A-ledger, C-changes). Beide Artikel kompilieren (Preprint 109 Seiten, Paper 84 Seiten). Wiki (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Wiki-Pflege) nachgezogen.
- Nächste Runde v5-r14. Nächste freie Nummern H412, k640.

## 03.12.2026 · H411 (k639) · Claude-Thread „weitermachen“

- **H411** (Vorab-Notiz `Vorab_H411.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/lepton_im_kern_h411/`, `Ergebnis_H411.md`): Folgt „geladenes Lepton im Kern“ (Rest von CT-003) aus der Massenwand von G oder der Koide-Lage? **Widerlegt.** Kein Kandidat wählt aus einem hergeleiteten Ergebnis: Massenwand (Jackiw–Rebbi) wählt nicht, Wandpaar in beiden Wahlen Σq = 4; Ruhe-Rate als Masse stimmt nur unter den Leptonen und scheitert mit den Quarks in beiden Wahlen (|G| ist eine Rate); Re/Im bezüglich I trennt keine Ladung auf E₊. CT-003 bleibt „geladenes Lepton im Kern“ (gesetzt, kein Seed-Eintrag). **Berichtigung zur H410-Nachbemerkung:** „geladene schwer, Neutrinos leicht“ gilt nur unter Leptonen. Bilanz H409–H411 (Wahl wanderte von Achse über Vorzeichen zu einem physikalischen Bit; Ziel nicht gemessen). Python (k639) + Wolfram (k639b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Seed-Liste, Wiki (Forschungsstand, Offene-Probleme, Gesamtbild) nachgezogen. Artikel nicht berührt (Stand v5-r12 + H407-Berichtigung).
- **Weggabel bei Marc:** (a) anhalten und Runde v5-r13 bauen (Empfehlung); (b) nächster Seed-Eintrag nach dem Muster H404–H406.
- **Runde v5-r13** = H407–H411 + Berichtigung des H406-Vorzeichens (Q(e₇) = ½ + (i/3)·G₈) + Berichtigung „Typ L aus S6“ + Berichtigung der H410-Nachbemerkung zur Massenordnung + CT-003 im Gegenterm-Register neu fassen (`register_ct003_2026_11_14.py`, noch nicht geändert) + Bilanz H409–H411. Zuletzt vergeben H411, k639; nächste freie Nummern H412, k640.

## 03.12.2026 · H410 (k638) · Claude-Thread „weitermachen“

- **H410** (Vorab-Notiz `Vorab_H410.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/vorzeichenbit_s6_h410/`, `Ergebnis_H410.md`): Legt S6 das Vorzeichenbit der Ladungsachse (Rest von CT-003) fest? **Trägt teilweise.** Hergeleitet: Alle vier Ladungen Q^{L/R}_{±e₈} vertauschen mit I = sign(c)·R(e₈); auf dem Ein-Teilchen-Raum E₊ (8 komplexe Dimensionen) trägt nur Q^L den Inhalt einer Generation, der Typ L ist unter S6 hergeleitet (Berichtigung zu H406/H409, wo er „offen/Konvention“ hieß). Nicht festgelegt: Bei festem sign(c) tragen Q^L_{+e₈} und Q^L_{−e₈} beide den Inhalt; das Bit ist „geladenes Lepton im Kern (|G| = 3/2) oder Neutrino“, im Bestand nur durch die ungeprüfte Lesart H247 gestützt. CT-003 neu gefasst als „geladenes Lepton im Kern“, kein Seed-Eintrag. Python (k638) + Wolfram (k638b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Seed-Liste, Wiki (Forschungsstand, Offene-Probleme, Gesamtbild) nachgezogen. Artikel nicht berührt (Stand v5-r12 + H407-Berichtigung).
- **Weggabel bei Marc:** (a) anhalten und Runde v5-r13 bauen, mit Bilanz H409/H410 (zweimal „trägt teilweise“ zur selben Voraussetzung; Empfehlung); (b) „geladenes Lepton im Kern“ aus der Massenwand prüfen (H375, H379/H380; bei Erfolg entfällt CT-003); (c) nächster Seed-Eintrag nach dem Muster H404–H406.
- **Runde v5-r13** = H407–H410 + Berichtigung des H406-Vorzeichens (Q(e₇) = ½ + (i/3)·G₈) + Berichtigung „Typ L aus S6“ + CT-003 im Gegenterm-Register neu fassen (`register_ct003_2026_11_14.py`, noch nicht geändert). Nächste freie Nummern H411, k639.

## 03.12.2026 · H409 (k637) · Claude-Thread „weitermachen“

- **H409** (Vorab-Notiz `Vorab_H409.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/ladungserhaltung_ct003_h409/`, `Ergebnis_H409.md`): Folgt die Ladungsachse e₈ (CT-003) aus S6 und der Erhaltung der Ladung? **Trägt teilweise.** Hergeleitet: [Q, G] = 0 liefert [Q, ψ] = 0 (exp((2π/3)G) = −ψ); der Kommutant von {G, su(3)_c} (Dimension 8) ergibt eine endliche Lösungsmenge von 16 Ladungen, auf dem neutralen Block genau Q^L_{±e₈}, Q^R_{±e₈}; kopientreue Achsen ausgeschlossen (mit H408), Guard GUARD-CT003-Q8-AUFGEGEBEN erklärt. N3 ist Eingabe, Typ L/R Konvention. Offen: das Vorzeichen der Achse relativ zur Uhr (ν im ψ-Sektor ω oder ω̄), das r13.3 benutzt; CT-003 auf dieses Bit verkleinert, nicht gestrichen. Voraussetzung: Abgrenzung „Ladungserhaltung ist Grundsatz“. Python (k637) + Wolfram (k637b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen** (CT-003 ist kein Seed-Eintrag). Seed-Liste, Wiki (Forschungsstand, Offene-Probleme, Gesamtbild) nachgezogen. Artikel nicht berührt (Stand v5-r12 + H407-Berichtigung).
- **Weggabel bei Marc:** (a) Vorzeichenbit unter S6 prüfen (Ein-Teilchen-Raum mit i = sign(c)·R(e₈), H404): liegt es fest oder ist es Konvention; danach entfällt CT-003 ganz oder bleibt als ein Bit (Empfehlung); (b) Strang anhalten und Runde v5-r13 bauen; (c) nächster Seed-Eintrag nach dem Muster H404–H406.
- **Runde v5-r13** = H407, H408, H409 + Berichtigung des H406-Vorzeichens (Q(e₇) = ½ + (i/3)·G₈) + Aktualisierung von CT-003 im Gegenterm-Register (`register_ct003_2026_11_14.py`, noch nicht geändert). Nächste freie Nummern H410, k638.

## 03.12.2026 · H408 (k636) · Claude-Thread „weitermachen“

- **H408** (Erkundung, nicht blind, ohne Vorab-Notiz; Ordner `notes/research/hilbert_shift_felder_2026_11_24/ladung_kopie_uhr_h408/`, `Erkundung_H408.md`): Kann eine Ladung auf 𝕊 einer Kopie treu sein und mit der Uhr G vertauschen? **Nein** (Satz): G² trennt 1 von den Richtungen, Q₈^(k) mischt 1 und u_k (Mischung 1/2); nur die Achse e₈ ist uhr-verträglich, Vertauschen mit I = R(e₈) bleibt kopientreu möglich. Prüfrechnung `k636_test_h408.py` (Python) und `k636b_gegenprobe.wl` (Wolfram exakt): linearer Rest 2/√13 = 0.5547 (Rang 256 gegen 257) für G und KGK, 3 Kopien, 6 Varianten; Kontrolle I Rest 0; Achse e₈ vertauscht mit G exakt; K erhält Kern und Richtungen. Kein Widerspruch zum Satz. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen); CT-003 ist kein Seed-Eintrag. Seed-Liste, Wiki (Forschungsstand, Offene-Probleme) nachgezogen. Artikel nicht berührt (Erkundung ohne neuen Befund außerhalb des Satzes; Stand v5-r12 + H407-Berichtigung wie oben).
- **Weggabel bei Marc:** (a) CT-003 prüfen: folgt „Ladung ist unter c·G erhalten“ aus S6 und dem Bestand, oder ist es eine eigene Setzung (Empfehlung; Kurztest mit Vorab-Kriterium); (b) Strang anhalten und H407, H408 mit der Berichtigung zu H406 (Vorzeichen) als Runde v5-r13 einbauen; (c) nächster Seed-Eintrag nach dem Muster H404–H406.
- Nächste Runde v5-r13 = H407, H408 + Berichtigung H406-Vorzeichen. Nächste freie Nummern H409, k637.

## 03.12.2026 · H407 (k635) · Claude-Thread „weitermachen“

- **H407** (Vorab-Notiz `Vorab_H407.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/bruecke_ladung_zeit_h407/`): Verbindet der Turm die Ladung und den Zeit-Erzeuger so, dass das ℂ-lineare Wörterbuch (S8) folgt? **Widerlegt.** Auf 𝕆 ist die Brücke Q(e₇) = ½ + (i/3)·G₈ exakt (Verflechter ab Dimension 8 eindeutig). Auf 𝕊 vertauschen nur Q^L_{e₈} und Q^R_{e₈} mit G und legen das Vorzeichen von 2G gegen das äußere i auf den Sektoren q = ⅓, ⅔ der Felder und Kantenströme nicht fest; die Turm-Hebung, die die Ladung trägt, vertauscht nicht mit G. Python (k635) + Wolfram (k635b) stimmen überein; Qiskit nicht eingesetzt. **S8 bleibt gesetzt, Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.**
- **Berichtigung zu H406 (Vorzeichen):** Richtig ist Q(e₇) = ½ **+** (i/3)·G₈; H406 (Ergebnis-Notiz, Seed-Liste-Zeile, Übergabe unten) schreibt „−“, seine Ausgaben (`k634_out.txt`) haben „+“. Urteil H406 unberührt. Wiki (Forschungsstand, Offene-Probleme, Forschungslinie, Inhalt, Content-overview, Vorhersagen-und-Tests) und Artikel (Preprint 0.8.0-Entwurf 08-tests und Anhang, „One Object, Three Frames“ 1.5.0-Entwurf 06-beta und C-changes) sind berichtigt, im Anhang „Änderungen“ unter „korrigiert“ vermerkt. **Die Companion-Runde v5-r12 (append-only) enthält noch „−“: Berichtigung in v5-r13 vorsehen**, zusammen mit H407. Beide Artikel kompilieren (latexmk).
- **Weggabel bei Marc:** (a) Strang „Brücke“ anhalten, H407 mit der Berichtigung in Runde v5-r13 bauen (Empfehlung); (b) nächster Seed-Eintrag nach dem Muster H404–H406 (S10 gegen S2/Z1 oder S3/S11 am Rand b = 0); (c) die Spannung e₈ (ψ-fest) gegen e₇ (kopientreu) aus r65.3 direkt angehen.
- Nächste Runde v5-r13 (H407 + Berichtigung H406). Nächste freie Nummern H408, k636.

## 03.12.2026 · Runde v5-r12 gebaut · Claude-Thread „weitermachen“

- **Runde v5-r12** (Erkundung Seed-Liste, H404–H406; Label `sec:v5-r12-seed-list-eleven-to-nine`, Ordner `notes/research/v5_r12_seed_liste_elf_auf_neun/`): in `sources/research/parts/v5-research-layers.tex` angehängt, Eintrag in `qam/editions/v5_research_notes.json`. Seed-Liste jetzt 7 Zahlen, 2 Bits, **9 Setzungen** (S7 folgt aus S6, S5 entfällt). Die Urteile H404 und H406 hängen an vorab festgelegten Abgrenzungen (sonst „trägt teilweise“, Zahlen 11 bzw. 10); der Typ L/R von Q_* bleibt offen, unbenutzt. Register v5.9.0 unverändert, keine Veröffentlichung, kein OP geschlossen.
- Artikel auf dem Stand v5-r12 (Entwürfe, Versionen/DOIs/Register unverändert): Preprint 0.8.0-Entwurf (Abschnitt 5.4/Tests, Anhang D.1, `layerv5r12`) und „One Object, Three Frames“ 1.5.0-Entwurf (06-beta, 09-open, C-changes). Beide Artikel kompilieren. Wiki nachgezogen.
- Nächste Runde v5-r13. Nächste freie Nummern H407, k635.

## 03.12.2026 · H406 (k634) · Claude-Thread „weitermachen“

- **H406** (Vorab-Notiz `Vorab_H406.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/ursprung_eins_zwei_h406/`): Haben die Gewichte L : R = 1 : 2 in Q und G einen gemeinsamen Ursprung? **Trägt.** Der Betrag folgt in beiden aus der Aufspaltung 3 : 1 zwischen span{1, e} und e^⊥ (Form ½·L(e)(1 + 2J_e), exakt für e₇ auf 𝕆 und e₈ auf 𝕊); nachträglich gilt auf 𝕆 Q(e₇) = ½ − (i/3)·G₈ (Rest 0, Wolfram exakt). Keine Bestandskonstruktion verbindet die Hände, aber kein Ergebnis hängt an der relativen Hand (Q(e₈) wird außerhalb von H334/H405 nirgends benutzt). Python (k634) + Wolfram (k634b) stimmen überein; Qiskit nicht eingesetzt. **S5 entfällt. Seed-Liste gesunken: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen** (vorher 10; Nummer S5 bleibt als „entfallen“ stehen). Grenze: gilt unter der Abgrenzung „relative Hand ohne Ergebnis ist kein Eintrag“; sonst trägt teilweise und die Zahl bleibt 10. Buchführung: README, Seed-Liste, Wiki (Forschungsstand, Offene-Probleme inkl. Seed-Stand), PR #657, Issue #17.
- **Weggabel bei Marc:** (a) Runde v5-r12 bauen (Empfehlung; die Seed-Liste ist in drei Tests von 11 auf 9 gesunken, guter Stand zum Festschreiben); (b) die Brücke Q = ½ − (i/3)·G über e₇ → e₈ im Turm (HS(3) → HS(4)) weiterführen, Angriff auf S8 (ℂ-lineares Wörterbuch); (c) nächster Seed-Eintrag nach demselben Muster (S10 gegen S2/Z1 oder S3/S11 am Rand b = 0, Katalog V4, V5).
- Nächste Runde v5-r12 soll die Erkundung Seed-Liste, H404, H405 und H406 aufnehmen. Nächste freie Nummern H407, k635.

## 03.12.2026 · H405 (k633) · Claude-Thread „weitermachen“

- **H405** (Vorab-Notiz `Vorab_H405.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/hand_konvention_h405/`): Ist die Hand der Feldgleichung (S5) eine eigene Wahl neben S6? **Trägt teilweise.** Die absolute Hand ist Konvention (K spiegelt Hand, Uhr, Ladung, Anomalie-Auswahl, Wörterbuch, Lage, δ_CP gemeinsam; G als Erzeuger von D_θ hergeleitet). Es bleibt die relative Hand von D_θ und Q: Q(e₈) − ½ = (i/3)G (H334) gilt nur bei gleicher Hand, gemischt Rest 1,41; die Gewichte L : R = 1 : 2 stehen in Q und G unabhängig. Python (k633) + Wolfram (k633b) stimmen überein; Qiskit nicht eingesetzt. **Seed-Liste gleich: 7 Zahlen, 2 Bits, 10 strukturelle Setzungen**, S5 neu gefasst. Buchführung: README, Seed-Liste, Wiki (Forschungsstand, Offene-Probleme), Issue #17.
- **Weggabel bei Marc:** (a) H406: gemeinsamer Ursprung der Gewichte 1 : 2 in Q und G prüfen (Empfehlung; bei Erfolg fällt S5, Zahl 9); (b) Runde v5-r12 bauen.
- Nächste Runde v5-r12 soll die Erkundung Seed-Liste, H404 und H405 aufnehmen. Nächste freie Nummern H406, k634.

## 03.12.2026 · H404 (k632) · Claude-Thread „weitermachen“

- **H404** (Vorab-Notiz `Vorab_H404.md` vor der Rechnung, Ordner `notes/research/hilbert_shift_felder_2026_11_24/s6_s7_eine_wahl_h404/`): Sind S6 („Fluss von G = Zeit“) und S7 („positive Frequenz“) eine einzige Wahl? **Trägt.** Die Positive-Frequenz-Einheit von c·G ist eindeutig (I = sign(c)·R(e₈), Kommutant von G, Python + Wolfram übereinstimmend); alle Gebrauchsstellen von S7 im Bestand hängen an sign(c) bzw. am Zweig; auf der Lösungsfamilie des Flusses fallen positive ∂_t-Frequenz und I = +i zusammen. Berichtigung zur Vorab-Notiz: Vorzeichenkonvention des Bestands (G = −I·H, e^{−iΩt}). **S7 entfällt**, S6 neu gefasst. **Seed-Liste gesunken: 7 Zahlen, 2 Bits, 10 strukturelle Setzungen** (vorher 11; Nummer S7 bleibt als „entfallen“ stehen). Grenze: gilt unter der Abgrenzung „Spektralbedingung = Axiom der Quantenmechanik, kein Eintrag“. Buchführung: README, Seed-Liste (Stand 03.12.2026 nach H404), Wiki (Forschungsstand, Offene-Probleme inkl. aktueller Seed-Stand), PR #656, Issue #17.
- **Weggabel bei Marc:** (a) Senkung festschreiben, S6/S7 zusammenlegen (Empfehlung); (b) die Spektralbedingung als Eintrag zählen, dann ist S7 nur umbenannt und die Zahl bleibt 11.
- Nächster Kandidat nach demselben Muster: S5 (Hand L gegen die Uhr R) gegen S6, das ist die verbleibende Spannung aus H401.
- Nächste Runde v5-r12 soll die Erkundung Seed-Liste und H404 aufnehmen. Nächste freie Nummern H405, k633.

## 03.12.2026 · Runde v5-r11 eingebaut · Claude-Thread „Anhalten, Runde v5-r11“

- **Runde v5-r11** (H393–H403, Strang W von Marc angehalten, Entscheidung 03.12.2026): Rundentext in `sources/research/parts/v5-research-layers.tex`, Label `sec:v5-r11-w-strand-halted`, Ordner `notes/research/v5_r11_w_strang_angehalten/` (README, `rounds/v5_r11_round.tex`), Eintrag in `qam/editions/v5_research_notes.json`. Elf Theoremlets r11.1–r11.11: widerlegt H393, H398, H399, H402; trägt teilweise H394–H397, H400, H401, H403; trägt keiner.
- Bilanz: die offene Wahl wanderte ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B) → (N = 4, Eigenanteil) → D4 → S₄ → L statt R → Lesart (I)/(II) und wurde nicht kleiner; das Ziel (3g, −g) ist aus H379/H380 selbst gesetzt; außerhalb der W-Kette hängt kein Ergebnis an W (H403). Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen), Register v5.9.0 unverändert, keine Veröffentlichung.
- Wiki (Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt, Content-overview, Wiki-Pflege), Seed-Liste, AGENTS.md und Artikelentwürfe (Preprint, Physik-Paper; Anhang „Nächste Fassung (in Vorbereitung)“) nachgezogen. Issue #17 kommentiert.
- Nächste Runde v5-r12. Nächste freie Nummern H404, k632.

## 03.12.2026 · H403 (k631) · Claude-Thread „weitermachen“

- **H403** (Vorab-Notiz `Vorab_H403.md` vor der Rechnung): Reicht W als Spektrum von G ohne Sonden (Lesart II) für alles, wofür der Bestand W braucht? **Trägt teilweise.** Außerhalb der W-Kette braucht nichts die Sondengrößen, auch W nicht (17 Dateien geben die Kette nur wieder, das Register führt W nicht, die übrigen 3:1 sind das 3:1 von G). Innerhalb der Kette liefert (II) nur den Quotienten (−3 mit L, +3 mit R, Betrag 3), spurfreies Spektrum (3, −1, −1, −1)g nur mit L; nicht geliefert: Kopplung Kern–Richtungen (Mischblock 0), Schur-Bedingung, χ = √2 g, Gewichte ¼, ¼, ½ (Wahl unter sechs Paaren), 45°-Richtung; z = 3g bleibt nur ein Verhältnis 3 bei freier Skala. Das Ziel (3g, −g) ist selbst gesetzt (H379/H380); die L/R-Spannung zu S7 (H401) bleibt. Bilanz Strang W (H393–H403): kein Test trägt; teilweise H394–H397, H400, H401, H403; widerlegt H393, H398, H399, H402. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen). Rechnung k631 Python, Gegenprobe k631b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/w_ohne_sonden_h403/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc (Karte):** (a) Strang W anhalten, H393–H403 mit Bilanz als Runde v5-r11 einbauen (Empfehlung: elf Tests, kein „trägt“, W hängt an keinem Ergebnis außerhalb der Kette); (b) W in Lesart (II) als Konvention festhalten (löst die Spannung zur Uhr von G nicht).
- Nächste freie Nummern H404, k632. Nächste Runde v5-r11 (soll H393–H403 aufnehmen).


## 03.12.2026 · H402 (k630) · Claude-Thread „weitermachen“

- **H402** (Vorab-Notiz `Vorab_H402.md` vor der Rechnung): Ist W auf Kern ⊕ drei Generationen (H400) dasselbe wie W auf Sondenpaar + Kerndublett (H394–H396)? **Widerlegt.** Die Lesarten (I) Vier-Moden mit Sonden und (II) G-Lesart (M = L(e₈)G) sind unverträglich: In (II) ist der ganze Kern span{e₀, e₈} 3/2-Eigenraum, in (I) liegt (e₀ − e₈)/√2 im −1-Raum; der W-Typ braucht genau eine Kernrichtung (a = 1), e₀ und e₈ zugleich geben (3, 3, −1, −1)/2. Der Bestand verneint Sonden = Generationen (native-operator-link.tex:181–188). Alle 45 geprüften G-verträglichen Operatoren sind blockdiagonal Kern ⊕ Richtungen (Mischblock 0, kleinster Abstand zur W-Form 0,8165); Brücken über J_B brauchen zwei gesetzte Zusatzwerte (κ = ±1, λ = −1) und brechen die G-Invarianz. Zwei verschiedene W: eine Wahl zwischen (I) und (II) ist nötig. Bilanz Strang W (H393–H402): kein Test trägt; teilweise H394–H397, H400, H401; widerlegt H393, H398, H399, H402. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen). Rechnung k630 Python, Gegenprobe k630b Wolfram (stimmen überein; Wolfram deckt die Operatorsuche nicht ab). Ordner `hilbert_shift_felder_2026_11_24/kern_zuordnung_w_h402/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) Strang W anhalten, H393–H402 mit Bilanz als Runde v5-r11 einbauen (Empfehlung: zehn Tests, zwei unverträgliche Teillesarten, kein „trägt“); (b) nur Lesart (II) weiterführen (W als Spektrum von G ohne Sonden; weniger empfohlen, die Spannung zur Uhr von G, H401, bleibt).
- Nächste freie Nummern H403, k631. Nächste Runde v5-r11 (soll H393–H402 aufnehmen).


## 03.12.2026 · H401 (k629) · Claude-Thread „weitermachen“

- **H401** (Vorab-Notiz `Vorab_H401.md` vor der Rechnung): Erzwingt S8 (ℂ-linear) L statt R bei der Ablesung von G, und welche Bestandswahl ist L/R? **Trägt teilweise, mit Gegenbefund.** S8 wählt nicht: L/L und R/R sind beide ℂ-linear (σ = ℓ, Lage N +1, Lage G −1), nur L/R und R/L sind antilinear. L = Hand der Feldgleichung (H267, D_θ, S5); R = Uhr von G (H345) mit positiven Frequenzen ½(3, 1, 1, 1); die W-Ablesung ½(3, −1, −1, −1) läuft gegen die Uhr (Spannung zu S6/S7). L/R = Lesart A/B aus H267, nicht Z2 (auf dem Kern L = R), nicht SÂ; keine Zeitumkehr des Bestands (C, K, J_B, T1) tauscht L·G und R·G. Nachträglich: H290-Sprache ist rechtshändig. Gesetzt: „L statt R“ = Lesart A aus H267. Bilanz Strang W (H393–H401): kein Test trägt; teilweise H394–H397, H400, H401; widerlegt H393, H398, H399; die offene Wahl ist neunmal gewandert. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen). Rechnung k629 Python, Gegenprobe k629b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/l_statt_r_h401/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) Strang W anhalten, H393–H401 mit Bilanz als Runde v5-r11 einbauen (Empfehlung: neun Tests, die Wahl wandert nur, letzte Lesart steht gegen S7); (b) Zuordnung des Kerns prüfen (Kern ⊕ drei Generationen gegen Sondenpaar + Kerndublett; weniger empfohlen, löst die Spannung zur Uhr von G nicht).
- Nächste freie Nummern H402, k630. Nächste Runde v5-r11 (soll H393–H401 aufnehmen).


## 03.12.2026 · H400 (k628) · Claude-Thread „weitermachen“

- **H400** (Vorab-Notiz `Vorab_H400.md` vor der Rechnung): Zieht eine Regel des Bestands den Eigenanteil der Vier-Moden-Kopplung ab (b = −a)? **Trägt teilweise.** Für Kopplungsmatrizen (λJ₄, Lepton-Gram) gibt es keine Regel (b → −a nur für N = 2). Tragend ist die G-Route: H = L(e₈)·G auf Kern ⊕ drei Generationsebenen (H267) hat das Spektrum ½(3, −1, −1, −1), ist spurfrei und exakt G-invariant (beide Lagen); W-Spektrum = 2g·L(e₈)G, Abzug des Eigenanteils = Spurfreiheit eines Erzeugers, W-Quotient 3 : −1 = 3 : 1 von G. Gesetzt: L statt R (R gibt ½(3, 1, 1, 1); L/R nicht als Z2 geprüft), Modenbasis (3-Eigenvektor = reiner Kern), Zuordnung (Kern = eine Mode + drei Generationen statt Paar (e₀, e₈) aus H395). Bilanz Strang W (H393–H400): H393 widerlegt, H394–H397 teilweise, H398/H399 widerlegt, H400 teilweise. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen). Rechnung k628 Python, Gegenprobe k628b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/eigenanteil_spurfrei_h400/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) Strang W anhalten, H393–H400 als Runde v5-r11 einbauen (Empfehlung); (b) L statt R erzwungen? (auch L/R gegen Z2 prüfen); (c) Zuordnung Kern ⊕ 3 Generationen gegen (A, B, e₀, e₈) klären.
- Nächste freie Nummern H401, k629. Nächste Runde v5-r11 (soll H393–H400 aufnehmen).

## 03.12.2026 · H399 (k627) · Claude-Thread „weitermachen“

- **H399** (Vorab-Notiz `Vorab_H399.md` vor der Rechnung): Gibt es im Bestand eine Operation auf den 9 HS(5)-Kopien, die die Kopienpaare über Kreuz mischt (D4 → S₄)? **Widerlegt.** Gram-Gruppe der 9 Kopien S₃ ≀ ℤ₂ (Ordnung 72), enthält S₄ nicht; Stabilisator induziert auf jeder Lepton-Auswahl genau D4; die 9 Lepton-Auswahlen bilden eine Bahn (alle 126: 9, 9, 36, 36, 36); von 27647 Turmoperatoren permutiert keiner die Kopienräume außer der Identität; keine der 126 Viererauswahlen gleich gekoppelt; Bahnmittel = D4-Gram. Nachträglich: G = ½ J₄ + ½ V, auch V = 1 gäbe Diagonale +½ statt b = −a; D4 → S₄ und Eigenanteil sind getrennte Lücken. Bilanz Strang W (H393–H399): sechs Rechnungen ohne „trägt“; gesetzt: D4 → S₄, Eigenanteil, Z2, Ψ_⊥ = Kern. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen). Rechnung k627 Python, Gegenprobe k627b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/d4_s4_kopien_h399/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) Strang W anhalten, H393–H399 als Runde v5-r11 (Empfehlung); (b) Abzug des Eigenanteils im Bestand suchen.
- Nächste freie Nummern H400, k628. Nächste Runde v5-r11 (soll H393–H399 aufnehmen).

## 03.12.2026 · H398 (k626) · Claude-Thread „weitermachen“

- **H398** (Vorab-Notiz `Vorab_H398.md` vor der Rechnung): Ist das H147-Dublett (c ⊗ e₀, c ⊗ e₇) in HS(5) über den Turm dasselbe Objekt wie der Kern span{e₀, e₈} in 𝕊? **Widerlegt.** Das Dublett lebt im Trägerraum V = ⊕ₖ 𝕆 der vier Kopien und liegt im Kern der Kopieneinbettung Φ: V → HS(5) (Φd₀ = Φd₇ = 0, exakt in allen 9 Auswahlen); es ist die lineare Abhängigkeit der Kopien, kein Objekt in HS(5). Der Kern span{e₀, e₈} ist Teilraum von 𝕊 ⊂ HS(5), e₈ in keiner Kopie; keine Turmabbildung (Einschluss, Verdopplung, 3673 Operatoren zweiter Ordnung) verbindet beide; nur T1 steigt über Φ auf C₃₂ ab, L_e₇ nicht. Die Übereinstimmung aus H397 ist rein strukturell (D4). Bilanz Strang W (H393–H398) ohne „trägt“; gesetzt: D4 → S₄, Eigenanteil, Z2, Ψ_⊥ = Kern. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen). Rechnung k626 Python, Gegenprobe k626b Wolfram (stimmen überein; erster Wolfram-Lauf hatte den Nullraum falsch transponiert, in der Datei vermerkt). Ordner `hilbert_shift_felder_2026_11_24/dublett_kern_einbettung_h398/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) Strang W anhalten, H393–H398 als Runde v5-r11 (Empfehlung); (b) D4 → S₄ aus den 9 HS(5)-Kopien suchen; (c) Abzug des Eigenanteils im Bestand suchen.
- Nächste freie Nummern H399, k627. Nächste Runde v5-r11 (soll H393–H398 aufnehmen).

## 03.12.2026 · H397 (k625) · Claude-Thread „weitermachen“

- **H397** (Vorab-Notiz `Vorab_H397.md` vor der Rechnung): Sind die vier Kopien (H142/H146/H147) dieselbe Vierheit wie „zwei Sonden + Kerndublett“ am W-Punkt? **Trägt teilweise.** Die 9 H142-Auswahlen mit Kern ∋ 0, 1 haben die Restlinie c = (−1, −1, 1, 1) und teilen die Kopien 2 + 2; Gram-Symmetrie D4 (nicht S₄), Lepton-Gram ½J₄ + ½·1 + Rest, Spektrum {5/2, ¾, ¾, 0}; Führungsvektor (1, 1, 1, 1)/2 gibt nach Zusammenlegen eines Paares exakt (¼, ¼, ½). Das H147-Dublett (c ⊗ e₀, c ⊗ e₇) trägt exakt die Kernstruktur (T1 = C, L_e₇ = L8, L_e₇·T1 = σ_x = J_B, D4); θ = π/4 = σ_x-Fixpunkt = Koide-45° = Kern-45°. Gesetzt bleiben D4 → S₄, Abzug des Eigenanteils (b = +½ statt −a), Zuordnung Paar ↔ Rolle, Einbettung HS(5) ↔ 𝕊. Bilanz: vierte Runde in Folge teilweise (H394–H397); offene Wahl von „N = 4 mit Zuordnung“ zu „D4 → S₄“ gewandert. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen; Z2 = Kern-45° auf zweitem Bestandsobjekt bestätigt, nicht hergeleitet). Rechnung k625 Python, Gegenprobe k625b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/vierheit_kopien_w_h397/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) Strang W anhalten, H393–H397 als Runde v5-r11 (Empfehlung); (b) Einbettung H147-Dublett ↔ Kern prüfen; (c) D4 → S₄ aus den 9 HS(5)-Kopien suchen.
- Nächste freie Nummern H398, k626. Nächste Runde v5-r11 (soll H393–H397 aufnehmen).

## 03.12.2026 · H396 (k624) · Claude-Thread „weitermachen“

- **H396** (Vorab-Notiz `Vorab_H396.md` vor der Rechnung): Gibt eine Feld-Bilinearform mehrerer Kerne die gleiche Kopplung der vier Moden am W-Punkt? **Trägt teilweise (schwach).** Keine Mehrkern-Bilinearform im Bestand gibt g(J₄ − 1); gleiche Beträge auf vier Moden nur aus dem H147-Vektor (1, 1, 1, 1) (Skalaraustausch λJ₄, Diagonale λ statt −λ). Ein Summenfeld ohne Eigenanteil gäbe genau g(J_N − 1), steht aber nicht im Bestand; Vierkern-Generator der Erkundung hat S₄-Anteil 0. Endstand: W = Austauschteil des Summenfelds von vier gleich gekoppelten Moden; gesetzt N = 4 mit Zuordnung, Abzug des Eigenanteils (Diagonalenergie H381), Z2 (J_B statt C). Bilanz: dritte Runde in Folge teilweise (H394–H396). Seed-Liste gleich. Rechnung k624 Python, Gegenprobe k624b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/mehrkern_ablesung_h396/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) Strang W anhalten, H393–H396 als Runde v5-r11 (Empfehlung); (b) Abzug des Eigenanteils im Bestand suchen; (c) N = 4: vier Kopien = zwei Sonden + Kerndublett?
- Nächste freie Nummern H397, k625. Nächste Runde v5-r11 (soll H393–H396 aufnehmen).

## 03.12.2026 · H395 (k623) · Claude-Thread „weitermachen“

- **H395** (Vorab-Notiz `Vorab_H395.md` vor der Rechnung): Trägt Ψ_⊥ den Kern span{1, e₈}? **Trägt teilweise.** Mit innerem Block g·J_B und J_B-Invarianz (trivial auf A, B) folgt w ∝ (1, 1) = Kern-45°, ε = g ohne Spinbilanz, 135° entkoppelt mit −g. Beträge (innerer Block = g, |w| = g) nicht aus dem Bestand; nur die volle S₄ der vier Moden gibt sie (nicht im Bestand). Innerer Block C gibt den W-Punkt bei 0°, J_B gegen C ist Z2 in neuer Gestalt; die Spin-Lesart H382 ist der invariante Dreiraum der Kern-Lesart. Bilanz (zweimal teilweise, H394/H395): offene Wahl ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B statt C, gleiche Beträge); Ziel (3g, −g) selbst gesetzt. Seed-Liste gleich (Umbenennung mit Teilherleitung der Richtung). Rechnung k623 Python, Gegenprobe k623b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/psi_perp_kern_h395/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) Strang W anhalten, H393–H395 als Runde v5-r11 (Empfehlung); (b) Mehrkern-Ablesung (S₄ der vier Moden?); (c) Frame-Tausch Sondenpaar ↔ Kern im Bestand suchen.
- Nächste freie Nummern H396, k624. Nächste Runde v5-r11 (soll H393–H395 aufnehmen).

## 03.12.2026 · H394 (k622) · Claude-Thread „weitermachen“

- **H394** (Vorab-Notiz `Vorab_H394.md` vor der Rechnung): Legen die triadischen Austauschslots des OP5-Blocks χ/g_Y = √2 fest? **Trägt teilweise.** Keine Bestandsform von 𝒯/𝓜₁₆ legt χ/g fest (nur Symbole); feste Formen geben χ/g ∈ {0, 1}. Im vollständig gleich gekoppelten Graphen mit Ψ_⊥ der Dimension n: χ = √n g, ε = (n − 1)g, W-Punkt ⇔ n = 2. Lesart: vier gleich gekoppelte Moden, Ω + g = g·J₄, v = Gleichvektor mit zwei zusammengelegten Moden (nachträglich). Gesetzt: dim Ψ_⊥ = 2 (Bestand lässt die Dimension offen, `native-operator-link.tex:181–185`). Bilanz W H382–H394: offene Wahl ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2. Seed-Liste gleich (Umbenennung). Rechnung k622 Python, Gegenprobe k622b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/austauschslots_op5_h394/`. Wiki und Seed-Liste nachgezogen; Artikel nicht angefasst.
- **Weggabel bei Marc:** (a) H395: Trägt Ψ_⊥ den Kern span{1, e₈}? (b) Mehrkern-Ablesung; (c) Strang anhalten, Runde v5-r11.
- Nächste freie Nummern H395, k623. Nächste Runde v5-r11 (soll H393, H394 ff. aufnehmen).

## 03.12.2026 · H393 (k621) · Claude-Thread „weitermachen“

- **H393** (Vorab-Notiz `Vorab_H393.md` vor der Rechnung): Gibt der Bestand eine Abbildung Kern span{1, e₈} → gerade Triaden-Ebene (s, e₃)? **Widerlegt.** Φ = ±1 (e₀ → s, e₈ → e₃) ist die einzige Lösung von Φ C Φ⁻¹ = S, Φ (L8·C) Φ⁻¹ = J_v, reine Konvention (H384 B3). M1 (Spiegelung gegen Drehung) und M2 (Koide-45° in mitdrehender Ebene, K = ⅔ für jedes δ) scheitern, M3 ohne Matrix. W behält die Setzung C ↔ S. Nachträglicher Nebenbefund: (T_⊥/√2)·S = L8|Kern. Seed-Liste gleich. Rechnung k621 Python, Gegenprobe k621b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/kern_triade_abbildung_h393/`. Wiki (Forschungsstand, Offene-Probleme) und Seed-Liste nachgezogen; Artikel nicht angefasst.
- Nächster Schritt: **H394** triadische Austauschslots in OP5 (native Quelle für ε = g, χ = √2 g), danach Mehrkern-Ablesung.
- Nächste freie Nummern H394, k622. Nächste Runde v5-r11 (soll H393 ff. aufnehmen).

## 03.12.2026 · Runde v5-r10 eingebaut · Claude-Thread „Anhalten, Runde v5-r10“

- **Runde v5-r10** (H382–H392, Strang Z2 von Marc angehalten): Rundentext in `sources/research/parts/v5-research-layers.tex`, Label `sec:v5-r10-w-mediator-compensator`, Ordner `notes/research/v5_r10_w_vermittler_kompensator_z2/` (README, `rounds/v5_r10_round.tex`), Eintrag in `qam/editions/v5_research_notes.json`. Elf Theoremlets r10.1–r10.11: H382, H383, H384, H386, H387, H388, H389, H391 tragen teilweise, H385 und H390 widerlegt, H392 Erkundung.
- Begriffe festgeschrieben: Frame-Tausch links J_B = L8·C, rechts X = R8·C, Kern-Projektor J_L = L8⁻¹R8 = J_B·X (Klein-Gruppe); „Kompensator“ für die Familie (ersetzt den Namensvorschlag aus H388). **Berichtigung zu H390** ausdrücklich in der Runde: Restgruppe kπ/3 gilt nur auf dem Kern, auf 𝕊 kπ (H391); H390 nicht umgeschrieben.
- Bilanz H386–H392: offenes Bit = Vorzeichen β ⇔ Kompensator-Kanal ⇔ keine stetige Symmetrie der Kernphase; unter D4 nur 0°/45°; Wert ⅔ seit H386 nicht angepasst. Seed-Liste gleich (7 Zahlen, 2 Bits, 11 Setzungen), Register v5.9.0 unverändert, keine Veröffentlichung.
- Wiki (Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt, Content-overview, Wiki-Pflege), Seed-Liste, AGENTS.md und Artikelentwürfe (Preprint, Physik-Paper) nachgezogen.
- Nächste Runde v5-r11. Nächste freie Nummern H393, k621.

## 03.12.2026 · H392 (k620, Erkundung) · Claude-Thread „weitermachen“

- **H392** (Erkundung, keine Vorab-Notiz): Entscheidet der Kernblock allein Z2? **Nein.** Auf dem Kern bilden Fluss und Spiegelungen C, J_B die Diedergruppe D4; die Kopien-ℤ₃ wirkt dort nur als ±1. D4-invariante Quartiken sind nur bei 0° und 45° stationär, die Lage entscheidet das Vorzeichen 2a − b (Bit aus H386). Seed-Liste gleich. Rechnung k620 Python, Gegenprobe k620b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/kernblock_z2_h392/`.
- Bilanz H386–H392: sieben Schritte, das offene Bit ist gleich geblieben (Vorzeichen β = Kanal = Symmetrie der Kernphase). Struktur hergeleitet: Kandidaten nur 0°/45°, Wert ⅔ nicht angepasst, Klein-Gruppe der Kompensatoren, Restgruppe πℤ (𝕊) bzw. D4 (Kern).
- Empfehlung: Strang Z2 anhalten, H382–H392 als Runde v5-r10 einbauen.
- Nächste freie Nummern H393, k621. Nächste Runde v5-r10 (soll H382–H392 aufnehmen).

## 03.12.2026 · H391 (k619) · Claude-Thread „weitermachen“

- **H391** (Vorab 2a6e643): Fällt die Restgruppe t = kπ/3 des Flusses (H390) mit der Kopien-Symmetrie ℤ₃ zusammen? **Trägt teilweise.** U_{2π/3} = −ψ permutiert die Kopien (schon r77.2), {±ψ^k} = ℤ₃ × ℤ₂. Die Restgruppe der J_B-Quartik auf 𝕊 ist aber πℤ, die Kopiengruppe 2πℤ/3; Schnitt nur ±1. Berichtigung zu H390: kπ/3 gilt nur auf dem Kern, auf 𝕊 kπ. Seed-Liste gleich. Rechnung k619 Python, Gegenprobe k619b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/restgruppe_kopien_h391/`.
- Bilanz H386–H391: Die offene Wahl ist ein Bit geblieben; sechs Runden in Folge haben es nur umbenannt oder eingegrenzt, es lässt sich nicht an die Kopien-Symmetrie anhängen. ⅔ seit H386 nicht angepasst.
- Weggabel bei Marc: (a) Strang Z2 anhalten, H382–H391 als Runde v5-r10 einbauen, mit Berichtigung zu H390 (Empfehlung) / (b) Kernblock allein weiterverfolgen (dort ℤ₃ ⊂ Restgruppe) / (c) zurück zu OP5.
- Nächste freie Nummern H392, k620. Nächste Runde v5-r10 (soll H382–H391 aufnehmen).

## 03.12.2026 · H390 (k618) · Claude-Thread „weitermachen“

- **H390** (Vorab a9b885c): Wählt eine Symmetrie der Feldwirkung den Kanal von 𝓗_C in der Klein-Gruppe {J_B, X, J_L}? **Widerlegt.** Der Bestand nennt keine Symmetrie von S, die einseitige (J_B, X) von zweiseitigem Kanal (J_L) trennt, und keine Transformationsregel für 𝓗_C (nur `thm:gauge-invariance`, diskret). Einseitige Kanäle brechen jede stetige Kandidaten-Symmetrie (Fluss, Phase), J_L ist invariant. Z2 über den Kompensator ⇔ Kernphase ohne stetige Symmetrie, Rest t = kπ/3. Seed-Liste gleich. Rechnung k618 Python, Gegenprobe k618b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/kanal_symmetrie_h390/`.
- Bilanz H386–H390: Die offene Wahl ist ein Bit geblieben und fünfmal umbenannt worden; ⅔ seit H386 nicht mehr angepasst, K = ⅔ gemessen, nicht gesetzt.
- Weggabel bei Marc: (a) Strang Z2 anhalten, H382–H390 als Runde v5-r10 einbauen (Empfehlung) / (b) prüfen, ob die Restgruppe kπ/3 mit den Kopien (H237) zusammenfällt / (c) zurück zu OP5.
- Nächste freie Nummern H391, k619. Nächste Runde v5-r10 (soll H382–H390 aufnehmen).

## 03.12.2026 · H389 (k617) · Claude-Thread „weitermachen“

- **H389** (Vorab 6621ce8): Ist der Kompensator ein einziges Objekt, das sich erst beim Messen als J_B oder L8⁻¹R8 zeigt? **Trägt teilweise.** J_B und L8⁻¹R8 vertauschen exakt und bilden mit X = R8·C eine Klein-Gruppe, J_L = J_B·X. Gleich nur am 45°-Strahl des Kerns (Koide-Punkt, einziger gemeinsamer Fixstrahl); sonst verschieden, die Krümmung trennt sie. Weggabel jetzt: Kanal von 𝓗_C in der Klein-Gruppe. Namensvorschlag: Frame-Tausch links J_B, rechts X, Kern-Projektor J_L, „Kompensator“ für die Familie. Seed-Liste gleich. Rechnung k617 Python, Gegenprobe k617b Wolfram (stimmen überein). Ordner `hilbert_shift_felder_2026_11_24/ein_kompensator_messung_h389/`.
- Weggabel bei Marc: (a) Strang Z2 anhalten, H382–H389 als Runde v5-r10 einbauen (Empfehlung) / (b) H390: wählt eine Links-rechts-Symmetrie der Feldwirkung den Kanal? / (c) zurück zu OP5.
- Nächste freie Nummern H390, k618. Nächste Runde v5-r10 (soll H382–H389 aufnehmen).

## 03.12.2026 · H388 (k616) · Claude-Thread „weitermachen“

- **H388** (Vorab 054defe): Welches J meint der Heisenberg-Kompensator im Bestand, J_B oder L8⁻¹R8? **Trägt teilweise.** Zwei Objekte unter einem Namen: J_B-Gruppe (Frame-Tausch) 15 rechnende Stellen, L8⁻¹R8-Gruppe (Kern-Projektion) 7; dazu 2 abstrakte, 1 eigene Lesart (r42/r43), 1 unstimmige (`thm:hc-quasiconformal`), 4 ohne Träger. 𝓗_C der Feldwirkung hängt nur an einem abstrakten J² = 1; die Weggabel entscheidet der Bestand nicht. Namensvorschlag: „Frame-Kompensator“ ½(1 + J_B) und „Kern-Projektor“ ½(1 + L8⁻¹R8). Seed-Liste gleich. Rechnung k616 Python, Gegenprobe k616b Wolfram. Ordner `hilbert_shift_felder_2026_11_24/kompensator_j_lesart_h388/`.
- Weggabel bei Marc: (a) Strang Z2 anhalten, H382–H388 als Runde v5-r10 mit dem Namensvorschlag einbauen (Empfehlung) / (b) Lesart von 𝓗_C ausdrücklich setzen / (c) zurück zu OP5.
- Nächste freie Nummern H389, k617. Nächste Runde v5-r10 (soll H382–H388 aufnehmen).

## 03.12.2026 · Weggabel Kompensator-J · Claude-Thread „weitermachen“

- Offene Weggabel nach H387 (Marc zuerst J_B gewählt, dann unsicher: „das andere könnte aber auch sein“): Meint der Heisenberg-Kompensator ½(1 + J) **J = J_B** (Frame-Tausch, wie `prop:compensator` und S1; Minimum der Kompensator-Quartik bei 45°) oder **J = L8⁻¹R8** (r79.1(c), Kern-Projektion; Quartik auf dem Kern flach)? Nicht entschieden, in der Seed-Liste bei Z2 als Weggabel vermerkt.
- Nächste freie Nummern H388, k616. Nächste Runde v5-r10 (soll H382–H387 aufnehmen).

## 03.12.2026 · H387 (k615) · Claude-Thread „weitermachen“

- **H387** (Vorab f31c7e8): Legt der Heisenberg-Kompensator das Vorzeichen β > 0 fest? **Trägt teilweise.** Ausintegriert gibt 𝓗_C eine anziehende Quartik, im J_B-Kanal Minimum exakt bei 45° (K = ⅔). Der Bestand legt Kanal (J_B in r83, L8⁻¹R8 in r79) und λ_H > 0 nicht fest, kein Ψ⁴-Glied für Beschränktheit α₀ > g; das Vorzeichen aus H386 ist nur umbenannt. Seed-Liste gleich. Rechnung k615 Python, Gegenprobe k615b Wolfram. Ordner `hilbert_shift_felder_2026_11_24/z2_vorzeichen_kondensation_h387/`.
- Bilanz H386–H387: Wahl wanderte von „Wert ⅔“ über „ein Vorzeichen“ zu „Kanal des Kompensators“; gesetzt bleibt ein Bit, keine Zahl.
- Weggabel bei Marc: (a) anhalten und Runde v5-r10 einbauen (Empfehlung) / (b) Wörterbuch-Frage J_B gegen L8⁻¹R8 für den Kompensator entscheiden / (c) zurück zu OP5.
- Nächste freie Nummern H388, k616. Nächste Runde v5-r10 (soll H382–H387 aufnehmen).

## 03.12.2026 · H386 (k614) · Claude-Thread „weitermachen“

- **H386** (Vorab 56333de): Folgt Z2 (Kern bei 45°) aus der Frame-Gleichberechtigung S1, also „Kern fest unter J_B“? **Trägt teilweise.** J_B = L8·C ist Symmetrie der Feldregel mit t ↦ −t; mit J_B als Tausch stehen auf dem Kern 1 gegen 1 Komponenten, der Fluss landet in 190/190 Fällen exakt bei K = ⅔ (r63-Verschiebung 0,672 entfällt). Vorzeichen β (2a − b = 4β) bleibt gesetzt; Z2 = S1 auf dem Kern + Vorzeichen. Seed-Liste gleich (Z2 umgeschrieben). Rechnung k614 Python, Gegenprobe k614b Wolfram. Ordner `hilbert_shift_felder_2026_11_24/z2_frame_tausch_h386/`.
- Weggabel bei Marc: (a) anhalten und Runde v5-r10 einbauen (Empfehlung) / (b) H387 Vorzeichen β aus Kondensation (I4, r63.3) im 1-gegen-1-Bild / (c) zurück zu OP5.
- Nächste freie Nummern H387, k615. Nächste Runde v5-r10 (soll H382–H386 aufnehmen).

## 03.12.2026 · H385 (k613) · Claude-Thread „weitermachen“

- **H385** (Vorab 3f62cd1): Gibt es einen gemeinsamen Grund für Z2 (Kern bei 45°) und den W-Vektor? **Widerlegt.** Kein Bestandsoperator ist auf Kern und Triade
  zugleich die 45°-Spiegelung: Kern L8·C = J_B = i·z̄, Triade T_⊥ (spin-umklappend); die Kopplung überträgt den Winkel nicht (zwei Bedingungen bleiben zwei).
  Nachträglich: Z2 ⇔ Kern fest unter J_B, Nähe zu H317. Bilanz H381–H385. Seed-Liste gleich. Rechnung k613 Python, Gegenprobe k613b Wolfram. Ordner
  `hilbert_shift_felder_2026_11_24/z2_w_gemeinsam_h385/`.
- Weggabel bei Marc: (a) Strang „W-Vermittler“ anhalten und Runde v5-r10 einbauen (Empfehlung) / (b) Test „Z2 = Kern fest unter J_B, gegen S1“.
- Nächste freie Nummern H386, k614. Nächste Runde v5-r10 (soll H382–H385 aufnehmen).

## 03.12.2026 · H384 (k612) · Claude-Thread „weitermachen“

- **H384** (Vorab fb4f136): Ist der Kopplungsvektor des W-Vermittlers der Koide-Kern bei 45° (Z2) in der Triade? **Trägt teilweise.** v = (s + e₃)/√2 ist der
  45°-Zustand der geraden Triaden-Ebene, J_v hat die Form der Z2-Spiegelung L8·C (H380): W-Wahl und Z2 sind dieselbe Form einer Wahl. Der Bestand hat auf der
  Triade nur die Achsen 0°/90° (399 Wörter, 122 Involutionen); die Zuordnung Kern → Triade ist gesetzt. Berichtigung: Gleichklang mit H288 nur spektral
  (J aus H288 ist auf dem Kern die Identität). Seed-Liste gleich. Rechnung k612 Python, Gegenprobe k612b Wolfram. Ordner
  `hilbert_shift_felder_2026_11_24/w_vektor_quelle_h384/`.
- Bilanz H381–H384: ε → χ/g = √2 → Vektor b → 45°-Spiegelung gegen S; ein Grund für 45° fehlt bei Z2 und bei W.
- Weggabel beim Autor: (a) Strang „W-Vermittler“ anhalten und Runde v5-r10 einbauen (Empfehlung) / (b) gemeinsamer Grund für Z2 und W als neuer Ansatz.
- Nächste freie Nummern H385, k613. Nächste Runde v5-r10 (soll H382–H384 aufnehmen).

## 03.12.2026 · H383 (k611) · Claude-Thread „weitermachen“

- **H383** (Vorab d1c5213): Liefert der Bestand die Rang-eins-Form −g + 4g|v⟩⟨v| des W-Vermittlers? **Trägt teilweise.** Rang eins ist nativ (einzelner
  gelückter Modus, `native-operator-link.tex`), der Kopplungsvektor b aber frei. W-Kanalbedingung allein ⇔ b₃² = 2b₁² ⇔ axiale Neutralität, also
  Umbenennung, keine unabhängige Begründung. Axiale Neutralität des Vermittlers steht nicht im Bestand (nur für Anfangsdaten). Seed-Liste gleich.
  Rechnung k611 Python, Gegenprobe k611b Wolfram. Ordner `hilbert_shift_felder_2026_11_24/w_rang_eins_vermittler_h383/`.
- Bilanz H381–H383: offene Wahl nur umformuliert (ε, χ/g_Y, Vektor b); Ziel 3g : −g selbst gesetzt.
- Weggabel beim Autor: (a) Strang „Kopplungen des W-Vermittlers“ anhalten (Empfehlung) / (b) native Quelle für den Kopplungsvektor eines einzelnen
  Modus suchen (etwa Spin-Komponenten mit Clebsch-Gewichten).
- Nächste freie Nummern H384, k612. Nächste Runde v5-r10 (soll H382 und H383 aufnehmen).

## 03.12.2026 · H382 (k610) · Claude-Thread „weitermachen“

- PR #629 (H381, Runde v5-r09, Artikel) auf Karte des Autors gemergt (ea2e4c3). Danach Autor: „strang wieder aufnehmen“ (W/OP5).
- **H382** (Vorab 0596ec9): Spinbilanz der OP5-Triade im Triadenblock `prop:triadic-two-probe`. **Trägt teilweise.** Stationär + symmetrisch +
  Axialspin null ⇒ ε = g_Y (jedes χ); W verlangt dann χ = √2 g_Y; kein Kandidat des Bestands gibt √2. Nachträglich: am W-Punkt Ω_△ = −g + 4g|v⟩⟨v|,
  v = (1, 1, √2)/2 (Rang-eins-Vermittler durch den spinbilanzierten Zustand). Seed-Liste gleich. Ordner `hilbert_shift_felder_2026_11_24/w_spinbilanz_triade_h382/`.
- Weggabel beim Autor: (a) ruhen, H382 in v5-r10 / (b) H383: Rang-eins-Form nativ (Schließungsfunktional Λ, Vermittler durch spinbilanzierten
  Zustand)? / (c) gemeinsame Mehrkern-Ablesung.
- Artikel auf Stand v5-r09; H382 kommt mit v5-r10. Nächste freie Nummern H383, k611, Runde v5-r10.

## 03.12.2026 · H381 (k609) · Claude-Thread „weitermachen“

- PR #628 (OP5-Erkundungen Vektortorsion und drei Sondenmoden aus dem lokalen Klon, dazu H381-Vorab) vom Autor gemergt.
- Ziel des Autors: „Setze die Arbeit an W und OP5 fort“ (Karte nach H380 damit erledigt; Strang „Grund für 45°“ nicht weiter).
- **H381** (Vorab 3329c49): Legt die Drei-Moden-Koframe (#628) die Diagonalenergie ε = 2g der dritten Sonde des W-Vermittlers (#627) fest?
  **Widerlegt.** d entkoppelt, J = ¼(P_s − P_d); zulässige ε (J > 0 auf dem Zweig) ohne Auszeichnung von 2g; Nullmode ε(g + F/4) = 2g² nur
  im Grenzwert t → ∞ (Rückwirkung abgeklungen); V_t = 0, ä = 0, Max J zeichnen 2g nicht aus; adiabatische Mitführung bei keinem ε. Seed-Liste
  gleich. Rechnung k609 Python und Gegenprobe k609b Wolfram (Sonnet). Ordner `hilbert_shift_felder_2026_11_24/w_nullmode_koframe_h381/`.
- Autor auf der Karte: „Anhalten, Runde v5-r09“. Strang „W aus OP5-Sonden“ ruht. Offen bleiben als Ausweg: triadische Austauschslots des
  Companion-OP5-Blocks / gemeinsame Mehrkern-Ablesung aus einer Feld-Bilinearform.
- **Runde v5-r09** (H379–H381 und die Erkundungen #626–#628): Label `sec:v5-r09-fair-half-quarter-phase` in `v5-research-layers.tex`, Ordner
  `notes/research/v5_r09_faire_haelfte_viertelphase/`, Eintrag in `qam/editions/v5_research_notes.json`, Wiki (9 Seiten), AGENTS.md (nächste Runde v5-r10).
  Guard-Linter 0 Treffer. Kein pdflatex im Container, Bau über CI. Register v5.9.0 und Seed-Liste unverändert.
- **Artikel auf v5-r09:** Preprint (Entwurf nach 0.8.0; 08-tests, 06-geometry, Änderungsanhang, `layerv5r09`) und OOTF (Entwurf nach 1.5.0; Abstract,
  06-beta, 08-lambda-op5 neuer Unterabschnitt „probe coframe“, 09-open, C-changes). Versionen und DOIs unverändert.
- Nächste freie Nummern H382, k610, Runde v5-r10.

## 03.12.2026 · OP5-Sonden-Koframe (ChatGPT-Arbeit nachgetragen, Claude-Thread „weitermachen“)

- Zwei ChatGPT/Codex-Erkundungen lagen nur ungetrackt im lokalen Klon und sind jetzt im Repo: `analysis/OP5_Vector_Torsion_Field_Equation.md` (Auslese e^a = DX^a: antisymmetrische Torsion erzwingt ä = 0; Vektortorsion braucht V_t = 1/t − H; räumliche Koframe-Gleichung Π_Sonden − ρ_vac = 1/(κt²)) und `analysis/OP5_Triadic_Sonde_Field_Equation.md` (zwei Dirac-Sonden scheiden aus, X⁰ = 0; drei Moden geben ein lokales beschleunigtes Beispiel, a³t beschränkt). Python-Ausgaben in der Cloud reproduziert (nur Zeilenenden verschieden). Erkundungen ohne H-, k- oder Rundennummer; Seed-Liste gleich, OP5 offen.
- Weiter offen beim Autor: Karte nach H380 (Strang „Grund für 45°“ anhalten und H379 + H380 als v5-r09 einbauen, Empfehlung / H381 / anderer Seed-Eintrag). Nächste freie Nummern H381, k609, Runde v5-r09.

## 03.12.2026 · OP5-Anschluss der W-Erkundung

- OP5 liefert eine Prüfmethode für die Kopplung zwischen Summen- und Differenzkanal. Die passenden phasenreferenzierten Messdaten fehlen. Im gleich gekoppelten Dreisondenmodell ist die notwendige Verstimmung ε=2g äquivalent zur Nullmode des geraden Sondenblocks. Die bekannte Eichrichtung und die Invarianz des Blocks erzwingen sie nicht. OP1 und OP5 bleiben offen. [Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_hc_halb_h380/Erkundung_W_Vermittler.md)
- Erkundung ohne neue H-, k- oder Rundennummer. Die Artikelentwürfe stehen weiterhin auf v5-r08.

## 03.12.2026 · Erkundung zur HC-Viertelphase

- W=P₊−iP₋ als markierter, stromerhaltender Schaltungsschritt reproduziert. Vier feste π/6-Tausche und eine gemeinsame Ablesung mit ungefilterter HS(0)-Referenz liefern etwa 4,85 % Erfolgswahrscheinlichkeit. Eine alternative gewichtete Tauschsumme wählt die verlangte Spin-1-Überlagerung aus.
- H270 und H359 begründen weder die Mehrkern-Wechselwirkung noch die gemeinsame Ablesung. Das Ziel der Herleitung aus der Feldgleichung ist blockiert. OP1 bleibt offen, kein Seed entfällt. [Erkundung](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/kern_hc_halb_h380/Erkundung_HC_Viertelphase.md)
- Erkundung ohne neue H-, k- oder Rundennummer. Artikelentwürfe auf Stand v5-r08.

## 03.12.2026, früh · H378–H380 (k606–k608) · Claude-Thread „weitermachen“

- Autor „weiter“ zur Weggabel nach H377: Wandbild ruht, H377 in v5-r08; auf der Karte „Erst H378: S11 gleich S4?“.
- **H378**: Fällt S11 („N̂ reell“) mit S4 (Lage „keine Gerade“) zusammen? **Trägt teilweise, Antwort nein.** Im Feldbild H293/H295 gilt in beiden Sektoren σ·λ = 2ℓ sin 6δ (alle 1344 + 336 Konfigurationen), die Lage ℓ kürzt sich aus jedem Sektorvergleich heraus. Den Re-Zweig π/6 − |φ| wählt erst die neue Regel σ_Re = σ_Im (gleiche Orientierung der Flavor-Algebra); auf [0°, 60°] gleich b² ≥ 0, global 50 % (sin 6δ ungerade, b² gerade). Rest² im Re-Sektor 0,945. Feldbild sieht s_b nicht. Seed-Liste gleich, Vermerk bei S11 ersetzt. Gegenprobe k606b (Python) bestätigt.
- H378 gemergt (PR #622, 1591dcd); Issues #11 (OP4) und #17 kommentiert.
- **Runde v5-r08** (H377, H378): Schicht `sec:v5-r08-flow-branch-position` in `v5-research-layers.tex`, Ordner `notes/research/v5_r08_wandfluss_zweig/`, Eintrag in `qam/editions/v5_research_notes.json`, Wiki (8 Seiten), AGENTS.md (nächste Runde v5-r09). Lokaler Bau 1769 Seiten, 0 Overfull, 0 Fehler; Guard-Linter nur „W_all“ am Wort „wall“ (5). Runde gemergt (PR #623, 02e69eb); Issues #10, #11, #17 kommentiert.
- **Artikel auf v5-r08:** Preprint (Entwurf nach 0.8.0, 104 S.) und „One Object, Three Frames“ (Entwurf nach 1.5.0, 80 S.); H377 in Kap. β (OOTF 06-beta, Preprint 5.4), H378 bei der Lage (OOTF 04-particles, Preprint 5.10), Änderungsanhänge, Bibliografie `layerv5r08`.
- Autor „weiter“ und Karte „H379: λ = ⅔ gleich K = ⅔?“ → **H379** (k607): **trägt teilweise.** λ = d/N (Rahmen), K = 1/(N cos²θ); in der Ebene bei 45° K = λ = 2/N für jedes N, im Simplex d ≥ 3 nicht; K = λ ⇔ θ = 45° (= Z2). Brücken (Dublettanteil der Kopien-Basis ⅔ gegen ½, 1/√2 aus H290) tragen nicht. Seed-Liste gleich.
- PR #624 (Artikel auf v5-r08, dazu H379) nach grüner CI gemergt (a41623f); Issue #17 kommentiert.
- Autor „weiter“ und Karte „H380: Kernanteil ½ aus dem HC“ (nimmt den angehaltenen Strang „t = it“ wieder auf) → **H380** (k608, Vorab 613efd1): **trägt teilweise.** HC der Koide-Ablesung = Zeitumkehr C; K = ⅔ ⇔ Kern fair unter C (exakt). Zeitumkehrungen exp(a L8 + b R8)·C kehren alle G um, die Feldregel wählt keine; reell fair nur durch eine zweite Zeitumkehr 45° gegen C (= T1 aus H322), in der Spin-Lift-Familie mit Richtungen auf den Bäumen; Datenpunkt bräuchte b/a = 1,789. Seed-Zahl gleich. Bilanz zu Z2 in der Notiz; Empfehlung: Strang „Grund für 45°“ anhalten. H379 und H380 kommen in die Runde v5-r09.
- H380 gemergt (PR #625, 9bdd966); Issue #17 kommentiert. Python-Gegenprobe k608b mit Qiskit 2.6.2 bestätigt alles.
- **Offen beim Autor (Karte nach H380):** (1) Strang „Grund für 45°“ anhalten, H379 + H380 als Runde v5-r09 einbauen (Empfehlung) / (2) H381: Ist die Ablesung selbst eine Zeitumkehr, die gegen die der Feldregel um 45° gedreht sein muss? / (3) anderer Seed-Eintrag.
- Stand gespeichert 03.12.2026 (Autor „aktuellen zustand speichern“). Artikel: Preprint und OOTF auf Stand v5-r08; H379/H380 noch nicht in den Artikeln (kommen mit v5-r09).
- Nächste freie Nummern H381, k609, Runde v5-r09.

## 02.12.2026, nachts (2) · H377 (k605) · Claude-Thread „weitermachen“

- **v5-r07 gemergt** (PR #619, b241287).
- **H377** (Autor „erst h377“): Folgt β = η aus der Wandgleichung? **Widerlegt.** Mit Querimpuls: Γ₈Γ_a koppelt den Kern nur an span{e_a, e_{8+a}}; im Block T² = m² + p² (Schub), im Rest (N + m/2)² = p². Null-Fluss nur bei p = ± i m (Schwelle E² = k² + m²), dort Raten gleich ½ (Jordan), η = 0. η = ½ ln 3 nur bei T² > 0 (Lesungen ½, 1/√3). Seed-Liste gleich. Nachträglich: Wert ½ = Spektralversatz H270; 12 Richtungs-Wandmoden quer mit Geschwindigkeit 1, Kern quer flach. Hauptrechnung Wolfram k605, Gegenprobe Python k605b (Sonnet). Ordner `hilbert_shift_felder_2026_11_24/null_lesart_h377/`.
- Empfehlung: Strang „Wandbild für β_sym“ (H374–H377) ruhen lassen; H377 in die nächste Runde v5-r08.
- **Windows-Test beschleunigt** (Auftrag des Autors, PR #621): Schema-Spiegelung in `qam/store/orm.py` je Schema zwischengespeichert, Frame-Prämissen-Store einmal je Testklasse, `mask_comments` per Regex, `counting_root` und reine Boot-Proben zwischengespeichert. `tests (windows-latest)` 10:16 → 4:46 min (Store 7:36 → 3:08, Boot 1:19 → 0:18). Schritt 0.05 in `zenodo-release.md` und der Punkt in AGENTS.md gestrichen.
- Nächste freie Nummern H378, k606, Runde v5-r08.

## 02.12.2026, nachts · H368–H376 (k596–k604) · Claude-Thread „weitermachen“

- **v5-r06 gemergt** (PR #614, 9f668db); Issues #10, #11, #17 kommentiert.
- **H368** (Auftrag Autor „versuche es ruhig weiter … Umbenennungen“): Tiefe als ln r, Zylinder ℝ × S³. p₈ ∝ 1/R nativ; Gewicht der Gleichung erster Ordnung eindeutig 3/2 (kein Gewicht aus G), Kern (k+1)² + 5/4. Urteil trägt teilweise; p₈² = 1 umbenannt (Feld zweiter Ordnung bzw. Versatz 5/4 aus H274). Seed-Liste gleich. Ordner `notes/research/hilbert_shift_felder_2026_11_24/tiefe_radius_h368/`.
- Weggabel: (a) Herkunft von 5/4 (H274) gegen Spinor-Gewicht 3/2 prüfen (Empfehlung) / (b) Kern als Feld zweiter Ordnung / (c) ruhen.
- **Vorgemerkt (Autor):** Vor dem nächsten Release zuerst den Windows-Test der CI beschleunigen (`zenodo-release.md` Schritt 0.05, AGENTS.md).
- **H369** (Autor „ja“): 5/4 (H274) und Spinor-Gewicht 3/2 ohne gemeinsame Herkunft; (d−1)/2 = |G|_Kern nur bei d = 4 (Kugel-Setzung), kein Gewicht aus ℝ[G]. Trägt teilweise, Seed-Liste gleich. Gegenprobe k597b von Sonnet (Regel des Autors: starkes Modell schreibt Hypothese, Kriterium, Urteil). Bilanz H367–H369 in der Ergebnis-Notiz. Weggabel: (a) Kern als Feld zweiter Ordnung / (b) ruhen und H368/H369 in v5-r07 (Empfehlung).
- **H370** (Autor „prüfe das noch“): Nach Kernkomponente gezählt (wie H363/H364) ist die Zylinderfrequenz am Kern ±(k+1), Gewicht 1, (k+1)² ohne Wahl; gesetzt bleibt Tiefe = ln r (fasst H367–H369 zusammen). Trägt teilweise, Seed-Liste gleich. Weggabel: (a) prüfen, ob der Bestand Tiefe = ln r festlegt (H276, H318; Empfehlung) / (b) ruhen und H368–H370 in v5-r07.
- **H371** (Autor „mach das“): Tiefen-sl(2) des Spinorfelds (D = E + 3/2, P₈, K₈ mit Spinterm, alle 35 Tripel) = Zwei-Wand-Algebra H276 (D Spiegel, P₈ Null u² = 0, P₈+K₈ Verdrehung, B = 8u²). Tiefe = ln r ist Spiegel-Lesart, Bestand wählt nicht zwischen D und P₈; Spannung D (für (k+1)²) gegen u² = 0 (für ½ ln 3) bei derselben Wand benannt. Kern unter dem Feld Gewicht 3/2, gemischt. Trägt teilweise, Seed-Liste gleich. Gegenprobe k599b (Sonnet). Weggabel: (a) ruhen, H368–H371 als v5-r07 (Empfehlung) / (b) prüfen, ob Wand zu M und Kerntiefe dieselbe Wand sind / (c) Feld mit Gewicht 1 am Kern suchen.
- **H372** (Autor auf der Karte: „Wand zu M gleich Kerntiefe?“): Kern zweiter Ordnung auf ℝ×S³ hat Rate² k(k+2) + c; c = 1 harmonisch ((k+1)²), c = 0 Hardy-Grenzfall 1/r² (native Kompression H367, k(k+2)). Wand zu M = Kerntiefe nur bei c = 0 (Grundmode null, ½ ln 3 im Korridor); (k+1)² und u² = 0 sind zwei Werte von c, für dieselbe Wand unvereinbar. Feld erster Ordnung: k = 0 kein Fluss, sonst Raten k, k+2. Trägt teilweise, Seed-Liste gleich. Weggabel: (a) ruhen, H368–H372 als v5-r07 (Empfehlung) / (b) Wand zu M als andere Wand bestimmen / (c) Kern mit k(k+2) gegen S2 rechnen.
- **H373** (Autor auf der Karte: „Kern mit k(k+2) gegen S2“): S2 zählt schon k(k+2) (Casimir = c = 0), glatt = c = 1. Eine Konstante c für Zählung und Wand zu M: kein β im Korridor (c* = 0,3286, β = 0,5598); Nähe β_sym ≈ ½ ln 3 braucht c = 0 und c = 1 zugleich. Widerlegt, Seed-Liste gleich. Weggabel: (a) ruhen, H368–H373 als v5-r07 (Empfehlung) / (b) Wand zu M als andere Wand bestimmen.
- **H374** (Autor auf der Karte: „Wand zu M als andere Wand“): φ⁴-Wand (k449/H275) trägt Spiegel (Profil), Null (Nullmode der Lage, u² = 0 ohne Wahl) und Verdrehung (Formmode ω² = ¾ m²). Glatte Zählung φ* = ½ + Lage-Lesart ⇒ ½ ln 3 im Korridor; löst H373-Widerspruch, aber gesetzt: Lage-Lesart (H275 K2), Wandform φ⁴, glatt statt Casimir. Trägt teilweise, Seed-Liste gleich (Wandbild bräuchte +2). Weggabel: (a) ruhen, H368–H374 als v5-r07 (Empfehlung) / (b) Wand mit Nullmode in der H270-Gleichung selbst suchen.
- **H375** (Autor auf der Karte: „Nullmode in der H270-Gleichung“): G als Masse (Jackiw–Rebbi, Γ₈G = ½ + J): Antikink bindet Kern (2, Rate 3/2), Kink Richtungen (14, Rate ½), profilunabhängig; nur G gibt ungleiche Raten; 3 : 1 ⇒ η = ½ ln 3 ohne φ⁴. Gesetzt: Vorzeichenwechsel, Kink/Antikink-Vergleich, β = η. Trägt teilweise, Seed-Liste gleich. Weggabel: (a) ruhen, H368–H375 als v5-r07 (Empfehlung) / (b) Wandpaar als Spalt mit G-Masse rechnen.
- **H376** (Autor auf der Karte: „Wandpaar als Spalt mit G-Masse“): Paar trägt beide Fast-Nullmoden in einer Konfiguration (Kern am Antikink, Richtungen am Kink), Energien ∝ e^{−2|λ|μd}, Exponenten 3 : 1; Index 0, keine exakten Nullmoden. Kein ausgezeichneter Abstand (C1–C3) im Korridor, ½ ln 3 nur als Grenzwert d → ∞. Nachträglich: bei μw = 1 gleiche Mulde −¾ sech² für beide Blöcke. Trägt teilweise, Seed-Liste gleich. Weggabel: (a) ruhen, H368–H376 als v5-r07 (Empfehlung) / (b) Lesart β = η direkt angehen.
- **Runde v5-r07** (Autor auf der Karte: „Ruhen, H368–H376 als v5-r07“): H368–H376 als Schicht `sec:v5-r07-depth-wall-kernel` in `v5-research-layers.tex`, Ordner `notes/research/v5_r07_tiefe_wand_kern/`, Eintrag in `qam/editions/v5_research_notes.json`, Wiki (8 Seiten), AGENTS.md (nächste Runde v5-r08). Strang „Grund für (k+1)² und die Tiefe“ angehalten. Register und Seed-Liste unverändert.
- Nächste freie Nummern H377, k605, Runde v5-r08.

## 02.12.2026, spät · Companion-Runde v5-r06 (Claude-Thread „weitermachen“)

- **H367 gemergt** (PR #613, e0a1e77).
- **Runde v5-r06** (Auftrag Autor „ja“ über die Projektleitung): H347 und H355–H367 mit der Seed-Liste als Definition v5-r06.S, Label `sec:v5-r06-seed-sphere-counting`, Ordner `notes/research/v5_r06_seed_zaehlregel_sphaere/`, Eintrag in `qam/editions/v5_research_notes.json`, Wiki. Lokaler Bau 1759 Seiten, 0 Fehler. Register v5.9.0 unverändert, keine Veröffentlichung.
- Artikel: Preprint (nach 0.8.0) und „One Object, Three Frames“ (nach 1.5.0) im Anhang „Nächste Fassung (in Vorbereitung)“ auf Stand v5-r06; QAM-Paper nicht betroffen.
- Weggabel beim Autor: Strang „Grund für die Zählregel“ anhalten (Empfehlung) / p₈ an den Radius binden / ruhen. Nächste freie Nummern H368, k596, Runde v5-r07.

## 02.12.2026, abends · H367 (k595 Wolfram, k595b Python) · Claude-Thread „weitermachen“

- **Import:** Die ChatGPT/Codex-Arbeit (H365 PR #610, H366 PR #611, Erkundung „Ladung der Spinpartner“ PR #612) war schon auf main; lokaler Klon sauber auf c8432d1. Die Spinpartner-Erkundung (`hc_portterm_h366/Erkundung_Spinpartner.md`: Partner unterscheiden sich um zwei Ladungseinheiten; gleiche Zweigquadrate nur bei D_a = 2σ·J_R + a mit a = 1) fehlte hier und ist nachgetragen.
- **H367 (Vorab b2de274, überwiegend nicht blind): trägt teilweise.** Querimpulse des H270-Symbols auf S³ quantisiert (p_a → 2J_R,a): Austausch BB† = k(k+2) C exakt für alle 35 Tripel, beide Orientierungen, J_R/J_L, jedes p₈; ganze Faser Dirac-Quadrate k², (k+2)² (a = 0); (k+1)² auf dem Kern nur bei p₈² = 1 (= b aus H366 umbenannt); Richtungen am Austauschträger k(k+2) + 4 (nachträglich). Seed-Liste gleich. Ordner `notes/research/hilbert_shift_felder_2026_11_24/querimpuls_kugelgrad_h367/`. Wolfram war Hauptrechnung (Wunsch des Autors), Python exakte Gegenprobe.
- **Weggabel beim Autor (Bilanz H360–H367 in der Ergebnis-Notiz):** Strang anhalten und H355–H367 als Companion-Runde v5-r06 festhalten (Empfehlung) / prüfen, ob die Feldgleichung p₈ an den Radius bindet / ruhen.
- Artikel: keine Änderung nötig (Physik-Paper 1.5.0, Preprint 0.8.0, QAM 1.2.0). Register unverändert. Nächste freie Nummern: H368, k596, Runde v5-r06 (vor Vergabe gegen main und offene Zweige prüfen).

## 02.12.2026 · H366 (k594, k594b)

Vorab f994055a, nicht blind. Im Kopienfeld trägt der Kern gegenüber den Richtungen exakt eine Einheit mehr im Betrag des Erzeugers G (3/2 gegen 1/2). Die signierten Tiefenschritte erhalten die Sektoren. Ein Querimpuls im vollen Dirac-Symbol koppelt den Kern an zwei Richtungen, mit Rückkehrterm |p⊥|² C. Für eine Kopplung an die Kugelmoden fehlen die Abbildung der Träger und die relative Normierung. S2 bleibt gesetzt, OP1 offen. [Ergebnis H366](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/hc_portterm_h366/Ergebnis_H366.md) Forschungsnotiz mit Python-, Qiskit- und Wolfram-Ausgaben. Keine neue Runde. Artikelstand für diesen Test: Physik-Paper 1.5.0, Preprint 0.8.0, QAM 1.2.0. Offen ist die Anbindung des Querimpulses an die Kugelleiter. Vor der nächsten Nummernvergabe parallele Zweige prüfen.

## 02.12.2026 · H365, k593/k593b

Auf S³ behalten die beiden Spinormoden größter G-Ladung die räumlichen Kernmoden aus H363 und tragen entgegengesetzte Spinpolarisationen. Der kubische Dirac-Operator ergibt bei Gewicht 2 und k≥1 den Hopf-Wert 1/√3. Sein Quadrat hat das Spektrum (k+1)². Ein Frame-Tausch kann es deshalb nicht in das skalare Spektrum k(k+2) überführen. Die Beschränkung auf die tiefste Stufe im Dual-Frame bleibt gesetzt. [Ergebnis H365](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/hilbert_shift_felder_2026_11_24/dirac_laplace_frames_h365/Ergebnis_H365.md) Vorab 3828584f. Kein neuer Eintrag im Register, keine neue Companion-Runde. Für diesen Test war keine Änderung am Physik-Paper 1.5.0, am deutschen Preprint 0.8.0 oder am QAM-Paper 1.2.0 erforderlich. Der Test betrifft die Forschungsnotizen zu OP1. Nächster Schritt im Strang erfordert eine neue Regel für die Frame-Auslese. Vor einer weiteren Nummernvergabe main und parallele Zweige prüfen.

## Nachtrag vom 02.12.2026 (Thread „Companion-Runde zu H341 bis H354 schreiben“, Buchführung)

- **Companion-Runden v5-r03 und v5-r04 (PR #587 gemergt als fd20ac3c, 02.12.2026).** Auftrag Autor „halten den jetzigen stand mal fest“
  + Entscheidungskarte „Ja, danach als v5-r04“. v5-r03 (`sec:v5-r03-time-probes-ring`, Ordner `notes/research/v5_r03_zeit_sonden_ring/`):
  H341–H346, H348–H354, Idee I8, zwei Ring-Erkundungen, Grafik `sources/research/figures/v5-r03-ring-gluings.pdf`; eine Berichtigung
  (H325 keine „zweite Stütze“ von H125 im selben Bild). v5-r04 (`sec:v5-r04-hc-time-mirror`, Ordner `notes/research/v5_r04_hc_zeit_spiegel/`):
  H311–H334, H339, H340; Berichtigungen zu H311 (s = 0 statt „einseitig“) und zur Herkunft der Vermutung H333. Register v5.8.0 und H125
  unverändert. Jeder Test bis H354 steht jetzt in einer Runde, außer H347 (Thread „Vorzeichen“). **Nächste Runde: v5-r05.**
- **Artikel (PR #588):** Preprint als „Entwurf nach Fassung 0.7.0“ (95 S., neuer Abschnitt 4.5 Zwei Sonden mit Ring-Grafik, Anhang D.1
  „Nächste Fassung (in Vorbereitung) gegenüber 0.7.0“) und „One Object, Three Frames“ Arbeitsrevision nach 1.4.0 (75 S., Abschnitt 7 „Two probes“
  mit Abbildung F11, Anhang C erweitert) auf Stand v5-r04. QAM-Paper 1.1.0 physikalisch nicht betroffen (nur Werkzeugseite: typisierte
  MCP-Werkzeuge, RUN_QTAPE). Versionen, DOIs, Register unverändert. Übersicht seit v5.8.0: Projektdatei `aenderungen-seit-v5-8-0/`.

## Nachtrag vom 01.12.2026 (Thread „δ_CP und Zeitrichtung“, nur Buchführung; die Abschnitte darunter sind älter)

- **H359 (k587, k587b; Vorab 684eaa7, Teil A nicht blind; PR #603 gemergt, 02.12.2026; Thread „Vorzeichen“): trägt teilweise.** Gewichte
  des HC (1 ± mz)/2 eindeutig aus „Ausgänge = Schritte ±σ in der Tiefe“ und „Strom c·z bleibt beim Spalten im Mittel erhalten“; Born-Regel
  und Fassung „wie die Tiefe“ folgen. Die 128 Erhaltungssätze der Feldgleichung in (x₀, x₈) geben nur ½ : ½. **Seed-Liste: Zahl gleich
  (7 Zahlen, 2 Bits, 11 Setzungen), S10 neu gefasst.** Weggabel beim Autor: S11 gegen S4 prüfen (Empfehlung) / faire gegen
  stromerhaltende Kette (H356) / λ, a₀. Nächste freie Nummern H361, k589 (H358, H360 im Thread „Grund für K = 2 finden“). Noch in
  keiner Runde. Issues #11, #17 kommentiert. Register unverändert.
- **H357 (k585, k585b; Vorab bee0dc7, am Registerpunkt nicht blind; PR #601 gemergt, 02.12.2026; Thread „Vorzeichen“): trägt.** Normale
  Ordnung der Neutrinomassen folgt aus K = ⅔, Bäumen mit Versatz φ und dem Bau von N̂ (invertiert nur in Fenstern von 13,75° um 60°, 180°,
  300°; Eigenwerte von N̂ = Brannen-Wurzeln exakt). **Seed-Liste: B3 gestrichen, S11 (N̂ reell, H173) nachgetragen; Stand 7 Zahlen, 2 Bits,
  11 Setzungen.** Nächster Schritt mit dem Autor vereinbart: Gewichte des HC (S10) als H359/k587 (H358/k586 gehören dem Thread „Grund für
  K = 2 finden“); H356 beachten. Noch in keiner Runde. Issues #11, #17 kommentiert. Register unverändert.
- **H347 (k574, k574b; Vorab 146dd88, überwiegend nicht blind; PR #598 gemergt, 02.12.2026; Thread „Vorzeichen“): trägt teilweise** (als
  Verträglichkeit, alles rückwärts bestimmt, keine Herleitung). Aus m_W, Leptonmassen, θ₁₂, θ₁₃, Δm²₃₁ zurückgerechnet liegen β_sym, K, λ, a₀
  je unter 1 σ bei den Setzungen; Kontrollen Ω_m +0,5 σ, sin²θ₂₃ +1,4 σ, Δm²₂₁/Δm²₃₁ +1,8 σ, Vorzeichen J_CKM stimmt. Daten legen nur Ebene
  und schwach den Zweig fest; keine zusätzliche Maske nötig. **Neu: `notes/research/Seed_Liste.md` ist Maßstab** (Autor 02.12.2026; Regel in
  AGENTS.md): 7 Zahlen, 3 Bits, 10 Setzungen. Autor: zuerst Bit Ordnung (B3) prüfen (H357, k585), danach Gewichte des HC (S10; H356 beachten).
  Noch in keiner Runde. Issues #11, #17 kommentiert. Register unverändert.
- **H345 (k572, k572b, k572c; Vorab 54ff519 + Nachtrag e70b6fe, teilweise nicht blind; PR #574 gemergt, 02.12.2026; Thread „Vorzeichen“):
  trägt teilweise.** Anlass Autor: HC erzeugt die Zeit / ist die Zeit / Zeit als Feld, das der HC beim Spalten von Licht erzeugt; dazu
  Option 3 aus H343. Exakt: HC-Ausgang = Schritt in die Tiefe x₈ von D_θ (∂₈f = L(e₈)∂₀f, κ = c·σ·(½ + T₈)); erzeugtes Feld
  Π = ∓ε·R(e₈)·F₀; η = artanh z als Feld +3c·x₈ (Kern), −c·x₈ (Richtungen); Kette = Gemisch zweier Folgen, (1 + z)/2 = Wahrscheinlichkeit
  des Zweigs; Rate c wird nicht erzeugt (c ≠ 0 bleibt Setzung); Erzeuger der Familie D_θ eindeutig G, gemeinsame Uhr kein eigener Grund
  für die Hand. Register und H125 unverändert. Weggabel beim Autor (Empfehlung: prüfen, ob die Gewichte des HC aus der Feldgleichung
  folgen). Artikel nicht berührt. Ordner `.../zeit_feld_hc_h345/`. H344/k571 liefen im Thread „Zwei-Sonden-Bild der Gravitation“.
  **Nächste freie Nummern: H346, k573.**
- **H343 (k570, k570b; Vorab 31e2083, überwiegend nicht blind; PR #572 gemergt, 02.12.2026; Thread „Vorzeichen“): widerlegt nach der
  Vorab-Regel** (K1, K2 zu grob gefasst). Anlass Autor: „t müsste die zeit sein, dann ist halt die frage wie zeit fließen kann“. Exakt:
  Strom längs des Flusses von G = c·z (Port-Größe z), null im reellen Feld; Phasenrate im Mittel c·sign(z); HC als Pfeil
  (E|z′| − |z| = max(m − |z|, 0), strikt z² und Entropie), in beiden Zweigen gleich; Vorzeichen von δ_CP nur relativ zur eigenen
  Zeit-Einheit; i der Ladung ≠ R(e₈). „Fluss von G = Zeit“ bleibt Setzung. Register und H125 unverändert. Weggabel beim Autor
  (Empfehlung: Strang Zeit/Vorzeichen anhalten). Artikel nicht berührt. Ordner `.../zeit_fliessen_h343/`.
  **Nächste freie Nummern: H344, k571.**
- **H342 (k569, k569b; Vorab e3f0f5a, teilweise nicht blind; PR #571 gemergt, 02.12.2026; Thread „Vorzeichen“): widerlegt.** In 𝕊 schließen
  sich das Kopien-Wörterbuch der Mischung und das Dixon-Wörterbuch aus (je su(3) aus G₂ nur eine farblose Richtung; Mischungsfelder sind
  Farbtripletts; keine su(3) neben Familie + g; kein Generationsindex neben Farbe + Familie). Ergebnis-Notiz mit Zuordnung der Befunde zu den
  Wörterbüchern und Weggabel beim Autor (Empfehlung: beide Lesarten als Alternativen führen, Strang anhalten). Ordner
  `.../woerterbuecher_platz_h342/`. **Nächste freie Nummern: H343, k570.**
- **H341 (k568, k568b; Vorab 607d627, teilweise nicht blind; PR #570 gemergt, 02.12.2026; Thread „Vorzeichen“): trägt teilweise.** Abbildung
  zwischen Kopien- und Familien-Wörterbuch: farbiger Block = (Familien-Dublett) × (drei Generationen), Generation = Bildraum aus H328, g
  vertauscht mit der Familie; S1 folgt nicht (H125 und H325 stehen in zwei verschiedenen Wörterbüchern); nachträglich g ∈ su(3)_c. Weggabel
  beim Autor (Empfehlung: Strang Vorzeichen anhalten). Ordner `.../generation_bildraum_h341/`. **Nächste freie Nummern: H342, k569.**
- **H326 (k553, k553b; Vorab 4708265b, teilweise nicht blind; PR #552 gemergt): trägt teilweise.** Blockvorzeichen von H125 ist exakt
  Σ = T₇T₈T₁₅ (dreimal „L gegen R“, nur für die sieben Tripel durch e₈); Familie dreht längs des Flusses von G mit −2 (Leptonen) und +1
  (Quarks); Seite R folgt nur für Leptonen; S1 bleibt gesetzt. Ordner `notes/research/hilbert_shift_felder_2026_11_24/s1_zeiteinheit_h326/`.
- **H327 (k554, k554b; Vorab 74be49b8, überwiegend nicht blind; PR #553 gemergt): trägt teilweise.** D_θ = S(θ)·D₀·S(−θ) exakt; Fluss von G
  ist mögliche Entwicklung in x₀, Richtung an die Orientierung der Tiefe x₈ gebunden und nicht vorgegeben; Setzung (a) aus H325 bleibt.
  Ergebnis-Notiz mit Bilanz der Setzungen H324 bis H327 und Weggabel (Empfehlung: Strang „Zeitrichtung“ anhalten). Ordner
  `.../zeitrichtung_dtheta_h327/`.
- **H328 (k555, k555b; Vorab 73931f31, teilweise nicht blind; PR #554 gemergt): trägt teilweise.** Idee des Autors „Leptonen und Quarks als
  Spiegel“: R(e_c) mit farbigem e_c kehrt alle drei Familien-Achsen um (96 Kandidaten, nur Spiegel); der farbige Block ist dreimal das Bild
  des Leptonblocks (Farbe der su(3)_c nicht geprüft); kein Vertauschen mit dem Fluss von G, also keine Quarkmassen, keine Winkel, S1 bleibt.
  Ordner `.../lepton_quark_spiegel_h328/`. Mögliche nächste Fragen dort (drei Bildräume = drei Farben?; „Leptonen ohne Kern“).
- **H329 (k556, k556b; Vorab 6d88dfc1, teilweise nicht blind; PR #555 gemergt): trägt teilweise nach Vorab-Regel, für Quarkmassen negativ.**
  Idee des Autors „im eigenen und gespiegelt im anderen Sektor, Licht als Koppler“; Lesart gewählt (Ablesung am gespiegelten Feld, sieben
  feste Koppler), weil der Bestand keine Regel hat. b_k = Re z − cos φ_k exakt; balancierter Koppler trennt Kern und Richtung; 0 Treffer bei
  448 Kombinationen gegen Up/Down. Ordner `.../massen_spiegel_licht_h329/`. Offen beim Autor: ob „Licht als Koppler“ anders gemeint ist
  (Kopplung in der Feldgleichung).
- **H330 (k557, k557b, k557c; Vorab 1ffcd98a, teilweise nicht blind; PR #556 gemergt): widerlegt.** Kopplungsterm G_g = G + g·Ψ_k in der
  Feldgleichung (gesetzt): wohldefiniert (Frequenzen √(1 + g²) ± ½ bzw. √(¼ + g²) ± 1), K höchstens 0,810, Up nie erreicht, kein
  Doppeltreffer. g = β für Down nur nachträglich, nicht gewertet. Ordner `.../lichtkopplung_feldgleichung_h330/` mit Bilanz H328 bis H330.
  Empfehlung: Quark-Strang wieder ruhen lassen; offen bleiben die Farben-Frage aus H328 und die Weggabel aus H327.
- **H331 (k558, k558b, k558c; Vorab 76809506, Nachtrag 6156d9f3; PR #557 gemergt): trägt teilweise.** Idee des Autors „E und B als
  Eingaben“: A = G + B·X + i·E·Ψ_k (gesetzt, Wörterbuch H296). Zwei freie Zahlen je Sektor treffen Up und Down (Umbenennung von (K, δ));
  Lichtfall ohne Lösung; Down als E/B-Spiegel von Up: 0 Treffer bei 1152 Vorhersagen. Zwei Pannen offen gelegt (Suche im ersten Lauf,
  Zielwert in Wolfram). Ordner `.../e_b_eingaben_h331/` mit Bilanz H329 bis H331. Empfehlung: Quark-Strang ruhen lassen oder rückwärts
  nach einer Größe suchen, die Up und Down verbindet (Erkundung).
- **H332 (k559, k559b, k559c; Plan f467b2ff; PR #560 gemergt): Erkundung, kein Test.** Rückwärtssuche Up/Down mit fester Kandidatenliste
  und Zufallskontrolle: 11 Treffer bei M_Z gegen im Mittel 6,3 (Quote 0,084, unter der Schwelle); alle folgen aus K_Up ≈ 8/9, K_Down ≈ ¾
  (vorher gesehen, 1,5 und 2,0 σ daneben); (E, B)-Paare: nichts. Ordner `.../rueckwaerts_up_down_h332/`. Empfehlung: Quark-Strang ruhen
  lassen; nur auf Wunsch des Autors K_Down = ¾, K_Up = 8/9 als datierte Vermutung festschreiben.
- **H333 (k560, k560b; Festschreibung f36e71aa vom 01.12.2026; PR #561 gemergt): Vermutung K_Down = ¾, K_Up = 8/9 (MS-bar, M_Z)
  festgeschrieben (gesetzt, nachträglich motiviert, kein Mechanismus) und geprüft: heute Spannung, nicht widerlegt.** FLAG 2024, PDG 2025,
  Huang/Zhou: K_Down = 0,74889(46) (−2,4 σ), K_Up = 0,88743(96) (−1,5 σ), p = 0,017; keine gemeinsame Skala besser als M_Z. Folgezahlen:
  m_u/m_d = 0,555(29), m_t(M_Z)/m_c(M_Z) = 278,7. **Wiedervorlage:** neu entscheiden, wenn sich ein Fehler halbiert, spätestens 31.12.2030
  (Regel in der Vorab-Notiz). Offen beim Autor: Aufnahme ins Register der nächsten Version (Empfehlung: nein, solange kein Mechanismus).
  Ordner `.../koide_quarks_h333/`.
- **H334 (k561, k561b, k561c; Plan 84e26a25; PR #562 gemergt): Erkundung, kein Mechanismus für K = ⅔, ¾, 8/9 gefunden.** Kompakte Form
  T = 1 − t/5 (t = dreifache Ladung modulo 1), unter einfachen Brüchen nicht selten (23 %); die 5 nur als Zählung. Up und Down trennt im
  Bestand nur die Ladung. Berichtigungen: Stelle schon in k376 gesehen; Q(e₈) = ½ + (i/3)·G ist nicht Q_*. Ordner
  `.../mechanismus_koide_reihe_h334/` mit Bilanz H332 bis H334. Empfehlung: Quark-Strang ruhen lassen; falls weiter, dann die offene Frage
  aus k376 (warum ist J nur bei Quarks gebrochen) als eigene Herleitung.
- **H335 (k562, k562b, k562c; Vorab d268bf0; PR #563 gemergt): Frame-Tausch der Feldgleichung auf dem farbigen Block, trägt teilweise.**
  Die Tausche aus H322 und J3 sind auf den drei Quark-Bildern (H328) exakte Spiegelungen, der Tausch ist dort nicht gebrochen. Er bindet
  K = ⅔ nur über den Kern, den der Kopienwechsel ψ fest lässt; die Bilder haben keinen solchen Anteil, ihre feste Achse hängt an der Kopie
  (45°, 105°, 165°), K ist dort keine kopienfeste Größe. Keine Zahl für K_d, K_u; der Tausch vertauscht mit Q_* und trennt Up und Down
  nicht. Berichtigt die Begründung von H178 (J² = −1 gilt in 𝕊 für keinen der Tausche). Ordner `.../frame_tausch_quarks_h335/` mit Bilanz
  k376, H178, H328, H335. **Offen beim Autor (Weggabel):** kopienfeste Größe der Quarks suchen (Empfehlung, falls weiter) / Kopplung
  Kern–Bild (H330 hat einen solchen Term widerlegt) / anhalten.
- **H336 (k563, k563b; Vorab be3c22f; PR #564 gemergt): kopienfeste Größe der Quarks, trägt teilweise.** Im farbigen Block ist kein Vektor
  ψ-fest; kopienfest sind 36 quadratische Formen (4 je Bild), alle Tausche wirken darauf gleich. Das Sedenionen-Produkt zweier Felder
  desselben Bilds liegt im Leptonblock mit kopienfestem Kern (Ablesung am Produkt: gesetzt). Tauschfeste a, b: a·b = −cos χ + sin χ·d ohne
  e₈-Anteil, K_q = ⅓ + tan²χ/6; χ = relative Ladungsphase, frei. Keine Zahl, Up/Down nicht getrennt. Erster Lauf fehlerhaft (aufbewahrt).
  Ordner `.../kopienfeste_groesse_quarks_h336/` mit Bilanz H335/H336. Autor 01.12. 23:47 MEZ: „suche danach“ = H337.
- **H337 (k564, k564b, k564c; Vorab e285ba8; PR #565 gemergt): Ladungsphase und Fluss, trägt teilweise, in der Sache negativ.** Die
  Feldgleichung erzeugt keine Ladungsphase: G = ½·σ·J_c auf jedem Quark-Bild, a·S(t)a ist reiner Kern, K_q = ⅓ längs des Flusses; 22
  Abbildungen des Bestands geben ⅓ oder keinen Wert. Nachtrag: K_q = ⅓ + tan²χ/(6·cos²(t/2)), Tausch legt t/2 = 45° fest, χ = θ aus k376;
  der Tausch der Feldgleichung und der Tausch aus k376 (χ ↦ 90° − χ) sind verschieden; D_θ fehlt ein Term mit J_c bzw. σ. Ordner
  `.../ladungsphase_fluss_h337/` mit Bilanz H335 bis H337. **Weggabel beim Autor:** (1) Strang anhalten (Empfehlung), (2) Ladungsterm
  ansetzen (neue Setzung), (3) zweiten Tausch χ ↦ 90° − χ im Bestand suchen.
- **H338 (k565, k565b; Vorab 652e6a0; PR #566 gemergt): zweiter Tausch Kern gegen Richtung, widerlegt (nur Umbenennung).** Autor 02.12.
  00:30 MEZ: „zweiten tausch suchen“ (Weggabel H337, Option 3). Der Tausch ρ ↦ 1/ρ steht im Bestand (L/R(e₇), L/R(e₁₅), allein, mit C oder
  X(3, 0)) und ist das ursprüngliche Postulat J (gleiche Norm, H155 bis H158). Er wirkt auf Leptonblock und Quark-Produkt gleich (ρ = 1),
  0 von 18 Funden sind Symmetrie von D_θ; auf den Quarkfeldern nur Vierteldrehung J_c (alle Abbildungen vertauschen mit J_c). ρ = 1 der
  Leptonen bleibt gesetzt (H247). Berichtigt eine Formulierung in H337 (Fluss dreht Kern und Richtung des Produkts gegenläufig). Ordner
  `.../zweiter_tausch_h338/` mit Bilanz H335 bis H338 (Kreis geschlossen). **Empfehlung an den Autor: Strang anhalten;** Companion-Runde
  H335 bis H338 nur auf seine Entscheidung. Die Weggabel aus H337 ist damit erledigt.
- **Nummern:** zuletzt vergeben H338, k565. Nächste freie H339, k566 (vor Vergabe gegen `main` und offene Zweige prüfen). Keine neue
  Companion-Runde aus H324 bis H338; Register v5.8.0 unverändert. Wiki und Issues #11, #17, #131 nachgezogen. Artikel (Physik-Paper,
  Preprint) nicht berührt: kein neuer Befund, der in ihren Haupttext gehört.
- **Nachtrag 02.12.2026, Companion-Runde v5-r02 (PR #567 gemergt, 643e91e):** Autor: „festschreiben, mergen und pushen“. H335 bis H338
  stehen als Schicht `v5-r02` in `sources/research/parts/v5-research-layers.tex` (Label `sec:v5-r02-frame-swap-quarks`, Theoremlets r02.1
  bis r02.6; r02.2 berichtigt die Begründung von H178, r02.5 den Satz aus H337 zum Fluss), Ordner
  `notes/research/v5_r02_frame_tausch_quarks/`, Eintrag in `qam/editions/v5_research_notes.json`, Wiki nachgezogen. **Strang „Frame-Tausch
  bei Quarks“ vom Autor ANGEHALTEN.** Keine Veröffentlichung, Register v5.8.0 und Festschreibung H333 unverändert. Nächste Runde v5-r03;
  nächste freie H339, k566. Artikel: beim nächsten Abgleich den Satz „J nur bei Quarks gebrochen“ trennen (Tausch der Feldgleichung nicht
  gebrochen / Postulat J gesetzt); bisher nicht geändert.
- **Nachtrag 02.12.2026, H339 (k566; PR #568 gemergt, 01fe681; Thread „Vierte Generation im Modell prüfen“): widerlegt.** Frage des
  Autors „was, wenn wir 4 Generationen zulassen?“ plus „unsere drei könnten Generation 2 bis 4 sein“. Vier Felder schließen nur bei gleicher
  Phase (eine Kopie); mit Kopienphasen Rest² ≥ 17/18; Phasensymmetrie Ordnung 3; Koide von (e, μ) nach unten 3,32 MeV oder τ; ν₄ aktiv
  136σ (Z-Breite); schwere sequentielle Generation ggF ×8,6. Ordner `notes/research/hilbert_shift_felder_2026_11_24/vierte_generation_h339/`.
  Register und H227 unverändert; keine Companion-Runde ohne Entscheidung. Wiki und Issues #11, #17, #131 nachgezogen; Artikel nicht berührt.
  Nächste freie H340, k567.
- **Nachtrag 02.12.2026, H340 (k567; PR #569 gemergt): widerlegt.** Autor „dann prüfe so ein Teilchen“ (steriles Singulett aus H339).
  In ℂ⊗𝕊 kein Zustand für alle drei Kopien neutral; einziger farbloser kopienfremder Rest e₈ (mittlere Ladung ½, Kern-Partner von e₀, Zeit-
  Einheit), koppelt gleich an alle ν_k; ein Singulett gibt im Seesaw nur eine Masse (H227 braucht drei). Ordner
  `notes/research/hilbert_shift_felder_2026_11_24/steriles_teilchen_h340/`. Register und H227 unverändert. Wiki und Issues #11, #17, #131
  nachgezogen. Nächste freie H341, k568.
- **Offen beim Autor:** Weggabel aus H327 (anhalten / Wörterbücher verbinden, OP3 / „θ läuft mit x₀“ als Setzung festhalten).

## Stand vom 23.11.2026 (Claude Opus 5.5)

- **H123 / Runde v4.10.0-r58 (23.11., Q1a Orientierung; Faden „Auslesegesetz Q1a als H123 testen“, Freigabe „Committen und rechnen“):** Annahme offengelegt: Die Lesart von r55.6 (zeitliche Umlaufreihenfolge macht die Phase gerade) ist nach r31.2 eine Identität; H123 prüft daher eine zeitlich geordnete Oktant-Auslese (drei Fenster R → T → J_B, Bargmann-Invariante) auf einer Punktierung vom Spin j (Annahme (A) aus r17.3). Vorab 1a4662ef, teilweise nicht blind, Wolfram exakt (erster Lauf ungültig: 0⁰ an den Polen, korrigiert), Qiskit 2.6.2 Zyklustest j = ½, 1, 2 als Kontrolle (6,6·10⁻¹⁶; 10⁵ Schüsse ≤ 0,70σ), k243. H123a bestätigt: B = 2^(−3j) e^(iτεjπ/2), Protokoll-Zeitumkehr lässt B fest. H123b widerlegt: getrennt nur j ∉ 2ℕ. H123c bestätigt: ein Fenster trennt nur halbzahlige j. H123d trägt nicht: γ_M′ = 0,23412, γ_L′ = 1,8379, β und m_W (−20σ) verfehlt, Ω_M im Fenster. Lesart: Oktantvorzeichen und Gewicht 2 nicht derselbe Datensatz in dieser Form; Auslöser 3 von I1 getroffen (dem Autor als Ausweg genannt). Companion, Wiki (Forschungsstand, Vorhersagen-und-Tests, Offene-Probleme, Inhalt, Content-overview, Gesamtbild T6), Physik-Paper (`v5_expanded_limits.tex`) und Preprint (5.6 in `08-tests.tex`, Anhang C mit `audit/anhang-c/h123_*`, `k243_*`; Literatur `layers` r31–r57, Link noch auf d2020d17, nach Merge umpinnen) auf Zweig `claude/project-thread-yclrtp`, lokal committet; wegen Nummernkollision mit PR #271 (OP5-Negativ-Schluss = r56, k242) nachträglich auf r58 und k244 umnummeriert (PR #271 belegt r56, r57, k242, k243, H124) (Nachtrag in der Vorab-Notiz); Guard-Linter 0; kein lokaler LaTeX-Build (keine TeX-Installation), CI nach Push. Push, PR, Issues #17/#10 nur nach Freigabe.
- **Sitzungsstart 23.11.:** main = e8c1c12b lokal und auf GitHub, keine offenen PRs, alle Läufe grün. Auf GitHub existiert nur `main`; veraltete lokale Remote-Verweise `github/research/*` per `git remote prune github` entfernt. Lokaler Zweig `claude/qam-fachartikels-entwurf-f58063` ist nicht mehr ausgecheckt (Worktree zealous-fermi auf detached HEAD), wegen Squash-Merge von #233 aber kein Vorfahr von main: bleibt stehen. In `notes/research/v4_10_0_w1/Zurueckgestellte_Ideen.md` war „I5“ doppelt vergeben; bereinigt: I5 = Container/MCP, I6 = Außenwirkung.
- **OP5-Frage (Autor: „was müsste man machen um op5 zu schließen“):** Antwort im Chat: Kern lokal geschlossen; offen Λ-Auslesung (Ω_M = β², braucht OP1 + Übersetzung K1/E1 + Koinzidenz „heute“) und Λ-Skala. Zwei Wege angeboten: Negativ-Schluss (Λ als Eingabe beweisen; empfohlen) oder Attraktor-Weg (Dynamik auftauen). **Autorwahl (Projekt-Thread „OP5-Weg entscheiden“, Entscheidungsvorlage als Claude-Doc): Negativ-Schluss.** Umgesetzt als **Runde v4.10.0-r56** (Λ als Eingabe für die Klasse 𝒦 des Bestands; Erkundung, nicht blind, Wolfram k242; Auslesung Ω_M = β² tauscht Λ gegen die Epoche; No-go für den Bestand, nicht für Erweiterungen). Wiki, Physik-Paper (limits), deutscher Preprint (Entwurf nach 0.2.0, 5.6) nachgezogen; Attraktor-Weg als Idee **I7** zurückgestellt. [PR #271](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/271) auf Freigabe (24.11., „mach das mal alles“) als 1f7318f5 gemergt (Squash; Zweig `claude/project-thread-1bha96` kein Vorfahr von main, bleibt nach Regel stehen); #12, #17 kommentiert. Link `lambdainput` im Preprint auf 1f7318f5 gepinnt. **Danach Weg B (Autor: „jetzt weg b“):** Runde **v4.10.0-r57**, **H124** (H123 bleibt für Q1a vorgemerkt), Skript **k243**: Kaskade mit Brücke 3 hat Attraktor εβ²/3, = β² genau für ε = 3; H124 (Vorab 7b2b665, nicht blind) an DESI DR2 BAO nicht ausgeschlossen (χ² = 18,42, p = 0,072), aber Ω_M heute ≈ 0,50, Δχ² = 7,87 gegen ΛCDM; „warum heute“ bleibt offen. Im selben PR #271; Wiki, Artikel, I7, #12, #17 nachgezogen. Offen: CMB/SN/Wachstum, blinder Test an DESI DR3 nur auf Entscheidung.
- **Erkundung „Zusammenhang der offenen Fragen“** (Autor: „prüfe … wie alle offenen fragen im paper zusammenhängen“, „Ja, festhalten“): `notes/research/op_cross_map_2026_11_23/README.md`; Wurzelkarte bestätigt, Querschnittslücken Q1 Auslese (u, n, Zeitsinn; aus r45.4, nach r48 verwandt, nicht gleich) und Q2 Dynamik (Skala, Vermittler, I1), eigene Reste; Artikelpunkte zugeordnet. Wiki Forschungsstand + Offene Probleme. [PR #263](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/263) auf Freigabe („Beide mergen“) als d8f82174 gemergt, Zweig gelöscht; #17 kommentiert. Keine Nummer vergeben. Artikel unverändert (kein neuer Nachweis).
- **C5 und C6/T2 angesehen (Chat, keine Datei):** C5 ohne Kandidaten (Rekursion beweisbar ohne endliche Null; Form (iii): Brückenfrage r21.12 negativ). Die offene Brückenfrage hängt an der Lesart der Obstruktion (r10, Lesart B) und „Augenblick oder Dauer“, also an Q1. C6/T2 seit v4.7 kaum bearbeitet; Rückgabevertrag (Frontmatter v470: Kill-Zertifikat, strikter Normabstieg oder benannte bleibende Obstruktion); erstes Abschlusskriterium von #14 (Auslese- und Zeugenklasse exakt definieren) ist dieselbe Frage wie Q1; RH-Kanal nur Photon-Uhr-Sonde.
- **OpenAI Quasi-RH (Autor bat um Prüfung, dazu eigenes RH-Paper geladen):** Concept-DOI 10.5281/zenodo.19157158 → v4.15 (Record 19157897), PDF/TeX im Scratchpad, MD5 gleich Zenodo; Prüfung vom 19.10. (`notes/research/v4_8_0_r03_r12/llm/Pruefung_Riemann_Paper_v4_15.md`, B1–B8) gilt. OpenAI (github.com/openai/math, 30.9. Re s > 7/8, 5.10. Re s > 11/12, Hecke-L über Q(√−3), Möbius-Summen, Mittelquadrat über sextische Twists, kubisches Theta/metaplektisch, großes Sieb); der bekannte Vorzeichenfehler betraf drei andere Arbeiten (Weil-Klassen/K3), nicht Quasi-RH; Experten halten 11/12 weitgehend für richtig, nicht begutachtet. Anknüpfung im Chat: besteht beide Prüfsteine aus B8 (Euler-Produkt, Familie); in der Sektorsprache des RH-Papers ist Quasi-RH eine Schranke |γ⁻| < 3/8 bzw. 5/12 des kontravarianten Anteils (Umformulierung, kein Beweis). Kein Guard berührt.
- **Sichtung aller OpenAI-Manuskripte (Autor: „ich meine alle davon“, „Erst festhalten“):** 721 Abstracts (openai/math @ 4eaee875) durch fünf parallele Lesesichtungen plus Stichwortsuche. A: nur Quasi-RH (RH-Paper). B: 148 → OP1 (Moran-Lesart: sind |j, ±j⟩ zwei Abbildungen oder überlappen sie exakt?), 149 → C5/C6 (Massenwirkungs-Zeugen ausgeschlossen), 104 → C6/T2 (Mean-Payoff bei endlicher Auslesungsklasse), 334 → OP5(b) (Warnung zu Jets), 376 → C6/T2 (No-go-Vorlage). Kein Treffer für OP2, OP4, Q1, Q2. Notiz `notes/research/openai_math_screening_2026_11_23/` mit Skripten; Wiki Forschungsstand + Offene Probleme; [PR #264](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/264) auf Freigabe als 96896759 gemergt (Konflikt im Forschungsstand gelöst, beide Einträge behalten), Zweig gelöscht; #17, #13, #14 kommentiert. Wiki-Abgleich für beide Merges erfolgreich.
- **Volltexte OpenAI 148 und 149 geprüft (Autor: „148 und 149 prüfen“, Erkundung, nicht blind, Wolfram):** `notes/research/openai_148_149_fulltext_2026_11_23/` mit Skripten und Ausgaben. OP1/148: in natürlichen Einheiten Zählgleichung = Moran-Gleichung mit Dimension γ < 1, Satz auch bei exakten Überlappungen; H(p)/χ = γ; |j,±j⟩ zusammengelegt oder nur einer zugelassen: γ₁ = 0,1616 (T: 0) – Gewicht 2 verlangt Auslese, die Orientierungen unterscheidet, ohne eine zu wählen (Lesart, H118/Q1). C5/149: Frame-Austausch mit Rückweg hält C5_M > 0; Form (iii) nur noch nicht-Lipschitz-Dynamik oder Nulldurchgang. Wiki nachgezogen; [PR #265](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/265) auf Freigabe als 26e05a6c gemergt, Zweig gelöscht, Wiki-Abgleich erfolgreich; #10, #13, #17 kommentiert. Kandidaten für eine spätere Runde (nur auf Entscheidung): Unterscheidung der Orientierung (OP1), Restklassen für Form (iii) (C5).
- **Runde v4.10.0-r53 (Autor: „Runde r53 anlegen“):** Befunde aus #265 als Runde (r53.1–r53.7: Zählgleichung als Dimensionsformel, Gewicht 2 braucht zwei verschiedene Abbildungen, γ₁ = 0,161586, vertauschende Kontraktionen, Lesart Orientierung; Frame-Austausch mit Rückweg hält C5_M > 0, keine endliche Null bei Massenwirkung, Restklassen für Form (iii)). Erkundung, nicht blind, keine H-Nummer. Physik-Paper (`v5_expanded_limits.tex`, One number) und Preprint 5.6 nachgezogen; Wiki Forschungsstand, Offene Probleme, Inhalt, Content-overview, Gesamtbild. Guard-Linter 0 Treffer, lokaler Build ok (1520 Seiten, 2 alte Overfull, keine undefinierten Verweise); CI-Build angestoßen. [PR #266](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/266) nach grünen Prüfungen (LaTeX-Build, QAM Lean/TeX/Batch, paired documents) auf Freigabe als 9c5c89ae gemergt, Zweig gelöscht, Wiki-Abgleich erfolgreich; #10, #13, #17 kommentiert. Lehre: Wiki-Ersetzungen per Python unter Windows mit Bytes bzw. newline='' schreiben (sonst Zeilenenden-Diff), TeX/LaTeX-Ersetzungen nicht per Heredoc.
- **H122 / Runde v4.10.0-r54 (Autor: „Q1 Auslesegesetz“, dann „Q1b Rahmen und Achse“):** Rückwärtssuche: Q1 zerfällt in Q1a (Orientierung: OP3/H118, OP1-Zählung/r53) und Q1b (Rahmen, Achse: OP1-B und OP5-B, beide zeitorientierungsblind, r48). Vorab d861db0e, Wolfram exakt. H122a bestätigt (nicht blind): OP1-Rahmen E ∥ B ist eindeutiges Minimum von |E′|² + |B′|², entartet genau entlang der Achse. H122b/c widerlegt: OP5-Ruhesystem der Präparation ist Sattel der Gezeitenauslese (modeweise, Azimut, isotrop), Achse keine Entartungsrichtung. Trägt nicht. Nachträglich: Präparation nur quer zur Achse hat OP1-Struktur. Physik-Paper (`v5_expanded_geometry.tex`) und Preprint Anhang B (`b-herleitungen-op5.tex`) nachgezogen; Wiki; Guard-Linter 0, lokaler Build ok (1523 Seiten); CI angestoßen. [PR #267](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/267) nach grünen Prüfungen auf Freigabe als 0192d032 gemergt (Lean-Lauf hing im Schritt „Physics profiles export“ > 20 min, abgebrochen und neu gestartet, dann grün), Zweig gelöscht, Wiki-Abgleich erfolgreich; #10, #12, #17 kommentiert.

## Stand vom 22.11.2026, nachmittags (Claude Opus 5.5)

- **v5.3.0 veröffentlicht** am 22.11.2026: Version-DOI **10.5281/zenodo.24434403**, Record https://zenodo.org/records/24434403, Concept-DOI unverändert, Vorgänger v5.2.0. Paketquellstand 53e9393a9502a9773300d8876bada7950999f138, **Tag und GitHub-Release `v5.3.0`** (latest). Vollausgabe 1465 Seiten, Physik-Paper 31 Seiten. Läufe: Trockenlauf 44986526110, Reservierung 44992518635, Paarbau 44992628191, Paket-Trockenlauf 44992900612, Upload 44994733826, Prüflauf 44995008051, Veröffentlichung 44996657143. Öffentlicher Eintrag geprüft: acht Dateien MD5 gleich, Vorschau Vollausgabe, isNewVersionOf v5.2.0. Release-Notiz `release/v5.3.0/README.md`.
- **Inhalt:** Runden v4.10.0-r29 und **r30** (neu vergeben; Befunde 17.–22.11.: unitäre Boosts und Flächenquant, T-Regel, gemeinsame Prämisse, Zufallsabschätzung, Wurzelkarte, Vermittler-Profil, H113–H117, OP5, HDL); Physik-Paper 5.9 „Orientation of the octant step“, 7.7 „One number and several translations“, Literatur Rovelli–Speziale; sechs Katalogeinträge.
- **Werkzeug:** `zenodo-v5-candidate.yml` setzt die Zenodo-Vorschau jetzt selbst (kein Handgriff des Autors mehr).
- **Gemergt heute:** #227, #228 (Merge-Commit 77199471, hält den Tag erreichbar), #229 (Preprint im Repo, Daueranweisung Artikel), #230 (Copilot-Einrichtung), #232 (Doku, schließt #231). Zweige gelöscht. Register #17 und #10, #12, #131 nachgezogen.
- **Offene PRs:** keine. #234 (Preprint zitiert v5.3.0, 5.9, 7.7) auf Freigabe als 3ec7caa6 gemergt; #233 (QAM-Artikel, deutscher Neuentwurf „Vom Plan zum Guard“, aus einer anderen Claude-Sitzung) am 23.11. auf Freigabe als 3aba8eaa gemergt. Zweig `claude/qam-fachartikels-entwurf-f58063` bleibt stehen, weil er im Worktree `.claude/worktrees/zealous-fermi-f46fd7` ausgecheckt ist.
- **GitHub Pages abgeschaltet (23.11., auf Wunsch des Autors, per API):** Der Pages-Build („pages build and deployment“, Jekyll aus main, ohne _config/index) scheiterte in allen 53 Läufen an `{%` in `audits/v4.8.0/claim_scan_report.md`; keine Datei verwies auf die Seite. has_pages = false; wieder einschaltbar.
- **Repo-Einstellungen (per API, 22.11.):** Zweige nach Merge automatisch löschen; Ruleset 27827305 (main: keine Löschung, kein Force-Push; normale Pushes gehen). Autor: Firewall-Allowlist gesetzt, „Require approval for workflow runs“ aus. **Copilot nicht nutzbar:** keine Copilot-Lizenz (Pro/Pro+/Business/Enterprise); Release-Vorlagen „Release 1–4“ arbeiten Claude/Codex ab. Der Autor will nicht in GitHub eingreifen; Freigaben nur im Chat.
- **Stand der Artikel (Daueranweisung):** Physik-Paper mit r30 (v5.3.0); Wiki Gesamtbild, Forschungsstand, Home, Versionen-und-Quellen auf v5.3.0; deutscher Preprint `paper/preprint-de/` mit 3.3.3 und 5.4, Verweise auf v5.3.0 (PR #234 gemergt); keine neue Zenodo-Version des Preprints (nur mit Freigabe). Die deutsche Lesefassung `qam/editions/de/` hängt weiter an der englischen Ausgabe vom 11.11.
- **Preprint Anhang B (22.11.):** Herleitungen zu Abschnitt 4.4 (Gl. 39–51), Annahmen (39)/(40) offengelegt, Wolfram-Prüfung `paper/preprint-de/audit/anhang-b/`; Preprint 43 Seiten; [PR #239](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/239) auf Freigabe als 4eea5b8e gemergt, Zweig gelöscht; #12 kommentiert.
- **Physik-Paper, OP5-Fallstudie (22.11.):** aus dem Preprint übernommen als Abschnitt 6.9 (`qam/editions/v5_expanded_geometry.tex`) plus ein Satz im Haupttext; Dokumentbau grün, Physik 33 / Vollausgabe 1468 Seiten; [PR #240](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/240) auf Freigabe gemergt, Zweig gelöscht; #12 kommentiert. Wirkt erst mit der nächsten Version.
- **Runde v4.10.0-r32 (22.11.):** durchgerechneter OP5-Fall als maßgebliche Quelle; Physik-Paper 6.9 und Preprint-Anhang B verweisen darauf; neue Daueranweisung „Hauptpaper bleibt Quelle“ (AGENTS.md, Gedächtnis). [PR #241](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/241) auf Freigabe gemergt, Zweig gelöscht.
- **AIPR-Triage zum Preprint v0.1.0 (Autor, 22.11.):** angenommen, Median 46/55 (Companion v5.2.0: 42/55), im Heft vom 7.12.2026 vorgesehen; Companion auf Band 3 verschoben. Drei Entwicklungspunkte: native Operatoren (offen), Eichzuordnung (offen; H113 eingrenzend), geometrisches Quellgesetz (gewöhnlicher Teil jetzt hergeleitet, gerichteter Teil hängt an Annahme (40)). Preprint: H113 in 2.4 und Abschnitt 5.6 „Was nach dieser Fassung offen bleibt“, [PR #242](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/242) auf Freigabe gemergt, Zweig gelöscht. Preprint 45 Seiten, nur im Repo; Zenodo weiter v0.1.0.
- **Runde v4.10.0-r33 (22.11., Annahme (40) gegen W2):** skalarer Kanal aus W2 herleitbar, wenn Vergleichsfeld = Higgs-Radialmodus; erzwingt c_h = 1, minimal g₀ = g_m = 0; gerichteter Kontrast braucht einen unterluminalen, linear an den Higgsradius gekoppelten Vermittler (nicht in W2). Physik-Paper 6.9, Preprint B.1/5.6 nachgezogen. Bau-Fehler (Heredoc hatte \ in Tabellenzeilen zu \ gemacht) behoben. [PR #243](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/243) auf Freigabe als 2463be1c gemergt, Zweig gelöscht.
- **Runde v4.10.0-r34 (22.11., Vermittler-Suche, Autor: „Vermittler-Suche starten“):** Methode vorab a3443d99, nicht blind. Kein Vakuumfeld des Companion erfüllt die fünf Anforderungen (massiv, unterluminal, linear an Higgsradius, gerichtet, Feldgleichung). Gegenläufiger Paar-Konnektor (Materie + Tachyonbild): q² = 2m² sinh 2η, |v| = e^{−2η} = 0,29, gerichtet; Wirkung und Kopplung fehlen. Optische Materialmode: Lücke k(ρ₁+ρ₂)/(ρ₁ρ₂), koppelt genau bei Y₁/ρ₁ ≠ Y₂/ρ₂, erfüllt alles, macht den Kontrast aber zur Präparationseigenschaft. Physik-Paper 6.9, Preprint B.1/5.6, Wiki im selben PR; #12, #17 kommentiert. [PR #244](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/244) auf Freigabe als 4fd9f061 gemergt, Zweig gelöscht. Möglicher nächster Schritt: vorab festgelegte Wirkung für den Paar-Konnektor mit Kopplung an Φ.
- **Runde v4.10.0-r35 (22.11., Weg A Material, Autorwahl nach Rückwärtssuche):** Methode vorab a86479e0, nicht blind. Gerichteter Vermittler braucht ein ausgezeichnetes Bezugssystem (Paarung bei gemeinsamer Rapidität nicht boostinvariant). Einachsige Zweikomponenten-Probe: gerichteter Term, Masse = optische Lücke, Gewicht a_⊥·μ(Y₁/ρ₁ − Y₂/ρ₂)², Kopplung nur bei verschiedenen Higgs-Massenanteilen; führender Kontrast ohne r_m; Zähler a_⊥ statt ⅔a_⊥²: trägt teilweise. I1 (Auslöser 4) dem Autor vorgelegt, Weg A gewählt; Wege B (Vakuumhintergrund) und C (I1-String) offen. [PR #245](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/245) auf Freigabe als c4d0a6aa gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r36 (22.11., Weg B Vakuumhintergrund, Autor: „weg b“):** Methode vorab 9f91c274, nicht blind. Lorentz-invariant: kein gerichteter Pol aus linearer Kopplung an |Φ|² (Proca/Fierz–Pauli nur Kontaktterme, Skalar ungerichtet). Mit Rahmen und Achse: Spin-2 mit positiver Polarisationssumme gibt N_m exakt (Familie 0 ≤ β ≤ ⅓, (1+3β)²/3 ≤ δ ≤ 4/3), auch a_⊥²; Rahmen, Achse, Struktur gesetzt: trägt teilweise. Offen: Herkunft des Hintergrunds (Lesarten: OP5-Keim, Tachyonbild), Weg C (I1-String). [PR #246](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/246) auf Freigabe als fc0868fd gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r37 (22.11., Weg C I1-String, Autor: „weg c“):** Methode vorab 7ecb9fce, nicht blind. Annahmen S1 (Nambu–Goto-String zwischen M- und T-System), S2 (Spannung T₀(1 + τη/v)), S3 (k_zL ≪ 1). Rahmen, Achse, Polarisation aus dem String; Pol bei 2ω₁ mit Residuum ∝ 2a_⊥² − 2a_⊥x + x² (gerichtete Anteile von N_m exakt, ungerichteter halb); Zusatzpol bei ω₁ mit Zähler a_⊥; trägt teilweise. Zusammen r34–r37: kein Weg trägt ganz; am weitesten kommt der String. Offen: Herleitung von S2, ungerichteter Anteil, Zusatzpol. [PR #247](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/247) auf Freigabe als 44743feb gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r38 (22.11., Feldgleichungen für den Vermittler, Autor: „ja, anlegen und rechnen“):** Methode vorab 6bad83cb, nicht blind. Tensor X_ij quer zur Achse + Skalar S, gekoppelt an η; Austausch = −g_m²N_m/d_m exakt und eindeutig (g² = ⅔g_m², κ = ½, g_s² = ⅓g_m², d_s = d_m); κ = ½ ist der Stringwert aus r37; geisterfrei für g_m² < 3, statisch stabil genau für g_m² ≤ 3r_m. Skalar gesetzt: trägt teilweise. Nächste offene Punkte: Skalar als Komponente desselben Feldes herleiten, String-Gas für r_m, Spannungsgesetz S2. [PR #248](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/248) auf Freigabe als 80b75bb7 gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r39 (22.11., Skalar als Komponente eines Tensorfelds, Autor: „skalar als zeit-zeit-komponente herleiten“):** Methode vorab 538b11d6, nicht blind. Ein Tensor H_ab auf (t, x, y), eine Masse; Kopplung J_ab = ∂_a∂_bη − cη_ab□_∥η, Gewicht w der H_0i; N = λN_m genau für w = (3c+1)(c−1)/2; Erhaltung wählt c = 1 (Unterraum-Fassung von S^{μν} aus r32.0), dann w = 0, g′² = g_m²/3: Gewicht und Entartung des Skalars hergeleitet. H_0i-Entkopplung gewählt; Zerlegung anders als r38 und als der Stringvertex; trägt teilweise. Physik-Edition schreibt □ ausgeschrieben (\Box nicht im Katalog). [PR #249](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/249) auf Freigabe als 3478e2eb gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r40 (22.11., H_0i-Entkopplung, Autor: „H_0i-Entkopplung begründen“):** Methode vorab 0e57242a, teilweise nicht blind. K1 Fierz–Pauli auf (t, x, y): Austausch mit erhaltenem J bei c = 1 identisch null, nie ∝ N_m. K2 H_0i als Hilfsfelder (E_ij, Steifigkeit μ): zweiter Pol bei x_μ = (m² + r_m q)(1 − 2a/μ), N_m nur für μ → ∞. K3 J_0i zeitungerade. K4 Orientierungsmittel: N(c, w = 2p − 1) exakt, N_m bei c = 1 genau für p = ½. Lesart aus r39.3 widerlegt (r40.5); Entkopplung = Austausch gerade unter relativer Zeitumkehr (Bezug H118); p = ½ nicht hergeleitet; trägt teilweise. I1 (String M–T) dem Autor als Ausweg genannt. [PR #250](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/250) auf Freigabe als 74164970 gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r41 (22.11., Gegenstrom und Orientierungsgewichte, Autor: „weiter“):** Methode vorab 10e483e1 (Rückwärtssuche), nicht blind. Ziel p = ½ aus r40.4. Am OP5-Keim ist Block 2 bis auf 7,9·10⁻⁴ das lokale Zeitumkehrbild von Block 0; Dichten 5,969 + 0,426 gegen 6,384, p = 0,5004 (φ²) bzw. 0,5003 (J⁰), |w| < 10⁻³. Zeitumkehr-Mittel gibt genau 3N_m, Spiegelungs-Mittel nur entlang des Stroms; der Keim unterscheidet beide nicht. Nachträglich: Nettogeschwindigkeit 9·10⁻⁵ (Keim ruht im System seines Gesamtstroms). Trägt teilweise. [PR #251](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/251) auf Freigabe als 0f11c88e gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r42 (22.11., Jet-Test Zeitumkehr gegen Spiegelung, Autor: „weiter“):** Methode vorab 8006e893, teilweise nicht blind. Erster Jet des Keims: Block 2 ist in den Ableitungen weder T- (1,28), R- (1,87) noch I-Bild (0,72) von Block 0 (Raster 10⁻²); Blöcke 0 und 1 unterscheiden sich selbst um 4,9. Unentschieden, keines passt: Gleichgewichtung aus r41 nur am Keimpunkt. Nachträglich: v folgt nicht ±x/t. Grenze: Jet ohne vervollständigte G-, dg-Bedingungen. [PR #252](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/252) auf Freigabe als dc4b47c7 gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r43 (23.11., Jet-Familie, Autor: „weiter“):** Methode vorab 1a23dd7a, teilweise nicht blind. Vervollständigte Bedingungen: Rang 31 bei 96 Ableitungen, Familie der Dimension 65. Zeitumkehrbild verträglich (|R| = 1,7·10⁻⁴⁰), Spiegelbild verträglich (3·10⁻⁴⁰); innere Umkehr und beide zugleich nicht erreicht. Unterbestimmt; Lesart aus r42 korrigiert. Drei Läufe abgelegt (Lauf 3 maßgeblich). [PR #253](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/253) auf Freigabe als d6f621ff gemergt, Zweig gelöscht; #12, #17 kommentiert. Nächste Möglichkeiten: höhere Jets oder String M–T (I1).
- **Runde v4.10.0-r44 (23.11., zweiter Jet, Autor: „weiter“):** Methode vorab 2f835585, blind im Ergebnis, Suchrichtung geprüft. Gespeicherter Jet, T-Jet, R-Jet und zwei Zufallsglieder alle zum zweiten Jet fortsetzbar (Rang 113 von 128, Reste 2·10⁻²³ bis 4·10⁻²¹). Keine Einschränkung; Werte, erster und zweiter Jet ausgeschöpft, höhere Jets hängen an der Omega-Bedingung. I1 (String M–T) dem Autor vorgelegt. [PR #254](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/254) auf Freigabe als f4b841a4 gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r45 (23.11., Audit der Vermittlerkette, Autor: „wieso springst du zwischen denselben ecken … eine bis zwei ebenen höher … weggabelung“):** Audit, eine Kontrollrechnung (nicht blind). N_m = gewöhnlicher kovarianter Fierz–Pauli-Austausch der gesetzten gerichteten Quelle aus den bifokalen Notizen (20.11.); H_0i koppeln dort (−2ax). Die Entkopplungskette r39–r44 entsteht nur in der Zerlegung von r38/r39 (Lesarten korrigiert). Bilanz: eine freie Wahl wandert; gesetzt bleiben Rahmen u, Achse n, r_m, Werte. Weggabelung Feldseite (H, r35–r44) gegen Ausleseseite (B, ursprünglicher Bau, OP1-Lesart B, H118): **Entscheidung des Autors offen**. Neue Regel in AGENTS.md (Bilanz nach zwei „trägt teilweise“). [PR #255](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/255) auf Freigabe als 0da040da gemergt (nach Neuöffnen und Umsetzen auf main), Zweig gelöscht; #12, #17 kommentiert. I1 ist Zweig (H) und nur mit strengem Raster sinnvoll.
- **Runde v4.10.0-r46 (23.11., Zweig B Auslese, Autorwahl):** Methode vorab bb7274a1, strenges Raster aus r45. Gerichtete Kopplung = kovariante Quer-Gezeiten-Auslese −hΠuuR eines Detektors (u, n); Orientierung fällt heraus; führender Kontrast unabhängig von r_m (r_m = 1 zulässig); Vorhersage: Abhängigkeit von der Detektorbewegung O(β²). **Trägt:** gesetzt bleiben massiver Spin-2-Vermittler (m) und Kopplung g_m; r39–r44 entfallen. Nächste Feldfrage: massiver Spin-2-Freiheitsgrad mit linearer Higgsradius-Kopplung im QSC (nicht in W1/W2). [PR #256](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/256) auf Freigabe als 2916308e gemergt, Zweig gelöscht; #12, #17 kommentiert.
- **Runde v4.10.0-r47 (23.11., Kegelgrenze, Korrektur zu r46; Anlass: Autor „versuchen wir 2.“ = Bigravitation M/T):** nicht blind, keine H-Nummer (H119 bleibt frei, H120 nicht vergeben). Lichtschnelle Vermittler verletzen mit der Auslesekopplung die metrische Kegelgrenze (max. Geschwindigkeit² 1,064; mit c_h² = 1: 1,199; Vergleichsmodell 0,675). r46.2 (r_m = 1 zulässig) zurückgenommen: Verlangsamung bleibt gesetzt, Zweig B trägt nur teilweise; Verlangsamung braucht Bezugssystem auf der Feldseite. Weg 2 scheitert bei proportionalen Hintergründen (H78: T-Kegel weiter). [PR #257](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/257) auf Freigabe als bb024d34 gemergt, Zweig gelöscht; #12, #17 kommentiert. Lehre: r46 hatte eine dokumentierte Bedingung (Kegelgrenze) übersehen; vor einem „trägt“ alle Bedingungen der Quellnotizen prüfen.
- **Runde v4.10.0-r48 (23.11., Auslese OP1-B gegen OP5 verglichen, Autor: „mach das“):** Kriterien vorab 498f0578, teilweise nicht blind. Beide lesen den elektrischen Teil einer Feldstärke relativ zu u, gerade in η (OP1 φ = sech 2η; OP5 Polynome in cosh 2η, cosh 4η). Bei OP1 gehören Ruhesystem R und Achse dem Feld, beim Vergleichsmodell die Achse dem Detektor: verwandt, nicht gleich. Benannter, ungeprüfter Kandidat: R als Bezugssystem der Verlangsamung (r47). [PR #258](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/258) auf Freigabe als b636b506 gemergt, Zweig gelöscht; #10, #12, #17 kommentiert. Möglicher nächster Schritt: Zuordnung n = E∥B-Achse, Bezug R vorab festlegen und prüfen, ob R die Kegelgrenze (r47) heilen kann.
- **Runde v4.10.0-r49 (23.11., R als Bezugssystem der Verlangsamung, Autor: „weiter“):** Methode vorab a306f879, nicht blind. E ∥ B invariant unter Boosts entlang der Achse; jede daraus gebaute Ausbreitung lichtschnell entlang der Achse; Kegelgrenze quer erfüllt (0,675), nahe der Achse verletzt (1,040): trägt teilweise. **Nachträglich No-go:** Bei c_h² = 1 (W2, r33) ist die obere Bedingung −⅔g_m²(1 + r_m − α) − … < 0 für alle Vermittlergeschwindigkeiten; die gerichtete Kopplung ist mit dem Higgsradius von W2 kausal unverträglich. Drei Ausbreitungen müssten verlangsamt werden (Medium mit Ruhevektor). [PR #259](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/259) auf Freigabe als 5badae77 gemergt, Zweig gelöscht; #10, #12, #17 kommentiert.
- **Runde v4.10.0-r55 und deutscher Physik-Artikel (Autor: „ich meinte den deutschen physik artikel der auch bei zenodo liegt“, „Alles mit Runde r55“):** Der Artikel ist `paper/preprint-de/` (Zenodo-Concept 10.5281/zenodo.24405552, veröffentlicht 0.1.0 mit 24 Seiten; Repo-Entwurf 47 Seiten). r55 übernimmt die Querschnittssicht (PR #263) in den Companion, nachgezogen mit r53/r54 (Q1 = Q1a Orientierung offen + Q1b Rahmen/Achse nach r54; Q2; Reste; Zuordnung der Artikelpunkte). Artikel: 5.6 Einstieg Querschnitt (r55), Orientierung der Zählung beim nativen Operator (r53), Quellgesetz mit r54; Literatur `openai148`, `crossmap`; Datum 23.11.; README. Physik-Paper One number: ein Satz zu den Querschnitten. Wiki nachgezogen. Guard-Linter 0, Companion-Build ok (1525 Seiten), Artikel-Build ok (47 Seiten, 0 Overfull); CI angestoßen. [PR #268](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/268) nach grünen Prüfungen auf Freigabe als d2020d17 gemergt (mit allen Artikel-Commits), Zweig gelöscht, Wiki-Abgleich erfolgreich; #17 kommentiert. Neue Zenodo-Version des Artikels nur mit Freigabe.
- **Durchsicht und Überarbeitung des deutschen Artikels (Autor: „wo sind noch offene stellen?“, „Alles abarbeiten“):** drei parallele Durchsichten; Rechnungen nachgerechnet, kein Fehler. Überarbeitung als Commit 3df1dd83 auf PR #268: OP5-Fallstudie im Haupttext auf r33–r54 (c_h = 1, bei minimaler Kopplung g₀ = 0, g_m = 0; r47/r49; g_m² ≲ 10⁻²⁶; r46/r54; Modellannahme Ruhedichte = Yukawa-Masse; Fazit neu, H96 dort gestrichen); 5.4 führt γ_M, γ_T, Zählregeln, OP1, Beobachterlesart ein; Anhang B Vermittlersuche als Tabellen, Prüfangaben eingeschränkt; Literatur: `layers` (r31–r55), `op5` → Schichten r32–r54, Links auf 852dc9b5, Koide/PDG/Dixon/Furey; Begriffe (W2, QAM, Frame R, Tachyon-Abbildung gegen Zeitumkehr); SOURCES/README, tote Links. Build 51 Seiten, 0 Overfull. Arbeitskopie nach dem Merge wieder auf `main`.
- **Artikel weiter (23.11.):** Mehrfachbelegungen getrennt (daf7c947: Λ, M_N/M̃, Π^{μν}, μ_lh/ζ, μ_H/η_h, ρ_red, β_D/K_D, J_B aufrecht, 𝒥_OP5, B_m/ℋ, ω/ℓ, δθ, c_vgl/c_Q, u_ker, **S**₂, ε_c, Φ_i, Ω_lh; Notationshinweis in Anhang B). Danach (05f4aee8): Zusammenfassung vor dem Vorwort, Tabelle der offenen Probleme OP1–OP5, C5, C6/T2 mit Guard-Erklärung am Anfang von 5.6, Kopf „Entwurf zu Fassung 0.2.0“, `paper/preprint-de/ZENODO.md` mit Metadaten, deutscher Beschreibung und englischer Kurzfassung (nicht veröffentlicht). Build 52 Seiten, 0 Overfull. Danach (61df33df): Abschnitt 5.5 „Welche Messungen die Zahl prüfen“ (H9, H96, H102, H112, H15 mit Kriterium und Vergleich 23.11., kein Test entschieden, drei Einschränkungen), Abschnitt „Zur Arbeitsweise“ (Sprachmodelle, Wolfram, Python bei r52, Lean, Vorab-Notizen, Verantwortung des Autors), Anhang C mit Originalausgaben zu r52–r54 (`audit/anhang-c/`). Build 55 Seiten, 0 Overfull. Artikel damit aus Sicht der Durchsicht vollständig; PR #268 gemergt; Zenodo 0.2.0 vorbereitet (`paper/preprint-de/ZENODO.md`), Veröffentlichung nur mit Freigabe. Einschätzung: Die Vergleichsmodell-Linie ist an einem klaren Endpunkt; weitere Arbeit dort bräuchte ein neues Medium (neue Setzung).
- **H120 / Runde v4.10.0-r50 (23.11., Medium aus lichtartigen Strahlen, Idee des Autors, Lesart a):** Vorab d3810e58, k240. H120a bestätigt (nicht blind): ein Strahl verletzt die Kegelgrenze (1,1995). H120b teilweise: zwei Gegenströme halten sie nahe ihrem Gleichgewicht (35/49), entarten zum Photon-Frame hin (T9 nicht gestützt). H120c bestätigt: ε ≥ √(7g_m²/6) exakt; mit ε ≤ 10⁻¹³ im Vakuum g_m² ≲ 8,6·10⁻²⁷, Vergleichsmodell braucht ein Material. [PR #260](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/260) auf Freigabe als ae22035d gemergt, Zweig gelöscht; #12, #17 kommentiert. Offen: Lesart (b) mit J_B.
- **Runde v4.10.0-r51 (23.11., Lesart (b): Medium unter J_B, Autor: „Lesart (b) prüfen“):** Methode vorab 20c34729, nicht blind. J_B (iπ/2) hält lichtartige Richtungen entlang der M–T-Achse (Phasen ∓i) und die Querebene fest; Medium daraus wechselt das Vorzeichen: in M gesund (0,803), in T überlichtschnell (4,66); invariante Medien entlang der Achse lichtschnell (1,1995). Kontrolle iπ (H79): Medium unverändert, gesund. Trägt nicht. [PR #261](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/261) auf Freigabe als 44ec4214 gemergt, Zweig gelöscht; #12, #17 kommentiert. Beide Lesarten der Medium-Idee geprüft; Vergleichsmodell-Linie an ihrem Endpunkt (Vakuum ausgeschlossen, Material nötig).
- **H121 / Runde v4.10.0-r52 (23.11., OP1: J_B am Flächenoperator, Autor: „weiter mit OP1“, „J_B am Flächenoperator“):** Vorher OP1-Stand erhoben (γ_L = γ_M/γ_T = cosh 2η_sym; ~25 Mechanismen ohne Treffer). Vorab c35174df, k241. H121a/b bestätigt (nicht blind): J_B Automorphismus, Konjugation lässt Spektren fest. H121c widerlegt: K = γL → K′ = diag(γ, −1/γ, −1/γ)L′, bei γ_M −4,21/0,2375, weder γ_T noch γ_L. Kein struktureller Kandidat für frame-abhängiges Flächenquant; OP1 hängt an den Zählregeln (U2, T-Regel). [PR #262](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/262) auf Freigabe als d12cced1 gemergt, Zweig gelöscht; #10, #17 kommentiert. Nächste OP1-Wege: T-Regel oder U2 direkt, oder OP1 ruhen lassen bis Daten (H15, H96, H102; I6).
- **Stand der Artikel:** Physik-Paper, Preprint (`paper/preprint-de/`) und Wiki Gesamtbild/Forschungsstand mit r55 (PR #268 gemergt, 23.11.); deutscher Artikel Entwurf 0.2.0, 55 Seiten (Zenodo weiter 0.1.0).
- **Restdrehung als Holonomie (24.11., Erkundung, nicht blind, k246):** Kreismodell mit festen Gewichten hat keine Holonomie; mit Massen an den Bögen dreht der größte Formzyklus um genau −π (A = ½ aus Rechnung); Koide-Amplitude maximiert die Kopplung einer radial-tangentialen Welle (Umschreibung 45°); γ_M nur als Kopplung (γK), eingesetzt. Notiz `notes/research/holonomie_restdrehung_2026_11_24/`, Wiki (Forschungsstand, Offene Probleme OP3), #17/#10 kommentiert; PR #275 auf Freigabe „merge und push“ gemergt (2c025500), Zweig gelöscht. Artikel nicht nachgezogen (Erkundung ohne Companion-Runde).
- **Λ und Drehrate (24.11., Erkundung, nicht blind, k251; Faden „Λ mit Drehrate verknüpfen prüfen“, Freigabe „ja, dann merge und push“):** Verknüpfung nur konventionell: Λ = 3Ω² mit Ω als Drehrate der euklidischen de-Sitter-Zeit; Formvergleich Λ/3 ↔ Ω² − ω₀² (positiv für Ω > ω₀). Räumliche Wirbelung (Gödel Λ = −ω², a⁻⁴, CMB) und innere Drehenergie (w > −1) ausgeschlossen; Umlaufsinn nur als s²; Skala wandert zu Ω oder ℓ (Λ = 3π²(r² − 1)/ℓ²), ohne unabhängige Festlegung Umbenennung. Wolfram exakt. PR #276 als cf55c58b gemergt (Squash; Zweig `claude/project-thread-wde72t` kein Vorfahr von main, bleibt nach Regel stehen). Wiki Forschungsstand, Offene-Probleme (OP5); #17, #12 kommentiert. Artikel unverändert (Erkundung ohne neuen Befund für Physik-Paper und Preprint). k250 (Drehsinn aus Lichtgewicht) liegt im anderen Faden noch ungepusht.
- **Drehsinn aus dem Lichtgewicht (24.11., Erkundung, nicht blind, k250; Faden „Drehsinn aus Lichtgewicht herleiten“, Freigabe „pack alles rein“):** a − b wählt den Drehsinn nicht (gerade unter ω ↦ ω², ungerade unter M ↔ T, also Rolle von τ; in r14.2 Grundzustand für alle a, b reell, K = ⅔ nur bei a = b; bei ρ = I/2 keine unitäre Störung). Bilanz k245–k250: offene Wahl = ε (Wahl von i). PR #277 gemergt als 1a666506. Wiki Forschungsstand und Offene-Probleme (OP3). Matter-Gewichte bewusst nicht eingesetzt. **H125 als Entwurf** (relatives CP-Vorzeichen Leptonen/Quarks aus r14.4, Setzung S1, Stufe B blind gegen künftige Daten) liegt dem Autor zur Freigabe vor, nicht committet.
- **Erzeugungsregel für den Hilbert-Shift-Turm (24.11., Erkundung, nicht blind, k253; Faden „Feldkonfigurationen für die Hilbert-Shifts finden“, Freigabe „merge dann beides und pushe es“):** Feldwert in der Cayley–Dickson-Algebra A_n, Grundbahn exp(uωt)ψ₀. HS(0) = Linie (a = b, genau die zeitumkehrinvariante Teilfamilie, Fläche 0), HS(1) = Ellipsen a ≠ b (Fläche π(a² − b²) = U(1)-Ladung, Drehsinn u = ±i gesetzt), HS(2) = Hopf-Sphäre (Berry −Ω/2, erste Holonomie, SU(2)), HS(3) = Stabilisator su(3). dim Der = 0, 0, 3, 14, 14, 14 (n = 0…5); ab HS(4) schließt die Kreisbahn nicht mehr (Leck); HS(6) = HS(1)⊗HS(2)⊗HS(3). Python + Wolfram exakt. PR #279 nach grüner CI als 9b451952 gemergt, Zweig gelöscht. Wiki Forschungsstand und Offene-Probleme (OP3). Nächster möglicher Schritt: blinder Test Berry-Phase eines HS(2)-Zyklus gegen Bargmann 1/4 + i/4 (H123).
- **HS(4) und r13 neu gelesen (24.11., Erkundung, nicht blind, k254, k255; Faden „Feldkonfigurationen für die Hilbert-Shifts finden“, Freigabe „mach das“):** Ab HS(4) endet nur die stetige Symmetrie (Der = g₂); Alternativität, Moufang, Norm brechen, Nullteiler = Lecks (G₂-Bahn dim 11); endlicher Teil von Aut(𝕊) exakt S₃ (Wolfram), vertauscht drei Oktonionen-Kopien; verträgliche Kreisachsen = Radon–Hurwitz, Bott-Periode 4 im Turm. r13 nicht allgemein zwingend: In der Kopienbasis vertauscht ψ drei orthonormale g_k unter dem magischen Winkel; Koide K = ⅔ genau für Ψ = exp(uπ/4), δ frei; Grenze: Kopienladungen vertauschen nicht (Mittel ½·𝟙), drei Generationen passen nicht in ℂ⊗𝕊. PR #280 nach grüner CI als 9a3c65f6 gemergt, Zweig gelöscht; Wiki Forschungsstand. k256 (Restsymmetrie S₃ gibt nur 𝟙, trimaximal, θ₁₃ = 0, TM1/TM2; TM1 = imaginäre Kopienachse) über PR #281 gemergt. **H126** (PMNS aus zwei Oktonion-Richtungen, Winkel χ; Vorab-Notiz 0a1bd3aa, freigegeben): **nicht prüfbar** (k257, Wolfram exakt: MM† hat Eigenwerte {0, 2cos²χ, 2cos²χ}, M − M_assoz ≡ 0, die Paarung liest nur 1 und e₈). PR #282 als bedb4217 gemergt. Ein neuer Versuch braucht eine andere Paarung, neue H-Nummer und neue Vorab-Notiz.
- **Turm rückwärts (24.11., Erkundung, nicht blind, k270–k272; Faden „Feldkonfigurationen rückwärts rekonstruieren“, Freigabe „mach das“, #283 als 652b2377 gemergt):** Anomaliefreiheit + Turm-Leitern (N_c = 0, 1, 3, 3, 4) erzwingen N_c = 3, also 𝕆 als Farbstufe; HS(2) allein anomal (Tr Y³ = 3/4). Drehsinn ab HS(2) Konvention, als Bit bleibt links/rechts (r43). Ursprungsfeld ψ̈ = gω²ψ, 27 Vorzeichenmuster: nur (−,−,−) kompakt ohne Nullteiler. Wiki Forschungsstand, OP3. Weiter im Faden: k273 (drei Generationen rückwärts), dann nichtlineares HS(0).
- **Drei Generationen rückwärts und nichtlineares Ursprungsfeld (24.11., Erkundung, nicht blind, k273, k274; Faden „Feldkonfigurationen rückwärts rekonstruieren“, Freigabe „mergen und pushen bitte“, #284 als 6613b51d gemergt):** CP-Phase erst ab N = 3, dort J·εε (Wolfram exakt); ε im Turm nur auf Im ℍ, Generationen verlangen Im ℍ als Vektor; Verdopplungseinheiten e₈, e₁₆, e₃₂ geben Universalität, aber Dubletts. Duffing-Ursprungsfeld bringt Skala, Struktur bleibt; HS(1)-Ellipsen präzedieren; λ < 0 kippt oberhalb ω/√|λ| in den gespaltenen Fall. Offen: Trialität als adjungierte Wirkung (nicht gerechnet).
- **H125 relatives CP-Vorzeichen (24.11., Vorab 76f7a6c, Freigabe „mach weiter“, Merge-Freigabe „mach das“):** Stufe A bestätigt (nicht blind, k252): Familien-su(2) aus r14.4 auf dem Leptonblock [R_e7, R_e8] = −2R_e15, farbig +2R_e15; Bargmann 1/4 ∓ i/4 in allen 24 + 24 Zuordnungen, relativ zum Lorentz-Spin ist das Lepton-Dublett konjugiert; frei von i ↦ −i. Stufe B offen: unter Setzung S1 sin δ_PMNS < 0 (bei J_CKM > 0), Entscheidung bei ≥ 3σ, Frist 31.12.2035; in Wiki „Offene Vorhersagen“. Abweichung: Blockrechnung numpy statt Wolfram (Kern exakt in Wolfram). PR #278 gemergt als 0534f73c.
- **Trialität und drei Generationen (24.11., Erkundung, nicht blind, k275; Faden „Feldkonfigurationen rückwärts rekonstruieren“, Freigabe „weiter“, #290 als d429263d gemergt):** In H₃(𝕆) ist der Kommutant von G₂ in f₄ eine SO(3), die auf den drei Plätzen als Vektor wirkt (ε eingebaut). Auf den Farbtripletts vertauscht sie exakt mit der Ladung (L_e₇, R_e₇), in der Leptonen-Ebene span(1, e₇) bricht sie; Rest genau A₄ (12 von 24, ungerade Elemente konjugieren). A₄ damit hergeleitet statt gesetzt. Offen: Plätze = Generationen?, Einbettung in den Turm, Massen. Nächster Schritt: Übersetzung in eine Massenmatrix und Vorab-Notiz H127 (Entwurf liegt Marc vor).
- **Test H127 (24.11., blind, k276; Vorab-Notiz ba473c5 vor der Rechnung; Freigabe „weiter“; #291 als 4f392c66 gemergt, Merge-Commit erhält die Vorab-Notiz):** Stufe A bestätigt: L_e₇ je Platz auf dem farbneutralen Teil H₃(ℂ) ist reiner Spin 3 (w₃ = 1 exakt, Wolfram), also der Tetraedertensor xyz. Stufe B nach Wortlaut widerlegt, inhaltlich offen: K = Σ L_Y·L_Y ist auf Λ² (3/2)·Projektor auf f₄, C ⟂ f₄. Nächster Schritt: neuer Test zur Quark-Frage (H128), Vorab-Notiz vor Commit beim Autor.
- **Quark-No-go und xyz als kubische Albert-Norm (24.11., Erkundung, nicht blind, k277; Karte „Als Erkundung k277 mit PR“, Merge-Freigabe „ja“; #292 als c6e1643c gemergt):** Auf den Quark-Tripletts sind A₄- und SO(3)-invariante Operatoren identisch (dim 36). Jede SO(3)-verträgliche Konstruktion aus der Ladungsbrechung bleibt dort SO(3)-invariant, also bei exakter A₄ entartete Massen und V_CKM = 𝟙 (H39d hergeleitet). N(C·X(v)) = −2v₁v₂v₃ (Wolfram exakt): xyz ist die kubische Albert-Norm des ladungsgedrehten Flavons. Ein Potential nur aus C·X erzwingt ℤ₃, gemischte Terme bringen Σv⁴ mit freiem Koeffizienten (ℤ₃ oder ℤ₂). Kein blinder Test, H128 frei. Offen: Prinzip für die Koeffizienten (k274-Dynamik?), Spin-2-Flavon für Neutrinos.
- **Runde v4.10.0-r60 (24.11., Sammelrunde k275–k277, H127; Autor „erstmal r60. dann weiter rechnen, die paper ziehen wir später nach“; Merge-Freigabe „ja bitte“; #293 als a252ec96 gemergt; LaTeX-Build grün):** Theoremlets r60.1–r60.6 (Familien-SO(3) aus der Albert-Algebra, Brechung zu A₄ als reiner Spin 3, Quark-No-go, xyz als Albert-Norm, Ausrichtung koeffizientenabhängig, Bilanz). Guards unverändert. **Artikelstand:** Physik-Paper und deutscher Preprint auf r59 (v5.4.0 / 0.3.0), r60 noch nicht nachgezogen (Entscheidung des Autors: später); Wiki auf r60. Nächster Schritt: Prinzip für die Potential-Koeffizienten (k278).
- **Erkundungen k278–k281 (24./25.11., nicht blind; Autor „dann weiter rechnen“, „mach die rechnung bitte“, „rechne erstmal“, „dann mach das“, Merge-Freigabe „merge dann weiter“; #294 als 0df8598b gemergt):** k278 ein Feld im Spin-1-Teil: nur |v|² und xyz, ℤ₃ erzwungen. k279 ein Feld im Spin-2-Teil: Vakuum = drei flache Kreise, ℤ₂ generisch, V₄ an Punkten. k280 Kopplung beider Felder: Winkel 45°, Spalte (2/3, 1/6, 1/6) (TM1) oder (0, 1/2, 1/2) je nach freiem Vorzeichen, ℤ₂ bricht in erster Ordnung. k281 beide Felder als ein Element: füllen den spurfreien Teil von H₃(ℂ), Potential SU(3)-invariant, Vakuum entartet; die Ausrichtungen aus k278–k280 beruhen auf gesetzten Teilräumen. k279–k281 waren als H128 gedacht, das Ergebnis stand jeweils vorab fest; **H128 bleibt frei.** Bilanz der Setzungen k275–k281 liegt im Projektordner (`rueckwaerts-felder/bilanz/`), noch nicht im Repo. Guards unverändert, OP3/OP4 offen. Artikel unverändert auf r59. Nächster Schritt: A₄-invariante Massenterme (k282), Frage nach dem Vorzeichen des C-Terms.
- **Erkundung k282 und Bilanz der Setzungen (25.11., nicht blind; Autor „merge dann weiter“, Merge-Freigabe „merge und dann bitte rechnen“; #295 als 09c60034 gemergt):** Bilanz k275–k281 unter `rueckwaerts/bilanz/`: hergeleitet sind die Symmetrieaussagen, jede Ausrichtung hing an einem gesetzten Teilraum; stillschweigende Weggabelung in k277 (Flavon als eigenes Feld statt Turm-Operatoren). k282: Tr(W∘σW) (Konjugation e₇ → −e₇) bricht SU(3) → SO(3), Tr((CW)²) = Tr W² − |d|² weiter, mit c ≠ 0 bleibt A₄; Vakuum je Vorzeichen ℤ₃, V₄ oder flaches ℤ₂, nie isoliertes ℤ₂. Vorzeichenfrage an die parallelen Threads übergeben (H128/k283 Hilbert-Shift, H129 Feldgleichung). Guards unverändert, OP3/OP4 offen. Artikel unverändert auf r59.
- **Test H128 (25.11., teilweise nicht blind, k283; Vorab-Notiz 2b53bbd vor der Rechnung; Anlass Autor „das dürfte wahrscheinlich der hilbershift sein …“, „rechne das mal parallel“; Merge-Freigabe „merge und dann bitte rechnen“; #297 als c9deb532 gemergt):** Albert-Algebra über den Sedenionen. dim Der(H₃(A_n)) = 3, 8, 21, 52, 22, 22 für n = 0 … 5. H128a (17 = g₂ ⊕ so(3)) widerlegt: Es überlebt g₂ ⊕ su(3), die su(3) hängt an der Verdopplungseinheit e₈. H128b für die Ladungsrichtung e₇ bestätigt (K(W) = Σ_b ‖[L_b, L_W]‖²: Spin 2 zu Spin 1 = 60 zu 54, 9/10 exakt, Wolfram), für e₈ widerlegt; r(u) = 1 − (1 − u₈²)/10. SO(3) → A₄ kommt nicht aus dem Turm. Vorzeichen von K im Potential nicht gesetzt, offen bis zur Feldgleichung (Einschätzung des Autors). Dimension 22 nur numerisch belegt. Guards unverändert, OP3/OP4 offen, OP3-Issue #131 kommentiert. Artikel unverändert auf r59. Ablage `notes/research/hilbert_shift_felder_2026_11_24/kollaps_h128/`. Nächster Schritt im Faden: Legt der Turm den Winkel zwischen Ladungsrichtung und Verdopplungseinheit fest (Skripte ab k258)?
- **Test H130 (25.11., teilweise nicht blind, k258; Vorab-Notiz 3137c5f vor der Rechnung; Auftrag „merge und dann bitte rechnen“, Merge-Freigabe „ja und weiter“; #299 als 47d4add3 gemergt):** Farbstabile Oktonion-Unteralgebren der Sedenionen (Träger einer Generation wie bei HS(3)) gibt es nur mit Ladungsrichtung senkrecht zur Verdopplungseinheit: O_0 (u = e₇), O_120, O_240 (u = −½e₇ ± (√3/2)e₁₅), Wolfram exakt; bei u = e₈ nur nicht alternative Algebren B_±. H130a und H130b bestätigt, das Verhältnis 9/10 aus H128 ist damit ohne Wahl von u. Vollständigkeit aus 600 Zufallsstarts, kein Beweis. Guards unverändert, OP3/OP4 offen, #131 kommentiert. Artikel unverändert auf r59. Ablage `notes/research/hilbert_shift_felder_2026_11_24/ladungsrichtung_h130/`. Nächste Skripte im Faden: k259.
- **Erkundungen k259, k260 (25.11., nicht blind; Auftrag „ja und weiter“, Merge-Freigabe „merge und pushen dann weiter“; #300 als 7134340f gemergt):** k259 (Wolfram, Reduce über ℝ): Lösungsmenge aus H130 exakt vollständig (O_0, O_120, O_240, B_±). k260: Kopie k auf Platz k von H₃(𝕊) lässt von (Würfeldrehungen) × S₃ genau S₄ (24 Elemente), stetig nur g₂; mit der Ladung je Platz A₄ (12), die anderen 12 erhalten die Ladung bis auf Vorzeichen und L ↔ R. Zuordnung gesetzt, Teilraum keine Unteralgebra (Defekt 0,31), keine Mischungsmatrix. K bleibt 60 : 54. Guards unverändert, OP3/OP4 offen. Ablage `notes/research/hilbert_shift_felder_2026_11_24/drei_kopien_k259/`. Nächster Schritt: blinder Test H131 (S₄ mit Ladung als verallgemeinerter CP → Mischungsspalte), Skripte k261.
- **Test H131 (25.11., teilweise nicht blind, k261; Vorab-Notiz 875e6d4 vor der Rechnung; Auftrag „merge und pushen dann weiter“, Merge-Freigabe „ja“ über die Projektübersicht; #301 als ddd0c5f3 gemergt):** S₄ aus k260 mit der Ladung als verallgemeinerter CP auf dem Platz-Triplett, ℤ₃ (geladene Leptonen), ℤ₂ und CP (Majorana). a bestätigt (eine Klasse aus 48 Kombinationen; X der Ordnung 4 erzwingt entartete Massen und wird nicht gewertet), b widerlegt: J = 0, TM2 mit δ = 0 oder 180°, sin²θ₁₂ = 0,341, sin²θ₂₃ = 0,395 oder 0,605. Steht schlecht gegen die Daten (H39) und ist mit H8 nicht vereinbar; getroffen sind die Setzungen (Kopie k auf Platz k, ℤ₃/ℤ₂, Majorana), nicht H128/H130. Ablage `notes/research/hilbert_shift_felder_2026_11_24/mischung_h131/`. Nächste frei in diesem Faden: k262; H-Nummer vor Vergabe abgleichen (H129–H131 vergeben).
- **Erkundung k262 (25.11., nicht blind; Auftrag über die Projektübersicht nach „ja“, Merge-Freigabe „weiter bitte“; #304 als 1eb51c0a gemergt):** Welche Setzung aus H131 trägt die Spannung? Der Träger der Neutrinos. Auf dem Realteil s der drei Einträge wirkt die Gruppe aus k260 als volle S₄ linear; Majorana-Neutrinos dort geben mit ℤ₃ und einer ungeraden ℤ₂ TM1 mit θ₂₃ = 45° und |sin δ| = 1 (Muster von H8; sin²θ₁₂ = 0,3183) oder θ₁₃ = 0, je 12 von 24 Paaren. Auf dem komplexen Triplett (H131) erreicht keines der 900 Untergruppenpaare TM1. Ablage `notes/research/hilbert_shift_felder_2026_11_24/setzungen_k262/`. Nächste frei in diesem Faden: k263; H134 für die Frame-Prüfung der Mischung reserviert (H132, H133 im Faden Feldgleichung).
- **Test H134 (25.11., teilweise nicht blind, k263; Vorab-Notiz a0ab92e vor der Rechnung; Anlass Autor „wir sitzen doch in dem verschobenen frame“, Merge-Freigabe „committe, merge und pushe alles“; #311 als b30c7b67 gemergt):** Die im Repo erklärte Frame-Abbildung für die Mischung (Maske D = exp(εW_l), ε = artanh β_sym, r57/H45) unverändert auf die TM1-Klasse aus k262, gegen JUNO 2026 (0,3036 ± 0,0064). a bestätigt (56 Treffer, nur wenn die Maske auch auf die Neutrinos wirkt), b widerlegt (θ₂₃, δ nicht scharf), c bestätigt. „TM1 nach JUNO disfavorisiert“ gilt nur ohne Frame-Korrektur; Verträglichkeit, keine Vorhersage (φ frei, auch Hopf-Wert trifft); θ₂₃ in den Treffern im oberen Oktanten (gegen H46). Abbildungen, die mit der Gruppe vertauschen (z ↦ iz, z̄, HC-Schatten mit μ), verschieben die Spalte nicht. Abweichung: Kontrolle (i) auf dem 2°-Raster leer, 0,5° nachträglich. Ablage `notes/research/hilbert_shift_felder_2026_11_24/frame_h134/`. Nächste frei in diesem Faden: k264. Möglicher Folgetest: legt die Algebra den Drehwinkel φ fest?
- **Aussagen-Datenbank (25.11.; Auftrag „danach aktualisiere bitte die datenbank“; #312 als c2a9bb02 gemergt):** Fünf Katalogeinträge in `qam/editions/v5_research_notes.json` für H128, H130, H131, k262, H134 (13 → 18; `imported-unreviewed`, je ein offener Guard, keine Editionsmitglieder). `python -m qam.tools.configure_v5_editions` läuft durch, Editionen unverändert (2468 Aussagen, 7 Abschnitte). Einträge für den Faden Feldgleichung (H129, H132, H133, H135) fehlen dort noch. Kein Schemawechsel.
- **Erkundungen k290–k295 (25.11., Thread Feldgleichung, alle nicht blind):** rekursiver Lagrange-Ansatz für den Turm (k290), keine Masse auf HS(0)/HS(1) (k291), HC und feste Norm (k292), Anhang-Energie (k293), Schwelle (k294; #296 und #298 gemergt), Potential im Anhang (k295, PR offen: erste Skala μ² im Anhang von HS(2), Vorzeichen frei). Ablage `notes/research/hilbert_shift_felder_2026_11_24/feldgleichung/`. **H129 (k296, 25.11., teilweise nicht blind):** Schleifen im skalenfreien Ansatz; nicht bestätigt (Skala auf 67,8 % des Gitters, Anhang nicht bevorzugt). #302 gemergt (e55be520). **k297 (25.11., nicht blind, PR offen):** HC bricht die Tauschsymmetrie (μ → 1/μ, Frame-Wahl); HC-Bedingung als Potential η(B − μ²A)² ist die flache Richtung der Klasse (iv), Schleife gibt die Größe. #303 gemergt (0bf5c030). **H132 (k298, 25.11., teilweise nicht blind, PR offen):** Eichfelder auf der HC-Richtung, widerlegt (kein masseloses Eichfeld; g_L = g_R: m₋/m₊ = β_sym²). #305 gemergt (7d9b5ad6). **k299 (25.11., nicht blind, PR offen):** HC als Bedingung an den Strom J = ψ̄Dψ ist SU(2)-verträglich; Fassung F (Form der Bewegung) hält Licht masselos und ρ = 1, Fassung S (Stauchung) gibt ρ = 1/(1 + ξ) und fällt gegen die Messung durch. #306 gemergt (6dee9ed1). **k300, k301 (25.11., nicht blind, PR offen):** Schleifen-Skala 9,78 GeV hängt nur an m_W, m_Z, v; mit Top negativ; es fehlen 8,5·10¹⁰ GeV⁴ an Bosonen (vier Felder bei 382 GeV); Ähnlichkeit mit g ist Einheiten-Zufall; Fassung F am Igel: T* = 2,91 gegen HC 1,44. **H133 (k302), teilweise nicht blind:** Anhang von HS(3): genau ein gemischter Term κ·A·C, vier entartete Felder (Form festgelegt); Wert frei, nötig κ ≈ 1,20 (382 GeV), Pol bei 1,4·10⁴ GeV; volle Norm (auch aus schwacher Wirkung plus su(3) zusammen) gibt masselose Felder. Nicht bestätigt. **k303 (Erkundung, nicht blind):** Rückwärtssuche nach einer Regel für κ ≈ 1,2: Veltman gibt 0,6 (m_h 47–49 GeV), Unitarität π, volle Norm 0; einziger Zahlentreffer κ = (γ_L + 1/γ_L)/2 = 1,2004 (−0,29 %, m_h 124,8 GeV), mit Zufall verträglich, keine Herleitung. **H135 (k304), teilweise nicht blind:** κ ≈ 1,2 ist kein selbststabilisierender Punkt: Fluss ohne festen Wert, Vakuumtiefe F(κ) monoton; Vakuum für 87 % der κ bis π, m_h dann 0 bis 345 GeV. Widerlegt. Offen: Rückwirkung über den HC-Winkel. **H136 (k305), teilweise nicht blind:** Rückwirkung über den HC-Winkel: mit geeichter SU(2) keine (θ ist Eichung); ohne SU(2) Lösung κ₁ = 1,321, κ₂ = −0,078, instabil, Steigung mit falschem Vorzeichen. Widerlegt. Bilanz zu κ in der Ergebnis-Notiz. **k290–k305, H129, H132, H133, H135, H136 vergeben, dort nächste frei: k306; nächste freie H-Nummer H137 (H134 im Parallel-Thread vergeben, k263).** **Aussagen-Datenbank (25.11.):** elf Katalogeinträge in `qam/editions/v5_research_notes.json` angehängt (k290, k295, H129, k297, H132, k299, k300, H133, k303, H135, H136), Katalog jetzt 29 Einträge; Bau mit `configure_v5_editions` geprüft (Schema v7 unverändert, 2468 Aussagen der Langfassung, 3162 Objekte, 3042 offene Prüfpflichten), `qam.store.test_editions` grün. H126 und H127 haben keinen Katalogeintrag.
- **Test H137 (25.11., nicht blind, k310; Vorab-Notiz b57f745 vor der Rechnung; Auftrag Autor „mach das“ zu Punkt 2 „unitäre Schritte“, PR offen):** Die reversible Qiskit-Bandschaltung (`FiniteBand`) auf Überlagerungen. a bestätigt (unitär, Permutation, phasentreu linear), b widerlegt (Folgezustand allein nicht kohärent, Eingabe bleibt als Wegmarke stehen), c widerlegt (Beispielprogramm nicht injektiv, n·2ⁿ⁻¹ Kollisionen; umkehrbares Programm R mit Bennett-Schritt geht), d1 bestätigt (Band–Kopf 1 Bit), d2 widerlegt (keine Zell-Zell-Verschränkung). Fehlender Baustein: ein Amplituden mischender Schritt (Hadamard-artig) und eine Kopplung zwischen Zellen. Qiskit und Wolfram exakt. Ablage `notes/research/bandschaltung_ueberlagerung_2026_11_25/`, Notizen in `notes/research/predictions/`. Kein OP berührt; Artikel unverändert. **Nummern: H137 vergeben, Block k310–k319 für diesen Faden (k310 vergeben); nächste freie H-Nummer H143 (H138–H142 inzwischen im Faden Generationszahl vergeben, dort k321–k325).**
- **Aussagen-Datenbank (25.11., abends; Auftrag Autor über Koordinator „ja“):** acht Katalogeinträge in `qam/editions/v5_research_notes.json` angehängt (H126, H127, H137, H138, H139, H140, H141, H142; 29 → 37, `imported-unreviewed`, je ein offener Guard, keine Editionsmitglieder). `configure_v5_editions` läuft durch (2468 Aussagen, 7 Abschnitte, unverändert), `qam.store.test_editions` grün. Damit haben H125 bis H142 alle einen Katalogeintrag. **Nachtrag (25.11., Folge-PR):** sechs weitere Einträge für H143–H148 (37 → 43), Bau und `test_editions` wieder grün; damit H125–H148 vollständig.
- **Nummern (Stand 25.11.; k282 vergeben (#295); H128/k283 vergeben (#297, gemergt), H129 im Thread Feldgleichung, Faden Hilbert-Shift rechnet weiter ab k258 (k258–k269), nächste freie H-Nummer dort nachsehen (mindestens H130); nächste Runde v4.10.0-r61):** zuletzt vergeben **H127** (#291, A bestätigt, B offen), **H126** (#282, nicht prüfbar), **H125** (#278, Stufe A bestätigt, Stufe B offen), **H124** (PR #271), **H123** (r58), **Runde v4.10.0-r60** (#293), **Runde v4.10.0-r58**, **k282** (#295), **k281**, **k280**, **k279**, **k278** (alle #294), **k277** (#292, Quark-No-go/xyz), **k276** (#291, H127), **k275** (#290, Trialität/Albert), **k274** (#284, nichtlinear), **k273** (#284, Generationen), **k272** (#283, Turm rückwärts; k270, k271), **k257** (#282, H126), **k256** (#281, Mischung), **k255** (#280, r13 neu), **k254** (#280, HS(4)), **k253** (#279, Hilbert-Shift-Turm), **k252** (#278, H125), **k251** (#276, Λ/Drehrate), **k250** (#277, Drehsinn), **k246** (#275, Holonomie), **k247–k249** (#274), **k245** (#272; k244 an H123), **CT-004**, Idee **I7**. Nächste freie: **H125** (falls #278 nicht gemergt), **v4.10.0-r61**, **H128**, **k258** (k258–k269 Faden Hilbert-Shifts), **k278** (Faden Rückwärtssuche), **CT-005**, **I8**. Lücken: **H119** frei (OP3 ruht, nicht angelegt); H120 ist vergeben (Nullmedium, k240).
- **Runde v4.10.0-r31 (22.11.):** [PR #238](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/238) auf Freigabe als 34a05341 gemergt, Zweig gelöscht: H118, OP3 ruht, W1 + Holst mit Nachtrag, Horizontnormale/(S1), Datenstand.
- **H118 gerechnet** (Vorab 371f14d7, teilweise nicht blind, Wolfram exakt; [PR #235](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/235) auf Freigabe als 77a32ea3 gemergt, Zweig gelöscht): H118a bestätigt (Phase τ·ε·π/4), H118b widerlegt (kein Kandidat legt die Oktant-Bahn nativ fest). Zusatz: Zeitumkehr = komplexe Konjugation auf χ kehrt die Orientierung um, Parität und Frame-Abbildungen nicht; Vorzeichen = Zeitorientierung der Auslese. Artikel (Physik-Paper 5.9, Preprint 3.3.3, Wiki) im selben PR nachgezogen; #17, #131 kommentiert. Nach Merge: Vorab- und Ergebnis-Notiz in nächster Runde nach `notes/research/predictions/`.
- **OP3 ruht (Autorentscheidung 22.11.2026):** H119 (zeitliche Umlaufreihenfolge) nicht angelegt, Nummer frei: Die Identität ist trivial, und r16.4(c) beantwortet die Kernfrage (keine lineare Feldabbildung, also auch keine Zeitverschiebung, Dualitätsdrehung oder Boost, vertauscht die drei Achsen zyklisch; r16.5: Hurwitz-Zyklus wirkt nicht auf χ). Eine Reihenfolge müsste aus dem Ausleseprotokoll kommen (Bandmodell H117); nur mit neuer Idee wieder aufnehmen. Größe (Kern, OP1) und Orientierung (H118) der Oktantphase sind beide als zusätzliche Wahlen festgehalten.
- **Holst-Erkundung (22.11., Autor: „Ja, Holst-Erkundung“; Dynamik-Linie W1/W2 nur dafür geöffnet):** W1 + Holst-Term. Boosts, auch komplexe (η + iπ/2), lassen γ fest; nur eine Dualitätsdrehung der Krümmung ändert γ (arctan γ ↦ arctan γ + θ, auf Σ und R + 2θ). Kein vorab gelisteter Winkel (π/4, π/2, iπ/2, η, 2η) gibt γ_T; nötig θ* = −0,1065. Methoden-Notiz 1e9a5e2a, [PR #236](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/236) auf Freigabe als 844bf81b gemergt, Zweig gelöscht; Artikel (Physik-Paper 7.7, Preprint 5.4, Wiki) im selben PR; #10, #17 kommentiert.
- **Nachtrag 0,5 %:** a′/a(D1, π/4) = √2/(1 − γ_M) = 1,8548 gegen γ_L = 1,8647; exakt wäre γ_M = 0,24159 bzw. γ_T = γ_M(1 − γ_M)/√2 = 0,12806 statt 0,12738. Beide γ sind durch die Zählregeln exakt festgelegt, die Relation ist also um 0,53 % falsch; Richtung passt nicht (Dualität vergrößert das Quant, T hat das kleinere). Nicht weiterverfolgen ohne unabhängigen Grund. **Nachtrag (analytisch, [PR #237](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/237) auf Freigabe gemergt):** Jede Dualitätsdrehung, auch komplex, verzerrt oder mehrfach, erhält A² + B²; reell folgt a_T/a_M = ±0,981 unabhängig vom Weg, γ_L bei gleichem G damit ausgeschlossen.
- **Datenlage erneut geprüft (23.11.2026, Claude, Autor: „Datenlage prüfen“):** Kein Test entschieden, nichts Neues seit dem 22.11.
  - H96/H112 (Ω_M): DESI-Papers-Seite, neueste Einträge 4./5.11. (DR2 Milchstraßenmasse, arXiv:2611.05518–05521); kein DR3-BAO; arXiv `ti:DESI AND ti:DR3` leer. Euclid: nur Vorbereitungs- und Softwarepapiere (neuestes 2609.04192), kein gemessenes Ω_m.
  - H102 (m_τ): pdgLive S035M unverändert 1776,93 ± 0,09 MeV (RPP 2026, IJMPA 41, 2630011), kein Aktualisierungsdatum, keine neue Ausgabe angekündigt.
  - H9/H112 (sin²θ₁₂): neueste JUNO-Arbeit 2610.23331 (JUNO-TAO, 16.10., ohne θ₁₂); maßgeblich bleibt 2609.37895 (0,3036 ± 0,0064), Schranke σ ≤ 0,004 nicht erreicht.
  - H42/H46/H100 (NuFIT): nu-fit.org weiter nicht lesbar (HTTPS: SEC_E_UNTRUSTED_ROOT, HTTP: 503; Prüfung nicht abgeschaltet). Indirekt: die 25 neuesten arXiv-Abstracts mit „NuFIT“ (bis 8.11.) nennen höchstens 6.1. Kein Hinweis auf 6.2/7.0.
- **Datenlage für offene Vorhersagen (geprüft 22.11.2026):** Kein Test entschieden.
  - H96/H112 (Ω_M): DESI hat nur DR1/DR2-Kosmologie veröffentlicht (Papers-Seite, letzte Meldung 4.11. zur Milchstraßenmasse), kein DR3-BAO; arXiv „DESI DR3“ nur Prognosen; kein Euclid-Kosmologie-Ergebnis gefunden.
  - H102 (m_τ): pdgLive zeigt 1776,93 ± 0,09 MeV, Ausgabe 2026 (Int. J. Mod. Phys. A41, 2630011), kein Aktualisierungsdatum nach dem 13.11. erkennbar; die erste PDG-Ausgabe danach steht aus.
  - H9/H112 (sin²θ₁₂): jüngste JUNO-Messung bleibt arXiv:2609.37895 (29.09.2026, 0,3036 ± 0,0064), Schranke σ ≤ 0,004 nicht erreicht.
  - H42/H46/H100 (NuFIT): nu-fit.org nicht lesbar (TLS-Zertifikatsfehler; in Chrome per Website-Berechtigung gesperrt); Websuche findet nichts nach 6.1. Beim nächsten Mal direkt prüfen.
- **Zenodo 0.2.0 des deutschen Artikels vorbereitet (Autor: „Zenodo 0.2.0 vorbereiten“):** Zweig `release/preprint-de-0.2.0-prep`, [Entwurfs-PR #269](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/269). Titelseite „Fassung 0.2.0“ mit `\versiondoi` (nach Reservierung eintragen) und Concept-DOI-Zeile; Metadaten `release/zenodo/metadata_preprint_de_0_2_0.json`; Schrittfolge in `release/preprint-de-v0.2.0/README.md`. Lokaler Trockenlauf und Workflow-Trockenlauf 45256719415 bestanden. **Reserviert (Autor: „Reservierung starten“):** Workflow-Lauf 45257076362, Entwurf `deposition_id` 24481107, Version-DOI 10.5281/zenodo.24481107 (unveröffentlicht, verwerfbar). Danach DOI auf der Titelseite, Links von 852dc9b5 (Zwischencommit des PR-Zweigs) auf d2020d17 (Merge von #268 auf `main`) umgepinnt, PDF gebaut (55 Seiten, 0 Overfull, 0 undefiniert) als `release/preprint-de-v0.2.0/Quantum_Sphaera_Preprint_0.2.0.pdf`, SHA-256 2790daa2…09cad0, Commit 1db863c8. **Hochgeladen (Autor: „Upload starten“):** Workflow-Lauf 45259754818, geerbte Datei 0.1.0 entfernt, `Quantum_Sphaera_Preprint_0.2.0.pdf` (831507 Bytes, einzige Datei, damit Vorschau) im Entwurf 24481107, Metadaten gesetzt. **Veröffentlicht (Autor: „Veröffentlichen“), 23.11.2026:** Lauf 45260064080, [Record 24481107](https://zenodo.org/records/24481107), DOI 10.5281/zenodo.24481107, Zenodo-MD5 2e543a21…0d1c3 = lokales PDF. Tag `preprint-de-v0.2.0` auf 1db863c8 und GitHub-Release (nicht „Latest“, das bleibt v5.3.0); Statuszeilen und Wiki (Versionen-und-Quellen, Forschungsstand) in #269 (Commit 0c6744a3), Register #17 kommentiert. **PR #269 gemergt** (Autor: „PR 269 mergen“, Squash da94a726), Zweig lokal und auf GitHub gelöscht. **Artikelstand:** deutscher Preprint = Fassung 0.2.0 (Runden bis r55), Physik-Paper und Wiki auf r55. `qs.py doi` ist auf Companion-DOIs zugeschnitten und für den Preprint nicht aussagekräftig.
- **Offene PRs:** keine (#271 gemergt als 1f7318f5; #273 H123/r58 auf Freigabe „mergen“ vom 24.11. nach grüner CI als 51842950 gemergt, Zweig gelöscht). **Nächster Schritt:** danach Autorwahl (Ausweg I1 zu H123 vorgelegt): Q1 (Auslesegesetz; zugleich erstes Kriterium von C6/T2 und Brückenfrage von C5) oder RH-Paper als Programm neu fassen (mit Quasi-RH als Prüfstein). Sonst gilt: Richtung offen, Wahl des Autors. OP3 ruht (Autorentscheidung); OP1 steht bei den Zählregeln, T-Regel und U2 sind seit 18.11. erkundet (ohne neue Idee wenig Spielraum; I1 nur mit strengem Raster); OP5-Linie am Endpunkt (Material nötig, reale Messdaten fehlen). Datenlage: nächste Prüfung frühestens bei DESI DR3, Euclid DR1, PDG-Update oder lesbarem nu-fit.org. Nächste Nummern: H123 (H119 frei), Runde v4.10.0-r56 (H122, r54, r55 vergeben). Nächste Version erst mit genug Stoff für beide Ausgaben.

## 22.11.2026 (Codex)

- **QAM und Zenodo-Vorbereitung:** [PR #226](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/226) ist als `41a826f1` auf main. Kontextfilter und HDL-Streaming-Guard sind integriert. Die Zenodo-Anleitung gleicht den LLM-Kontext nach den Datenbankeinträgen ab. QAM-Tests unter Linux und Windows, Lean und TeX bestanden auf dem PR-Stand. [Wiki-Abgleich](https://github.com/Moriarty1982/QuantumSphere-Unfold/actions/runs/44983221905) erfolgreich. [OP3](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/131#issuecomment-7073941112) und [Register](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/17#issuecomment-7073938803) fortgeschrieben. Physischer FPGA-Durchsatz und native Rückwegwahl bleiben offen.
- **GitHub:** H116–H117 in PR #222. [PR #223](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/223) trägt die Abstammung der bereits über #201/#202 inhaltlich übernommenen OP5-Zweige nach (a2b627d3). [PR #224](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/224) integriert den Manuskript-Leseeinstieg als redaktionellen Entwurf (c2dd5d12). Die gemergten Remote-Zweige wurden gelöscht.
- **Zenodo-Dauerauftrag:** Vor jeder neuen Veröffentlichung das Datenbankschema aktualisieren und prüfen, anschließend die Einträge auf den aktuellen Forschungsstand bringen. In AGENTS.md und der Zenodo-Anleitung festgehalten.
- **Zuletzt vergebene Hypothese H117:** Vorab 29094b75, nicht blind. Zwei Umläufe lassen bei einem eindeutigen vorläufigen Zustand und orientierungsabhängigem zweiten Guard entgegengesetzte Phasen zu. Beide zulässigen Wege bleiben mehrdeutig. Wolfram 16 Maskenpaare, MMA und beide HDL-Kerne vier Zusatzfälle, MCP-Grundtest 209. Native HC-/Routing-Regel und Timing fehlen. Mit H116 über [PR #222](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/222) auf main gemergt (3319155c).
- **Hypothese H116:** Vorab 3c328ba6, nicht blind. Vorhandene Vernam-Persistenzheuristik in Abschnitt 19. Gegensätzliche orientierte Oktantphasen trotz gleicher Beträge; bei konstanten Schritten gleich häufige akkumulierte Phasen. Gesucht sind native Rückwegauswahl und Phasenauslese. Wolfram-Skript und Ausgabe unter llm/h116_spinor_phase_source.*. Mit H117 über PR #222 auf main gemergt.
- **Hypothese H115:** Vorab aceae41c, nicht blind. Nativer direkter Kompensator Rang null auf geschlossenen ungeraden Zuständen. Exakter reeller Vergleich 6→5→4 entlang der Oktant-Nullgeraden bestätigt, Phasenwahl und native Einbettung fehlen. Wolfram-Skript und Ausgabe unter llm/h115_hc_octant.*. [PR #221](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/221) enthält H113–H115 auf main (Merge 8b55703c). [Wiki-Abgleich](https://github.com/Moriarty1982/QuantumSphere-Unfold/actions/runs/44978505384) erfolgreich. [OP3 #131](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/131#issuecomment-7073258614) und [OP-Register #17](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/17#issuecomment-7073258053) fortgeschrieben. OP3 offen.
- **Hypothese H114:** Vorab 7e00f897, nicht blind. P allein bestimmt die Bargmann-Phase nicht. Bures-Identifikation liefert bedingt komplex 3→2 bzw. reell 6→4. Stabilität einer 5→4-Projektion braucht eigene Normaldynamik. Exakte Wolfram-Rechnung und Ausgabe unter llm/h114_photon_octant.*. Mit H115 in PR #221 gemergt. OP3 bleibt offen.
- **Hypothese H113:** Vorab df52d765, nicht blind. Farbauslese der wörtlichen e4/e5/e6-Diagonale widerlegt. Farbneutrale Restspalte Rang drei; je Zeile schwaches Dublett in der H26-Lesart. Wolfram-Skript und Ausgabe unter llm/h113_dixon_color_raster.*. Mit H115 in PR #221 gemergt. OP3 bleibt offen.
- **OP5:** PR #220 als cf70cd1f gemergt, Wiki synchronisiert, OP5 #12 und Register #17 fortgeschrieben. OP5 bleibt offen.

## 21.11.2026 (Codex)

- **Projektregel:** [PR #217](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/217) ist als `570610c88457d6a3867e1ccd6c1d7619b368210a` gemergt. `AGENTS.md` verlangt den selbstständigen HDL/MMA-Vergleich bei Änderungen an der Bandmaschine oder ihrer beschriebenen Übergangssemantik und bei OP-Schlüssen mit einem konkret definierten endlichen Ablauf. Der Zweig ist lokal und auf GitHub gelöscht. Der [Wiki-Abgleich](https://github.com/Moriarty1982/QuantumSphere-Unfold/actions/runs/44894447396) war erfolgreich.
- **GitHub:** [PR #215](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/215) (SystemVerilog) ist als `89b2dc93e730deb12784a96f57e2b874ea6936e1` auf `main` gemergt. [PR #216](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/216) (MCP) ist als `e503bb7a497c520a6ec8fcb64cb946457b367998` gemergt. Beide PR-Zweige wurden lokal und auf GitHub gelöscht.
- **Prüfung:** Lean, TeX und QAM unter Linux und Windows bestanden auf beiden geprüften PR-Köpfen. Der Linux-Lauf zu #216 prüfte den neuen MCP-Aufruf über stdio. Die Wiki-Abgleiche waren erfolgreich. [HDL-Wiki-Lauf](https://github.com/Moriarty1982/QuantumSphere-Unfold/actions/runs/44883144993) · [MCP-Wiki-Lauf](https://github.com/Moriarty1982/QuantumSphere-Unfold/actions/runs/44892988023)
- **HDL:** Die direkte und die zyklische SystemVerilog-Steuerung stimmen in 209 begrenzten Fällen mit MMA überein. `7 + 1` braucht vier beziehungsweise 24 Takte. Yosys 0.9 zählt vor dem FPGA-Mapping 564 beziehungsweise 613 generische Zellen. Der Bericht enthält die Randfehlerprobe und die Vorlage für 19K–19L. [Laufbericht](../qam/examples/zuse_machine/hdl/verification.md) · [Textbaustein](../qam/examples/zuse_machine/hdl/README.md#verwendung-im-companion)
- **MCP:** `run_qam_hdl_check` ist am vorhandenen lokalen Server `qsc-qam-batch` registriert. Der Aufruf liefert nach lokalem Test über Windows und WSL die 209 Fälle und mit `synthesis=true` auch die generischen Yosys-Zellzahlen. Ein frischer Codex-Chat lädt das Werkzeug. [MCP-Anleitung](../mcp/README.md#hdl-and-mma-comparison-in-codex)
- **OP5:** [PR #218](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/218) ist als 280fd38a69bd5d812e15c1128142ebbce8e971d8 auf main gemergt. Er enthält 19 Erkundungen und die projektweite Subagentenregel. [Wiki-Abgleich](https://github.com/Moriarty1982/QuantumSphere-Unfold/actions/runs/44896725669) erfolgreich. [OP5 #12](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/12#issuecomment-7061578571) und [Register #17](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/17#issuecomment-7061579463) fortgeschrieben. OP5 bleibt offen.
- **OP5, neue Forschungsnotizen:** [PR #219](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/219) ist als cbea3e1271948312ffa6fff66d2d28f58216f861 auf main gemergt. Sieben analytische Erkundungen zu physischer Kalibrierung und gewöhnlichen Kontrollprofilen. [Wiki-Abgleich](https://github.com/Moriarty1982/QuantumSphere-Unfold/actions/runs/44954360947) erfolgreich. [OP5 #12](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/12#issuecomment-7069868533) und [Register #17](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/17#issuecomment-7069867859) ergänzt. OP5 bleibt offen.
- **Befund:** Auf codex/op5-optical-evaluation erweitert Commit 0457835f die A-Port-Auswertung um den zentrierten Vierfachkontrast und den optionalen unabhängig kalibrierten Mischphasenrest. Wolfram kontrollierte die exakten Identitäten und die Sechs-Richtungen-Projektionsmatrix. Die synthetische Schranke mit gemeinsamem Phasenfehler sinkt von 1,982e-6 auf 2,210e-7. Messvorschrift und Stellwegprüfung für den gemeinsamen Gegenhub: notes/research/op5_bifocal_response_2026_11_18/OP5_A_Kreuzkontrast_Aktorpruefung.md. [OP5 #12](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/12#issuecomment-7070032479) und [Register #17](https://github.com/Moriarty1982/QuantumSphere-Unfold/issues/17#issuecomment-7070031732) ergänzt.
- **Nächste Schritte parallel:** (1) Reale A-Referenzdaten für zwei Bandenden mit unabhängigem Vierzustands-Transferwert und belegter Drift erfassen. (2) Kelvin-Antwort der Materialproben unter gemeinsamen Stellbefehlen, Stellweggrenzen und Nichtlinearität messen. Jeweils Pfad und Eingaberadien belegen. Reale J-Ausbreitung, native Metrik und HCl/H bleiben offen.
- **Buchführung:** Keine neue H-, k-, Runden- oder CT-Nummer. Kein Dokumentbuild.

## Davor am 21.11.2026 (Codex)

- [PR #214](https://github.com/Moriarty1982/QuantumSphere-Unfold/pull/214) brachte `RUN_TAPE` mit QAM-Operator und Startzustand, MMA-Guards und Replay. Das Beispiel `7 + 1` hielt nach vier Schritten mit `[0,0,0,1]`. Wolfram reproduzierte die Spur und Qiskit den Endzustand auf vier vorab bereitgestellten Zellen.
- Der danach gespeicherte lokale MMA-Beleg `56a5aac83eee663a1b52627f1b05f336541504ff608eaa257c51e84c7ac62f26b79ccb4ae838a1a71181967f8a3c2ad1dc5eb6b86b8eaf367cecec4571a94f47` war im selben Checkout hashgleich replaybar.

## Inhaltlicher Stand

Die spinorielle Bandrealisierung, die HC-Rückkehr und die unbeschränkte Erweiterbarkeit mit stabiler Dekodierung bleiben Voraussetzungen des Companion. Freie J-Ausbreitung, gemessene Vorwärtsantwort, reale Anschlussreferenz, native Higgs–OP5-Kopplung und H96 bleiben offen. Öffentliche Baseline v5.2.0, DOI 10.5281/zenodo.24294648.
