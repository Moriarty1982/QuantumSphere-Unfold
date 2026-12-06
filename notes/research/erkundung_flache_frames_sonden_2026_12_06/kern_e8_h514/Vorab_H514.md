# Vorab-Notiz H514 · Verlängert e₈ als übernehmende Kern-Sonde den OP5-Lauf über das Original, und liegt das am Vorzeichenmuster ihrer Kopplung?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 23:10 MEZ, nach H513 die Karte
„e₈ als Kern-Sonde testen (H514)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Skript `k745_kern_e8_h514.py` (Python, nutzt k743), Gegenprobe `k745b_gegenprobe.wl`
(Wolfram). Nummern gegen main und offene PRs geprüft (keine offenen PRs; H514/k745 frei).

## Frage
H513 (nachträglich): In der Klasse B (u₁ = e_A, u₂ = cos θ·e_B + e^{iφ} sin θ·e_K) gibt die Kern-Sonde K = (4,+) = e₈ unter M = i·T/√15 135 Treffer (0,69 %) mit Median t₀ = 2,41,
die Kern-Sonde K = (0,+) = e₀ nur 77 Treffer mit Median 1,91 (Original 1,947). Ist der Effekt mit neuen Ziehungen stabil, braucht er die Kopplung des Kerns, und woher kommt er?

## Vorwissen geprüft
- H512 (k743), H513 (k744): Aufbau, Zahlen oben (gesehen, Saat 512).
- Aufbau (gesehen, keine Rechnung): Die Kern-Zeilen von T im Sonden-Raum haben verschiedene Vorzeichenmuster. Zeile e₀: −1 zu allen 15 übrigen Sonden (gleichförmig).
  Zeile e₈: T_{8j} = τ_j für die 14 Sonden mit τ ≠ 0 (+1 zur oberen, −1 zur unteren Hälfte) und +1 zu e₀. e₈ koppelt also im Muster von C.
- Punkt 40: exp(πG) = L(e₈); Punkt 41: L(e₈) antivertauscht mit C. Gesamtbild: OP5. Zurückgestellte Ideen: I3-Auslöser (genannt).

## Aufbau
Wie H512/H513 (Sonden-Raum, C = diag(τ)/4, i u' = [M + C/t³] u, t = ½ … 8, Kriterien J, H, ä/a > 0 bei t = ½, t₀ = erste Nullstelle von J).
Neue Ziehungen, Saat 514: 49 Paare × 400, θ gleichverteilt in (0, π/2), φ in [0, 2π).
- **M-Varianten:** (T) = i·T/√15; (T₀) = Kern entkoppelt; (T_S) = T mit getauschten Mustern der Kern-Zeilen: Zeile/Spalte von e₀ erhält das Muster τ_j, Zeile/Spalte von e₈ das
  gleichförmige Muster −1 (Eintrag e₀–e₈ unverändert, Antisymmetrie erhalten); (T_S) ist keine Vierteldrehung mehr (wird ausgegeben).
- Für jede Variante Klasse B mit K = e₀ und K = e₈.

## Hypothesen und Kriterien
- **K1 (Stabilität, nicht blind in der Richtung, neue Ziehungen):** Unter (T) mit K = e₈: Anteil ≥ 0,5 % **und** Median t₀ ≥ 2,2 **und** Median t₀(e₈) ≥ 1,1·Median t₀(e₀).
- **K2 (Kopplung nötig, blind für Saat 514):** Unter (T₀) mit K = e₈ höchstens ein Zehntel der Treffer von (T).
- **K3 (Grund = Muster der Kern-Zeile, blind):** Unter (T_S) wandert der Effekt mit dem Muster: Median t₀ mit K = e₀ ≥ 2,2 **und** Median t₀ mit K = e₈ < 2,0 (je mindestens 20 Treffer;
  sonst gilt K3 als nicht entscheidbar und damit nicht erfüllt).
- **Nebenbefunde (nicht im Urteil):** Anteile je Variante; Gesamtnorm des Kern-Anteils über die Zeit; Verhalten unter dem Takt L(e₈) (Bild der e₀-Läufe).

## Urteil, vorab festgelegt
- **trägt:** K1, K2 und K3 erfüllt (stabiler Effekt, braucht die Kopplung, und der Grund ist das τ-Muster der e₈-Zeile).
- **trägt teilweise:** K1 erfüllt und genau eines von K2, K3.
- **widerlegt:** K1 nicht erfüllt, oder K2 und K3 beide nicht erfüllt.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was auch bei „trägt“ nicht folgt: Skala von T gegen C, Anfangsdaten und Zuordnung bleiben gesetzt; Expansion bis t → ∞ bleibt ausgeschlossen; OP5 offen; kein Wert für Λ.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
