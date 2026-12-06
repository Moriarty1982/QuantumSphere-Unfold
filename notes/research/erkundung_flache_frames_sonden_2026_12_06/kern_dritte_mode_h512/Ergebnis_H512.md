# Ergebnis H512: Die Kern-Sonde kann mit der hergeleiteten Zeitmatrix die dritte OP5-Mode übernehmen, ihre Kopplung an die Sonden verlängert den Lauf aber nicht

**06.12.2026. Vorab-Notiz `Vorab_H512.md` (Commit 9f8d5e4). Skript `k743_kern_dritte_mode_h512.py`, Ausgabe `k743_out.txt`; Gegenprobe `k743b_gegenprobe.wl`,
Ausgabe `k743b_out.txt`. Status: K1 erfüllt, K2 erfüllt, K3 nicht erfüllt ⇒ trägt teilweise (nach Vorab-Regel).**

## Kontrollen
- K0: Original reproduziert, (J, J', J'')(½) = (1/12, 1/3, 1) exakt (Python Abweichung 1·10⁻¹⁶, Wolfram symbolisch), H = 2/3, ä/a = 4/9; erste Nullstelle von J t₀(Orig) = 1,9470
  (Wolfram 1,94697; Punkt 23: 1,95). Zwei-Sonden-Start (e_A, e_B): max |J| = 2,9·10⁻¹⁶ auf [½, 8] für (T), (T₀), (G). Gram ≤ 2·10⁻¹⁰.
- T/√15 ist selbst eine Vierteldrehung: (T/√15)² = −1 (Wolfram exakt), alle Eigenwerte von i·T/√15 haben Betrag 1, wie M = σ_y im Original.
- Gegenprobe eines Treffers (Ziehung 161) in Wolfram: J, J', J'', H, ä/a und t₀ = 2,05362 stimmen mit Python überein.

## Ergebnis
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 lokal (Klasse O, M = T) | p_T = 223/19600 = 1,14 % | ≥ 1 % | erfüllt (knapp) |
| K2 Dauer | Median t₀ = 2,51 (10/90 %: 2,04/2,58; 2,7 % ohne Nullstelle bis 8) | ≥ t₀(Orig) = 1,95 | erfüllt |
| K3 Beitrag der Kern-Kopplung | Median t₀: (T) 2,51 gegen (T₀) 2,90 (Verhältnis 0,87); p_T/p_T₀ = 0,98 | +10 % Dauer oder Anteil | nicht erfüllt |

Nebenbefunde (nicht im Urteil):
- (G) in Klasse O: 60 Treffer (0,31 %), Median t₀ 3,49.
- **Klasse B** (Kern übernimmt Anteil von der τ = −1-Sonde, Marcs Bild aus Punkt 39/41): Treffer nur mit gekoppeltem Kern: (T) 77/19600, (T₀) 0, (G) 0; Median t₀ 1,91.
- Skala s von T: Treffer 136 (s = ½), 223 (1), 256 (2), 125 (4).
- H > 0 bis t: Median 0,97 für die (T)-Treffer (Original 0,89).

## Warum es so ausgeht
Im Original sind die Kopplung M = σ_y und die dritte Mode gesetzt. Hier ist T aus linken Kanten hergeleitet (Punkt 33) und hat dieselbe Form wie σ_y (Quadrat −1); die
Kern-Sonde ist wie die dritte Mode eine Nullmode von C. Damit entsteht derselbe Mechanismus: lokale Expansion und Beschleunigung bei t = ½, J > 0 sogar etwas länger als
im Original. Die Kopplung des Kerns an alle Sonden (die „Energieverteilung vom Kern“) ist dafür aber nicht nötig: mit entkoppeltem Kern (T₀) ist der Anteil gleich und
J bleibt im Median länger positiv. In der Klasse O wirkt der Kern als Zuschauer, wie im Original.

Anders in der Klasse B: Dort kommt lokale Expansion überhaupt nur mit gekoppeltem Kern vor (77 gegen 0). Wenn der Kern einen Anteil von einer Sonde übernimmt, braucht es
die Verteilung; die Laufzeit ist dann aber kürzer als im Original (1,91 gegen 1,95). Das war kein Kriterium (Klasse B war Kontrolle) und ist nachträglich.

## Lesart
- Hergeleitet (im Rahmen der gesetzten Zuordnung, Punkte 27, 32, 35): Die Kopplung des OP5-Laufs kann aus der Zeitmatrix kommen, die dritte Mode aus der Kern-Sonde. Die
  gesetzte Kopplung σ_y des Originals ist damit im Sonden-Bild durch eine algebraische Größe ersetzbar. Gesetzt bleiben die Skala von T gegen C, die Anfangsdaten und die
  Zuordnung.
- Nicht getragen: dass die Kopplung des Kerns an alle Sonden den Lauf verbessert (K3). Marcs Idee „Vermittler = Energieverteilung vom Kern“ ist nur in der Klasse B nötig.
- Expansion bis t → ∞ bleibt ausgeschlossen (J beschränkt). OP5 bleibt offen, kein Wert für Λ. Register v5.11.0 unverändert.
- Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
- Zurückgestellte Idee I3 (Λ als Folge der Dunkle-Materie-Rechnung): Auslöser „jede weitere OP5-Rechnung“ trifft zu; dem Autor genannt, nicht umgesetzt.
