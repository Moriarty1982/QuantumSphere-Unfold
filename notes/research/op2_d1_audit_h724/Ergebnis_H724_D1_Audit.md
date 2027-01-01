---
test: H724
blind: no
not_blind: ["D1-Inkonsistenz bereits in v4.10.0-r79 bemerkt", "H270/H274/H676/H684/H689 und aktueller OP2-Status lagen vor", "Audit mit vorab festen Kriterien und unabhängiger Reproduktion als Kontrolle statt blinder Entdeckung"]
---
# Ergebnis H724: OP2 D1-Audit — alte Closure-Kette nicht tragfähig, native Kompression nur in korrigierter Lesart

**Urteil: trägt (als Audit)** — A1–A3, B1–B3 und C1–C4 sind nach den vorab festen Kriterien erfüllt. Das ist eine Aussage über die Beweis- und Dokumentationskette, **keine physikalische Herleitung und kein OP2-Schluss**.

**01.01.2027. Vorab-Notiz `Vorab_H724_D1_Audit.md` (Commit `85f885cdb2aa60be6acadfd0b0279e1ca38e6fd6`, vor der Rechnung gepusht). Hauptskript `k999_d1_audit.py` mit `k999_out.txt`/`k999_daten.json`; unabhängige Gegenprobe `k999b_gegenprobe.py` mit `k999b_out.txt`/`k999b_daten.json` (eigene rekursive Cayley–Dickson-Arithmetik und zeilenbasierter Parser, Seeds 724 und 725). Vergleichsspec `vergleich999_qam.json`: 12/12 Vergleiche agree. QAM-Akte und Quittung werden im gleichen Commit unter `qam/` abgelegt; das verify-Ergebnis wird im Round-README festgehalten.**

## Kontrollen

- **Hauptskript:** A1/A2 wahr; symbolische Blockidentitäten exakt, 100 Zufallsmatrizen mit maximalem Strukturresiduum 0; `-I` ist mit Gegenbeispiel α=i nicht antiunitär (Fehlermaß 2). 21/21 Pflichtzitate gefunden, 9/9 Matrixzeilen mit Quote-IDs. Wiederholungslauf mit identischem Seed lieferte byteidentische `k999_daten.json` und `k999_out.txt`.
- **Gegenprobe:** 93/93 Checks PASS. Eigener exakter CD-Selbsttest (eᵢ²=−e₀, Antikommutativität, Flexibilität, Konjugation, Tensor gegen direkte Rekursion), symbolische Nullräume und 200+200 numerische Fälle je Seed. Eigener Parser mit Label-/Proof-Tracking; 9/9 Zeilen und getrennte alt/nativ-Status. Wolfram Engine war nicht aktiviert (`not_activated`); die unabhängige Implementierung ist die Gegenprobe, keine Aktivierung oder Secret-Änderung wurde vorgenommen.
- **Native Werte (Haupt / Gegenprobe):** ungerader Anteil 7/32 in beiden (Fehler 0); `[J,D_full]`, Projektoridentität und `[D₋,J|H₋]` jeweils 0 in beiden. D2-Residuum 3.5527136788e-15 bzw. 7.1054273576e-15 (beide <1e-10); Rang K=2 bei Richtungsanteil und 0 beim reinen e₈-Impuls in beiden. Ladung auf H₋ = ½ in beiden; Holonomieresiduum 2.2204460493e-16 in beiden. β_sym−½ = 0.0494056410.
- **Unterschiedliche Impulse, gleiche Aussage:** `[J,H]` ist im Hauptskript am festen Impuls 1.3052582838, in der Gegenprobe 5.8019252674 (Seed 724) bzw. 5.9452460248 (Seed 725), jeweils >1e-6. Der Anticommutator des nativen D₋ ist 1.6 im Hauptskript und 30.5096453285 bzw. 30.7483380148 in der Gegenprobe, jeweils >1e-6. Diese Werte werden nicht als gleiche Zufallsgrößen verglichen; verglichen werden die vorab festen Schranken und die in `vergleich999_qam.json` genannten identischen Größen.
- **Πₙ/GOE-Suche:** Hauptskript findet im begrenzten nativen Satz ein Vorkommen, nämlich die negative H270-Aussage „kein natives Gegenstück“ (Z. 45), und null Definitionskandidaten. Die Gegenprobe findet vier Πₙ-Treffer inklusive drei alter v470-Stellen und derselben negativen nativen Stelle, ebenfalls null native Definitionen; im gesondert markierten Kontext ebenfalls null. Native GOE-Statistik: null Treffer; fünf Kontext-Erwähnungen sind keine Statistik. Keine universelle Abwesenheit wird behauptet.
- **Frame und Versatz:** Wie in der Vorab-Notiz ist dies reine Algebra auf festem Hilbertraum. Kein Frame-Wechsel, kein Datenvergleich und keine Übersetzung; die Übersetzung ändert das Urteil nicht (not applicable). Die neue Frame-Matrixzeile „OP2-Graduierung/Kompression“ ist für den Round-PR vorgesehen.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H724a A1 Block-Grading | `[D,J]=[[0,−2B],[2C,0]]`, `{D,J}=[[2A,0],[0,−2D]]`; Nullräume und einseitiger Sektorerhalt getrennt | exakte Struktur, Reste 0 bzw. <1e-12 | erfüllt |
| H724a A2 H₋ und Antiunitärität | `[X,−I]=0`, `{X,−I}=−2X`; `-I` nicht antiunitär | ein von null verschiedener sektorerhaltender Operator kann alte D1 nicht erfüllen | erfüllt |
| H724a A3 Zitatinventar | 21/21 Hauptzitate; 6 Pflichtzitate plus Suchprotokolle in der Gegenprobe | alte D1, Remark, Existenzbeweis und r79 eindeutig, Begriffe nicht still gleichgesetzt | erfüllt |
| H724b B1 Matrix | 9/9 Zeilen D1–D4, T1–T4, cor:op2-status mit Quote-IDs und alt/nativ-Status | vollständige Matrix, unabhängige Parser konkordant | erfüllt |
| H724b B2 Negativkontrolle | keine alte Closure-Behauptung als gedeckt übernommen; cor erbt die verbotenen Prämissen | `[J,L₀]=0`, Restriktion, Riemann, offene Unitary Equivalence, Πₙ nicht still verwenden | erfüllt |
| H724b B3 Trennung | alter T2-Beweis nicht rehabilitiert; S(θ) nicht als D4 umetikettiert; fehlende GOE-Statistik nicht als GOE-Beweis | alte und native Aussagen getrennt | erfüllt |
| H724c C1 korrigiertes D1 | `[J,D_full]=0`, `A D_full A=D_full`, `[D₋,J|H₋]=0`; alte Anticommutation jeweils >1e-6 widerlegt | exakte Identitäten und generischer Gegenbeweis | erfüllt |
| H724c C2 korrigiertes D2 | `D₋²=|k|²I₁₄−K`, K=A H C H A; Residuen <1e-10; Rang K=2, reiner e₈-Fall 0 | native Identität und Sonderfall kontrolliert | erfüllt |
| H724c C3 D3 | Ladung H₋=½, S(2π)=−I, Versatz ½ ≠ β_sym; kein neuer Register-/Kandidatenscan | native Reproduktion ohne nachträgliche Anpassung | erfüllt; D3 bleibt nicht erfüllt |
| H724c C4 D4 | im geprüften Quellensatz keine native Πₙ-Definition; S(θ)-Kovarianz separat | begrenzte Suche, keine universelle Abwesenheit | erfüllt als begrenzter Audit |

## Warum der Audit trägt — und was er nicht zeigt

1. **D1 ist in der alten Form widersprüchlich.** Für einen vollen Blockoperator ist `[D,J]=0` genau die Bedingung für den Erhalt beider J-Eigenräume; `{D,J}=0` beschreibt dagegen einen rein off-diagonalen/ungeraden Operator. Auf H₋ ist J=−I, sodass jeder dort definierte Operator mit J kommutiert. Die alte Gleichsetzung von Sektorerhalt und Anticommutation ist daher nicht tragfähig. Die ambient formulierte Gleichung des alten Beweises ist als Eigenwertrelation des Sektors zu lesen, nicht als Beweis einer echten Operator-Anticommutation.
2. **Die alte Closure-Kette hängt an Prämissen, die nicht getragen werden.** T1/T2 benutzen `[J,L₀]=0` und die Restriktion `L₀|H₋`; H270 und beide neuen Implementierungen bestätigen stattdessen den ungeraden Anteil 7/32. D3/T4 benutzen Riemann-Nullstellen und das seit r04 offene `thm:unitary-equiv`. D4 beruft sich auf `Pi_n` ohne native Definition im geprüften Satz. Der alte T3/GOE-Beweis braucht zusätzlich die falsche Antiunitärität von −I; eine native GOE-Statistik existiert im geprüften Satz nicht. `cor:op2-status` („OP2 closed except T4“) wird deshalb nicht übernommen.
3. **Was nativ bleibt, ist eine korrigierte Teilaussage.** Die Kompression `D₋=A L₀ A` ist sektorerhaltend und kommutiert mit J; sie ist hermitesch und erfüllt `D₋²=A L₀²A−K` mit der Rang-2-Korrektur `K=A L₀ C L₀ A`. Das stützt Existenz/Selbstadjungiertheit in neuer Form, ohne den alten T1/T2-Beweis zu rehabilitieren. D3 bleibt mit Versatz ½ statt β_sym offen; D4 bleibt offen; T3/GOE ist nicht bewiesen; T4 bleibt allenfalls eine OP1-artige Restfrage/Lesart. OP2 bleibt offen.
4. **Kein Seed-Effekt und keine Publikation.** Die Seed-Liste bleibt 6 Zahlen, 1 Bit, 8 Setzungen; Register v5.16.0 und CT-001/CT-002 bleiben unverändert. H102 bleibt wie zuvor widerlegt/eingefroren (H694). OP1–OP5, C5 und C6/T2 bleiben offen, kein Guard wird aufgehoben. Historische v470-Dateien und alte Runden wurden nicht umgeschrieben; nichts wurde veröffentlicht. Menschliches Gegenlesen steht aus.

## Append-only-Korrekturvorschlag für v5-r238

- **D1 neu:** `D₋:H₋→H₋` sektorerhaltend, äquivalent `[D₋,J|H₋]=0`. Falls ein ungerader Operator auf `H₊⊕H₋` gemeint ist, ist er als separates off-diagonales Objekt `𝒟` mit `{𝒟,J}=0` zu definieren; er darf nicht zugleich als sektorerhaltend auf H₋ bezeichnet werden.
- **D2 neu:** `D₋²=A L₀²A−K`, `K=A L₀ C L₀ A` (auf H₋: `|k|²I₁₄−K`), mit Rang-2-Kontrolle und gesondertem reinen e₈-Fall. Die nicht wohldefinierte alte Restriktion `L₀|H₋` wird nicht verwendet.
- **D3/T3:** nativer Versatz ½, nicht β_sym; keine GOE-Zuordnung ohne eigene Statistik und ohne gültige Antiunitäritätsannahme.
- **D4:** `Pi_n` im geprüften nativen Quellensatz nicht registriert; S(θ)-Kovarianz als eigene Aussage führen.
- **T1–T4/cor:** alte Closure-Behauptungen als nicht gedeckt markieren; native Kompressionsergebnisse getrennt ausweisen; OP2 offen lassen. Eine Änderung am aktiven Haupttext ist eine separate Autorenentscheidung, nicht Teil dieses Audits.

## Entwicklungsläufe (offengelegt)

- **k999:** Vor dem ersten erfolgreichen Lauf wurden ein Syntaxfehler im Quote-String `old_d1_formula` und ein nichtdeutsches Zeichen in einer Logzeile korrigiert. Danach liefen alle Checks; ein zweiter Lauf mit `PYTHONIOENCODING=utf-8` reproduzierte beide Ausgabedateien byteidentisch. Die ersten Konsolenausgaben zeigten CP1252-Anzeigefehler bei Umlauten; die gespeicherten Dateien wurden als UTF-8 geprüft. Keine Kriterien oder Schwellen wurden geändert.
- **k999b:** In der Entwicklung lief der Dependency-Scan zunächst auf normalisiertem statt Rohtext (dadurch nur 1/5 Abhängigkeiten und ein B2-Fehler); der JSON-Export scheiterte zunächst an sympy/numpy-Typen. Beides wurde vor dem Finallauf korrigiert. Bei der Elternprüfung wurden außerdem absolute Repo-/Wolfram-Pfade aus Skript und Protokollen entfernt; der anschließende eigene Lauf ergab erneut 93/93 PASS. Keine Kriterien oder Schwellen wurden geändert.
- **Umgebung:** `free` und `psutil` waren nicht verfügbar; der freie Speicher wurde vor den Läufen über die Windows-API geprüft (zuletzt etwa 15 GB verfügbar). Wolfram wurde nur als dokumentierte Probe aufgerufen und meldete `not_activated`; die unabhängige rekursive CD-/sympy-Implementierung ist die Gegenprobe.

## Guard und nächste Nummern

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert; OP1–OP5, C5, C6/T2 offen; keine Guards geändert; keine Veröffentlichung. Nächste freie Nummern nach dieser Vergabe: **H725, k1000, v5-r239**. Nächste inhaltliche Entscheidung des Autors: ob der append-only-Korrekturvorschlag in den aktiven Haupttext übernommen werden soll; das ist nicht automatisch geschehen.
