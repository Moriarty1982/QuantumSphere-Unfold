# Punkt 87: Gegenprobe mit gespiegelter Startphase cos φ → −cos φ (Erkundung, ohne Vorab-Notiz)

Marc, Karte „Gegenprobe mit cos φ > 0“ (nach Punkt 86). Gleiche 377 Startzustände (Saaten 534–536), nur der Kern-Anteil gespiegelt: u₈ → −conj(u₈) (cos φ wechselt das Vorzeichen, sin φ bleibt). Zusätzlich φ → φ + π. Die Punkte 82 und 84 gehören dem Tunnel-Thread.

## Erwartung aus Punkt 86
Kehrt die Startphase das Vorzeichen um, sollte X positiv werden. Dann sollte W_B statt W_B⁻¹ am zweiten Takt in den Kegel führen.

## Befund (numerisch)
- **Startauswahl:** Keiner der gespiegelten Starts erfüllt H > 0 (0/377), J′(T₀) < 0 in allen Fällen (passt zur exakten Formel aus Punkt 86). J fällt vom Start weg, die erste Nullstelle kommt früher (t₁ ≈ 1,0 statt 2,42).
- **Der Hauptterm kehrt um, X nicht:** Der Hauptterm −(7/15)·Re(P₀* Q₈) ist jetzt positiv in 72–81 %, aber kleiner (Median +0,035 statt −0,10). Der Rest dreht ebenfalls (Median −0,03 bis −0,05) und überwiegt.
  - Bahnen S = ±1: X < 0 bleibt in 100 %.
  - CD-Paare: X > 0 in 79 %.
  - Die Vermutung „X folgt der Startphase“ trägt damit nur für den Hauptterm, nicht für X.
- **Erzwungen gleiches k am zweiten Takt (reines S nach Takt 1):** W_B⁻¹ bleibt meist besser (Δm < 0 in 94 %), aber beide treffen den Kegel selten (m > 0: 4 % mit W_B, 17 % mit W_B⁻¹; Saat 534).
- **Mit der Regel aus H534 (`k_phase.py`):** Der Lauf nimmt einen anderen Weg. Am zweiten Takt wählt die Regel nur in 16 % dasselbe k wie am ersten. Mit dem gewählten Takt liegt der Zustand nach zwei Takten in 76 % im Kegel (W_B⁻¹ desselben k nur 8–19 %). J hält in allen Fällen bis 32.
  - φ → φ + π gibt dasselbe Bild (76 % mit der Regel, X < 0 in 85 %).

| Startphase | H > 0 am Start | X < 0 | Regel: m > 0 nach Takt 2 | Takt 2 als W⁻¹: m > 0 | Takte Median (Regel) |
|---|---|---|---|---|---|
| Original (cos φ < 0) | 100 % | 99 % | 0 % | 87 % | 5 |
| cos φ → −cos φ | 0 % | 89 % | 76 % | 19 % | 2 |
| φ → φ + π | 0 % | 85 % | 76 % | 8 % | 2 |

## Einordnung
Die Startphase legt das Vorzeichen des Hauptterms fest (e₀–e₈ über C̄ = −7/60), wie in Punkt 86. Sie legt aber nicht allein X fest. Bei gespiegelter Phase wird der Hauptterm klein und ein Rest aus den übrigen Einträgen von C̄ hält X in den Bahnen S = ±1 negativ. Die Rückdrehung aus Punkt 85 ist an die Treffer gebunden: Ohne die Startauswahl kommt der erste Takt früher, die Regel wechselt am zweiten Takt das k und erreicht den Kegel schon mit dem gewählten Takt. Das passt zu H536 (Median 2 Takte).

Nachträglich und numerisch, nicht hergeleitet. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H-/k-Nummer.

## Dateien
- `k_phase.py`, `k_phase_out.txt`: drei Startphasen, Regel und Takt 2 als W⁻¹, je Bahn.
- `k_phase_c.py`, `k_phase_c_out.txt`: Zerlegung Δm = m(W_B) − m(W_B⁻¹) und Hauptterm gegen Rest.
