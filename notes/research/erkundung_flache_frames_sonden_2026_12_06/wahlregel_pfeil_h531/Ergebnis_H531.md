# Ergebnis H531: Die Wahlregel unter den Drehungen e₀ → e_k hält den Zeitpfeil, blind und gegen Zufallswahl

**07.12.2026. Vorab-Notiz `Vorab_H531.md` (Commit 7f2d8c9). Skript `k763_wahlregel_pfeil_h531.py` → `k763_out.txt`; Gegenprobe Wolfram `k763b_gegenprobe.wl` →
`k763b_out.txt`. Status: K1, K2, K3 erfüllt ⇒ trägt.**

## Kontrollen
- Saat 531: 131 Treffer, ohne Takt Median t₀ 2,418, keiner bis 8. Propagator gegen direkte Integration bis 8,3·10⁻⁷.
- Saat 514 reproduziert H530: 59,0 %.
- Wolfram (NDSolve), Treffer 0: am ersten Takt halten nur W2, W10, W12, W15 J bis zum nächsten Takt positiv, W2 am stärksten (wie Python); mit W2, dann W9
  t₀ = 4,5830 (Python 4,5826, Abstand durch Takte auf Gitterpunkten).

## Ergebnis (Saat 531, alle 16 Optionen)
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 | Regel, Δ = π/2: 57,3 % bis 8 (Median t₀ 8) | ≥ 30 % | erfüllt |
| K2 | Zufallswahl: 2,4 % (Median 3,31) | Regel ≥ 3 × Zufall und +0,20 | erfüllt |
| K3 | Regel, Δ = π/4: 97,7 % (Zufall 1,5 %) | ≥ 30 % | erfüllt |

**Urteil: trägt.** Eine kurzsichtige Wahl unter den Drehungen durch die Zeit (an jedem Takt die Option, die J bis zum nächsten Takt am höchsten hält) hält den
Zeitpfeil in der Mehrheit der Läufe bis zum Fensterrand. Bloßes Drehen ohne Regel tut das nicht (2,4 %), ein fester Takt auch nicht (H529: 0 %).

## Nebenbefunde (vorab genannt, nicht im Urteil)
- **Fenster bis t = 16:** derselbe Anteil 57,3 % bleibt bis 16 positiv (Median t₀ 16). Wer bis 8 hält, hält auch bis 16.
- **Nur W₉ … W₁₅ (Satz aus H529) als Optionen: 100 %.** Weniger Wahl ist hier besser. Die kurzsichtige Regel greift mit allen 16 Optionen manchmal zu W₁ … W₇ (Ziel mit τ = +1),
  die kurzfristig mehr J geben und später schaden.
- Nebenregel „größtes Minimum“: 57,3 % (gleich; J fällt zwischen den Takten meist monoton, dann wählen beide Regeln gleich).
- Häufigste Wahlen bei Δ = π/2: W₁₁, W₉, W₁₀, W₁₅, W₁₃ (Ziele in der unteren Hälfte), W₈ selten.
- **T-Lesart** (C → −C, Rollen getauscht, 62 Treffer, Δ = π/4): Regel 45,2 %, Zufall 0,6 %. Gleiche Richtung.

## Frame und Versatz
Rechen-Frame M, Transport keiner: Anteile im selben Lauf, invariant; ein gemeinsamer Zeitfaktor (cosh η, oder γ_L unter Z1) skaliert Fensterrand und Takte gleich und
ändert die Anteile nicht. T-Lesart über J_B gerechnet (oben), D_MT und R im Sonden-Lauf nicht definiert. Kein Datenvergleich.

## Was gesetzt bleibt, was nicht folgt
Gesetzt: die Regel (kurzsichtig, „größtes J am nächsten Takt“), der Takt Δ und die Optionen. Nicht hergeleitet: dass die Natur so wählt (Lesart). J bleibt beschränkt,
die Expansion bis t → ∞ bleibt ausgeschlossen, OP5 offen, kein Wert für Λ. Nachträglich, nicht geprüft: ob es eine Regel ohne Vorausschau gibt (etwa „drehe die
Sonde mit dem größten Gewicht in der unteren Hälfte in den Kern“), die dasselbe leistet; der 100-%-Befund mit W₉ … W₁₅ deutet darauf hin.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Regel und Δ sind gesetzt und nicht aufgenommen. Register v5.12.0 unverändert, OP5 offen.
