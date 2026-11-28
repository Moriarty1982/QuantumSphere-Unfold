# Vorab H245 (k462): Legt ℤ₆ = ℤ₃ × ℤ₂ Baum, feste Spalte, θ₁₃-Richtung und das Zweigvorzeichen gemeinsam fest?

**Datum:** 2026-11-28, vor der Rechnung committet. **Anlass:** Marc (21:17) „weiter“. Lesart: den Nebenbefund aus H244 aufgreifen
(θ₁₃-Richtungen = zwei Kopien gegenphasig, braucht ℤ₆). Nebenziel: Folgt das bisher gesetzte Zweigvorzeichen (cos 3δ, H222)?

## Vorwissen geprüft
- **H173:** N̂ = [[1,b,c],[b,1,−b],[c,−b,1]] mit b² = cos δ_ν (cos δ_ν − √3 sin δ_ν)/2. Für δ_ν > π/6 ist b² < 0, es gibt also keine reelle Lösung.
- **H222:** Die Zweigwahl erfolgt über das Vorzeichen von cos 3δ (q < 0, gesetzt).
  - Zweige im Im-Sektor: π/12 − φ (Daten) und π/4 + φ. Zweige im Re-Sektor: π/6 − φ (Daten) und π/6 + φ (verworfen mit 51σ).
  - cos 3δ wechselt das Vorzeichen unter δ → δ + π/3.
  - Nachträglich (i): Bei φ < 0 wählt die Regel entgegengesetzte Versätze; gleiche Richtung, also φ > 0, wird nicht erzwungen.
  - Nachträglich (ii): Im Im-Sektor fällt die Regel mit „alle Wurzeln positiv“ zusammen; im Re-Sektor entscheidet Positivität nicht.
- **k436:** Weder J noch Stabilität legen das Vorzeichen fest.
- **H229:** Eine Lockerung von J (N²) gäbe das Vorzeichen, ist aber eine Postulatsänderung (nicht übernommen).
- **H225:** Sektortausch V_Re(−δ; π/4 − φ) = V_Im(δ; φ).
- **H243/H244:**
  - v₀ und Baum = zwei Kopien in Phase (2/3, 1/6, 1/6).
  - θ₁₃-Richtungen = zwei Kopien gegenphasig (0, ½, ½), was ℤ₆ braucht.
  - Der Baum ist nur für δ_ν ≤ π/6 reell.

## Größen (gesetzt)
- **ℤ₂ als Vorzeichen bzw. Gegenphase:**
  - Auf Belegungen ist es das Vorzeichen einer Kopie (ℤ₆-Phasen ±ω^g).
  - Auf dem Spektralparameter ist es δ → δ + π/3, gleichwertig ρ → −ρ in C(ρ, δ). Auf den Spektralklassen (Fundamentalbereich [0, π/3]) ist das die
    Spiegelung δ → π/3 − δ.
- **Wurzeln** r_k(δ) = 1 + √2 cos(δ + 2πk/3).
- **„ℤ₂-gerade Bereiche“ (Gültigkeitsbedingungen, gesetzt):**
  - Im-Sektor: alle Wurzeln der geladenen Leptonen ≥ 0, also alle Amplituden in Phase.
  - Re-Sektor: neutrale Form N̂ reell (b reell); das ist die H173-Setzung, der Versatz trägt eine ℤ₆-Phase und keine ±i.
- **J als ℤ₂ (Alternative):** Sektortausch (δ, φ) ↦ (−δ, π/4 − φ).

## Hypothese
ℤ₆ = ℤ₃ × ℤ₂ mit ℤ₂ = Gegenphase legt gemeinsam fest:
- Baum und v₀ sind ℤ₂-gerade.
- Die θ₁₃-Richtungen sind ℤ₂-ungerade.
- Die Zweigwahl ist das Bleiben im ℤ₂-geraden Bereich. Das Zweigvorzeichen folgt dann aus den Gültigkeitsbedingungen statt aus q < 0.
- J ist nicht dieses ℤ₂.

## Kriterien
- **A (nicht blind, H173):** Im Re-Sektor gilt b² ≥ 0 genau für δ_ν ∈ [0, π/6]. Von den Re-Zweigen π/6 ∓ φ ist nur π/6 − |φ| reell.
- **B (nicht blind, vorab analytisch überlegt):** Im Im-Sektor sind alle r_k ≥ 0 genau für δ ∈ [0, π/12] (im Fundamentalbereich).
  Von den Zweigen π/12 − φ und π/4 + φ ist für φ > 0 nur der Datenzweig zulässig.
- **C (nicht blind, Folge aus A und B):**
  - Für φ ∈ [0,01; 0,06] bleibt in jedem Sektor genau der Datenzweig.
  - Für φ ∈ [−0,06; −0,01] hat der Im-Sektor keinen zulässigen Zweig, φ > 0 ist also erzwungen (gegen H222 (i)).
  - Gerechnet wird mit der Maschinerie k370.
- **D (nicht blind):** J bildet den Datenzweig des Im-Sektors auf den des Re-Sektors ab und lässt cos 3δ invariant. Damit kann J das Vorzeichen
  übertragen, aber nicht festlegen.
- **E (blind, Zufallskontrolle):**
  - Gezählt werden alle Bedingungsregeln aus geforderten Wurzel-Vorzeichenmustern (2³ je Sektor) und „N̂ reell“ ein/aus im Re-Sektor, also 8 × 16 = 128 Regeln.
  - Erfasst wird der Anteil, der für alle φ ∈ [0,01; 0,06] genau die Datenzweige wählt und φ < 0 ausschließt.
- **F (nicht blind, H244):** Klassenanteile von v₀ (2/3, 1/6, 1/6) und der θ₁₃-Muster (0, ½, ½) unter ℤ₂: gerade bzw. ungerade.
- **Urteil:**
  - **trägt:** A, B, C gelten exakt bzw. numerisch und E ≤ 0,1.
  - **trägt teilweise:** A und B wählen die Datenzweige, aber φ < 0 wird nicht ausgeschlossen oder E > 0,1.
  - **widerlegt:** A und B wählen die Datenzweige nicht.
- **Nur Bericht:**
  - Massen und Koide (|r|) des verworfenen Im-Zweigs.
  - Was hergeleitet ist und was gesetzt bleibt.
  - Ob dabei eine neue Setzung entsteht.

## Werkzeuge
Python k462, Wolfram k462b (exakt: Bereiche von A und B, Invarianz unter J, Spiegelung). Qiskit nicht einschlägig.
