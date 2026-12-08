# Hin- und Rückdrehung W_B, dann W_B⁻¹ (Erkundung, Punkt 85, 08.12.2026)

Marc, Karte „Hin- und Rückdrehung untersuchen“ nach Punkt 83. Nebenbefund dort: Wird nur Takt 1 oder nur Takt 2 als W_B⁻¹ statt W_B ausgeführt, endet jeder Lauf nach 2–3 Takten. Die Punkte 82 und 84 gehören dem Tunnel-Thread.

## Rechnung
- `k_hin_rueck.py` (`k_hin_rueck_out.txt`): Läufe mit der Regel aus H534. Varianten: Takt 2 als W⁻¹, Takt 1 als W⁻¹, beide auch im reinen S-Modell ab Takt 1. Saaten 534–536, 377 Läufe. Gemessen werden Zahl der Takte, letzter Takt, m nach jedem Takt und die Muster je Bahn (Punkt 83).
- `k_hin_rueck_c.py` (`k_hin_rueck_c_out.txt`): Zerlegung von m nach Takt 2 in Ebene P = (e₀, e_B) und Rest Q.
- `k_hin_rueck_b.wl` (`k_hin_rueck_b_out.txt`): Wolfram prüft die Zerlegung exakt an ganzzahligen Zufallszuständen für alle 7 unteren B.

## Ergebnis
- **Numerisch, Takt 2 als W_B⁻¹ statt W_B** (gleiches k, gleiches ΔJ):
  - In 87 % der Läufe liegt der Zustand schon nach Takt 2 im Kegel m > 0. Dann ist der Lauf mit 2 Takten fertig, der letzte bei t ≈ 4,03.
  - Die Regel aus H534 braucht im Median 5 Takte (bis t ≈ 5,0), mit W_B, W_B nach Takt 2 nie im Kegel.
  - Takt 1 als W⁻¹: 3 Takte, 95 % nach Takt 3 im Kegel.
  - Das reine S-Modell ab Takt 1 gibt dasselbe (87 %). C/t³ spielt nach dem ersten Takt keine Rolle (passt zu Punkt 77).
  - Je Bahn: S[A, B] = −1 und S[A, B] = +1 enden fast alle nach 2 Takten (154/155, 171/173). Die CD-Paare nie, sie laufen weiter (KKOU, KKOO, KKOUO).
- **Kein Zurückdrehen:** Der Zustand nach W_B, Drehung, W_B⁻¹ ist nicht der ungestörte Zustand. Der Überlapp mit dem Lauf ohne beide Takte ist im Median nur 0,48.
- **Exakt (Wolfram):** W_B⁻¹ = W_B·H_S. Der Unterschied ist also nur das Vorzeichen des Anteils P in der Ebene (e₀, e_B) vor dem Takt: W_B x = P + Q, W_B⁻¹ x = Q − P.
  - J nach dem Takt ist gleich, denn C ist diagonal und P, Q liegen auf verschiedenen Zeilen.
  - Der Rand des Kegels ändert sich nur über zwei Kreuzterme: m_ε = a₀ + εX/2 − √((b₀ − εX/2)² + (c₀ + εY)²). Dabei ist X = 2 Re⟨AP, C AQ⟩ und Y = Re(⟨P, CAQ⟩ + ⟨Q, CAP⟩), mit ε = +1 für W_B und −1 für W_B⁻¹.
- **Warum W_B⁻¹ hilft (numerisch):** X ist fast immer negativ (99–100 % in allen Bahnen). Y ist klein (Median −0,007 bis +0,005).
  - Mit ε = −1 steigt deshalb der Mittelwert a um |X|/2, und der Ausschlag sinkt.
  - Bahnen S = ±1: a₀ ≈ 0,07–0,09, Ausschlag ≈ 0,085, |X|/2 ≈ 0,03–0,04. Mit W_B⁻¹ ist m > 0 in 100 %, mit W_B in 1 %.
  - CD-Paare: a₀ ≈ 0,04, Ausschlag ≈ 0,14, |X|/2 ≈ 0,01. Das reicht nie.

## Einordnung
- **Exakt:** Bei gleichem ΔJ ist die Richtung des Takts frei (W_k oder W_k⁻¹). Sie wirkt nur über das Vorzeichen des Kreuzterms X zwischen der Takt-Ebene und dem Rest.
- **Numerisch:** X < 0 fast immer. Darum bringt „hin und zurück“ (W_B, dann W_B⁻¹) zwei der drei Bahnen schon mit dem zweiten Takt in den Kegel. Warum X < 0 ist, ist nicht hergeleitet.
- **Bezug:** Das passt zu H536 (Tunnel-Thread), wo die Regel „größtes m unter helfenden Drehungen“ im Median 2 Takte braucht. Hier genügt dafür die Wahl der Richtung des zweiten Takts.
- **Gesetzt:** Wahlregel, Δ, die Erzeuger W_k und die freie Richtung W_k⁻¹.
- **Status:** Erkundung ohne Vorab-Notiz. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H- oder k-Nummer vergeben.
