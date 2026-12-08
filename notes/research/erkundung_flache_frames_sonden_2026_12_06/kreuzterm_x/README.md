# Punkt 86: Warum der Kreuzterm X fast immer negativ ist (Erkundung, ohne Vorab-Notiz)

Marc, Karte „Warum X fast immer negativ ist“ (nach Punkt 85). Die Punkte 82 und 84 gehören dem Tunnel-Thread.

## Frage
Punkt 85: Mit W_B⁻¹ statt W_B am zweiten Takt ändert sich m nur über den Kreuzterm X = 2 Re⟨AP, C AQ⟩ (P = Anteil in der Takt-Ebene (e₀, e_B), Q = Rest). X < 0 in 99–100 %, darum hilft die Rückdrehung. Woher kommt das Vorzeichen?

## Befund
- **Exakt (Wolfram, `k_x_b.wl`):** X = 4 Re⟨P, C̄ Q⟩ mit dem Mittelwert-Operator C̄ = (C − ACA)/2 aus Punkt 75. C̄ vertauscht mit A, also ändert die freie Drehung X nicht.
  - Zeile e₀ von 60·C̄: −7 bei e₈, sonst ±½. Die Kopplung e₀–e₈ ist 14-mal stärker als jede andere.
- **Numerisch (`k_x.py`):** Der Hauptbeitrag ist −(7/15)·Re(P₀* Q₈) in der Spalte, die am Start e_B und e₈ trägt. Er ist negativ in 99–100 % aller drei Bahnen, Median −0,10. Die übrigen Beiträge sind kleiner und haben gemischte Vorzeichen.
- **Exakt (Wolfram, alle 49 Startpaare):** Am Zwei-Sonden-Start u = (e_A | cos θ e_B + e^{iφ} sin θ e₈) gilt J′(T₀) = −S[B, 8]·Re(u_B* u₈)/(2√15).
  - S[B, 8] = +1 für alle sieben unteren B.
  - Die Startauswahl (H > 0, Expansion) verlangt J′ > 0, also Re(u_B* u₈) < 0, d. h. cos φ < 0. Der Kern läuft gegenphasig zur unteren Sonde.
- **Numerisch (`k_x_c.py`, 377 Treffer, Saaten 534–536):** Das Vorzeichen wird durch die ersten zwei Takte getragen.

| Stelle | Größe | Median | > 0 |
|---|---|---|---|
| Start | Re(u_B* u₈) | −0,059 | 0 % |
| vor Takt 1 | Re(u_B* u₈) | +0,073 | 100 % |
| nach Takt 1 (W[0,B] = −1) | Re(u₀* u₈) | −0,073 | 0 % |
| vor Takt 2 | Re(x_B* x₈) | −0,222 | 1 % |
| nach Takt 2 | Re(P₀* Q₈) | +0,222 | 99 % |
| | X | −0,068 | 1 % |

  - Die Takte selbst kehren das Vorzeichen exakt um (W_B schickt e_B mit −1 nach e₀). Die Wechsel zwischen den Takten (C-Lauf bis Takt 1, Drehung s ≈ π/2 bis Takt 2) sind numerisch, nicht hergeleitet.
  - Start-Vorzeichen und X-Vorzeichen stimmen in 99–100 % überein.

## Einordnung
X < 0 ist kein Gesetz der Dynamik. Es ist die Phase, die die Startauswahl „expandiert am Start“ (H > 0) dem Kern-Anteil e₈ gegen die untere Sonde aufzwingt, übertragen über die Kopplung e₀–e₈ (C̄[0, 8] = −7/60). Ohne diese Auswahl (cos φ > 0) wäre die Rückdrehung der falsche Weg. Die Übertragung über zwei Takte ist numerisch gezeigt, nicht hergeleitet. Die CD-Paare haben dasselbe Vorzeichen, dort ist der Ausschlag nur zu groß (Punkt 85).

Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H-/k-Nummer.

## Dateien
- `k_x.py`, `k_x_out.txt`: Zerlegung von X nach Spalten, P-Zeile und Q-Teil.
- `k_x_c.py`, `k_x_c_out.txt`: Startformel J′(T₀) und Vorzeichenkette über zwei Takte. `S_matrix.json` = Zeitmatrix S (Sonden-Basis).
- `k_x_b.wl`, `k_x_b_out.txt`: Wolfram-Gegenprobe (C̄ exakt, [C̄, A] = 0, Startformel für alle 49 Paare).
