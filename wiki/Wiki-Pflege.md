# Wiki-Pflege
**02.01.2027, H725/v5-r239 Artikel-Nachzug (dieser Branch):** Physik-Paper (OP1-Haupttext, Ledger, Änderungsanhang) und deutscher Preprint (OP1-Tabelle und Haupttext, Änderungsanhang) sowie wiki/Gesamtbild.md ergänzt; Forschungsstand, Offene-Probleme und die übrigen H725-Wikiseiten standen bereits seit PR #1193 auf diesem Stand. Neuer Literaturverweis `layerv5r239` auf Merge `8f11fd07fd8d521692322ca9b624d540a3dc90bd`, Label `sec:v5-r239-op1-z1-tensor`. Durchgehend begrenzte Lesart: widerlegt nur für die geprüfte Herleitungsroute, keine universelle Abwesenheit, Z1/S2 und Frame-Zuordnung weiter Setzungen, OP1–OP5/C5/C6-T2 offen. Finale direkte pdfLaTeX-Builds in frischen temporären Kopien nach Entfernen mitkopierter Alt-Aux-Dateien, je drei Läufe: Physik 136 Seiten, 3.956.070 Bytes, SHA256 `50c9993e9f197d92abd939d6952655246cd582b1c59f737cbd503e29dfd94934`; Preprint 203 Seiten, 4.020.352 Bytes, SHA256 `d2d97d71e726761fca65dbc7a9792f26222548fec0319b3266979a6c0f7d894c`; jeweils 0 undefinierte Referenzen/Zitate, Overfull, Rerun- und fatalen Fehler. PNG-Sichtprüfung der neuen und geänderten Seiten ohne Clipping/Überlappung. Der Release-Helper war vorher an einem bestehenden zugriffsgeschützten Repo-Buildverzeichnis mit WinError 5 gestoppt; dieser Bestand und alle Repo-Builddateien blieben unangetastet, die ersten Läufe mit alter Root-Aux wurden nicht als Nachweis verwendet. Seed 6/1/8, Register v5.16.0, Versionen/DOIs unverändert; keine neue öffentliche Version, nichts veröffentlicht.
**02.01.2027, Issue-Sync-Korrektur nach H725/v5-r239 (dieser Branch):** Post-Merge hat `issue-sync.yml` v5-r239 in #10/#12/#13/#14 kommentiert, aber nicht in Register #17: Kommentar `8287919686` nannte v5-r239 nur als nächste freie Nummer; die bisherige Max-Auswertung wertete das als erledigt und der Check wurde grün. `tools/issue_sync.py` blendet jetzt Zukunftsformulierungen („nächste freie Nummern“, „nächster Test/Schritt“ und englische Entsprechungen) nur bis zum ersten folgenden Rundenverweis in derselben Zeile aus; tatsächliche Berichte davor bleiben zählen. Regressionstests in `tools/test_issue_sync.py`, Ausführung in `docs-check.yml`, Menüeintrag nachgezogen. Nach Merge dieses Fixes sind apply+check und der echte #17-Eintrag zu verifizieren; keine Forschungsrunde, OP1–OP5, C5 und C6/T2 bleiben offen, Seed/Register/Versionen/DOIs unverändert, nichts veröffentlicht.
**02.01.2027, H725/v5-r239 OP1-Z1-Tensor (dieser Branch):** Runde `sec:v5-r239-op1-z1-tensor` mit Frame-Abschnitt `subsec:v5-r239-frames` append-only in `sources/research/parts/v5-research-layers.tex`; Testordner `notes/research/op1_z1_tensor_h725/` mit Vorab, Rechnung, mpmath-Gegenprobe, Entwicklungsläufen und QAM. Forschungsstand, Offene-Probleme, Versionen-und-Quellen, Vorhersagen-und-Tests, Forschungslinie, Inhalt und Content-overview ergänzt. Urteil **widerlegt für die geprüfte Herleitungsroute**: T1/T3/T4 fehlen im begrenzten Quellenkreis, T2 nur externe Algebra (1/4 beziehungsweise 0/4 im strengen Review), isotroper Fluidkandidat nur `ρ=p=0`; alle numerischen Kontrollen und 12/12 Wertevergleiche bestehen. QAM `continue` (`f49162e8608ef5f9`/`ED459197`), verify ok, `vorab_before_computation: true`. Vollständige Wolfram-Gegenprobe offen (`not_activated`/API-Transportfehler), mpmath-Gegenprobe gemäß datiertem Nachtrag; lokales `qamcheck` nicht ausführbar (Binary/Lake/Lean fehlen). Zeilenenden byteweise erhalten und Vorher-/Nachher-Hashes lokal manifestiert. Vor Commit: `release_check` 44 Dokumente/0 Fehler; `wiki_release_sync --check v5.18.0` OK; Prediction-Register 56/56 OK; `qs.py guards` in den neuen Layer-Zeilen 0 Kandidaten; `issue_sync` vor dem Merge erwartungsgemäß mit v5-r239 in #10/#12/#13/#14 offen, post-merge apply+check erforderlich. Sauberer TeX-Kandidat mit `--build-historical false`: Status ok, 2.620 Seiten, PDF 43.568.005 Bytes, SHA256 `0d79e272610e25993ae04913d57759dcf442d0446ddc6ec25e944a30b88b2080`, undefined refs/citations/fatal jeweils 0, Overfull 0/0; Seiten 2614–2616 visuell ohne Clipping oder Überlappungen geprüft. Frühere gestoppte/korrupte Aux-Läufe nicht als Nachweis verwendet. Seed-Liste 6/1/8, Register v5.16.0, Versionen und DOIs unverändert; OP1–OP5, C5, C6/T2 offen; nichts veröffentlicht.
**01.01.2027, H724/v5-r238 Forschungsstand-Sichtbarkeit (dieser Branch):** Auf Autorentscheidung „H724-Blöcke nach oben“ werden die drei vorhandenen H724/v5-r238-Einträge (D1-Audit, Artikelumsetzung, Active-Core-Vollkorrektur) in Forschungsstand unverändert vom Dateiende hinter die beiden Release-Kopfeinträge v5.18.0/v5.17.0 und vor v5-r173 verschoben. Grund: Die öffentliche GitHub-HTML-Route der ca. 1,57 MB großen Seite endete mitten in H371; die Blöcke am Dateiende wurden nicht gerendert. Ausschließlich Positionsänderung: Alle Zeilen bleiben bytegleich, die CRLF-/LF-Gesamtzahlen unverändert; keine Mathematik-, OP-Status-, Versions-, DOI-, Register- oder Seed-Änderung. OP2 #189 bleibt offen, nichts veröffentlicht. Nach Wiki Sync ist die öffentliche HTML-Sichtbarkeit der verschobenen Blöcke zu prüfen.
**01.01.2027, H724/v5-r238 Rendering-Follow-up (PR #1191, dieser Branch):** Die öffentliche HTML-Kontrolle nach PR #1190 (`70c292a353cc8e93823539c5db696436244df5b4`) hat einen reinen Markdown-Darstellungsfehler in sechs neuen Formeln gezeigt: Die Ambient-Notation sowie die Einzelformen mit `H^+_+` und `H^+_-` wurden nicht als Mathematik erkannt; Markdown erzeugte aus den Unterstrichen `<em>`-Markup. In Content-overview, Document-guide, Dokumentfuehrer und Forschungsstand ist die unveränderte Mathematik jetzt in der projektüblichen Backtick-Mathematik ausgezeichnet. Der Draft-PR #1191 hat alle drei betroffenen Formen im tatsächlichen GitHub-HTML als `<math-renderer>` ohne `<em>` nachgewiesen; der Body von PR #1190 und der OP2-Kommentar `8287919384` wurden mit derselben Notation korrigiert und ebenfalls im öffentlichen HTML gegengeprüft. Ausschließlich Darstellungskorrektur: keine Active-Core-/TeX-, OP-Status-, Versions-, DOI-, Register- oder Seed-Änderung; OP2 #189 bleibt offen, nichts veröffentlicht. Zeilenenden der Bestandsdateien byteweise erhalten. Abnahmekriterium ist das öffentliche Wiki-HTML nach Wiki Sync, nicht allein ein grüner Workflow.
**01.01.2027, H724/v5-r238 Active-Core-Vollkorrektur (dieser Branch):** Autor „Active-Core vollständig“; 11 Active-Core-Dateien korrigiert, alte OP2/GOE-Kette durch `sec:op2-native-h724` ersetzt und sämtliche ersetzten Blöcke/Statusprosa/Titel in 17 wortgleichen Fragmenten unter `app:op2-pre-h724-archive` erhalten. Forschungsstand, Offene-Probleme, Vorhersagen-und-Tests, Forschungslinie, Inhalt und Content-overview ergänzt; die beiden zusammenfassenden OP2-Zeilen ausdrücklich als korrigiert markiert. Dokumentfuehrer, Document-guide und Leseweg um den neuen aktuellen/archivischen Lesepfad sowie Gesamtbild und Hinweise-fuer-LLMs um einen Korrekturvermerk ergänzt. OP2 #189 bleibt offen; v470/v480, Versionen, DOIs, 27 Registerzeilen und Seed-Liste 6/1/8 unverändert; nichts veröffentlicht. Zeilenenden byteweise erhalten (Bestandsdateien mit CRLF ergänzt, Leseweg-Dateien LF-only). Unabhängiges Review in zwei Durchgängen ohne Blocker. Frischer Clean-Build aus dem editierten Repo: 659 Seiten (Baseline 656), extrahierter PDF-Text byteidentisch zum reviewten Kandidaten; `missing_labels`/`missing_protected_content`/`new_duplicate_labels` jeweils `{}`, Reading-Tests 18/18, keine undefinierten Referenzen/Zitate oder fatalen LaTeX-Fehler. Overfull 79 in Baseline und Kandidat; kein neuer Typ, nur dieselbe 8,72697pt-Stelle zeilenverschoben. `full_monolith_reading.py check` bleibt am bereits auf unverändertem main reproduzierten Befund `Coverage gap or overlap: parts/v470/00_preamble.tex` rot und wird nicht als erfolgreich ausgegeben. Der GitHub-PR-Workflow baut den modularen Active-Core nicht; der lokale Clean-Build ist der maßgebliche LaTeX-Nachweis. Ergänzend vor Commit: `release_check` 44 Dokumente/0 Fehler; Prediction-Register 56/56 OK; `wiki_release_sync --check` OK; Guard-Vergleich 0 neue Treffer (TeX 0/0, 62 bestehende Wiki-Treffer unverändert).
**01.01.2027, H724/v5-r238 Artikelkorrektur (dieser Branch):** Autor „Artikel + Preprint“; OP2-Haupttext in `paper/physics-standalone/sections/09-open.tex` und `paper/preprint-de/sections/08-tests.tex` sowie Physik-Ledger (`paper/physics-standalone/sections/A-ledger.tex`), Literatur und Änderungsanhänge korrigiert (D1 Sektorerhalt, D2 `A L₀²A−K`, Versatz ½, alte Closure-Kette nicht übernommen, OP2 offen). Forschungsstand, Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests und Offene-Probleme ergänzt. Active-Core/v470, Versionen, DOIs, Register und Seed-Liste unverändert. Zeilenenden zeilenendtreu. Unabhängiges Gegenlesen ohne blockierende Befunde; dessen Ledger-Reststelle korrigiert. Builds in sauberen Kopien: Physik 135 Seiten, Preprint 202 Seiten, je drei pdfLaTeX-Läufe, keine undefinierten Referenzen/Zitate und keine Overfull-Meldungen in den finalen Logs; PNG-Sichtprüfung der OP2-, Ledger- und Änderungsseiten ohne Befund. `release_check` 44/0, Register-Tests 56/56, `wiki_release_sync --check` grün.
**31.12.2026, Wiki-Nachzug nach der Veröffentlichung v5.18.0 (dieser Branch):** Baseline-Zeilen und Release-Hinweise auf v5.18.0-veröffentlicht gestellt in _Footer, English, Document-guide, Gesamtbild, Forschungsstand und Content-overview; Home, Versionen-und-Quellen und Hinweise-fuer-LLMs wurden im Vermerke-PR #1172 aktualisiert; Offene-Probleme, Forschungslinie, Vorhersagen-und-Tests und Pruefbare-Vorhersagen wurden mit den Layer-PRs #1108–#1164 laufend gepflegt.
**31.12.2026, DOI-Stempel v5.18.0 (prep, dieser Branch):** Reservierte Version-DOI 10.5281/zenodo.25817907 (Entwurf 25817907, Reservierungslauf 52874430952) in _Footer, English, Home, Gesamtbild, Versionen-und-Quellen, Forschungsstand und Content-overview eingetragen (zuvor pending-Angabe); die Veröffentlichungs-Vermerke (Status, DOIs, Record-Links, Artikel-Versionen) folgen erst nach der Veröffentlichung.

**30.12.2026, Release-Vorbereitung v5.18.0 (prep, dieser Branch):** Baseline-Zeilen und Release-Hinweise auf v5.18.0-in-Vorbereitung gestellt in _Footer, Home, Gesamtbild, Dokumentfuehrer, Document-guide, English, Versionen-und-Quellen, Forschungsstand, Content-overview und Hinweise-fuer-LLMs (Version-DOI pending Zenodo reservation (v5.17.0: 10.5281/zenodo.25666594)); die Veröffentlichungs-Vermerke (Status „veröffentlicht", DOIs, Record-Links, Artikel-Versionen) folgen erst nach der Veröffentlichung in einem eigenen Schritt.

**28.12.2026, v5-r207 (H692, OP1 #10 Restdefekt-Graph) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r207/H692 ergaenzt (traegt: 7 load-bearing set-Items dokumentiert; OP1 lokal geschlossen (v5-r184)/global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**28.12.2026, v5-r206 (H691, OP3 #131 Biegung+H102) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r206/H691 ergaenzt (traegt teilweise: Dictionary 0 Treffer, H102 interim z = 2,28; OP3 offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**28.12.2026, v5-r205 (H690, OP4 #11 H9-Kombi) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r205/H690 ergaenzt (traegt teilweise: H9 z_comb = 0,917 verträglich/nicht entscheidbar, cot θ_W widerlegt; OP4 offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**28.12.2026, v5-r204 (H689, OP2 #189/OP1 #10 D3-Rest-Scan) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r204/H689 ergaenzt (traegt teilweise: ½+Rest=β_sym widerlegt, Inventur = v5-r184; OP2/OP1 offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r203 (H688, C6/T2 #14 Obstruktions-Audit) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r203/H688 ergaenzt (traegt: Obstruktion dokumentiert, 0 unbelegte Schliessungsbehauptungen, 0 Witness-Zeilen; C6/T2 offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r202 (H687, OP5 #12 Nullregister-Audit) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r202/H687 ergaenzt (traegt: Nullregister = deklarierte Annahmen, 0 Register-Zeilen, 0 Belege; OP5 offen, lokal geschlossen in der Grammatik — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r201 (H686, OP4 #11 Mixing gegen OP1-Kette) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r201/H686 ergaenzt (traegt teilweise: H9 vertraeglich 0,79sigma nicht entschieden, H46 unentschieden, cot thW = gamma_L bei z = 201 widerlegt; OP4 offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r200 (H685, OP3 #131 Biegung/Koide-Dictionary) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r200/H685 ergaenzt (widerlegt: |d| = 3,498e-5, 0 Dictionary-Treffer; OP3 offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r199 (H684, OP2 #189 D3-Bruecke Spektralversatz/Zaehl-Bit) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r199/H684 ergaenzt (traegt teilweise: 0 Ketten-Treffer, Versatz 1/2 = Bit j0=1/2 gezwungen; OP2 offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r198 (H683, OP1 Zwang der Zaehlregel — fehlender Link global) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r198/H683 ergaenzt (traegt: Casimir-Flaeche, Gewicht 2, Bit j=1/2 eindeutig; OP1 lokal geschlossen (v5-r184), Kette vollstaendig — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r197 (H682, OP1 Robustheit der H680-Kette beta_pair = beta_sym) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r197/H682 ergaenzt (traegt: NJ-Limes 2,55e-11, delta* 1,21e-7/4,75e-7; OP1 lokal geschlossen (v5-r184) — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r196 (H681, OP1 gemeinsames Massen-chi2-Optimum, Kandidat 3 von 3) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r196/H681 ergaenzt (widerlegt: beta* = 0,5492775, |d| = 1,28e-4, Delta chi2 = 4,34; OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r195 (H680, OP1 beta_sym = Zaehlwert beta_pair auf volle Praezision, Kandidat 2 von 3) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r195/H680 ergaenzt (traegt: |beta_pair - beta_sym_voll| = 2,55e-11, Kette gamma_L auf 9,4e-12; OP1 lokal geschlossen (v5-r184), globale Kette dokumentiert — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r194 (H679, OP1 Kaskaden-Attraktor 2D gamma_L-/eta_M-Lesart, Kandidat 1 von 3) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r194/H679 ergaenzt (widerlegt: 0 Treffer an ausgezeichnetem (theta,alpha), 2D-Min 6,1e-8 an nicht ausgezeichnetem Winkel; OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r193 (H678, OP1 phasenverschobener Wurzel-Ueberlapp im m_tau-Korridor, Autor-Idee) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r193/H678 ergaenzt (widerlegt: 0 Treffer bei 5e-8, naechster Abstand 1,76e-5 an der Korridor-Kante; r*(2/3/4) ausserhalb; OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` gruen.

**27.12.2026, v5-r192 (H677, OP1 m_tau-Korridor-Scan registerweit, Kandidat 3) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r192/H677 ergänzt (widerlegt: 0 von 83 Register-Werten im m_τ-Korridor, 0 derived; darin nur ln3/2/Fixpunkt/2^(1−γ_L); OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r191 (H676, OP2 D_- Selbstadjungiertheit + Spektralauslesung, Kandidat 2) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r191/H676 ergänzt (trägt teilweise: D₋ unabhängig selbstadjungiert bestätigt, aber 0 Spektral-Treffer auf nonzero Register-Werte bei 5e-8; OP2/OP1 offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r190 (H675, OP1 m_W-Korridor, Kandidat 2) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r190/H675 ergänzt (trägt teilweise: β_sym m_W-optimal z_W=−0,13 aber z_τ=+2,27σ; Schnitt m_W∩m_τ enthält nur ln3/2/Fixpunkt/2^(1−γ_L); OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r189 (H674, OP1 gewichtete H666-Bedingung, Kandidat 1) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r189/H674 ergänzt (widerlegt: 0 Treffer innerhalb ±5e-8, nächster β(k*) mit |d|=8,78e-2; min|k*−n|=0,0563 generisch; OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet; „wall-chain“ wegen Guard-Linter durch „Wandkette-Leiter“ ersetzt). Zeilenenden zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r188 (H673, OP1 Z3 vs gamma_W/6, Kandidat 1) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r188/H673 ergänzt (trägt teilweise: d_W = 1,2274σ ≤ 3 numerisch, aber γ_W nicht registriert + Zählgleichung verletzt um 4,72e-4; OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r187 (H672, OP1 Hopf-Kette vs beta_sym, Kandidat 3) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r187/H672 ergänzt (widerlegt: 0 Treffer von 84 Generatoren innerhalb ±5e-8, nächster √((15/8−1)/(15/8+1)) mit |d|=2,272e-3; OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r186 (H671, OP1 Kaskaden-Attraktor vs beta_sym, Kandidat 2) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r186/H671 ergänzt (widerlegt: 0 Treffer innerhalb ±5e-8 an ausgezeichneten Winkeln, nächster artanh(½) mit |d|=9,946e-5; OP1 lokal geschlossen, global offen — Guard-Formulierung beachtet); frame-werkzeug-matrix.md/.json um die Zeile „Kaskaden-Attraktor“ (offen) ergänzt. Zeilenenden zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r185 (H670, OP1 Phi_e-gamma_M-Bindung) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r185/H670 ergänzt (Bindung nicht getragen, d = 7,1785σ > 3σ; Ersatz-Scan 0 Treffer; P8 bleibt gesetzt, Z3 Messzahl; OP1 lokal geschlossen im erklärten Rahmen, global offen — Guard-Formulierung beachtet). Zeilenenden zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r184 (H669, OP1 Restdefekt-Inventur / lokale Schliessung im erklaerten Rahmen) (v5.17.0, dieser Branch):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um v5-r184/H669 ergänzt (OP1 lokal geschlossen im r59-Sinne im erklaerten Rahmen, global offen — Guard-Formulierung beachtet). CRLF zeilenendtreu. `wiki_release_sync --check` grün.

**27.12.2026, v5-r183 (H668, OP1, Zaehlregeln unter H666-Bedingung) (PR #1110):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um den Eintrag v5-r183/H668 ergänzt (alle Zählregeln generisch wie H666; β_pair stimmt mit β_sym nur bis zur Register-Rundung, kein exakter Zählwert; OP1 bleibt offen). Zeilenenden (CRLF) zeilenendtreu angefügt. Wiki-Pflege-Prüfung: `wiki_release_sync --check` grün.

**26.12.2026, v5-r182 (H667, OP1) + Issue-Sync-Korrektur (PR #1108/#1109):** Forschungsstand, Forschungslinie, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt, Offene-Probleme und Content-overview (EN) um den Eintrag v5-r182/H667 ergänzt (H666-Abschlussbedingung auf der OP1-Ring-Zählgleichung: verträglich, kein exaktes Nullwerden, k=4 nicht selektiert; OP1 bleibt offen). issue_sync: `--check` aus `docs-check.yml` entfernt (auf Research-PRs ist das Wiki um die neue Runde voraus und würde rot), dafür verifiziert `issue-sync.yml` nach dem automatischen `--apply` auf main per `--check`. Menüe-Eintrag angepasst. Baseline in `issue_sync.py`: feste Schwelle v5-r181 (Automation ab v5-r182), pro Issue das eigene zuletzt kommentierte — Korrektur in PR #1109, nachdem die global-baseline #10 bei v5-r182 durchrutschen ließ (#10 nachkommentiert).

**26.12.2026, Wiki-Abgleich automatisiert (v5.17.0, PR #1106):** `tools/wiki_release_sync.py` prüft ab sofort in CI (`docs-check.yml` bei jedem PR/Push) und als Gate vor jedem Zenodo-Schritt (`zenodo_release.yml`, `paper-release.yml`), dass das gesamte Wiki auf dem Release-Stand v5.17.0 ist: Baseline-/Kopfzeilen auf v5.17.0 und DOI, Release-Blöcke in Forschungsstand/Content-overview, Wiki-Pflege-Eintrag, Sidebar-Vollständigkeit, alle Wiki- und Repo-Links, Guard-Regel (kein OP/C als geschlossen). `--apply` aktualisiert die mechanischen Felder und trägt den Pflege-Eintrag ein. Version kommt aus `qam/editions/v5_release.json`. Menüe-Eintrag in `notes/MENUE.md` ergänzt.

**26.12.2026, OP5-Themenseiten mit Stand-Hinweis (PR #1105):** OP5-Dipoltransport und Parallele-Rechnungen (beide Stand November 2026, OP5-Vergleichsmodell) tragen oben einen Stand-Hinweis vom 26.12.2026: Verweis auf Offene-Probleme/Forschungsstand, Sperre im Sondenlauf für fast alle Starts (Ausnahmen Satz-4/7-Familien, Maß null, v5-r180), C5-Schwellenfrage im Sondenmodell beantwortet (v5-r181), OP5 bleibt offen — kein OP als geschlossen dargestellt (Guard-Regel). Keine inhaltlichen Änderungen an den Erkundungen. Links gegen `ls wiki` geprüft; release_check grün.

**26.12.2026, Home/Leseweg/Begriffe nachgezogen (PR #1104):** Home — Linkliste um QAM-Seite und Pruefbare-Vorhersagen ergänzt, Veröffentlichungs-Link von v4.9.0 auf v5.17.0 (Record 25666594) umgestellt (v4.9.0 bleibt als ältere Veröffentlichung verlinkt). Leseweg — veröffentlichte Fassung jetzt v5.17.0 (Release-Verzeichnis + Zenodo 25666594), laufende Forschung auf Forschungsstand bis v5-r181 umgestellt, Werkzeuge-Abschnitt verlinkt die QAM-Seite mit den Beispielprogrammen. Begriffe — Abschnitt MML 2 ergänzt (RUN_PROGRAM/RUN_HCOP, same_class/QClEq, Rezept-Codegen, Verweis auf Beispielprogramme auf QAM-Seite, Guard-Vermerk). Links gegen `ls wiki`, Tag v5.17.0 und `release/v5.17.0/` geprüft; release_check grün.

**26.12.2026, EN/DE-Abgleich der Leitseiten (PR #1103):** Dokumentfuehrer (DE-Master) trug noch „Veröffentlichung: v4.9.0; Forschung: 4.10.0-draft“ — aktualisiert auf v5.17.0 (26.12.2026, DOI 25666594 + drei Artikel) und Forschung main nach v5.17.0 bis v5-r181. Document-guide (EN) zum Paritätsstand ergänzt (DOI, Artikel, Runden bis v5-r181). Prüfung: Inhalt ↔ Content-overview strukturell synchron (je 12 Abschnitte, letzte Einträge v5-r181), Beispiel-Koide ↔ Worked-example synchron, English.md bereits auf v5.17.0. Keine inhaltlichen Änderungen.

**26.12.2026, Guard-Korrekturen, Sidebar und Stände (PR #1102):** Guard-Regel überall durchgesetzt — Home, Forschungsstand (v5-r180/v5-r181), Forschungslinie (v5-r181), Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Offene-Probleme (H665/H666-Einträge) und Content-overview (EN) stellen OP5/C5 nicht mehr als geschlossen/beantwortet dar, sondern: Sperre gilt im Sondenlauf für fast alle Starts (Ausnahmen Maß null, v5-r180), C5-Schwellenfrage im Sondenmodell beantwortet, OP5/C5 bleiben offen. `_Sidebar.md`: OP5-Dipoltransport ergänzt (fehlte). Hinweise-fuer-LLMs: Stand-Absatz v5.17.0 (Runden v5-r136–v5-r181) oben eingefügt, veraltetes „(aktuelle Baseline)“ bei v5.14.0 entfernt. Links gegen `ls wiki` geprüft; release_check grün.

**26.12.2026, Beispielprogramme in QAM/MMA/MML 2 (PR #1101):** QAM.md um neuen Abschnitt „Beispielprogramme in QAM, MMA und MML 2" nach dem MML-2-Abschnitt ergänzt: sechs kurze geprüfte Beispiele aus `qam/lang/examples/` (ok_frames, ok_zf, z3_copies, mw_counting_errors, run/steer, run/hcop_words) mit vollständigem Code, Links auf die Repo-Dateien, Verweis auf die `bad_*.mml2`-Fehlerfälle und die Codegen-Gegenproben (z6_branch, z3_recipes, hs_tower); DE + EN; Vermerk, dass die Beispiele Buchführung sind und kein OP schließen (OP1–OP5, C5, C6/T2 bleiben offen). Keine neue Seite, daher `_Sidebar.md` unverändert; Links gegen `ls wiki` und `ls qam/lang/examples` geprüft.

**26.12.2026, Veröffentlichung v5.17.0 + Artikel 0.16.0/1.13.0/1.10.0 und Runden v5-r177–v5-r181 (PRs #1093, #1099 + dieser Branch):** _Footer, English.md, Document-guide.md, Gesamtbild (Baseline-Zeilen auf v5.17.0, DOI 25666594); Offene-Probleme (Einordnung zu H665/H666: Sperre fast überall, Ausnahmen Maß null — OP5 und C5 bleiben offen, kein OP als geschlossen dargestellt); Forschungsstand (Veröffentlichungshinweis oben); Versionen-und-Quellen (Kopfzeile mit allen vier Werken und DOIs, Release-Block); Home, Hinweise-fuer-LLMs (Kopfzeilen); Pruefbare-Vorhersagen, Vorhersagen-und-Tests (Register-Zeile v5.17.0); Content-overview (EN-Release-Eintrag). Links geprüft gegen `ls wiki`.
26.12.2026, Companion-Runde v5-r176 (H661, Guard von H654): Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP5) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, QAM-Hashes auf SHA-512:** QAM ergänzt: neue Akten mit SHA-512 (Kopfzeile `% hash sha512`), MD5-Altbestand bleibt gültig, Übergang mit `qamhash.py migrate` und geprüften `% legacy md5`-Zeilen; keine inhaltliche Änderung an Tests oder Runden.

**02.12.2026, Darstellungsfehler und Stände:** Ganzes Wiki auf GitHub-Darstellung geprüft. Vorhersagen-und-Tests: Betragsstriche in Tabellenzellen maskiert (`\|`, in Formeln `\lvert`/`\rvert`), die zerfielen sonst in zusätzliche Spalten; die 41 Zeilen mit einer vierten Ordner-Spalte in einer dreispaltigen Tabelle tragen den Ordner jetzt in der Ergebnisspalte (GitHub verwarf die vierte Zelle). Formeln: `{\rm …}` durch `\mathrm{…}` und `\thinspace` durch `\,` ersetzt, Matrix mit Zeilenumbruch und Mengenklammern `\{…\}` in die robuste Schreibweise mit Backticks gesetzt. Stände auf v5.9.0 gezogen: Home, English, Gesamtbild (Kopfzeile), Versionen-und-Quellen (Tabelle), Hinweise-fuer-LLMs, Fußzeile. Im Repository-README `\operatorname` (von GitHub abgelehnt) ersetzt, die Planck-Formel als Mathe-Block gesetzt und die Release-Angaben von v5.5.0 auf v5.9.0 gezogen. Kein Inhalt geändert.

**30.11.2026, Erkundung zur Vakuumausrichtung (OP1/OP4):** Forschungsstand und Offene-Probleme fassen den kalibrierten Zweifamilienansatz, die Feldzuordnung und den Skalenlauf mit endlichem Seesaw-Matching zusammen. OP1 und OP4 bleiben offen. Das Vorhersageregister ist unverändert.

**30.11.2026, Test H303 (Hopf-Lücke als Drehung in der Tiefe):** Forschungsstand, Offene-Probleme (OP1) und Vorhersagen-und-Tests ergänzt: trägt teilweise, a² = (j + ½)² − ¼ als Abfallrate eines Feldes mit Phasendrehung längs der Tiefe, keine Zahl ohne neue Setzung. Register unverändert.

**30.11.2026, Test H302 (Zahlentreffer m_H = √γ_L · m_Z):** Forschungsstand, Offene-Probleme (OP1) und Vorhersagen-und-Tests ergänzt: widerlegt, kein Grund für die Urrelation im Bestand, am Maßstab M_Z 119,58 GeV, Relation gilt nur bei 158,9 GeV. Register unverändert.

**30.11.2026, Test H301 (Higgs-Vakuum als Ablesung eines Fundamentalfelds):** Forschungsstand, Offene-Probleme (OP1) und Vorhersagen-und-Tests ergänzt: widerlegt als Quelle der Zahlen, keine Higgs-Zahl ohne neue Eingabe, keine zweite Übersetzung; als Lesart das negative Massenquadrat als Ablesung eines rotierenden Feldes. Register unverändert.

**30.11.2026, v5.8.0 um Runde r86 erweitert:** Forschungsstand (Block r86), Versionen-und-Quellen und Pruefbare-Vorhersagen (Nachtrag r86.14) ergänzt; Preprint, OOTF und QAM-Paper auf r86.

**30.11.2026, Vorbereitung v5.8.0 (Runde r85, Register v5.8.0):** Forschungsstand, Versionen-und-Quellen und Pruefbare-Vorhersagen ergänzt: Register v5.8.0 übernimmt alle Zeilen unverändert; Companion v5.8.0, Preprint 0.7.0, OOTF 1.4.0 und QAM-Paper 1.1.0 vorbereitet, nicht veröffentlicht.

**30.11.2026, Test H300 (zwei Bilder der Generationen zusammengeführt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise, eine Bahn unter τ, Massen-Operator aus τ, keine Auswahl der Lage, Register unverändert.

**30.11.2026, Companion-Runde v4.10.0-r84 (Lage der Generationen, H298 bis H300):** Forschungsstand, Offene-Probleme, Versionen-und-Quellen und Pruefbare-Vorhersagen ergänzt: Strang angehalten, Lage bleibt gesetzt, Register unverändert, keine Veröffentlichung.

**30.11.2026, Test H299 (Paritäts-Forderung gegen Massen-Lesart und N̂):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise, Forderung trägt als Symmetrie nicht, Lesart aus H298 berichtigt, Register unverändert.

**29.11.2026, Test H298 (Grund für die Lage der Generationen):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise, Orthogonalität folgt aus der Prüfgleichung, Lage gleichwertig zu Einzel-Paritäten, Register unverändert.

**29.11.2026, Test H297 und Companion-Runde v4.10.0-r83 (Achse der Frames als Konvention):** Forschungsstand, Offene-Probleme, Vorhersagen-und-Tests, Versionen-und-Quellen und Pruefbare-Vorhersagen ergänzt: trägt teilweise, Umsetzung V1 (Wahl des Autors), Register unverändert, keine Veröffentlichung.

**29.11.2026, Test H296 (Frames als elektrisch bzw. magnetisch dominante Felder):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise, Register unverändert, Achsenfrage aus r70 offen.

**29.11.2026, Companion-Runde v4.10.0-r82 (H281 bis H295):** Forschungsstand, Versionen-und-Quellen und Pruefbare-Vorhersagen ergänzt: Stand festgehalten, Register unverändert, keine Veröffentlichung.

**29.11.2026, Test H295 (Lage der Generationen gegen H242/H265):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: verträglich, Lage bleibt Setzung.

**29.11.2026, Test H293 (Lage der Generationen, Vorzeichenbit):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise, SÂ bleibt Setzung.

**29.11.2026, Test H294 (Kern scharf, Richtungsphase gemischt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: widerlegt, φ bleibt Messzahl.

**29.11.2026, Test H292 (Kern um 45° gestreut, β_sym als Wahrscheinlichkeit):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: widerlegt, φ bleibt Messzahl.

**29.11.2026, Erkundung H291 (Vierer-Summen, messbare Phasen):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: Vermutung widerlegt, Messbarkeits-Satz, φ bleibt Messzahl.

**29.11.2026, Test H290 (Kopien als reelle Formen von ℂ⁷, Versatz φ):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise, φ bleibt Messzahl.

**29.11.2026, Erkundung H289 (Leck-Scherung im Turm):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, MCP-Werkzeuge für Register, Secure Boot und Frame-Abbildungen:** QAM und Hinweise-fuer-LLMs ergänzt; QAM-Paper (nächste Fassung) vorgemerkt.

**29.11.2026, Erkundung H274 (Eindeutigkeit von J, Schur-Komplement) und Setzung SÂ (Vorzeichenbit, Entscheidung des Autors):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: H274 trägt teilweise; Â = +1 als benannte Setzung.

**29.11.2026, Test H273 (auseinanderdriftende Sektoren):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt.

**29.11.2026, Test H272 (Vorzeichenbit, Spiegel und Kopienprodukt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Test H269 (eine Drehung):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: widerlegt nach Vorab.

**29.11.2026, Test H268 (Bit noch einmal gesucht):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: widerlegt nach Vorab.

**29.11.2026, Test H267 (Hand aus der Feldgleichung):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Test H266 (Händigkeitsregel) und Bilanz H263–H265:** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Test H265 (Kopie = Generation, Vorzeichenbit):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Erkundung H264 (Wörterbuch aus den G₂-Kopien):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**29.11.2026, Test H263 (Kopie↔Kante-Wörterbuch):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Erkundung H262 und Bilanz H254–H262 (Vorzeichen, Zuordnung):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**29.11.2026, Test H261 (Stärke aus dem Anteil der Kopien):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt.

**29.11.2026, Tests H259 und H260 (Zuordnung aus Chiralität, Kraftkopplung):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: widerlegt bzw. trägt teilweise.

**29.11.2026, Test H258 (Kopien-Amplituden als Freiheitsgrad):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Test H257 (Diagnose, warum die Werte nicht schließen):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Test H256 (Vorzeichen aus Stabilität):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Test H255 (Faktor 2/3, Vorzeichenbit, Bilanz):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**29.11.2026, Test H254 (K₂-Term am Spinorfeld):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise (K₂ im Wortlaut widerlegt).

**29.11.2026, Test H253 (Wirkung, Kommutator-Kopplung):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: widerlegt.

**29.11.2026, Test H252 (Stärke-Regel):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise (grob).

**29.11.2026, Bilanz der Setzungen (Lepton, Mischung, Feldgleichung):** Forschungsstand ergänzt; Abgleich mit Secure-Boot-Kern v1.

**29.11.2026, Test H251 (Chiralität der Feldgleichung und θ₁₂-Vorzeichen):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**28.11.2026, Test H250 (Orientierung der θ₁₂-Richtung):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: widerlegt; Spinor-Lesart der Majorana-Phase ausgeschlossen.

**28.11.2026, Test H249 (Mischung im Spinorbild):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**28.11.2026, Test H247 (Spin-Lift der Feldgleichung auf dem Kopien-Kreis):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise; φ bleibt Messzahl.

**28.11.2026, Test H246 (θ₁₂ mit der ℤ₃-Regel):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise, Korrektur zu H208.

**28.11.2026, Companion-Runde v4.10.0-r76:** Forschungsstand, Pruefbare-Vorhersagen, Hinweise-fuer-LLMs und Versionen-und-Quellen ergänzt: Zweigvorzeichen als Folge geführt, Register-Nachzug.

**28.11.2026, Entscheidung zu H245:** Forschungsstand ergänzt: Zweigvorzeichen wird als Folge der Gültigkeitsbedingungen geführt (Autor, 22:37).

**28.11.2026, Test H245 (ℤ₆ und Zweigvorzeichen):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt.

**28.11.2026, Test H244 (Belegung aus der Kopien-Regel):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**28.11.2026, Test H243 (ℤ₃-Ladung an der Mischung):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt: trägt teilweise.

**28.11.2026, Erkundung k459 (φ als ℤ₃-Brechung):** Forschungsstand und Offene-Probleme ergänzt: nein, φ-Ruheregel bleibt.

**28.11.2026, Test H242 (alte Kernel-Definition und Kopien):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: trägt, nicht blind.

**28.11.2026, Test H241 (Kopien als XOR):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: Block nicht in Kopie; XOR trägt (nicht blind); Produktregel nachträglich.

**28.11.2026, Test H240 (zwei RAIDZ2 anders verschaltet):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: trägt teilweise, mit Korrektur zu H239.

**28.11.2026, Tests H238 (Leck-Energie auf dem Kreis) und H239 (zweimal RAIDZ2):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: H238 trägt, H239 trägt teilweise (nur Kapazität).

**28.11.2026, Test H237 (stabile Bereiche in den Sedenionen):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: trägt.

**28.11.2026, Erkundung k452 (höhere HS-Stufen als Wände, Abbruch über die Feldgleichung):** Forschungsstand ergänzt.

**28.11.2026, Test H236 (Doppelzählung q-Fit/φ):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: trägt, kein Urteil kippt.

**28.11.2026, Test H235 (Casimir-Verdrehung):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: widerlegt.

**28.11.2026, Erkundung k449 (inneres und äußeres Feld, HS(−1) bis HS(1)):** Forschungsstand ergänzt (Anschauung, nicht blind).

**28.11.2026, Test H234 (gemeinsame Feinstufe):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: widerlegt.

**28.11.2026, neue Seite Prüfbare-Vorhersagen:** Übersicht der offenen Vorhersagen nach Experimenten (Auftrag des Autors, 15:12); Sidebar und Vorhersagen-und-Tests verlinkt.

**28.11.2026, Test H233 (Einrastung, F18):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: widerlegt.

**28.11.2026, Test H232 (Rückwärtssuche nach dem Brecher):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: widerlegt.

**28.11.2026, Test H231 (Expansion als Uhr):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: widerlegt.

**28.11.2026, Test H230 (Symmetriepunkt im Materie-Frame):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: widerlegt, abgehakt.

**28.11.2026, Test H229 (J bei Ordnung 6 gelockert):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: für φ widerlegt.

**28.11.2026, Test H228 (φ als Asymptote):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: widerlegt.

**28.11.2026, Runde v4.10.0-r73 (Lepton-Versatz, Bilanz):** Forschungsstand, Gesamtbild, Inhalt, Content-overview und Hinweise-fuer-LLMs ergänzt: H213–H227 als Runde festgehalten.

**28.11.2026, Test H227 (Leptonenmassen-Bilanz):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: trägt teilweise, Σm = 59,3 meV festgeschrieben.

**28.11.2026, Test H226 (tauschbrechender Term):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: widerlegt.

**28.11.2026, Test H225 (φ als Modulus):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: Modulus-Minimum bei π/8, widerlegt.

**28.11.2026, Test H224 (φ als Wigner-Drehung):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: kein strenger Treffer; Vorzeichen des Zweigwahl-Terms nun Setzung des Autors.

**28.11.2026, Test H223 (Elternterm für das Vorzeichen):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: kein natürlicher Elternterm bindet das Vorzeichen unter J; widerlegt.

**28.11.2026, Erkundung k436 (Vorzeichen des Zweigwahl-Terms):** Forschungsstand und Offene-Probleme ergänzt: weder J noch Stabilität legen das Vorzeichen fest; N² unter J verboten.

**28.11.2026, Test H222 (skalenfreie Zweigwahl):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: das Vorzeichen von cos 3δ (Determinante der Wurzelmatrix) wählt in beiden Lepton-Sektoren den Zweig der Daten, verworfener neutraler Zweig 51σ; trägt, Vorzeichen gesetzt.

**28.11.2026, Test H221 (Skala oder skalenfrei, neutraler Sektor als Trennprobe):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: mit gleichen Koeffizienten in beiden Sektoren scheitern Konjugationsterm (23σ) und Ordnung 6 mit Skala (9σ); eine gemeinsame Drehung von χ gibt gleiche Versätze exakt; spricht für skalenfrei; trägt teilweise.

**28.11.2026, Test H220 (Endzahlen-Suche mit strukturellen Bausteinen):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt. Bei passender Dichte gibt es keinen Treffer; alle Formeln sind angepasst.

**28.11.2026, Test H219 (Endzahlen-Suche):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme (OP1) ergänzt. Die Bausteine des Rahmens treffen die Zielzahlen nicht besser als der Zufall; alle Treffer sind angepasst.

**28.11.2026, Tests H216–H218 (Folgetests zum Stabilitätstest):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme (OP1) ergänzt. Umkehrschleifen sind formal teilweise auffällig, das liegt nur am bekannten E-Fixpunkt. Die Flächenvarianten sind nicht trennscharf (j + ½ als geschlossene Form bevorzugt). Für χ und Λ ist keine Schleife herleitbar.

**28.11.2026, Test H215 (Stabilitätstest β_sym, Rückwärtssuche):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme (OP1) ergänzt. Keine einfache Schleife des Rahmens zieht β_sym an; χ und Λ haben keinen Zielwert.

**27.11.2026, Test H214 (Massenschema):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: Polmassen sind das Schema des Rahmens (nur dort K = ⅔); M_Z-Lesart aus H213c unzulässig; kein zulässiges Schema schließt den 1,78σ-Abstand; R schemafest; trägt.

**27.11.2026, Test H213 (Versatz-Abstand Neutrino/Lepton):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: der in H207 genannte 4,2σ-Abstand zwischen x_ν (aus R) und x_lepton war ein Nenner-Fehler (0,00091 statt σ(x_ν) = 0,00213); richtig 1,78σ, mit M_Z-Massen 1,22σ; trägt. Die H207-Einträge bleiben stehen, die Korrektur steht im H213-Eintrag.

**27.11.2026, Runde v4.10.0-r72 (Riemann ruhend):** Redaktionelle Companion-Runde: Riemann-Nicht-Anspruch einmal als ruhende Notiz (r72.1), Guard $W_\gamma^{\mathrm{glob}}$ heißt „no global photon-clock theorem“ (r72.2), Schlussformel ohne RH, auch in früheren Runden (193 Stellen, ausdrückliche Ausnahme von append-only auf Entscheidung des Autors, r72.4). Content-overview, Inhalt, Hinweise für LLMs nachgezogen.

**27.11.2026, Runde v4.10.0-r71 (Friedman-Koinzidenzindex):** Companion-Schicht `v4100-post-release-layers.tex` ergänzt: der „Friedman coincidence scan" als statistische Ergänzung zum Kasiski-Abstandsscan auf dem Persistenz-Strom Σ_pers (Koinzidenzindex IC, Spalten-IC-Kamm → fundamentale Periode; rein diagnostisch, dem Admissibility-Kriterium untergeordnet wie Kasiski). Rechen-Kontrolle in zwei Werkzeugen (Python k419 + Wolfram k419b): an einem Strom mit versteckter Periode 7 finden Kasiski (dominanter Teiler 7) und Friedman (IC-Kamm bei 7/14/21) beide die Periode; global IC 0,31357, Spalten-IC(7) 0,73374, Python und Wolfram einig. Keine Guard-Freigabe; kein OP berührt. Reader-Wiki unverändert (interne Methodenschicht).

**27.11.2026, Test H208 (Mischung, θ₁₂/TM1-Problem):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: die feste Spalte v₀=(1,0,1)/√2 ist exakt Eigenvektor von N̂ für jedes b,c (Wolfram, λ=1+c), |U_e1|²=⅔ ⇒ sin²θ₁₂=0,318 (TM1); nicht starr — erlaubter Zusatzterm S+d senkt bei Massen+maximaler CP auf 0,3155 (+1,9σ), nicht auf den Zentralwert; tiefer nur gegen maximale CP (massenerhaltender Boden 0,234 bei |sinδ|≈0,65 → 0,3155 bei |sinδ|≥0,8); neue testbare Korrelation θ₁₂↔|sinδ| (JUNO + DUNE/T2K). Teilweise nicht blind; Korrelation nachträglich.

**27.11.2026, Test H207 (Mischung, Stärke/H168):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: die H168-Mischungs-Spannung (H176: 5,7σ) war ein Artefakt der angepassten Richtung; mit K₂ fällt sie auf 1,5σ, reiner H168-Versatz x=x_lepton gibt θ₁₃/θ₂₃/δ null-parametrig ~1,5σ, nur θ₁₂ +2,5σ (TM1); Rest-Spannung verschoben auf Neutrino-R- vs Lepton-Versatz (4,2σ).

**27.11.2026, Test H206 (Mischung, Winkel in der Ebene ⊥ v₀):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: in der Ebene ⊥ v₀ ist K₂ die eindeutige massenerhaltende Richtung (zirkulante Eigenbasis: diag(K₂)={0,0,0}, diag(K₁)={0,−1/√3,+1/√3}≠0, Wolfram exakt); θ₁₃-Richtung vollständig strukturell, Vorhersage nahezu maximales θ₂₃/CP, aber sin²θ₁₂ zu hoch (TM1); Bilanz gezogen (offen: Stärke/H168 + θ₁₂).

**27.11.2026, Test H205 (Mischung, Drehwinkel-Richtung):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: die θ₁₃-Korrekturrichtung im Ladungssektor ist exakt und strukturell erzwungen — v₀=(1,0,1)/√2 ist Eigenvektor der neutralen Form für jedes b,c; Ladungs-Generatoren K₁,K₂ exakt ⊥ v₀ (span = Ebene ⊥ v₀), (K₁+K₂)/√2 45°-halbierend; Richtungsklasse hergeleitet, Stärke/Vorzeichen frei, Daten verlangen die Richtung nach H175 nicht (numpy+Wolfram, teilweise nicht blind).

**27.11.2026, Test H204 (Elter-F4-Darstellung, nach H203):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: die Ladungs-kovariante l_k²-Operatoralgebra auf dem Farbblock ist exakt 2-dim ({1, iL_U}, (iL_U)²=1), zwei minimale Idempotente P_up/P_dn; einzelne Darstellung erzwingt D/B nur diskret {0,+1,−1,∞}, Datenwert 1,0085 liegt 8,5σ vom nächsten; B (Grad 5) und D (Grad 4) in verschiedenen F₄-Graden → keine einzelne Irrep trägt beide → nein (bestätigt H202, teilweise nicht blind).

**27.11.2026, Test H203 (Lepton-Kopplung, nach H202):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: stationäres (lepton-bindendes) F₄-Potential macht Quarks masselos (H184-Regel, Wolfram exakt); 7 Kopplungsrichtungen ändern die Quark-Frequenzen, lassen den farblosen Lepton-Sektor unberührt → Lepton-Sektor blind gegen die Quark-Kopplungen; nein.

**27.11.2026, Test H202 (ist der 0,9-%-Rest frei, nach H201):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: Abbildung Kopplungen→(A,B,C,D) Rang 4, jede ≤3-Basis verworfen (χ² 8312 vs 7,91) → D/B frei, ~0,9-%-Rest ist Eingabewert. Schließt den chiralen Strang ab; Weggabelung an den Autor.

**27.11.2026, Test H201 (Grad-Selektion der chiralen Quintik, nach H200):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: keine Grad-Ordnung — B (gerades l_k²) Grad 5, D (ungerades l_k²) Grad 4; saubere Grad-Selektion (C=0, D=B) χ² 11206 verworfen (C 91σ ≠ 0). D≈B gradübergreifend; nein.

**27.11.2026, Test H200 (chirale/holomorphe Feldgleichung, nach H198/H199):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: global holomorph verworfen (Down masselos), strikt D=B (gradselektiv) bei ~9σ verworfen (χ² 320,7 vs 7,91; D/B=1,0085) — Chiralität dominant, approximativ, gradselektiv; teilweise.

**27.11.2026, Tests H198/H199 (beide Richtungen nach H197):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme ergänzt: 1a (H198) P_up = ½(1+i·L_U) exakt = Chiralität der Ladungs-U(1), „Down linear" = Massen-Quintik holomorph (teilweise); 1b (H199) D/B läuft nur 0,4 % über 17 Dekaden, kein Laufeffekt (nein), stützt 1a.

**27.11.2026, Test H197 (erzwingt eine Symmetrie D = B?):** Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme um den Befund „nein" ergänzt: B (gerade) braucht Grad 5, D (ungerade) existiert bei Grad 4 ⇒ D/B frei; nur Q₀−½ ist J-ausgezeichnet, D=B = P_up ist nicht J-kovariant; Daten verlangen D/B = 1,009 ± 0,001, symmetrienahe Werte bei Δχ² ≈ 6·10⁴. „Down linear" ist eine empirische Auswahlregel, die der Rahmen nicht erzeugt.

**26.11.2026, Runde r69 (Namenskonvention):** Neue Namen der Frames und Lepton-Sektoren in Forschungsstand, Gesamtbild (Frame-Spickzettel, Zeitleiste), Inhalt, Content-overview, Begriffe, Hinweise für LLMs und Vorhersagen-und-Tests eingetragen. Ältere Einträge behalten die alten Namen.

**28.11.2026, Messung, Sprung und FPGA-Emulation:** Ausgewählte Messzweige, exakte Projektionskoeffizienten, Messbit, Schrittbudget für Rücksprünge und den ECP5-Netzlistenvergleich auf `QAM` ergänzt.

**28.11.2026, HDL-Backend für `RUN_QTAPE`:** Direkten MMA-Aufruf des Icarus-Controllers, Ausführungsspur, Quellhashes und Wiederholung mit demselben Backend auf `QAM` ergänzt.

**28.11.2026, Quantenbefehlsband:** Auf `QAM` den 64-Zellen-Controller, `RUN_QTAPE`, SQLite-Beleg und den HDL/MMA-Vergleich beschrieben.

**28.11.2026, QAM-Werkzeuge und Phasen-Guard:** Auf `QAM` die Rollen von LaTeX, Lean, MML/MMA, Qiskit, Wolfram und dem Coprozessor beschrieben. Den lokalen HDL-Status und die geplante Anbindung von Quantenbändern eingeordnet.

**22.11.2026, QAM-Streaming-Guard:** Zweischritt-Filter, Rückstauprüfung und am MMA-Vergleich gemessene Ausgabemenge eingetragen.

**22.11.2026, QAM-Kontextfilter:** Suche nach Beleg-IDs über MMA-Kontext, Frame und Status samt anschließendem Belegabruf beschrieben.

**22.11.2026, LLM-Kontext:** Verweis auf die aufgabenbezogene Quellenauswahl ergänzt und die historische Baseline in den LLM-Hinweisen gekennzeichnet.

**22.11.2026, Spinorband und zwei Umläufe:** Zweischritt-Wahl, Mehrdeutigkeit und MMA-/HDL-Vergleich ergänzt.

**22.11.2026, Spinorband:** Vernam-Vorarbeit, orientierte Oktant-Phase und Rückkehrregel eingeordnet.

**22.11.2026, OP3-Kompensator:** Native ungerade Auslese und reellen Rang-fünf-Vergleich ergänzt.

**22.11.2026, OP3-Photon-Eigenpunkt:** Bures-Vergleich, reeller Gram-Rang und Gegenproben zur Normalstabilität eingetragen.

**22.11.2026, OP3-Farbauslese:** H113 mit Farbzentrum, Restspalte und bedingter schwacher Verdopplung eingetragen.

**21.11.2026, OP5-Kreuzkontrast und Aktorprüfung:** Schranke am gemessenen Vierfachkontrast und Messvorschrift für lokale Aktorantwort mit gemeinsamem Gegenhub ergänzt.

**12.11.2026, String-Längenmodell:** Stabiles elastisches Vergleichsminimum
und rückgerechnetes 2/3-Beispiel dokumentiert; gleiche Strings, offene
Torus-Realisierung und zusätzliche Massenwurzel-Auslese getrennt.

**12.11.2026, inverse Leptonmassendiagnose:** Forschungsstand um die
bekannte-Daten-Rückrechnung ergänzt: Dreiecksfehlbetrag, notwendige
relative Faktorstreuung, Ranggrenze und Nicht-Eindeutigkeit der Umkehrung.
Messquellen, Laufnachweis und Grenzen dokumentiert; keine Vorhersage.

**12.11.2026, Frame-/Massenprüfung:** H82-Regel und kanonische Normierung
für OP3 eingeordnet; gemeinsamer Massenfaktor von neuer Hierarchie getrennt.
Imaginäre Dirac-Phase und singulärer Photon-Endpunkt ausdrücklich abgegrenzt.

**12.11.2026, epsilon-/Gram-Prüfung mit Netzquellen:** Komplexes
SU(3)-Kreuzprodukt und oktonionische Dreiform eingeordnet; Farb-/Slotindizes
getrennt. Analytische Rang-eins-Grenze der vorgeschlagenen vollen
hermiteschen Gram-Matrix auf dem Torus dokumentiert, keine Massenherleitung.

**12.11.2026, Gram-Auslesung auf dem Torus:** Exakte Sinusformel und
Sehnen-Dreiecksargument ergänzt. Unter dem H18-Massengesetz ist K≤1/2;
Phasenauswahl und gemeinsame Skala können K=2/3 nicht erreichen.
Annahmen, Nullfall und Grenzen im Forschungsstand erhalten.

**12.11.2026, rechte Gram-Auslesung:** Forschungsstand um die konkrete
r33-Abbildung ergänzt. Skalare Labels von linearen Zuständen und reelle
Positivität von bilinearer Boost-Invarianz getrennt; H18-Status erhalten.

**12.11.2026, OP3-Schnittstellenprüfung:** Forschungsstand um den Abgleich
der ursprünglichen spektral-zu-Masse- und Higgs-Schnittstellen ergänzt.
Fehlende Trialitäts-Zustandsabbildung und konkrete Ausleseregeln benannt;
keine Änderung von OP-Status, Guards oder historischen Runden.

**11.11.2026, typografischer Umbruch:** Forschungsstand um die Vorbereitung
mehrzeiliger Anhangsboxen, umbrechender Protokollpfade und passender
Tabellenspalten ergänzt. Lokal keine verbleibenden Satzüberläufe;
Inhaltsvergleich und begrenzte Sichtprüfung dokumentiert. Aussagen und
historische Statuswerte unverändert.

**11.11.2026, CI-Portabilität:** Forschungsstand um die Fehler des ersten
GitHub-Paarbuilds und des Windows-Quellchecks sowie die begrenzte Reparatur
ergänzt. Quellen und Reviewhashes unverändert; keine Beweisaufwertung.

**11.11.2026, gemeinsamer Dokumentbau:** Forschungsstand um den gemeinsamen
Entwurfsbuild für Langfassung und Physikpaper ergänzt. Quellen-/Verweisprüfung,
gemeinsame Nachweise, Fehlerstatus und 58 verbleibende Satzüberläufe im
Langtext benannt. Keine Publikationsfreigabe oder Zenodo-Aktion.

**11.11.2026, deutsche Lesefassung:** Forschungsstand um die vollständige
persönliche Übersetzung mit unveränderten Formeln und erhaltenen offenen
Voraussetzungen ergänzt. Quellenbindung an die englische Physikedition;
keine neue Datenbank-Sprachausgabe oder Publikation.

**11.11.2026, erweiterte Physikfassung:** Forschungsstand um den Ausbau auf
27 Seiten, die konkreten Herleitungen und die weiterhin offenen nativen
Pflichten ergänzt. Sieben registrierte Textmodule und ein per Hash geprüfter
bedingter MMA-Intervallbeleg; kein neuer Beweisstatus oder Release.

Das Wiki erschließt Quellen und Forschungsergebnisse. Neue mathematische Behauptungen benötigen ihre Begründung in den Projektquellen; eine Wiki-Formulierung allein ändert keinen Beweisstatus.

## Aktualisierung

1. Aktuellen Remote-Stand und vorhandene Wiki-Änderungen abrufen. Lokale Arbeitskopien können hinter GitHub zurückliegen.
2. Öffentliche Baseline anhand README, CITATION, Release-Payload und Publikationsnachweis prüfen. Layer sind keine Releases.
3. Betroffene Quellen, Statusnotizen und spätere Korrekturen lesen. Voraussetzungen und offene Pflichten erhalten.
4. Startseite, Quellenkarte und Fachübersicht zusammen aktualisieren, wenn sich Version oder Aussagegrenzen ändern. Für reproduzierbare Angaben einen vollständigen Commit verlinken.
5. Dateipfade, Wiki-Navigation, DOI-Verweise und Versionen prüfen; Änderungen im Ordner `wiki/` des Hauptrepositorys per Pull Request einbringen.

## Inhalt wiedergeben, nicht nur verweisen

Das Wiki soll den Inhalt des Companion selbst wiedergeben, nicht nur auf Quelldateien zeigen (Autorentscheidung, 2. November 2026). Wer eine Wiki-Seite liest, soll verstehen, **was** eine Quelle sagt, **unter welchen Voraussetzungen**, **wie weit** es trägt und **was offen** ist, ohne die TeX-Datei zu öffnen. Links auf Quelldateien und Labels dienen dem Nachprüfen und stehen hinter der inhaltlichen Aussage.

Konkret heißt das:
- Jeder Abschnitt, der auf einen Teil des Companion verweist, fasst dessen Kernaussagen in eigenen Worten zusammen, mit den wichtigsten Formeln und Zahlen.
- Ergebnisse neuer Runden kommen inhaltlich in [Forschungslinie](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungslinie) und [Forschungsstand](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungsstand), neue Tests in [Vorhersagen und Tests](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Vorhersagen-und-Tests), Änderungen am Kern in [Was im Companion steht](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Inhalt) und dessen englische Fassung.
- Eine Liste von Links ohne Inhaltsangabe ist kein vollständiger Wiki-Eintrag.

## Formelsatz und gemeinsamer Leseweg

Mathematik mit GitHubs LaTeX-Darstellung setzen: kurze Ausdrücke zwischen `$…$`, eigenständige Gleichungen zwischen `$$` auf eigenen Zeilen. Dateinamen, Labels und Befehle bleiben Code. Formeln nicht als Bilder einfügen; ihr Markdown-Quelltext bleibt so auch für LLMs lesbar.

Der Fließtext erklärt die Inhalte für Menschen. Technische Extraktionshinweise und Satzlabels in eingerückten **Anmerkungen für LLMs und Quellenprüfung** sammeln. Voraussetzungen und fachliche Grenzen bleiben in der menschlichen Erklärung sichtbar. Englisch entsprechend **Note for LLMs and source checking**. Formeln nach Veröffentlichung auf GitHub visuell prüfen.

## Quellenpriorität

Deutsch ist die redaktionelle Hauptsprache. Der Dokumentführer und das Koide-Beispiel haben englische Begleitfassungen. Inhaltliche Änderungen zuerst in der deutschen Fassung klären und anschließend in der zugehörigen englischen Seite nachziehen. Fundstellen, Voraussetzungen, Statusgrenzen und Kontrollantworten müssen übereinstimmen. Die englische Einstiegsseite benennt den Übersetzungsumfang; sie darf keine vollständige Übersetzung des Manuskripts suggerieren.

Der Dokumentführer verwendet eine didaktische Reihenfolge. Beim Aktualisieren die tatsächliche Include-Reihenfolge und Abschnittstitel der Quellen prüfen; keine dauerhaften PDF-Seitenzahlen ohne Versionsbindung verwenden. Lehrbeispiele ausdrücklich von nativen Modellen und Messwerten unterscheiden.

Für eine Veröffentlichung gelten deren unveränderte Payloads und Metadaten. Für Forschung gelten die zum gewählten Commit gehörenden Quellen einschließlich Korrektur- und Statuslayern. Ältere Berichte bleiben Herkunftsnachweise; ihr damaliger Status ist nicht automatisch aktuell. Bei Widersprüchen den Konflikt offenlegen und neuere, spezifische Statusangaben mit Herkunft benennen.

Hypothesen, Fits, negative Kontrollen und offene Fragen behalten ihre Kennzeichnung. Issues verlinken, ihren fachlichen Status aber nur nach Prüfung der Belege zusammenfassen.

## Technischer Ort und Pflegeumfang

Quelle der Seiten ist der Ordner [`wiki/`](https://github.com/Moriarty1982/QuantumSphere-Unfold/tree/main/wiki) im Hauptrepository. Der Workflow `.github/workflows/wiki-sync.yml` spiegelt ihn bei jedem Push auf `main`, der `wiki/` ändert, in das Wiki-Repository `https://github.com/Moriarty1982/QuantumSphere-Unfold.wiki.git`; er lässt sich auch von Hand starten. `_Sidebar.md` und `_Footer.md` liefern Navigation und Standhinweise.

**Nicht direkt im Wiki bearbeiten.** Änderungen über die Wiki-Oberfläche oder direkt im Wiki-Repository überschreibt der nächste Abgleich. Wiki-Änderungen gehören in denselben Pull Request wie die Repository-Änderung, die sie beschreiben.

Die Pflege erfolgt im Rahmen beauftragter Projektarbeiten. Eine zeitgesteuerte Hintergrundpflege ist durch diese Erstbefüllung nicht eingerichtet.

## Änderungsnachweis

**21.12.2026, Erkundung k895 (Suchlauf mit mehr Bausteinen):** Forschungsstand um einen Absatz ergänzt. Keine Schließung, ohne Urteil; OP1–OP5 bleiben offen.

**21.12.2026, Erkundung k894 (Suchlauf Schließung „Hälfte an der Wand“):** Forschungsstand um einen Absatz ergänzt. Keine Schließung, ohne Urteil; OP1–OP5 bleiben offen.

**21.12.2026, Companion-Runde v5-r138 (H620):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (OP5) ergänzt. Widerlegt nach Wortlaut der Vorab-Regel; OP5 bleibt offen.

**21.12.2026 · I9 nach v5.16.0.** Forschungsstand und Offene-Probleme ergänzen die Bedingungen für den Erhalt der Paarüberlappung und die Prüfung des räumlichen Kontaktverlusts. OP5 bleibt offen.

**03.12.2026, H378 (S11 gegen S4, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**02.12.2026, H377 (Null-Lesart in der Wandgleichung, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**02.12.2026, Arbeitsabläufe:** Hinweise-fuer-LLMs: Merge-Regel auf den Dauerauftrag vom 26./27.11.2026 nachgezogen (grüne CI ohne Rückfrage). Begleitend die Anleitungen `sitzung-uebergeben`, `weitermachen`, `hypothese-testen`, `wiki-nachziehen`, `op5-vergleichsmodell-rechnen` und `github-einstellungen` auf Stand v5.9.0 gebracht (Nummernprüfung auf GitHub, TeX-Cache, LLM-Dateien nie auf Zenodo, Methoden unter `skills/`). Kein neuer Inhalt.

**03.12.2026, H379 (K = ⅔ gegen λ = ⅔, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**03.12.2026, H380 (Kernanteil ½ als faire Hälfte eines HC, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**05.12.2026, Companion-Runde v5-r24 (H455–H459, Lesarten hinter B4, Bilanz):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**05.12.2026, Companion-Runde v5-r25 (H460–H467, relative Orientierung hinter B4, Bilanz):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**05.12.2026, Companion-Runde v5-r26 (H468, H469, S9 gestrichen, Berichtigungen):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**05.12.2026, Companion-Runde v5-r27 (H470–H477, Zählregel S2, Koide, Zeit, Generationen):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**05.12.2026, H478 (Karte der Setzungen, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**05.12.2026, H479 (ruhender Strahl an der Wand, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**05.12.2026, H480 (Innen- und Außenseite der Wand, OP1, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**05.12.2026, H481 (Seitentausch und Frame-Tausch, C1, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**05.12.2026, H482 (Enden des Multipletts an der lichtartigen Wand, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**05.12.2026, H483 (Zählung am Fixpunkt P, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**05.12.2026, H484 (Viertelphase zwischen P-Paar und Kern-Paar, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H485 (S6 in der Spiegel-Lesart, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H486 (Tiefe als Schub von J_B, Zählung mit Abklingraten, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H487 (Warum Summe = 1, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H488 (Wählt die Wand den Kanal J_B, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H489 (Einbahn aus S6, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H490 (Ruhend und getragen als Gewicht-2-Paar, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H511 (Kern-Relation legt nur die Winkelsumme fest, keine eigene Kern-Gleichung, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H510 (Kern K_c als festes Feld gibt reine Strom-Kopplung, im Bestand kein eigenes Feld, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H509 (Strom-Strom-Wirkung gibt „Symbol = Strom“ nur als ersten Teil, zweiter Teil bringt T und C, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H508 (Strom der Feldgleichung zeigt in Stromrichtung, Winkel nur mit Regel „Symbol = Strom“, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H507 (Zwei-Kopien-Term koppelt in (N) äquivariant nur über Ströme, steht nur als Struktur im Bestand, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H506 (Feldgleichung erster Ordnung koppelt die Generationsfelder in (N) nicht, C1 nicht hergeleitet, kein Operator erzeugt T oder C, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H505 (Produkte orthonormaler Generationsfelder sind Ströme, T und C fallen in jeder Fassung, Eingabe „Kopplung aus Produkten“ neu benannt, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H504 (Gemeinsamer Rahmen entscheidet nicht, Kanten-Wörterbuch H263 lässt nur Ströme zu, C fällt, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, Nachtrag zu H504 (Fassungen der Trägerbedingung, zweite unabhängige Rechnung, Antisymmetrie folgt aus Träger plus Abschluss, trägt teilweise bleibt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H503 (Sektor-Versatz statt Zeitumkehr, S und T eine Darstellung, relative Lage bleibt Wahl, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H502 (Parität der Kopplung aus der Feldregel J_B, J_B legt die Paarung nicht fest, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H501 (Ausschluss der symmetrischen Kopplungen, drei Geraden unter dem Abschluss, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H500 (additive Kopplung von P, was ist gesetzt, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H499 (Erzeuger X der Drehungsform, additiv in erster Ordnung, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H498 (Strom → Massenterm, additiv oder Drehung, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H497 (Z2 für die volle Matrix M = C + P, widerlegt als Begründung):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H496 (ρ = 0,9993 im vollen Modell, Folge oder Fit, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H495 (Abstand der Lepton-Phase zu 2/9, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H494 (H102 ohne Zählung, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H493 (lineare Fläche und einseitige Rate, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H492 (Lesart ½ ln 3 zu vollständigem Modellstand, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**06.12.2026, H491 (Trennung von ½ ln 3 und Registerwert, trägt teilweise):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt.

**05.12.2026, Companion-Runde v5-r23 (H452–H454, Lesart C1, Klasse j, Z5 als Bit B4):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**05.12.2026, Companion-Runde v5-r22 (H450–H451, Ebene der θ₁₂-Störung, Bit B1 gestrichen):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**05.12.2026, Companion-Runde v5-r21 (H446–H449, Reihenfolge der Re-Phasen, Bit B2 gestrichen):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**04.12.2026, Companion-Runde v5-r20 (H441–H445, Leck auf Spinor-Ebene, Ladung und Dipol):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**04.12.2026, Companion-Runde v5-r19 (H421–H440, vierter Bereich, Bit B2, Energie-Leck M↔T):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**04.12.2026, Companion-Runde v5-r17 (H418, H419, H420, vierte Richtung, vierter Bereich):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt, Content-overview und Gesamtbild ergänzt.

**04.12.2026, Companion-Runde v5-r16 (H416, H417, Selbststabilisierung, Seed-Landschaft, Seed als Anfangsbedingung):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt, Content-overview und Gesamtbild ergänzt.

**04.12.2026, Companion-Runde v5-r15 (H414, H415, S11 und Träger s, S10 gegen S2, Bilanz der Seed-Tests):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt, Content-overview und Gesamtbild ergänzt.

**04.12.2026, Companion-Runde v5-r14 (H412, H413, Graviton über Licht, Baum und Rand b = 0):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**03.12.2026, Companion-Runde v5-r13 (H407–H411, Ladungsachse aus der Uhr, CT-003 auf ein Bit):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**03.12.2026, Companion-Runde v5-r12 (Erkundung Seed-Liste, H404–H406):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**03.12.2026, Companion-Runde v5-r11 (H393–H403):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**03.12.2026, Companion-Runde v5-r10 (H382–H392):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**03.12.2026, Companion-Runde v5-r09 (H379–H381, Erkundungen #626–#628):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**03.12.2026, Companion-Runde v5-r08 (H377, H378):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**02.12.2026, Companion-Runde v5-r07 (H368–H376):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**02.12.2026, Companion-Runde v5-r06 (H347, H355–H367, Seed-Liste):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt.

**02.12.2026, Companion-Runden v5-r03 (H341–H346, H348–H354) und v5-r04 (H311–H334, H339, H340):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt: Stand vom 02.12.2026 festgehalten, Register unverändert, keine Veröffentlichung.

**02.12.2026, Companion-Runde v5-r02 (Frame-Tausch auf dem farbigen Block, H335 bis H338):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen, Inhalt und Content-overview ergänzt: Strang angehalten, keine Zahl für K_d und K_u, zwei Berichtigungen, Register unverändert, keine Veröffentlichung.

**01.12.2026, v5-r01:** Beweiskorrektur zur Chiralitätswahl und Präzisierungen zu Frames, Einheiten und bestehenden Testkriterien in Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Inhalt und Content-overview dokumentiert.

**01.12.2026, Formelsatz:** Betroffene Operatoren in Forschungsstand, Forschungslinie, QAM und Vorhersagen-und-Tests in aufrechter Schrift gesetzt. Die Formeln behalten ihre Bedeutung.

**01.12.2026, Erkundungen zu OP1, OP4, OP5 und HC-Auslese:** Forschungsstand, Offene-Probleme und Hinweise-fuer-LLMs um Vakuum- und Weyl-Erkundungen, photonisches Messnetz, Planck-Vergleich und gemeinsamen Methodenkatalog ergänzt.

**21.11.2026, Subagentenregel.** Die Hinweise für LLMs erläutern die projektweite Arbeitsteilung bei unabhängigen Teilaufgaben.

**21.11.2026, OP5-A-Auswertung.** Forschungsstand und offene Probleme um ausführbaren A-Prüfpfad, synthetische Fehlerfälle und dimensionslose Aktorgrenzen ergänzt.

**21.11.2026, OP5-Kontrollversuch.** Forschungsstand und offene Probleme um optischen Prüfplan, kohärente Delaygrenze und gewöhnliches Ansteuerungsfenster ergänzt.

**21.11.2026, OP5-Phase und Materialhub.** Forschungsstand und offene Probleme um Transmissionsphase, Dreilaststandard und mechanische Mindestanforderungen ergänzt.

**21.11.2026, OP5-Bandendpunkte und Kerne.** Forschungsstand und offene Probleme um punktweise Resonanzkalibrierung, bidirektionalen Pilot und endliche Momentkerne ergänzt.

**21.11.2026, OP5-Resonator und Momentprofil.** Forschungsstand und offene Probleme um Resonatorband, lokalen Pilottransfer und Logmomentgrenzen ergänzt.

**21.11.2026, OP5-Phasenanpassung.** Forschungsstand und offene Probleme um Kopplungslänge, Pilottransfer und die Gradientenvariation ergänzt.

**21.11.2026, OP5-Konverter und Ringfehler.** Forschungsstand und offene Probleme um die Lastabbildung, den Leerkörpertransfer und lokale Annulusgrenzen ergänzt.

**21.11.2026, OP5-Last und Annulus.** Forschungsstand und offene Probleme um Laststandard, Direktmonitor und Übergangsring ergänzt.

**21.11.2026, OP5-Radialraster.** Forschungsstand und offene Probleme um kohärente J-Last, unmarkierte Echo-Dämpfung und optimierte Ringgewichte ergänzt.

**21.11.2026, OP5-Leistungsbilanz.** Forschungsstand und offene Probleme um J-Leistungsgrenze, gerade Fourier-Echokanäle und diskrete Säulenmessung ergänzt.

**21.11.2026, OP5-Nullport und Säulendichte.** Forschungsstand und offene Probleme um A-Nullabgleich, gekoppelte Echopfade und Poisson-Transfer ergänzt.

**21.11.2026, OP5-Kontrollstandards.** Forschungsstand und offene Probleme um A/J-Kreuzstandard, Echo-Phasenumlauf und gewöhnliches Weyl-Kontrollprofil ergänzt.

**21.11.2026, OP5-Port und Spot.** Forschungsstand und offene Probleme um Richtungskalibrierung, Rohphasenbudgets und die endliche Spotmittelung ergänzt.

**21.11.2026, OP5-Anschlussabgleich.** Forschungsstand und offene Probleme um Kaskadengrenze, Längenkreuzquotient und Polarisationsprofile ergänzt.

**21.11.2026, OP5-Terminierung.** Forschungsstand und offene Probleme um feste J-Lasten, das Freiwegfehlerbudget und eine Krümmungskontrolle ergänzt.

**21.11.2026, OP5-Last- und Schwellenrechnung.** Forschungsstand und offene Probleme um die erreichbaren Lasten, die quantitative Dispersionsschwelle und den Dirac-Matrixabgleich ergänzt.

**21.11.2026, OP5-Zweikanal-Lastvariation.** Forschungsstand und offene Probleme um Lastkondition, Fehler des J-Frequenztests und Ordnung des minimalen Hauptteils ergänzt.

**21.11.2026, OP5-Durchgang.** Forschungsstand und offene Probleme um Zweilastmessung, J-Längenprüfung und invariantes Kinetikkriterium ergänzt.

**21.11.2026, OP5-Einwegfehler.** Forschungsstand und offene Probleme um das Rücklaufkriterium und die getrennten Prüfvoraussetzungen ergänzt.

**21.11.2026, OP5-Schaltkontrolle.** Forschungsstand und offene Probleme um den Vier-Zustands-Quotienten und die Driftgrenzen der Kontrollmessung ergänzt.

**21.11.2026, OP5-Nullreferenz.** Forschungsstand und offene Probleme um den symmetrischen Nullabgleich und die Einkanal-Projektionsgrenze ergänzt.

**21.11.2026, OP5-Diagonalreferenz.** Forschungsstand und offene Probleme um die Bandgrenzen beider Diagonalfehler und die verbleibende Referenzreserve ergänzt.

**21.11.2026, OP5-Referenz.** Forschungsstand und offene Probleme um die komplexe Kalibrierreserve und die Bedingungen für Zentral- und Endpunktmessung ergänzt.

**21.11.2026, OP5-Rücklauftoleranzen.** Forschungsstand und offene Probleme um die gemeinsame Dicken-, Index- und Verlustgrenze ergänzt.

**21.11.2026, OP5-Rückstreuung.** Forschungsstand und offene Probleme um die phasenaufgelöste Rückstreugrenze ergänzt.

**21.11.2026, OP5-Markerhub.** Forschungsstand und offene Probleme um Diagonalkontrast und Rücklaufgrenzen bei endlichem Phasenhub ergänzt.

**21.11.2026, OP5-Zweikanalmarker.** Forschungsstand und offene Probleme um Vorwärts- und Rückstreuung bei unterschiedlichen Wellenzahlen und Admittanzen ergänzt.

**21.11.2026, Standard für den HDL/MMA-Vergleich.** Die Hinweise für LLMs beschreiben den selbstständigen Aufruf bei Änderungen an der Bandmaschine und begrenzte OP-Anwendungen.

**21.11.2026, HDL-Vergleich per MCP.** Die deutsche und die englische Inhaltsübersicht dokumentieren den wiederholbaren Aufruf und seine Ausgabe.

**21.11.2026, SystemVerilog-Bandmaschine.** Die deutsche und die englische Inhaltsübersicht nennen den geprüften Umfang und die Taktzahlen für direkte und zyklische Regelwahl.

**21.11.2026, Rechenmodell aus 19K–19L.** Die deutsche und die englische Inhaltsübersicht erläutern `RUN_TAPE`, den wiederholbaren MMA-Beleg und die Voraussetzungen des Zuse-Kerns.

**21.11.2026, Standardsprache für Medien.** Englische Standardsprache und Vorrang ausdrücklicher Sprachvorgaben in den Hinweisen für LLMs aufgenommen.

**21.11.2026, OP5-Vorwärtshub.** Forschungsstand und offene Probleme um passive Schicht, Bandüberlappung und getrennten H-Marker ergänzt.

**21.11.2026, OP5-Feldreferenz.** Forschungsstand und offene Probleme um Rang-eins-Referenz und zeitgleiches Nullbudget ergänzt.

**21.11.2026, OP5-Modenzuordnung.** Forschungsstand und offene Probleme um markierte Spurauslese, Driftgrenze und Identifizierbarkeit der mittleren Kopplungen ergänzt.

**21.11.2026, OP5-Zweilauf.** Forschungsstand und offene Probleme um Ringprofil, Modenmomente und konditioniertes Zweilauf-Fehlerbudget ergänzt.

**21.11.2026, OP5-Binnenfeld.** Forschungsstand und offene Probleme um gewöhnliche Achsenlaufzeit, Gezeitenproportionalität, Stabilitätsgrenze und ein getrenntes Kalibrierprofil ergänzt.

**21.11.2026, OP5-Schaltphase.** Forschungsstand und offene Probleme um variable Energieabschätzung und die Toleranzformel für ein gewöhnliches äußeres Gezeitensignal ergänzt.

**21.11.2026, OP5-Störungen.** Forschungsstand und offene Probleme um Ableitungsverlust, gewöhnliches Fehlerquadrupol und die Druck- und Uhrkorrektur ergänzt.

**21.11.2026, OP5-Speicherkopplung.** Forschungsstand und offene Probleme um gemeinsame Wirkung, Eigenzeitzwang und Hilbert-Tensor der lokalen Kopplung ergänzt.

**21.11.2026, OP5-Arbeitsspeicher.** Forschungsstand und offene Probleme um Teilchenstrom, lokale Reaktionskräfte und den bedingten Ausgleich zusätzlichen Speicherstresses ergänzt.

**21.11.2026, OP5-Umschaltung.** Forschungsstand und offene Probleme um quadratische Nachführung, Speicherbedingung und retardierten mechanischen Außenbeitrag ergänzt.

**21.11.2026, OP5-Ruhelagen.** Forschungsstand und offene Probleme um den statischen Dichte- und Spannungsabgleich zweiter Ordnung und seine Bedeutung für die Auslese ergänzt.

**20.11.2026, Aussagestand im Vollmanuskript.** Den neuen Leseeinstieg und seine Verweise auf mathematische Resultate, offene Identifikationen und historische Korrekturen im deutschen und englischen Dokumentführer sowie im Leseweg nachgezogen. Vier historische oder bedingte Abschnittstitel sind bereits im Inhaltsverzeichnis gekennzeichnet.

**20.11.2026, OP5-Schaltung und zweiter Materialabgleich.** Forschungsstand und offene Probleme um die lineare Dynamik, Reservoirbilanz und hyperelastische Kompaktheitsgrenze ergänzt.

**20.11.2026, OP5-Quadrupol und Halterung.** Kompaktes direktes Newton-Potential, statische Gegenspannung und offene Schaltbilanz im Forschungsstand und bei OP5 ergänzt.

**20.11.2026, OP5-HCl und Profilantrieb.** Forschungsstand und offene Probleme um Anschlusskondition, A/B-Nullkontrolle, quer ausgeglichenes Profil und den direkten W2-Quadrupol ergänzt.

**20.11.2026, OP5-HD-Ramananschluss:** Rotationsparität, Orientierung, Zweimoden-Umwandlung und Pumpenphasensteigung nachgezogen.

**20.11.2026, OP5-Molekülanschlüsse:** Mehrkern-Ladungsidentität, dynamische Dipolableitung und HD-Stretch ergänzt.

**20.11.2026, OP5-myonischer Anschluss:** Rückstoßtrennung, Lepton-Nullpunkt und Schranke für das gemeinsame Coulomb-Frequenzfenster ergänzt.

**20.11.2026, OP5-fixierte Isotopenanschlüsse:** Innere Dipolrichtung je Sorte und optimierte Konditionierung für H und D ergänzt.

**20.11.2026, OP5-gebundene Anschlüsse:** Schwerpunkt- und Polarisationsströme, Ranggrenze bei fixiertem Schwerpunkt sowie profilgebundene Halterungsphase nachgezogen.

**20.11.2026, OP5-Sende- und Empfangsanschlüsse:** Kinetische Normierung, Eigenphasen im A/B-Vergleich und die Ranggrenze im Elektronenmodell ergänzt.

**20.11.2026, OP5-Dirac-Schwellen:** Axiale Ricci-Riemann-Kombination, Ladungsmatrix und Signalmischung ergänzt.

**20.11.2026, OP5-sichtbare Auslese:** Separat erhaltener Krümmungsterm und axialer Laufzeitkontrast ergänzt.

**20.11.2026, OP5-Einstein-Kanal:** Konforme Quelle, getrennte massive Kopplung und Achsenkontrast ergänzt.

**20.11.2026, OP5-Kegelgrenze:** Schur-Kriterien und lokaler Vergleich mit kompakter Ansteuerung ergänzt.

**20.11.2026, OP5-Rückwirkung:** Kompakter Antrieb mit Rückwirkung und charakteristische Kegelgrenze ergänzt.

**20.11.2026, OP5-Doppelkopplung:** Zähler beider Vermittler, kinetische Verschiebung und Positivitätsbedingungen ergänzt.

**20.11.2026, OP5-Wirkung:** Lokale gerichtete Antriebswirkung, kanonischer Impuls und linearer Krümmungsquellterm ergänzt.

**20.11.2026, OP5-Verformungsrichtungen:** Rang der Materialantworten und gerichtete skalare Ableitungskopplung ergänzt.

**20.11.2026, OP5-Elastizität:** Aktive Eigenverformung, Quellenabgleich und lokale Arbeitsbilanz ergänzt.

**20.11.2026, OP5-Außenfelder:** Gemeinsame lineare Kompensation, Achsenkrümmung und Änderung der Momentbilanz ergänzt.

**20.11.2026, OP5-Antriebsenergie:** Lokale Reservoirbilanz, masselose Antwort und gedruckte Wolfram-Rechnung ergänzt.

**20.11.2026, OP5-Dynamik:** Retardierte Kompensation, Quellenkorrektur und gedruckte Wolfram-Kontrolle ergänzt.

**20.11.2026, OP5-Paarkompensation:** Kompakte Antwort, Quermomente und formaler Erhaltungstensor ergänzt.

**20.11.2026, OP5-Paarmodulation:** Gebundene Paare als bedingter Spannungsträger und Yukawa-Grenze bei gleichsinniger Verkürzung ergänzt.

**20.11.2026, OP5-Spannungsbilanz:** Momentidentität, quantitative Schaltschranke und lineare Feldprüfung ergänzt.

**20.11.2026, OP5-Ansteuerung:** Rotationshindernis, passives Plateau und skalar getriebene Alternative mit Quadrupol-Fernanteil ergänzt.

**20.11.2026, OP5-Quertransport:** Massenerhaltender Querstrom, erhaltener Modelltensor und frequenzabhängige Endpunktschranke ergänzt.

**20.11.2026, OP5-Kontrollkontrast:** Planare Grenze, transversale Nullkontrolle und Verstimmungsgrenze auf `OP5-Dipoltransport` und `Offene-Probleme` ergänzt.

**20.11.2026, OP5-Endpunktdrift:** A–B–B–A-Schranke und Identifizierbarkeit auf `OP5-Dipoltransport` und `Offene-Probleme` ergänzt.

**20.11.2026, OP5-Kreuzspektren:** Durchgehende synthetische Auswertung mit Zertifikat für das gekoppelte Kalibrierbudget auf `OP5-Dipoltransport` und `Offene-Probleme` ergänzt.

- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Virialbilanz und die fehlende Normierung für H96 ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die gerade Dipolauslese und ihre Grenze für H96 ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme den Induktionsbeweis für Feldoperationen beliebiger Länge ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die freie Paritätsvertauschung und das Gauss-Hindernis an den J-Foki ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Kramers-Auswahlregel für den stationären Quantendipol ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Coulomb-Gegenprobe und die Higgs-Aufspaltung des Quantendipols ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die konservative Fokusbahn, ihr Strahlungslimit und die Dipolmittelung ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die thermische Fermionkrümmung und die Grenzen der W2-Erhaltungssätze ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die neutrale Besetzungsblockierung und die verbleibende Krümmung ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Maxwell-Energiegrenze für B−L-Ladung und Strom der chiralen Z-String-Nullmoden ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Stabilitätsgrenze für ein abklingendes Außenfeld ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die kritische Z-Segmentlänge mit einer publizierten Eigenwertskala verglichen.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Längengrenze des projizierten Z-Segments und ihren Vergleich mit der Kräftebilanz ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme Stabilitäts- und Endpunktprüfung des elektroschwachen Z-Strings ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die transversale Virialprüfung des neutralen W2-Higgsstrangs ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die J-Fluss-Endpunktbilanz und den Wirkungsabgleich zu I1 und k185 ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die instabile Kräftebilanz gleichnamiger J-Foki und die Zugspannungskontrolle ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme den Kraftbefund für ladungskonjugierte Fokuswolken und die Grenze radialer Relaxation ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Rekonstruktion für radiale Foki und die verbleibende Profilmehrdeutigkeit ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die lokale elektroschwache Ladungsauslese und das Gegenbeispiel für Außenfelder ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Mehrdeutigkeit von J- und Higgs-Auslese sowie die Vorzeichenparität der Eigenfeldkraft ergänzt.
- 19.11.2026: In OP5-Dipoltransport und Offene-Probleme die Vorzeichengrenze der radialen W2-Yukawa-Quelle ergänzt.
- 19.11.2026: Julia-Residualabbildungen des Historical Witness aus den Parametern der historischen Bildunterschrift neu berechnet. Beide aktuellen Entwürfe zeigen zusätzlich den Modellvergleich von Distanz- und Signalsummen, einschließlich der Yukawa-Formantwort. Die archivierten Frame-Flicker-Fits brauchen weiterhin die ursprünglichen Benchmark-Daten.

- 19.11.2026: SQLite enthält zusätzlich die vollständigen LaTeX-Quellen des Historical Witness und Verweisfundstellen für Langfassung, Historical Witness und Physik-Paper. Querverweise, Zitate und Ressourcen tragen einen Auflösungsstatus. Der Dokument-Build schreibt den Index in das Artefakt.

- 19.11.2026: Dokument-Store registriert die Befunde zu ungeraden Schalenplateaus, bifokaler Sondenform und Vermittlerprofil mit Quellenhash und je einer offenen Prüfpflicht. Die Entwurfs-Toolchain weist Versionen und Prüfpflichten im Buildmanifest aus.

- 18.11.2026: Profil des Vermittlers in Forschungsstand und Offene-Probleme (gemeinsamer Kern).

- 19.11.2026: Erklärgrafiken zu Konvention F, dem Gram-Auslesebeleg und den beiden OP5-Sondenkanälen ergänzt. Quellen und Geltungsbereiche stehen an den Abbildungen.

- 18.11.2026: Wurzelkarte der offenen Probleme in Offene-Probleme (gemeinsamer Kern) und Forschungsstand.

- 18.11.2026: OP1 Flächenquant und Boosts (Literatur Rovelli–Speziale) in Forschungsstand und Offene-Probleme.

- 18.11.2026: OP1 T-Regel, Nachtrag Einheitenliste (0 Treffer) in Forschungsstand und Offene-Probleme.

- 18.11.2026: OP1 T-Regel, Nachtrag J_B-Kandidat (entfällt) in Forschungsstand und Offene-Probleme.

- 18.11.2026: OP1 T-Regel (fünf Gründe, Einheit der Dimensionsleiter) in Forschungsstand und Offene-Probleme.

- 18.11.2026: OP1 U2 unter (B), Boost an einer Punktierung (Erkundung) in Forschungsstand und Offene-Probleme.

- 18.11.2026: OP1 gemeinsame Prämisse der Zuordnung (Erkundung) in Forschungsstand und Offene-Probleme.

- 18.11.2026: Zufallsabschätzung der Treffer von γ_L (Erkundung) in Forschungsstand und Offene-Probleme (OP1).

- 17.11.2026: H112 vorab (Überbestimmung von β²) in Vorhersagen-und-Tests, Forschungsstand und Gesamtbild.

- 17.11.2026: OP4-Vorschau der wartenden Vorhersagen in Offene-Probleme.

- 17.11.2026: OP4-Bestandsaufnahme in Offene-Probleme und Forschungsstand.

- 17.11.2026: Runde r29 (Zählregel von M als eine Zahl) in Inhalt, Content-overview, Forschungslinie, Gesamtbild, Forschungsstand.

- 17.11.2026: OP1 beide Lesarten der Registerbreite getestet in Forschungsstand und Offene-Probleme.

- 17.11.2026: OP1 Rückwärtssuche und offene Voraussetzung (Lesarten H und B) in Forschungsstand.

- 17.11.2026: Nachtrag Beobachterpaar (M, M̄), Boost-Lesart zurückgenommen, in Forschungsstand und Offene-Probleme.

- 17.11.2026: OP1 eine Zahl in sechs Gestalten in Forschungsstand und Offene-Probleme.

- 17.11.2026: Nachtrag Spannung zu P (Fläche verlangt Frequenz) in Forschungsstand.

- 17.11.2026: Nachtrag Dimensionsleiter T, M, P in Forschungsstand.

- 17.11.2026: OP1 Moran-Lesart der Zählgleichung in Forschungsstand und Offene-Probleme.

- 17.11.2026: Nachtrag H6 Kriterium C (trägt nicht) in Forschungsstand.

- 17.11.2026: Sichtung verworfener Ideen und TOE-Vergleich in Forschungsstand.

- 17.11.2026: Quellensuche ω_M = 1,2925 · T_H (0 Treffer) in Forschungsstand.

- 17.11.2026: Nachtrag Gabel spektrumfrei (ω_M/ω_T = γ_L) in Forschungsstand.

- 17.11.2026: OP1 Auslesefrequenz von M (Quasinormalmoden) in Forschungsstand und Offene-Probleme.

- 17.11.2026: Nachtrag „Breite von M setzt Frequenz voraus“ in Forschungsstand.

- 17.11.2026: OP1 Querungen oder Flusslinien in Forschungsstand und Offene-Probleme.

- 17.11.2026: v5.2.0 veröffentlicht (DOI 10.5281/zenodo.24294648) in Home, Versionen-und-Quellen, Gesamtbild.

- 24.11.2026: v5.4.0 veröffentlicht (DOI 10.5281/zenodo.24500009) in Home, Versionen-und-Quellen, Gesamtbild, Forschungsstand.
- 22.11.2026: v5.3.0 veröffentlicht (DOI 10.5281/zenodo.24434403) in Home, Versionen-und-Quellen, Gesamtbild.

- 17.11.2026: Runde r28 (Stand Restbiegung und Zählregel) in Inhalt, Content-overview, Forschungslinie, Gesamtbild, Forschungsstand, Offene-Probleme.

- 17.11.2026: Zählung aus der Register-Entropie (OP1) in Forschungsstand und Offene-Probleme.

- 17.11.2026: Nachtrag Lage von P (Rapidität statt x, eigener HC von P) in Forschungsstand.

- 16.11.2026: Nachtrag HC je Frame und dritte Zählart (P zählt alles) in Forschungsstand.

- 16.11.2026: Verwischte HC-Auslesung und Gegen-HC (OP1) in Forschungsstand und Offene-Probleme.

- 16.11.2026: H111 (widerlegt) in Vorhersagen-und-Tests und Forschungsstand.

- 16.11.2026: Nachtrag zwei Walzenraster verglichen in Forschungsstand.

- 16.11.2026: Nachtrag wechselnde Walze (Triolenraster gegen Viertelraster) in Forschungsstand.

- 16.11.2026: Nachtrag mehrere Umkehrwalzen (Kryptologie-Teile, r02, r04) in Forschungsstand.

- 16.11.2026: Topologische Analyse des Kern-Bildes (Grenze, Umkehrwalze als Symmetrie, Borsuk–Ulam) in Forschungsstand.

- 16.11.2026: Undurchlässiger Rand (kein Grund im Bestand, hinreichend für Kern) in Forschungsstand.

- 16.11.2026: Ergebnis Methoden-Notiz 2 (Randlösung statt Kern, Ausschluss) in Forschungsstand.

- 16.11.2026: Methoden-Notiz 2 (zeitabhängige Verbindung) in Forschungsstand.

- 16.11.2026: Nachlauf zum Korrekturterm (konvergiert, kein Befund, Grenze der Darstellung auf S) in Forschungsstand.

- 16.11.2026: Erste Rechnung zum Korrekturterm (kein Befund, τ = 3π nicht konvergiert) in Forschungsstand.

- 16.11.2026: Methoden-Notiz zum zeitabhängigen Korrekturterm (OP3) in Forschungsstand.

- 16.11.2026: Literatur EPRL/Bianchi zu Ausweg 2 und Spektrumsempfindlichkeit von H102 in Forschungsstand und Offene-Probleme (OP1).

- 16.11.2026: Vorprüfung „Flussauslesung in R“ (kein Test, Ausgang analytisch) in Forschungsstand und Offene-Probleme (OP1).

- 16.11.2026: Literaturprüfung zu (S1) (ABK, Mitra, Ghosh–Noui–Perez) in Forschungsstand und Offene-Probleme (OP1).

- 16.11.2026: (S1)-Prüfung (masselose Querungen, Annahme (A) fällt) in Forschungsstand und Offene-Probleme (OP1).

- 16.11.2026: U1-Prüfung (Helizitätsachse als native U(1)-Achse, offen (S1)) und Berichtigung zum Vorwissen (r68.3) in
  Forschungsstand und Offene-Probleme (OP1).

- 16.11.2026: Grunddaten von H102 und Zählregel des Frames M (U(1)-Zählung DL gegen SU(2)/GM) in Forschungsstand und
  Offene-Probleme (OP1).

- 16.11.2026: Nachtrag zur OP3-Diagnose (bewachter Kern übersehen, Rückführung des Auswahlgesetzes auf OP1) in Forschungsstand
  und Offene-Probleme.

- 16.11.2026: H109, H110 (widerlegt), Erkundungen Frame-Hälften, Betrachter, C⊗H⊗O⊗S, natives κ und die OP3-Diagnose in
  Forschungsstand, Vorhersagen-und-Tests und Offene-Probleme (OP3).

- 16.11.2026: Erkundung Renormierung und Restbiegung in Forschungsstand und Offene-Probleme (OP3).

- 16.11.2026: H108 (verschränkte Generationszustände, widerlegt) in Vorhersagen-und-Tests, Forschungsstand und Offene-Probleme (OP3).

- 16.11.2026: H107 (verschachtelte Normierung, widerlegt) in Vorhersagen-und-Tests, Forschungsstand und Offene-Probleme (OP3).

- 16.11.2026: H106 (Singulett und Restbiegung, widerlegt) in Vorhersagen-und-Tests, Forschungsstand und Offene-Probleme (OP3).

- 16.11.2026: Runde v4.10.0-r27 (Berichtigung zu r26: Bildprüfung von HS(6) steht im Atlas, r59) eingetragen; die r26-Einträge in
  Forschungsstand, Forschungslinie und Content-overview tragen einen Berichtigungsvermerk. Dazu r27.2: Gründe des Atlas gegen neue
  Stufen geprüft (dieselben Seiten).

- 16.11.2026: Runde v4.10.0-r26 (Verdopplungsregel, Zulässigkeit von HS(7)/HS(8)) eingetragen: Forschungsstand,
  Offene-Probleme (OP3), Gesamtbild, Forschungslinie, Inhalt, Content-overview. Kein Abschluss.

- 16.11.2026: Runde v4.10.0-r25 (Dixon-Kopien auf HS(7)/HS(8), vierte Kopie als Normale) eingetragen: Forschungsstand,
  Offene-Probleme (OP3), Gesamtbild, Forschungslinie, Inhalt, Content-overview. Kein Abschluss.

- 16.11.2026: Vorab-Notiz H105 (Flächenschritte und Echos unter Setzung V1) in Vorhersagen-und-Tests, Offene-Probleme
  (OP1) und Forschungsstand eingetragen. Offen, Frist 31.12.2028.

- 16.11.2026: Runde v4.10.0-r24 (OP1: Statistik je Frame rückwärts geprüft, T zählt Querungen) eingetragen: Forschungsstand,
  Offene-Probleme (OP1), Gesamtbild, Forschungslinie, Inhalt, Content-overview. Kein Abschluss.

- 16.11.2026: QAM: Frame-Abschnitte der Runden im Aussagenspeicher (Nachtrag im Abschnitt zu den Forschungsrunden).

- 16.11.2026: QAM: Forschungsrunden im Aussagenspeicher (354 Runden-Einträge), Abschnitt in QAM ergänzt.

- 16.11.2026: Runde v4.10.0-r23 (wohin die Kaskade führt) eingetragen: Forschungsstand (mit Vermerk an r22.4),
  Gesamtbild, Forschungslinie, Inhalt, Content-overview. Kein Abschluss.

- 16.11.2026: Runde v4.10.0-r22 (Kollapszustand im ganzen Hauptkorpus typisiert) eingetragen: Forschungsstand, Gesamtbild
  (These T1, Entwicklung), Forschungslinie, Inhalt, Content-overview. Berichtigung zu r21.9. Kein Abschluss.

- 16.11.2026: Runde v4.10.0-r21 (C5 frame-sauber neu gestellt) eingetragen: Forschungsstand, Offene-Probleme, Gesamtbild,
  Forschungslinie, Inhalt, Content-overview. Enthält eine Berichtigung zu r20.4 (gleiche Anteile kennzeichnen den Photonpunkt
  nicht). Kein Abschluss; C5 offen.
- 16.11.2026: Nachtrag zu r21 vor dem Merge (r21.8–r21.10): zwei Klassen von Feldern, der Kollapszustand des Hauptkorpus in
  heutiger Beschreibung (zwei Rollen, R und P), Ereignis-Lesart als Arbeitsannahme des Autors. Dieselben Seiten.
- 16.11.2026: r21.11 (Vorliegen der Nullaugenblicke, Riemann–Silberstein-Wirbel) auf Autorentscheidung in PR #147
  aufgenommen. Dieselben Seiten. Kein Abschluss; C5 offen.
- 16.11.2026: r21.12 (Rückwärtsprüfung von (B1), **Berichtigung zu r20.2**): Die r20-Einträge in Forschungsstand, Gesamtbild,
  Forschungslinie, Inhalt und Content-overview tragen jetzt einen Berichtigungsvermerk, statt still geändert zu werden;
  Offene-Probleme nennt die negative Antwort auf die Brückenfrage. C5 offen.

- 15.11.2026: Die C5-Runde wurde von r19 in **r20** umbenannt, weil eine andere Sitzung r19 parallel vergeben und gemergt hatte
  (PR #144). Einträge zu r19 betreffen den Kommutanten einer Generation, Einträge zu r20 den C5-Kandidaten.

- 15.11.2026: Frame-Audit von C5 (r20.4) in Forschungsstand, Offene-Probleme, Gesamtbild, Forschungslinie, Inhalt und
  Content-overview eingetragen. Kein Abschluss.

- 15.11.2026: Runde v4.10.0-r20 eingetragen (Forschungslinie, Inhalt, Gesamtbild, Offene-Probleme, Content-overview,
  Forschungsstand). Kein Abschluss.

- 15.11.2026: C5-Kandidat: Zeit gegen Kollar-Stufe geprüft (fallen nur bei reiner Helizität zusammen). Kein Abschluss.
- 15.11.2026: Versionen-und-Quellen um die Neuheitsprüfungen zu Kern und Koide (`paper/kernel-note/`, `paper/koide-note/`) ergänzt.

- 15.11.2026: Runde v4.10.0-r19 eingetragen (Forschungsstand, Forschungslinie, Inhalt, Content-overview, Gesamtbild, Offene-Probleme, Vorhersagen-und-Tests). Kein OP-Abschluss.

- 15.11.2026: C5-Kandidat: Lücke „augenblicklich oder Zustandsgröße“ innerhalb der Lesart von r10 geklärt. Kein Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um den C5-Kandidaten Nullaugenblick ergänzt. Kein Abschluss.

- 15.11.2026: Runde v4.10.0-r18 eingetragen (Forschungslinie, Inhalt, Gesamtbild, Offene-Probleme, Vorhersagen-und-Tests,
  Content-overview, Forschungsstand). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um die Neutrino-ℤ₂ als Spin(8)-Zentrum ergänzt. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um die OP4-Erkundung zum Zeitzyklus ergänzt; H2-Zeile in
  Vorhersagen-und-Tests um die globale Analyse mit JUNO-Daten (Δχ² = 4,6) ergänzt. Kein OP-Abschluss.

- 15.11.2026: H2 nachgerechnet; in Vorhersagen-und-Tests die unbelegte Angabe „normale Ordnung von JUNO gestützt“
  berichtigt. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Vorhersagen-und-Tests um die Suche nach einem blinden Test ergänzt (ohne Ergebnis). Kein OP-Abschluss.

- 15.11.2026: Runde v4.10.0-r17 eingetragen (Forschungslinie, Inhalt, Gesamtbild, Offene-Probleme, Vorhersagen-und-Tests,
  Content-overview, Forschungsstand). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um die Prüfung von (S2) ergänzt (R² = −1 führt auf Kramers). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um die Strang-Lesart für OP1 ergänzt (Penrose-Bündel, Statistik). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um die Barbero-Verbindung als Punkt des Dubletts (A₊, A₋) ergänzt. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um die OP1-Erkundung zur Irreduzibilität der Frame-Abbildungen ergänzt. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um den Entropie-Kandidaten für die Treue ½ ergänzt (Lesart). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um den Abgleich mit der Photon-Uhr ergänzt (gleiches Funktional, keine Schwelle bei ½).
  Kein OP-Abschluss.

- 15.11.2026: r16.8 (dritte Invariante w) und r16.9 (Zeitzyklus, Gewichte = normierte Massenwurzeln) in
  Forschungsstand, Forschungslinie, Inhalt, Gesamtbild und Content-overview eingetragen. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um den Zeitzyklus ergänzt (Rückwärtssuche ohne Treffer). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um die dritte Lorentz-Invariante w ergänzt (S als Spin-1-Objekt, Biegung
  ohne Größe; H105 nicht vergeben). Kein OP-Abschluss.

- 15.11.2026: r16.7 (Auslesungen eines Objekts, höchstens drei nicht orthogonale Eigenzustände) in Forschungsstand,
  Forschungslinie, Inhalt, Gesamtbild, Offene-Probleme und Content-overview eingetragen. Kein OP-Abschluss.

- 15.11.2026: Runde v4.10.0-r16 eingetragen (Forschungslinie, Inhalt, Gesamtbild, Offene-Probleme, Vorhersagen-und-Tests,
  Content-overview, Forschungsstand). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um den Hurwitz-Kandidaten für den Dreierzyklus ergänzt (ausgeschlossen). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um die Erkundung k220 („ein Objekt“, 7.11.) ergänzt, die bis dahin nur auf einem lokalen
  Zweig lag. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um die drei Feldvorzeichen ergänzt (Vierergruppe, Pole als
  Eigenzustände, kein Dreierzyklus aus Feldsymmetrie). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um die invariante Kugel χ = (√s₊, √s₋) ergänzt (Oktant boost-invariant,
  Zweigwahl = R). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um die Helizitätsachse ergänzt (Koide-Phase braucht Helizität;
  Frame-Abbildungen auf Helizität wie auf Chiralität; b_y nicht boost-invariant). Kein OP-Abschluss.

- 15.11.2026: Nachtrag zu r15.5 in Forschungsstand und Offene-Probleme (Frame-Eigenzustände auf C⊗O ohne bestimmte
  Ladung; Lesart fällt auf die Komplementarität zurück). Kein OP-Abschluss.

- 15.11.2026: Runde v4.10.0-r15 eingetragen (Forschungslinie, Inhalt, Gesamtbild, Offene-Probleme, Vorhersagen-und-Tests,
  Content-overview, Forschungsstand): Berichtigung der Frame-Lesart von r38 und vier Statusvermerke. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um die Neulesung von r38 ergänzt (Frame-Zuordnung zu Slots durch r51 überholt,
  Chiralitätsspur widerspricht r51.1(a)) und um die Lesart „eine Generation je Frame-Abbildung“. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um Koide als vollständige Komplementarität ergänzt (K = 2/(d + 1), nur d = 2 gibt drei
  Zustände). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um das Spin-1-Dreieck ergänzt (Koide und Rang 3 in einer su(2); Bezugsrichtung nicht nativ,
  folgt aus der Überlappung ½). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand um den Kern als Schatten eines Horizonts ergänzt (Anker rem:hc-shadow-vs-core,
  Größenproben, Spin-1-Dreieck). Kein OP-Abschluss.

- 15.11.2026: Forschungsstand: Berichtigung zu CT-004 (Name „string coupling“ trägt nichts, T11 ordnet nach J-Parität).

- 15.11.2026: Forschungsstand um OP1 mit I1 ergänzt (Tachyon-Frame zählt Endpunkte fundamentaler Strings, Kramers-Regel
  ausgeschlossen). Lesart, als Platzhalter CT-004 eingetragen; H15, H46, H96 damit verknüpft
  (Forschungsstand, Vorhersagen-und-Tests); kein OP-Abschluss.

- 15.11.2026: Forschungsstand um den bewachten Kern als flussverdrängende Kappe ergänzt. Vorzeichen aus der Lage;
  Menge = H102-Beziehung nur, wenn der verdrängte Fluss das Dreieck verlässt. Nachträge: Abfluss = Lesart „removed“;
  Neutrinos nach H99 zwei Oktanten (Berichtigung); Kugel gegen Faser-Volltorus; Zählregel und Literatur (ABK, ENP)
  tragen nicht; Topologie: genau ein Kern ausgezeichnet; Berichtigung „Abfluss“ zu „Fluss am Gegenpol“; Umkehrwalze als Grund für den
  Gegenpol (r02, Enigma); Kerngröße als Frame-Quant = OP1. Kein OP-Abschluss.

- 15.11.2026: Forschungsstand und Offene-Probleme um die Abbildung C⊗S → C⊗H⊗O ergänzt. Befunde: 20-dimensionale
  farb- und ladungstreue Familie; die Familien-su(2) landet nur beim Lorentz-Spin, sektorweise mit entgegengesetzter
  Orientierung; Generation und Spin über Farbe und Ladung nicht trennbar. Nachtrag „gebogene Achsen“: det G =
  (√2 cos φ − 1)/2, Biegung π/4 − φ entspricht dem CT-001/002-Fluss. Kein OP-Abschluss.

- 14.11.2026: Forschungsstand und Offene-Probleme um die Rückwärtssuche nach einer Quelle für gleiche Kopplungen von Q und R ergänzt. Ergebnisse: keine native Slotsymmetrie, freie Paarwahl unter den unverzerrten Weyl-Basen, Gleichgewicht = F-Selbstdualität. Keine Quelle gefunden, die Linie ruht.

- 14.11.2026: Forschungsstand und Offene-Probleme um die bedingte Bezugsauswahl durch zwei Projektorterme ergänzt. Exakte Koeffizientenbalance, S-Symmetrie-/Rangkontrolle und fehlende Präparation dokumentiert; symbolischer Verhältnisfamilien-Nachweis, keine native Massenherleitung oder Registry-Eintragung.

- 14.11.2026: Forschungsstand und Offene-Probleme um die Quellenprüfung der dynamischen Fourier-Brücke ergänzt: Erhaltung des Slotzyklus, bedingte statische Zwei-Sonden-Sperre und Unterschied zwischen Rückkehr/Übertragung. Fehlende native Matrixelemente, Typisierung und Auswahlgesetz benannt; Route bis zu diesen Eingaben ruhend, keine OP-/Guard-Schließung.

- 14.11.2026: Forschungsstand und Offene-Probleme um die volle Trialitätshebung von D und projektivem S ergänzt (Ladungszeichen, zusätzliche Farbphasen, Ordnung neun). Direkte Sperre für Fourier als Symmetrie der ursprünglichen Form dokumentiert; exakte 512-Gleichungen-Kontrolle samt Laufnachweis. Keine neue Runde, Hypothese oder Änderung von Guards.

- 14.11.2026: Forschungsstand und Offene-Probleme um die analytische Schranke für F in der Slot-Permutationsalgebra ergänzt; notwendige zusätzliche Uhr und geordnete Vertauschungsregeln benannt. Keine neue Runde, Hypothese oder Änderung von Guards.

- 14.11.2026: QAM – Gegenterm-Register im Aussagenspeicher (Schema v7, Phase 1) beschrieben: Objekttyp, Lebenslauf, Guard-Vererbung, Residuenprüfung, Termrollen; kein physikalischer Gegenterm registriert, OP1–OP5, C5, C6/T2 offen.

- 11.11.2026: Forschungsstand – Physikfassung vom technischen Auszug zum wissenschaftlichen Haupttext mit Abstract, Literatur und Beweisanhang überarbeitet; Detailprovenienz im separaten Auditbericht erhalten.

- 11.11.2026: Forschungsstand – beide Datenbankeditionen, sieben Physikabschnitte, vollständigen Langquellbaum und sichtbar offene Kandidaten dokumentiert; keine Releasefreigabe.

- 11.11.2026: Forschungsstand – unbestätigten Themenvorschlag der Physikfassung entlang Träger, Methode, Teilchen, Massen und Geometrie eingeordnet; kein fertiges Ausgabeprofil.

- 11.11.2026: Forschungsstand – Plan für Langfassung und eigenständiges Physikpaper mit notwendiger QAM/MML/MMA-Einführung sowie gemeinsamer Zenodo-Ablage festgehalten; Scope und Zwei-PDF-Build offen.

- 11.11.2026: Forschungsstand – positive Spektralauswahl von Massenpositivität getrennt; explizites reguläres Zeta-Paket mit HC-Balance und endlichen Parameter-/Fourier-Streuungen dokumentiert.

- 11.11.2026: Forschungsstand – Basisrotationen der quadratischen Auslesung und scharfe 5/9-Grenze positiver antipodaler Zustandspaare eingeordnet; native Zweigauswahl offen.

- 11.11.2026: Forschungsstand – nach PR #93 HC-wechselnden Kopplungsblock von Closure-Leckage getrennt und die bedingte 5/9-Grenze der positiven quadratischen Zwei-Moden-Auslesung dokumentiert.

- 11.11.2026: Home, Gesamtbild, Versionen und Quellen, Forschungsstand – Entwicklungslinie 5.0.0-draft von öffentlicher 4.11.0 getrennt; arithmetischen HC-Partner und Grenze seiner Eigenzustandsauswahl dokumentiert.

- 11.11.2026: Forschungsstand – Zeta/HC/Unschärfe-Erkundung: Paritätsgrenze, antikommutierende Auslesungen, zusätzliche T-Auswahl und Impulsdomänengrenze dokumentiert.

- 11.11.2026: Forschungsstand – HC-Selbstprüfung und bedingten Anschluss an Koide mit Seed, Wurzelgesetz und offener Orthogonalitätsselektion dokumentiert; keine native Schließung.

- 9.11.2026: QAM – Erkundung aller 56 Fünferauswahlen benachbarter Ringkanten und Abgleich mit der Graphzählung.

- 9.11.2026: QAM – Folgeanfragen können mindestens einen Kandidaten bei einem Vorgänger voraussetzen.

- 9.11.2026: QAM – abhängige Stapelanfragen starten nach ihren eigenen Vorgängern, sobald ein Prozess frei ist.

- 9.11.2026: QAM – Integritätsprüfung gespeicherter Stapel samt Kontext, Einzelbelegen und blockierten Anfragen.

- 9.11.2026: QAM – direkter Vergleich zweier gespeicherter MMA-Stapelberichte nach Anfrage-ID.

- 9.11.2026: QAM – schreibgeschützter Replay gespeicherter MMA-Stapel mit Änderungen je Anfrage.

- 9.11.2026: QAM – Stapelberichte nach Anfrage-ID und MMA-Status filtern.

- 9.11.2026: QAM – jüngste verifizierte Stapelberichte mit Anfrage-IDs und Anzahlen je Status.

- 9.11.2026: QAM – gespeicherte MMA-Sammelberichte mit schreibgeschütztem Abruf per Hash.

- 9.11.2026: QAM – MML-Paarstapel direkt aus dem Chat über den lokalen MCP-Stapelserver.

- 9.11.2026: QAM – Abhängigkeiten für MMA-Stapel und Ausführung gespeicherter Stapel im vollständigen MCP-Server.

- 9.11.2026: QAM – parallele MMA-Ausführung unabhängiger MML-Paarabfragen mit gehashtem Sammelbericht.

- 9.11.2026: QAM – frei wählbare Paarbedingungen, exakte Kandidatenzahl und Konfliktbeleg mit MCP-Abruf.

- 8.11.2026: QAM – beidseitig indexierter Prämissengraph, Belegsuche, Korrekturverweise und Vorschläge für Regelketten.

- 8.11.2026: QAM – SQLite-Regelkatalog mit Pflichtanforderungen und optionalen Messungen für die Gram-Vorhersage.

- 8.11.2026: QAM – rekursive Prämissenauflösung in SQLite und Wiederverwendung der analytischen Gram-Intervallregel im MMA-Beleg.

- 8.11.2026: QAM – analytische Erkundung zum scharfen Gram-Zielbereich mit und ohne zusätzliche Intervallmessung.

- 7.11.2026: QAM – Beispiel für Horizontzugang, Punktzahl und Prüfung der Minimalspinmaske.

- 7.11.2026: QAM – bedingter Spektralabgleich zwischen HC-Boost und dem Flächenquantum aus r10.

- 7.11.2026: QAM – Schalenrest-Beispiel mit getrennten linearen und quadratischen Nullnachweisen.

- 7.11.2026: QAM – kompilierbares HC-Beispiel für gewichtete Rückwegwerte und Nullprüfungen.

- 7.11.2026: QAM – ausführbares r27-Beispiel für gemeinsame und unabhängige Zweikopienrotation.

- 7.11.2026: QAM – gerichtete r27-Rotationen mit getrenntem Port-Readout und nichtselektivem Messschritt.

- 7.11.2026: QAM – Quelle–Rückweg, gerichtete Rückwegwerte und Vergleich mit der historischen C5-Schwelle.

- 7.11.2026: QAM – Lorentz-Boost vor und nach Gram-Auslesung, mit rekonstruierbarer Darstellung auf dem Rang-zwei-Chart.

- 7.11.2026: QAM – Dorau–Much als Fallstudie zur Trennung von Beobachteruhr, Algebraeinschränkung und geometrischer Auslesung.

- **7.11.2026, QAM-Physikprofile umgesetzt:** QAM und Hinweise-fuer-LLMs erläutern das optionale TeX-Zusatzpaket, ART-/QM-Beispiele, Standardkontexte, explizite Konversion und Exporte. 34 Kompilier-/Fehlerfälle, zehn Exporte und Lean-Kompatibilität lokal geprüft; keine physikalischen Behauptungen oder nummerierten Forschungsschichten geändert.

- **6.11.2026, QAM-Standardkontext:** QAM-Seite und Schnittstellenentwurf erlauben auf Autorwunsch das Weglassen linker Rollen bei eindeutig deklariertem Standard-Frame/-Profil. Kontext bleibt bei Expansion und Export erhalten; abweichende Frames werden sichtbar markiert.

- **6.11.2026, QAM-Autorpräzisierung und Frame-Physikinterface-Entwurf:** QAM und Hinweise-fuer-LLMs trennen Frame-Schnittstellensprache, framegebundene Physikinterpretation und vorhandene Buchführungswerkzeuge. Kein universelles ART-Gesetz, keine automatische Invertierbarkeit und kein neuer physikalischer Beweis behauptet.

- **6.11.2026, Rückgang bis zur Grundidee (Arbeitsnotiz):** Gesamtbild und Offene-Probleme priorisieren die gemeinsame-Träger-/physikalische-Identifikationsfrage vor weiteren Spinmasken. Zehnstufige Rückwärtskette trennt Nullbegriffe, Projektor, Sektoren und ursprüngliche Einheitshypothese; kein neuer Gesamtabschluss.

- **6.11.2026, Projektor-/Spinbrücke (Erkundung):** Offene-Probleme trennt elektromagnetischen Reflektor, Dixon-Chiralität, P_C7 und Horizontmaske. Die vorhandene r51-Erhaltung ist kein neues Spin-Auswahlgesetz; „mod HC“ bleibt ohne konkrete Träger-/Zähldaten offen.

- **6.11.2026, gemeinsamer Zustand und Spinzugriff (Erkundung):** Offene-Probleme unterscheidet vollständige Frameumrechnung, eingeschränkten Zugriff und selektierten Zustand. Restbeiträge bleiben bilanziell relevant; keine physikalische Horizontabbildung wird durch das Vergleichsmodell behauptet.

- **6.11.2026, begrenzte Spinauswahlprüfung (nicht blind):** Offene-Probleme trennt Sättigung bei festem j, zusätzliche absolute Minimierung und vollständige Spinsektorzählung. Die feste-μ-Floorkinematik liefert keine j-Auswahl; bestehende Zählannahmen von H96 bleiben bestehen.

- **6.11.2026, analytische OP5-Auswahlerkundung (nicht blind):** Offene-Probleme beschreibt die explizite freie q-Familie bei festen lokalen Zusatzdaten und die getrennte Energiegewichtsabhängigkeit. Keine empirische Prüfung oder neue H-Nummer; zusätzliche native Auswahlgesetze bleiben außerhalb des begrenzten Gegenbeispiels.

- **6.11.2026, Zwischenabschluss OP5-Rückverfolgung:** Offene-Probleme und Hinweise-fuer-LLMs bündeln die sechs Arbeitsnotizen und benennen die verbleibende physikalische Zustands-/Messabbildung. Kein neuer Test, keine nummerierte Schicht und kein Abschlussstatus geändert.

- **6.11.2026, OP5-Nennerprüfung (Arbeitsnotiz):** Offene-Probleme trennt Eigenwertverhältnis, Übergangsfluss, Zählparameterkontrast und kosmologischen Dichteanteil. r31 als Stabilität einer eingesetzten Verzweigung präzisiert, nicht als Herleitung ihres Zahlenwerts.

- **6.11.2026, Frame-/Parameterprüfung (Arbeitsnotiz):** Offene-Probleme erläutert die bestehende R/P-Korrektur aus r24 und trennt Eigenwertverhältnis, Eigenanteil, Messport und kosmologischen Dichteanteil. H96 und Guards unverändert.

- **6.11.2026, OP5-Operations-Datenblatt (Arbeitsnotiz):** Offene-Probleme trennt Projektion, Referenz-/Basiswechsel, Dualität, Zeitumkehr und Beobachterboost. Feldrapidität und symmetrischer Frame-Versatz werden nicht gleichgesetzt; keine neue Evidenz oder Schicht.

- **6.11.2026, Feld-/Port-Datenblatt (Arbeitsnotiz):** Offene-Probleme erläutert die lokale Port-Auslesung, fehlende Skala/Orientierung des reduzierten Registers und die Trennung von nullartigem Feld, leerem Port und vollständigem Nullfeld. Keine neue Rechnung oder nummerierte Schicht.

- **6.11.2026, erstes OP5-Route-Datenblatt (Arbeitsnotiz):** Offene-Probleme und Hinweise-fuer-LLMs trennen das abstrakte Quelle–Rückweg-Schema von einer konkreten nativen Instanz und kennzeichnen Suchumfang sowie offene physikalische Brücke.

- **6.11.2026, Arbeitsnotiz nach r05 (keine neue Schicht):** Offene-Probleme, Gesamtbild und Hinweise-fuer-LLMs geben die beauftragte Aussetzung der historischen OP5-Auslöschungsgrundlage und die neue Messgrößen-/Auslesefrage wieder. Frühere Kriterien, Guards und Status von H96/H97 bleiben bestehen.

**6.11.2026, Anleitungen modellunabhängig:** Hinweise für LLMs um die Liste der Anleitungen in `notes/anleitungen/` ergänzt (Sitzungsstart und -übergabe, Hypothesentest, Runde, OP5, Wiki, `tools/qs.py`, Zenodo); sie gelten für Claude, ChatGPT und Codex gleich.

**2.11.2026, Layer r71:** Forschungsstand, Forschungslinie, Offene Probleme (OP5), Vorhersagen und Tests (H49, H50), Inhalt und Content overview um die Struktur des OP5-Vergleichssystems und die Polarwinkel-Eichsymmetrie ergänzt; Stand-Zeilen auf r71.

**2.11.2026, Layer r70 und Inhaltsseiten:** Neue Seiten [Was im Companion steht](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Inhalt) (mit englischer Fassung [Content overview](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Content-overview)), [Forschungslinie](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungslinie), [Vorhersagen und Tests](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Vorhersagen-und-Tests) und [Offene Probleme](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Offene-Probleme). Dokumentführer (DE/EN) in den Stationen 5–8 um Inhaltsangaben ergänzt. Forschungsstand um r70 ergänzt; der in r69 genannte Wert 1,689 korrigiert (richtig 1,686953). Regel „Inhalt wiedergeben, nicht nur verweisen“ aufgenommen.

**28.10.2026, Quelle ins Hauptrepository verlegt:** Seiten liegen jetzt unter `wiki/` und werden per Workflow ins Wiki gespiegelt, damit Wiki-Änderungen mit den Repository-Änderungen über Pull Requests laufen.

**28.10.2026, Layer r69:** Patches für r66–r68 eingespielt (lagen seit dem 25.10. lokal). Forschungsstand um einen OP5-Abschnitt zur Einbindung der Arbeitsserie vom 25.–27.10. ergänzt; Stand- und Layerangaben auf Commit b12adf5 und r69 gesetzt. Im r67-Eintrag den versehentlich ersetzten Commit wieder auf c4df998 gestellt.

**25.10.2026, Layer r68:** Forschungsstand um die unabhängige Nachrechnung ergänzt (U(1)- gegen SU(2)-Zählung); Stand- und Layerangaben auf Commit f2de387 und r68 gesetzt.

**25.10.2026, Layer r66:** Forschungsstand korrigiert: Der Widerspruch `thm:k-values` gegen `thm:frame-offset` stammt aus v4.9.0-r09 und ist dort aufgelöst; r66 holt die Zitierung nach. Hinweis zum lokalen Frame-Faktor ergänzt. Quellenstand: Merge von PR #43 (ce264ba).

**25.10.2026, Layer r67:** Forschungsstand um die Prüfung von `rem:einstein-blunder` ergänzt; Stand- und Layerangaben auf Commit c4df998 und r67 gesetzt. Fundstellen geprüft; keine mathematischen Manuskriptänderungen durch das Wiki.

**25.10.2026, Formelsatz und Lesefluss:** Deutscher und englischer Dokumentführer als gemeinsamer Weg für Menschen und LLMs überarbeitet; technische Hinweise als Anmerkungen markiert. Formeln in beiden Lesewegen, beiden Koide-Beispielen und im Forschungsstand auf LaTeX-Satz umgestellt. Mathematische Aussagen und Quellenstand beibehalten.

**25.10.2026, Leseweg-Erweiterung:** Acht Lernstationen mit Zielen, Erklärungen, Abschnittslinks und Kontrollfragen; Koide-Rechenbeispiel; englische Begleitfassungen und englischer Einstieg. Deutsch bleibt Hauptfassung. Quellenstand unverändert 64973ef. Quellenpfade und interne Verweise geprüft; Lehrrechnungen separat nachgerechnet. Keine mathematischen Manuskriptänderungen.

**25.10.2026:** Erstbefüllung mit Leseweg, Versions- und Quellenkarte, Forschungsstand, Begriffen und LLM-Hinweisen. Quellenbasis: Hauptrepository-Commit `64973efe8409cfd2ae985fbbd17b4ebc95845780`. Keine Release-Payloads oder mathematischen Quellen geändert; kein neuer Beweisaudit durchgeführt.

11.11.2026: Technischen Zwei-PDF-Build als abgeschlossen eingeordnet; offene fachliche Prüfung und Release-Schritte im Forschungsstand nachgezogen.

11.11.2026: Fachliche Selbstprüfung der vollständigen englischen Physikfassung dokumentiert, mit Quellen-/Prämissengrenzen und unveränderten Guards.

11.11.2026: v5-Entwurfsmetadaten und Änderungsübersicht ergänzt; lokalen Zwei-PDF-Trockenlauf und noch offene finale Payload-Schritte dokumentiert.

11.11.2026: Review-Präzisierungen in beiden Sprachen sowie erneute lokale Builds und Sichtprüfung dokumentiert.

11.11.2026: Englische Upload-Auswahl des Autors festgehalten; Quellen-/Datenbankpaket und vollständigen lokalen Trockenlauf dokumentiert.

11.11.2026: Inhaltliche Wiederaufnahme von OP3 dokumentiert; historische Koide-Frage, Hüllenverträglichkeit und heutige Operatorroute getrennt, keine Änderung eines Guards.

11.11.2026: Vier innere Operatorterme und die zusätzliche Invarianzpflicht des Drei-Seed-Raums dokumentiert; analytische Gegenprobe, kein Parameterfit oder OP-Abschluss.

12.11.2026: Farbtriplet-/Generationenprüfung mit direkter Kommutantenrechnung ergänzt; Grenzen der neutralen Closure und vorhandene alternative Sloträume dokumentiert.

12.11.2026: Vorhandene Trialitäts-/Hopfroute gegen den linearen Generationenraum abgeglichen; farbfesten Umgebungsraum und zweiphasigen Konfigurationsraum getrennt.

12.11.2026: Lambda-Längenvorgabe, dissipative Stringrelaxation und offene Anschlussfrage für Version 5 dokumentiert; kein OP-Abschluss.

12.11.2026: PR #100 integriert; v5-Reservierung und offene Frage in beiden englischen Ausgaben dokumentiert.

12.11.2026: Vom Autor veröffentlichte v5.0.0 öffentlich geprüft; Dateiintegrität und Vorschau bestätigt, ausstehende GitHub-Nacharbeiten benannt.

12.11.2026: Öffentliche Einstiegsseiten und Zitation auf v5.0.0 umgestellt; GitHub-Tag an den veröffentlichten Paketquellstand gebunden.

12.11.2026: Rückwärtssuche zur Stringrelaxationsfrage in Forschungsstand ergänzt (notwendige Bedingungen, Maxwell-Klasse bei fester Außenlänge ausgeschlossen, drei verbleibende Wege); Forschungsschicht nach v5.0.0, kein OP-Abschluss.

12.11.2026: Weg W-b in Forschungsstand ergänzt (Quellensuche negativ; kubisches Kraftgesetz gibt Brannen-Form mit freier Phase, Rückführung auf r44.1(e)); kein OP-Abschluss.

12.11.2026: Quellensuche zur Koide-Phase in Forschungsstand ergänzt (Phase als Verhältnis ρ-ungerade/ρ-gerade, ältere Bausteine ρ-symmetrisch, übersehenes Vorwissen zu W-b nachgetragen); kein OP-Abschluss.

13.11.2026: Erkundung zur ρ-ungeraden Platzkopplung aus der Trialitätsform in Forschungsstand ergänzt (Quarks: Brannen-Form mit freiem Winkel in der Ebene (1, e₇); Leptonen: keine Kopplung); Kandidat, kein OP-Abschluss.

13.11.2026: Erkundung zur Platzkopplung auf dem vollen Dixon-Raum in Forschungsstand ergänzt (Sektorformel für e, ν, u, d; zwei freie Winkel; Spiegelung Leptonen/Quarks; einfachste Form passt nicht zu r11); Kandidat, kein OP-Abschluss.

13.11.2026: Nachtrag zur Dixon-Platzkopplung in Forschungsstand (Verbinderblock r44.1(b) getroffen, Sektoren an Idempotenten, Hyperladung erlaubt nur einen Umlaufsinn, K ≤ 1/2); kein OP-Abschluss.

13.11.2026: Nachtrag 2 zur Dixon-Platzkopplung in Forschungsstand (Rückweg über Dixon-konjugiertes Element eichinvariant, Element trägt bei einem Dublett keine Phase; Phase = relative Phase zweier freier Kopplungskonstanten); kein OP-Abschluss.

13.11.2026: Weg C in Forschungsstand ergänzt (vier Generationenträger mit heutigem Stand; r33-Labels nicht ladungsinvariant; Modell I ohne Vorhersage; Korrektur: r53 als Vorbefund der Kopplungsabschnitte); kein OP-Abschluss.

13.11.2026: Erkundung zur Eigenwert-Auslesung der Platz-Gram-Matrix in Forschungsstand ergänzt (K = (1+2ρ²)/3, Bogen aus Positivität, Rang = Zahl der Massen, Torus-Mittel 2/3); Auslesung ist Annahme, kein OP-Abschluss.

13.11.2026: Nachtrag zur Eigenwert-Auslesung (Bedingung für Neutrinos durch H2 bereits beantwortet; in der Gram-Lesart mit bekannten Massendifferenzen nicht erfüllbar); keine neue H-Nummer.

13.11.2026: Indefinite Form im neutralen Sektor und Test H99 in Forschungsstand und Vorhersagen-und-Tests ergänzt (H99a verträglich, nicht blind; H99b nicht entscheidbar; Spannung mit JUNO nachträglich genannt); kein OP-Abschluss.

13.11.2026, nachmittags: H99b mit der NuFIT-6.1-Primärtabelle entschieden (verträglich, +1,80σ, nicht blind) in Forschungsstand und Vorhersagen-und-Tests nachgetragen; Ersatzrechnungen aus Sekundärwerten als überholt markiert; kein OP-Abschluss.

13.11.2026, abends: Erkundung zum Verlauf der NuFIT-Werte 2012–2025 mit Grafik in Forschungsstand ergänzt (R lag 2013/14 nur wegen des damals niedrigen Δm²₃₁ beim H99-Wert); kein Test, kein OP-Abschluss.

13.11.2026, abends: Erkundung der Varianten zu H99 (drei Ideen, 24-Varianten-Raster, nachträglicher Kandidat „H99 bei einer Skala M_Z“, +0,16σ) in Forschungsstand ergänzt; nicht blind, kein Test, kein OP-Abschluss.

13.11.2026, spät: Nachtrag zur Skalenfrage in Forschungsstand (M_Z nicht ausgezeichnet; Wahl Polmassen oder Kopplungen; Grund und Gegengrund); kein Test, kein OP-Abschluss.

13.11.2026, spät: Nachtrag Koide-Spannung (Pol-Koide als Zufall unwahrscheinlich; Sumino-Weg rechnet die Neutrinos an die Daten heran, nicht nativ) in Forschungsstand; kein Test, kein OP-Abschluss.

13.11.2026, spät: Nachtrag Exponent c (mit PMNS-Mittelung c ≈ 1,7–1,8; c = 1 +0,7σ) und Familiensymmetrie (keine native Eichsymmetrie; Platzindex-U(3) der Gram-Matrix als einziger stetiger Kandidat) in Forschungsstand; kein Test, kein OP-Abschluss.

13.11.2026, spät: Nachtrag c als Integral (c = 1,8 ± 1,0; c = 1 verträglich, bei Sumino c = 1) in Forschungsstand; kein Test.

13.11.2026, spät: Erkundung Eichung der Platzindex-U(3) in Forschungsstand (Bosonenmassen s_i und (s_i+s_j)/2; Auslesung A verlangt α_F = 8α, Auslesung B ist Sumino mit 4α); kein Test, kein OP-Abschluss.

13.11.2026, spät: Nachtrag Auslesung A oder B (Entscheidung A; Sumino-Bedingung hängt am Feldtyp) in Forschungsstand; kein Test, kein OP-Abschluss.

13.11.2026, spät: Nachtrag zwei Tripel und Zwei-Sonden-System (Ψ₁/Ψ₂ als L/R-Tripel, T₁₂ als Massenblock, α_F = 4α) in Forschungsstand; kein Test, kein OP-Abschluss.

13.11.2026, spät: Nachtrag Neutrino-Block L-L (Ω₁, c = 1, negative Wurzel bei Signatur (2,1); Seesaw und Tensorprodukt ausgeschlossen; offene Bedingung an η) in Forschungsstand; kein Test, kein OP-Abschluss.

13.11.2026, abends: H100 vorab in Vorhersagen-und-Tests und Forschungsstand eingetragen; Erkundung Form η (Brannen-Phase = Bargmann-Phase/3, H99 als Drehung um π/4, Ausschlüsse) in Forschungsstand; kein OP-Abschluss.

13.11.2026, abends: Nachtrag Paar-Phase (Fluss π/4 durch das Platzdreieck; native Phasen geben nur Vielfache von π/6; π/4 als Bargmann-Phase eines koplanaren Koide-Tripels) in Forschungsstand; Formulierung zur bilinearen Phase berichtigt; kein OP-Abschluss.

13.11.2026, abends: Nachtrag π/4 = (3/2)·π/6 in Forschungsstand (Lesart drei Kanten mal Spinor-Halbierung; 3ρ² und 1/K nur punktuell); kein OP-Abschluss.

13.11.2026, abends: Nachtrag Spinor-Transport (raumzeitlich ausgeschlossen; innerer Transport verlangt q_L − q_R = 1/2, nachträglich = Hyperladung des Higgs) in Forschungsstand; kein OP-Abschluss.

13.11.2026, abends: Nachtrag Dixon-Sektorphase (Struktur hyperladungsgebunden, Zahl mit nativen Phasen nicht erreichbar, Spiegelung widerspricht Quarks) in Forschungsstand; kein OP-Abschluss.

13.11.2026, abends: Nachtrag halbe Ladungsdifferenz (Verbinder-Hyperladung: Weinberg HH gegen H gibt π/12; Dirac H̃ gibt π/6 wie Dixon) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Nachtrag Mechanismus (Holonomie J^y; Rand-Tripel = Oktanten-Tripel dreier Qubits mit Phase π/4; Kandidat zusätzliches Higgs-Dublett, Hindernis r33) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Erkundung Oktanten-Tripel im Hopf-Träger von r15 in Forschungsstand (symmetrischer Punkt als Q_em-verträglicher Transport, magischer Winkel gibt Rand-Tripel; r33-Hindernis entfällt); kein OP-Abschluss.

13.11.2026, spät: Nachtrag magischer Winkel (gleichwertig mit orthonormalen Platzrichtungen; Farb- bzw. Ladungsanteile; neutraler Teil mit Signatur (2,1) ohne exakten Oktanten) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Nachtrag Lorentz-Fassung (Lorentz-Qubit ohne Koide-Tripel; in (2,1) keine native Zeitachse) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Erkundung neutrale SU(2) (Suminos SO(3)-Vektorindex trägt die Generationen auf orthogonalen Achsen; nur Spin 1/2 gibt Koide und π/4) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Nachtrag neutrale SU(2) gesucht (Schur: nur Familien-Symmetrie; in U(3) kein Vektor-mit-Spinor; zweite Familien-SU(2) nötig) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Nachtrag Feldsuche (Dixon-Raum ohne neutrale SU(2); ν^c-Kondensat gibt kein Koide; Erweiterung nötig) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Prüfung der Feldsuche (stetige SU(2) nicht nötig; Hurwitz-Einheit, 2T, A4; Sedenion-Ebene (e7, e15) als neutrales Dublett, Bezugszustand fehlt) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Erkundung Bezugszustand in den Sedenionen (farbneutrale Quaternionen span(1,e7,e8,e15), Raumdiagonale gibt Oktant; Ladung als Hindernis) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Nachtrag Ladung auf die Sedenionen fortgesetzt (keine ψ-verträgliche Fortsetzung; Drehung um e7 kein Automorphismus, e8/e15 geladen) in Forschungsstand; kein OP-Abschluss.

13.11.2026, abends: Erkundung Ladung über e8 (ψ- und farbverträgliche Ladung bis auf Vorzeichen eindeutig; farb- und ladungsneutrales Qubit span(1+ie8, e7−ie15); Bezug unter dem magischen Winkel nicht nativ) in Forschungsstand; kein OP-Abschluss.

14.11.2026: H103 (widerlegt) und Nachtrag R_f (Rechtsmodul, Pauli-Tripel, Treffer analytisch erzwungen) in Forschungsstand und Vorhersagen-und-Tests; kein OP-Abschluss.

14.11.2026: Erkundung Generationen unter Q_* (zwei vollständige Generationen; ψ-Sektoren keine Generationen; ψ als Phase innerhalb der Generationen; N = Raum zweier Neutrino-Flavours) in Forschungsstand; kein OP-Abschluss.

14.11.2026: Regel „gemergte Zweige löschen“ (AGENTS.md) in Hinweise-fuer-LLMs.

15.11.2026: Regel „Versionsverwaltung“ (AGENTS.md, Dauerauftrag) in Hinweise-fuer-LLMs.

14.11.2026: Erkundung Hurwitz-Einheiten auf N (2T-Dublett nativ; Bezug = Eigenzustand einer Hurwitz-Einheit der Ordnung 3; ψ normalisiert 2T nicht) in Forschungsstand; kein OP-Abschluss.

14.11.2026: Platzhalter-Methode an CT-001 (Einheit bei γ/2: κs = 1/2 aus minimaler Dirac-Phase; Rest: Raumwinkel = γ_M) in Forschungsstand; kein OP-Abschluss.

14.11.2026: CT-001 Schritt 2 (Sektor: Fläche gegen Winkel; drei Konventionen = drei Messweisen eines Sektors; ½ aus A = r²θ/2) in Forschungsstand; kein OP-Abschluss.

14.11.2026: CT-001 Schritt 3 (γ_M als Winkel: Wert aus der Zählregel, Bedeutung aus dem Unruh-Bild r10.1; offen: Kopplung an einen Radianten) in Forschungsstand; kein OP-Abschluss.

14.11.2026: I1 verfolgt (String-Brücke zur Punktierung; eine Lichtquerung gibt γ_M/2) in Forschungsstand; kein OP-Abschluss.

14.11.2026: CT-001 und CT-002 im Gegenterm-Register eingetragen (H102 erbt sieben Guards, Blindheit not_blind) in Forschungsstand und QAM (DE/EN); kein OP-Abschluss.

14.11.2026: Erkundung T11/QAM-Shift zu CT-002 (kein Grund für eine Querung; Suche ruht) in Forschungsstand; kein OP-Abschluss.

14.11.2026: Gegenterm-Register Phase 2 (LaTeX-Anhang, Guard-Vermerke, harte Exportprüfung) in QAM (DE/EN).

14.11.2026: CT-003 (Ladungsachse e8) eingetragen, Platzhalter-Bilanz in Forschungsstand und QAM (DE/EN); kein OP-Abschluss.

14.11.2026: Erkundung Rechtswirkung von H_n auf ganz C⊗S (native Familien-su(2), Generationen als Dublett, getrennt für Leptonen und Quarks; Oktant in erster Form; nur zwei Generationen) in Forschungsstand; kein OP-Abschluss.

14.11.2026: Erkundung Majorana-Vektor auf N (native Form verschwindet; reelle Richtung = zwei gleiche Massen, Nullvektor = eine Masse; ψ-fest nur M₁₁; 2/3 nur mit freiem Mischwinkel) in Forschungsstand; kein OP-Abschluss.

14.11.2026: Erkundung dritte Generation als Singulett (S ⊕ O gegen O³: farbig gleich, neutral eine Ebene verschieden; e8-Ladung nicht τ-symmetrisch; Weg B hat τ-symmetrisches 2 + 1, aber nur S3 und K = 1/2) in Forschungsstand; kein OP-Abschluss.

14.11.2026: Erkundung Achse auf dem τ-Dublett (monomiale Slotoperationen, A4 und slotweise Trialität geben keinen magischen Winkel; Profil mit dem jetzigen Bestand nicht erfüllbar) in Forschungsstand; kein OP-Abschluss.

14.11.2026: Runde v4.10.0-r13 (Statusvermerke zum neutralen Qubit und zur zweiten Familienstruktur; Berichtigung zu r12.4(c); Vorzeichen des Paarkanals r82.4) in Forschungsstand, Forschungslinie, Offene-Probleme, Inhalt und Content-overview; Stand-Zeilen auf r13.

14.11.2026: Gesamtbild auf den Stand nach v4.10.0-r13 gezogen (Arbeitsstand r06 bis r13, Mindmap, Thesen T5 bis T9, T11, T14, T15, Dokumentkarte Block I, Entwicklung 13 bis 19, Baseline v5.0.0); ältere Arbeitsnotizen bleiben stehen.

14.11.2026: Vorhersagen-und-Tests: H100 und H102 in die Tabelle der offenen Vorhersagen gesetzt; die Zeilen unter den abgeschlossenen Tests bleiben mit Verweis stehen.

14.11.2026: H104 (widerlegt, Robustheit von H98 bei freiem Flächenspektrum) in Vorhersagen-und-Tests, Forschungsstand, Offene-Probleme und Gesamtbild; Erkundung Fourier-Transformation der Slots (2T mit magischem Winkel, nicht blind) in Forschungsstand und Offene-Probleme; kein OP-Abschluss.

13.11.2026, spät: Runde v4.10.0-r12 (Statusvermerke) in Forschungslinie, Inhalt, Content-overview, Offene-Probleme und Forschungsstand; Fäden Potential und T₁₂ in Forschungsstand.

13.11.2026, spät: Nachtrag Auswahlprinzip (Koide als qubitartige Treue; Mittelwert erklärt die Genauigkeit nicht) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Rückwärtssuche Auswahlprinzip (Elektronmasse = Abstand vom Qubit-Oktanten; zwei Zahlen festzulegen) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Herleitungsversuch (K = (1 + cos²β)/2; in A4 einziger Wert 2/3; Elektronmasse als A4-Bruch) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: H101 (Maske hebt Elektron) in Vorhersagen-und-Tests und Forschungsstand eingetragen (widerlegt, Sylvester; Nebenrechnung lineare Form); kein OP-Abschluss.

13.11.2026, spät: Nachtrag andere Anhebung (nur Fluss erhält Koide; nötiger Fluss 2/3 rad; Kreis zum historischen OP3) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Erkundung Fluss 2/3 rad (kein Mechanismus; Scan-Treffer ΔΦ = γ_BI/2, nachträglich, verlangt m_τ = 1777,13 MeV) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: Nachtrag Mechanismus-Suche für ΔΦ = γ/2 (γ_M nativ; Literatur-Lesarten mit unbegründeter Einheit) in Forschungsstand; kein OP-Abschluss.

13.11.2026, spät: H102 vorab (m_τ = 1777,134 MeV) in Vorhersagen-und-Tests und Forschungsstand eingetragen.

13.11.2026, spät: Nachtrag Holonomie-Fluss-Paarung (γ m als Fläche und Phase; γ/2 nur mit Einheit 8πGħ und |m|) in Forschungsstand.

**19.11.2026, OP5-Strahlungseinfang:** Coulomb-Einfang, Paarzahlbilanz und offene Stabilität im Wiki nachgezogen.

**19.11.2026, OP5-Paarstabilität:** Artenzahlen, Zerfallskanäle, Mindestbelegung für B−L und Anomalie der gemeinsamen Eichung nachgezogen.

**19.11.2026, OP5-Sechserbindung:** Induktiver Bindungsnachweis, niedrigste Fragmentationsschwelle und anomale J-Beimischung nachgezogen.

**19.11.2026, OP5-Beta-Zerfall:** Anomaliefreie Vergleichsfeldliste, Ladungsbilanz des Beta-Kanals und Coulomb-Bindungsobergrenze nachgezogen.

**19.11.2026, OP5-Protonverband:** Fragmentationsschwellen, Induktion für vier Antineutrinos und schwache Rückumwandlung nachgezogen.

**19.11.2026, OP5-Massenbudget:** Massenobergrenze des Protonverbands und baryonenfreier Ladungskandidat nachgezogen.

**19.11.2026, OP5-Neutrinopaar:** Getrennte Erhaltungsgrößen, schwache Neutralströme und Massenbilanz des baryonenfreien Vergleichs nachgezogen.

**19.11.2026, OP5-Rückstoß:** Elastischer Formfaktor, spektrale Untergrenze für Anregung und Aufbruch sowie Einordnung an direkter Suche nachgezogen.

**19.11.2026, OP5-Singulettpaar:** Ladungsformfaktor, inelastische Schwelle und langreichweitige J-Kraft auf Wasserstoff nachgezogen.

**19.11.2026, OP5-Endliche-Reichweite:** Stückelberg-Vergleich, Spektralschranken, Einfangschwelle und kurzreichweitige Beiträge nachgezogen.

**19.11.2026, OP5-Wasserstoffspektrum:** Kontaktfreie Spektralkombination, Vergleich mit CODATA und Geltungsgrenzen des linearen J-Beitrags nachgezogen.

**19.11.2026, OP5-Myonmoment:** Schleifenbeitrag, notwendige Einfang- und Anregungsschwellen und sichtbare Kopplungen nachgezogen.

**19.11.2026, OP5-Neutron–Blei:** Elektromagnetische Abstimmung, repulsive Streulängenuntergrenze und Vergleich mit Blei-208 nachgezogen.

**19.11.2026, OP5-Kernrandabstimmung:** Inverser Wronskianvergleich, Bethe-Integral und offene Mehrkanalprüfung nachgezogen.

**19.11.2026, OP5-Thermische-Streuung:** JENDL-Vergleich bei endlicher Energie und notwendiger innerer Randpol nachgezogen.

**19.11.2026, OP5-Gemeinsamer-J-Strom:** Positive Vektorsumme, Isotopendifferenz und unabhängige Ladungsrichtung nachgezogen.

**19.11.2026, OP5-Neutrale-Feldantwort:** Lokale Feldstärkekopplung, Bindungsantwort und offene Normierung nachgezogen.

**19.11.2026, OP5-Ensembleantwort:** Homogene Modengleichung, Dichte-Kopplungs-Degenerierung und bedingte Poisson-Inversion nachgezogen.

**19.11.2026, OP5-Gravitationsabgleich:** Kreuzspektren, korrelierte Materie und bedingte Tracer-Projektion nachgezogen.

**19.11.2026, OP5-Wellenauslese:** Geometrische Optik, Born-Winkelantwort und notwendige Phaseninformation nachgezogen.

**19.11.2026, OP5-Tensorkopplung:** Feld- und Gesamttensorabgleich, Laufphase und Vorwärtsamplitude nachgezogen.

**19.11.2026, OP5-Metrischer-Abgleich:** Gemeinsamer Lichtkegel, masseloser Austausch und Ricci-Feldumdefinition nachgezogen.

**19.11.2026, OP5-Tensorvermittler:** Massiver Baumabgleich, Kopplungsmatrix und Quellenerhaltung nachgezogen.

**20.11.2026, OP5-Differenzphase:** Gemeinsame sichtbare Quellkopplung, Laufzeitvergleich und longitudinale Quellen nachgezogen.

**20.11.2026, OP5-Longitudinaler-Abgleich:** Gemischter Propagator, D-Spur und freie Ausbreitung bei ungleichen Gewichten nachgezogen.

**20.11.2026, OP5-Doppelte-Laufzeitdifferenz:** Übertragungsphasen, endliche Reichweite und Endpunktfehler nachgezogen.

**20.11.2026, OP5-Transversale-Massenmodulation:** Dreidimensionale Yukawa-Projektion, Strahlgewicht und Modulation bei gleicher Gesamtmasse nachgezogen.

**20.11.2026, OP5-Tomographie:** Positive Gegenfamilie, Vakuumkriterium und Zweimoden-Kalibrierung nachgezogen.

**20.11.2026, OP5-Gravitative-Reichweitenkalibrierung:** Partielle Kreuzspektren, Zweiskalen-Abgleich und Poltest nachgezogen.

**20.11.2026, OP5-Mehrpolrekonstruktion:** Dividierte Differenzen, Rang, Polmassen und Fehlergrenzen nachgezogen.

**20.11.2026, OP5-Kontakttermrekonstruktion:** Ankerdifferenzen, Polabgleich und Fehlerschranke nachgezogen.

**20.11.2026, OP5-Polauflösung:** Nahe Polpaare, Rangdeterminante und Restschranke für schwere Pole nachgezogen.

**20.11.2026, OP5-Minimax-Kontaktterm:** Exakter Reziprokenfehler, Alternationspunkte und notwendige Messpräzision nachgezogen.

**20.11.2026, OP5-Zweipolvergleich:** Angepasster Einzelpol, Ranguntergrenze und synthetisches Beispiel nachgezogen. Fünf alternierende Stützstellen und ein mit rationaler Rechnung geprüfter Kandidat grenzen den Minimax-Abstand ein. Die allgemeine Konstruktion bestimmt den eindeutigen optimalen Einzelpol für zwei gleichsignierte Pole und beliebigen Kontaktgrad. Für gegenläufige Gewichte sind die endlichen und die beiden Grenzregime klassifiziert. Die gleichsignierte Reduktion von $r$ auf $r-1$ Pole und die minimale Zahl exakter Stützstellen sind hergeleitet. Die globale Konvergenz der Fixpunktiteration ist bewiesen und das Drei-Pol-Beispiel rational eingeschlossen. Der gewichtete Abgleich liefert die Trennschwelle auch bei unterschiedlichen Fehlerhalbbreiten entlang des Intervalls. Der Fehler auf vorgegebenen Stützstellen ist als Eigenwertformel hergeleitet und an einem festen Raster rational geprüft. Die Fortsetzung bestimmt den exakten Fehler größerer Raster aus geeigneten Teilmengen und prüft ein Zehn-Punkte-Beispiel. Der direkte Test aus Messwerten und Fehlerbalken ist hergeleitet und an einem gestörten Datensatz rational geprüft. Gekoppelte Kalibrierfehler werden über Eckmatrizen geprüft. Die Auswirkung einer gemeinsamen quadratischen Drift ist rational eingeschlossen.

**20.11.2026, OP5-Kalibrierprofile:** Physikalische Profilformen für den statischen J–Gravitations-Quotienten und Profilrechner mit Restschranke ergänzt.


**24.11.2026, Runde v4.10.0-r60:** Trialität, Familien-SO(3) und A₄ (k275–k277, H127) in Forschungsstand, Forschungslinie, Gesamtbild, Inhalt, Content-overview, Vorhersagen-und-Tests und Offene-Probleme eingetragen. Artikel ziehen später nach (Entscheidung des Autors).

**25.11.2026, Test H128:** Kollaps beim Hilbert-Shift HS(4) (k283) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H130:** Ladungsrichtung und Verdopplungseinheit (k258) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Erkundungen k259, k260:** Vollständigkeit zu H130 und drei Kopien auf drei Plätzen in Forschungsstand und Offene-Probleme eingetragen. Artikel unverändert.

**25.11.2026, Test H131:** S₄ mit Ladung als verallgemeinerter CP (k261) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Erkundung k262:** Träger der Neutrinos (komplexes Triplett oder Realteil) in Forschungsstand und Offene-Probleme eingetragen. Artikel unverändert.

**25.11.2026, Test H134:** Frame-Korrektur auf die TM1-Klasse (k263) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H137:** Bandschaltung auf Überlagerungen (k310) in Forschungsstand und Vorhersagen-und-Tests eingetragen. Kein OP berührt, Artikel unverändert.

**25.11.2026, Tests H138, H139:** Generationszahl aus den Sedenionen (k321, k322) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert (Marc 24.11.: Artikel später nachziehen).

**25.11.2026, Test H140:** Kopien als Generationen (k323) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H141:** Vierte Generation aus dem Rest (k324) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H142:** Vier Kopien auf HS(5) (k325) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Quanten-Coprozessor (Plan und Baustufe 0):** Die deutsche und die englische Inhaltsübersicht nennen Bauplan, Band als Eingabe, GPU- und FPGA-Ausführung, die Grenze der Kompression und die geprüfte Zwei-Qubit-Einheit. Kein Forschungsbefund, Artikel unverändert.

**25.11.2026, Test H143:** Fünf Kopien auf HS(5) (k326) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H144:** Rest-Generation und Sektoren (k327) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H145:** Rest-Generation als HS(0) (k328) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Tests H146, H147:** Massen aus den Kopien (k329) und HS(0)-Linie als Graviton (k330) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H148:** Diagnose der Massenwerte (k331) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H149:** Was θ = π/4 und δ = 2/9 festlegt (k332) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H150:** Vorzeichen von 2a − b aus der Feldgleichung (k333) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H151:** Koide-Verschiebung gegen 2/9, Setzungen und Frame (k334) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H152:** Erweiterter skalenfreier Ansatz (k335) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H153:** 1:2-Normierung (k336) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H154:** Schleife über {1, U} und Abweichung von ⅔ (k337) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**25.11.2026, Test H155:** Skala als Setzung (k338) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H156:** Gleiche Massenterme (k339) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Runden v4.10.0-r62 und r63:** Sedenion-Kopien und Rest-Generation (H138–H147) sowie Koide-Punkt als Fixpunkt des Frame-Tauschs (H148–H156) in Forschungsstand, Forschungslinie, Gesamtbild, Inhalt, Content-overview, Vorhersagen-und-Tests und Offene-Probleme eingetragen. Physik-Paper und Preprint noch nicht nachgezogen.

**26.11.2026, Tests H157 und H158:** Postulat J und δ (k340) sowie Albert-Algebra und δ (k341) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert; die Träger-Tabelle im Physik-Paper ist noch nicht nachgezogen (später, mit Runde im Companion).

**26.11.2026, Test H166:** Phase der Nebendiagonale (k359) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H167:** Skala als Setzung, Konjugationsterm gegen Spin-1-Term (k362) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H168:** Skala und Sektoren (k363) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H169:** Projektor und Ladungsmischung (k364) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H170:** c mal −i, Minkowski-Ebene (k365) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H171:** Achteldrehung und r13 (k366) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H172:** Quarks als Prüfstein (k367) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H173:** Drehwinkel der Mischung aus dem Spektrum (k368) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Erkundung k369:** Abweichung bei θ₁₃ beziffert und vier mögliche Quellen eingegrenzt; in Forschungsstand und Offene-Probleme eingetragen. Vorhersagen-und-Tests unverändert (kein Test). Artikel unverändert.

**26.11.2026, Test H174:** Beimischung der neutralen Form (k370) in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H175 mit k372, k373:** Term aus der Ladungsrichtung, Eingaben einzeln, stochastische Suche in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Vorab-Notiz H176 und Erkundung k374:** Ein-Zahl-Kandidat festgeschrieben; Konfigurationen je Sektor und HS-Stufen in Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests eingetragen. Artikel unverändert.

**26.11.2026, Test H177 (k375):** Phasenhalbierung widerlegt; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert.

**26.11.2026, Erkundung k376:** Quarks einzeln justiert; Forschungsstand und Offene-Probleme ergänzt. Artikel unverändert.

**26.11.2026, Test H178 (k377):** Farbe und Frame-Tausch; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert.

**26.11.2026, Erkundung k378:** Farbanteil und Phase; Forschungsstand, Offene-Probleme ergänzt, Nachtrag in der Zeile H178 von Vorhersagen-und-Tests. Artikel unverändert.

**26.11.2026, Test H179 (k379):** Standarderwartung Up gegen Down; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert.

**26.11.2026, Erkundung k380:** HS-Stufe der Sektoren; Forschungsstand und Offene-Probleme ergänzt. Artikel unverändert.

**26.11.2026, Test H180 (k381):** K der Neutrinos; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert.

**26.11.2026, Test H181 (k383):** Zwei Lesarten des M-Zustands; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein neuer Befund für Physik-Artikel oder Preprint; r70 bleibt).

**26.11.2026, Erkundung k384:** Endliche Symmetrien der Sedenionen und Farbblöcke; Forschungsstand und Offene-Probleme ergänzt. Artikel unverändert (kein neuer Befund für Physik-Artikel oder Preprint; Einordnung und Einschränkung von k380).

**26.11.2026, Test H182 (k385):** Ladung als Unterscheidung von Up und Down; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**26.11.2026, Test H183 (k386):** Sektoren als Lösungen einer Feldgleichung; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**26.11.2026, Test H184 (k387):** Farbschwingungen um das Leptonvakuum in H₃(𝕆); Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**26.11.2026, Test H185 (k388):** Up und Down im komplexen Feld; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**27.11.2026, Test H186 (k389):** Ladungsterm für drei Generationen; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**27.11.2026, Test H187 (k390):** Adjunkte und Determinante gegen sechs Quarkmassen; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**27.11.2026, Test H188 (k391):** Ableitungsterme und Quarkmassen; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**27.11.2026, Test H189 (k392):** Bewegtes Vakuum und Quarkmassen; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**27.11.2026, Test H190 (k393):** Drehung in den Generationen und Quarkmassen; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund, der in Physik-Artikel oder Preprint steht).

**27.11.2026, Erkundungen k394 bis k396:** Übersicht der Stellgrößen, Renderschleife durch den HC, Bandwechsel, Lorenz-Vergleich, β_sym als Erwartungswert; Forschungsstand und Offene-Probleme ergänzt. Artikel unverändert (Erkundungen, kein Befund für Physik-Artikel oder Preprint).

**27.11.2026, Coprozessor Stufe 2 (Software), Fragenliste, Vorab H191:** Forschungsstand ergänzt; Bauplan um Zeile 2s ergänzt. Artikel unverändert (kein Befund).

**27.11.2026, Test H191, Erkundungen k398/k399:** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund für Physik-Artikel oder Preprint).

**27.11.2026, Test H192 (k400):** HS-Stufen auf der Sphäre; Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund).

**27.11.2026, Test H193 (k401):** Getrennte Felder je HS-Stufe gegen die Quarkmassen (widerlegt, zweite Gabel nach „Lesart wechseln“); Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein Befund für Physik-Artikel oder Preprint).

**27.11.2026, Test H194 (k402):** H188-Form mit unabhängiger Vorhersage (teilweise: gemeinsame Gestalt widerlegt, leptonische l_k spezifisch); Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (noch kein Befund für Physik-Artikel oder Preprint; Herleitung der Form offen).

**27.11.2026, Test H195 (k403):** Herleitung der H188-Form aus der Feldgleichung (teilweise: Nenner (l_i+l_j)² hergeleitet, Zähler l_k² feldgleichungs-fähig ab Grad 5 aber nicht vorhergesagt); Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (noch kein tragender Befund; Nenner-Herleitung vermerkbar, wenn der Strang weitergeht).

**27.11.2026, Test H196 (k404):** Ladungsterm und der Up/Down-Zähler-Split (teilweise: strukturell ja — ladungsungerades l_k² mit D≈B macht Up quadratisch/Down linear —, aber Umparametrisierung von H194, kein fester Kandidat); Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests ergänzt. Artikel unverändert (kein tragender Befund).

**27.11.2026, Erkundung k405:** Wie sähe ein HS(−1) aus (Vorzeichen, Körper mit einem Element, Rand als Ur-Seed); Forschungsstand und Offene-Probleme ergänzt. Artikel unverändert (Erkundung, kein Befund für Physik-Artikel oder Preprint).

**27.11.2026, Erkundung k407:** Rückkehr zum Typ von HS(−1) im Turm (HS(3), HS(11)); Berichtigung zur Periode aus k254; Forschungsstand ergänzt. Artikel unverändert (Erkundung, kein Befund für Physik-Artikel oder Preprint).

**27.11.2026, Fragenliste F16 bis F20:** Rotor mit 8 Stellungen und drei offene Fragen festgehalten (nicht gerechnet); Forschungsstand ergänzt. Artikel unverändert (kein Befund).

**27.11.2026, Erkundung k420:** Zwei Grafiken zu den Bändern auf der Sphäre (Lagen aus H192, Verformung mit gesetztem Spannungsgesetz); Forschungsstand ergänzt. Artikel unverändert (Erkundung, kein Befund für Physik-Artikel oder Preprint).

**27.11.2026, Test H209 (k421):** Spannungsgesetz der Bänder aus dem Überlapp; Forschungsstand ergänzt. Artikel unverändert (Geometrie-Test ohne Bezug zu Messdaten, kein Befund für Physik-Artikel oder Preprint).

**27.11.2026, Erkundung k422:** Ungleich lange Bänder auf der Sphäre; Forschungsstand ergänzt. Artikel unverändert (Erkundung, kein Befund für Physik-Artikel oder Preprint).

**27.11.2026, Test H210 (k423):** Paargewicht aus der Zahl der Wiederholungen (widerlegt), Bilanz der Setzungen nach H192/H209/H210; Forschungsstand und Vorhersagen-und-Tests ergänzt. Artikel unverändert (Geometrie-Test ohne Bezug zu Messdaten).

**27.11.2026, Test H211 (k424):** Bänder um einen festen Schritt gedreht (widerlegt; freie Größe ist die Neigung der Achse); Forschungsstand und Vorhersagen-und-Tests ergänzt. Artikel unverändert (Geometrie-Test ohne Bezug zu Messdaten).

**27.11.2026, Quanten-Coprozessor synthesefest:** Deutsche und englische Inhaltsübersicht nennen die Yosys-Prüfung in der CI und die Konfigurationsregister (Laufzeitgrenzen, Bank für unsichere Größen). Kein Forschungsbefund, Artikel unverändert.

**27.11.2026, Quanten-Coprozessor, Brücke zu Qiskit und Wolfram:** Deutsche und englische Inhaltsübersicht nennen die Brücke (OpenQASM ↔ Band, exakter Zustandsexport) und ihre Prüfung. Kein Forschungsbefund, Artikel unverändert.

**27.11.2026, Quanten-Coprozessor, Boot-Monitor:** Deutsche und englische Inhaltsübersicht nennen den Boot-Monitor mit portablem Programmabbild. Kein Forschungsbefund, Artikel unverändert.

**27.11.2026, Quanten-Coprozessor, Pipeline:** Deutsche und englische Inhaltsübersicht nennen die Pipeline mit Kontexten und die Taktmessung. Kein Forschungsbefund, Artikel unverändert.

**27.11.2026, Quanten-Coprozessor, Bandregister:** Deutsche und englische Inhaltsübersicht nennen das partitionierbare Bandregister mit eingebrannten Profilen. Kein Forschungsbefund, Artikel unverändert.

**27.11.2026, Quanten-Coprozessor, Rechenwerke je Band, √2-Form, Normwächter:** Deutsche und englische Inhaltsübersicht nennen die parallelen Rechenwerke je Band, die kanonische √2-Form und den Normwächter. Kein Forschungsbefund, Artikel unverändert.

**27.11.2026, Quanten-Coprozessor, Takt der Rechenwerke:** Inhaltsübersichten nennen den gemessenen Durchsatz zweier Pipelines am Bandregister (124 Mio. Gatter/s). Kein Forschungsbefund, Artikel unverändert.

**27.11.2026, Quanten-Coprozessor, Selbstjustierung:** Inhaltsübersichten nennen das Rückkopplungswerk (Fixpunkt, Halbierung, Markierung „angepasst“). Kein Forschungsbefund, Artikel unverändert.

**27.11.2026, Quanten-Coprozessor, Zustandsspeicher:** Inhaltsübersichten nennen den Zustandsspeicher nach ZFS-Vorbild. Kein Forschungsbefund, Artikel unverändert.

**02.12.2026, Test H339 (vierte Generation, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests nachgezogen.

**02.12.2026, Test H340 (steriles Teilchen, widerlegt):** Forschungsstand, Offene-Probleme und Vorhersagen-und-Tests nachgezogen.

**02.12.2026, Vorbereitung v5.9.0 (Runde v5-r05, Register v5.9.0):** Forschungsstand, Versionen-und-Quellen und Pruefbare-Vorhersagen ergänzt: Register v5.9.0 übernimmt alle Zeilen unverändert; Companion v5.9.0, Preprint 0.8.0, OOTF 1.5.0 und QAM-Paper 1.2.0 vorbereitet, nicht veröffentlicht.

**02.12.2026, Veröffentlichung v5.9.0:** Forschungsstand, Versionen-und-Quellen und Pruefbare-Vorhersagen auf „veröffentlicht“ gesetzt, DOIs der vier Werke eingetragen (Companion 24749833, Preprint 0.8.0 24749856, OOTF 1.5.0 24749857, QAM-Paper 1.2.0 24749832).

**04.12.2026, Vorbereitung v5.10.0 (Runde v5-r18, Register v5.10.0):** Forschungsstand, Versionen-und-Quellen und Pruefbare-Vorhersagen ergänzt: Register v5.10.0 übernimmt alle Zeilen unverändert, Beschreibung der Massenordnung nach H357; Companion v5.10.0, Preprint 0.9.0, OOTF 1.6.0 und QAM-Paper 1.3.0 vorbereitet, nicht veröffentlicht.

**04.12.2026, Veröffentlichung v5.10.0:** Forschungsstand, Versionen-und-Quellen und Pruefbare-Vorhersagen auf „veröffentlicht“ gesetzt, DOIs der vier Werke eingetragen (Companion 24830837, Preprint 0.9.0 24830838, OOTF 1.6.0 24830839, QAM-Paper 1.3.0 24830842).

**05.12.2026, Vorbereitung v5.11.0 (Runde v5-r28, Register v5.11.0):** Forschungsstand, Versionen-und-Quellen und Pruefbare-Vorhersagen ergänzt: Register v5.11.0 übernimmt 26 von 27 Zeilen unverändert, berichtigt den Quadranten der δ_CP-Zeile (Fehler, H469); Companion v5.11.0, Preprint 0.10.0, OOTF 1.7.0 und QAM-Paper 1.4.0 vorbereitet, nicht veröffentlicht.

**05.12.2026, Veröffentlichung v5.11.0:** Forschungsstand, Versionen-und-Quellen und Pruefbare-Vorhersagen auf „veröffentlicht“ gesetzt, DOIs der vier Werke eingetragen (Companion 24867351, Preprint 0.10.0 24867366, OOTF 1.7.0 24867378, QAM-Paper 1.4.0 24867382).

**06.12.2026, Companion-Runde v5-r29 (H478–H490, Karte der Setzungen, Wand zu M, Einbahn, getragene Zustände):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**06.12.2026, Artikel auf v5-r29 nachgezogen (Preprint, OOTF):** Forschungsstand (Abschnitt „Artikelstand v5-r29“) ergänzt; Artikel im Entwurf nach 0.10.0 bzw. 1.7.0, Fassungsnummern, DOIs und Register unverändert.

**06.12.2026, Companion-Runde v5-r30 (H491–H496, zwei Lesarten von β, Tau-Beziehung ohne Zählung, Abstand zu 2/9, ρ im vollen Modell):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**06.12.2026, Companion-Runde v5-r31 (H497–H502, Z2 für die volle Massenmatrix, Strom als Drehung, additive Kopplung, Wahl „nur Ströme“, Zeitumkehr der Kopplung):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt.

**06.12.2026, Companion-Runde v5-r32 (H503–H511 samt Nachtrag zu H504, Sektor-Versatz, gemeinsamer Rahmen, Kanten-Wörterbuch, Feldgleichung, Strom-Strom-Wirkung, Hintergrund, Kern-Gleichung, Wahl „nur Ströme“):** Forschungsstand, Forschungslinie, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Inhalt und Content-overview ergänzt (Einzeltest-Absätze H503–H511 standen schon).

**06.12.2026, Artikel auf v5-r32 nachgezogen (Preprint, OOTF):** Forschungsstand (Abschnitt „Artikelstand v5-r32“) ergänzt; Artikel im Entwurf nach 0.10.0 bzw. 1.7.0, Fassungsnummern, DOIs und Register unverändert.

**06.12.2026, Companion-Runde v5-r33 (Punkte 39–45 der Erkundung „Frames im flachen Vier-Sektoren-Bild“, H512–H514, Kern-Sonde als dritte OP5-Mode, Takt exp(πG) = L(e₈), e₈ als übernehmende Kern-Sonde):** Forschungsstand (Abschnitt „Companion-Runde v5-r33“), Forschungslinie, Inhalt, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen nachgezogen. Artikel (Preprint, OOTF) weiter auf v5-r32.

**06.12.2026, Artikel auf v5-r33 nachgezogen (Preprint, OOTF):** Forschungsstand (Abschnitt „Artikelstand v5-r33“) ergänzt; Artikel im Entwurf nach 0.10.0 bzw. 1.7.0, Fassungsnummern und DOIs unverändert.

**06.12.2026, Companion-Runde v5-r34 (H515, H516, Punkt 48 der Erkundung „Frames im flachen Vier-Sektoren-Bild“):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt; Register und Seed-Liste unverändert.

**07.12.2026, Companion-Runde v5-r35 (H518 bis H522, zweite Zählung hinter γ_L):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (inklusive Artikelstand); Register und Seed-Liste unverändert.

**07.12.2026, Companion-Runde v5-r36 (Punkte 49–53 der Erkundung „Frames im flachen Vier-Sektoren-Bild“, H517):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (inklusive Artikelstand); Register und Seed-Liste unverändert.

**07.12.2026, Companion-Runde v5-r37 (k754, H523, H525, Strang μ ≈ ¾ aus H519 Teil B):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (inklusive Artikelstand); Register und Seed-Liste unverändert.

**07.12.2026, Companion-Runde v5-r38 (H524, Punkt 55, H526):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (inklusive Artikelstand); Register und Seed-Liste unverändert.

**07.12.2026, Companion-Runde v5-r39 (Punkte 57 und 58, H527):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (inklusive Artikelstand); Register und Seed-Liste unverändert.

**07.12.2026, Companion-Runde v5-r40 (Punkte 60 bis 63):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (inklusive Artikelstand); Register und Seed-Liste unverändert.

**07.12.2026, Companion-Runde v5-r41 (H529, Punkte 64 bis 66):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen ergänzt; in Offene-Probleme und Forschungsstand die bestehenden H529-Absätze als Runde v5-r41 gekennzeichnet (Forschungsstand zusätzlich Artikelstand); Register und Seed-Liste unverändert.

**07.12.2026, Vorbereitung v5.12.0 (Runden v5-r42 und v5-r43, Register v5.12.0):** Forschungsstand, Versionen-und-Quellen, Pruefbare-Vorhersagen und Hinweise-fuer-LLMs ergänzt: Register v5.12.0 übernimmt alle 27 Zeilen unverändert (keine Berichtigung); Companion v5.12.0, Preprint 0.11.0, OOTF 1.8.0 und QAM-Paper 1.5.0 vorbereitet, nicht veröffentlicht.

**07.12.2026, Veröffentlichung v5.12.0:** Forschungsstand, Versionen-und-Quellen, Pruefbare-Vorhersagen und Hinweise-fuer-LLMs auf „veröffentlicht“ gesetzt, DOIs der vier Werke eingetragen (Companion 24949080, Preprint 0.11.0 24949073, OOTF 1.8.0 24949078, QAM-Paper 1.5.0 24949079).

**07.12.2026, Companion-Runde v5-r44 (H530–H534, Punkte 69–75):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (Forschungsstand zusätzlich Artikelstand); Register und Seed-Liste unverändert.

**07.12.2026, Companion-Runde v5-r45 (Punkte 76–80, H535, H536):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (Forschungsstand zusätzlich Artikelstand); Register und Seed-Liste unverändert.

**08.12.2026, Companion-Runde v5-r46 (Punkte 81–89, H537):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme, Pruefbare-Vorhersagen und Forschungsstand ergänzt (Forschungsstand zusätzlich Artikelstand); Register und Seed-Liste unverändert.

**10.12.2026, Vorbereitung v5.13.0 (Runden v5-r44 bis v5-r78, Register v5.13.0):** Forschungsstand, Versionen-und-Quellen, Pruefbare-Vorhersagen und Hinweise-fuer-LLMs ergänzt: Register v5.13.0 übernimmt alle 27 Zeilen unverändert (keine Berichtigung); Companion v5.13.0, Preprint 0.12.0, OOTF 1.9.0 und QAM-Paper 1.6.0 vorbereitet, nicht veröffentlicht.

**11.12.2026, Veröffentlichung v5.13.0:** Forschungsstand (Artikelstand v5-r78), Versionen-und-Quellen, Pruefbare-Vorhersagen, Hinweise-fuer-LLMs und Home von „in Vorbereitung“ auf „veröffentlicht am 11.12.2026“ umgestellt (Companion v5.13.0 10.5281/zenodo.25072237, Preprint 0.12.0 10.5281/zenodo.25072236, OOTF 1.9.0 10.5281/zenodo.25072238, QAM-Paper 1.6.0 10.5281/zenodo.25072241); v5.12.0 als Vorgänger geführt. Register und Seed-Liste unverändert. Englische Seiten ohne Stand-Aussage zu v5.13.0, deshalb unverändert.

**11.12.2026, Companion-Runde v5-r79 (H545–H552):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Offene-Probleme (OP1: H551, H552 nach dem Absatz zu H548–H550), Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt (Forschungsstand zusätzlich Artikelstand); Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, H553 (Kern-Kanal der Wand):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H551/H552 ergänzt; Urteil nur umbenannt, Register und Seed-Liste unverändert.

**11.12.2026, H554 und H555 („eine Rate“, lichtartige Richtung):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H553 ergänzt; beide Urteile widerlegt, Register und Seed-Liste unverändert.

**11.12.2026, Companion-Runde v5-r80 (H553–H557):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; die Absätze zu H553 bis H557 in Offene-Probleme (OP1) waren bereits vorhanden und bleiben unverändert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, H558 (Tiefe der Wandkette als dritte Querrichtung):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H556 und H557 ergänzt, mit Bilanz H545 bis H558; Urteil nur umbenannt, Register und Seed-Liste unverändert.

**11.12.2026, H559 (Stelle am H74-Deckel als Wand):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H558 ergänzt; Urteil trägt teilweise, H543 und OP1 offen, Register und Seed-Liste unverändert.

**11.12.2026, H560 (Wörterbuch Wandkette ↔ Stelle):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H559 ergänzt; Urteil nur umbenannt, H543 und OP1 offen, Register und Seed-Liste unverändert.

**11.12.2026, H561 (Wandprofil in der Feldgleichung D_θ):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H560 ergänzt; Urteil trägt teilweise nach Wortlaut (die Wandkette ist auch mit Profil kein Lösungstyp), H543 und OP1 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H562 (Potential am Summenfeld, Deckel der Stelle):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H561 ergänzt; Urteil trägt teilweise (für η negativ), H543 und OP1 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H563 (Ein Band mit einem Kopf aus der Wandkette):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H562 ergänzt; Urteil trägt teilweise (für OP1 negativ), H543 und OP1 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H564 (Weil–Deligne-Anbindung, Shtuka-Recherche):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H563 ergänzt; Urteil nur umbenannt, H543 und OP1 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H565 (Das Band rückwärts, Viertelzelle je Umlauf):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H564 ergänzt; Urteil trägt teilweise nach Wortlaut (für OP1 und OP4 negativ), OP1 bis OP5 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H566 (Kopien als zahme Trägheit):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H565 ergänzt; Urteil widerlegt, H543 und OP1 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H570 (Heisenberg-Kompensator neu entworfen):** Abschnitt in Forschungsstand vor „OP1: Selbststabilisierung des Seeds“ ergänzt; Urteil trägt teilweise, Z2 umgeschrieben auf „Abschluss-Sektor = Strahl des Zustands“, Register und Seed-Zahl unverändert. Noch in keiner Companion-Runde.

**11.12.2026, Erkundung k841 (zusätzliches Bein am Kompensator):** Absatz im Forschungsstand-Abschnitt zu H570 ergänzt; Erkundung ohne Urteil, Register und Seed-Zahl unverändert.

**11.12.2026, Erkundung k842 (Beine verbiegen):** Absatz im Forschungsstand-Abschnitt zu H570 ergänzt; Erkundung ohne Urteil, Register und Seed-Zahl unverändert.
**11.12.2026, H571 (Kopienschritt, Kernladung):** Absatz im Forschungsstand-Abschnitt zu H570 ergänzt; trägt teilweise, Register und Seed-Zahl unverändert.
**11.12.2026, H574 (R8 allein als Trägheit):** Absatz im Forschungsstand-Abschnitt zu H570 ergänzt; nur umbenannt, Register und Seed-Zahl unverändert.
**11.12.2026, H576 (Marken der Kernwörter gegen die Kopien-ℤ₃):** Absatz im Forschungsstand-Abschnitt zu H570 ergänzt; widerlegt, Präzisierung zu k842/H571, Register und Seed-Zahl unverändert.

**11.12.2026, H579 (D2 aus der Messungs-Lesart des Heisenberg-Kompensators):** Absatz im Forschungsstand-Abschnitt zu H570 nach dem Absatz zu H576 ergänzt; trägt teilweise, in der Sache umbenannt, Register und Seed-Zahl unverändert.

**11.12.2026, H580 (Zeitumkehr C auf der Wand):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H577 ergänzt; Urteil nur umbenannt, OP1 bis OP3 offen, Register und Seed-Zahl unverändert.
**11.12.2026, H567 (Die Viertelzelle im Bestand):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H566 ergänzt; Urteil nur umbenannt, OP1 bis OP3 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H568 (Das Band mit zwei freien Zahlen):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H567 ergänzt; Urteil widerlegt, OP1 bis OP5 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H572 (Das Band mit mehreren Köpfen):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H568 ergänzt; Urteil nur umbenannt für k, für den Drehsinn negativ, OP1 bis OP5 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H573 (Der mitwachsende Automat auf dem Band):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H572 ergänzt; Urteil trägt teilweise nach Wortlaut der Vorab-Regel, für OP1 negativ, OP1 bis OP5 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H575 (Die Lage der Kern-Achse):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H573 ergänzt; Urteil nur umbenannt, OP1 bis OP3 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, H577 (Das Wörterbuch auf Kern und Richtungen):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H575 ergänzt; Urteil nur umbenannt, OP1 bis OP3 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**11.12.2026, Companion-Runde v5-r81 (H558–H560):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; die Absätze zu H558 bis H560 in Offene-Probleme (OP1) waren bereits vorhanden und bleiben unverändert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, Companion-Runde v5-r82 (H561–H566):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; die Absätze zu H561 bis H566 in Offene-Probleme (OP1) waren bereits vorhanden und bleiben unverändert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, Companion-Runde v5-r83 (Seed-Liste nach Art, H569, Setzungstausch Z4):** Forschungsstand (Absatz zum Setzungstausch Z4 oben) und Offene-Probleme (OP4, Absatz nach dem H569-Absatz) ergänzt; die Absätze zu H569 und zur Seed-Ordnung waren bereits vorhanden und bleiben unverändert; Register v5.13.0 und alle früheren unverändert, Seed-Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); Baseline bleibt v5.13.0.

**11.12.2026, Companion-Runde v5-r84 (H567, H568):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; die Absätze zu H567 und H568 in Offene-Probleme (OP1 bis OP4) waren bereits vorhanden und bleiben unverändert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, Companion-Runde v5-r85 (H570, k841, k842, H571, H574):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; der Abschnitt „Z2: Heisenberg-Kompensator neu entworfen“ und die Absätze zu k841, k842, H571 und H574 im Forschungsstand waren bereits vorhanden und bleiben unverändert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, Companion-Runde v5-r86 (H572, H573):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, Companion-Runde v5-r88 (H575, H577):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; in Offene-Probleme die Vermerke zu H575 und H577 auf die Runde v5-r88 aktualisiert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, Companion-Runde v5-r87 (H576):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; der Absatz zu H576 im Forschungsstand (Abschnitt zu H570) war bereits vorhanden und bleibt unverändert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**11.12.2026, Companion-Runde v5-r89 (H579, H580):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; die Absätze zu H579 und H580 in Forschungsstand und Offene-Probleme waren bereits vorhanden und bleiben unverändert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, H581 (Die Zeitumkehr C auf der Wand, Urbild der Kräuselung und Drehsinn; festgeschrieben als H578/k851):** Absatz in Offene-Probleme unter OP1 nach dem Absatz zu H580 ergänzt; Urteil nur umbenannt, Doppelung zu H580, OP1 bis OP5 offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**12.12.2026, Companion-Runde v5-r90 (H581):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand) und Versionen-und-Quellen ergänzt; der Absatz zu H581 in Offene-Probleme (unter OP1, nach dem Absatz zu H580) war bereits vorhanden und bleibt unverändert; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, H582 (Trägt der komplexe Kern die vier Frames; Wörterbuch Kern-Dublett ↔ Feld-Dublett):** Absatz in Offene-Probleme unter OP3 vor dem Absatz zu H547 ergänzt; trägt teilweise, Strang Z2 (Folgetest aus H579), der Schub bleibt gesetzte Zutat, Z2 bleibt eigenes Bit neben der Meridian-Lesart, OP3 bleibt offen (Z2 ungebunden), Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**12.12.2026, Companion-Runde v5-r91 (H582):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand und Eintrag in der Testliste) und Versionen-und-Quellen ergänzt; der Absatz zu H582 in Offene-Probleme (unter OP3, vor dem Absatz zu H547) ist im selben Schritt ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, H583 (Kann die Meridian-Lesart den Schub als Drehung deuten?):** Absatz in Offene-Probleme unter OP3 nach dem Absatz zu H582 ergänzt; trägt nicht, Strang Z2 (Folgefrage aus H582), der Schub bleibt gesetzte Zutat, Z2 bleibt eigenes Bit neben der Meridian-Lesart, OP3 bleibt offen, Register und Seed-Liste unverändert. Noch in keiner Companion-Runde.

**12.12.2026, Companion-Runde v5-r92 (H583):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand (zusätzlich Artikelstand und Eintrag in der Testliste) und Versionen-und-Quellen ergänzt; der Absatz zu H583 in Offene-Probleme (unter OP3, nach dem Absatz zu H582) ist im selben Schritt ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, Companion-Runde v5-r93 (H584 + H585):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H584/H585 in Offene-Probleme (unter OP1/OP2) ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, Companion-Runde v5-r94 (H586):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H586 in Offene-Probleme (unter OP1/OP3) ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, Companion-Runde v5-r95 (H587):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H587 in Offene-Probleme (unter OP1/OP3) ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, Companion-Runde v5-r96 (H588):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H588 in Offene-Probleme (unter OP1/OP3) ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, Companion-Runde v5-r97 (H589):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H589 in Offene-Probleme (unter OP1) ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, Companion-Runde v5-r98 (H590):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H590 in Offene-Probleme (unter OP1) ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**12.12.2026, Companion-Runde v5-r99 (H591):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H591 in Offene-Probleme ergänzt und oben vermerkt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r100 (H592):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H592 in Offene-Probleme (unter OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r101 (H593):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H593 in Offene-Probleme (OP1/Z2) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r102 (H594):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H594 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r103 (H595):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H595 in Offene-Probleme (Z2/OP3) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r104 (H596):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H596 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r105 (H597):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H597 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r106 (H598):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H598 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r107 (H599):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H599 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**14.12.2026, Companion-Runde v5-r108 (H600):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H600 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**15.12.2026, Companion-Runde v5-r109 (H601):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H601 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**15.12.2026, Companion-Runde v5-r110 (H602):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H602 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**15.12.2026, Companion-Runde v5-r111 (H603):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H603 in Offene-Probleme (OP1) ergänzt; Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**15.12.2026, Companion-Runde v5-r112 (Berichtigungen):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt (Nachzug vollständig); Register v5.13.0 und Seed-Liste unverändert; Baseline bleibt v5.13.0.

**15.12.2026, Veröffentlichung v5.14.0:** Forschungsstand (Artikelstand v5-r113), Versionen-und-Quellen, Pruefbare-Vorhersagen (Register v5.14.0), Hinweise-fuer-LLMs und Home von „in Vorbereitung“ auf „veröffentlicht am 15.12.2026“ umgestellt (Companion v5.14.0 10.5281/zenodo.25220578, Preprint 0.13.0 10.5281/zenodo.25220579, OOTF 1.10.0 10.5281/zenodo.25220585, QAM-Paper 1.7.0 10.5281/zenodo.25220584); v5.13.0 als Vorgänger geführt. Register und Seed-Liste unverändert, Z4 bleibt ⅔. Englische Seiten ohne Stand-Aussage zu v5.14.0, deshalb unverändert.

**15.12.2026, Companion-Runde v5-r114 (H604):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H604 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r115 (H605):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H605 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r116 (H606):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H606 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r117 (H607):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H607 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r118 (H608):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H608 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r119 (H609):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H609 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r120 (H610):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H610 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r121 (H611):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H611 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r122 (H612):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H612 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r123 (H613):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H613 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r124 (H614):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H614 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r125 (H615):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H615 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r126 (H616):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H616 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r127 (H617):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H617 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r129 (H619):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Umnummerierung H578/k851 → H619/k892 in den H619-Dateien vermerkt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**15.12.2026, Companion-Runde v5-r128 (H618):** Absätze in Content-overview, Forschungslinie, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungsstand und Versionen-und-Quellen ergänzt; Eintrag zu H618 in Offene-Probleme (OP1) ergänzt; Register v5.14.0 und Seed-Liste unverändert; Baseline bleibt v5.14.0.

**22.12.2026, Companion-Runde v5-r139 (H621):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (OP5) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r140 (H622, H623):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen und Versionen-und-Quellen ergänzt (Einträge zu H622 und H623 in Offene-Probleme und Forschungsstand standen schon); Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r141 (H624):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (OP5) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Nachtrag zu H624 (k899c, Frame-Übertragung):** je ein Absatz in Forschungsstand und Offene-Probleme; keine neue Runde, Urteil unverändert.

**22.12.2026, Companion-Runde v5-r142 (H625):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r143 (H626):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r144 (H627):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r145 (H628):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r146 (H629):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r147 (H630):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r148 (H631):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r149 (H632):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r150 (H633):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r151 (H634):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt, mit Berichtigung zum L2-Zug aus H633; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r152 (H635):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r153 (H636):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**22.12.2026, Companion-Runde v5-r154 (H637):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**23.12.2026, Companion-Runde v5-r155 (H638):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**23.12.2026, Companion-Runde v5-r156 (H639):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**23.12.2026, Companion-Runde v5-r157 (H640):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**23.12.2026, Companion-Runde v5-r158 (H641):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**23.12.2026, Companion-Runde v5-r159 (H642):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**23.12.2026, Companion-Runde v5-r160 (H643):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**23.12.2026, Companion-Runde v5-r161 (H644):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, Companion-Runde v5-r162 (H645):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt, Berichtigungsvermerk beim Absatz H538 in Offene-Probleme; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, Companion-Runde v5-r163 (H646):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, Companion-Runde v5-r164 (H647):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, Companion-Runde v5-r165 (H648):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, Companion-Runde v5-r166 (H649):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP4) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, Companion-Runde v5-r167 (H650):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP5) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, Companion-Runde v5-r168 (H651):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP1) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**24.12.2026, Companion-Runde v5-r169 (H652):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP5) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Companion-Runde v5-r170 (H653):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP5) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Companion-Runde v5-r172 (H655):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP4, nach H649) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Test H656 (noch ohne Runde):** Nachtrag in Vorhersagen-und-Tests (vier Quadranten gegen vier Grundkräfte, widerlegt); übrige Seiten folgen mit dem Rundeneinbau; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Test H657 (noch ohne Runde):** Nachtrag in Vorhersagen-und-Tests (vier Stufen gegen vier Grundkräfte, widerlegt; Zahlentreffer nur berichtet); übrige Seiten folgen mit dem Rundeneinbau; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Test H658 (noch ohne Runde):** Nachtrag in Vorhersagen-und-Tests (Zahlentreffer 1 : 4 : 16 der Kopplungen, widerlegt); übrige Seiten folgen mit dem Rundeneinbau; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Companion-Runde v5-r171 (H654):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP5) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Companion-Runde v5-r174 (H659):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP5) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Companion-Runde v5-r173 (H656, H657, H658):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen und Versionen-und-Quellen ergänzt. Offene-Probleme nicht geändert: die Runde berührt keines der offenen Probleme. Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.

**25.12.2026, Companion-Runde v5-r175 (H660):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme (Abschnitt OP1) ergänzt; Register v5.16.0 und Seed-Liste unverändert; Baseline v5.16.0, keine Veröffentlichung.
**26.12.2026, Companion-Runde v5-r177 (H662, k937, Satz 7 aus H659 numerisch belegt, Urteil trägt, teilweise blind):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme; OP5 bleibt offen, Seed-Liste und Register v5.16.0 unverändert, nichts veröffentlicht.
**26.12.2026, Companion-Runde v5-r178 (H663, k938, Komplement zu Satz 7: D_T ≤ 0 ohne positive tangentiale Familie, Urteil trägt, teilweise blind):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme; OP5 bleibt offen, Seed-Liste und Register v5.16.0 unverändert, nichts veröffentlicht.
**26.12.2026, Companion-Runde v5-r179 (H664, k939, lokale Schließung für OP5: Ausnahmen isoliert, Urteil nicht entschieden nach Wortlaut / in der Sache trägt, teilweise blind):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme; OP5 bleibt offen, Seed-Liste und Register v5.16.0 unverändert, nichts veröffentlicht.
**26.12.2026, Companion-Runde v5-r180 (H665, k940, globaler Schluss OP5: Sperre fast überall, Urteil trägt, teilweise blind):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme; Seed-Liste und Register v5.16.0 unverändert, nichts veröffentlicht.
**26.12.2026, Companion-Runde v5-r181 (H666, k941, C5 beantwortet: Detektorschwelle entscheidet, Urteil trägt, teilweise blind):** Absätze in Content-overview, Forschungslinie, Forschungsstand, Inhalt, Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Versionen-und-Quellen und Offene-Probleme; Seed-Liste und Register v5.16.0 unverändert, nichts veröffentlicht.
