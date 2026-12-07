# Ergebnis H532: Takt W_k nur bei J = 0 im OP5-Sonden-Lauf

**07.12.2026.** Vorab-Notiz `Vorab_H532.md` (Commit f9d3e61), Skript `k764_takt_nach_regel_h532.py` mit Ausgabe `k764_out.txt`. Nachtrag `k764c_wahl.py` mit `k764c_out.txt` (nachträglich).
Wolfram-Gegenprobe `k764b_gegenprobe.wl` mit `k764b_out.txt`: Taktzeiten und t₀ für einen Treffer bei k = 11 stimmen auf 7 Stellen.

**Urteil: widerlegt (K1 und K2 nicht erfüllt).**

## Kontrollen
- ΔJ = τ_k(|u₀|² − |u_k|²)/4 bei jedem Takt W_k (k = 1 … 15): Abweichung 1e-15.
- Saat 532: 129 Treffer. Ohne Takt Median t₀ 2,41 (Erwartung ≈ 2,4), Anteil bis 8: 0.
- Ereignis-Integration gegen t_zero: Abweichung 6e-9.
- Die Grenze von 500 Takten wurde nie erreicht. Es gab höchstens 4 Takte je Lauf.

## Hauptlauf (Saat 532, Regel R(k): Takt W_k bei J = 0, festes k)
| k | Anteil bis 8 | Median t₀ | erste Nullstelle hilft: S[e_k,e_B] = +1 / −1 |
|---|---|---|---|
| 9 | 0,202 | 3,63 | 6/53 / 56/56 |
| 10 | 0,279 | 2,81 | 7/56 / 60/60 |
| 11 | 0,209 | 2,85 | 7/58 / 56/56 |
| 12 | 0,248 | 2,75 | 6/62 / 48/48 |
| 13 | 0,248 | 3,64 | 6/56 / 51/51 |
| 14 | 0,225 | 3,64 | 5/55 / 55/55 |
| 15 | 0,279 | 3,73 | 3/47 / 61/61 |

- K1 (Anteil ≥ 0,30): kein k erfüllt es (0 von 7).
- K2 (Median ≥ 6,0): kein k erfüllt es (0 von 7).

## Nebenbefunde (in der Vorab-Notiz genannt, nicht im Urteil)
- **Erster Takt:** Bei S[e_k, e_B] = −1 hebt er J ausnahmslos (387/387). Bei +1 hebt er J nur in 40 von 387 Fällen (10 %). Das ist das Vorzeichen-Muster aus Punkt 65/70, jetzt am Zeitpunkt J = 0 statt am Raster.
- **Kein Nachlassen über t = 8 hinaus:** Bis t = 16 bleiben fast dieselben Läufe positiv (0,20–0,28). Was einmal hält, hält; der Rest fällt nach 1–4 Takten.
- **Saat 514:** Anteile 0,24–0,31, Mediane 2,6–3,8. Das ist mehr als H529 (0 %), aber der Abstand zu H531 bleibt groß.
- **Schwelle J(½)/10 statt 0:** Anteile 0,23–0,30, praktisch gleich.
- **Wahl bei J = 0 unter k = 1 … 15** (das k mit dem größten ΔJ, ohne Vorausschau): **100 %** bis 8. Gewählt wurden obere und untere Hälfte, keine Wahl von W₈ (τ = 0 ⇒ ΔJ = 0).

## Nachtrag (nachträglich, k764c, nicht blind)
- **Wahl unter k = 1 … 15:** Bis 8, 16 und 32 bleiben 100 % positiv. Im Median braucht ein Lauf 5 Takte, höchstens 9, und danach fällt J nicht mehr auf null.
- **Wahl nur unter k = 9 … 15:** Bis 8 bleiben 28 %, bis 32 noch 23 %.
- **Wahl nur unter k = 1 … 7:** Bis 8 bleiben 24 %, bis 32 noch 21 %.
- Halten geht also nur, wenn beide Hälften wählbar sind (τ = +1 und τ = −1).
- Lesart (ungeprüft): An einer Nullstelle sind die obere und die untere Hälfte im Gleichgewicht. Für die gewählte Drehung reicht dann, dass irgendeine Sonde der passenden Hälfte weniger Gewicht trägt als e₀. Nach wenigen Takten liegt der Zustand so, dass J unter S allein nicht mehr null wird.

## Einordnung
- **Hergeleitet:** die Formel für ΔJ und die Zählung, wann der erste Takt hilft.
- **Gesetzt:** die Regel „Takt bei J = 0“, das feste k und das Fenster.
- **Ergebnis:** Ein Takt mit festem k nur bei J = 0 hält den Pfeil nicht; er wirkt wie ein einzelner früher Takt (H529c: 11–14 %), etwas stärker. Den Unterschied zu H531 macht die Wahl, nicht das Raster. Nachträglich hält schon die Wahl ohne Vorausschau, aber nur mit beiden Hälften.
- Die Taktlänge Δ aus H529 fällt bei der Wahl weg, weil der Takt an die Nullstelle gebunden ist. Gesetzt bleibt die Wahlregel. J bleibt beschränkt, OP5 bleibt offen, und es folgt kein Wert für Λ.

## Frame
Rechen-Frame M (Sonden-Lauf), kein Transport. Anteile und Zeiten werden im selben Lauf gemessen. Kein Datenvergleich.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
