# H430 · Legt das Wörterbuch die Z₃-Klasse von δ_e fest? Ergebnis

04.12.2026. Vorab: `Vorab_H430.md` (Commit 7d786ac1). Rechnung `k660_klasse_woerterbuch_h430.py` → `k660_out.txt`, Gegenprobe
`k660b_gegenprobe.wl` → `k660b_out.txt` (Commit c0c439f7).

**Urteil: trägt.** Das Wörterbuch des Bestands legt die Z₃-Klasse von δ_e fest, und zwar genau auf die Klasse, die die Winkel verlangen
(j = k + 1). Die verdeckte Wahl aus H429 ist damit hergeleitet. Der Versatz 2π/3 ist der Faktor ψ in τ = ψ∘g (H300). Seed-Liste gleich
(7 Zahlen, 2 Bits, 9 Setzungen), der Vermerk aus H429 entfällt.

## Was die Rechnung zeigt
- **T1 (alle 1344 (N)-Fälle gleich, exakt):** Das Spektrum des Operators aus g stimmt für sechs Phasen mit den Kopienmassen überein. „Elektron
  auf der g-festen Richtung“ (H174, H300) lässt davon nur ±(δ_R + 120°) zu. Das Vorzeichen aus S8 (Ablesung der Kopie 0 bei −15°, H325/H427)
  wählt d = 225° = −(δ_R + 120°). Der Operator aus τ hat dann δ* = 105°, und d − δ* = +120° exakt (C_τ(δ*) = C_g(d), Rest 2·10⁻¹⁶). Das
  ist ψ. (Die andere Lösung d = 135° entspricht δ* = +δ_R wie in k517 und steht gegen das S8-Vorzeichen.)
- **T2:** C(1, d) im Matrixmodell ist D·M·D mit T = D·S·D⁻¹ (H300). Die Phase 225° führt im Massenfit zu δ_e = 227,36° (s = −1). Das ist die
  Datenklasse, die Winkel sind exakt die Registerwerte, und für alle drei Plätze gilt j = k + 1.
- **T3 Alternativen:**

| Alternative | mit dem Bestand verträglich? | Klasse |
|---|---|---|
| T ↔ g (Basis) | ja | 227,36° (Daten), j = k + 1 |
| T ↔ g⁻¹ | nein: Bahn nur mit k ↦ −k, Ortsreihenfolge gegen H263/H300 | gleiche Klasse |
| T ↔ τ | nein: Elektron liegt nicht auf der g-festen Richtung (H174) | (227,36°) |
| T ↔ τ⁻¹ | nein: Bahn nur mit k ↦ −k | 252,66° oder 347,26°, keine Daten |
| ψ̄ statt ψ | nein: Bahn U_k = τ^k U₀ schlägt fehl (Abstand 1,67) | wie τ bzw. τ⁻¹ |
| Elektron auf einer anderen g-Mode | nein: gegen H174 | 12,74°/107,34° bzw. 252,66°/347,26°, Abweichung ≈ 0,48 |

  Jede Alternative mit einer anderen Klasse widerspricht dem Bestand. Die einzige verträgliche Lesart gibt die Datenklasse.
- **T4:** Im Spiegel (c, δ) ↦ (−c, −δ), k ↦ −k gilt d′ = 135°, δ_e = 132,64° (s = +1), wieder Datenklasse, j = k − 1, in allen 1344 Fällen.
  Der B2-Zweig hat dieselbe Klasse und denselben Versatz, nur sin δ_CP gespiegelt. Das Wörterbuch ändert an B2 nichts.
- Python und Wolfram stimmen exakt im kanonischen Fall (d ∈ {3π/4, 5π/4}, δ* = 7π/12, D·M·D = C). Zwei Wolfram-Zeilen (Zuordnung Platz → j,
  Spiegel j − k) sind von Hand zusammengefasst, nicht gerechnet. Ein Vorlauf mit vertauschten ArcTan-Argumenten ist verworfen.

## Urteil nach der Vorab-Regel
In der festgelegten Reihenfolge geprüft. Nicht **widerlegt**: Das Wörterbuch gibt die Datenklasse, und T3 findet keine verträgliche Alternative
mit anderer Klasse. **trägt:** Die Klasse folgt aus T ↔ g, Elektron auf der g-festen Richtung (H174, H300), der Bahn U_k = τ^k U₀ mit der
Ortsreihenfolge aus H263/H300 und dem Vorzeichen aus S8 mit der Kette. Neue Wahlen kommen nicht dazu.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Z₃-Klasse von δ_e = Datenklasse; Versatz j = k + 1 = Faktor ψ zwischen g und τ; Spiegel gibt j = k − 1 mit derselben
  Datenklasse.
- **Benutzt, schon im Bestand:** H174 (Elektron auf dem T-Eigenwert 1), H300 (τ = ψ∘g, T = D·S·D⁻¹), H263/H264 (Ortsreihenfolge), S8 und die
  Kette (S3, S6).
- **Nicht blind:** Der Mechanismus (ψ als Quelle des 2π/3) stand in der Vorab-Analyse. Offen und durch die Rechnung entschieden waren das
  Vorzeichen und ob die Datenklasse herauskommt.
- **Grenze:** Das S8-Vorzeichen kommt aus der Ablesung nach H325, nicht aus dem Spektrum. Ohne es blieben zwei Phasen (135°, 225°), die
  Spiegelbilder voneinander sind.

## Seed-Liste
Gleich (7/2/9). Der Vermerk aus H429 („verdeckte Wahl, rückwärts bestimmt“) wird ersetzt durch: „H430: Z₃-Klasse von δ_e hergeleitet aus
T ↔ g, Elektron auf der g-festen Richtung (H174/H300), Bahn τ = ψ∘g und S8; der Versatz j = k + 1 ist ψ.“ Damit steht keine verdeckte Wahl
mehr im Startwert des Massenfits.

## Offen und mögliche nächste Schritte
- B2 = R∘K (H428): T ↔ g⁻¹ entspricht der Ortsspiegelung R und wird von der Bahn mit Ortsreihenfolge ausgeschlossen, ändert aber für sich die
  Klasse nicht. Ob die Bahn zusammen mit K (S8, Zeit-Einheit) auch R∘K ausschließt, ist der nächste Prüfpunkt für B2.
- H418–H430 sind noch in keiner Companion-Runde (nächste v5-r19).
