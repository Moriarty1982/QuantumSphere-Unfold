# Vorab H258 (k475): Kopien-Amplituden als eigener Freiheitsgrad, symmetrische Kopplung an die Kantenströme

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc wählte nach H257 Weg 2 („2.“, 02:57 MEZ): Kopien-Amplituden als eigener
Freiheitsgrad mit eigener Wirkung. Mit Opus begonnen (Fable gesperrt); Schritte, die ein neues Prinzip brauchen, werden für Fable festgehalten.
Nummern H258/k475 gegen `origin/main` (3b4f56e) geprüft. **Einstufung:** C1–C5 blind; eine grobe Handabschätzung zu C2 ist unten offen genannt.

## Vorwissen geprüft
- **H257/k474:** N̂ enthält die Knotenkopie nur als b = √(cos(π/6 − x) sin x); analytische Kopplungen der Massenmatrizen geben e₂ ∝ √x, Lagen ±76°…±93°.
  Linear in x steht o₂ = −sin x nur auf der Kopien-Ebene. Restsymmetrie am Baum: σ = (Orte 0↔2)∘K, tauscht s_b; spiegelt G_anti an der e₂-Achse.
- **H254/k471:** Gegenüber-Regel Kopie k ↔ Kante gegenüber Ort k (d3) gesetzt; W2Δ = Antwort auf den Versatz (Vakuum minus Baum).
- **H255/k472:** Knotenkopie F3: nur Kopie 2 legt Δo₂ = −sin x auf ihre Kante (0,1): a = −30°, κ = 2√(2/3) sin x (+2,4 % gegen κ*). Δo = (y/2, y/2, −y) + O(y²).
- **H256/k473:** Gegenumlauf-Regel; nach Massen-Nachfit blind (Spektrum).
- **H253/k470, H249/k466:** G_anti ist ℤ₃-geladen (T-Konjugation dreht um −120°), T-ungerade; C kommutiert mit T (C ist Polynom in T, T³ = 1).
- **H243/k460, H244/k461:** θ₁₃-Richtungen rein ℤ₃-geladen; „θ₁₃ braucht ℤ₆“. **H245/k462:** Spiegelung δ → π/3 − δ, o_k → −o_{1−k}.
- **H241/k457, H247/k464:** Kopien als Dreiergruppe (XOR, Produktregel ℤ₃), Spinor auf dem Kopien-Kreis.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser trifft zu.

## Ansatz
- Die Kopien-Amplituden o = (o₀, o₁, o₂), Σo_k = 0 (Dublett), sind ein eigenes Feld. Seine Wirkung hat (i) ein Potential mit Minimum am Vakuum δ_ν
  (wie bisher) und (ii) eine lineare Kopplung an die Kantenströme des geladenen Sektors, P = λ·L(o − o_Baum).
- **Symmetrie des Gesetzes:** L soll unter der vollen Dreier-Symmetrie S₃ der Theorie äquivariant sein: auf den Kopien Permutationen (ℤ₃: k → k + 1;
  Spiegelungen k → c − k), auf den Orten die Untergruppe der vorzeichenbehafteten Permutationen × {1, K}, die die Familie C(ρ, δ) auf sich abbildet
  (ℤ₃ ↔ Konjugation mit T oder T⁻¹, Spiegelungen per Suche).
- Die Zuordnung Kopien-S₃ ↔ Orts-S₃ (Isomorphismus) wird nicht gesetzt, sondern alle zulässigen werden aufgezählt.
- Der Bezug auf o_Baum (nur der Versatz koppelt) ist hier gesetzt und wird in C5 eigens geprüft.

## Tests und Kriterien
- **C1 (blind):** Für jede zulässige Zuordnung ist der Raum der äquivarianten L: Dublett → G_anti eindimensional (Schur: L = λ·L₀). Kein Anteil in den Umlauf U.
- **C2 (blind):** Lage von L₀(Δo) in erster Ordnung und bei x = φ für jede Zuordnung; Zahl der Zuordnungen mit Lage (bis auf das Vorzeichen von λ)
  im Fenster [−40°, −18°]. Handabschätzung vorab (grob, nicht blind): Für die Zuordnung „Kopie k ↔ Ort k“ erwarte ich ±30°.
- **C3 (blind, Prinzip):** Genau eine Zuordnung ist zusätzlich mit der Restsymmetrie des Baums verträglich: Der Stabilisator der Kopien am Baum
  (o_k → −o_{1−k}, H245) und σ = (0↔2)∘K auf den Orten (H257) entsprechen einander unter L₀, wobei der Faktor −1 auf dem Dublett der Wirkung P → −P
  entspricht. Geprüft wird, welche Zuordnungen das erfüllen.
- **C4 (blind):** Stärke. Mit L₀ normiert wie die Knotenkopie (Einzelkante: |L₀(v)| = √2·|v_k| für v = Einheitsrichtung einer Kopie) liegt κ = |L₀(Δo)|
  innerhalb von 10 % von κ*(a) aus Regel (iv).
- **C5 (blind):** Ohne den Bezug auf o_Baum (P = λ·L₀(o)) ist der Baum-Anteil von der Ordnung 1; er würde die Mischung zerstören (θ₁₂ oder θ₁₃ > 3σ im vollen
  Modell). Erwartung: ja, also braucht „nur der Versatz koppelt“ ein eigenes Prinzip (für Fable festzuhalten).
- **Urteil:** trägt, wenn C1, C3 (eindeutige Zuordnung), C2 (diese Zuordnung im Fenster) und C4 erfüllt sind. Trägt teilweise, wenn C1 und C2 für mindestens
  eine Zuordnung erfüllt sind, aber C3 keine eindeutige Wahl trifft oder C4 verfehlt. Widerlegt, wenn keine zulässige Zuordnung ins Fenster führt.
- Volles Modell für die gewählte bzw. jede Fenster-Zuordnung: θ₁₂, θ₁₃, θ₂₃, δ_CP mit Stärke aus C4 und mit Regel (iv) (Maschinerie k471/k466).

## Werkzeuge
Python (numpy/scipy, Maschinerie k471/k466/k370) für Symmetriesuche, Äquivarianz (lineares Gleichungssystem, SVD) und volles Modell; Wolfram
(`k475b_gegenprobe.wl`) exakt für die Zuordnungen, L₀ und die Lage in x. Qiskit und HDL-Vergleich nicht einschlägig.
