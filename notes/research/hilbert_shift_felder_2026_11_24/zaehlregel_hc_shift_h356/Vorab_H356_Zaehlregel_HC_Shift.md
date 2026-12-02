# Vorab-Notiz H356: Ist die zweite Zählregel der Hilbert-Shift des HC?

Datum: 2026-12-02. Nummern: H356, k584 (gegen `main`, offene PRs #598/#599 und offene Zweige geprüft).
Anlass: Frage des Autors (02.12.2026): „prüfe bitte ob die zweite zählregel nicht zufällig unser hilbertshift des hc
sein könnte, die koeffizienten kommen mir nämlich verdächtig bekannt vor“.

## Gegenstand

Zweite Zählregel (M zählt alle Spins, r67.P C1/C2), in zwei Fassungen:

- glatt (Fläche j + ½): Σ_{k≥1} 2 x^(k+1) = 2x²/(1 − x) = 1, x = 2^(−γ/2), k = 2j; Lösung x = ½, γ = 2 (Hopf-Wert).
- Casimir (Register): Σ_{k≥1} 2·2^(−γ_L c_k) = 1, c_k = √(k(k+2)/3), γ_L = 1,8646997646.

HC des Bestands: Stoß mit Kraus-Stärke m, Ausgänge mit Gewicht (1 ± m z)/2 (H324); erster Stoß aus HS(0) exakt ½ : ½;
Kette = gleiche Mischung zweier Folgen mit Trefferwahrscheinlichkeit a, b = (1 ± m)/2 (H345). Hilbert-Shift-Turm:
Cayley–Dickson A_n, Dimension 2^n (k253); HS(1): zwei Kreisanteile = sym/antisym-Trennung des HC.

## Vorwissen geprüft

- r67 (`notes/research/v4_10_0_r67_zaehlpostulat/`): Zählpostulat C1–C3; r67.3 Σ_j 2β^(4j) = 2β²/(1 − β²) = γ_L − 1
  (geometrische Reihe schon dort); r67.4a Beinahe-Treffer 2^(1−γ_L) ≈ β_sym.
- H47 (`v4_10_0_r63_r64/llm/Ergebnis_H47_*`): Herkunft der Zählregel (U(1)-Zählung).
- k253 (Wiki Forschungsstand, „Eine Erzeugungsregel für den Hilbert-Shift-Turm“): Dimension 2^n, HS(0)/HS(1) und HC.
- H324 (`stoss_entscheidung_h324/`): erster Stoß ½ : ½, Kraus-Gewichte.
- H345 (`zeit_feld_hc_h345/`): HC-Ausgang als Schritt in der Tiefe, κ = cσ(½ + T₈): 3/2 auf dem Kern, −½ auf den Richtungen.
- H270, H288 (`eingabe_halb_h288/`): Versatz ½, |G| = j + ½; die ½ der Wandtiefe ist das Gewicht des Spin-Lifts.
- H355 (`gewicht_zwei_h355/`): 2, ½, 3 sind im glatten Paket eine Zahl; Gewicht 2 = C1.
- Kein früherer Test vergleicht die Zählregel Term für Term mit einer HC-Kette. H316 hat nur die Nähe Casimir–glatt geprüft.

## Teile und Kriterien (vor der Rechnung festgelegt)

**Teil A (nicht blind, exakt; Ergebnis steht analytisch fest).** Behauptung: Der Term 2x^(k+1) der glatten Regel ist die
Wahrscheinlichkeit, dass k + 1 aufeinanderfolgende Ausgänge eines symmetrischen HC mit Ausgangswahrscheinlichkeit x
gleich sind (Faktor 2 = zwei Ausgänge). Die Schlussbedingung „Summe = 1“ gilt genau für x = ½, also für den fairen HC
(erster Stoß). Dann ist der Term 2^(−k) = 1/dim A_k des Turms. Für die schiefe Kette (a, b = (1 ± m)/2):
Σ_{k≥1}(a^(k+1) + b^(k+1)) = 4/(1 − m²) − 3, gleich 1 nur bei m = 0. Kriterium A: Identitäten symbolisch Rest 0
(sympy und Wolfram). Zusatz mit Qiskit: Kette aus k + 1 Hadamard-Schritten, Wahrscheinlichkeit „alle gleich“ = 2^(−k)
für k = 1..6.

**Teil B (blind).** Ist auch die Casimir-Regel eine HC-Kette? Verteilung p_k = 2·2^(−γ_L c_k), k = 1..∞ (Summe 1).
Fester Katalog von Kettenverteilungen, je für m ∈ {0, β_sym, 2β_sym/(1 + β_sym²), 1/√3, ½, ⅓}:
(a) „alle gleich“ normiert (a^(k+1) + b^(k+1))/N; (b) erster Treffer gemischt ½(a b^(k−1) + b a^(k−1));
(c) geometrisch a^(k−1) b; (d) geometrisch b^(k−1) a; dazu (e) Überlappkette (1 − q) q^(k−1) mit q = β_sym² und q = ⅓.
Maß: Totalvariation TV = ½ Σ |p_k − q_k| (Summe bis k = 400). Kriterium B: kleinste TV ≤ 10⁻³ ⇒ Casimir-Regel ist eine
Kette des Katalogs; sonst nicht. Zur Einordnung zusätzlich: beste freie geometrische Anpassung (ein Parameter, nur als
Maßstab, zählt nicht als Treffer).

**Teil C (blind, eine Zahl).** Zählung über das tatsächliche |G|-Spektrum der HC-Gewichte auf 𝕊 (H290/H345): sieben
Richtungen mit ½, ein Kern mit 3/2: 7x + x³ = 1, x = 2^(−γ/2), β = √((γ − 1)/(γ + 1)). Kriterium C: β im m_W-Fenster
[0,549074; 0,549784]? Grober Überschlag vor der Rechnung: β ≈ 0,84, also außerhalb erwartet.

**Teil D (nachträglich, nur Einordnung).** Die HC-Gewichte 3/2 und −½ gegen die Zahlen ½ = 1/γ und 3 = γ + 1 des glatten
Pakets; Abgleich mit H288 (dort schon: dieselbe ½).

## Urteil nach Regel

- trägt: A und B erfüllt (beide Fassungen sind HC-Ketten).
- trägt teilweise: nur A (glatte Regel = faire HC-Kette; Register-Regel nicht).
- widerlegt: A fällt.

Erwartung: trägt teilweise. Kein Vergleich mit Messwerten außer dem festen m_W-Fenster in C; kein Vergleich mit φ.
Register bleibt Zählpostulat, OP1 offen, unabhängig vom Ausgang.

## Werkzeugwahl

sympy/mpmath für A–C, Wolfram Language als unabhängige Gegenprobe (exakte Summen, NSolve für C), Qiskit für die
Hadamard-Kette in A.
