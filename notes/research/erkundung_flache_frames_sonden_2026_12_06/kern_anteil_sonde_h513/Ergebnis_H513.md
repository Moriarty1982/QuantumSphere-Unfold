# Ergebnis H513: Übernimmt der Kern einen Anteil von einer Sonde, ist seine Kopplung nötig, aber der Lauf erreicht das Original nicht

**06.12.2026. Vorab-Notiz `Vorab_H513.md` (Commit 96d6527). Skript `k744_kern_anteil_sonde_h513.py`, Ausgabe `k744_out.txt`; Gegenprobe `k744b_gegenprobe.wl`,
Ausgabe `k744b_out.txt`. Status: K1 nicht erfüllt, K2 nicht erfüllt, K3 erfüllt ⇒ widerlegt (nach Vorab-Regel).**

## Kontrollen
- K0: t₀(Orig) = 1,9470; Klasse B aus H512 (K = (0,+), Saat 512) wieder 77 Treffer.
- Gegenprobe (Wolfram) für Treffer 23: J, J', J'' und t₀ = 1,92124 wie in Python; mit entkoppeltem Kern bei denselben Anfangsdaten H = −2/3 (keine Expansion).

## Ergebnis
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 lokal (Klasse B', M = T) | p_T = 70/19600 = 0,36 % | ≥ 1 % | nicht erfüllt |
| K2 Dauer | Median t₀ = 1,92 (10/90 %: 1,89/2,00; max 2,04) | ≥ 1,947 | nicht erfüllt |
| K3 Kern-Kopplung nötig | p_T₀ = 0 (auch (G) 0) | ≤ 0,1·p_T | erfüllt |

Nebenbefunde (nicht im Urteil):
- Treffer liegen nahe der Grenze J(½) = 0 (θ − α im Median 3°, J(½) ≈ 0,01): Expansion entsteht nur, wenn J am Start klein ist.
- Kern-Anteil auch in der ersten Spalte (α > 0) hilft nicht: Median t₀ 1,91–1,96 je nach α.
- **Nachträglich:** Klasse B mit der anderen Kern-Sonde K = (4,+) (= e₈, die Zeit-Einheit) statt (0,+) (= e₀): 135 Treffer (0,69 %), Median t₀ = 2,41, also länger als das Original.
  Welche Kern-Sonde den Anteil übernimmt, macht einen deutlichen Unterschied. Das war nicht vorab festgelegt und ist kein Teil des Urteils.

## Warum es so ausgeht
Übernimmt der Kern einen Anteil von der τ = −1-Sonde, entsteht J > 0 nur aus dem fehlenden Anteil, und J wächst am Start nur, wenn T den Kern an die übrigen Sonden koppelt.
Ohne diese Kopplung bleibt J konstant und H = −1/(3t) < 0. Insofern ist Marcs Bild (Energieverteilung vom Kern als Vermittler) hier nötig (K3). Der Lauf ist aber selten
(0,36 %) und kürzer als im Original, weil die Expansion nur bei sehr kleinem J am Start einsetzt.

## Lesart
- Hergeleitet: In der Klasse B braucht lokale Expansion die Kopplung des Kerns an die Sonden (0 Treffer ohne). Nicht getragen: dass dieser Weg die Laufzeit des Originals erreicht.
- Nachträglich und offen: Mit e₈ als übernehmender Kern-Sonde läuft J länger als im Original. Ob das an der Rolle von e₈ als Zeit-Einheit liegt (exp(πG) = L(e₈), Punkt 40),
  wäre eine neue Frage mit eigener Vorab-Notiz.
- Register v5.11.0 unverändert; Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); OP5 offen.
