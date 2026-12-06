# Vorab-Notiz H516: Zeigt der OP5-Lauf im Sonden-Raum ohne Vakuumterm erst eine Staub-Phase und danach eine Spannungs-Phase (Idee I3)?

**06.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Idee I3 aufgreifen“ (22:53 UTC). Skript `k747_i3_staub_spannung_h516.py`, Gegenprobe
`k747b_gegenprobe.wl`. Idee I3 (`notes/research/v4_10_0_w1/Zurueckgestellte_Ideen.md`): Λ ist kein eigener Gegenstand, sondern entsteht aus derselben Rechnung wie die
dunkle Materie. Die geprüften Formen scheiterten daran, dass eine Mischung nicht zugleich früh Staub (dunkle Materie) und spät Spannung (w ≈ −0,7) ist (Erkundung I3 mit
T-Zweig, H95). Der Auslöser „jede weitere OP5-Rechnung“ trifft auf H512–H515 zu.

## Frage
Im OP5-Drei-Moden-Lauf im Sonden-Raum ist der Vakuumterm schon null (ρ_vac = 0); lokale Beschleunigung kommt allein aus dem Sonden-Sektor. Zeigt die Ablesung a(t)
in der I3 verlangten Reihenfolge erst eine Staub-artige Phase (w_eff ≈ 0) und danach, bei weiter positiver Expansion, eine Spannungs-artige Phase (w_eff ≤ −½)?

## Ablesung
a³ = J/t, J = tr(u†Cu); 3H = J'/J − 1/t; Ḣ = (J''/J − (J'/J)² + 1/t²)/3. Effektive Zustandsgleichung des ganzen Inhalts (Standard-Lesart der Friedmann-Gleichungen):
w_eff = −1 − 2Ḣ/(3H²), nur wo H > 0. Staub: w_eff = 0; Λ: −1; Grenze der Beschleunigung: −⅓. J', J'' aus der Bewegungsgleichung (wie `jets` in k743), auf einem Gitter
t ∈ [½, 8] mit Schritt 0,005, Lauf bis zur ersten Nullstelle von J.

## Läufe (nur linke Kanten, ρ_vac = 0, κ = 1)
M = i·T/√15 (volle Zeitmatrix, Punkt 33), C = diag(τ)/4. (a) Klasse O mit Kern-Sonde e₀ (Ziehungen wie H512, Saat 512), (b) Klasse B mit e₀ und (c) Klasse B mit e₈
(Ziehungen wie H514, Saat 514). Nur die Treffer (J, H, ä > 0 bei t = ½).

## Kriterien (über alle Treffer aus (a)–(c) zusammen)
- **K1 (Staub-Phase):** Anteil der Treffer mit einem zusammenhängenden Abschnitt der Länge ≥ 0,1 mit H > 0 und |w_eff| ≤ 0,1 ist ≥ 5 %.
- **K2 (Reihenfolge Staub → Spannung):** Anteil der Treffer, in denen nach einem solchen Staub-Abschnitt ohne Unterbrechung von H > 0 ein Abschnitt der Länge ≥ 0,1 mit
  w_eff ≤ −½ folgt, ist ≥ 1 %.

## Urteil (Regel)
trägt: K1 und K2. trägt teilweise: nur K1. widerlegt: K1 nicht erfüllt.

## Nicht blind / Erwartung
Bekannt ist aus H512, dass H > 0 im Median nur bis t ≈ 0,97 reicht und dass am Start w_eff < −⅓ gilt (Beschleunigung). Die Reihenfolge der Original-Läufe ist damit eher
„Spannung → Abbremsen“ als „Staub → Spannung“; erwartet wird widerlegt. Blind sind die Anteile.

## Vorwissen geprüft
`Zurueckgestellte_Ideen.md` (I3, k182, r67, H70, H90, Erkundung_G1_Lambda, Erkundung_I3_mit_T_Zweig, H95); `analysis/OP5_Triadic_Sonde_Field_Equation.md`
(ρ_vac als Eingabe, a³t beschränkt); `notes/anleitungen/op5-vergleichsmodell-rechnen.md` (Bereits beantwortet); H512–H515.

## Seed-Liste
Λ steht nicht auf der Seed-Liste (Geltungsbereich Leptonen, Bosonen, Ω_m); kein Eintrag kann fallen. Erwartet: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
