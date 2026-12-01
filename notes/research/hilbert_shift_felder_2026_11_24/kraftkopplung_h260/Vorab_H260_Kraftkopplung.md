# Vorab H260 (k477): Warum nur der Versatz koppelt: Kopplung an die Kraft (den Strom) des Kopien-Feldes

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (03:13 MEZ) nach H258; offenes Prinzip 1 aus H258. Mit Opus.
Nummer H260/k477 gegen `origin/main` (d5cb3ec) geprüft. **Einstufung:** S1 nicht blind, S2–S4 blind.

## Vorwissen geprüft
- **H258/k475:** P = λ·L(o − o_Baum) mit S₃-äquivariantem L; ganzes o gibt K₂ im Wortlaut (Ordnung 1, zerstört den Fit). Der Abzug des Baums war gesetzt.
- **H254/k471:** W2Δ (Versatz) bei −30° − x/2, Stromvariante W1 bei −30° − x (Stärke √6, Ordnung 1).
- **H255/k472:** Knotenkopie F3 bei −30°, κ = 2√(2/3) sin x. **H252/k469:** Regel (iv), κ*(a).
- **H238/k454, H222/k435, H245/k462:** Baum δ = π/6 ist der symmetrische Punkt (Fixpunkt der Spiegelung δ → π/3 − δ); der Versatz x = φ ist Messzahl (H221–H232).
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Idee
Die Störung koppelt nicht an die Lage o der Kopien, sondern an die **Kraft** des symmetrischen Kopien-Potentials V_sym, F = −∇_o V_sym, ausgewertet am
tatsächlichen Vakuum. Am symmetrischen Punkt (Baum) ist F = 0, also fällt der Baum-Anteil von selbst weg. Auf dem Kopien-Kreis ist F = −V′(δ)·∂o/∂δ:
Richtung = Strom der Kopien-Drehung ∂o/∂δ, Betrag ∝ Abstand vom Baum. Für V_sym wird die einfachste ℤ₆-Form mit Minimum am Baum gesetzt: V = cos 6δ.

## Von Hand vor der Rechnung (nicht blind)
- F(o_Baum) = 0 exakt; F ist linear in x (V′(π/6 − x) = 6 sin 6x).
- Δo ∝ ∂o/∂δ am Mittelpunkt π/6 − x/2, F ∝ ∂o/∂δ am Vakuum π/6 − x. Unter Z01 erwarte ich deshalb −30° − x (Lage der Stromvariante W1), unter Z11 −30° + x.

## Tests und Kriterien
- **S1 (nicht blind):** L(F) am Baum = 0; L(F) linear in x (Exponent aus x und x/2 zwischen 0,95 und 1,05).
- **S2 (blind):** Lage von L(F) für Z01 und Z11 bei x = φ liegt (bis auf das Vorzeichen von λ) im Fenster [−40°, −18°].
- **S3 (blind):** Volles Modell mit Stärke nach Regel (iv): θ₁₂ innerhalb 1σ für die Fenster-Zuordnungen.
- **S4 (blind):** Stärke ohne Anpassung: mit L normiert wie in H258 (‖L u‖ = 2) und λ = 1 liegt κ = |L(F)| innerhalb von 10 % von κ*(a).
- **Urteil:** trägt, wenn S1–S4 erfüllt sind. Trägt teilweise, wenn S1–S3 erfüllt sind und S4 nicht (dann erklärt die Kraftkopplung, warum nur der Versatz
  koppelt, die Stärke bleibt eine Konstante λ·V″). Widerlegt, wenn S2 verfehlt wird.

## Werkzeuge
Python (numpy, Maschinerie k475/k471/k466); Wolfram exakt für F, die Lage in x und κ(x). Qiskit und HDL-Vergleich nicht einschlägig.
