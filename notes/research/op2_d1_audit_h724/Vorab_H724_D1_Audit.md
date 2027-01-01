# Vorab-Notiz H724: OP2 D1-Audit — Graduierung, alte Closure-Kette und native Kompression

**Stand:** 01.01.2027, 02:10 UTC, vor der Rechnung festgelegt. **Audit/Erkundung mit festen Kriterien, nicht blind.** Anlass und Zuschnitt: Autor „D1-Audit (empfohlen)“, danach „Ja, ganzer Audit“ (01.01.2027). Nummern **H724 / k999 / v5-r238** gegen `github/main` `5d8df8c9`, Remote-Branches und offene PRs geprüft; keine Doppelvergabe gefunden.

**Warum nicht blind:** Die D1-Inkonsistenz wurde in v4.10.0-r79 bereits bemerkt; H270/H274/H676/H684/H689 und der aktuelle OP2-Status lagen vor. Die unabhängige Reproduktion ist Kontrolle, keine blinde Entdeckung. Es wird keine neue physikalische Vorhersage und kein Datenfit getestet.

## Vorwissen geprüft

1. **Alte Definition und Beweis:** `sources/research/parts/v470/18_op1_op2_mathematics.tex`, `def:dirac-op-Hplusminus` (um Z. 218–243), `thm:op2-existence` (um Z. 272–333), `thm:op2-selfadj`, `thm:op2-T4-equals-op1` und `cor:op2-status` (um Z. 350–443). D1 verlangt wörtlich `$D_{-}J=-JD_{-}$` und zugleich `preserves the $J$-antisymmetric sector`; der folgende Remark behauptet, Sektorerhalt erzwinge Anticommutation. Der Existenzbeweis benutzt `JL_0J^{-1}=L_0`; D2 bis D4 und T2/T4 benutzen dieselbe Restriktion, Riemann-Nullstellen, Stone–von Neumann oder nicht näher definierte `Pi_n`.
2. **GOE-Zusatzstelle:** `sources/research/parts/v470/10_sphaera_and_physics.tex`, `prop:goe-fermionic` (um Z. 1739–1765). Der Beweis leitet aus D1 eine Antiunitärität von J und daraus GOE ab. Auf H₋ ist J jedoch −I, also linear und nicht antiunitär; eine native GOE-Statistik ist in den geprüften späteren OP2-Runden nicht gerechnet worden. `thm:unitary-equiv` (um Z. 382–403) trägt selbst den Statusvermerk „open (v4.8.0-r04)“.
3. **Native Gegenbefunde:** `notes/research/hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270/` (Vorab und Ergebnis): J²=1, Rang C/A=2/14, ungerader Anteil 7/32, also `[J,L₀]≠0`; die Restriktion `L₀|H₋` ist nicht nativ wohldefiniert. Die Kompression `D₋=A L₀ A` ist hermitesch, `D₋²=|k|²A−K` mit `K=A L₀ C L₀ A`, Rang K=2 bei Richtungsanteil; Spektrum und Versatz ½ sind dort explizit gerechnet. **H274** (`notes/research/hilbert_shift_felder_2026_11_24/j_eindeutig_h274/`) ergänzt als Vorbefund: Das Schur-Komplement reproduziert die vollen Moden ±|k|, die ±k₈-Moden der Kompression sind keine Lösungen der vollen Gleichung, und alle dort geprüften Definitionen behalten den Versatz ½. Diese Punkte werden zitiert, nicht als neue Herleitung ausgegeben.
4. **Unabhängige Bestätigung und Restpunkte:** `notes/research/op2_dirac_dminus_h676/`, `notes/research/op2_d3_spektral_h684/`, `notes/research/op2_d3_rest_h689/` sowie die Round-READMEs `v5_r191_op2_dirac`, `v5_r199_op2_d3`, `v5_r204_op2_d3_rest`. Sie bestätigen Existenz/Spektrum und die Brücke ½=j₀=½, korrigieren aber die alte D1-Definition nicht und liefern keine native GOE- oder Πₙ-Herleitung.
5. **Frühere Bemerkung ohne formale Korrektur:** `notes/research/v4_10_0_r79_op2_dirac/README.md` Z. 13 und `rounds/v4100_r79_round.tex` (Remark r79.5) bemerken, dass „preserves the sector“ und `D₋J=-JD₋` für eine Graduierung nicht zusammenpassen; die Kompression erfülle den Sektorerhalt und kommutiert mit J. In den geprüften späteren OP2-Ordnern, `sources/research/parts/v4100-post-release-layers.tex`, `sources/research/parts/v5-research-layers.tex` und `paper/physics-standalone/sections/09-open.tex` wurde keine spätere formale D1-Korrektur gefunden. Das ist ein begrenzter Suchbefund, kein Beweis universeller Abwesenheit.
6. **Aktueller Status:** `paper/physics-standalone/sections/09-open.tex` (OP2-Absatz) beschreibt die alte Restriktionsroute bereits als nicht nativ und OP2 als offen. `notes/research/Seed_Liste.md` und `wiki/Gesamtbild.md`: OP1–OP5, C5, C6/T2 bleiben offen; Stone–von Neumann/Unitary Equivalence ist seit r04 offen. Dieser Audit ändert keinen Guard und keine veröffentlichte Baseline.

## Aufbau und fester Quellensatz

- **Q-Quelle alt:** die beiden oben genannten v470-Dateien mit den Labels `def:dirac-op-Hplusminus`, `thm:op2-existence`, `thm:op2-selfadj`, `prop:goe-fermionic`, `thm:op2-T4-equals-op1`, `cor:op2-status` und `thm:unitary-equiv`.
- **Q-Quelle nativ:** H270, H274, H676, H684, H689 und r79 wie oben. Jede Zeile der Abhängigkeitsmatrix muss mindestens eine wörtliche Fundstelle aus diesem festen Satz erhalten; nachträglich hinzugekommene Quellen werden gesondert markiert.
- **Algebraischer Modellrahmen:** endlicher Blockraum H=H₊⊕H₋, J=diag(I,−I), ein allgemeiner Blockoperator `D=[[A,B],[C,D]]`. Damit werden Sektorerhalt, Kommutator und Anticommutator exakt unterschieden. Zusätzlich wird der native 16-dimensionale OP2-Block aus H270/H676 in zwei unabhängigen Implementierungen gerechnet.
- **Skripte:** `k999_d1_audit.py` (Fano-Tabelle, symbolische Blockrechnung und normalisierender Zitatparser) und `k999b_gegenprobe.py` (rekursive Cayley–Dickson-Multiplikation, andere Matrix- und Zeilenparser). Ausgaben `k999_out.txt`, `k999_daten.json`, `k999b_out.txt`, `k999b_daten.json`; Vergleichsspec `vergleich999_qam.json`. Wolfram wird nur verwendet, wenn die verfügbare Engine tatsächlich läuft; andernfalls wird das wie in früheren Runden offengelegt und die unabhängige Implementierung als Gegenprobe ausgewiesen.

## Frame und Versatz (Pflicht)

- **Werkzeug:** OP2-Graduierung/Projektion/Kompression. In `notes/anleitungen/frame-werkzeug-matrix.md` passt keine bestehende Zeile; im selben PR wird deshalb eine neue Zeile **„OP2-Graduierung/Kompression“** mit Status **offen** samt JSON-Eintrag ergänzt.
- **Rechen-Frame/Transport:** reine Algebra auf einem festen Hilbertraum; kein Frame-Wechsel und kein physikalischer Transport. Heimatframe der Hilfsrechnung: nicht frame-abhängig. Eine physikalische Spektralauslesung würde erst in M verglichen; hier findet kein Datenvergleich statt.
- **Invariant/übersetzt:** J², Projektor- und Kommutatoridentitäten sind algebraisch invariant. Es gibt keine übersetzten Größen und keine Faktorwahl (kein cosh η, γ_L, J_B oder Maske). Offene Wahl: nur die begriffliche Alternative „sektorerhaltender Operator auf H₋“ gegen „ungerader Operator auf H₊⊕H₋“; beide werden getrennt gerechnet, nicht vermischt.
- **Urteilsänderung durch Übersetzung:** nicht anwendbar; das wird in der Ergebnisnotiz unter Kontrollen ausdrücklich vermerkt.

## Hypothesen und Kriterien (vor der Rechnung fest)

### H724a — Grading-Lemma und D1-Zitat-Audit

- **A1 (exakt):** Für `D=[[A,B],[C,D]]` und `J=diag(I,−I)` gilt `[D,J]=0` genau dann, wenn `B=C=0` (beide Eigenräume bleiben erhalten), und `{D,J}=0` genau dann, wenn `A=D=0` (rein ungerader/off-diagonaler Operator). Ein einseitiger Sektorerhalt von H₋ allein wird davon getrennt ausgewiesen.
- **A2 (exakt):** Auf H₋ ist J=−I. Jeder dort definierte Operator kommutiert mit der Einschränkung von J; ein von null verschiedener sektorerhaltender Operator kann die alte D1-Anticommutation nicht erfüllen. Die im ambienten Raum geschriebene Gleichung des alten Beweises wird als Eigenwertrelation, nicht als Beleg einer echten Anticommutation klassifiziert.
- **A3 (Zitatinventar):** Die alte D1-Definition, ihr Remark, die Existenzbeweisstelle und die native r79-Bemerkung werden mit eindeutigen Quote-IDs gefunden und den drei Begriffen „sektorerhaltend“, „kommutierend“ und „anticommutierend/off-diagonal“ zugeordnet. Kriterium: vollständige IDs, keine stille Gleichsetzung der Begriffe; symbolische und numerische Reste 0 bzw. <1e-12.

### H724b — Abhängigkeitsmatrix D1–D4 und T1–T4

- **B1:** Neun Zeilen werden vorab festgelegt: **D1, D2, D3, D4, T1, T2, T3 (GOE), T4, cor:op2-status**. Jede Zeile erhält `alte Prämisse`, `alt_status`, `nativ_status` und Quote-IDs.
- **B2 (Negativkontrolle):** Keine alte Closure-Behauptung darf als gedeckt gelten, wenn ihre Beweiskette `[J,L₀]=0`, die nicht wohldefinierte Restriktion `L₀|H₋`, die zurückgezogene Riemann-Quelle, das offene `thm:unitary-equiv` oder ein nicht registriertes `Pi_n` braucht. Insbesondere wird `cor:op2-status` („OP2 closed except T4“) nicht übernommen.
- **B3 (Trennung):** Alte Beweisstände und native Befunde werden getrennt ausgewiesen. „Native Kompression hermitesch“ kann T2 in neuer Form stützen, ohne den alten T2-Beweis zu rehabilitieren; S(θ)-Kovarianz wird nicht als alte D4 umetikettiert; eine fehlende native GOE-Statistik wird nicht als GOE-Beweis gelesen.
- **Kriterium:** 9/9 Zeilen mit Quote-IDs und begründetem Status; unabhängige Parser stimmen in den Klassifikationen überein. Fehlt eine Zeile oder bleibt eine unbelegte Closure-Behauptung stehen, ist B nicht erfüllt.

### H724c — Native Kompression gegen die korrigierte Lesart

- **C1 (korrigiertes D1):** Für den vollen Operator `D_full=A H(k) A` gelten `J D_full=D_full J` und `A D_full A=D_full` exakt; auf dem 14-dimensionalen H₋ kommutiert D₋ mit J=−I. Die alte Anticommutation wird an einem generischen Impuls explizit als nicht erfüllt nachgewiesen (Norm des Anticommutators >1e-6).
- **C2 (korrigiertes D2):** `D₋²=|k|²I₁₄−K` mit `K=A H C H A` auf H₋; Residuum <1e-10, Rang K=2 bei nichtverschwindendem Richtungsanteil. Der Sonderfall reiner e₈-Impuls wird als Kontrolle gesondert ausgewiesen, nicht versteckt.
- **C3 (D3):** Die native Ladung auf H₋ und S(2π)=−I werden reproduziert; Versatz bleibt ½, nicht β_sym. Es gibt keinen neuen Register- oder Kandidatenscan und keine nachträgliche Anpassung. D3 bleibt für die native Kompression nicht erfüllt.
- **C4 (D4):** Nur der feste Quellensatz wird nach einer nativen Πₙ-Definition durchsucht. Das Ergebnis heißt „im geprüften Quellensatz nicht registriert“, nicht „universell nicht vorhanden“. S(θ)-Kovarianz wird als eigene, bereits bekannte Aussage geführt.
- **Kontrolle:** k999 und k999b verwenden verschiedene Algebra- und Parserpfade; Übereinstimmung der Schlüsselwerte und Klassifikationen ist Pflicht. Entwicklungsläufe und korrigierte Skriptfehler werden in der Ergebnisnotiz offengelegt; kein Kriterium wird nach einem Lauf gelockert.

## Urteil und Folge (vorab festgelegt)

- **Trägt (als Audit):** A1–A3, B1–B3 und C1–C4 sind erfüllt. Damit ist gezeigt, dass die alte Closure-Kette in ihrer alten Form nicht tragfähig ist und welche korrigierte native Teilaussagen bleiben. Das ist **keine** physikalische Herleitung und kein OP2-Schluss.
- **Trägt teilweise:** Algebra und native Kontrollen tragen, aber das Zitatinventar oder eine Abhängigkeitszeile bleibt unvollständig; die Lücke wird benannt.
- **Widerlegt:** Das Grading-Lemma oder eine native Kernidentität scheitert, oder es findet sich eine vollständige, prämissenfreie alte Beweiskette. Dann wird nicht korrigiert, sondern der Befund zunächst untersucht.
- **Folge bei trägt/trägt teilweise:** Ein minimaler, append-only-Korrekturvorschlag für einen neuen Layer v5-r238; historische v470-Dateien und alte Runden werden nicht umgeschrieben. Eine Änderung am aktiven Haupttext ist eine separate Autorenentscheidung. Seed-Liste voraussichtlich unverändert (6 Zahlen, 1 Bit, 8 Setzungen); kein Eintrag fällt durch Dokumentation allein. OP1–OP5, C5, C6/T2 und alle Guards bleiben offen bzw. unverändert; nichts wird veröffentlicht.

## Geplante Dokumentation

Testordner `notes/research/op2_d1_audit_h724/`; Ergebnisnotiz mit Frontmatter `test: H724`, `blind: no` und begründeter `not_blind:`-Liste; QAM-Akte nach dem Ergebnis; Runde `notes/research/v5_r238_op2_d1_audit/` und Layer `sec:v5-r238-op2-d1-audit`; Frame-Matrix samt JSON, sechs Wiki-Dateien und `llm/Uebergabe.md` im selben späteren PR. Nächste freie Nummern nach dieser Vergabe: H725, k1000, v5-r239.
