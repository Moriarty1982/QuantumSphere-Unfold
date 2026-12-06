# Vorab-Notiz H512 · Übernimmt die Kern-Sonde mit der vollen Zeitmatrix die Rolle der dritten OP5-Mode?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 22:49 MEZ, nach den Punkten 39–41
der Erkundung „Frames im flachen Bild“ die Karte „Test mit H-Nummer“ (Kern-Anteil + volle Zeitmatrix als dritte OP5-Mode). Hypothese, Kriterien, Vorwissen und Urteil: Opus.
Skript `k743_kern_dritte_mode_h512.py` (Python, numpy, scipy), Gegenprobe `k743b_gegenprobe.wl` (Wolfram, Anfangsableitungen und ein Lauf).
Nummern gegen main und offene PRs geprüft (keine offenen PRs; H512/k743 nur als „nächste frei“ in `llm/Uebergabe.md`; Zweig `claude/project-thread-co2g5b` alt, ohne H512).

## Frage
Im OP5-Drei-Moden-Lauf (`analysis/OP5_Triadic_Sonde_Field_Equation.md`) sind die Kopplung M = σ_y zwischen den Selektor-Moden (+, −) und die dritte Mode (Nullmode von M und C)
gesetzt. Im Sonden-Bild der Erkundung gibt es eine hergeleitete Kopplung, die volle Zeitmatrix T aus linken Kanten (Punkt 33), und eine Sonde mit τ = 0, die Kern-Sonde.
Kann der Kern die dritte Mode übernehmen, und trägt seine Kopplung an alle Sonden (Marcs Idee „Energieverteilung vom Kern“, Punkt 39) etwas zum Lauf bei?

## Vorwissen geprüft
- `analysis/OP5_Triadic_Sonde_Field_Equation.md`: Zwei Sonden erzwingen X⁰ = 0 (Zwei-Sonden-Ausschluss). Drei Moden mit C = diag(1, −1, 0)/4, M = σ_y ⊕ 0, Anfangsdaten
  u₁ = (2, −1+i, 0)/√6, u₂ = (0, 0, 1): (J, J', J'') = (1/12, 1/3, 1), H = 2/3, ä/a = 4/9. Expansion bis t → ∞ ausgeschlossen (a³t = J beschränkt). M, C, κ, ρ_vac gesetzt.
- Erkundung Punkte 20, 23 (`k_lauf16_out.txt`): Original J > 0 bis t = 1,95, H > 0 bis 0,89, ä > 0 bis 0,51; 16er-System gleich.
- Punkt 22: Nullteiler-Kopplung gibt OP5-Kopien; Nullmoden = Kern von L(z), nicht das Kern-Paar.
- Punkt 38: OP5-Lauf im Sonden-Raum, Fano-Lage dynamisch unsichtbar.
- Punkt 39: T verteilt 47 % der Kern-Anregung gleichmäßig auf 14 Sonden; G hält den Kern zu.
- Punkt 41 (gesehen, daher teilweise nicht blind): Eine Sonde allein läuft mit J_i = τ_i f(t), zwei Sonden (oben + unten) geben J ≡ 0. Mit Kern-Anteil in der Spalte der
  τ = −1-Sonde und reeller Phase (φ = 0): J > 0 bis t = 60, aber H < 0 bei t = ½ (0/49). Die Klasse O unten (Original-Analogon) und komplexe Phasen sind nicht gerechnet.
- H436 (Leck M ↔ T, keine Skala), H301 (Vakuum ohne Ruhesystem).
- Gesamtbild: OP5 (Λ, Expansion). Zurückgestellte Ideen: Auslöser von I3 („jede weitere OP5-Rechnung“) trifft zu; I3 wird dem Autor genannt, nicht umgesetzt.

## Aufbau
Sonden-Raum wie Punkt 41 (Zuordnung aus Punkt 35, Schnitt längs E). C = diag(τ)/4, τ = +1 obere Hälfte (7 Sonden), −1 Sedenion-Seite (7), 0 Kern-Paar (0,+), (4,+).
OP5-Gleichung i u' = [M + C/t³] u, u 16×2, u†u = I, J = tr(u†Cu), a³ = J/t, H = (J'/J − 1/t)/3, ä/a = (J''/J − (J'/J)² + 1/t²)/3 + H², Start t = ½, Lauf bis t = 8.
- **M-Varianten:** (T) M = i·T/√15 (volle Zeitmatrix, Zeilen-Norm 1, wie Punkte 39/41); (T₀) dieselbe mit allen Kopplungen der zwei Kern-Sonden auf null gesetzt
  (Kern = reine Nullmode wie im Original); (G) M = i·G; Skala fest wie angegeben (Nebenrechnung mit Faktor s ∈ {½, 2, 4} nur berichtet, nicht im Urteil).
- **Klasse O (Original-Analogon):** u₁ = cos χ·e_A + e^{iφ} sin χ·e_B (A mit τ = +1, B mit τ = −1), u₂ = e_K (K = (0,+)). χ gleichverteilt in (0, π/4) (dann J > 0), φ in [0, 2π).
  Stichprobe: 49 Paare (A, B) × 400 Ziehungen (χ, φ), Startwerte fest (Zufallssaat 512).
- **Klasse B (Punkt 41, Kontrolle):** u₁ = e_A, u₂ = cos θ·e_B + e^{iφ} sin θ·e_K, θ in (0, π/2), φ in [0, 2π), gleiche Stichprobengröße.
- **Referenz:** das Original (3 Moden) mit seinen Anfangsdaten im selben Integrator: t₀(Orig) = erste Nullstelle von J.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** Original reproduziert (J, J', J'')(½) = (1/12, 1/3, 1) auf < 10⁻¹², t₀(Orig) ≈ 1,95; Zwei-Sonden-Start (χ = 0, u₂ = e_B) gibt |J| < 10⁻¹⁰ auf [½, 8]
  für (T), (T₀), (G); u†u = I auf < 10⁻⁸.
- **K1 (lokal, teilweise nicht blind):** Anteil p_T der Klasse O mit M = (T), bei dem J, H, ä/a bei t = ½ alle > 0 sind. Erfüllt, wenn p_T ≥ 1 %.
  (J > 0 und das Vorzeichen von J' sind analytisch absehbar; ä nicht.)
- **K2 (Dauer, blind):** Für die K1-Treffer mit (T): Median der ersten Nullstelle t₀ von J (Lauf bis 8; ohne Nullstelle zählt 8). Erfüllt, wenn Median t₀ ≥ t₀(Orig).
- **K3 (Beitrag der Kern-Kopplung, blind):** Gleiche Anfangsdaten (alle Ziehungen der Klasse O mit K1 erfüllt unter (T) oder (T₀)), Vergleich (T) gegen (T₀):
  erfüllt, wenn der Median von t₀ unter (T) um mindestens 10 % größer ist als unter (T₀) **oder** p_T ≥ 1,1·p_T₀.
- **Nebenbefunde (nicht im Urteil):** Klasse B für (T), (T₀), (G); (G) in Klasse O; Dauer von H > 0; Skalenfaktor s.

## Urteil, vorab festgelegt
- **trägt:** K1, K2 und K3 erfüllt (der Kern übernimmt die dritte Mode mit hergeleiteter Kopplung, mindestens so lange Zeit wie das Original, und seine Kopplung trägt bei).
- **trägt teilweise:** K1 erfüllt und genau eines von K2, K3.
- **widerlegt:** K1 nicht erfüllt, oder K1 erfüllt, aber K2 und K3 beide nicht.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was auch bei „trägt“ nicht folgt: die Skala von T gegen C (κ, Einheiten) und die Anfangsdaten (χ, φ, Wahl der Sonden) bleiben gesetzt; Expansion bis t → ∞ bleibt ausgeschlossen
(J beschränkt); OP5 bleibt offen; kein Wert für Λ.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. OP5 steht nicht auf der Liste; der Test kann keinen Eintrag senken. Erwartet: Zahl gleich.
