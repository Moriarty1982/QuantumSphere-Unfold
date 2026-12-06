# Ergebnis H499 · Der Erzeuger X ist ad(C₀)⁻¹ P: keine eigene Regel aus Strömen, die Abweichung von der μ–τ-Symmetrie kommt aus den Massenlücken

Datum 06.12.2026. Vorab `Vorab_H499.md` (Commit 7730c7f, vor der Rechnung, unverändert). Rechnung `k730_erzeuger_x_h499.py` mit Ausgabe `k730_out.txt`
(Python, sympy exakt, mpmath 40 Stellen, numpy, scipy), Gegenprobe `k730b_gegenprobe.wl` mit Ausgabe `k730b_out.txt` (Wolfram Language über den Wolfram-Evaluator,
Ausgabe von Hand übertragen), Fundstellen `k730_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen:
Sonnet-Subagent.

## Urteil: trägt teilweise (nach dem Wortlaut der Vorab-Regel); der Sache nach folgt keine eigene Regel
- Klasse R (Drehungen aus Strömen, reell) erreicht das Fenster nicht. Klasse RΩ (Drehung plus diagonale Ortsphasen) erreicht es, aber nur mit angepassten Parametern;
  das ist die Klausel „trägt teilweise“.
- Offen gesagt: RΩ hat fünf Parameter für vier Größen und trifft das Register deshalb zwangsläufig; dieser Teil des Kriteriums hat keinen Prüfwert, das hätte die
  Vorab-Notiz sehen müssen. Der Punkt ohne Anpassung (Ortsphasen aus H272 B2, Drehung = Vektorteil von X) liegt nicht im Fenster (Tabelle K4). Die nötigen Phasen
  sind etwa 2,8- bis 3,1-mal so groß (im Betrag des Phasenvektors) wie die Ortsphasen aus H272 B2. Die Klausel „trägt“ ist nicht erfüllt.

## Befunde
Kontrolle K0 bestanden (Python und Wolfram gleich). Eingaben aus k525 wie in H498: φ = 0,0395773407, κ = 0,064625308748, a = −31,133807°, s = +1, δ₀ = 132,732385°.
Eigenwerte von C₀ (Basis D wie H272 A2): λ₀ = 0,0403500901 (Achse, Elektron), λ₊ = 2,3794382262 (τ), λ₋ = 0,5802116836 (μ).

| Teil | Befund | Status |
|---|---|---|
| K0 | ‖X‖ = 0,08687099 und Bruchteile 0,280873 / 0,719127 wie in H498; ‖i[X, C₀] − P‖ = 4,4·10⁻¹⁷; X hermitesch (7,8·10⁻¹⁸). Form von C und P aus H272 A2 in der Basis D: D T D = S (reine Verschiebung) exakt (sympy), C_D(ρ, δ) = 1 + (ρ/√2)[cos δ (S + Sᵀ) + sin δ (1,1,1)·L] (Rest 0), S + Sᵀ = 3nnᵀ − 1 = 2 − 3L_n² (exakt), D P D = B·L mit B = (0,018013, 0,019291, −0,037304), |B|² = κ²/2, n·B = −4,8·10⁻²⁰ (|B| = 0,0456969941 = κ/√2). Wolfram: B und n·B = 0 (10⁻⁴⁰) gleich. | gerechnet, Wolfram gleich |
| K1 | Geschlossene Form (sympy exakt, allgemeiner Ansatz mit Vektorteil x₁B + x₂B×n und Tensorteil {L_n, y₁B + y₂B×n}): x₁ = y₁ = 0, x₂ = b/(b² − d²) = (g₊ − g₋)/2, y₂ = −d/(b² − d²) = (g₊ + g₋)/2. Also **X = α (b·L) + β {n̂·L, b·L}** mit b = B × n̂, **α = (g₊ − g₋)/2** (halbe Differenz), **β = (g₊ + g₋)/2** (Mittel) und g± = 1/(λ± − λ₀). Die Lücken sind λ₊ − λ₀ = 2,33908814 und λ₋ − λ₀ = 0,53986159, also g₊ = 0,4275170245, g₋ = 1,8523266186, α = −0,7124047970, β = +1,1399218215, α/β = −0,62495935. Normen: ‖X‖² = 2|b|²(α² + β²); Bruchteil Vektorteil α²/(α² + β²) = (g₊ − g₋)²/(2(g₊² + g₋²)) = 0,280873, Tensorteil (g₊ + g₋)²/(2(g₊² + g₋²)) = 0,719127; ‖X‖ aus der Formel 0,08687099. Zuordnung: Vektorteil = X_anti (Strom, G_anti; ‖D X_v D − X_anti‖ = 1,1·10⁻¹⁶), Tensorteil = X_sym (G_sym; 1,1·10⁻¹⁶). Rest gegen das numerische X aus H498: 6,7·10⁻¹⁷ (doppelte Genauigkeit). mpmath (40 Stellen): ‖i[X_cf, C₀] − P‖_max = 2,2·10⁻⁴². Wolfram (symbolisch und 40 Stellen): x₂ = (g₊ − g₋)/2 und y₂ = (g₊ + g₋)/2 (Differenz 0), α = −0,71240479702164300634, β = 1,1399218215295662377, ‖i[X, C₀] − P‖ = 0 (10⁻³⁹), Bruchteile 0,280872598780308 / 0,719127401219692. | exakt, Wolfram gleich |
| K1 (Tabelle über δ) | Bei festem P: Die Gewichte hängen an den Massenlücken und ändern sich stark mit δ. δ = 121,27°: Vektor 0,4747, Tensor 0,5253 (‖X‖ = 0,840); 129,87°: 0,3234 / 0,6766; **132,73° (δ₀): 0,2809 / 0,7191**; 135,60°: 0,2423 / 0,7577; 144,19°: 0,1478 / 0,8522; 0,30 rad: 0,0309 / 0,9691; **δ = π/2: 1,0000 / 0,0000 (reiner Vektorteil, β = 0)**; 103,13°: 0,8596 / 0,1404; δ = π: 0 / 1 (λ₊ = λ₋, X dort nicht eindeutig). Die Lücken verschwinden bei tan δ = ±√3 (δ = 60°, 120°, 240°, 300°); dort divergieren g₊ bzw. g₋. | gerechnet |
| K2 | Klasse R, W = exp(i t û·L) (reelle Drehung), M = W C₀ W†. R C₀ Rᵀ = c + d (n′·L)² + b (n′·L) mit n′ = R n: nur die Achse n′ zählt, effektiv zwei Parameter. Stichprobe 200000 Drehungen (Haar): s₂₃ von 0,5 bis 0,500000000527, δ_CP in {90°, 270°} (Abweichung höchstens 1,26·10⁻⁶ Grad); s₁₂ und s₁₃ laufen über fast ganz (0, 1). Anteil im Fenster: s₁₂ 0,0175, s₁₃ 0,0074, s₂₃ 1,0000, δ_CP 0,0000; alle vier: 0 von 200000. Lokale Verfeinerung (60 Starts): kleinster Abstand² zum Register 5,395 bei (0,304050; 0,021800; 0,500000; 90°), das heißt s₁₂ und s₁₃ exakt, aber s₂₃ +0,324 (Registereinheit) und δ_CP −11,5° vom Registerwert; zur Messung +0,07σ, −1,21σ, +1,76σ. Achse n′ = (0,561054; 0,56411; 0,605804), 2,03° von n. Einzeln erreichbar: s₁₂ und s₁₃ bis 10⁻¹³, s₂₃ nie näher als 0,3241, δ_CP nie näher als 2,3 (Einheiten Grad/5). Fenster-Suche: kleinste Verletzung² 1,69 (nur δ_CP verletzt, 1,3). **Fenster nicht erreicht.** Wolfram: fünf Drehungen alle s₂₃ = 0,500000000000, δ_CP = 90° (eine 270°). | gerechnet, Wolfram gleich |
| K3 | Grund für s₂₃ = ½ und |δ_CP| = 90° in der ganzen Klasse R (sympy exakt): Für reelles q ist qᵀL_n′q = 0 (L imaginär antisymmetrisch), und qᵀ(P₊ + P₋)q = |q|² − (n′·q)² modulo |n′|² = 1. Also |⟨v_μ|q⟩|² = |⟨v_τ|q⟩|² = (|q|² − (n′·q)²)/2 für jeden reellen Vektor q; die Neutrino-Spalten (N̂, H173/H269) sind reell. Damit |U_μj|² = |U_τj|² für alle j (μ–τ-Spiegelsymmetrie), |U_ej|² = (n′·q_j)², aus Einheitlichkeit s₂₃ = ½, und der Zähler von cos δ_CP verschwindet identisch (Wolfram: 0), also |sin δ_CP| = 1. Antiunitäre Form: die komplexe Konjugation K vertauscht die Eigenräume μ und τ (|U_e†·conj(U_e)| ist die Permutation μ ↔ τ) und lässt e fest; conj(M) = M(−n′) = ΠMΠᵀ mit Π = Drehung um π um eine Achse senkrecht zu n′. Proben: 5000 zufällige (û, t): max |s₂₃ − ½| = 1,71·10⁻¹¹, max ‖sin δ| − 1| = 2,0·10⁻⁹ (die größten Abweichungen nahe s₁₃ → 0, Entartungsrauschen); 1000 Einzelfälle über km.angles: 1,03·10⁻¹¹ und 7,1·10⁻¹¹; mpmath (40 Stellen, 12 Drehungen): 4,6·10⁻⁴⁰ und 1,4·10⁻³⁹. Das Vorzeichen von δ_CP (90° oder 270°) folgt aus J (Anteil 0,538 gegen 0,462). | exakt (Beweis) und gerechnet |
| K4 | Klasse RΩ, Ω = diag(e^{iw_k}), w₀ = 0 (zwei Phasen), Reihenfolgen Ω·R (vier effektive Parameter) und R·Ω (fünf). **Beide erreichen das Register** (Abstand² 8,6·10⁻²⁸ bzw. 9,9·10⁻²⁸, alle 160 Starts) und das Fenster (Verletzung 0). Kleinste Parameter (Kosten |w|² + t²): Ω·R w = (0; +6,955°; +2,429°), t = 1,917°; R·Ω w = (0; +6,130°; +2,427°), t = 2,650°. H272 B2 (Fit an gemessene Massen): Ortsphasen (0; 2,090333°; 1,078948°); Betrag des Phasenvektors 2,35°, also die nötigen Phasen 3,1-mal (Ω·R: 7,37°) und 2,8-mal (R·Ω: 6,59°). Der Vektorteil von X ist eine reelle Drehung um 1,865° (t_v = 0,032555 rad) um u_v = (−0,715047; 0,69889; 0,016156), senkrecht zu n; die angepasste Achse von Ω·R liegt 2,56° von u_v. **Punkt ohne Anpassung** (Ω aus H272 B2, Drehung = exp(iX_v)), (s₁₂, s₁₃, s₂₃, δ_CP): nur Ω_B2 (0,323675; 0,014368; 0,500742; 95,32°; Abstand² 187,2); nur exp(iX_v) (0,303692; 0,020673; 0,500000; 90°; 9,45); Ω_B2·exp(iX_v) (0,303681; 0,020776; 0,500511; 94,46°; 5,454; zur Messung +0,01σ, −3,04σ, +1,79σ); exp(iX_v)·Ω_B2 (0,303683; 0,020779; 0,500406; 94,48°; 5,418); mit Ω_B2⁻¹ (0,303681; 0,020776; 0,499489; 85,54°; 13,62). **Nicht im Fenster** (s₁₃ −3,0σ zur Messung, δ_CP 7° neben dem Register). Halb angepasst: Ω_B2 fest, R frei: nicht im Fenster (t = 11,5° bzw. 31,2°; Abstand² 2,165 bzw. 1,256); R = exp(iX_v) fest, Ω frei: im Fenster mit w = (0; +7,598°; +3,023°) bzw. (0; +7,441°; +2,980°) (Abstand² 0,3087 bzw. 0,2652). Alle Spektren gleich dem von C₀. | gerechnet; Fenster-Punkt nur mit angepassten Phasen |
| K5 | Mischung (s₁₂, s₁₃, s₂₃, δ_CP): C₀ allein (0,323687; 0,014263; 0,500000; 90°); nur Vektorteil X_v (0,303692; 0,020673; 0,500000; 90°; s₁₃ −2,01 Registereinheiten, außerhalb); nur Tensorteil X_t (0,324089; 0,015371; 0,495263; 104,14°; s₁₂ +3,2σ, s₁₃ −12,7σ zur Messung); beide (0,304111; 0,021770; 0,494409; 101,42°; im Fenster, gleichwertig mit H498). β-Anstieg X_v + s X_t (s = β/β_voll), s₂₃ und δ_CP: s = 0: 0,500000, 90°; 0,25: 0,498603, 92,91°; 0,5: 0,497206, 95,80°; 0,75: 0,495808, 98,64°; 1: 0,494409, 101,42°. s₁₃ steigt dabei von 0,020673 über 0,020741, 0,020947, 0,021290 auf 0,021770 (Register 0,021797). Erste Ordnung additiv: C₀ + i[X_v, C₀] (0,303734; 0,020658; 0,499946; 89,94°), C₀ + i[X_t, C₀] (0,324173; 0,015334; 0,495446; 104,21°), C₀ + i[X, C₀] = C₀ + P (0,304238; 0,021713; 0,494533; 101,46°). Beitrag zu P: i[X_v, C₀] hat ‖·‖ = 0,078150 und Projektion auf P −0,640889·‖P‖², i[X_t, C₀] ‖·‖ = 0,125049 und +1,640889·‖P‖² (die Summe der Projektionen ist 1). | gerechnet, Wolfram gleich |

## Was das heißt
1. **X hat eine exakte geschlossene Form: X = α (b·L) + β {n̂·L, b·L}** mit b = B × n̂, α = halbe Differenz und β = Mittel der Kehrwerte der zwei Massenlücken g± = 1/(λ± − λ₀).
   Der Vektorteil ist der Stromanteil (28,1 Prozent), der Tensorteil der symmetrische Anteil (71,9 Prozent). X ist also ad(C₀)⁻¹ P, die Störungsrechnung erster Ordnung
   der additiven Form. Die Gewichte hängen an den Massenlücken und ändern sich mit δ (Tabelle K1; bei δ = π/2 ist X ein reiner Vektorteil).
2. **Satz (exakt): Jede Drehung aus Strömen allein (reelle Drehung von C₀) gibt sin²θ₂₃ = ½ und |δ_CP| = 90° exakt, für jede Achse und jeden Winkel.**
   Grund: Für reelle Drehungen sind die μ- und τ-Eigenvektoren zueinander komplex konjugiert und die Neutrino-Spalten reell, also |U_μj| = |U_τj| (μ–τ-Spiegelsymmetrie).
   sin²θ₁₂ und sin²θ₁₃ lassen sich dabei exakt treffen (Tabelle K2: Abstand 2,6·10⁻¹⁴ bzw. 6,8·10⁻¹³ je einzeln, zusammen am Minimum bei 0,304050 und 0,021800).
3. **Die Abweichung des Registers von der μ–τ-Symmetrie** (sin²θ₂₃ = 0,494488 statt ½, δ_CP = 101,51° statt 90°) **kommt allein aus dem Tensorteil**, also aus dem Mittel
   der Kehrwerte der Massenlücken (β-Anstieg, Tabelle K5: s₂₃ und δ_CP laufen mit β von 0,5 und 90° auf 0,4944 und 101,4°). Das ist eine Folge der additiven Kopplung von P an
   den Massen-Operator; ein Strom als reiner Erzeuger kann sie nicht liefern.
4. **Folge für H498:** Die Drehungsform ist eine Umschreibung der additiven Form (erste Ordnung), keine eigene Regel des Bestands. Die Frage, warum P additiv in die
   Massenmatrix kommt, bleibt offen; die additive Form ist aber nicht beliebig ersetzbar: Sie ist es, die δ_CP von 90° wegbringt. Die Anmerkung zu Z2 (H496 bis H498: für die
   volle Matrix nur gelesen) bleibt bestehen.
5. **Nicht blind:** K0, K1 (aus H272 A2 erwartet), die Erwartung zu K2 (eingetroffen). **Blind:** K3 (Grund), K4, K5.
6. OP3 (Koide und Leptonmassen, Z2) und OP4 bleiben offen und werden nicht als geschlossen dargestellt. Eine Empfehlung, den Strang anzuhalten, wird nicht ausgesprochen.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): die geschlossene Form von X (K1), der Satz zu reellen Drehungen mit Grund (K3), die Zuordnung Vektorteil = X_anti und Tensorteil = X_sym.
  Gerechnet: K2 (Stichprobe und Minimum), K4, K5.
- Gesetzt: die additive Form (ohne Begründung im Bestand); weiter κ (H261), a (H263), s.
- Nur umbenannt: Die Drehungsform aus H498 ist die additive Form in erster Ordnung.
- Nachträglich: der Vergleich der nötigen Ortsphasen mit H272 B2.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt. Anmerkung zu Z2 (H496 bis H498) bleibt bestehen. Die Tabelle der Einträge bleibt unverändert,
das Register ebenfalls.

## Grenzen
- Fehlläufe im Lauf (`k730_fundstellen.md`): Erstlauf ZeroDivisionError in der δ-Tabelle (β = 0 bei δ = π/2), abgesichert; zweiter Lauf NameError (`u3` statt `u3_`), Abschnitt
  neu geschrieben; die erste Fassung der Suche nach den kleinsten Phasen (SLSQP mit Gleichungsnebenbedingung) fand für „Register“ keine Lösung, ersetzt durch Strafen-Fortsetzung
  (Laufzeit danach rund 2,7 Minuten); die sympy-Vereinfachung von qᵀL_n′²q ersetzt durch einen Polynomrest modulo |n′|² = 1.
- Bei δ = π (λ₊ = λ₋) ist X nicht eindeutig; der Vergleich „Rest gegen direkt“ in der δ-Tabelle zeigt dort 2,5·10⁻² (entarteter Fall, kein Fehler der Formel).
- Die K4-Minima der Parametergröße sind nur lokal (je 30 Starts aus den Lösungen der Hauptsuche). Die Gewichtung |ω|² gegen t² ist eine Wahl des kleinen Modells; das Fenster in der
  Suche ist leicht verengt (Hinge-Residuen zu 2σ der Messung und 5° vom Registerwert 101,5°). Die Aussage „etwa 3-mal so groß“ hängt an dieser Wahl; bei der Kostenfunktion nur
  |w|² werden die Phasen kleiner (|w| 1,6 bis 5,1°), dafür wird der Drehwinkel groß (t 71° bis 131°, Kipp der Achse bis 70°).
- Die Fundstellensuche ist eine reine Stichwortsuche; keine Fundstelle beantwortet die Frage (`k730_fundstellen.md`).
- Die Wolfram-Ausgabe `k730b_out.txt` ist von Hand aus dem Werkzeugergebnis übertragen (Nullen 10⁻⁴⁰ als 0 gekürzt, Datei nach dem Lauf kosmetisch angeglichen; Warnungen
  Symbol::undefined2 und General::messages, keine Fehlschläge). Die Gegenprobe deckt K1, K3 (Zähler von cos δ_CP), K5 und fünf Drehungen aus K2 ab, nicht die Stichprobe, nicht K4.
- Messwerte-σ wie in H498 (sin²θ₂₃ 0,470 ± 0,017 aus `h126/k257_test_h126.py:39`, Aktualität nicht geprüft; sin²θ₁₂ und sin²θ₁₃ aus k525 INPUTS und k370).

## Mögliche nächste Frage (nicht gerechnet)
Gibt es im Bestand einen Grund, dass der Strom additiv an den Massen-Operator koppelt (zum Beispiel als Term derselben Feldgleichung, aus der C kommt), sodass die Brechung
der μ–τ-Symmetrie und δ_CP ≠ 90° daraus folgen?
