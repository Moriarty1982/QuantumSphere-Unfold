# Ergebnis H252 (k469): Stärke-Regel κ = tan x / cos a

**Datum:** 2026-11-29. **Vorab:** `Vorab_H252_Staerke_Regel.md` (Commit 3d3377d). **Rechnung:** `k469_test_h252.py` → `k469_out.txt`;
**Gegenprobe:** `k469b_gegenprobe.wl` → `k469b_out.txt` (Wolfram, eigener Massenfit; Teil A und B stimmen auf alle Stellen).

**Urteil nach Vorab: trägt teilweise (grob).**
- Die Regel (iii) κ = tan x·|K-2|/cos a folgt **nicht** aus H207. Die Richtung e₂ ist für θ₁₃ nicht blind.
- Regel (iii) ist eine Näherung (2,5 %) an die Regel (iv) „θ₁₃ bleibt beim H207-Wert“.
- Regel (iv) ist keine Herleitung, aber eine natürlichere Setzung, die die nachträgliche Regel ersetzt.

## Abweichung von der Vorab-Notiz (offen)
Die Vorab-Notiz nahm U_e3 = O(ε) an, also θ₁₃ = 0 ohne Störung. Das ist falsch.
- Ohne Störung gilt sin²θ₁₃ = 0,014263. Das ist der TM1-Baum mit Versatz x: b ∝ √x (H249 N2).
- Gemessen wird deshalb die erste Ordnung der **Änderung**: s₁₃(εD) = s₀ + g(D)ε + h(D)ε² + ….
- Das Kriterium A1 (Schwelle 0,05) wird auf |g(e₂)/g(K₂)| angewandt. Die Kriterien in B und C sind unverändert.

## Befunde
**Teil A (blind): θ₁₃-Antwort erster Ordnung.**

| Richtung | g (linear) | h (quadratisch) | g/g(K₂) |
|---|---|---|---|
| K₂ | +0,11772 | +0,249 | 1 |
| e₂ | +0,02032 | +0,616 | **+0,173** |
| K₊ | +0,01173 | +0,205 | +0,100 |
| K₁ | −0,01659 | +0,411 | −0,141 |

- Die lineare Antwort ist additiv (Mischrichtung exakt).
- e₂ ist linear schwach, aber nicht blind (17 %). Quadratisch trägt e₂ mehr als K₂.
- Entlang e₂ allein ändert κ = 0,056 sin²θ₁₃ um +0,0031, entlang K₂ um +0,0074.
- Zufallskontrolle (200 Richtungen in G senkrecht zu K₂): Median 0,59, 5-%-Quantil 0,050. e₂ liegt beim 15,5-%-Quantil, ist also nicht auffällig blind.
- **Kriterium A1 nicht erfüllt.**

**Teil B (blind): κ*(a) mit sin²θ₁₃ = H207-Wert (0,021642).**

| a | κ* | κ_iii | κ*/κ_iii − 1 | K₂-Anteil von κ* |
|---|---|---|---|---|
| −30° | 0,063074 | 0,064663 | **−2,46 %** | 0,03863 (tan x = 0,03960) |
| −27,73° | 0,062191 | 0,063268 | −1,70 % | 0,03892 |

Wolfram bestätigt κ*(−30°) = 0,063074283 und −2,4574 %. Die Abweichung liegt zwischen 1 und 3 %: „grob“.

**Teil C (blind in den Zahlen): Regel (iv), θ₁₃ = H207-Wert.**

| a | θ₁₃ | θ₁₂ | θ₂₃ | δ_CP | J | m_ββ (+++ / Vorzeichen) |
|---|---|---|---|---|---|---|
| −30° (Baum) | −1,50σ | **+0,21σ** | +1,45σ | 100,9° | +0,0325 | 3,919 / 3,422 meV |
| −27,73° (Nabe) | −1,50σ | +0,40σ | +1,45σ | 100,1° | +0,0327 | 3,937 / 3,440 meV |
| −30°, Regel (iii) zum Vergleich | −1,09σ | +0,14σ | +1,44σ | 101,2° | +0,0327 | 3,924 / 3,428 meV |

Kriterium C aus H249 ist mit Regel (iv) an beiden Ankern erfüllt. θ₁₃ ist dort aber kein eigener Test mehr; es ist die H207-Vorhersage (−1,5σ).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (numerisch, zweifach gerechnet):**
  - e₂ trägt zu θ₁₃ bei (linear 17 % von K₂, quadratisch mehr).
  - Regel (iii) ist deshalb keine Folge von H207. Sie liegt 2,5 % (−30°) bzw. 1,7 % (−27,7°) neben „θ₁₃ fest“.
- **Gesetzt (neu, ersetzt Regel iii):** Regel (iv): Die Stärke der Störung in G_anti wird so gewählt, dass θ₁₃ beim H207-Wert bleibt. Inhaltlich ist
  das „θ₁₃ ist durch den gemeinsamen Versatz φ bestimmt, unabhängig von der θ₁₂-Lage“. Das ist eine Setzung auf Ebene der Messgröße, nicht der Matrix.
- **Nachträglich:** Regel (iii) bleibt als nachträglich markiert; sie wird nicht mehr verwendet.

## Folgen für die Bilanz (PR #445)
- Kerneintrag-Vorschlag `strength-rule-iii` wird ersetzt durch `theta13-fixed-by-phi` (Regel iv, gesetzt). Damit gibt es in der Mischungsvorhersage keinen
  nachträglichen Baustein mehr, aber weiterhin eine Setzung.
- Vorhersage-Kandidat für den nächsten Registerstand (Anker Baum, a = −30°): sin²θ₁₃ = 0,02164, sin²θ₁₂ = 0,3050, sin²θ₂₃ = 0,4946, δ_CP ≈ 101°.
  Mit Anker Nabe: sin²θ₁₂ = 0,3062, δ_CP ≈ 100°.
- Eine Herleitung von Regel (iv) bräuchte eine Wirkung, in der θ₁₃ und θ₁₂ getrennt an φ bzw. an die ℤ₃-Lage koppeln (Schritt A der Bilanz).

OP4 bleibt offen, φ bleibt Messzahl. Vergeben: H252, k469. Nächste frei: H253, k470.
