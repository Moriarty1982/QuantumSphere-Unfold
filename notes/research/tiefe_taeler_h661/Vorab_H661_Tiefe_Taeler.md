# Vorab-Notiz H661 (k936): Wie tief werden die Täler von J im Sonden-Lauf mit Kompensator-Kinetik?

**25.12.2026, vor jeder Rechnung und vor dem Gegenlesen festgeschrieben.** Wahl des Autors vom 25.12.2026 (Karte „OP5:
Tiefe der Täler vorhersagen“). Hypothese, Satz, Kriterien und Urteil: Claude Fable 5.2. Gegenleser: zwei unabhängige
Modell-Instanzen. Rechnung: kleineres Modell mit Python und Wolfram. Geplante Runde v5-r176.

## Frage
H654 gab eine untere Schranke für J, die an den Minima um viele Größenordnungen zu grob ist (log₁₀ Schranke/J im Median
−86, −28, −300 für s = −1, 0, +1), weil sie den Faktor exp(−∫β/q) trägt. Gibt es eine Schranke ohne diesen Faktor, und
sagt das Potenzgesetz J_min ∝ p^{2/q} die Tiefe eines Tals voraus?

## Aufbau
System (S), 𝓗, K, V, E_u, σ, p, h, N², q = 1 + 2s/3 wie in `../sperre_kinetik_satz_h654/Beweis_H654.md`.

## Hypothese (Handrechnung, vor jedem Werkzeug)
**Satz 8 (Schranke aus der Bilanz, im Nachhinein auswertbar).** Sei q > 0 und die Lösung existiere auf [t_a, t] mit
J > 0. Mit E*(t) := K(t_a) + V(t_a) + J(t_a)/(κt_a³) + 2N²(‖M‖ + |γ| max_{[t_a, t]} h) gilt
  K(t) ≤ E*(t)·(t/t_a)^q, also J(t) ≥ t_a·[p(t)²/(2μE*(t))]^{1/q}.
Beweis (Skizze): K ≤ 𝓗 − E_u; 𝓗(t) ≤ 𝓗(t_a) + ∫ qK/s ds (Satz 1, J > 0, V ≥ 0); |E_u| ≤ N²(‖M‖ + |γ|h); Grönwall mit der
nicht fallenden Funktion E*.
Die Schranke braucht den Verlauf von h, aber nicht ∫ dt/p.

**Aussage P (Potenzgesetz, was davon schon gesehen ist: siehe „nicht blind“).** An einem Minimum von J, das die Sperre
erzeugt, ist der Wert K_m = p_m²/(2μσ_m^q) von der Größenordnung der verfügbaren Energie (höchstens 2N²(‖M‖ + |γ|h)
plus dem Wert beim Eintritt) und hängt nur schwach davon ab, wie klein p_m ist. Daraus folgt
σ_m = (p_m²/(2μK_m))^{1/q} ∝ p_m^{2/q}: Exponent 6, 2, 1,2 für s = −1, 0, +1.
Begründung (Skizze, kein Satz): während des kurzen Ereignisses ist p fast fest und E_u + K fast erhalten; K wächst nur
auf Kosten von E_u, und E_u ist beschränkt.

**Nicht blind:** Die Gegenleser von H654 und H659 haben an gestörten Ausnahmelösungen schon die Exponenten 5,98, 2,01,
1,13 (H654) und 2,00, 1,20 (H659; q = 1/3 dort nicht aufgelöst) gesehen. Der Exponent ist also für q = 1 und 5/3 nicht
blind, für q = 1/3 halb blind. **Blind** sind: Satz 8 in den Läufen, der Wert K_m und seine Schwankung, die Güte der
neuen Schranke an den Minima gewöhnlicher Läufe.

## Kriterien
- **a (Satz 8, Beweis).** Zwei Gegenleser prüfen `Beweis_H661.md`. Erfüllt, wenn keiner einen Fehler findet, der die
  Aussage ändert.
- **b (Satz 8 in den Läufen, blind).** Saat 650, 137 Starts, (λ_H, μ) = (½, 1), s = −1, 0, +1, Integrator, Toleranz
  (rtol 10⁻⁹), Gitter und Zeitgrenze wie k929 Teil c, t_a = t₀ = ½ (dort P = 0, K = 0). An allen Gitterpunkten:
  K(t) ≤ E*(t)(t/t₀)^q mit laufendem Maximum von h (Spielraum relativ 10⁻⁶).
  **Erfüllt**, wenn keine Verletzung auftritt. **Nicht erfüllt**, wenn eine Verletzung bei rtol 10⁻¹¹ bleibt.
  **Nicht entschieden**, wenn Verletzungen bei rtol 10⁻¹¹ verschwinden oder der Lauf dort nicht rechenbar ist.
  Bericht ohne Wertung: an allen inneren Minima von J das Verhältnis ρ_m = [t₀(p_m²/(2μE*))^{1/q}]/J_m als log₁₀ (Median,
  Quartile, Maximum) je s, daneben die alte Zahl aus k929; der Quotient K_m/(E*(t_m/t₀)^q) (wie viel der Schranke
  ausgeschöpft wird); Anteil der Minima mit log₁₀ρ_m ≥ −3.
  Erwartung ohne Wertung: die neue Schranke liegt im Median um mehr als 20 Größenordnungen näher an J als die alte; an
  den meisten Minima gewöhnlicher Läufe bleibt sie dennoch grob, weil diese Minima nicht von der Sperre erzeugt sind.
- **c (Potenzgesetz an gestörten Ausnahmelösungen).** Daten: Lesart n3 aus k929 Teil d (Saat 654), je drei Datensätze
  für q = 1/3, 1, 5/3; T = 1, λ_H = ½, μ = 1, γ = 1, κ = 1. Grundlösung: regularisiertes System (R) mit Taylor-Start bei
  ε = 10⁻⁷ (Code aus k934) bis x₀ = −0,6 (q = 1/3), −0,3 (q = 1), −0,05 (q = 5/3). Dort Umrechnung in (u, H, P) und
  Störung P → P + δQ, Q hermitesch, zufällig (Saat 661), senkrecht zu P(x₀) im Spur-Skalarprodukt, ‖Q‖_F = 1.
  Sechs Werte δ, logarithmisch gleichmäßig: 0,2 bis 0,03 (q = 1/3); 10⁻² bis 10⁻⁵ (q = 1); 3·10⁻⁵ bis 10⁻⁷ (q = 5/3).
  (S) vorwärts in t, DOP853, rtol 10⁻¹², bis t = T + 0,2 oder Zeitgrenze 300 s. Ausgewertet wird das erste innere
  Minimum von J nach dem Start: J_m, t_m, p_m, K_m, dazu das kleinste p im Lauf. Ein Punkt gilt als **aufgelöst**, wenn
  J_m ≥ 10⁻¹¹, das Minimum vor der Zeitgrenze liegt und eine Wiederholung mit rtol 10⁻¹³ J_m auf 1 % bestätigt.
  c1. Steigung der Geraden ln σ_m gegen ln p_m über die aufgelösten Punkte (mindestens vier): innerhalb 10 % von 2/q;
  c2. K_m schwankt über die aufgelösten Punkte um höchstens den Faktor 3 (größter durch kleinsten Wert);
  c3. K_m ≤ E*(t_m)(t_m/t_a)^q mit t_a = Startzeit der Störung (Satz 8 am Ereignis) und K_m ≥ 10⁻³·2N²(‖M‖ + |γ|h(t_m)).
  Je (q, Datensatz): **bestanden**, wenn c1 bis c3 gelten; **nicht aufgelöst**, wenn weniger als vier aufgelöste
  Punkte; **verfehlt** sonst.
  **Erfüllt**, wenn alle neun bestanden sind. **Teilweise**, wenn für q = 1 und q = 5/3 alle sechs bestanden sind und
  bei q = 1/3 keiner verfehlt (nur nicht aufgelöst). **Nicht erfüllt**, wenn ein aufgelöster Fall c1 um mehr als 25 %
  verfehlt oder c3 (obere Schranke) verletzt. **Nicht entschieden** sonst.
- **Wolfram-Gegenprobe:** je q ein Datensatz und zwei δ: (S) mit NDSolve ab dem gestörten Startzustand (Zahlen mit 17
  Stellen übergeben), J_m und p_m (höchstens 64 Paare); Schwelle relativ 10⁻⁴; ein FAIL bleibt stehen.

## Urteil
- **trägt:** a, b und c erfüllt.
- **trägt teilweise:** a und b erfüllt und c teilweise; oder a und c erfüllt und b nicht entschieden.
- **widerlegt:** ein Gegenleser findet einen Fehler, der Satz 8 zu Fall bringt; oder b nicht erfüllt; oder c nicht
  erfüllt. Ein rein numerischer Fehlschlag (nicht aufgelöst, Zeitgrenze, nicht entschieden) führt **nicht** zu
  „widerlegt“.
- **nicht entschieden:** sonst.

**Erwartung:** trägt teilweise oder trägt. Unsicher ist q = 1/3 (J_m ∝ δ⁶ fällt schnell unter die Auflösung) und die
Schwelle Faktor 3 in c2 (geschätzt).

## Was auch bei „trägt“ gesetzt oder offen bliebe
Satz 8 ist eine Schranke im Nachhinein (sie braucht max h aus dem Lauf), keine Vorhersage aus den Startwerten. Aussage P
ist numerisch, kein Satz. Gesetzt wie zuvor: M → M + γH, γ, λ_H, μ, Λ, s, isotrope Reduktion, a³ = J/t. Offen wie nach
H659 (Ausnahmefamilien, Maß, unbeschränktes H). Keine Expansion, kein Wert für Λ. OP5 bleibt offen.

## Seed-Liste
Kein Eintrag kann durch diesen Test fallen.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; nichts übersetzt. Python (Code aus k929 und k934), Wolfram;
Qiskit nicht nötig.

## Vorwissen geprüft
- H654 (Sätze 1 bis 4, Schranke (2b), Zahlen der Grobheit), H659 (Sätze 5 bis 7, Proben der Gegenleser zum Exponenten).
- H652, H653: Läufe und min Tr P² an den Minima (dort ohne Gesetz).
- H646: Energie-Identität für g = f/(λJ) ohne Kompensator (andere Kopplung).
- Bestandssuche aus H654: keine Stelle mit Schranke oder Potenzgesetz für den Kompensator mit Kinetik.
- Nummern H661, k936, v5-r176 gegen origin/main und die offenen Zweige geprüft: frei (nur als „nächste frei“ genannt).
