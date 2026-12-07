# Vorab-Notiz H536: Hält die Regel R_m′ den Pfeil auf frischen Daten in einem Takt?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Regel R_m′ blind prüfen“ nach H535. Hypothese, Kriterien, Vorwissen und Urteil: Opus.
Skript `k768_rm_strich_blind_h536.py` (Python), Gegenprobe `k768b_gegenprobe.wl` (Wolfram). Nummern gegen `origin/main` und alle offenen Zweige geprüft: H536, k768 frei.

## Anlass
H535 (trägt teilweise, Punkt 79): Die Regel R_m (an jeder Nullstelle von J das W_k mit größtem m = a − √(b² + c²) danach) scheiterte in 35 % der Läufe, weil sie
W₈ wählte und J auf 0 blieb. **Nachträglich** gefunden: R_m′ = dieselbe Wahl, aber nur unter den helfenden Drehungen (J > 0 nach dem Takt), hielt J bis t = 32 in
100 % auf Saat 535 (146 Treffer) und 534 (126), im Median nach einem Takt. Diese Regel wird hier erstmals auf Daten geprüft, die sie nicht gesehen hat.
**Grad der Blindheit:** Die Regel ist aus Saat 535/534 abgelesen; blind ist nur die neue Saat 536. Das Ergebnis ist daher kein unabhängiger Beleg für den Mechanismus,
nur für die Übertragbarkeit auf frische Ziehungen.

## Vorwissen geprüft
H535 (`kegel_gezielt_h535/`, k767, k767c Nachtrag R_m′), H534 (`wahl_bei_null_h534/`, R*: 126/126, Median 5 Takte; jede helfende Drehung hält, es kommt auf den
Zeitpunkt an), Punkt 75 (`j_haelt/`, Kegel m > 0 exakt unter S allein), H531–H533, Punkte 76, 77. `op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“: J beschränkt,
Expansion bis t → ∞ ausgeschlossen, Λ Eingabe. Zurückgestellte Ideen I1–I8: kein Auslöser.

## Aufbau
Wie H535 (Klasse B, e₈ übernimmt den Anteil, i u′ = [i S/√15 + C/t³] u, Takt nur an Nullstellen von J, Treffer nach J, H, ä > 0 bei t = ½),
**neue Ziehungen, Saat 536** (49 Paare × 400). Code aus `k767_kegel_gezielt_h535.py` unverändert übernommen.
- **Regel R_m′ (gesetzt):** an jeder Nullstelle von J unter den k ∈ {1, …, 15} mit J > 0 nach W_k das mit dem größten m danach; Gleichstand: größeres J, dann kleineres k.
  Gibt es kein helfendes k, wird wie bei R_m unter allen gewählt; ist danach J ≤ 0, endet der Lauf.
- **Kontrolle Z (gleicher Zeitpunkt, ohne Ziel):** an jeder Nullstelle ein zufälliges helfendes k (feste Saat 5360).

## Kriterien (blind für Saat 536)
- **K1 (hält):** R_m′ hält J bis t = 32 in ≥ 95 % der Treffer.
- **K2 (ein Takt):** unter den gehaltenen Läufen Median der Takte ≤ 2 und Anteil mit genau einem Takt ≥ 40 %.

## Urteil (Regel)
- **trägt:** K1 und K2. **trägt teilweise:** genau eines. **widerlegt:** keines.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

## Nebenbefunde (vorab genannt, nicht im Urteil)
Kontrolle Z (Anteil, Takte); R* aus H534 auf denselben Treffern; R_m′ bis t = 64; Anteil m > 0 nach dem letzten Takt und bei t = 32; T-Lesart (C → −C);
zweite frische Saat 537.

## Frame und Versatz
- Werkzeug: kein Lehrbuchgesetz; Kriterium m aus Punkt 75 (exakt unter S allein); Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix (W₈ als Option; Status offen).
- Rechen-Frame M (Sonden-Lauf), kein Transport: Anteile und Taktzahlen sind im selben Lauf invariant; die OP5-Zeit hat keine Skala.
- M ↔ T: T-Lesart als Nebenbefund; D_MT und R im Sonden-Lauf nicht definiert. Kein Datenvergleich.

## Kontrollen
Ohne Takt Median t₀ ≈ 2,4; R_m′ auf Saat 535 reproduziert (146/146, Median 1 Takt); Wolfram: ein Treffer der Saat 536, erster Takt von R_m′ (Wahl, J und m danach) mit NDSolve.

## Was auch bei „trägt“ nicht folgt
Die Regel bleibt gesetzt (sie kennt die Form m aus S und prüft J nach dem Takt); „die Natur wählt so“ bleibt Lesart; J beschränkt, Expansion bis t → ∞ ausgeschlossen;
OP5 offen; kein Wert für Λ.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
