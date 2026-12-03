# H379 · Sind K = ⅔ (Koide, Z2) und λ = ⅔ (Anteil, Z4) dieselbe Aussage? Ergebnis

03.12.2026. Vorab-Notiz: `Vorab_H379.md` (vor der Rechnung committet, 3d3d81a). Hauptrechnung Wolfram (`k607_zwei_drittel.wl` →
`k607_out.txt`), Gegenprobe Python (`k607b_gegenprobe.py` → `k607b_out.txt`).

**Urteil nach Vorab: trägt teilweise.** Beide ⅔ haben eine gemeinsame Struktur: den straffen Rahmen der Kopien in der Ebene. Für N Kopien
im ℝ^d gilt λ = d/N und K = 1/(N cos²θ) mit dem Kernwinkel θ. In der Ebene (d = 2) ist bei θ = 45° für jedes N K = λ = 2/N. Der Kernwinkel 45°
folgt aber nicht aus dem Rahmen: „K = λ“ ist gleichbedeutend mit cos²θ = 1/d, also für d = 2 mit θ = 45°, und das ist die Setzung Z2 selbst.
Keine Zahl fällt; die Seed-Liste bleibt gleich. Teil A war auf Papier absehbar (**nicht blind**); blind waren die Simplex-Fälle d ≥ 3 und B1, B3.

## Befunde

| Teil | Befund |
|---|---|
| A1 Ebene | ℤ_N-Kopien, N = 3 … 8: Rahmen (N/2)·𝟙, λ = 2/N; K(r) = (2 + r²)/(2N), tan²θ = r²/2, unabhängig von der Phase. Bei θ = 45° (r = √2): K = 2/N = λ für jedes N. |
| A2 Simplex | d = 2 … 5, N = d + 1: Rahmen (N/d)·𝟙, λ = d/N; K = (d + r²)/(dN), tan²θ = r²/d; bei 45° (r = √d) K = 2/N, also K − λ = (2 − d)/N = 0, −¼, −⅖, −½. Gleichheit nur für d = 2. |
| B1 Basis | Die reelle Fourierbasis f_k = (1, √2 cos 2πk/3, √2 sin 2πk/3)/√3 ist orthonormal, ihr Dublettanteil je Vektor ist ⅔ = λ. Der Dublettanteil des Wurzelvektors bei 45° ist ½. Die beiden ⅔ messen also verschiedene Vektoren; keine Brücke. |
| B2 Bedingung | K = λ ⇔ cos²θ = 1/d; für d = 2 genau θ = 45°. „K = λ“ ist eine Umformulierung von Z2 (gegeben d = 2 und den Rahmen), kein Grund. |
| B3 H290 | Der Faktor 1/√2 in (F/√2)³ = −1 ist die Norm des 45°-Vektors (\|F\|² = 2), nicht der Kehrwert der Rahmenkonstante (3/2). Keine Brücke. |
| C Daten | λ_rück − K_rück = 0,042 ± 0,056 (+0,74σ): verträglich mit K = λ, aber rückwärts bestimmt, keine Herleitung. |

Gegenprobe (Python, Sonnet-Subagent, ohne Einblick in das Wolfram-Skript): alle Befunde aus A1, A2, B1, B2 und C bestätigt (N = 3 … 6 exakt, N = 7, 8 mit 40 Stellen; Rahmenabweichung ≤ 10⁻⁴¹; K und tan²θ unabhängig von Phase bzw. Richtung u). Ein erster Lauf scheiterte bei N = 7 an der symbolischen Vereinfachung und wurde numerisch wiederholt. B3 ist nur in Wolfram geprüft.

## Einordnung

1. **Gemeinsamer Ursprung des Werts.** Beide Zahlen enthalten die Rahmenkonstante N/d der Kopien. λ ist ihr Kehrwert. K ist bei gleichen Normen
   von Kern und Dublett 2/N, unabhängig von d. Die zwei treffen sich, weil das Dublett eben ist (d = 2). Mit drei Kopien ergibt das ⅔ für beide.
2. **Was gesetzt bleibt.** Der Wert λ = ⅔ ist geometrisch (H261, Rahmen); gesetzt ist dort die Anteils-Lesart. K = ⅔ braucht den Kernwinkel 45°, und
   den liefert weder der Rahmen noch die Anteils-Lesart. Eine Bedingung „K = λ“ würde den Winkel festlegen, ist aber selbst nur Z2 in anderer Form.
3. **Kein Zufall des Zahlenwerts.** Die Gleichheit gilt für jede Zahl von Kopien in der Ebene (2/N) und versagt in höheren Dimensionen. Sie ist eine
   Eigenschaft der ebenen Kopien, also strukturell. Für die Seed-Liste zählt das trotzdem nicht als Herleitung.

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| λ = d/N, K = 1/(N cos²θ); K = λ ⇔ cos²θ = 1/d | **hergeleitet** (exakt) |
| In der Ebene K = λ = 2/N bei 45° für alle N; im Simplex d ≥ 3 nicht | **hergeleitet** (A2 blind) |
| θ = 45° (Z2) | **gesetzt**, unverändert |
| Anteils-Lesart (hinter Z4) | **gesetzt**, unverändert |
| λ_rück ≈ K_rück | **rückwärts bestimmt**, nur Verträglichkeit |

## Folgen

- **Seed-Liste:** Zahl gleich (7 Zahlen, 2 Bits, 11 Setzungen). Bei Z2 und Z4 wird vermerkt: gleicher Wert aus dem ebenen Rahmen (2/N), K = λ ⇔ θ = 45°.
- Register v5.9.0 unverändert.
- Mögliche Fortsetzung: Ein Grund für θ = 45° müsste den Kernanteil des Wurzelvektors (½) mit etwas Natürlichem verbinden; der Rahmen gibt ⅓ und ⅔ für die
  Basisvektoren, nicht ½.

## Werkzeuge und Grenzen

Wolfram (Cloud-Kern) exakt für Rahmen, K(r), tan²θ und die Simplex-Fälle; der Rahmen für N = 7 wurde symbolisch nicht vereinfacht und numerisch als 7/2
bestätigt. Python als unabhängige Gegenprobe. Qiskit nicht einschlägig. Grenzen: nur reguläre Rahmen (ℤ_N in der Ebene, Simplex); andere straffe
Rahmen geben dieselben Formeln, weil nur die Rahmenkonstante eingeht. Die Anteils-Lesart selbst wird nicht geprüft.
