# Vorab-Notiz H538: Hält die Rückwirkung a³ = J/t den Pfeil ohne Takt auf frischen Daten und bei anderer Normierung?

**08.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Blind testen (H538)“ nach Punkt 84. Hypothese, Kriterien, Vorwissen und Urteil: Opus.
Skript `k770_rueckwirkung_blind_h538.py` (Python), Gegenprobe `k770b_gegenprobe.wl` (Wolfram). Nummern gegen `origin/main` und alle offenen Zweige geprüft: H538, k770 frei.

## Anlass
Punkt 84 (Erkundung, nachträglich): Ersetzt man im OP5-Sonden-Lauf i u′ = [i S/√15 + C/t³] u den Faktor t³ durch die Ablesung a³ = λ J/t (H516), also
i u′ = [i S/√15 + C t/(λ J)] u mit λ = t₀⁴/J(t₀), erreicht J auf Saat 536 in 0 von 105 Läufen bis t = 32 die Null (ohne Rückwirkung in 105 von 105).
**Grad der Blindheit:** Ansatz und Normierung stammen aus Punkt 84. Blind sind die frische Saat 538, die längere Zeit (t = 64) und die Normierungen c = ½ und c = 2.

## Vorwissen geprüft
Punkt 84 (`rueckwirkung_a3/`), H516 (`i3_staub_spannung_h516/`, a³ = J/t nur Ablesung, I3 widerlegt), Punkt 76 (`coleman_bounce/`, kein Bounce ohne Rückwirkung),
Punkte 75, 82 (Kegel, Maximin), H534/H536 (Takte mit Wahlregel), Punkte 81, 83, 85–89 und H537 (Frame-Thread, Takt-Muster; ohne Rückwirkung).
`op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“: J beschränkt, Expansion bis t → ∞ ausgeschlossen, Λ Eingabe. Zurückgestellte Ideen: I3 (Staub → Spannung) schon dreimal gescheitert, hier nicht geprüft.

## Aufbau
Klasse B, e₈ übernimmt den Anteil, Treffer nach J, H, ä > 0 bei t = ½, **neue Ziehungen, Saat 538** (49 Paare × 400). Kein Takt, keine Wahlregel.
Rückwirkung: i u′ = [i S/√15 + C t/(λ J)] u mit **λ = c · t₀⁴/J(t₀)**, t₀ = ½. Löser BDF (steif), Ereignis J = 10⁻⁶ (gilt als „J erreicht 0“), Nenner max(J, 10⁻⁹).
- **Hauptlauf:** c = 1 bis t = 64.
- **Varianten:** c = ½ und c = 2, je bis t = 32.

## Kriterien (blind für Saat 538)
- **K1 (hält):** c = 1: J erreicht 10⁻⁶ bis t = 64 in höchstens 5 % der Treffer (≥ 95 % gehalten).
- **K2 (robust in λ):** c = ½ und c = 2: je ≥ 90 % gehalten bis t = 32.

## Urteil (Regel)
- **trägt:** K1 und K2. **trägt teilweise:** genau eines. **widerlegt:** keines.
Bricht der Löser in einem Lauf ab, zählt der Lauf als nicht gehalten; das wird offen gesagt. Tritt ein Fall auf, den die Regel nicht vorsieht, wird nach dem Sinn der Frage entschieden.

## Nebenbefunde (vorab genannt, nicht im Urteil)
Kontrolle ohne Rückwirkung (C/t³) auf Saat 538; kleinstes J und seine Zeit; J am Ende gegen J am Start; ein gemeinsames λ für alle Läufe (λ = t₀⁴/Median J(t₀)) bis t = 32;
Saat 539 mit c = 1 bis t = 32; T-Lesart (C → −C); Normerhaltung; Toleranzkontrolle (5 Läufe mit rtol 10⁻⁹).

## Frame und Versatz
- Werkzeug: kein Lehrbuchgesetz; Ablesung a³ = J/t aus H516 (Friedmann-artige Lesart, dort als Lesart gekennzeichnet), hier als Gleichung gesetzt; Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix (e₈ übernimmt den Anteil, Status offen).
- Rechen-Frame M (Sonden-Lauf), kein Transport: Anteile im selben Lauf invariant; die OP5-Zeit hat keine Skala, λ setzt sie je Lauf.
- M ↔ T: T-Lesart als Nebenbefund; D_MT und R im Sonden-Lauf nicht definiert. Kein Datenvergleich.

## Kontrollen
Ohne Rückwirkung Median t₀ ≈ 2,4; Punkt 84 auf Saat 536 reproduziert (Stichprobe 10 Läufe, keiner erreicht 0); Wolfram: ein Treffer der Saat 538 mit c = 1 bis t = 6 (NDSolve).

## Was auch bei „trägt“ nicht folgt
Die Rückwirkung selbst und λ bleiben gesetzt (Ablesung zur Gleichung erhoben); kein Beweis der Sperre bei J → 0; J beschränkt, Expansion bis t → ∞ nicht gezeigt;
kein Bounce, kein Wert für Λ; OP5 offen.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
