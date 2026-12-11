# Vorab H574 (k847): Trägt R8 allein als zahme Trägheit zum Weil–Deligne-Paar des HC?

11.12.2026, vor der Rechnung. Auftrag des Autors („mach das“ nach H571). Hypothese, Kriterium und Urteil: Fable 5.2.
Nummern H574/k847 laut Koordination (H572/k845 und H573/k846 gehören dem Band-Thread); gegen `origin/main` (f19c9625) geprüft.

## Hypothese
H566 scheiterte daran, dass die Kopien-Drehung ψ den Kern fest lässt: Kein J-ungerades N ≠ 0 vertauscht mit ψ. Eine passende Trägheit müsste
Kern und Richtungen mit gleicher Phase drehen. H571 fand, dass R8 allein genau das tut (Kernladung c = −1) und zugleich der Schritt ist, der
die Beine des Kompensators in der Lage (N) schließt. H574 behauptet: σ_R = e^{(2π/3)·R8} (Ordnung 3) ist eine zahme Trägheit zum
Weil–Deligne-Paar aus H564, also mit J = L8⁻¹R8, F = h·(1 + wJ), q = (1 + w)/(1 − w), N = A X C (A = ½(1 − J), C = ½(1 + J)):
(a) es gibt N ≠ 0 mit σ_R N σ_R⁻¹ = N;
(b) es gibt ein h aus {1, J_B, C16, X, J_L} mit [h, J] = 0, F σ_R F⁻¹ = σ_R^q und h N h⁻¹ = ±N für ein gemeinsames N ≠ 0, beim Gewicht des
    Bestands w = ½ (q = 3, H288);
(c) dasselbe beim Gewicht w = ⅔ (q = 5; K = λ = ⅔ als Gewicht, Nachtrag H564), und L8 allein sowie ψ leisten es nicht.

## Vorwissen geprüft
- H564 (`weil_deligne_anbindung_h564/`): HC + Gewicht w ist für jedes w ein Weil–Deligne-Paar; q = 3 ⇔ w = ½; sieben Gewichte ↔ q = 2…9.
- H566 (`zahme_traegheit_kopien_h566/`): ψ scheitert (Dimension 0, Schur). 1, J_L fixieren ψ, J_B, C16, X invertieren ψ.
- H571 (`kopienschritt_kernladung_h571/`): Familie T(a, b), Kernladungen; R8 allein c = −1, L8 allein c = +1; beide keine Automorphismen.
- H390, H477: einseitige Kanäle brechen stetige Symmetrien; mit R(e₈) oder L(e₈) allein als Zeit keine drei Kopien.
- Rechnerisch vorab klar (daher **nicht blind**): R8 vertauscht mit J = L8⁻¹R8, also F σ_R F⁻¹ = h σ_R h⁻¹ = σ_R^{±1}. Eine Trägheit der Ordnung 3
  verlangt q ≡ ±1 (mod 3); q = 3 ist ≡ 0. Erwartung: (b) nicht erfüllt. Blind sind die Dimensionen in (a) und (c) und der Vergleich mit L8.

## Frames und Werkzeuge
Reelle Matrizen auf 𝕊 = ℝ¹⁶ wie k835/k844, frame-unabhängig, kein Vergleich über Frames, keine Lehrbuchformel außer der Definition des
Weil–Deligne-Paars (D1 aus H564, rein algebraisch). Python k847 (Lösungsräume über Kronecker-Gleichungen, Rang exakt genug bei Toleranz 1e-9),
Wolfram exakt k847b (Dimensionen und Relationen). Qiskit nicht nötig.

## Teile
- **A:** Dimension von {N = A N C : σ N σ⁻¹ = N} für σ = σ_R, σ_L = e^{(2π/3)L8}, ψ.
- **B:** für jedes h der Liste: [h, J] = 0? h σ h⁻¹ = σ oder σ⁻¹? Dimension des gemeinsamen N-Raums mit h N h⁻¹ = +N bzw. −N.
  Daraus: für welche q (mod 3) gibt es ein Tripel (F, σ, N)?
- **C (Bericht):** dasselbe für Ordnungen n = 2 … 12 (σ = e^{(2π/n)R8}) und die sieben Gewichte aus H564: Tabelle, welche (q, n) ein Tripel haben.
  Dient der Frage, ob die Ordnung 3 oder ein Gewicht ausgezeichnet wird.

## Kriterium und Urteil (vorab)
- (a) erfüllt, wenn die Dimension für σ_R größer als 0 ist.
- (b) erfüllt, wenn ein Tripel bei q = 3 mit Ordnung 3 existiert.
- (c) erfüllt, wenn ein Tripel bei q = 5 mit Ordnung 3 für σ_R existiert und weder für σ_L noch für ψ.
- **trägt:** (a) und (b). **trägt teilweise:** (a) und (c). **nur umbenannt:** (a), aber σ_L leistet dasselbe oder die Tabelle C zeichnet
  weder Ordnung 3 noch ein Gewicht aus. **widerlegt:** (a) nicht erfüllt.
  (Sind (c) und „Tabelle zeichnet nichts aus“ beide wahr, gilt „trägt teilweise nach Wortlaut“, und die Ergebnis-Notiz sagt das offen.)

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test nur Z1 (Zählpostulat gegen ½ ln 3), falls die Trägheit q = 3 erzwänge. Erwartung: Zahl gleich.
