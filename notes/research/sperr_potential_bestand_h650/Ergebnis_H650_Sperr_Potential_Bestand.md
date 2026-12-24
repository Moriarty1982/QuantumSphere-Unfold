---
test: H650
blind: partial
not_blind: [Kriterium a (Handrechnung vor der Vorab-Notiz), die Sperre selbst (Bemerkung 4 aus H648), die angesagten Kanäle „alle“, {1}, spurfrei und {C} in c, die Erwartung des Urteils]
---
# Ergebnis H650 (k925): Der Heisenberg-Kompensator des Bestands gibt die Sperre ohne Kanalwahl, aber der Bestand koppelt ihn nicht an den OP5-Lauf

**Stand:** 24.12.2026. Vorab-Notiz `Vorab_H650_Sperr_Potential_Bestand.md` (Commit e25ffc8, vor jeder Rechnung, unverändert).
Rechnung `k925_sperr_potential.py` → `k925_out.txt`, `k925_daten.json`; Gegenprobe `k925b_gegenprobe.wl` → `k925b_out.txt`;
Wertevergleich `vergleich.json`; Bild `k925_bild.png`. Wahl des Autors vom 24.12.2026. Hypothese, Kriterien und Urteil:
Claude Fable 5.2; Rechnung, Gegenprobe und Bestandssuche: kleinere Modelle (Sonnet, Haiku).

## Urteil

**Trägt teilweise nach Wortlaut der Vorab-Regel (a und c erfüllt, b nicht entschieden, d nicht erfüllt).** In der Sache:
Die Sperre folgt aus der Bestandsform des Kompensators (Herleitung und Satz), der Bestand stellt den Kompensator aber
nicht in die OP5-Sonden-Wirkung. Kein Mensch hat geprüft.

| Teil | Befund | Entscheidung |
|---|---|---|
| a | H = Λ − γρ/(2λ_H a³), ρ = u u†; Tr ρ² = Tr(u†u)² erhalten; g = ρ_vac/X⁰ + 1/(κX⁰³) + γ²(tr u†u)² X⁰/(8λ_H J²); Zusatz in der Sondengleichung γΛ plus Vielfaches der Eins. SymPy 19 PASS, 0 FAIL; Wolfram Rest 0. Vorfaktor und Vorzeichen wie in der Handrechnung | erfüllt (nicht blind) |
| b | Saat 650, 137 Starts. Keine Verletzung der Schranke \|1/J − 1/J₀\| ≤ 24/\|c\| an irgendeinem gerechneten Punkt. Mit dem exakten Integrator erreichen t = 32 aber nur 15,3 % (c = 1), 51,8 % (0,1), 80,3 % (0,01), 12,4 % (−1) der Läufe; die Schwelle war 90 %. Kontrolle c = 0: J < 10⁻⁸ in 137 von 137 (Median t = 2,43) | **nicht entschieden** |
| c | Volle Bestandsform (alle hermiteschen Matrizen): ‖P ρ‖² = Tr ρ² ist erhalten, Sperre ohne Kanalwahl. Angesagt und eingetreten: {1} und spurfrei Sperre, {C} keine (0 von 137). Blind: {1, C} Sperre (137 von 137), {M} und {C, M} keine (0 von 137) | erfüllt |
| d | d1 nein: keine Stelle setzt das M der OP5-Sonden-Wirkung gleich Ω = m·1 + γH oder stellt die Strafe in den OP5-Parent. d2 ja: der Bestand eliminiert H algebraisch (`analysis/HC_Source_Backreaction.md` Z. 91: H★ = Λ − gρ/(2λ_H), E_eff = g Tr(ρΛ) − g² Tr(ρ²)/(4λ_H)) | nicht erfüllt |
| e | Kein Term σ ln σ und keine Entropie der Sondendichte in einer Wirkung des Bestands; die einzigen Fundstellen sind H648 selbst | nicht erfüllt |

**Zu b.** Der Rechner hat für die nicht fertigen Läufe eine adiabatische Näherung („A“) benutzt und damit 137 von 137
gemeldet. Diese Näherung stand nicht in der Vorab-Notiz, und bei großem c ist J in ihr praktisch eingefroren; sie ist
keine unabhängige Prüfung. Gewertet ist deshalb nur der exakte Integrator: keine Verletzung, aber die 90 % sind nicht
erreicht. Die Läufe sind steif, weil die Kopplung c·t/J² bei J ≈ 3·10⁻³ sehr groß ist (Zeitgrenze 30 s je Lauf). Die
Aussage „J erreicht nie null“ ruht auf dem Satz (Bemerkung 4 in `Beweis_H648.md`), nicht auf diesen Läufen.

## Was herauskam

1. **Erhaltene Reinheit ersetzt die Kanalwahl.** In H387 hing die Wirkung des ausintegrierten Kompensators am Kanal. Auf
   dem OP5-Zweig ist die Quelle eine Dichtematrix ρ = u u† mit u†u = s·1₂, und die volle Matrixform gibt Tr ρ². Das ist
   unter der unitären Sondenentwicklung konstant, gleich (tr u†u)²/2. Die Quartik hängt dann nur noch über a⁻⁶ = t²/J²
   am Lauf, und die Kopplung bekommt den Zusatz c·t/J² mit c = γ²(tr u†u)²/(8λ_H). Die in H648 „einfachste Form“ Q = 1
   ist also keine Wahl, sondern das, was die volle Form liefert.
2. **Kanäle.** ‖P_𝒞 ρ‖² ist für „alle“, {1} und „spurfrei“ konstant (Anteile ½, 1/n, ½ − 1/n von (tr u†u)²; n = 3
   im Bestandsbeispiel, n = 16 im Lauf). {C} gibt J²/Tr C², also einen in t linearen Zusatz ohne J (keine Sperre, wie
   H648). {M} und {C, M} geben Zusätze mit ⟨M⟩²/J² und einen nichtlinearen Term an M; J erreicht dort in endlicher Zeit
   null und die Gleichung endet (Median t = 10,6 bzw. 4,7). {1, C} sperrt, weil der Anteil {1} das t/J² trägt.
3. **Sperre ohne Expansion (angesagt).** In der Ablesung a³ = J/t ist a(32) < a(t₀) in allen Läufen mit c ≠ 0, Exponent
   −0,3333 im Median, a(32)/a(t₀) ≈ 0,25. J bleibt fast konstant (min J/J₀ ≥ 0,992).
4. **Bestand.** Am nächsten kommen: `analysis/OP5_Common_Operator_Representation.md` Z. 44–49 (zitiert v470:
   Ω = m₀ + αPMP + βg_Y T + γH_C mit H_C = ρ[M,P]†[M,P] + σR†R; dort ist H_C eine feste Funktion von M und P, kein
   eigenes Feld mit Strafe) und `analysis/HC_Real_Probe_Current_Closure.md` Z. 56–72 (Ω = mI + γH mit Strafe, ausdrücklich
   als alternative Testwirkung). Keine dieser Stellen ist der Einstein–Cartan-Parent der OP5-Sonde. Für λ_H steht
   überall „> 0“ als Annahme; Zahlenwerte (0,3; 0,5; γ = 0,2; 0,4) sind Beispiele.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (zwei Werkzeuge):** die Formeln in a, die Kanalformeln, die Erhaltung von Tr ρ². Mit Bemerkung 4 aus H648
  (dort bewiesen, zwei Gegenleser als Modell-Instanzen): 1/J beschränkt für alle Zeiten, für beide Vorzeichen von λ_H.
- **Gesetzt:** dass die OP5-Massenmatrix die Bestandsform M + γH hat; H ohne Kinetik; Λ konstant; γ und λ_H; die Ablesung.
- **Schon im Bestand (bei der Vorwissen-Prüfung übersehen):** die algebraische Elimination mit Tr ρ² steht in
  `HC_Source_Backreaction.md`. Neu ist nur die Verbindung zum OP5-Zweig (erhaltene Reinheit, Gewicht a³, Kopplung g).
- **Nachträglich (nicht in der Vorab-Notiz):** die Schranke für {1, C} (|1/J − 1/J₀| ≤ 196,6 bei c = 1, von Hand, numerisch
  höchstens 2,53); der Befund, dass J in {M} und {C, M} in endlicher Zeit null erreicht (Schwellenzeiten für 10⁻⁶, 10⁻⁸,
  10⁻¹⁰ laufen zusammen); die Näherung A.
- **Präzisierung zur Vorab-Notiz:** die Faktoren ½, ⅓, ⅙ gelten für n = 3; der Lauf hat n = 16 (½, 1/16, 7/16).

## Folgen

- Die Sperre aus H648 Bemerkung 4 hat einen Kandidaten mit Bestandsform, aber ohne Bestandsstelle für die Kopplung. Die
  Rückwirkung bleibt gesetzt; statt „Ansatz a³ = λJ/t“ kann sie als „Kompensator mit Strafe im OP5-Parent“ gesetzt
  werden. Das wäre eine andere Gleichung als die von H645 bis H647 (dort g = t/(λJ), hier 1/t³ + c·t/J²).
- Diese Sperre gibt keine Expansion. Für OP5 (Zeitpfeil mit Expansion, Wert von Λ) trägt sie nichts bei.
- Kandidat L (logarithmisches Potential) hat keinen Träger im Bestand.

## Kontrollen und Grenzen

- Wolfram: 45 von 45 Wertepaaren gleich (relativ ≤ 1,5·10⁻¹⁰), 5 Starts mit dem größten J₀, c ∈ {1, 0,1, −1}, t = 0,6, 1, 2.
  Maschinengenauigkeit statt hoher Arbeitsgenauigkeit; die Ausgaben sind von Hand übertragen; der zweite Block lief in
  Stücken. Ein erster Lauf des symbolischen Blocks hatte einen Fehler in der Gegenprobe selbst (im Kopf von `k925b_out.txt` vermerkt).
- Exakter Integrator: Normdrift ≤ 8,4·10⁻⁶; rtol 10⁻¹¹ gegen 10⁻⁹ an 10 Läufen: 4·10⁻⁷ (c = 0,01) und 8·10⁻⁵ (c = 1).
  Näherung A gegen exakt, wo beide fertig: bis 2,45·10⁻² relativ.
- Abweichungen vom Auftrag: Zeitgrenze 30 s je Lauf statt der vorgeschlagenen 120 s; eigener C-Code; Näherung A.
- Zusatz Λ zufällig positiv semidefinit, c = 1: keine Verletzung, exakt fertig 22 von 137.
- d und e ruhen auf einer Suche; nicht gelesen wurden die meisten `analysis/HC_Cartan_*`-Dateien und die meisten
  `analysis/OP5_*`-Notizen (nur Stichwortsuche).
- Der Krümmungsterm κ² n_ν D_μ X^{μν} der H-Gleichung ist hier weggelassen (H ohne Kinetik, gesetzt). Mit Kinetik ist nichts gerechnet.
- Mangel der Vorab-Notiz: Kriterium b verlangte 90 % fertige Läufe, ohne die Steifheit zu bedenken (dieselbe Lehre wie in
  H645: Schwellen für die Rechenzeit prüfen eine Aussage nicht). Künftig in einer Variablen rechnen, in der die schnelle
  Phase herausfällt, und die Rechenzeit vorab an drei Starts messen.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰, Konvention F nicht berührt, nichts übersetzt. SymPy und Wolfram für
die Variation, Python mit C-Integrator für die Läufe, Wolfram für Wertepaare. Qiskit nicht nötig.

## Seed-Liste und Status
**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen)**; kein Eintrag berührt. Register v5.16.0 unverändert. Kein Wert für Λ.
OP1 bis OP5 offen.

## Nachtrag vom 24.12.2026 (Präzisierung, Urteil unverändert)
Die Zählungen „137 von 137“ in c (volle Form, {1}, spurfrei, {1, C}) und in „Sperre ohne Expansion“ (a(32) < a(t₀),
min J/J₀ ≥ 0,992) enthalten für die nicht fertigen Läufe die Näherung A. Mit dem exakten Integrator allein erreichen
t = 32 bei c = 1: volle Form 21, {1} 70, spurfrei 25, {1, C} 69 von 137; in keinem dieser Läufe und an keinem gerechneten
Punkt der übrigen fällt J unter 10⁻⁸. Die Befunde ohne Sperre ({C}, {M}, {C, M}) ruhen allein auf dem exakten Integrator.
Kriterium c bleibt erfüllt, weil es an der erhaltenen Größe Tr ρ² (Teil a) und am Satz hängt, nicht an den Zählungen; für
{1, C} gibt es nur die nachträgliche Handschranke. Die QAM-Akte wird nach diesem Nachtrag neu erzeugt.
