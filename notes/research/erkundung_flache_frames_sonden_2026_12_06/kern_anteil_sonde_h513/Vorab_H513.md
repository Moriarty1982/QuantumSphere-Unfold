# Vorab-Notiz H513 · Erreicht der OP5-Lauf mit gekoppeltem Kern die Laufzeit des Originals, wenn der Kern einen Anteil von einer Sonde übernimmt?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 23:04 MEZ, nach H512 die Karte
„Klasse B genauer prüfen (H513)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Skript `k744_kern_anteil_sonde_h513.py` (Python, nutzt die Funktionen aus k743),
Gegenprobe `k744b_gegenprobe.wl` (Wolfram, ein Treffer). Nummern gegen main und offene PRs geprüft (keine offenen PRs; H513/k744 nur als „nächste frei“ in `llm/Uebergabe.md`).

## Frage
H512: Als Zuschauer (Klasse O) übernimmt die Kern-Sonde die dritte OP5-Mode, ihre Kopplung an die Sonden ist dafür nicht nötig. In der Klasse B (der Kern übernimmt einen Anteil
der τ = −1-Sonde; Marcs Bild aus Punkt 39: Vermittler = Energieverteilung vom Kern) gibt es lokale Expansion nur mit gekoppeltem Kern (77 gegen 0 von 19600), J > 0 aber nur bis
t = 1,91 (Original 1,95). Erreicht die Klasse B, allgemeiner gefasst, die Laufzeit des Originals, und bleibt die Kopplung des Kerns dabei nötig?

## Vorwissen geprüft
- H512 (`../kern_dritte_mode_h512/`, k743): Aufbau, T/√15 Vierteldrehung, t₀(Orig) = 1,9470; Klasse B mit u₁ = e_A, u₂ = cos θ·e_B + e^{iφ} sin θ·e_(0,+): (T) 77/19600,
  Median t₀ 1,91 (erste 77); (T₀) 0; (G) 0. Diese Werte sind gesehen.
- Punkte 39, 41 der Erkundung; `analysis/OP5_Triadic_Sonde_Field_Equation.md` (Zwei-Sonden-Ausschluss, Original). Zurückgestellte Ideen: I3-Auslöser trifft zu (genannt in H512).

## Aufbau
Wie H512 (Sonden-Raum, C = diag(τ)/4, i u' = [M + C/t³] u, Start t = ½, Lauf bis 8; Kriterien bei t = ½: J, H, ä/a > 0; t₀ = erste Nullstelle von J).
M-Varianten (T) = i·T/√15, (T₀) = Kern entkoppelt, (G) = i·G.
- **Klasse B' (neu, allgemeiner):** u₁ = cos α·e_A + e^{iψ} sin α·e_K', u₂ = cos θ·e_B + e^{iφ} sin θ·e_K mit K = (0,+), K' = (4,+) (beide Kern-Sonden, Spalten orthogonal);
  J(½) = (cos²α − cos²θ)/4 > 0 ⇔ θ > α. Ziehung: α gleichverteilt in [0, π/4), θ gleichverteilt in (α, π/2), φ, ψ in [0, 2π); 49 Paare × 400 Ziehungen, Saat 513.
- **Klasse B (H512, Kontrolle):** α = 0, beide Kernzuordnungen (K = (0,+) wie gesehen, und K = (4,+) neu).

## Hypothesen und Kriterien
- **K0 (Kontrolle):** k743-Referenz reproduziert (t₀(Orig) = 1,9470 ± 10⁻³; Klasse B mit K = (0,+) unter (T) wieder 77 Treffer mit Saat 512).
- **K1 (lokal, blind für B'):** Anteil p_T der Klasse B' unter (T) mit J, H, ä > 0 bei t = ½. Erfüllt, wenn p_T ≥ 1 %.
- **K2 (Dauer, blind für B'):** Median t₀ der K1-Treffer unter (T) ≥ t₀(Orig) = 1,947.
- **K3 (Kern-Kopplung nötig, blind für B'):** p_T₀ ≤ 0,1·p_T (entkoppelter Kern gibt höchstens ein Zehntel der Treffer).
- **Nebenbefunde (nicht im Urteil):** größtes t₀ unter den Treffern; Anteil mit t₀ = 8; (G); Abhängigkeit von α (α = 0 gegen α > 0); Klasse B mit K = (4,+).

## Urteil, vorab festgelegt
- **trägt:** K1, K2 und K3 erfüllt (mit Kern-Anteil aus beiden Spalten wird die Kopplung des Kerns nötig und die Laufzeit des Originals erreicht).
- **trägt teilweise:** K1 erfüllt und genau eines von K2, K3.
- **widerlegt:** K1 nicht erfüllt, oder K2 und K3 beide nicht erfüllt.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was auch bei „trägt“ nicht folgt: Skala von T gegen C, Anfangsdaten und Zuordnung bleiben gesetzt; Expansion bis t → ∞ bleibt ausgeschlossen; OP5 offen; kein Wert für Λ.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. OP5 steht nicht auf der Liste; kein Eintrag kann fallen. Erwartet: Zahl gleich.
