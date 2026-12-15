# Vorab H609 (k882): Die Strafe als Koch-Flocke ausgedrückt – legt die Koch-Geometrie λ/|k| oder den Randwinkel fest?

Datum: 15.12.2026 · Folgetest aus H608 (OP1) · Idee des Autors (über den Koordinator, 15.12.2026): „versuche es als koch flake auszudrücken“.

## Hypothese
Die Strafe P_λ = λ‖F − J_B F̄‖² in der Feldzeit Z2 (H600, H605–H608) lässt sich als Koch-Flocke lesen: N = 4 Kopien mit Gewicht λ = 1/N, Skalenfaktor r = 1/3 als Verhältnis der Zweig-Energien (|k| − 2λ)/(|k| + 2λ), Koch-Winkel π/3 als Randwinkel, Dimension D = log 4/log 3. Wenn die Koch-Geometrie (Moran: N r^D = 1) im Bestand steht, wäre λ = ¼ (bzw. ein Randwinkel) ohne Setzung festgelegt.

## Seed-Eintrag, den der Test senken könnte
Setzung „Stärke λ“ (in Einheiten von |k|) und dahinter OP1 (β_sym bzw. ½ ln 3). Erwartung: keiner fällt.

## Vorwissen geprüft
H605 (sin θ* = 1/(4λ), Achsen e₁…e₇, charakteristisches Polynom [(x² + 1)² − 16λ² sin² θ]¹⁶), H606 (Zweig-Eigenwerte ±|k| + 2λ, T-Zweig ruht bei λ = ½), H607 (t = 2λ, (1 + t)/(1 − t) = e^{2 artanh t}, t = ½ ⇒ ½ ln 3), H608 (λ = ¼ Einheitsgewicht des Projektors, gesetzt in Einheiten von |k|; J_B + C16 instabil in λ₋ < λ < λ₊, λ₋λ₊ = ⅛), H604 (C-Rand = π/2 − J_B-Rand), H598/H288 (H_S = R8·G: ½ vierzehnfach auf den Richtungen, 3/2 zweifach auf dem Kern; bekannt, daher nicht blind), Erkundung op1_moran_geometry_2026_11_17 (Zählgleichung als Moran-Gleichung, γ_L als Hausdorff-Dimension eines M-Fraktals mit zwei Kopien je Skala; kein Koch), H578 (Selbstähnlichkeit der Kreuzungsfolge, Quasikristall), Kernkarte „Fraktal“ (selbstähnlicher Transport, ausdrücklich keine fraktale Dimension). Kein Vorbefund zu einer Koch-Flocke im Bestand (git grep koch/Schneeflocke/snowflake/log 4/log 3 leer). Lehre aus H607: θ = 0 und Achse e₈ aus Jordan-Kriterien ausnehmen.

## Kriterien (vor der Rechnung)
**a (nicht blind, Handrechnung, exakt; das ist der „Ausdruck als Koch-Flocke“):**
- a1: Bei λ = ¼, |k| = 1 haben die ℂ-linearen Zweige die Energien 3/2 und −½, Verhältnis 3 = 1/r_Koch; λ = ¼ = 1/N_Koch; ½ ln 3 = ln 2/D_Koch (Identität). Mit λ = 1/N ist r = (N − 2)/(N + 2), und N = 4 ist die einzige ganze Zahl mit r = 1/(N − 1).
- a2: Koch-Winkel π/3 als J_B-Rand: sin(π/3) = 1/(4λ) ⇒ λ = 1/(2√3), t = 1/√3 = tan 30°, Rapidität ½ ln(2 + √3); als C-Rand (π/2 − J_B-Rand) ⇒ λ = ½ (H606).
- a3: Koch-Wachstum 4/3 je Stufe auf λ (λ_n = ¼·(4/3)^n) trifft λ = ½ nicht (n = ln 2/ln(4/3) = 2,409).
- a4: Auf den Achsen e₁…e₇ ist das Frequenzquadrat 1 ± 4λ sin θ; Verhältnis 3 ⇔ λ sin θ = ⅛; bei λ = ¼ heißt das θ = π/6, bei λ = ½ θ = arcsin ¼; jeder Bestandswinkel wählt so ein eigenes λ (keine Auswahl).
- a5: Vielfachheiten: Zweige in Z2 16 : 16, H_S 14 : 2 (½ : 3/2) ⇒ kein Wörterbuch Zweig ↔ H_S-Eigenraum nach Dimension.
- a6: Alle Bestandsoperatoren (L8, R8, C16, J_B, G, e^{sG}, H_S) sind linear; ein Funktionensystem aus linearen Ähnlichkeiten hat als Attraktor nur {0}. Eine Koch-Kurve braucht Verschiebungen; der Bestand liefert keine.

**b (blind, 64-dim, Feldzeit Z2, |k| = 1, 27 Richtungen wie H605 ohne e₈):**
- b1: Bei λ = ¼, θ = π/6 ist in jeder der 27 Richtungen das Verhältnis größtes/kleinstes positives Frequenzquadrat gleich 3 (auf 10⁻⁶), d. h. die Koch-Bedingung aus a4 gilt richtungsunabhängig. Kontrolle: dieselbe Größe bei λ ∈ {⅛, 1/(2√3), ½} mit dem jeweils nach a4 zugehörigen θ.
- b2: Bei λ = ¼ hat A(θ, k) einen Jordan-Block (algebraische > geometrische Vielfachheit) bei θ ∈ {π/3, 2π/3} (Koch-Winkel) in mindestens einer der 27 Richtungen, für J_B- oder C16-Strafe, und bei λ ∈ {⅛, ½} nicht.

**c:** Eine Bestandsstelle führt eine Koch- oder Moran-Struktur mit vier Kopien auf Skala 1/3 (bzw. Verhältnis 3 zwischen Zweigen oder Frames) (git grep Moran, selbstähnlich, Koch, 4/3, „Verhältnis 3“).

**Urteil:** trägt = c und (b1 oder b2); trägt teilweise = b1 oder b2; nur umbenannt = nur a; widerlegt = a1 falsch.

Erwartung: nur umbenannt. Die Koch-Lesart sammelt die schon bekannten Zahlen von λ = ¼ (Verhältnis 3, ½ ln 3, Gewicht ¼) unter einem Bild, a5 und a6 schließen eine Bestands-Koch-Struktur aus, b1 scheitert an der Streuung der Richtungen (H605), b2 ist offen.

Werkzeuge: Python (numpy/scipy, k882_test_h609.py, Gerüst aus k881), Wolfram-Gegenprobe (k882b_gegenprobe.wl) für a1–a4 und die Achsen-Polynome bei θ = π/3.
