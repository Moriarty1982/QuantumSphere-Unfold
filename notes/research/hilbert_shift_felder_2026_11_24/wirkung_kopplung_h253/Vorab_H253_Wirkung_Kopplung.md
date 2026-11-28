# Vorab H253 (k470): Eine Wirkung für die Kopplung Störung ↔ Spinorfeld (Kommutator-Kopplung der Sektorfelder)

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (00:33 MEZ) nach H252. Das ist Punkt A der Bilanz der Setzungen
(PR #445): eine Wirkung, aus der G_anti, die Lage a und die Stärke zugleich folgen. Nummern H253/k470 gegen `origin/main` geprüft.

## Vorwissen geprüft
- **k290 (`feldgleichung/README.md`):** Die Lagrangedichte enthält ab HS(1) einen Kommutatorterm K₂ = N([X_μ, X_ν]), Skyrme-artig. Er ist die
  erste nichtabelsche Kopplung des Feldes.
- **H206:** K₂ ist die eindeutig massenerhaltende θ₁₃-Richtung in DIRS.
- **H207:** κ = tan x·|K-2| entlang K₂, null Parameter.
- **H246/k463:** G (6-dim, rein ℤ₃-geladen); G_anti (2-dim, antisymmetrisch).
- **H249/H250:** In der Ladungsbasis koppelt G_anti nur die Nabe (Ladung 0) an 1 und 2, mit |P₀₁| = |P₀₂| = κ/2. a ist die Kopplungsphase.
  Die Lage a ist nur relativ zum neutralen Sektor bestimmt, weil das Fourier-Dual nicht eichinvariant ist.
- **H251:** Das Vorzeichen von a folgt aus L(e₈) plus der gesetzten Kernphasen-Bedingung.
- **H252:** Regel (iv) „θ₁₃ = H207-Wert“ ersetzt die nachträgliche Regel (iii): κ*(−30°) = 0,063074, κ*(−27,73°) = 0,062191.
- **Vor der Vorab-Notiz überlegt (nicht blind, nur Struktur):**
  - Die Nabe ist das Elektron. Ladung 0, 1, 2 entspricht e, μ, τ (Eigenwerte von C: 0,0404 / 0,5802 / 2,3794).
  - Die komplexe Konjugation in der Ortsbasis fixiert e und tauscht μ ↔ τ. G_anti ist also „geladen und T-ungerade“.
  - G ist genau der Tangentialraum der unitären Bahn von C, also die in erster Ordnung massenerhaltenden Störungen.
  - Reine Orts-Eichtransformationen i[χ, C] liegen in G, aber **nicht** in G_anti: Sie haben stets P₁₂ ≠ 0. Eine Eichkopplung als Ansatz scheidet
    damit vorab aus.
- **Zurückgestellte Ideen I1–I6:** Kein Auslöser trifft zu.

## Ansatz (vorab festgelegt)
Matrixmodell der beiden Sektorfelder, mit der Kommutator-Kopplung als Analogon zu K₂ aus k290:

  S[M_e, M_ν] = S_Masse + λ·V,  V = ‖[M_e, M_ν]‖²_F = −Tr([M_e, M_ν]²).

Dabei ist M_e = C(ρ, δ) + P der geladene Sektor (Wurzel-Ebene wie im Modell) und M_ν = N̂(π/6 − x) der neutrale Sektor, fest.
- S_Masse hält die drei geladenen Massen fest; ρ und δ werden wie bisher nachgefittet.
- Die Störung P ist der Freiheitsgrad, über den variiert wird.
- V ist skalenfrei in M_ν, und λ fällt aus der Lage des Minimums heraus. Der Ansatz hat also **keinen freien Parameter**.
- Variante **W2** (gleich vorab festgelegt): dieselbe Kopplung auf der Massenebene, V₂ = ‖[M_e², M_ν²]‖²_F.

## Tests und Kriterien (alle blind)
**Teil A: Richtung.** Abstiegsrichtung D = −∇_P V bei P = 0. Analytisch ist ∇V = 2[N̂, [N̂, C]] (W1) bzw. −2{C, [N̂², [C², N̂²]]} (W2), projiziert auf G.
- Berichtet: der Anteil außerhalb von G (neutral, im Fit aufgefangen), der G_anti-Anteil f_anti = ‖Π_anti D‖²/‖Π_G D‖² und der G_sym-Anteil.
- **A erfüllt**, wenn f_anti ≥ 0,9. Dann folgt G_anti aus der Wirkung.

**Teil B: Lage.** Winkel a_W der G_anti-Komponente von D in der Basis (e₁ = K₂, e₂) aus k466, mit κ > 0.
- **B erfüllt**, wenn a_W im 1σ-Fenster [−40°, −18°] liegt (H250).
- Zusätzlich berichtet: der Abstand zu −27,73° und zu −30°.
- Zufallsrate für einen Treffer: 6,1 % des Kreises.

**Teil C: Stärke.** Linienminimum κ_W von V entlang X(a_W) in G_anti, mit Massenfit bei jedem κ.
- **C erfüllt**, wenn |κ_W/κ*(a_W) − 1| < 5 %. κ*(a_W) wird wie in H252 bestimmt.
- Berichtet: die Mischungswinkel, δ_CP und J am Punkt (a_W, κ_W).
- Kontrolle: das Linienminimum entlang der vollen Richtung Π_G D, also ohne Beschränkung auf G_anti, mit denselben Winkeln.

**Urteil:**
- **trägt:** A, B und C erfüllt. Dann ersetzt die Wirkung `z3-charged-perturbation`, `anchor-hub-or-tree`, `dual-kernel-phase` und `theta13-fixed-by-phi`.
- **trägt teilweise:** genau eines oder zwei von A, B, C erfüllt.
- **widerlegt:** keines erfüllt.
- Jede Variante (W1, W2) bekommt ein eigenes Urteil. Das Gesamturteil ist das bessere der beiden; ein besseres Ergebnis von W2 wird als
  Variantenwahl offen genannt.

**Erwartung vorab:** eher widerlegt oder teilweise. Ich weiß nicht, ob der Gradient T-ungerade ist: Der T-ungerade Anteil kommt nur aus Im C, also
aus sin δ_e, der T-gerade aus Re C.

## Zwei-Feld-Form (nur einordnen, nicht rechnen)
Die Alternative wäre ein eigenes neutrales Störfeld neben der Ein-Feld-Form. Sie wird in der Ergebnis-Notiz kurz eingeordnet, nicht gerechnet
(Auftrag Marc über den Koordinator).

## Werkzeuge
- Python `k470_test_h253.py` → `k470_out.txt`. Die Maschinerie k463/k466 wird unverändert eingebunden.
- Wolfram `k470b_gegenprobe.wl` → `k470b_out.txt`: exakter Gradient (Projektion auf G, G_anti; Winkel a_W) und eigener Massenfit für κ_W.
- Qiskit und HDL sind nicht einschlägig: keine Schaltung und kein endlicher Auswahlablauf.

## Gesetzt
Alles aus H173, H205–H207, H246, H249–H252. N̂ fest bei x = φ; OP4 bleibt offen.
