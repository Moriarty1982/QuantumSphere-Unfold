# Ergebnis H537: Richtung des zweiten Takts aus Startphase und Bahn — trägt teilweise

**08.12.2026.** Vorab-Notiz `Vorab_H537.md` (Commit ba25c93, vor der Rechnung). Skript `k769_kegel_richtung_h537.py`, Ausgabe `k769_out.txt` (Saat 541, blind), `k769_out_saat542.txt` (Nebenbefund), Daten `k769_daten_saat54*.json`. Gegenprobe `k769b_gegenprobe.wl`, `k769b_out.txt`. Punkt 89 der Erkundung.

## Urteil nach Vorab-Regel: trägt teilweise (2 von 3)
Saat 541: 128 Treffer (T) und dieselben Starts mit gespiegelter Kern-Phase (G), zusammen 256 Läufe.
- **K1 nicht erfüllt (knapp):** R_dir m > 0 direkt nach dem zweiten Takt in 74,2 % (Schwelle 75 %).
- **K2 erfüllt:** J > 0 bis t = 32 in 100 %.
- **K3 erfüllt:** T mit S[A, B] = ±1 und gleichem k: W⁻¹ besser als W in 105/105 (100 %). G: Takt der Regel besser als seine Umkehrung in 77 % (n = 117).

## Je Bahn (Saat 541)
| Menge | Bahn | n | R_dir: m > 0 nach Takt 2 | R*: m > 0 nach Takt 2 | Takte bis Kegel (R_dir / R*) |
|---|---|---|---|---|---|
| T | S = −1 | 48 | 96 % | 0 % | 2 / 6 |
| T | CD | 21 | 0 % | 0 % | 6 / 6 |
| T | S = +1 | 59 | 100 % | 0 % | 2 / 3 |
| G | S = −1 | 48 | 71 % | 71 % | 2 / 2 |
| G | CD | 21 | 67 % | 67 % | 2 / 2 |
| G | S = +1 | 59 | 63 % | 63 % | 2 / 2 |

Bei G greift R_dir nie ein (Bedingung (i) ist dort per Konstruktion falsch), R_dir = R*. Gleiches k am zweiten Takt: T 98 %, G 24 %.

## Was K1 verfehlt
Die Vorhersage der Richtung stimmt (K3). K1 hängt an der Menge G, wo die Regel aus H534 selbst gewählt wird: 66 % auf Saat 541 gegen 76 % auf den Saaten 534–536. Die CD-Treffer (16 % von T∪G) kommen mit keiner Richtung nach zwei Takten in den Kegel; sie waren als Ausnahme vorhergesagt.

## Nebenbefund (vorab genannt, nicht im Urteil)
- Saat 542: K1 85,7 %, K2 100 %, K3 100 % / 84 % (alle drei erfüllt).
- Gegenprobe (Wolfram, NDSolve): Treffer der Saat 541 (A = e₂, B = e₁): t₁ = 2,37688, t₂ = 3,98905, m nach W_B = −0,101057, nach W_B⁻¹ = +0,072704, J gleich — stimmt mit Python überein.

## Hergeleitet / gesetzt / nachträglich
- Exakt (aus Punkten 85, 86): W_B⁻¹ = W_B·H_S, Richtung wirkt nur über X; Startformel J′(T₀) = −S[B, 8] Re(u_B* u₈)/(2√15).
- Gesetzt: R_dir mit den Bedingungen (i)–(iii), abgelesen aus den Saaten 534–539; Regel aus H534 sonst.
- Numerisch: die Übertragung des Vorzeichens über zwei Takte und das Fenster der Takt-Zeiten (Punkte 86–88).

## Was nicht folgt
„Die Natur wählt so“ bleibt Lesart; J beschränkt; OP5 offen; kein Wert für Λ.

## Seed-Liste
6 Zahlen, 1 Bit, 8 Setzungen: gleich geblieben.
