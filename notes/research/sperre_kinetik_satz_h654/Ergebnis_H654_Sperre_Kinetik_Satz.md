---
test: H654
blind: partial
not_blind: [Sätze 1 bis 4 als Handrechnung vor jedem Werkzeug, Kriterium a, Richtung der Erwartung zu c und d]
---
# Ergebnis H654: Die Sperre mit Kompensator-Kinetik ist ein bedingter Satz; für alle Starts gilt sie nicht

**25.12.2026.** Vorab `Vorab_H654_Sperre_Kinetik_Satz.md` (Commit b396cfe, vor Rechnung und Gegenlesen). Beweis
`Beweis_H654.md` (Commit fdb3260, danach Abschnitt „Nach dem Gegenlesen“). Rechnung `k929_sperre_kinetik_satz.py` →
`k929_out.txt` (Kennzahlen `k929_daten.json`); Wolfram `k929b_gegenprobe.wl` → `k929b_out.txt`; Bild `k929_bild.py` →
`k929_bild.png`. Werkzeuge: SymPy, Python (DOP853 in C, scipy als Gegenlauf), Wolfram; Qiskit nicht nötig.
Modelle: Hypothese, Sätze, Beweis, Urteil Claude Fable 5.2; Gegenleser zwei Opus-Instanzen; Rechnung Sonnet;
Bestandssuche Haiku. **Kein Mensch hat den Beweis geprüft.**

## Urteil: nicht entschieden nach Wortlaut der Vorab-Regel (a erfüllt; b, c und d nicht nach Wortlaut erfüllt)
In der Sache: Die Sätze 1 bis 4 stehen nach zwei Gegenlesungen ohne Fehler. Die Kriterien c und d scheitern an
Schwellen und Vorgaben der Vorab-Notiz, die ich schlecht gewählt habe (Zahlen unten), nicht an einer gefundenen
Verletzung der Sätze. b scheitert am Wortlaut, weil ein erläuternder Satz der Vorab-Notiz zu stark war.

- **a erfüllt (nicht blind).** Hamilton-Form, N² erhalten, J̇ = j und d𝓗/dt = −3J/(κt⁴) + (qK − V)/t: SymPy 6 von 6 PASS
  (n = 3, m = 2, symbolisches q), Wolfram alle Reste 0 (n = 2, m = 1).
- **b nach Wortlaut nicht erfüllt.** Beide Gegenleser: kein Fehler in den Sätzen 2 und 3 (3a, 3b, 3c) und ihren Beweisen.
  Aber der Schlusssatz zu Satz 3 in der Vorab-Notiz („J kann also nur in einem Augenblick null erreichen, in dem zugleich
  P verschwindet“) ist stärker als bewiesen: gezeigt sind lim inf J = 0, lim inf p = 0 und ∫ dt/p = ∞, womöglich auf
  verschiedenen Zeitfolgen. Für λ_H = 0 oder beschränktes H folgt p → 0; für λ_H > 0 und unbeschränktes H fehlt der Schritt.
  Das ist eine Abschwächung einer Aussage der Vorab-Notiz.
- **c nicht entschieden.** Saat 650, (½, 1), je s 134 von 137 Starts ausgewertet (108, 115, 124 erreichen t₁ nicht),
  fertig bis t = 8: 123 / 95 / 101 für s = −1 / 0 / +1. **Keine Verletzung** von K + V ≤ Φ und von
  Φ(t) ≤ Φ(t₁)exp(∫β) in allen ausgewerteten Läufen. Die Bilanz liegt im Median bei 5,3·10⁻⁶ / 8,4·10⁻⁴ / 1,6·10⁻³
  (Maximum 4,6·10⁻³ / 1,3·10⁻² / 2,0·10⁻²) und verfehlt die Schwelle 10⁻⁶. Nachträglich an 12 Starts mit rtol 10⁻¹²:
  2,1·10⁻¹⁰ / 2,3·10⁻⁷ / 2,0·10⁻⁷. Die Schwelle passte nicht zur vorgeschriebenen Toleranz 10⁻⁹.
- **d nicht erfüllt.** Bestandene Fälle von je 3 (s = −1 / 0 / +1), zwei Lesarten der Daten:

  | | d1 | d2 | d3 |
  |---|---|---|---|
  | n = 3 (M, C des Laufs auf 3 Moden gestaucht) | 3 / 0 / 0 | 3 / 1 / 0 | 2 / 0 / 0 |
  | n = 16 (M, C des Laufs) | 3 / 2 / 0 | 3 / 2 / 0 | 3 / 2 / 0 |

  Für s = −1 ist die Ausnahmelösung in beiden Lesarten belegt (ein Fall d3 knapp verfehlt, nachträglich 1,06·10⁻⁶ gegen
  10⁻⁶). Für s = 0 teilweise. Für s = +1 erreicht kein Fall |x| = 0,6 (sehr steif, J wird sehr klein); belegt ist dort
  nur der Vorzeichenwechsel nahe T. Zwei s = +1-Fälle zeigen für x > 0 ein falsches Vorzeichen von J (vermutlich der
  Startversatz, nicht geprüft).
- **e (Bestand, ohne Wertung).** Keine Stelle mit Hamilton-Form oder Schranke für den Kompensator mit Kinetik; nur die
  Skizzen in H652/H653 („kein Satz“).
- **Wolfram:** 11 von 12 gerechneten Wertepaaren gleich; `s0_J_xm04` FAIL (1,2·10⁻⁶, bleibt stehen; nachträglich mit x als
  Endpunkt 1,9·10⁻¹⁰). Die sechs Paare für s = +1 gibt es nicht; vier Ersatzpaare bei kleinem |x| stimmen (nachträglich).

## Was bewiesen ist (zwei Gegenleser, kein Mensch)
1. **Satz 1.** Das System ist Hamilton-Gleichung zu 𝓗 = E_u + J/(κt³) + K + V mit d𝓗/dt = −3J/(κt⁴) + (qK − V)/t.
2. **Satz 2 (bedingte Sperre), q > 0.** Solange p = ‖P‖_F > 0 ist, gilt
   J(t) ≥ t[p²/(2μΦ(t₁))]^{1/q} exp(−(1/q)∫β), β = q/t + 2|γ|N²/p. Bleibt p ≥ π > 0, ist J durch eine ausdrückliche
   positive Zahl nach unten beschränkt. Für γ = 0 = λ_H und P ≠ 0 gilt die Sperre ohne Bedingung für alle Zeiten.
3. **Satz 3.** Endet eine Lösung in endlicher Zeit, so ist lim inf J = 0, lim inf p = 0 und ∫ dt/p = ∞.
4. **Satz 4 (Ausnahme).** Für s = −1, 0, +1 gibt es zu jedem T, H_T und u_T auf J = 0 mit J̇ ≠ 0 genau eine in
   (t − T)^{1/3} analytische Lösung, auf der J und P im selben Augenblick verschwinden und J das Vorzeichen wechselt
   (Briot–Bouquet; Quelle im Beweis). **Die Sperre ist also kein Satz für alle Starts.**

Die Schwelle q > 0 ist s > −3/2, wie in der Handskizze aus H653.

## Was das für H652/H653 heißt
Die dort gefundene Sperre in allen Läufen passt zum Satz: die Läufe treffen die Ausnahme nicht. Der Satz erklärt aber
die Größe der Minima nicht. Die Schranke (2b) ist um viele Größenordnungen zu grob: log₁₀(Schranke/J) an den Minima im
Median −86 / −28 / −300, bestenfalls −15,6 / −4,1 / −1,7. In allen Läufen wechseln einzelne Komponenten von P das
Vorzeichen; das kleinste p ab t₁ ist 3,5·10⁻³ / 3,5·10⁻³ / 7,5·10⁻⁴, ∫β im Median 51 / 143 / 1849.

## Mängel der Vorab-Notiz und Abweichungen
- **d widersprüchlich:** „n = 3“ und „M und C des Laufs“ (16×16) passen nicht zusammen; der Rechner hat beide Lesarten
  gerechnet.
- **d, Startwert:** Für q = 5/3 ist Y′(0) ≠ 0; der vorgeschriebene Start mit Y₀ bei x = ±ε hat den Fehler O(ε). Beide
  Gegenleser haben das vor dem Ende der Rechnung gemeldet; mit Y₀ + εY′(0) fanden sie in eigenen kleinen Proben für alle
  drei q Ausnahmelösungen (Abweichung von J bei t − T = −10⁻⁶: 9,5·10⁻⁸, 8,0·10⁻⁸, 2,7·10⁻⁷). Diese Proben liegen nicht
  im Repo und zählen nicht für d.
- **d, Reichweite:** |x| = 0,6 war für s = +1 zu weit (Steifheit).
- **c, Bilanzschwelle** 10⁻⁶ passte nicht zu rtol 10⁻⁹.
- **b:** der zu starke Schlusssatz zu Satz 3.
- Abweichungen des Rechners: d mit eigener C-Fassung von DOP853 statt scipy (Gegenlauf scipy, wo erreichbar, ≤ 1,3·10⁻¹¹);
  d3 ohne dichten Ausgang (analytisch und Differenzenquotient); Bilanzintegral in c als zusätzliche Variable; c brauchte
  95 statt 30 Minuten.

## Hergeleitet, gesetzt, nachträglich, offen
- **Hergeleitet (bewiesen, zweifach gegengelesen):** Sätze 1 bis 4.
- **Numerisch gestützt:** Ungleichungen aus Satz 2 in allen Läufen; Ausnahmelösung für s = −1, teilweise s = 0.
- **Nachträglich:** Bilanz bei rtol 10⁻¹²; Proben der Gegenleser (gestörte Ausnahmen: min J ~ p_min^{2/q}; für q ≤ 0
  keine Sperre in den Proben).
- **Gesetzt wie zuvor:** M → M + γH, γ, λ_H, μ, Λ, s, isotrope Reduktion, Ablesung a³ = J/t.
- **Offen:** ob jede Lösung, die J = 0 erreicht, zur Familie aus Satz 4 gehört; ob p → 0 auch für λ_H > 0 folgt; ob die
  Ausnahmemenge das Maß null hat; eine Schranke, die die tatsächlichen Minima erklärt; kleine μ; der Beleg der Ausnahme
  für s = +1 nach einer sauberen Vorab-Regel. Keine Expansion, kein Wert für Λ. **OP5 bleibt offen.**

## Seed-Liste
Unverändert (kein Eintrag betroffen).

## Nachtrag vom 25.12.2026 (Berichtigung einer Angabe zu d)
„Für s = +1 erreicht kein Fall |x| = 0,6“ ist ungenau. Nach `k929_out.txt` erreichen zwei Fälle der Lesart n = 16 den
Punkt x = −0,6, keiner x = +0,6; kein Fall erreicht |x| = 0,6 auf beiden Seiten. Das Urteil ändert sich nicht.
