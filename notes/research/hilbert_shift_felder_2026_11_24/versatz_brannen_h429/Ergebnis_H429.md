# H429 · Woher kommt der Versatz j = k + 1 zwischen Brannen-Index und Kopie? Ergebnis

04.12.2026. Vorab: `Vorab_H429.md` (Commit e4c1a713). Rechnung `k659_versatz_h429.py` → `k659_out.txt`, Gegenprobe `k659b_gegenprobe.wl` →
`k659b_out.txt` (Commit be544e6c).

**Urteil: trägt teilweise.** Der Versatz ist die Z₃-Klasse der Brannen-Phase δ_e (mod 120°) im Matrixmodell. Ohne Störung wären die drei
Klassen gleichwertig, mit der Störung P nicht. Nur eine Klasse passt zu den Daten, und der Bestand leitet sie nicht her. Der Versatz ist damit
rückwärts bestimmt, eine verdeckte Wahl im Massenfit. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen), mit Vermerk.

## Was die Rechnung zeigt
- **T1:** Der Massenfit hat bei ρ = 0,9993 sechs exakte Lösungen für δ_e: 12,74°, 132,64°, 252,66° und gespiegelt 347,26°, 227,36°, 107,34°.
  Jeder Startwert landet bei der nächsten. Der Summand 2π/3 in `START_D` wählt also unter drei Lösungen gleicher Massen aus. Für s = −1 hat
  347,26° den Versatz j − k = 0, 227,36° den Versatz 1 und 107,34° den Versatz 2. (Die Zweige mit ρ ≈ 1,05 und 2,1–2,2 passen weder zu
  K = ⅔ noch zu den Daten.)
- **T2:** C(ρ, δ + 2π/3) = D·C(ρ, δ)·D⁻¹ gilt exakt, D = diag(1, ω, ω²). D·P·D⁻¹ = P gilt nicht (Abweichung 0,0646). Damit unterscheiden sich
  die Winkel je Klasse:
  - Nur δ_e = 227,36° (s = −1) bzw. 132,64° (s = +1) trifft die Registerwerte (sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449, |U_e1|² 0,68078).
  - Die Nachbarklasse gibt sin²θ₁₂ ≈ 0,344, die übrigen weichen um mindestens 0,46 ab.
  - Der B2-Zweig verhält sich gleich, nur mit gespiegeltem sin δ_CP.
- **T3:** Exakt gilt mit δ_e = −d − 2π/3 die Paarung (j, k) = (0, 2), (1, 0), (2, 1), also j = k + 1. Der Versatz entsteht weder beim
  Halbwinkel noch zwischen H247 und H422, wo nur k ↦ −k vorkommt. Er sitzt in der Z₃-Klasse von δ_e relativ zur Lage der Störung (a₀ aus
  H263), und diese Klasse wählen die Winkel.
  Nebenbefund: Der Fluss exp(θG) gibt für das Feld cos(δ − θ_k) wie in H422. Die Schreibweise +2πk/3 in H247 entspricht der umgekehrten
  Nummerierung k ↦ −k. Das ist eine Frage der Schreibweise, kein Fehler im Ergebnis von H247.
- **T4:** Im Spiegelzustand (c < 0, δ_R = −15°) wird der Versatz zu j = k − 1 (k ↦ −k, j ↦ −j). Der B2-Zweig hat dieselben Eigenwerte und
  denselben Versatz wie die Basis.
- Python und Wolfram stimmen für alle zwölf Lösungen überein. Der gültige Wolfram-Lauf ist ohne Warnungen, die verworfenen Läufe sind vermerkt.

## Urteil nach der Vorab-Regel
In der festgelegten Reihenfolge geprüft. Nicht **widerlegt**, weil die Daten genau eine Klasse wählen (die nächste liegt bei sin²θ₁₂ 0,344).
Nicht **trägt**, weil der Versatz Messgrößen ändert und T3 ihn nicht herleitet. Also **trägt teilweise**: Der Versatz ist rückwärts bestimmt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Der Versatz ist die Z₃-Klasse von δ_e, D-Konjugation erhält C, aber nicht P. Die drei Klassen haben gleiche Massen und
  verschiedene Winkel.
- **Rückwärts bestimmt:** die Klasse δ_e ≡ 132,64° (bzw. 227,36°) mod 360°, also j = k + 1. Bisher steckte sie unbenannt im Startwert
  `START_D` von k371/k525.
- **Gesetzt bleibt:** die Lage a₀ der Störung (H263), relativ zu der die Klasse gemessen wird.

## Seed-Liste
Zahl gleich (7/2/9). Vermerk bei S3 (oder Z-Zeile der Brannen-Phase): „H429: Die Z₃-Klasse von δ_e relativ zur Lage der Störung (Versatz
j = k + 1 zwischen Brannen-Index und Kopie) ist rückwärts aus den Winkeln bestimmt; ohne Störung wären die drei Klassen gleichwertig. Verdeckte
diskrete Wahl, bisher im Startwert des Massenfits.“ Ob sie als eigenes Bit zu zählen ist, hängt daran, ob das Wörterbuch Kopie ↔ Kante (H263)
sie mitbestimmt. Das ist ungeprüft. Bis dahin wird nicht hochgezählt, aber offen vermerkt.

## Offen und mögliche nächste Schritte
- Prüfen, ob das Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ (H263/H264) zusammen mit den Massenrängen die Z₃-Klasse festlegt. Wenn ja, ist
  der Versatz hergeleitet. Wenn nein, ist er ein eigenes Bit und die Seed-Liste steigt.
- B2 gegen das Wörterbuch und die Kettenorientierung (R∘K, aus H428).
- H418–H429 sind noch in keiner Companion-Runde (nächste v5-r19).
