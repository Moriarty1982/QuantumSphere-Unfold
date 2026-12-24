---
test: H648
blind: partial
not_blind: [Teil a (Handrechnung vor der Vorab-Notiz), Teil b (analytisch), c1 für W(w) (Handrechnung), Beweisidee zu c2, Erwartung des Urteils]
---
# Ergebnis H648: Die deklarierte Wirkung enthält ihre Rückwirkung schon, und die Sondengleichung bleibt linear; der Ansatz a³ = λJ/t folgt nicht aus dem Bestand

**24.12.2026. Vorab-Notiz `Vorab_H648_Grund_Rueckwirkung.md` (Commit 6053915, vor der Rechnung). Skript `k923_grund_rueckwirkung.py`, Ausgabe `k923_out.txt`, Daten
`k923_daten.json`; Gegenprobe `k923b_gegenprobe.wl`, Ausgabe `k923b_out.txt`; Wertevergleich `vergleich.json`; Beweis `Beweis_H648.md`; Bild `k923_bild.png`.
Urteil: trägt teilweise nach Wortlaut der Vorab-Regel (a erfüllt, b nicht, c1 nicht, c2 erfüllt, d nicht). In der Sache: die Rückwirkung aus Punkt 84 hat keinen
Grund im Bestand. Kein Mensch hat Herleitung oder Beweis geprüft.**

## Kriterien
| Teil | Befund | Entscheidung |
|---|---|---|
| a | Ohne N = 1, X⁰ = t einzusetzen: i u̇ = N[M + gC]u, g = ρ_vac/X⁰ + 1/(κX⁰³), Ẋ⁰ = N, b₀ = a/X⁰, a³ = J/X⁰; q, r, f wie im Bestand; System geschlossen. SymPy 41 PASS, 0 FAIL; Wolfram Rest 0 | erfüllt (nicht blind) |
| b | Übereinstimmung von 1/(κt³) mit t/(λJ) auf einem Intervall verlangt J = κt⁴/λ überall, Widerspruch zu \|J\| ≤ ½ (Beweis, Folgerung 2) | nicht erfüllt (nicht blind) |
| c1 | W(w): g_w = (1/w)(J/X⁰)^{(1−w)/w}(ρ_vac/X⁰ + 1/(κX⁰³)); J-Exponent 1/w − 1 ist nie −1. Z, R, K geben die Form const·X⁰/J ebenfalls nicht | nicht erfüllt |
| c2 | W(w) mit w < 0: J erreicht nie null und a → ∞ (Satz 2, zwei Gegenleser ohne Fehler). Identität und Schranken: W(−1) 1,39·10⁹ Punkte, W(−½) 7,1·10⁸ Punkte, 0 Verletzungen | erfüllt |
| d | Keine Bestandsstelle trägt w ≠ 1: im OP5-Zweig steht nur u = a^{3/2}Ψ (`OP5_Triadic_Sonde_Field_Equation.md`); Suche nach Dichtegewicht in `analysis/OP5_*` und im Companion ohne weiteren Fund | nicht erfüllt |

## Was herauskam
1. **Der Bestand ist schon selbstkonsistent.** Die Kopplung 1/(κt³) der Sondengleichung ist 1/(κX⁰³), und X⁰ ist durch den Zwang e⁰ = dX⁰ die Eigenzeit. Der
   Skalenfaktor kommt in der Sondengleichung nicht vor; a³ = J/t liest a nur ab. Das gilt für jede Wahl des Lapse (N ≠ 0). Der Ansatz aus Punkt 84 ersetzt t³ durch
   λa³. Das ist auf der Zwangsfläche keine Identität (es verlangte J ∝ t⁴) und damit eine andere Gleichung als die der deklarierten Wirkung. Im linearen Lauf ist
   J(t)/J(t₀) geteilt durch (t/t₀)⁴ im Median 0,62 / 0,16 / 0,006 bei t = 0,6 / 1 / 2 (Saat 648, 146 Starts).
2. **Rückwärtssuche in der Familie.** Trägt der Selektor ein zusätzliches Dichtegewicht (X⁰ = a^{−3w}J), wird die Kopplung von J abhängig, mit der Potenz 1/w − 1.
   Für w > 0 gibt es keine Sperre in den Läufen (W(2), W(½): J fällt in 146 von 146 unter 10⁻⁸, Median t = 1,96 und 2,33; W(1): 146 von 146, Median 2,41) und die
   Ablesung gibt a → 0. Für w < 0 ist die Potenz kleiner als −1: J erreicht nie null (Satz), und die Ablesung a^{3|w|} = t/J ≥ 2t wächst unbeschränkt. W(−1): 125 von
   146 Läufen bis t = 32 (21 nicht fertig), a(32)/a(t₀) = 4,00 im Median, Exponent 0,333. W(−½): E = m + J^{−2} ist erhalten (Drift ≤ 9,3·10⁻¹⁰); kein Lauf der Saat
   wurde in der Zeitgrenze fertig (146 nicht fertig, Median der erreichten Zeit 0,515), die 20 Kontrollstarts mit großem J₀ geben Exponent 0,667.
3. **Nur zeitlicher Zwang (Z):** g = [ρ_vac + (2ä/a + H²)/κ]/t, nach g aufgelöst mit Nenner J t²(3κJt − 2B). 143 von 146 Läufen enden an der Singularität des
   Nenners (Median t = 0,68), 3 fallen unter 10⁻⁸. Kein brauchbarer Lauf.
4. **Nur räumlicher Zwang (R):** X⁰ ist nicht mehr an t gebunden; mit ρ_vac ≥ 0 und Sondenenergie ≥ 0 gibt es keine Lösung.

## Vorhersagen der Vorab-Notiz
- Erwartetes Urteil „trägt teilweise nach Wortlaut“: eingetreten. c3: W(1) alle, W(½) ≥ 90 %, W(2) ≥ 50 %: alle drei eingetreten (je 146 von 146).
- **Falsch war die Erwartung zu K** (Kompensator-Quartik als Mittelfeld). Vorhergesagt: Q = C gibt einen Beitrag ∝ +J, Q = 1 eine Konstante, keine Sperre. Das
  Werkzeug gibt: Q = C trägt +λ_H X⁰ zur Kopplung bei (weiter linear); Q = 1 gibt g = 1/(κt³) − λ_H (tr u†u)² t/J². Das ist eine Rückwirkung mit Sperre bei w = 1
  (Beweis, Bemerkung 4, nachträglich): 1/J bleibt für alle Zeiten beschränkt. Die Ablesung bleibt a³ = J/t, also a → 0 (20 Kontrollstarts, λ_H = 1: kleinstes J
  0,296, Exponent −0,333). c2 erfüllt das nicht, weil die Expansion fehlt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge, zwei Gegenleser):** Satz 1 mit Folgerungen (auf dem reduzierten Zweig des Bestands: flach, homogen, oberer γ⁰-Eigenraum,
  u†u ∝ 1₂); die Formeln für g in W(w), Z, R, K; Satz 2 für w < 0.
- **Gesetzt:** die Familie selbst. Das Dichtegewicht w, „Gewicht nur an a³, nicht am Lapse“, die Quartik mit Q = 1 und λ_H. Für w ≠ 1 ist nur die reduzierte
  Wirkung abgewandelt; sie ist nicht kovariant (Umskalierung von x), ein kovarianter Parent ist nicht angegeben. Der Wachstumsexponent 1/(3|w|) und sogar a → ∞
  selbst sind durch das Vorzeichen von w gesetzt (sie folgen aus der Ablesung mit 0 < J ≤ ½; die Kopplung trägt nur die Sperre bei). Keine Vorhersage.
- **Nachträglich (nicht Teil der Vorab-Notiz):** Bemerkung 4 (Sperre durch die Quartik mit Q = 1). P8 im Beweis: ein Zusatzpotential
  V = −X⁰ σ ln σ/(λ tr u†u) − 1/(κX⁰²) mit σ = tr Ψ†Ψ erzeugt bei w = 1 genau g = X⁰/(λJ), den Ansatz aus Punkt 84. Es ist rückwärts konstruiert und steht nicht im
  Bestand; die allgemeine Formel dahinter hat ein Gegenleser von Hand hergeleitet, im Werkzeug ist nur die Algebra geprüft. Also: „c1 nicht erfüllt“ gilt für die
  vorab festgelegte Familie, nicht für alle denkbaren Wirkungen.
- **Präzisierung zur Vorab-Notiz:** Dort steht, die Ablesung werde „in die Kopplung C/a³ eingesetzt“. Der Bestand hat C/(κt³), nie C/a³; genau der Tausch von t³
  gegen λa³ ist die Setzung.

## Folgen für H645 bis H647
Die drei Sätze bleiben richtig als Sätze über die Gleichung i u′ = [M₀ + C·f/(λJ)]u. Sie sind Aussagen über eine gesetzte Gleichung, die nicht die der deklarierten
Wirkung ist. Für die deklarierte Wirkung gilt weiter der Stand von vor Punkt 84: der Lauf ist linear, J erreicht null (hier 146 von 146, Median t = 2,41), ohne Takt
oder Wahlregel hält der Pfeil nicht. Keine Berichtigung nötig; die Notizen zu H645 bis H647 nennen die Rückwirkung durchweg „gesetzt“.

## Kontrollen und Grenzen
- Normdrift ≤ 7·10⁻¹⁰; rtol 10⁻¹¹ gegen 10⁻⁹ auf 10 Läufen je Mitglied: gleiches Ende 10 von 10; |u†Cu − J| relativ ≤ 8·10⁻⁹.
- **Wolfram:** symbolisch E1 bis E5 mit Rest 0, E6 ohne Lösung. Wertepaare: 110 von 112 gleich, **2 FAIL** (`S1_w2_m06` relativ 4,9·10⁻⁴, `S2_w2_m06` 2·10⁻⁵). Die
  FAILs bleiben stehen. Nachträgliche Kontrolle (nicht in `vergleich.json`): mit Integrationsende genau bei t = 0,6 stimmen beide Werte auf 10 Stellen; die
  Abweichung kam aus der Interpolation von NDSolve. Nicht in Wolfram geprüft: W(−1) und W(−½) an den Saat-Starts (zu steif, nur an Kontrollstarts), alles jenseits
  t = 1, die Zählungen, die Konsistenz bei Z.
- **Toleranz der Identität (I):** relativ 10⁻⁶ bezogen auf max(|Φ|, |Φ₀|); die Bezugsgröße stand nicht in der Vorab-Notiz und wurde im Skript festgelegt (Mangel
  der Vorab-Notiz). Absolut über 10⁻⁶: 0 Punkte. Im strengeren Maß (bezogen auf die Größe beider Seiten der Identität) liegen 3700 Punkte bei W(−1) (max 7,5·10⁻³)
  und 485 bei W(−½) (max 2,7·10⁻⁴) über 10⁻⁶; vermutlich Stellen, an denen beide Seiten nahe null sind, nicht einzeln geprüft.
- **W(−½) auf der Saat:** kein Lauf fertig; c2 (ii) ruht dort auf dem Beweis und auf den erreichten Punkten. Die 20 Kontrollstarts sind nicht Teil des Kriteriums.
- **Abweichungen im Verfahren:** Integrator DOP853 in C statt Python, Variable σ für alle Mitglieder; für w < 0 wird Φ − Φ₀ mitintegriert statt ln J; steife Läufe
  wurden nach 20 s abgebrochen, wenn die Hochrechnung über 600 s lag (Kontrolle mit vollen 300 s an sieben Läufen: nicht fertig, keine Verletzung); im Abschnitt
  „Volle 300 s“ von `k923_out.txt` steht bei fünf Läufen fälschlich „nach 20-s-Abbruch“, der Nachtrag am Dateiende stellt das richtig; Gesamtlaufzeit 70 Minuten.
- `k923b_out.txt` ist aus den Antworten des Wolfram-Werkzeugs von Hand übertragen (Warnungen und zwei unbrauchbare erste Zeilen zu E4/E5 weggelassen, im Kopf vermerkt).
- Zwei Gegenleser sind Modell-Instanzen. Die Stichprobe eines Gegenlesers (n = 4, bis t = 16) prüft keine sehr kleinen J₀.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, Konvention F nicht berührt, nichts übersetzt; t ist die Eigenzeit X⁰ der deklarierten Wirkung. SymPy und Wolfram für die
Variationen, Python mit C-Integrator für die Läufe, Wolfram für Wertepaare. Qiskit nicht nötig.

## Seed-Liste und Status
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); kein Eintrag berührt. Register v5.16.0 unverändert. Die Rückwirkung aus Punkt 84 bleibt gesetzt, jetzt mit dem Zusatz:
sie folgt nicht aus der deklarierten Wirkung. Kein Wert für Λ. OP1 bis OP5 offen.
