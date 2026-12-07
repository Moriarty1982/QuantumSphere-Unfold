# Vorab-Notiz H526: Hält eine stetige Drehung in der Ebene (e₀, e_k) J im OP5-Sonden-Lauf positiv?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Stetige Drehung im OP5-Lauf“ (02:38 UTC) nach Punkt 55. Skript `k758_zeitdrehung_op5_h526.py`,
Gegenprobe `k758b_gegenprobe.wl (wird nach dem Hauptlauf mit dessen Ziehung geschrieben)`. Nummern gegen `origin/main` und offene PRs geprüft: H525/k757 vergeben (anderer Thread), H526 und k758 frei.

## Anlass
H524 und Punkt 55: Die Zeitumkehr des Nullteiler-Umlaufs mit Seitenwechsel am Start (−1 auf e₀, e_k) ist keine Hälfte einer Drehung aus Vierteldrehungen. Marcs Regel
„Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ (Punkt 7) braucht also eine Drehung außerhalb der Kanten-Algebra. Die einfachste ist die stetige Drehung
exp(θ X_k) in der Ebene (e₀, e_k) mit X_k e₀ = e_k, X_k e_k = −e₀ (sonst 0); exp(π X_k) ist genau diese Zeitumkehr. Geprüft wird, ob eine solche Drehung als
Fluss im OP5-Sonden-Lauf die Zeitumkehr von J aufhebt, also J länger positiv hält.

## Aufbau (wie H514, Klasse B, e₈ als übernehmende Kern-Sonde, Saat 514, Fenster bis t = 8)
- Lauf i u′ = [M_ω + C/t³] u mit M_ω = i(S/√15 + ω X_k) (S die Zeitmatrix aus linken Kanten, Kern-Eintrag −1, wie H514; X_k im Index-Raum, mit `tp` in den Sonden-Raum).
- k ∈ {9, …, 15} (die Indizes der Startkante auf den Zwei-Index-Kreisen; sie sind obere Einheiten), ω ∈ {0, ½, 1}.
- Treffer: J, H, ä > 0 bei t = ½ (wie H512–H515); t₀ erste Nullstelle von J (Fensterrand 8).
- Basis ω = 0: H514 (e₈ Median 2,40).

## Kriterien (blind)
- **K1 (verlängert):** bei ω = 1 ist der Median von t₀ ≥ 3,0 (mindestens ein Viertel über 2,40) für mindestens 5 der 7 Werte von k, jeweils mit ≥ 30 Treffern.
- **K2 (Umkehr aufgehoben):** bei ω = 1 bleibt J in mindestens 25 % der Treffer bis zum Fensterrand t = 8 positiv, für mindestens 5 der 7 Werte von k.

## Urteil (Regel)
trägt: K1 und K2. trägt teilweise: genau eines. widerlegt: keines.

## Kontrollen / nicht blind (nicht Teil des Urteils)
- ω = 0 reproduziert H514 (e₈: 122 Treffer, Median 2,40).
- X_k antisymmetrisch, exp(π X_k) = diag(−1 auf e₀, e_k) = H_S aus H524 (exakt).
- Ob (S/√15 + X_k)² = −1 (Vierteldrehung bleibt) wird angegeben; erwartet nicht (X_k vertauscht nicht mit S), das ist der Preis des Zusatzterms.
- ω = ½ wird mit ausgegeben (Abhängigkeit von der Stärke), nicht Teil des Urteils.
- Gegenprobe in Wolfram: exp(π X_k) exakt; ein Treffer je k bei ω = 1 numerisch nachgerechnet (t₀).

## Vorwissen geprüft
H512 (`kern_dritte_mode_h512/`, T/√15 als Kopplung, Fenster 8), H513, H514 (`kern_e8_h514/`, e₈ Median 2,40), H515 (`kern_kopplung_h515/`, λ-Variation, Fensterrand 8),
Punkte 49–50 (λ-Fenster, schnelle Schwingung bestimmt t₀), H516 (I3), H524 und Punkt 55 (keine Zeitdrehung aus Vierteldrehungen). Eine Drehung in einer Ebene (e₀, e_k)
als Zusatzterm im Lauf wurde noch nicht gerechnet. `notes/anleitungen/op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“: J beschränkt, Expansion bis t → ∞
ausgeschlossen, Λ Eingabe; der Test fragt nur nach dem Fenster bis 8.

## Seed-Liste
Kein Eintrag wird gesenkt erwartet; die Stärke ω wäre, wenn es trägt, eine neue gesetzte Zahl (Liste würde eher wachsen). Erwartet: gleich (6/1/8).
