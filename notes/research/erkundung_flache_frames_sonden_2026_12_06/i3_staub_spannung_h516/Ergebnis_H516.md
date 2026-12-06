# Ergebnis H516: Im OP5-Lauf ohne Vakuumterm kommt die Spannung zuerst und der Staub nie; die Reihenfolge von I3 tritt nicht auf

**06.12.2026. Vorab-Notiz `Vorab_H516.md` (Commit 6dc5ea3). Skript `k747_i3_staub_spannung_h516.py`, Ausgabe `k747_out.txt`; Gegenprobe `k747b_gegenprobe.wl`,
Ausgabe `k747b_out.txt`. Status: K1 nicht erfüllt, K2 nicht erfüllt ⇒ widerlegt (nach Vorab-Regel).**

## Kontrollen
- Original (OP5-Beispiel): bei t = ½ exakt H = 2/3, Ḣ = 0, also w_eff = −1 (Wolfram symbolisch). Der lokale Beschleunigungspunkt des Originals ist ein exakter
  de-Sitter-Augenblick. Danach steigt w_eff schnell (t = 0,6: 5,19; 0,7: 14,8; 0,8: 71,5), Python und Wolfram gleich.
- Ein Treffer im Sonden-Raum (Klasse B, e₈) in Wolfram nachgerechnet: w_eff −1,240 / 6,680 / 16,766 bei t = 0,5 / 0,6 / 0,7, wie in Python.

## Ergebnis (M = i·T/√15 aus linken Kanten, ρ_vac = 0, κ = 1)
| Lauf | Treffer | Staub-Abschnitt (≥ 0,1, H > 0, \|w\| ≤ 0,1) | Staub → Spannung | Ende der ersten Expansion (Median t) |
|---|---|---|---|---|
| (a) Klasse O, e₀ (Saat 512) | 223 | 2 | 0 | 0,965 |
| (b) Klasse B, e₀ (Saat 514) | 66 | 0 | 0 | 0,793 |
| (c) Klasse B, e₈ (Saat 514) | 122 | 0 | 0 | 0,913 |

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 Staub-Phase | 2/411 = 0,5 % | ≥ 5 % | nicht erfüllt |
| K2 Staub → Spannung | 0/411 | ≥ 1 % | nicht erfüllt |

Nebenbefunde: w_eff(½) im Median −27 (10/90 %: −2074 / −1,22); 93,7 % der Treffer starten mit w_eff < −1 (stärker als Λ, Ḣ > 0), 6,3 % zwischen −1 und −⅓.
In der ersten Expansionsphase steigt w_eff dann über 0 hinaus stark an (gegen +∞, wenn H gegen 0 geht).

## Warum es so ausgeht
Die Ablesung a³ = J/t beginnt in jedem Treffer mit Beschleunigung, oft stärker als bei einer kosmologischen Konstanten, und bremst dann ab, bis H = 0 und die Expansion
endet. w_eff läuft also von Spannung (≤ −⅓, meist < −1) zu steifer Materie (w ≫ 0) und überquert w = 0 nur kurz. Die Reihenfolge von I3 (erst Staub, dann Spannung) ist
umgekehrt. Weil J durch die Norm beschränkt ist, gibt es keine späte Spannungs-Phase.

## Lesart
- Hergeleitet (im Rahmen der Ablesung): Im OP5-Lauf entsteht ohne Vakuumterm am Start eine Λ-artige oder stärkere Spannung aus dem Sonden-Sektor selbst; im Original
  ist es exakt w = −1. Das ist eine Form von „Λ ohne eigene Eingabe“, aber nur als Augenblick am Start und nicht als späte Phase.
- Nicht getragen: I3 in der Form „derselbe Sektor ist früh Staub und spät Spannung“. Dritte gescheiterte Form von I3 (nach der Erkundung mit T-Zweig und H95).
- Grenzen: Die Lesart w_eff = −1 − 2Ḣ/(3H²) behandelt die Ablesung a(t) wie einen Friedmann-Hintergrund; der OP5-Zweig hat eine eigene Torsionsgeometrie, das ist eine
  Lesart. Zufallsziehungen; Gitter Δt = 0,005; Wolfram prüft das Original exakt und einen Treffer numerisch. Qiskit nicht verwendet.
- Register v5.11.0 unverändert. **Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** OP5 offen, Λ bleibt Eingabe.
