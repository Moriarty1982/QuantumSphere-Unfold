# Punkt 94: g(t) in erster Ordnung in C (Erkundung, ohne Vorab-Notiz)

Marc, Karte „g(t) in erster Ordnung in C“ (nach Punkt 92; Punkt 93 = Tunnel-Thread). Ziel: die Kurve g(t) = ⟨U(t)e_B, C U(t)e₈⟩ aus Punkt 92 als Formel, daraus t₁(φ), und prüfen, wie weit die Reihe s trägt.

## Ansatz (Wechselwirkungsbild)
u = R(x) w mit x = t − ½ und R(x) = cos x + sin x·A. Daraus w′ = −i m(x) w / t³ mit m(x) = R(−x) C R(x) = C̄ + D cos 2x + ½E sin 2x. C̄, D und E = CA − AC sind reell und symmetrisch.
Dyson-Reihe: w ≈ 1 − iF − G₂ mit F(t) = C̄ I₀ + D I_c + ½E I_s, I₀ = 2 − 1/(2t²), I_c, I_s = ∫_{½}^{t} cos / sin(2(t′−½))/t′³ dt′.

## Erste Ordnung (exakt, Wolfram)
- g₁(t) = m_B8(x) + i [F(t), m(x)]_B8.
- **Re g₁ = (cos(2t−1) − 1 − √15 sin(2t−1))/120.** Das ist der Kreuzterm des reinen S-Modells (Punkt 92).
- **Im g₁ = [C̄,D]_B8 (I₀ cos 2x − I_c) + [C̄,½E]_B8 (I₀ sin 2x − I_s) + [D,½E]_B8 (I_c sin 2x − I_s cos 2x)**, mit [C̄,D]_B8 = −1/480, [C̄,½E]_B8 = −1/(480√15) und [D,½E]_B8 = 1/(30√15). Alle drei Werte sind für alle unteren B gleich.
- I_c und I_s geschlossen mit Ci(2t), Si(2t), Ci(1), Si(1) (siehe `k_g1_b_out.txt`). Im g₁ bei t = 1 / 2 / 2,42: 0,0084666 / 0,0153574 / 0,0048076, Python und Wolfram stimmen überein.
- **t₁(φ):** erste fallende Nullstelle von cos φ·Re g − sin φ·Im g, also tan φ = Re g(t₁)/Im g(t₁). C geht nur über Im g ein, also über sin φ (passt zu J″ in Punkt 91).

## Güte (numerisch)
- g₁ gegen g des vollen Laufs auf [½, 3]: Im-Teil auf 7,8·10⁻⁴ genau, Re-Teil auf 4,4·10⁻³ (bei |g| ≤ 0,041). Der Fehler im Re-Teil ist zweite Ordnung.
- t₁ aus g₁: gegen den vollen Lauf im Median 0,015 (höchstens 0,039). Bei φ = π gibt g₁ genau den Wert des reinen S-Modells 2,3235; wahr ist 2,280.
- Mit zweiter Ordnung, g₂ = [(1 + iF − G₂ᵀ) m (1 − iF − G₂)]_B8 (G₂ = ∫ m F/t³ numerisch): Re-Teil auf 1,1·10⁻⁴ genau; t₁ gegen den vollen Lauf im Median 0,0035 (höchstens 0,012). t₁(φ): 2,236 (0,92π), 2,279 (π), 2,382 (1,25π), 2,583 (1,5π).

## s
s folgt aus dem Zustand bei t₁ (Punkt 92). Nach Bahn, Median und 90-%-Quantil von |s − Vorhersage|:
- S = −1: erste Ordnung 0,031 / 0,88; zweite Ordnung 0,011 / 0,27.
- CD: erste Ordnung 0,015 / 0,054; zweite Ordnung 0,004 / 0,067.
- S = +1: erste Ordnung 0,063 / 0,35; zweite Ordnung 0,048 / 0,24.

Die Einträge a′, b′, c′ nach dem Takt sind quadratisch im Zustand. In der Bahn S = −1 ist ihr Wert ohne C null (Punkt 92), also bestimmt die zweite Ordnung in C den Wert von s. Im Median trägt die Reihe, in den Ausläufern (steiler Bereich t₁ < 2,35, θ-Anteile) nicht.

## Einordnung
- **Exakt:** g in erster Ordnung als Formel mit Ci/Si, gleich für alle unteren B. Die Phase φ wirkt nur über Im g, also über C.
- **Numerisch:** Für t₁ auf 0,004 genau braucht man die zweite Ordnung im Re-Teil. Die Reihe gibt s im Median auf 0,004–0,05, die Ausläufer nicht.
- Kette aus Punkt 91/92: Startauswahl ⇒ φ ⇒ t₁ (Formel bis zweite Ordnung) ⇒ s (Reihe im Median).

Nachträglich, teils numerisch, nicht blind. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H-/k-Nummer.

Dateien: `k_g1.py` → `k_g1_out.txt`; `k_g1_b.wl` → `k_g1_b_out.txt`.
