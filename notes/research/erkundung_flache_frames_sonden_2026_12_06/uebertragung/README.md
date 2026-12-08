# Punkt 91: Übertragung des Startvorzeichens über zwei Takte (Erkundung, ohne Vorab-Notiz)

Marc, Karte „Übertragung über 2 Takte herleiten“ (nach Runde v5-r46). Frage: Wie kommt das Vorzeichen, das die Startauswahl setzt, durch die zwei Takte bis zum Kreuzterm X₂ (Punkte 85–88)?

## Zerlegung (exakt)
Bei festen Takt-Zeiten t₁ (erste Nullstelle von J) und s (Abstand zur zweiten) ist der Weg linear. Spalte 2 startet als cosθ·e_B + sinθ·e^{iφ}·e₈. Mit M = W_B R(s) W_B U(t₁), a = M e_B, b = M e₈ und K = 2(Π C̄ Π̄ + Π̄ C̄ Π) gilt

X₂ = cos²θ·X_aa + sin²θ·X_bb + 2 sinθ cosθ·Re(e^{iφ} κ),  X_aa = a†Ka, X_bb = b†Kb, κ = a†Kb.

Numerisch gegen die direkte Rechnung: Abweichung höchstens 1,4·10⁻¹¹ (374 Treffer der Saaten 534–536, bei denen der zweite Takt in derselben Ebene liegt).

## Start (exakt, Wolfram)
J′(½) = −cosθ sinθ cosφ/(2√15),  J″(½) = −sinθ [cosθ (cosφ + √15 sinφ) + 8 sinθ]/15  (gleich für alle A, B).

- H > 0 (J steigt) ⇔ cos φ < 0 (Punkt 86).
- J″ > 0 ⇔ sin(φ + α) < −2 tanθ mit sin α = ¼ (α ≈ 0,080π). Zusammen: φ ∈ (π − α + arcsin(2 tanθ), 3π/2) ⊂ (0,92π, 1,5π), also der dritte Quadrant. Gitter: alle 224 ausgewählten Starts liegen dort (`k_uebertrag_c_out.txt`); die Treffer haben φ ∈ (1,11π, 1,49π).

## Takt-Strecke (numerisch)
- An den Trefferzeiten (t₁ ≈ 2,42, s ≈ 1,59) ist X_aa ≈ −0,031 (negativ schon ohne Kern-Anteil), |κ| ≈ 0,15 und arg κ ≈ −0,18π (Quartile ±0,003π) in allen drei Bahnen.
- Kreuzterm < 0 ⇔ φ ∈ (½π − arg κ, 3/2π − arg κ) = (0,68π, 1,68π). Dieses Fenster enthält den ganzen Auswahlbereich (0,92π, 1,5π), solange −0,42π ≤ arg κ ≤ 0. Damit ist der Kreuzterm für jeden zulässigen Start negativ, nicht nur für die Treffer (100 %).
- X_aa und κ hängen nicht von B ab: bei t₁ = 2,42, s = 1,59 für alle sieben unteren B gleich (X_aa = −0,0310888587, κ = 0,122913 − 0,078150i). Das passt zu den 21 Symmetrien (transitiv auf den unteren Indizes, Punkt 66/83).
- Karte über (t₁, s): X_aa < 0 braucht s ≳ 1,3 bei t₁ ≈ 2,4; arg κ bleibt für t₁ ≥ 1,5 zwischen −0,1π und −0,25π. Bei t₁ = 1,0 und kurzem s ist X_aa > 0 und arg κ ≈ +0,9π. Das ist der gespiegelte Fall aus Punkt 87.

## Gegenprobe
`k_uebertrag_b.wl` integriert unabhängig (NDSolve, 30 Stellen): X_aa = −0,0310888587443, κ = 0,122913265161 − 0,078149715714i, arg κ/π = −0,18027. Übereinstimmung mit Python auf alle angegebenen Stellen. Dazu J′(½), J″(½) exakt.

## Einordnung
Die Übertragung ist kein einzelnes Vorzeichen, das durchläuft. Sie hat zwei Teile:
1. **Exakt:** Die Startauswahl (J′ > 0, J″ > 0) legt φ in den dritten Quadranten.
2. **Numerisch:** Die Trefferzeiten legen die Takt-Strecke so, dass X_aa < 0 und arg κ im Fenster [−0,42π, 0] liegt. Dann ist X₂ < 0 für jeden zulässigen Start.

Offen bleibt, warum die Zeiten t₁, s so fallen (Nullstellen von J, nicht hergeleitet).

Nachträglich und teils numerisch, nicht blind. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H-/k-Nummer.

Dateien: `k_uebertrag.py` → `k_uebertrag_out.txt`; `k_uebertrag_c.py` → `k_uebertrag_c_out.txt`; `k_uebertrag_b.wl` → `k_uebertrag_b_out.txt`.
