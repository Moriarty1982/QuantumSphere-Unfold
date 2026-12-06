# Ergebnis H498 · Die Störung P als Drehung von C: möglich und in der Mischung gleichwertig, aber nicht aus dem Bestand

Datum 06.12.2026. Vorab `Vorab_H498.md` (Commit 2f15bd7, vor der Rechnung, unverändert). Rechnung `k729_strom_massenterm_h498.py` mit Ausgabe `k729_out.txt`
(Python, sympy exakt, mpmath, numpy), Gegenprobe `k729b_gegenprobe.wl` mit Ausgabe `k729b_out.txt` (Wolfram Language über den Wolfram-Evaluator, Ausgabe von Hand
übertragen), Fundstellen `k729_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent.

## Urteil: trägt teilweise
Nach der Vorab-Regel: K1 ist erfüllt, K3 ist „gleichwertig“, aber K2 hat einen Rest und K4(b) ist nicht erfüllt. Die Drehungsform ist möglich und in der Mischung
gleichwertig mit dem Register, sie folgt aber nicht aus dem Bestand.

## Befunde
Kontrolle K0 bestanden (Python und Wolfram gleich). Eingaben aus k525: φ = 0,0395773407, κ = 0,064625308748 (κ² = 4,1764·10⁻³), a = −31,133807°, s = +1.

| Teil | Befund | Status |
|---|---|---|
| K0 | Die additive Form M_A = C(ρ, δ_e) + P mit ρ = √(1 − κ²/3) = 0,9993036858 und δ_e = 132,637564° gibt die Registerwerte (sin²θ₁₂ 0,304046, sin²θ₁₃ 0,021797, sin²θ₂₃ 0,494488, δ_CP 101,5106°) und den Seed-Fit aus H496 wieder (ρ-Differenz +1,81·10⁻¹¹, δ_e-Differenz +3,01·10⁻⁹ Grad). Eigenwerte von M_A gleich dem Seed (max. Abweichung 8,9·10⁻¹⁶), Spur(M_A²)/Spur(M_A)² = ⅔. Wolfram: ρ = 0,999303685818, δ_e = 132,637564003°, Mischung gleich. | gerechnet, Wolfram gleich |
| K1 | Spur(A†P) = 0 für A = 1, T, T² exakt (sympy, allgemein in s, κ, a); P steht senkrecht auf dem Kommutanten von C₀ = C(1, δ₀), δ₀ = 2π/3 + π/12 − φ = 132,732385°. Die Eigenwerte von C₀ sind verschieden (kleinster Abstand 0,539862). Diagonale von P in der Eigenbasis von C₀: höchstens 1,06·10⁻¹⁷. X ist eindeutig und hermitesch (7,8·10⁻¹⁸), senkrecht auf 1, T, T²; Probe ‖i[X, C₀] − P‖ = 4,4·10⁻¹⁷; ‖X‖ = 0,08687099, ‖P‖ = 0,06462531. Zweite Ordnung: ‖M_D − (C₀ + P_t)‖/(tκ)² = 0,844152 (t = 1), 0,844400 (½), 0,844462 (¼), 0,844477 (⅛), beschränkt, während das Verhältnis zu (tκ)³ mit 1/t wächst (13,06 bis 104,5). Spektrum von M_D gleich dem von C₀ (max. Abweichung 4,4·10⁻¹⁶): {0,04035009, 0,58021168, 2,37943823}, K = Spur(M_D²)/Spur(M_D)² = ⅔, ρ = 1. Wolfram: ‖X‖ = 0,0868709917908, Verhältnis 0,8441522815, 0,8444000505, 0,8444620029, Spektrum gleich. | gerechnet, exakt bzw. hochgenau, Wolfram gleich |
| K2 | Zerlegung ‖X‖² = 7,5466·10⁻³: Bruchteil in G_anti = span{j_ab} 0,280873 (28,1 Prozent), in G_sym (reell symmetrisch, spurfrei, nicht zirkulant) 0,719127 (71,9 Prozent), zirkulant-symmetrisch 2·10⁻³¹, Rest 1,3·10⁻³¹. Im anti-Anteil: x = (j₀₁, j₁₂, j₀₂) = (0,00052597, −0,02327817, 0,02275220), Summe 3·10⁻¹⁷ (senkrecht zur Zirkulant-Richtung). Re(X) symmetrisch, Im(X) antisymmetrisch (6,9·10⁻¹⁸). X ist also kein Strom: Rest 72 Prozent. Der Stromanteil allein reproduziert P nicht: ‖i[X_anti, C₀] − P‖ = 0,1250 bei ‖P‖ = 0,06463; i[X_anti, C₀] liegt zu 0,927 außerhalb von span{j_ab}; mit bestem Faktor c = −0,4383 bleibt ‖i[cX_anti, C₀] − P‖ = 0,0548 (0,848 von ‖P‖). Wolfram: Bruchteile 0,28087259878031 und 0,71912740121969, x_ab gleich (dim G_sym 5 gegen 4 durch einen abhängigen Vektor, Bruchteile gleich). | gerechnet, Wolfram gleich |
| K3 | Mischung (sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ_CP): Register 0,304046, 0,021797, 0,494488, 101,5106°; M_D = e^{iX}C₀e^{−iX}: 0,304111, 0,021770, 0,494409, 101,4245°. Abweichung von M_D zum Register: +6,52·10⁻⁵ (+0,010σ), −2,71·10⁻⁵ (−0,048σ), −7,87·10⁻⁵ (−0,005σ), −0,086°; |Ue1|² 0,680740 gegen 0,680785, sin δ 0,980187 gegen 0,979888. Abstand zur Messung (σ: 0,0064 JUNO 2026, 0,00056 NuFIT 6.1, 0,017 aus k257/H126; δ_CP 212 +26 −41°): M_D +0,08σ, −1,27σ, +1,44σ; Register +0,07σ, −1,22σ, +1,44σ. Alle Abweichungen unter 0,1σ und unter 1°, gleicher Quadrant, im 2σ-Fenster: **gleichwertig**. Zum Vergleich: M_A (additiv, Seed-Massen) weicht vom Register um höchstens 2,4·10⁻⁷ (Winkel) und 4,5·10⁻⁵° (δ_CP) ab. C₀ allein: 0,323687, 0,014263, 0,500000, 90° (+3,07σ, −13,45σ, +0,32σ zum Register), nicht gleichwertig. Nur der Stromanteil von X exponiert, M(X_anti): 0,303692, 0,020673, 0,500000, 90° (−0,055σ, −2,01σ, +0,32σ, −11,5° zum Register; −3,23σ zur Messung bei sin²θ₁₃), nicht gleichwertig und außerhalb des 2σ-Fensters; M(X′) mit X′ = cX_anti: 0,332516, 0,011819, 0,5, 90° (+4,45σ, −17,8σ), nicht gleichwertig. In M(X_anti), M(X′) und C₀ sind sin²θ₂₃ = 0,5 und δ_CP = 90° exakt. Alle Spektren gleich dem von C₀. Wolfram: M_D {0,3041107524, 0,02176959757, 0,4944088998, 101,4245120°}, M(X_anti) {0,3036923664, 0,02067281978, 0,5, 90°}, c = −0,4382548024. | gerechnet, Wolfram gleich |
| K4(a) | Kein Fund beantwortet die Frage. Der Bestand nennt P überall additiv (`C + P`, k525_modell.py:112, 139–146; H495 Ergebnis Z. 42; H497 Ergebnis Z. 40–42; H174a), ohne Begründung; H246 nur additive Störungen; eine Konjugations- oder Drehungsform der geladenen Massenmatrix kommt in H174–H176, H207, H208, H246–H269, H272 nicht vor. H272 B2 (C + P = Ω[1 + H(r, Φ)]Ω†, Ω Diagonalmatrix) ist eine exakte Umschreibung der Summe durch Eichphasen, keine Drehung von C durch P. H429 T2: C(ρ, δ + 2π/3) = DCD⁻¹ exakt, aber DPD⁻¹ ≠ P (Abweichung 0,0646); Konjugation tritt nur als ℤ₃-Symmetrie von C auf. H300: Massen-Operator C(1, d) ohne P. Eine Regel Strom → Massenterm steht nirgends. | gelesen (Stichwortsuche) |
| K4(b) | Auf dem Spann der drei Richtungen (Sedenionen wie k517/k728, I = −2G mit Rest 6·10⁻¹⁷) sind ad(σY_ab), L(σY_ab) und R(σY_ab) projiziert rein antilinear bezüglich I: C-linearer Anteil 0,0000, antilinearer Anteil 4,0 (ad) bzw. 2,0 (L, R), je Kante, in Lage (N) und (G), bei δ = π/12, π/12 − φ und phasenfrei; sie wirken als z ↦ c_ab j_ab z̄ (|c| = 2 bzw. 1, kantenabhängige Phase). Der Spann ist unter ihnen nicht invariant (Leck relativ 0,577 in Lage (N), in Lage (G) 0,447 für ad und 0,577 für L, R). Also stimmen sie nicht bis auf einen gemeinsamen Faktor mit den Matrizen j_ab überein. Der H300-Operator C_op = 1 + (A + A⁻¹)/√2 lässt den Spann invariant (Rest 0), ist C-linear (antilinearer Anteil 1,4·10⁻¹⁶) und hermitesch (5,6·10⁻¹⁷) und stimmt mit Cmat(1, δ₀) überein, wenn man mit D = diag(1, −1, 1) konjugiert (Abweichung 5,6·10⁻¹⁷; ohne D 1,414; Cmat(1, δ₀) = C₀ exakt). Die Konjugation damit reproduziert M_D nicht: ‖C_c − M_D‖_F = 9,1349·10⁻² bei x = 0, und die freie Anpassung von x (drei reelle Koeffizienten) bleibt bei x = 0 mit demselben Wert, in allen zwölf Varianten (ad, L, R; Erzeuger projiziert und voll 16×16 eingeschränkt; Y bei π/12, π/12 − φ und phasenfrei). Zum Vergleich ‖C₀ + P − M_D‖_HS = 3,5255·10⁻³ (die 6×6-Frobenius-Norm ist √2 mal die HS-Norm). Mit x = ±x_ab(X_anti)/2 wird der Abstand größer (0,1476 phasenfrei, 0,1247 bei π/12); Zufallsscan über 4000 x in [−0,3; 0,3]³: kleinster Abstand 0,1149 (phasenfrei) bzw. 0,1783 (π/12), gegen 0,0913 bei x = 0. Nicht erfüllt. | gerechnet, nur Python (doppelte Genauigkeit), keine Wolfram-Gegenprobe |

## Was das heißt
1. **P ist in erster Ordnung eine Drehung von C.** P steht exakt senkrecht auf dem Kommutanten von C (1, T, T²). Es gibt deshalb genau ein hermitesches X senkrecht
   zum Kommutanten mit i[X, C₀] = P, und M_D = e^{iX}C₀e^{−iX} = C₀ + P + O(κ²); das Verhältnis ‖M_D − (C₀ + P)‖/κ² liegt bei 0,844. Das erklärt ρ = 0,9993
   anders als H496: Die additive Form ändert das Spektrum erst in zweiter Ordnung (Spur(M²) = 3 + 3ρ² + κ²), und ρ² = 1 − κ²/3 gleicht genau diese zweite Ordnung aus.
2. **In der Drehungsform hat die volle Matrix exakt das Spektrum von C₀.** ρ = 1 und K = ⅔ gelten für C und für die volle Matrix zugleich; die Frage „Kern aus C
   oder aus M“ (H496, H497) stellt sich dort nicht. Die Mischung ist gleichwertig mit dem Register: Abweichungen höchstens 0,048σ und 0,086° (Tabelle K3); der
   Abstand zur Messung ist gleich (+0,08σ, −1,27σ, +1,44σ gegen +0,07σ, −1,22σ, +1,44σ).
3. **Aber der Erzeuger X ist kein Strom.** Nur 28,1 Prozent von ‖X‖² liegen in G_anti = span{j_ab}, 71,9 Prozent in G_sym. Der Stromanteil allein reproduziert P nicht
   und gibt sin²θ₂₃ = 0,5 und δ_CP = 90° exakt und sin²θ₁₃ = 0,020673, das ist −2,0σ zum Register und −3,2σ zur Messung, außerhalb des Fensters. Die Hypothese
   „Strom als Erzeuger wirkt durch Konjugation“ aus der Vorab-Notiz trägt in dieser Form also nicht.
4. **Auf der Algebra-Seite wirken ad, L und R der Ströme auf dem Spann der drei Richtungen antilinear bezüglich I = −2G** und lassen den Spann nicht invariant;
   die Konjugation des H300-Operators damit reproduziert M_D nicht (Abstand 0,0913 bei x = 0 und als Minimum der Anpassung). Der H300-Operator selbst stimmt mit
   Cmat(1, δ₀) überein (mit D = diag(1, −1, 1)).
5. **Der Bestand nennt P überall additiv, ohne Begründung** (K4(a)); eine Regel Strom → Massenterm steht nirgends. H272 B2 (C + P = Ω[1 + H]Ω†) ist eine
   Umschreibung der Summe, keine Drehung durch P.
6. **Folge:** Die additive Form mit ρ² = 1 − κ²/3 (Register, H496) und die Drehungsform mit ρ = 1 sind zwei Fassungen desselben Modells, die sich in den Massen gar
   nicht (gleiches Spektrum) und in der Mischung um höchstens die in K3 genannten Beträge unterscheiden (weit unter der Messgenauigkeit). Welche Fassung gilt,
   legt der Bestand nicht fest. Ob das volle Modell künftig die Drehungsform benutzt, entscheidet der Autor; das Register v5.11.0 bleibt eingefroren.
7. OP3 (Koide und Leptonmassen, Z2) und OP4 bleiben offen und werden nicht als geschlossen dargestellt. Eine Empfehlung, den Strang anzuhalten, wird nicht
   ausgesprochen.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt bzw. hochgenau): K1 (Orthogonalität, Eindeutigkeit von X, zweite Ordnung, Spektrum von M_D); die Zerlegung von X (K2); die Mischung der
  Drehungsform (K3); die antilineare Wirkung der Strom-Operatoren und das Ausbleiben von M_D in der Konjugation (K4(b)).
- Gesetzt: die additive Form (im Bestand ohne Begründung); in der Drehungsform die Wahl „X senkrecht zum Kommutanten“ und die Drehungsform selbst; weiter κ (H261),
  a (H263), s.
- Nur umbenannt: nichts.
- Nicht blind: K0 und K1 (stehen analytisch fest). Blind: K2 bis K4.
- Nachträglich: die Deutung von ρ² = 1 − κ²/3 als Ausgleich der zweiten Ordnung.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt. Anmerkung zu Z2: In der Drehungsform gilt K = ⅔ für C und die volle Matrix zugleich;
die Drehungsform folgt aber nicht aus dem Bestand, die Anmerkung aus H496/H497 („für die volle Matrix nur gelesen“) bleibt daher bestehen. Die Tabelle der Einträge
bleibt unverändert, das Register ebenfalls.

## Grenzen
- Die Fundstellen sind eine reine Stichwortsuche (isospektral, Konjugation, U C U, e^{iX}, „Drehung von C“, additiv, „C + P“); eine Aussage ohne diese Wörter kann übersehen sein.
- Im Erstlauf gab es einen Tippfehler im Formatstring (`::.6f`), korrigiert. Der erste K4(b)-Entwurf war falsch (komplexe 3×3-Matrix nur aus der ersten Spalte jedes
  2×2-Blocks gelesen, daraus fälschlich „ad(σY_ab) proportional zu j_ab, Rest 0“); korrigiert durch getrennten C-linearen und antilinearen Anteil, die
  Erstfassung ist verworfen. Der erste Entwurf des Erzeuger-Fits erbte den Fehler und wurde durch die reelle 6×6-Konjugation ersetzt.
- K4(b) wurde nur numerisch in doppelter Genauigkeit gerechnet; es gibt dafür keine Wolfram-Gegenprobe. Die Lage (G) wurde für die Konjugation des H300-Operators
  nicht gerechnet (sie braucht eine Wahl von g).
- Die Wolfram-Ausgabe `k729b_out.txt` ist von Hand aus dem Werkzeugergebnis übertragen (numerische Imaginärreste 10⁻¹³ bis 10⁻¹¹ zu reellen Zahlen gekürzt, wo vermerkt;
  Warnungen Symbol::undefined2 und General::messages). dim G_sym zeigt in Wolfram 5, in Python 4 (Orthogonalize behält einen abhängigen Vektor); die Bruchteile sind gleich.
- Die Messwerte für sin²θ₂₃ (0,470 ± 0,017) und δ_CP (212 +26 −41°) stammen aus der Tabelle in `h126/k257_test_h126.py:39`; ob sie die aktuellen Fits sind, wurde nicht geprüft.
  sin²θ₁₂ und sin²θ₁₃ aus k525 INPUTS und k370.

## Mögliche nächste Frage (nicht gerechnet)
Woher kommt der symmetrische Anteil von X (72 Prozent)? Ist X ein Bestandsobjekt, zum Beispiel der Versatz φ als Drehung zwischen den Rahmen der zwei Sektoren
(H261, Versatz-Lesart), sodass die Drehungsform doch folgt?
