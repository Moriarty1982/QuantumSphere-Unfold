# Vorab-Notiz H531: Hält die Wahlregel unter den Drehungen e₀ → e_k den Zeitpfeil im OP5-Sonden-Lauf?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Wahlregel als Pfeil testen“ (21:47 UTC) nach Punkt 69. Hypothese, Kriterien, Vorwissen und Urteil: Opus.
Skript `k763_wahlregel_pfeil_h531.py` (Python), Gegenprobe `k763b_gegenprobe.wl` (Wolfram, nach dem Hauptlauf mit dessen Ziehung). Nummern gegen `origin/main`
und alle offenen Zweige geprüft: H531, k763 frei (keine offenen PRs).

## Anlass
H530 (nachträglich, k762c): Mit allen 14 gewöhnlichen Drehungen W_k und W₈ wählbar hält die Wahlregel „größtes J am nächsten Takt“ J in 59 % der 122 Treffer
(Saat 514) bis t = 8 positiv. Mit festem Takt W_k (H529) waren es 0 %. Offen war seit H529, ob ein Takt nach einer Regel den Pfeil hält. Der Befund ist nachträglich
und an einer Saat gesehen; hier wird er blind geprüft.

## Vorwissen geprüft
H529 (`takt_wk_op5_h529/`, fester Takt: 0 % bis 8; ein einzelner früher Takt 11–14 %), H530 (`tunnel_e8_h530/`, Wahlregel, Rang von W₈, 59 % nachträglich),
Punkte 41, 64–69 (`Aufbau_Erkundung.md`; Punkt 69: Einzeltakt R₈(α) bis 72 %, wiederholt 0 %), H514/H526. `op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“:
J beschränkt, Expansion bis t → ∞ ausgeschlossen, Λ Eingabe. Zurückgestellte Ideen I1–I8: kein Auslöser.

## Aufbau
Wie H530 (Klasse B, e₈ übernimmt den Anteil, i u′ = [i S/√15 + C/t³] u, Fenster ½ … 8, Takte bei ½ + nΔ, n ≥ 1), aber **neue Ziehungen, Saat 531** (49 Paare × 400,
θ ∈ (0, π/2), φ ∈ [0, 2π)), Treffer nach J, H, ä > 0 bei t = ½. Optionen an jedem Takt: „kein Takt“ und W_k für k = 1 … 15 (16 Optionen, keine gesperrt).
- **Regel (gesetzt, wie H530):** die Option, die J bis zum nächsten Takt positiv hält und dort am größten macht; Gleichstand: „kein Takt“ vor kleinerem k.
- **Kontrolle Zufallswahl:** an jedem Takt eine der 16 Optionen gleichverteilt (Saat 531), 20 Wiederholungen je Treffer.
- Gemessen: Anteil der Treffer mit J > 0 bis t = 8 (A_Regel, A_Zufall).

## Kriterien (blind für Saat 531)
- **K1 (Pfeil gehalten):** Δ = π/2: A_Regel ≥ 0,30.
- **K2 (die Regel macht es, nicht das bloße Drehen):** A_Regel ≥ 3·A_Zufall **und** A_Regel − A_Zufall ≥ 0,20.
- **K3 (nicht nur bei einem Δ):** Δ = π/4: A_Regel ≥ 0,30.

## Urteil (Regel)
- **trägt:** K1, K2, K3.
- **trägt teilweise:** K1 und genau eines von K2, K3.
- **widerlegt:** K1 nicht erfüllt, oder K1 allein.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

## Nebenbefunde (vorab genannt, nicht im Urteil)
Nebenregel „größtes Minimum“; nur die sieben W_k mit k = 9 … 15 (Satz von H529) als Optionen; Häufigkeit der gewählten Optionen; längeres Fenster bis t = 16
(Hält der Pfeil über 8 hinaus?); T-Lesart (C → −C, Rollen getauscht) mit Δ = π/4 (bei π/2 endet der Lauf dort vor dem ersten Takt, H530); Saat 514 zum Vergleich mit H530.

## Frame und Versatz
- Werkzeug: kein Lehrbuchgesetz; Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix (W₈ ist Option; Status offen).
- Rechen-Frame M (Sonden-Lauf), Transport keiner: die Messgrößen sind Anteile im selben Lauf, invariant; die OP5-Zeit hat keine Skala, eine Übersetzung R → M
  (cosh η) oder unter Z1 (γ_L) würde Fensterrand und Takte gemeinsam skalieren und ändert die Anteile nicht.
- Kern und M ↔ T getrennt: T-Lesart als Nebenbefund (Weg über J_B); D_MT und R im Sonden-Lauf nicht definiert (offen).
- Kein Datenvergleich (OP5 ohne Messzahl).

## Kontrollen
Ohne Takt: Median t₀ der neuen Treffer (Erwartung ≈ 2,4); Saat 514 reproduziert H530 (59 %); Propagator gegen direkte Integration; Wolfram: ein Treffer mit Regel
(Folge der Wahlen und J am Fensterrand) mit NDSolve.

## Was auch bei „trägt“ nicht folgt
Regel und Δ sind gesetzt; J bleibt beschränkt, Expansion bis t → ∞ bleibt ausgeschlossen; OP5 offen; kein Wert für Λ. „Die Natur wählt so“ wäre Lesart.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
