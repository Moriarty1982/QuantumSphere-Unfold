# Vorab-Notiz H529: Hält das Nullteiler-Wort W_k als Takt J im OP5-Sonden-Lauf länger positiv?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „W_k als Takt im OP5-Lauf (H-Test)“ (16:10 UTC) nach Runde v5-r40. Skript `k761_takt_wk_op5_h529.py`,
Gegenprobe `k761b_gegenprobe.wl` (wird nach dem Hauptlauf mit dessen Ziehung geschrieben). Nummern gegen `origin/main` (8aa44ca) und offene PRs (keine) geprüft:
H528/k760 vergeben (anderer Thread), H529 und k761 frei.

## Anlass
H527 und Punkt 63: Für jedes k = 8–15 ist die Vierteldrehung W_k in der Ebene (e₀, e_k) (e₀ ↦ e_k, e_k ↦ −e₀, sonst fest) ein Wort aus Nullteiler-Vierteldrehungen,
W_k² = H_S. Offen war, ob W_k im OP5-Lauf etwas tut. H526 hat die stetige Drehung exp(θ X_k) als Zusatzterm geprüft (widerlegt, verkürzt). Hier wird W_k als
diskreter Takt eingesetzt, so wie in Punkt 41 L(e₈): zwischen den Takten läuft der Lauf stetig, an jedem Takt springt u ↦ W_k u.

Vorüberlegung (exakt, vor der Rechnung): e₀ hat τ = 0 (Kern), e_k (k ≥ 9) hat τ = −1. Ein Takt ändert J um (|u_k|² − |u₀|²)/4 (Summe über beide Spalten).
Anders als L(e₈) (kehrt J um, Punkt 41) kehrt W_k J nicht um; W_k² = H_S lässt J fest. Ob die Sprünge im Mittel J heben, ist offen.

## Aufbau (wie H514/H526, Klasse B, e₈ als übernehmende Kern-Sonde, Saat 514, Fenster bis t = 8)
- Stetig: i u′ = [i S/√15 + C/t³] u (S Zeitmatrix aus linken Kanten, wie H514). Takt: u ↦ W_k u bei t = ½ + nΔ, n = 1, 2, … (W_k = exp(π/2·X_k), X_k wie H526).
- Taktabstand für das Urteil: **Δ = π/2** (Begründung: (S/√15)² = −1, der stetige Fluss macht in der Zeit π/2 genau eine Vierteldrehung; ein Takt = ein Schritt
  von gleicher Länge). Die OP5-Zeit hat keine Skala (Punkt 41), Δ ist damit gesetzt.
- Treffer wie H514: J, H, ä > 0 bei t = ½ (der erste Takt liegt danach, die Treffer sind also dieselben 122 wie in H514).
- t₀ = erstes t mit J ≤ 0 (stetig zwischen den Takten und direkt nach jedem Takt geprüft), Fensterrand 8.
- k ∈ {9, …, 15}.

## Kriterien (blind)
- **K1 (verlängert):** bei Δ = π/2 ist der Median von t₀ ≥ 3,0 (mindestens ein Viertel über 2,40 aus H514) für mindestens 5 der 7 Werte von k.
- **K2 (Pfeil gehalten):** bei Δ = π/2 bleibt J in mindestens 25 % der Treffer bis zum Fensterrand t = 8 positiv, für mindestens 5 der 7 Werte von k.

## Urteil (Regel)
trägt: K1 und K2. trägt teilweise: genau eines. widerlegt: keines.

## Kontrollen / nicht blind (nicht Teil des Urteils)
- Ohne Takt: H514 wird reproduziert (122 Treffer, Median 2,40).
- W_k orthogonal, W_k e₀ = e_k, W_k² = H_S (diag −1 auf e₀, e_k); Takt mit H_S statt W_k (Doppeltakt) als Vergleich.
- Takt mit L(e₈) (Punkt 41) als Vergleich: kehrt J um, erwartet sofortiges t₀ beim ersten Takt.
- Δ ∈ {π/4, π, 3π/2} und Start mit e₀ statt e₈ als Kern-Sonde werden mit ausgegeben (Abhängigkeit vom gesetzten Δ und von der Kern-Sonde), nicht Teil des Urteils.
- Gegenprobe in Wolfram: W_k exakt; ein Treffer bei Δ = π/2 numerisch nachgerechnet (t₀).

## Vorwissen geprüft
Punkt 40/41 (`k_chronotron.py`, `k_op5_kern_takt.py`: Takt L(e₈) kehrt J um, Δ frei), H512–H514 (`kern_dritte_mode_h512/`, `kern_e8_h514/`), H515, H526
(`zeitdrehung_op5_h526/`: stetige Drehung verkürzt), Punkte 57/58 (`omega_fenster/`, `frequenzformel/`: t₀-Stufen ≈ π), H527 und Punkte 60–63 (W_k als Wort).
Ein diskreter Takt mit W_k im Lauf wurde noch nicht gerechnet. `notes/anleitungen/op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“: J beschränkt, Expansion bis
t → ∞ ausgeschlossen, Λ Eingabe; der Test fragt nur nach dem Fenster bis 8.

## Seed-Liste
Kein Eintrag wird gesenkt erwartet; Δ wäre, wenn es trägt, eine gesetzte Größe (Liste würde eher wachsen). Erwartet: gleich (6/1/8).
