# Ergebnis H589 (k862) — Wandtiefe ½ ln 3 = artanh(1/2): Kern-Dimension 2

**Runde:** v5-r97 · **Branch:** rechnen/h589-wandtiefe-artanh · **Vorab:** Vorab_H589.md (vor der Rechnung) · **Strang:** OP1

## Befund (exakt, nicht blind)
- **(a)** ½ ln 3 = artanh(1/2) exakt (Identität atanh(x) = ½ ln((1+x)/(1−x)); bei x = 1/2: ½ ln 3; numerisch identisch auf 16 Stellen: 0,5493061443340549).
- **(b)** Der Kern V = span{e0,e8} hat Dimension 2, und H474 leitete das Gewicht 2 der Zählregel aus genau dieser Kern-Dimension her (zwei harmonische Moden, S6 wählt eine, J_B die zweite). Damit liest sich die Wandtiefe als **artanh(1/dim V) = artanh(1/2)** — die 1/2 ist dieselbe 2 wie die Kern-Dimension. Reihe: artanh(1/2) = Σ (1/2)^{2k+1}/(2k+1).
- **(c)** β_sym ist nicht tanh der Tiefe: tanh(½ ln 3) = 1/2 exakt ≠ β_sym = 0,5494056410. ε = artanh(β_sym) = 0,6175295849; ε − ½ ln 3 = 0,0682234 hat keinen sauberen Stock-Anker (nächste „Koinzidenz" π/46 weicht 7,2·10⁻⁵ ab — keine Signifikanz, keine Numerologie als Befund). β_sym liegt im Intervall [½ ln 3, β_S = 0,549417509080936] (H584/H585), Δ(β_sym − ½ln3) = 9,95·10⁻⁵.

## Urteil: trägt teilweise
Die Restannahme „Tiefe ½ ln 3" der Wandkette bekommt einen strukturellen Anker: ½ ln 3 = artanh(1/2) mit der 1/2 = 1/(dim Kern V = 2), derselben 2 wie das hergeleitete Gewicht 2 der Zählregel (H474). Aber β_sym selbst ist nicht tanh der Tiefe — die Zählregel/β_sym bleibt gesetzt, OP1 bleibt offen. Die Tiefe ist damit weniger „nackte Setzung", aber keine Herleitung von β_sym.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); Register v5.13.0 unverändert; OP1 offen. Wolfram gestrichen (Free Account, siehe Uebergabe eb4a56aa); sympy/mpmath deckt die exakten Identitäten. Dateien: k862_test_h589.py / k862_out.txt.
