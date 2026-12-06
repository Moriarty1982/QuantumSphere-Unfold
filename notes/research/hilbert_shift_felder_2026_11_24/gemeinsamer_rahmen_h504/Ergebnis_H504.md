# Ergebnis H504 · Legt eine Regel des Bestands fest, dass beide Sektoren im selben Rahmen stehen? Nur die Zuordnung „Kopie k ↔ Kante gegenüber k“, gelesen als Träger, trennt Ströme von Tensor-Dublett und Kopplung C

Datum 06.12.2026. Anlass: Der Autor wählte am 06.12.2026 um 10:30 MEZ die Karte „Gemeinsamer Rahmen der Sektoren? (H504)“. Vorab `Vorab_H504.md` (festgeschrieben vor der Rechnung als Commit 7dbb0c0; unverändert).
Rechnung `k735_gemeinsamer_rahmen_h504.py` mit Ausgabe `k735_out.txt` und Fehlerausgabe `k735_err.txt` (Python, sympy exakt, numpy), Gegenprobe `k735b_gegenprobe.wl` mit Ausgabe `k735b_out.txt`
(Wolfram Language über den Wolfram-Evaluator, 40-stellige Numerik, Ausgabe von Hand übertragen), Fundstellen `k735_fundstellen.md`.
Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent. H504 gehört zu keiner Runde (nächste Runde v5-r32); die Runde v5-r31 enthält H497 bis H502, H503 ebenfalls keine Runde.

## Urteil: trägt teilweise (nach der Vorab-Regel, Klausel „eine Regel trennt, aber nur mit einer benannten Lesart des Wortlauts“)
- Prüfstein: Eine Regel legt den gemeinsamen Rahmen nur fest, wenn das S-Modell sie erfüllt und das T-Modell im ursprünglichen Rahmen sie verletzt. R1 bis R5 (ℂ-lineares Wörterbuch S8, Neutrino-Setzungen S11, Äquivarianz Z01,
  Abschluss, Prüfgleichung mit Umlauf-Anhang) erfüllen alle drei Kopplungen S, T, C; sie legen nichts fest (die Erwartung der Vorab-Notiz traf ein; R5 erfüllt C mit anderem λ′).
- R6 trennt: Liest man das Wörterbuch „Kopie k ↔ Kante gegenüber dem Ort k“ (H263) als Bedingung an den Träger der Kopplung, so hat nur S ein Kantenbild auf der Kante gegenüber k (Rest 0); T verletzt mit Rest √6/3, C mit √3/3.
  Der Raum der äquivarianten Kopplungen mit Träger auf der Kante ist zweidimensional (S und die reine Kantenbetrag-Kopplung), und darin erfüllt nur S den Abschluss. Träger auf der Kante zusammen mit dem Abschluss gibt also genau die
  Ströme, ohne Zeitumkehr und ohne Parität unter K.
- Die Träger-Lesart steht so nicht im Bestand (siehe Einschränkungen). Deshalb nur „trägt teilweise“.
- Nicht blind: K0, K1, R1 bis R5 (die Erwartungen zu K1 und R1 bis R5 trafen zu, zu K1 mit der Anmerkung unten). Blind: R6 und K3.

## Befunde
Kontrolle K0 bestanden (nicht blind): Aufbau von S, T, C exakt (sympy) gegen numerisch, größte Abweichung 2,2·10⁻¹⁶, 2,2·10⁻¹⁶, 1,1·10⁻¹⁶. (a, b, c) in der Eigenbasis des Umlaufs: S (2, 2, 0), T (2, −2, 0), C (0, 0, 2,828427 i), Reste
außerhalb 2,0·10⁻¹⁶, 2,5·10⁻¹⁶, 1,9·10⁻¹⁶. ‖L_Z(e_j)‖ = 2 für alle drei, Gram-Matrix von (S, T, C) diagonal mit 4. P₀ = (2/3) L_S(Δo) gegen die Formel aus k732: 2,20·10⁻¹⁶. K-Parität (konjugiertes L = p·L): S −1, T +1, C +1.
Kantenbilder P_k = L_S(e_k) + m·U gegen σ√2 j_ab angepasst: Für S ist die beste Kante die Kante gegenüber Ort k für alle drei Kopien (Rest 2,5·10⁻¹⁶ bis 3,8·10⁻¹⁶, σ = +1, m = +0,816497 = √(2/3)); exakt (sympy)
L_S(e_k) − √2·qproj(j_opp(k)) = 0 für k = 0, 1, 2 (qproj = Abzug der Zirkulanten-Anteile 1, T + T², i(T − T²)).

| Teil | Befund | Status |
|---|---|---|
| K1, Spiegelbild | Lineare Ortsvertauschungen g_c ohne K (R, RS, RS²) mit Kopien-Matrizen R_c (z. B. für RS² R_c = [[−1, 0], [0, 1]]): Der Zirkulant geht in C₀(−δ) über (Rest 0), und g L_Z(u) g^T = e_Z·L_Z(R_c u) mit e_S = −1, e_T = e_C = +1, für alle drei g_c (exakt, sympy, Summenrest 0). Am Registerpunkt gilt Δo(−φ) = −R_c Δo(φ) nur für RS² (Rest 8,9·10⁻¹⁶; für R und RS 6,0·10⁻² und 4,8·10⁻¹). Das S-Modell geht unter RS² in das S-Modell mit gespiegelter Phase und P(φ) ↦ P(−φ) über (Rest 9,1·10⁻¹⁶); T- und C-Modell gehen in das Modell mit gespiegelter Phase und −P(−φ) über (Rest 8,8·10⁻¹⁶ und 9,0·10⁻¹⁶), nicht in die S-Form (Rest je 1,3·10⁻¹). Raum der linearen Kopplungen L: Dublett → Herm₀(3) mit g_c L(w) g_c^T = L(−R_c w) für alle drei c: Dimension 3 (Zielraum ganz Herm₀(3), Vorzeichen −; je Basisvektor Rest gegen span{S, T, C}: 4√3/3, 0, 2√6/3, also zwei Kopplungen außerhalb von span{S, T, C}); mit der zusätzlichen Forderung L = αS + βT + γC (Z01) Dimension 1, Basis (α, β, γ) = (1, 0, 0), also genau S. Mit Vorzeichen + (u ↦ +R_c u) ebenfalls Dimension 3; zwei Basisvektoren liegen in span{T, C} (ohne S), einer außerhalb von span{S, T, C}. | exakt (sympy); Wolfram gleich (Reste von e_Z und der Raum aus S, T, C) |
| R1, S8 | Alle drei: hermitesch (Rest 0), ℂ-lineare Fortsetzung mit einem i (Reste 0, 2,7·10⁻¹⁶, 3,8·10⁻¹⁶), Klasse-1-Operator A = L(e₁) + i L(e₂) in einer Klasse (Reste 2,0·10⁻¹⁶, 2,5·10⁻¹⁶, 1,9·10⁻¹⁶). | S, T, C erfüllen |
| R2, S11 | Die Neutrino-Seite (N̂ reell symmetrisch, Spalte (1, 0, 1)/√2) hängt von der Kopplung nicht ab: identisch für S, T, C (Rest 0). Die Regel gilt für alle drei im ursprünglichen Rahmen. | S, T, C erfüllen |
| R3, Äquivarianz Z01 | Größter Rest über die sechs Elemente der Kopien-S₃: S 7,2·10⁻¹⁶, T 5,6·10⁻¹⁶, C 5,7·10⁻¹⁶. | S, T, C erfüllen |
| R4, Abschluss | i[L(e₁), L(e₂)] = f·U und Drehung: S f = −2 (Reste 0 und 7,0·10⁻¹⁸), T f = −2 (3,1·10⁻¹⁶ und 3,3·10⁻¹⁶), C f = +4 (0 und 9,4·10⁻¹⁶). | S, T, C erfüllen |
| R5, Prüfgleichung | P_k = L(e_k) + mU, i[P_e, P_f] = λ′P_g: S und T Lösungen (m, λ′) = (∓0,816497, ±1,414214), C (∓0,816497, ∓2,828427); Reste höchstens 4,4·10⁻¹⁶. C erfüllt sie mit anderem λ′. | S, T, C erfüllen |
| R6, Träger auf der Kante (Hauptfall, Vorab-Fassung E_k = span{j_ab, s_ab, Π_a − Π_b} plus Zirkulanten) | Relativer Rest ‖P_k − Proj‖/‖P_k‖, exakt (sympy): S 0, 0, 0; T √6/3 (0,816497) für k = 0, 1, 2; C √3/3 (0,577350). Numerisch S höchstens 4,4·10⁻¹⁶. Die Probe ohne Projektion auf Σ = 0 und mit freiem Zirkulanten-Bild ändert nichts (S 3,8·10⁻¹⁶ bis 5,0·10⁻¹⁶, T 0,8165, C 0,5774). Kontrolle (b), die beiden anderen Kanten: S 0,8660, T 0,6455, C 0,7638. Kleinere Träger (c): S schon mit span{j} allein (4,2·10⁻¹⁶ bis 5,8·10⁻¹⁶), mit span{s} oder span{Π_a − Π_b} allein 1,0; T mit span{j, s} 0,8165, C mit span{j, s} 0,5774. Ohne Zirkulanten-Abzug (d) verfehlt auch S (S 0,5774, T 0,8819, C 0,7454). Zerlegung (f) der besten Anpassung auf der Kante gegenüber k (‖P_k‖ = 1,632993): S trägt nur j (Koeffizient 1,414214, Rest absolut höchstens 9,8·10⁻¹⁶); T trägt nur Kantenbetrag s (Koeffizient ±0,816497, Rest absolut 1,333); C trägt nur s (±1,154701, Rest absolut 0,9428). | S erfüllt, T und C verletzen; gilt nur in dieser Lesart |
| R6, weite Fassung (e) | „Ganzer 2×2-Block“ span{j_ab, s_ab, Π_a, Π_b} der Kante plus Zirkulanten (Zusatz, nicht in der Vorab-Fassung): Rest S, T, C je höchstens 1,3·10⁻¹⁵, exakt 0. In der weiten Fassung erfüllen alle drei die Regel; Π_k = 1 − Π_a − Π_b liegt modulo Einheit auf der Kante. | alle drei erfüllen |
| Raum der Träger-Kopplungen | Z01-äquivariante Kopplungen mit L(e_k) = x_k j_opp + y_k s_opp + z_k (Π_a − Π_b) (modulo Zirkulanten): 9 Parameter, Rang 9, äquivariante Parameter 2, Dimension 2; Basis (α, β, γ) = (√2/2, 0, 0) (S) und (0, −√6/6, √3/3) (reine Kantenbetrag-Kopplung, Rest außerhalb span{S, T, C} 0). Enthält S, T, C als Gerade: S ja, T nein, C nein. Teilräume: nur {j} Dimension 1 (S); nur {s} Dimension 1 (Kantenbetrag-Kopplung); nur {Π_a − Π_b} Dimension 0; {j, s} Dimension 2. Block {j, s, Π_a, Π_b}: 12 Parameter, Rang 10, 5 äquivariante, Dimension 3, enthält S, T und C. Wolfram gleich (Dimensionen und Enthaltensein). | exakt (sympy), Wolfram gleich |
| Abschluss im Trägerraum | Von den drei Achsen (Abschluss, H501) liegt im Trägerraum der Vorab-Fassung nur S; zufällige Mischungen (α : β : γ) im Trägerraum verletzen den Abschluss (Reste 0,49 bis 2,83 in zwei Stichproben zu je drei Mischungen, ohne Ausnahme). In der Block-Fassung liegen die Bilder aller drei Achsen im Raum. | exakt für die Achsen, Stichprobe für Mischungen |
| K3, Zerlegung des symmetrischen Teils | (i) Kantenbetrag-Kopplung u ↦ Σ u_k s_opp(k) (ohne Zirkulant): Äquivariant nur mit den Vorzeichen ε = (+, −, +) oder (−, +, −) (Rest 0); alle sechs anderen Wahlen, auch (+, +, +) der Vorab-Notiz, verletzen die Äquivarianz (Rest 1,6; Wolfram 1,6330). (ii) Orts-Kopplung u ↦ Σ u_k Π_k (spurfrei, Diagonale): äquivariant (Rest 0). Gram bei ‖L(u)‖ = 2: ⟨i, i⟩ = 4, ⟨ii, ii⟩ = 4, ⟨i, ii⟩ = 0; beide K-gerade (Rest 0). Exakt T = −(√3/3) L_(i) − (√6/3) L_(ii) und C = (√6/3) L_(i) − (√3/3) L_(ii) (Rest 0), also Anteile der Quadrate der Koeffizienten: T 1/3 Kantenbetrag und 2/3 Ort, C 2/3 Kantenbetrag und 1/3 Ort. Winkel in der Ebene (L_(i), L_(ii)): T −125,264390° (exakt −π + atan √2), C −35,264390° (exakt −atan(√2/2)); weder T noch C ist rein. L_(i), L_(ii) spannen den Raum (T, C) auf (Rang 2). Der Abschluss R4 wird von keiner der beiden reinen Kopplungen erfüllt (Rest der Drehung 2,828427 für (i) und für (ii)). Folge für R6: s_opp(k) liegt auf der Kante gegenüber k, Π_k auf dem Ort k, also außerhalb der Kante; die Werte der Reste in R6 (√6/3 für T, √3/3 für C) sind die Beträge der Koeffizienten des Orts-Anteils. | exakt (sympy), Wolfram gleich |

## Was das heißt
1. **R1 bis R5 legen nichts fest.** Das ℂ-lineare Wörterbuch, die Neutrino-Setzungen, die Äquivarianz, der Abschluss und die Prüfgleichung mit Umlauf-Anhang gelten für T und C im ursprünglichen Rahmen ebenso wie für S. Die Neutrino-Seite
   ist von der Kopplung unabhängig (R2). Die Erwartung der Vorab-Notiz traf ein.
2. **R6 trennt, aber nur in einer Lesart.** Liest man „Kopie k ↔ Kante gegenüber dem Ort k“ als Bedingung an den Träger (das Kantenbild P_k hat, bis auf Zirkulanten, nur Einträge der Kante gegenüber k), so erfüllt nur S sie,
   exakt mit L_S(e_k) = √2·qproj(j_opp(k)); T verletzt mit Rest √6/3, C mit √3/3. Der äquivariante Raum der Kopplungen mit Träger auf der Kante ist zweidimensional, und darin schließt nur S ab. Träger auf der Kante
   zusammen mit dem Abschluss gibt genau die Ströme, ohne Zeitumkehr und ohne Parität unter K.
3. **Warum T und C herausfallen (K3).** Beide sind Mischungen aus Kantenbetrag und Orts-Kopplung (T: 1/3 Kantenbetrag, 2/3 Ort; C: 2/3 Kantenbetrag, 1/3 Ort); der Rest in R6 ist der Orts-Anteil. Die reine
   Kantenbetrag-Kopplung liegt auf der Kante, schließt aber nicht ab. Präzisierung zur Vorab-Notiz: Die Kantenbetrag-Kopplung ist nur mit den Vorzeichen (+, −, +) beziehungsweise (−, +, −) äquivariant, nicht mit (+, +, +).
4. **Einschränkungen, offen gesagt.**
   (a) Die Träger-Lesart steht so nicht im Bestand. Das Wörterbuch H263 ist die Formel L_W(o) = Σ_k s_k o_k j_opp(k) (Vorab H263), also die Strom-Kopplung selbst, und dort als gesetzt vermerkt („Gesetzt: das Wörterbuch selbst“).
   Einen Satz, der allgemeine Kopplungen auf die Kante beschränkt, gibt es nicht. H264 legt den symmetrischen Teil des Kopienprodukts in den Kern („Massen-artige Größen im Kern, Ströme in den Kopien“), nicht auf die Kante.
   (b) In der weiteren Fassung „ganzer 2×2-Block der Kante“ (mit Π_a und Π_b einzeln) erfüllen alle drei die Regel; die Trennung hängt an der engeren Fassung der Vorab-Notiz (j, s, Π_a − Π_b).
   (c) Der Abzug der Zirkulanten (Umlauf-Anhang) ist nötig: ohne ihn verfehlt auch S (Rest 0,5774).
5. **Was das für die Buchführung heißt.** „Nur Ströme“ ist keine ungeführte Zusatz-Setzung neben dem Wörterbuch, sondern das gesetzte Wörterbuch H263 selbst (Kopie koppelt als Strom auf die Kante gegenüber). Die relative Lage 0
   der Sektoren (H503) ist dieselbe Aussage: Der Rahmen der Neutrino-Setzungen ist die Ortsbasis, deren Kanten die Ströme tragen. Hergeleitet ist neu: Innerhalb „Träger auf der Kante“ braucht es keine Wahl mehr
   zwischen Strom und Betrag, der Abschluss entscheidet. Gesetzt bleibt: der Träger auf der Kante (als Teil des Wörterbuchs H263), der Abschluss (H264-Lesart), Linearität, Stärke (Z4), Zuordnung (B4).
6. **K1 (Spiegelbild).** Unter der linearen Ortsvertauschung mit θ → −θ geht das S-Modell in das S-Modell mit gespiegelter Phase und P(φ) ↦ P(−φ) über, das T- und das C-Modell in das Modell mit gespiegelter Phase und
   −P(−φ). Die Paarung u ↦ −R_c u mit linearem g_c lässt genau S zu (Dimension 1, Basis (1, 0, 0)). Die Erwartung der Vorab-Notiz traf in dieser Kernaussage ein. Die Zusatzbedingung Z01 ist nötig: Ohne sie ist die Dimension 3
   mit zwei Kopplungen außerhalb von span{S, T, C}. Eine Anmerkung zur Form: Die Vorab-Notiz beschreibt die Vorzeichen als „S-Modell mit P → −P, T und C in sich“; die Ausgabe zeigt die Vorzeichenverteilung wie in der Tabelle
   (S mit +P(−φ), T und C mit −P(−φ), Ausdruck von e_Z); ob das nur eine Frage der Vorzeichenkonvention von P ist, wurde nicht geprüft.
7. **Zur Zeit und zu HC.** Der Test benutzt nur lineare Operationen. Eine Empfehlung zum Strang wird nicht ausgesprochen. OP4 bleibt offen und wird nicht als geschlossen dargestellt.

## Hergeleitet / gesetzt / nur umbenannt / nicht blind
- Hergeleitet (exakt): die Tabelle R1 bis R6, der Raum der Träger-Kopplungen (Dimension 2, Basis), die Zerlegung von T und C in Kantenbetrag und Ort, K1.
- Gesetzt: die Träger-Lesart (als Teil des Wörterbuchs H263), der Abschluss (H264-Lesart), Linearität, Stärke (Z4), Zuordnung (B4).
- Nur umbenannt: relative Lage 0 (H503) ↔ Träger auf der Kante ↔ „nur Ströme“, bis auf den hergeleiteten Schritt in Punkt 5.
- Nicht blind: K0, K1, R1 bis R5. Blind: R6, K3.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. „Nur Ströme“ ist Teil des gesetzten Wörterbuchs H263; in der Liste steht das Wörterbuch H263 in den Zeilen Z5, B1, B2
und B4 (zum Beispiel „Wörterbuch H263“ bei B1, „Z5/H263“ bei B2 und B4), ohne eigenen Eintrag. Ob das Wörterbuch einen eigenen Eintrag bekommt, ist Sache des Autors (gemeldet, nichts geändert). Register unverändert, OP4 offen.

## Grenzen
- Fundstellen nur durch Stichwortsuche (`grep -rIn` über `notes`, `wiki`, `sources/research/parts`); Aussagen ohne die gesuchten Wörter können übersehen sein. Kein Fund beantwortet die Frage; die Träger-Lesart wird vom Wortlaut der Formel L_W gestützt, aber nicht verlangt (`k735_fundstellen.md`).
- Wahlen des kleinen Modells (Bericht in `k735_fundstellen.md`): Kante gegenüber k mit Ort k = Index k und Kopie k ↔ Ort k (H263); Kantenbild P_k aus den ON-Koordinaten der auf Σ = 0 projizierten Kopie k, Fortsetzung mit L((1, 1, 1)) = 0
  (die Probe mit freiem Zirkulanten-Bild ändert nichts); Zirkulanten-Raum span{1, T + T², i(T − T²)}, HS-orthogonale Projektion; E_k nach Vorab-Notiz, der „ganze Block“ als Zusatz; Kantenbetrag-Kopplung mit den äquivarianten
  Vorzeichen (+, −, +), das Vorzeichen von L_(i) und damit die Koeffizienten von T und C hängen an dieser Wahl; Normierung ‖L(u)‖ = 2.
- Fehlläufe: Wolfram: Der erste Aufruf mit allen Teilen lief in das 60-Sekunden-Limit und wurde auf 40-stellige Numerik umgestellt; `E` ist ein geschütztes Symbol (umbenannt in `Eij`); der Versuch, S, T, C in Wolfram aus (a, b, c) neu aufzubauen,
  gab eine übergroße Ausgabe, deshalb sind S, T, C aus der sympy-Ausgabe übernommen (die Wolfram-Gegenprobe ist für die Konstruktion von S, T, C keine unabhängige Herleitung); `NullSpace` mit `Tolerance` gab bei 40-stelligen Matrizen
  Dimension 0 und wurde durch die Singulärwertzerlegung (Schwelle 10⁻¹⁵) ersetzt; eine falsch verschachtelte `Flatten`-Spaltenbildung wurde korrigiert. Python: Die erste Fassung von K1 verglich T und C am Registerpunkt mit +P(φ) statt
  −e_Z P(−φ) (Rest 2,6·10⁻³, Fehlformel); die erste Fassung der R6-Probe (a) verglich relativ zur Norm inklusive Zirkulant (7,6·10⁻¹ statt 8,2·10⁻¹); bei K3 (i) ist die Vorzeichenwahl (+, +, +) nicht äquivariant (Rest 1,6).
  Alle gezeigten Zahlen sind die der korrigierten Läufe.
- Wolfram deckt K0, R6, den Trägerraum, K1 und K3 ab; R1 bis R5, die Stichproben zum Abschluss im Trägerraum und die Zerlegung (f) wurden nur in Python gerechnet. Die Ausgabe `k735b_out.txt` ist von Hand übertragen, nicht wörtlich (Warnungen weggelassen).

## Mögliche nächste Frage (nicht gerechnet)
Folgt der Träger auf der Kante aus der Algebra-Seite, weil das Produkt zweier Generationsfelder nur den antisymmetrischen Teil in der dritten Kopie hat (H264) und der symmetrische Teil im Kern landet, also in den Zirkulanten-Anteil der
Massenmatrix gehört?
