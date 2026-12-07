# Ergebnis H526: Eine stetige Drehung in der Ebene (e₀, e_k) verkürzt den OP5-Sonden-Lauf

**07.12.2026. Vorab-Notiz `Vorab_H526.md` (Commit d793a89). Skript `k758_zeitdrehung_op5_h526.py`, Ausgabe `k758_out.txt`; Gegenprobe `k758b_gegenprobe.wl`,
Ausgabe `k758b_out.txt`. Status: K1 nicht erfüllt, K2 nicht erfüllt ⇒ widerlegt.**

## Kontrollen
- ω = 0 reproduziert H514: e₈ 122 Treffer, Median t₀ 2,404, kein Lauf bis 8 positiv.
- X_k antisymmetrisch, exp(π X_k) = diag(−1 auf e₀, e_k) = H_S aus H524 für k = 9 bis 15 (Python; Wolfram für k = 11).
- (S/√15 + X_k)² ≠ −1 für alle k: der Zusatzterm kostet die Vierteldrehung (wie erwartet).
- Wolfram: ein Treffer (k = 11, ω = 1) nachgerechnet, t₀ = 1,92965 wie Python.

## Ergebnis (e₈ als übernehmende Kern-Sonde, Klasse B, Saat 514, Fenster bis 8)
| ω | Treffer je k (9–15) | Median t₀ je k | J > 0 bis 8 |
|---|---|---|---|
| 0 (H514) | 122 | 2,40 | 0 % |
| ½ | 233–252 | 1,85–1,88 | 3–6 % |
| 1 | 233–252 | 1,72–1,73 | 0 % |

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 (ω = 1, Median ≥ 3,0) | 0 von 7 (Median 1,72) | ≥ 5 von 7 | nicht erfüllt |
| K2 (ω = 1, J > 0 bis 8 in ≥ 25 %) | 0 von 7 (0 %) | ≥ 5 von 7 | nicht erfüllt |

**Urteil: widerlegt.** Die Drehung durch die Zeit verdoppelt etwa die Zahl der Treffer (lokale Expansion bei t = ½), verkürzt aber den Lauf: der Median fällt von
2,40 auf 1,72. Die Werte hängen kaum von k ab (alle sieben gleich bis auf ±0,01).

## Nachträglich (nicht Teil des Urteils)
- Bei ω = ½ bleibt J in 3–6 % der Treffer bis zum Fensterrand positiv (bei ω = 0 und ω = 1 in keinem). Das ist ein schmaler Effekt bei mittlerer Stärke, kein
  aufgehobenes Umkehren; ob es ein Fenster in ω gibt (wie bei λ in Punkt 49), ist nicht geprüft.
- Die Gleichheit über k passt dazu, dass X_k nur e₀ mit einer Sonde koppelt; welche, spielt für die Statistik kaum eine Rolle.

## Lesart
Die stetige Drehung, deren Halbkreis die Zeitumkehr des Nullteiler-Umlaufs ist, hebt im OP5-Lauf die Umkehr von J nicht auf. Sie wirkt als zusätzliche Kopplung des
Kerns e₀ an eine obere Sonde und beschleunigt das Abfließen. Marcs Regel „Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ findet hier keinen dynamischen Träger.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.11.0 unverändert, OP5 offen (J beschränkt, Λ Eingabe).
