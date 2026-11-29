# Vorab H261 (k478): Stärke der θ₁₂-Störung aus dem Anteil der Kopien am Feld (Faktor 2/3 aus dem straffen Rahmen)

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (08:41 MEZ); erster offener Punkt nach H260: die Stärke-Konstante bzw. der
Faktor 2/3. Mit Opus. Nummern H261/k478 gegen `origin/main` (4767aa3) geprüft. **Einstufung:** T1 und V1, V5 nicht blind (Zahlen aus H254/H255 bekannt),
V2–V4 blind.

## Vorwissen geprüft
- **H254/k471:** W2Δ (Versatz) κ = 2√6 sin(x/2) = 1,53 κ*; mit nachträglichem 2/3: θ₁₃ −1,22σ, θ₁₂ +0,07σ, θ₂₃ +1,44σ. Rahmenzerlegung u = (2/3)·Σ o_k w_k
  als Herkunft des 2/3 vermutet, nachträglich. Jordan-Kernteil je Kopie = Überlapp o_k (B1).
- **H255/k472:** 2/3 nicht aus der dualen Rahmenbasis, wenn auch N̂ so gelesen wird (Massen 55σ). Knotenkopie F3: κ = 2√(2/3) sin x, θ₁₃ −1,10σ.
- **H258/k475:** S₃-äquivariantes L, Normierung ‖L u‖ = 2 je Einheitsvektor im Überlapp-Dublett; Fenster-Zuordnungen Z01, Z11.
- **H260/k477:** Kraftkopplung, |F|/|Δo| = 3 sin 6x / sin(x/2) → 36 = V″; mit λ = 1/V″ Versatzkopplung, Rest-Faktor 2/3.
- **H252/k469:** Regel (iv) „θ₁₃ bleibt beim H207-Wert“ ist gesetzt; sie legte bisher die Stärke fest.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Idee (Anteils-Lesart)
Die drei Kopien w_k (120° auseinander im Kopien-Kreis) bilden einen straffen Rahmen: u = (2/3)·Σ_k o_k w_k mit Überlappen o_k = ⟨w_k, u⟩. Der **Anteil**
der Kopie k am Feld ist (2/3)·o_k w_k, nicht o_k w_k. Massen sind Projektionen und sehen den Überlapp o_k (wie bisher, N̂ unverändert). Ströme sind das, was
eine Kopie trägt, und sehen ihren Anteil c_k = (2/3)·o_k. Die Einzelkopie-Regel (Amplitude d → √2·d auf ihrer Kante, wie F3) wird also auf c statt auf o
angewandt. Dann ist die Stärke (2/3)·(H258-Normierung), ohne Regel (iv).

## Von Hand vor der Rechnung (nicht blind)
- Straffer Rahmen: Σ w_k w_kᵀ = (3/2)·𝟙 auf der Kopien-Ebene, also u = (2/3)Σ o_k w_k, Δc = (2/3)Δo.
- In Amplituden-Koordinaten c ist die Kraft (3/2)-fach und die Steifigkeit (9/4)-fach, die Verschiebung F/V″ also (2/3)-fach: Kraft- und Versatzlesart geben
  denselben Faktor.

## Tests und Kriterien
- **T1 (nicht blind, exakt):** u = (2/3)Σ o_k w_k für jedes δ; Verschiebung in c = (2/3)·Verschiebung in o, auch über Kraft/Steifigkeit.
- **Volles Modell ohne Regel (iv)**, Stärke aus der Anteils-Lesart, Vorzeichen wie bisher (Fenster):
  - V1 Versatz Z01 (−31,13°) (nicht blind), V2 Versatz Z11 (−28,87°) (blind), V3 Kraft Z01 (−32,27°) (blind), V4 Kraft Z11 (−27,73°) (blind),
    V5 Knotenkopie (−30°, F3) (nicht blind).
- **Kriterium:** Für alle blinden Varianten V2–V4 gilt |θ₁₃| < 2σ, |θ₁₂| < 1σ, |θ₂₃| < 2σ, und κ/κ*(a) liegt innerhalb von 5 %.
- **Urteil:** trägt, wenn T1 und das Kriterium für V2–V4 erfüllt sind (dann ersetzt die Anteils-Lesart die Regel (iv) als Setzung, θ₁₃ wird Vorhersage).
  Trägt teilweise, wenn nur ein Teil der blinden Varianten das Kriterium erfüllt. Widerlegt, wenn keine.
- Vorzeichen und Zuordnung: Nur behandeln, wenn sich dabei ein klarer Ansatz zeigt; sonst als offen vermerken.

## Werkzeuge
Python (numpy/scipy, Maschinerie k477/k475/k471); Wolfram exakt für den Rahmen, die Transformation von Kraft und Steifigkeit und κ(x) der Varianten.
Qiskit und HDL-Vergleich nicht einschlägig.
