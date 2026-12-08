# Ergebnis H538: Rückwirkung a³ = J/t auf frischen Daten

**08.12.2026.** Vorab `Vorab_H538.md` (Commit 93b79e26, vor der Rechnung). Skript `k770_rueckwirkung_blind_h538.py` → `k770_out.txt` (Daten `k770_daten.json`);
Gegenprobe Wolfram `k770b_gegenprobe.wl` → `k770b_out.txt`.

## Urteil: trägt (nach Vorab-Regel)
- **K1 erfüllt:** c = 1 (λ = t₀⁴/J(t₀)) bis t = 64: J erreicht 10⁻⁶ in **0 von 148** Treffern der frischen Saat 538 (Schwelle ≤ 5 %). Kein Löser-Abbruch.
- **K2 erfüllt:** c = ½ und c = 2 bis t = 32: je **0 von 148** (Schwelle ≤ 10 %). Kein Löser-Abbruch.

Blind waren Saat, Zeit bis 64 und die Normierungen ½ und 2; Ansatz und c = 1 stammen aus Punkt 84.

| Lauf (Saat 538, 148 Treffer) | J erreicht 0 | gehalten | J(Ende) > J(½) |
|---|---|---|---|
| ohne Rückwirkung (C/t³) | 148 (Median t₀ 2,40) | 0 | – |
| c = 1, bis 64 | 0 | 1,000 | 1,000 |
| c = ½, bis 32 | 0 | 1,000 | 1,000 |
| c = 2, bis 32 | 0 | 1,000 | 1,000 |

Kleinstes J im Median am Start (t = ½, Median 3,7·10⁻³), über alle Läufe 1,4·10⁻⁶ (ein Lauf kommt nahe an 0 und kehrt um). Norm bis t = 64 auf 2·10⁻⁴ erhalten (BDF).

## Nebenbefunde (vorab genannt, nicht im Urteil)
- Kontrolle Punkt 84 (Saat 536, 8 Läufe, c = 1): keiner erreicht 0.
- **Ein gemeinsames λ für alle Läufe** (λ = t₀⁴/Median J(½) = 17) bis 32: nur **81,1 %** gehalten; 2 Läufe erreichen 0, 26 Läufe brechen an der Rechenzeit-Grenze von 300 s ab (sehr steif). Die Sperre hängt also daran, dass λ zum Startwert von J passt (a = t am Start); mit festem λ ist sie nicht sicher.
- Saat 539 (122 Treffer), c = 1 bis 32: 100 % gehalten.
- T-Lesart (C → −C): mit Saat 538 kein Treffer (wie H534–H536), keine Aussage.
- Toleranz rtol 10⁻⁹ statt 10⁻⁷ (5 Läufe bis 32): J(32) relativ bis 1,2·10⁻² verschieden, keiner erreicht 0. Der genaue Verlauf ist toleranzempfindlich, das Halten nicht.
- Wolfram (Treffer 0, bis t = 6): J(1…6) auf 6–7 Stellen wie Python; J bleibt über dem Startwert; ohne Rückwirkung Nullstelle bei 2,376.

## Rechenweg
Vor dem Hauptlauf brach ein erster Versuch ohne Rechenzeit-Grenze nach über 45 min nicht ab (einzelne Läufe extrem steif). Neu gestartet mit 300 s je Lauf; ein Abbruch zählt nach der Vorab-Regel als „nicht gehalten“. In den Urteilsläufen trat kein Abbruch auf.

## Hergeleitet, gesetzt, nachträglich
- **Numerisch getragen:** Mit der Rückwirkung C t/(λ J), λ passend zum Start, fällt J ohne Takt und ohne Wahlregel nicht auf null, robust gegen einen Faktor 4 in λ.
- **Gesetzt:** die Rückwirkung selbst (Ablesung a³ = J/t aus H516 als Gleichung) und die Normierung λ je Lauf. Ein gemeinsames λ trägt nur teilweise (Nebenbefund).
- **Nicht bewiesen:** die Zeno-artige Sperre bei J → 0 (Lesart aus Punkt 84).
- Nicht folgt: J beschränkt, Expansion bis t → ∞ nicht gezeigt, kein Bounce, kein Wert für Λ; OP5 offen.

## Frame und Versatz
Rechen-Frame M (Sonden-Lauf), kein Transport; T-Lesart ohne Treffer. Kein Datenvergleich.

## Seed-Liste
**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Die Rückwirkung ersetzt im Sonden-Lauf die gesetzte Wahlregel durch eine andere Setzung; kein Seed-Eintrag betroffen.
