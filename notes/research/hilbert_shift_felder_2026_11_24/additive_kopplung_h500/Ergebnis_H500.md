# Ergebnis H500 · Warum koppelt der Strom P additiv an den Massen-Operator? Die additive Form ist exakt gekennzeichnet, aber im Bestand gesetzt

Datum 06.12.2026. Vorab `Vorab_H500.md` (Commit 22e2e13, vor der Rechnung, unverändert). Rechnung `k731_additive_kopplung_h500.py` mit Ausgabe `k731_out.txt` und Fehlerausgabe
`k731_err.txt` (Python, sympy exakt, mpmath 40 Stellen, numpy, scipy), Gegenprobe `k731b_gegenprobe.wl` mit Ausgabe `k731b_out.txt` (Wolfram Language über den Wolfram-Evaluator,
Ausgabe von Hand übertragen), Fundstellen `k731_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent.

## Urteil: widerlegt (nach der Vorab-Regel)
- K3 gibt Dimension 3 (größer 1) und K4 findet für (a), (b) und (c) keine Herleitung. Damit sind Linearität, „nur Ströme“ und „M auf der Bahn von C₀“ gesetzt, und der Bestand
  hat keinen Grund für die additive Kopplung.
- K1 und K2 sind erfüllt: Die additive Form ist exakt gekennzeichnet (siehe unten). Das ändert das Urteil nicht, denn die Regel verlangt für „trägt teilweise“ zusätzlich Dimension 1 oder eine Herleitung.

## Befunde
Kontrolle K0 bestanden: Register, X und M_D aus k729/k730 reproduziert (Abweichungen gegen die auf sechs Stellen gedruckten Werte höchstens 4,1·10⁻⁷ in den Winkeln und 3,7·10⁻⁵ Grad in δ_CP;
‖i[X, C₀] − P‖ = 4,4·10⁻¹⁷). Eingaben wie in H498/H499: κ = 0,064625308748, a = −31,133807°, δ₀ = 132,732385°; Eigenwerte von C₀ 0,04035, 0,580212, 2,379438.

| Teil | Befund | Status |
|---|---|---|
| K1 (i) | M_A (additive Form mit Seed-Fit) ist isospektral zu C₀: max |Eigenwert(M_A) − Eigenwert(C₀)| = 9,2·10⁻⁴¹ (mpmath, 40 Stellen; Wolfram 0 bei 10⁻⁵⁹). Eigenwerte 0,040350090135557, 0,58021168364679, 2,37943822621765; Spur 3, Spur M² = 6. Seed-Fit: θ_seed = 0,22222204709787, φ_seed = 0,03957734070128 (Differenz zu φ im Register 1,3·10⁻¹²). | exakt, Wolfram gleich |
| K1 (ii) | Der geladene Teil von M_A ist P (Rest 2,3·10⁻⁴¹), der ungeladene Teil ist der Zirkulant mit ρ = 0,9993036858181 (= √(1 − κ²/3)) und δ_e = 132,637564003° (Wolfram: gleich, Rest 0). Gegenüber C₀ (ρ = 1, δ₀ = 132,732385°) sind das −0,000696314 und −0,09482141°. | exakt, Wolfram gleich |
| K1 (iii) | Punkte M = Z + P mit Z im Spann von {1, T, T²} und Spektrum(M) = Spektrum(C₀): Spur M = 3 legt Z auf 1 + (ρ/√2)(e^{iδ}T + e^{−iδ}T²), Spur M² = 6 legt ρ² = 1 − κ²/3, det M = det C₀ gibt eine Kubik in δ. 6 Lösungen: δ = 12,7446°, 107,3378°, 132,637564°, 227,362436°, 252,6622°, 347,2554° (alle mit positiven Eigenwerten, Spektrumsabweichung höchstens 8,9·10⁻¹⁶; Wolfram 4,4·10⁻³⁵ bei 40 Stellen). Fortsetzung P_t = tP (t von 1 nach 0): die 6 Endpunkte sind 12,73239°, 107,26761°, 132,73239°, 227,26761°, 252,73239°, 347,26761° = θ + {0, 120°, 240°} und gespiegelt, alle bei ρ = 1. Je ℤ₃-Klasse und Spiegelung also genau ein Punkt. Die 24 Lösungen aus H496/k727 (4 Vorzeichenmuster zu je 6, ρ = 0,99930, 1,05390, 2,07791, 2,19476) wurden neu gezählt; die 6 mit Spektrum von C₀ sind darin enthalten. | exakt, Zählung neu gerechnet |
| K2 | M_A = W_A C₀ W_A†, X_A = −i log W_A senkrecht zum Kommutanten (Hauptzweig; Eichgleichungen auf 1,6·10⁻¹⁶ bis 2,2·10⁻¹⁵, Wolfram 10⁻¹⁶). ‖X_A − X‖/κ² = 0,22912 (t = 1), 0,22528 (t = ½), 0,22432 (t = ¼), also von zweiter Ordnung; der Unterschied liegt ganz in G_sym (0,22447 κ² bei t = 1, G_anti 0,00000, Zirkulant 3,1·10⁻¹⁴). Der geladene Teil von M_D weicht von P ab: ‖(M_D)_geladen − P‖/κ² = 0,404111 (t = 1), 0,403296, 0,403091; davon G_anti 0,030703 und G_sym 0,402943 (t = 1; Rest 5,2·10⁻¹⁶). Der ungeladene Teil von M_D und M_A unterscheidet sich um 0,003275 κ² (t = 1), 0,000816 κ² (t = ½), 0,000204 κ² (t = ¼): je Halbierung von κ ein Faktor 4 in κ², also Ordnung κ⁴ (in κ³ gemessen 0,0507, 0,0252, 0,0126). Zum Vergleich ‖circ(M_A) − C₀‖ = 0,74440 κ². Mischung M_A (0,304045; 0,021797; 0,494488; 101,5107°) gegen M_D (0,304111; 0,021770; 0,494409; 101,4245°): Differenz s₁₂ −6,5·10⁻⁵, s₁₃ +2,7·10⁻⁵, s₂₃ +7,9·10⁻⁵, δ_CP +0,086°, in σ −0,010, +0,049, +0,005. | gerechnet, Wolfram gleich (‖X_A − X‖/κ² 0,22911558, 0,22527645, 0,22431759; ‖ch(M_D) − P‖/κ² 0,40411134, 0,40329587, 0,40309143) |
| K3 | Raum der äquivarianten linearen Abbildungen vom Kopien-Dublett in das spurfreie Herm(3) (reell 8-dimensional) für alle 12 zulässigen Zuordnungen Z00–Z11: Dimension **3** je Zuordnung, aufgeteilt in Zirkulanten 0, G_anti 1, G_sym 2. Exakt (sympy, Gauß-rationale Basis) und numerisch (SVD, Schwelle 10⁻¹⁰) gleich für alle 12; Wolfram gleich. Die Stromabbildung aus k475 (Ziel Kantenströme, Dimension 1) und Hom(D → G_anti) stimmen überein (Differenz 8,4·10⁻¹⁷; Lage −31,133807°, κ = 0,096938); P₀ = (2/3)·L_anti(Δo) mit Rest 2,0·10⁻¹⁶. Das Dublett kommt in G_sym zweimal vor; die Basis L₁, L₂ von Hom(D → G_sym) ist nur bis auf eine Drehung η bestimmt. | exakt, Wolfram gleich |
| K3 (Schranken) | P′ = (2/3)[L_anti(Δo) + ε L_η(Δo)], Massenfit an die gemessenen Massen, Fenster: s₁₂, s₁₃, s₂₃ je höchstens 2σ von der Messung, δ_CP höchstens 5° vom Register (Schrittweite in ε 0,002). Größtes zusammenhängendes Fenster um ε = 0 je η: ε von −0,185 bis +0,046 (η = 0°), von −0,213 bis +0,053 (η = 90°), kleinstes Randintervall über alle η ε ≤ 0,03488 (η = 45°), größtes 1,814 (η = 135°, positive Seite). Begrenzend ist fast überall s₁₃; nur bei η = 135° (positive Seite) ist es δ_CP. Die Spanne der negativen Ränder über die zwölf ausgegebenen η ist 0,063 (η = 165°) bis 0,737 (η = 120°), die der positiven 0,035 bis 1,814. An den Rändern bei η = 0° und 90° ist ‖P′‖/‖P‖ höchstens 1,0225. K(ρ = 1) = ⅔ + ‖P′‖²/9 (Spur (CP′) = 0), also bei ε = 0: ⅔ + 4,640·10⁻⁴; der Seed-Fit (ρ² = 1 − ‖P′‖²/3) hält das Spektrum von C₀ für jedes ε. Ob diese Anteile gewollt sind, sagen die Daten nicht; sie begrenzen nur. | gerechnet, rückwärts bestimmt (Verträglichkeit, keine Herleitung) |
| K4 | Kein Fund beantwortet die Frage (Einzelheiten und Zeilen in `k731_fundstellen.md`). (a) Linearität: Ansatz der äquivarianten Kopplung (H258, Zeilen 11, 18, 30) plus Z4 (H261, Zeile 28; „Diese Asymmetrie ist nicht hergeleitet“); H451 (Zeilen 4, 32) folgert die Versatz-Lesart aus Z4 und S3, nicht die Linearität; H260 (Zeilen 15, 25): „Setzung mit klarer Lesart, keine Herleitung aus einer Wirkung“. (b) Nur G_anti: `z3-charged-perturbation` aus H246 (Zeilen 32, 39; Bilanz der Setzungen, Abschnitt 5, Nr. 1) ist gesetzt; H253 (Zeile 37) hat die Kommutator-Wirkung V = ‖[M_e, M_ν]‖² als einzigen Wirkungskandidaten widerlegt (Anteil G_anti 0,81); H264 (Zeilen 27, 33): „Herleitung aus der Feldgleichung fehlt“. (c) M auf der Bahn von C₀: Lesart (L) aus H496 (K1, K5) und H497 (Zeilen 13, 31, 40–42: kein Wörterbuch für M = C + P auf der Algebra-Seite; D1 reproduziert (L) nur durch Konstruktion); Seed_Liste Z2 (Zeile 16) gesetzt. Hergeleitet ist nur: G ist der massenerhaltende Tangentialraum (H253), G_anti ist umlauffrei (H254), K₂ die massenerhaltende Richtung in der Ebene (H206). Ein Kandidat für eine Herleitung wurde nicht gefunden und deshalb nicht nachgerechnet. | Textprüfung (Stichwortsuche) |

## Was das heißt
1. **Exakte Kennzeichnung der additiven Form (K1):** Die volle Matrix des Registers (Seed-Fit) liegt exakt auf der Bahn von C₀ unter unitärer Konjugation, und ihr geladener Teil (senkrecht zu den Zirkulanten) ist exakt der Strom P.
   Je ℤ₃-Klasse und Spiegelung gibt es genau einen solchen Punkt (insgesamt 6). Das volle Modell lautet also: „M hat das Spektrum von C₀, und sein geladener Teil ist P.“ ρ = 0,9993036858 und δ_e = 132,637564° sind nur die
   Koordinaten des ungeladenen Teils (Zahlen).
2. **Zweite Ordnung (K2):** Additive Form und Drehungsform aus H498 haben bis zur dritten Ordnung denselben ungeladenen Teil (Unterschied Ordnung κ⁴, Zahlen). Sie unterscheiden sich im geladenen Teil zweiter Ordnung
   (0,404 κ², fast ganz in G_sym), den die additive Form null setzt. X_A − X ist 0,224 κ² und liegt in G_sym. Der Unterschied in der Mischung ist unter 0,05σ.
3. **„Nur Ströme“ folgt nicht aus der Symmetrie (K3):** Der Raum der äquivarianten linearen Abbildungen vom Kopien-Dublett in das spurfreie Herm(3) hat für alle 12 Zuordnungen Dimension 3 (G_anti 1, G_sym 2, Zirkulanten 0).
   Die Dimension 1 aus H258/H454 gilt nur für das Ziel „Ströme“. Die Daten begrenzen einen symmetrischen Anteil: relativ zum Stromanteil je nach Richtung η höchstens etwa 0,035 (η = 45°, kleinstes Randintervall) bis über 1 (η = 135°, positive Seite; Intervalle in der Tabelle),
   fast immer durch sin²θ₁₃. Das ist eine Verträglichkeitsaussage (rückwärts bestimmt), keine Herleitung.
4. **Keine Quelle im Bestand (K4):** (a) Linearität ist Ansatz (H258) plus Setzung Z4 (H261); H260: keine Herleitung aus einer Wirkung. (b) „Nur G_anti“ ist die Setzung aus H246; H253 hat den einzigen Wirkungskandidaten widerlegt;
   H264: „Herleitung aus der Feldgleichung fehlt“. (c) „Z2/Z3 für die volle Matrix“ ist die Lesart (L) aus H496. Hergeleitet ist nur: G ist der massenerhaltende Tangentialraum (H253), G_anti ist umlauffrei (H254),
   K₂ die massenerhaltende Richtung in der Ebene (H206).
5. **Bilanz H496 bis H500:** Im vollen Modell der geladenen Leptonen stehen drei Aussagen als gesetzt nebeneinander: (i) das Spektrum der vollen Matrix ist das von C₀ (Z2 und Z3 für die volle Matrix gelesen), (ii) der geladene Teil
   ist ein reiner Strom aus der äquivarianten Kopplung (H258, H246), (iii) die Stärke (Z4, H261) und die Zuordnung (B4). (i) bis (iii) sind in der Seed-Liste schon enthalten (Z2, Z3, Z4, B4 und der Bestandsvermerk zur äquivarianten Kopplung);
   ein neuer Eintrag entsteht nicht. Exakt neu aus dem Block: ρ² = 1 − κ²/3 (H496), P senkrecht zum Kommutanten (H498), geschlossene Form von X und der Satz zur μ–τ-Symmetrie reiner Strom-Drehungen (H499), Dimension 3 des
   äquivarianten Raums (H500).
6. **Nicht blind:** K0, K1. **Blind:** K2 (Zahlen), K3, K4. OP3 (Koide und Leptonmassen, Z2) und OP4 bleiben offen und werden nicht als geschlossen dargestellt. Eine Empfehlung zum Strang wird nicht ausgesprochen.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): K1 (Kennzeichnung der additiven Form, Zählung 6), K2 (zweite Ordnung, in Zahlen), die Dimension 3 des äquivarianten Raums.
- Gesetzt: Linearität, „nur Ströme“, Bahn von C₀ (Z2, Z3 für M), Stärke (Z4), Zuordnung (B4).
- Nur umbenannt: „M auf der Bahn von C₀“ ist die Lesart (L) aus H496 in anderer Form.
- Rückwärts bestimmt: die Schranken an den symmetrischen Anteil (Verträglichkeit mit dem Fenster, kein Test).

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. Vermerk: „nur Ströme“ (H246) ist nicht durch die Symmetrie erzwungen (Dimension 3). Die äquivariante Kopplung H258/H246
hat in der Seed-Liste keinen eigenen Eintrag: Sie steht nur als Bestandsvermerk in der gestrichenen Zeile B1 („äquivariante Kopien-Kopplung H258“, mit Z4 und S3) und im Eintrag H450 vom 05.12.2026; die Setzung „nur G_anti“ (H246) kommt in der Seed-Liste
nicht vor. Gemeldet, nichts geändert; die Einordnung ist Sache des Autors. Register unverändert.

## Grenzen
- Fundstellen nur durch Stichwortsuche; Aussagen ohne die gesuchten Wörter können übersehen sein; Zeilenangaben nur, wo die Suche sie lieferte (`k731_fundstellen.md`).
- Der Wolfram-Erstlauf war falsch und ist verworfen (`FindRoot` für θ ohne `?NumericQ`-Schutz gab θ = −2,2003 und imaginäres ρ; `$MinPrecision = 30` erzwang 30 Stellen). Die Wolfram-Ausgabe `k731b_out.txt` stammt aus drei Aufrufen und ist von Hand
  übertragen; die zusammengeführte `.wl`-Datei ist nicht als Ganzes gelaufen. Warnungen: Symbol::undefined2, FindRoot::precw / bddir / cvmit, General::messages.
- Python: `fsolve` meldet mehrfach „not making good progress“ und „xtol too small“ (`k731_err.txt`); die Wurzeln sind in K0/K1 gegen mpmath und Wolfram bestätigt, die Warnung betrifft nur die letzte Toleranz.
- Die Eichgleichungen von X_A (K2) sind nur auf etwa 10⁻¹⁶ erfüllt (nicht auf 40 Stellen).
- Die Basis L₁, L₂ von Hom(D → G_sym) ist nur bis auf die Drehung η bestimmt; die Fensterintervalle gelten für diesen Massenfit-Zweig und diese Schrittweite (0,002) und für die in der Tabelle ausgegebenen η (Schritt 15°).
- σ von sin²θ₂₃ stammt aus H126 (alte Tabelle in `h126/k257_test_h126.py`), Aktualität nicht geprüft; σ von sin²θ₁₂ und sin²θ₁₃ aus k525.

## Mögliche nächste Frage (nicht gerechnet)
Schließt eine Bestandsbedingung (zum Beispiel die Prüfgleichung der Ströme aus H293 oder die Umlauffreiheit) die zwei symmetrischen Komponenten aus, sodass „nur Ströme“ folgt?
