# Nachtrag zu H504 · Die Trägerbedingung des Kanten-Wörterbuchs hängt an der Fassung des gemeinsamen Anteils; „nur Ströme“ folgt aus Träger (spurfrei im Block) plus Abschluss, nicht aus dem Träger allein

Datum 06.12.2026. Ergänzung zu `Ergebnis_H504.md` (append-only: Ergebnis, Vorab-Notiz und die Dateien k735, k735b von H504 bleiben unverändert). Das Urteil von H504 (**trägt teilweise**) bleibt.

## Herkunft (offen gesagt)
- H504 wurde am 06.12.2026 von zwei Threads parallel und unabhängig gerechnet (Doppelung). Die erste Rechnung ist als H504 gemergt (Commit 2ab3d1e, PR #788). Die zweite Rechnung hatte eine eigene Vorab-Notiz `Vorab_zweite_Rechnung.md` (Commit 7dbb0c0 auf dem Zweig `claude/project-thread-wivypz`, vor der Rechnung; Kriterien K0 bis K3, Regeln R1 bis R6); ihr PR #789 wurde ohne Merge geschlossen. Ihre Dateien liegen hier.
- Hypothese, Kriterien, Urteil der zweiten Rechnung: Fable. Rechnung: Sonnet-Subagent. Die Dateien der zweiten Rechnung wurden für den Nachtrag umbenannt (urspruenglich k735 → `k735c_traeger_fassungen.py`, k735b → `k735d_gegenprobe.wl`) und nur im relativen Pfad angepasst. `k735c_out.txt` wurde mit dem angepassten Pfad neu erzeugt und ist zeichengleich mit der ursprünglichen Ausgabe (`diff` ohne Abweichung, also auch keine Rundungsunterschiede). `k735d_out.txt` ist die von Hand übertragene Ausgabe des ursprünglichen Wolfram-Laufs, nur umbenannt.
- **Neu und nachträglich (nicht blind):** `k735e_gemeinsamer_anteil.py` (Ausgabe `k735e_out.txt`, `k735e_err.txt` leer). Es verbindet beide Rechnungen. Die Erwartung stand vorher fest (aus k735c R6 (e)): Mit Zirkulanten im gemeinsamen Anteil haben S, T, C alle Rest 0, mit nur m·Ũ nur S. **Sie traf teilweise nicht zu** (siehe unten, Fassung F2).
- Werkzeuge: Python (sympy exakt, numpy) für k735c und k735e; Wolfram Language (40-stellige Numerik) für die Gegenprobe k735d. Qiskit nicht einschlägig.

## Übereinstimmung mit H504 (main)
Beide Rechnungen finden dasselbe: Die Regeln R1 bis R5 (S8 als ℂ-lineares Wörterbuch, S11 mit Ein-Feld-Form, Äquivarianz unter Z01, Abschluss mit Umlauf, Prüfgleichung mit Umlauf-Anhang) trennen S nicht von T und C (Reste 10⁻¹⁵ bis 10⁻¹⁶, S, T, C alle erfüllen sie, `k735c_out.txt` R1 bis R5). Mit der Träger-Lesart des Wörterbuchs H263 bleibt in der Hauptfassung nur S (R6, Hauptfall: relativer Rest S 0, T √6/3, C √3/3, exakt). Die Befunde K0 stimmen überein (S, T, C, K-Parität S −1, T +1, C +1).

## Präzisierung zu H504 K3 (b) und zu „Was das heißt“ Punkte 3 (b) und 4
H504 sagt: „Die reine Trägerbedingung schließt T und C aus; die Antisymmetrie (Strom) folgt.“ Das hängt an der Fassung des gemeinsamen Anteils B₀, mit dem die Kopplung der Kopie k, B_k = L_Z(u_k) + B₀, verglichen wird. Gemessen wird der Rest von Zeile k und Spalte k von B_k (die Einträge außerhalb des 2×2-Blocks der Kante gegenüber k), minimiert über B₀, ein B₀ für alle drei Kopien (`k735e_out.txt`, Abschnitte A und B, exakt in sympy, numpy-Gegenkontrolle in Abschnitt C; Normierung wie main, ‖L(e_j)‖ = 2, kein Faktor nötig).

| Fassung des gemeinsamen Anteils B₀ | S | T | C |
|---|---|---|---|
| F0: B₀ = 0 | 1,633 | 2,108 | 1,886 |
| F1: B₀ = m·Ũ (Fassung von main) | **0** (m = √2/3) | 2,108 | 1,886 |
| F2: B₀ in span{Ũ, 1} | **0** | 0,943 | 1,333 |
| F3: B₀ in span{1, T+T², Ũ} (alle Zirkulanten) | **0** | **0** | **0** |
| F3s: wie F3 ohne die Einheit (Spur B₀ = 0) | **0** | 1,886 | 1,333 |
| F4: B₀ beliebig hermitesch (gleich für alle k) | **0** | **0** | **0** |

Der gemeinsame Rest (alle drei k, ein B₀) ist die Wurzel aus der Summe der drei Quadrate. Je Kopie mit eigenem B₀: F0 und F1 wie in main (S 0,943 bei m = 0 und 0 bei m = √2/3, T 1,217, C 1,089, je Kopie gleich; `k735e_out.txt` Abschnitt A reproduziert die Zahlen von main, auch numerisch mit dem edge_vec von main). Die Zahlen 1,217 und 1,089 von H504 sind der Rest je Kopie; der gemeinsame Rest ist das √3-fache.

- **Mit nur m·Ũ (F1, main) fallen T und C.** Das ist der Befund von H504.
- **Lässt man die Einheit und die Zirkulante T+T² zu (F3) oder beliebiges B₀ (F4), liegen auch T und C im 2×2-Block der Kante gegenüber k.** Die Erwartung traf hier ein. Die dafür nötigen B₀ sind aber nicht universell: Für T ist B₀ = (4√6/9)·1 + (√6/9)(T+T²), für C B₀ = (4√3/9)·1 − (2√3/9)(T+T²), für S B₀ = (√2/3)Ũ. Die Blöcke sind dann bei T: j = 0, s = ∓√6/3, Π_a = Π_b = 2√6/3, Spur des Blocks 4√6/3; bei C: j = 0, s = ±2√3/3, Π_a = Π_b = 2√3/3, Spur 4√3/3; bei S: j = √2, alles andere 0, Spur 0 (`k735e_out.txt` Abschnitt E).
- **Die Erwartung traf für F2 nicht zu:** Mit nur Ũ und der Einheit, aber ohne T+T², haben T (0,943) und C (1,333) Rest ungleich 0. Erst die dritte Zirkulante T+T² macht T und C passend.
- **Auf dem Dublett ändert ein gemeinsamer Anteil die Kopplung nicht** (exakt, sympy, Abschnitt D): Für Σ_k o_k = 0 ist Σ_k o_k B₀ = 0 für jede 3×3-Matrix B₀ (Symbole), und L_Z(o) = Σ_k o_k (L_Z(u_k) + B₀) für S, T, C. Ebenso gilt Σ_k o_k Π_k = −Σ_k o_k (Π_a + Π_b), weil Π_k + Π_a + Π_b = 1. Der gemeinsame Anteil ist also physikalisch unsichtbar, und die Fassung von F0 bis F4 ist eine Frage der Lesart des Trägers, nicht der Kopplung.
- **T und C fallen wieder, wenn der Blockanteil spurfrei sein muss** (j, s, Π_a − Π_b; F3s und Hauptfall von k735c R6): relative Reste √6/3 (T) und √3/3 (C), S 0 (`k735e_out.txt` Abschnitt F reproduziert die Zahlen von k735c). Die Spur des Blocks ist in F3 gleich der Spur von B₀; die Einheit in B₀ ist gerade das, was T und C einen Spuranteil im Block erlaubt.
- **Der Raum der äquivarianten Träger-Kopplungen in der spurfreien Fassung** (j, s, Π_a − Π_b, Zirkulanten abgezogen) ist zweidimensional: S (Strom auf der Kante) und der reine Kantenbetrag (Vorzeichen (+, −, +), die einzige Vorzeichenwahl neben ihrem Negativen, die Z01-äquivariant ist), in (S, T, C) die Richtung (0, −√6/6, √3/3). Mit dem ganzen 2×2-Block (j, s, Π_a, Π_b) ist er dreidimensional und enthält S, T, C als Geraden (`k735c_out.txt`, Raum der Träger-Kopplungen).
- **Nur S erfüllt den Abschluss im spurfreien Trägerraum:** Der Abschluss als Lie-Algebra lässt in span{S, T, C} genau die drei Achsen zu (H501), und von ihnen liegt im spurfreien Trägerraum nur S. Stichproben von Mischungen im Trägerraum verletzen den Abschluss (Reste 0,49 bis 2,8, sechs Zufallspunkte, kein Beweis; der Ausschluss von Mischungen ist H501 K1).

**Neue Fassung der Aussage:** Die Antisymmetrie (Strom) folgt aus dem Träger (spurfrei im Block der Kante gegenüber k) **zusammen mit** dem Abschluss, nicht aus dem Träger allein. Der Satz in H504 Punkt 4 („gefordert ist nur, dass die Kopplung der Kopie k auf der Kante gegenüber k sitzt, nicht, dass sie dort antisymmetrisch ist; die Antisymmetrie folgt“) gilt nur für die Fassung F1 (nur m·Ũ). In der Fassung F3 oder F4 sitzen auch T und C auf der Kante; dort schließt erst der Abschluss sie aus, wenn man den Blockanteil nicht ohnehin spurfrei verlangt. Ob F1 oder die spurfreie Fassung die Lesart des Wörterbuchs H263 ist, gibt der Wortlaut nicht her (`k735c_fundstellen.md`: das Wörterbuch ist als Zuordnung geführt, ein Satz „Einträge nur auf der Kante“ steht an keiner Stelle). Die Fassung F1 hat eine Stütze im Bestand (der Umlauf-Anhang m·U der Prüfgleichung H501 K2), die Zirkulanten T+T² und die Einheit haben dort keine.

## Zusätzliche Befunde der zweiten Rechnung (k735c, exakt)
- **Zerlegung von T und C** in die Kantenbetrag-Kopplung (i) (|a⟩⟨b| + |b⟩⟨a| auf der Kante gegenüber k, Vorzeichen (+, −, +)) und die Orts-Kopplung (ii) (Σ u_k Π_k, spurfrei): T = −(√3/3)·L₍ᵢ₎ − (√6/3)·L₍ᵢᵢ₎, also 1/3 Kantenbetrag und 2/3 Orts-Kopplung; C = (√6/3)·L₍ᵢ₎ − (√3/3)·L₍ᵢᵢ₎, also 2/3 Kantenbetrag und 1/3 Orts-Kopplung (Quadrate der Koeffizienten; die Vorzeichen hängen an der Vorzeichenwahl ε). (i) und (ii) sind orthogonal, spannen den G_sym-Raum von T und C auf, und keine der beiden reinen Kopplungen erfüllt den Abschluss (Rest 2,83). T und C sind weder reiner Kantenbetrag noch reine Orts-Kopplung.
- **Lineare Ortsvertauschung** (ohne K, Zuordnung Z01): g L_Z(u) gᵀ = e_Z · L_Z(R_c u) mit e_S = −1, e_T = e_C = +1 (exakt, drei Spiegelungen gleich). Die Paarung „u ↦ −R_c u mit linearem g“ hat im Raum α·S + β·T + γ·C genau die Lösung S (Dimension 1). Am Registerpunkt (Δo(−φ) = −R_c Δo(φ), erfüllt von der Spiegelung RS²) geht P(φ) bei S in P(−φ) über, bei T und C in −P(−φ). Die Vorzeichen e_Z stimmen mit den K-Paritäten aus H501 überein.
- **Das Wörterbuch H263 selbst ist die Strom-Kopplung:** Die Formel L_W(o) = Σ_k s_k o_k j_opp(k) (`kopie_kante_h263/Vorab_H263_Kopie_Kante.md:18–20`, Wortlaut in `k735c_fundstellen.md`) legt Ströme j auf die Kante gegenüber k; ein Satz zum symmetrischen Teil fehlt dort. H264 ordnet den symmetrischen Teil dem Kern zu, nicht der Kante.

## Nicht berührt
Lemma E von H504 (C verschiebt θ₁₂ und θ₁₃ für keine Stärke, exakt) und K1 und K2 von H504 (Rahmen-Bedingungen, gemeinsamer Erzeuger) werden von diesem Nachtrag nicht geändert.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt, sympy): die Reste der Tabelle F0 bis F4 (außer dass F4 nur den Rest 0 belegt, nicht die Eindeutigkeit von B₀), die Dublett-Identitäten, die Zerlegung von T und C, die Parität e_Z, der spurfreie Trägerraum (Dimension 2) und der Block-Raum (Dimension 3).
- Gesetzt: das Wörterbuch H263 selbst; die Träger-Lesart (Einträge nur auf der Kante bis auf B₀) ist eine Lesart des Tests, nicht des Wortlauts; die Wahl der Fassung von B₀; Linearität, Stärke (Z4), Zuordnung (B4), Abschluss.
- Nur umbenannt: nichts Neues.
- Nachträglich und nicht blind: die ganze Tabelle von k735e (Erwartung vorher notiert, für F2 verfehlt). k735c selbst hatte eine eigene Vorab-Notiz (blind R6 und K3), die Zerlegung und R6 sind dort blind gerechnet.
- Rückwärts bestimmt: nichts.
- **Seed-Liste:** Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen); kein Eintrag fällt, keiner kommt hinzu. Register unverändert. OP4 bleibt offen. Das Urteil „trägt teilweise“ von H504 bleibt.

## Grenzen
- Die Wolfram-Gegenprobe (k735d, 40-stellige Numerik) deckt K0, R6, die Träger-Räume, K1 und K3 der zweiten Rechnung, nicht die Tabelle von k735e; diese hat nur die numpy-Gegenkontrolle (Abschnitt C). Die Ausgabe von k735d ist von Hand übertragen. In k735d sind S, T, C aus der sympy-Ausgabe übernommen, die Konstruktion ist dort also keine unabhängige Herleitung.
- F4 (beliebiges hermitesches B₀) ist als Kriterium leer: Jede Kopplung erfüllt es. Es zeigt, dass die Trägerbedingung ohne Einschränkung des gemeinsamen Anteils nichts trennt.
- Gezeigt ist nur das Verhalten der drei Geraden S, T, C und einzelner Mischungs-Stichproben; die Einordnung von Mischungen ist H501 K1.
- Fehlläufe der zweiten Rechnung (Wolfram: Zeitlimit, geschütztes Symbol E, NullSpace mit Toleranz, Flatten; Python: Vorzeichen in K1, Normierung in R6 (a), Vorzeichenwahl ε der Kantenbetrag-Kopplung) stehen in `k735c_fundstellen.md`. Fundstellen nur durch Stichwortsuche.
- Die Vorzeichen von L₍ᵢ₎ und damit der Koeffizienten von T und C hängen an der Vorzeichenwahl ε = (+, −, +).

## Mögliche nächste Frage (nicht gerechnet)
Folgt „spurfrei im Block“ (also der Träger der Kopplung auf der Kante gegenüber k ohne Ortsspur) aus der Algebra-Seite (H264: der antisymmetrische Teil des Kopienprodukts liegt in der dritten Kopie, der symmetrische Teil im Kern)? Dann wäre die Strom-Fassung des Wörterbuchs nicht gesetzt, sondern hergeleitet.
