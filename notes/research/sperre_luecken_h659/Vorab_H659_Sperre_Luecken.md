# Vorab-Notiz H659 (k934): Lücken des Satzes zur Sperre mit Kompensator-Kinetik

**25.12.2026, vor jeder Rechnung und vor dem Gegenlesen festgeschrieben.** Wahl des Autors vom 25.12.2026 (Karte „OP5:
Lücken des Satzes schließen“). Hypothese, Sätze, Beweis, Kriterien und Urteil: Claude Fable 5.2. Gegenleser: zwei
unabhängige Modell-Instanzen. Rechnung: kleineres Modell mit Python und Wolfram. Geplante Runde v5-r174 (v5-r173 ist im
parallelen Thread vergeben).

## Frage
H654 ließ zwei Lücken: (1) die Ausnahmelösung (J und P verschwinden zugleich) ist für s = +1 nicht nach einer sauberen
Vorab-Regel numerisch belegt; (2) Satz 3 gibt nur lim inf J = 0, lim inf p = 0, ∫ dt/p = ∞, nicht dass J **nur** auf der
Familie aus Satz 4 null erreicht. Wie weit lassen sich beide schließen?

## Aufbau
System (S), Bezeichnungen und Sätze 1 bis 4 wie in `../sperre_kinetik_satz_h654/Beweis_H654.md`; regularisiertes System
(R) wie dort in Satz 4. q = 1 + 2s/3 ∈ {1/3, 1, 5/3}. τ′ := T* − t.

## Hypothese (Handrechnung, vor jedem Werkzeug; nicht blind)
**Satz 5 (beschränktes H).** Sei q > 0, [t₀, T*) mit T* < ∞ maximal im Gebiet J > 0, und h ≤ h̄ auf [t₁, T*). Dann
J → 0 und P → 0 für t → T*, mit J ≤ L_Jτ′ und p ≤ L_Pτ′, L_J = 2‖C‖N²(‖M‖ + |γ|h̄), L_P = 2λ_Hσ_max h̄ + |γ|N².

**Satz 6 (transversale Nullstellen sind genau die Familie).** Sei q ∈ {1/3, 1, 5/3}, [t₀, T*) mit T* < ∞ maximal im
Gebiet J > 0, und es gebe c > 0 mit J(t) ≥ cτ′ nahe T*. Für q ≥ 1 sei zusätzlich h beschränkt (für q = 1/3 folgt das).
Dann existieren u_T = lim u, H_T = lim H, es ist J(u_T) = 0, j_T ≤ −c < 0, P → 0, und die Lösung stimmt nahe T* mit der
analytischen Lösung aus Satz 4 zu den Daten (T*, u_T, H_T) überein.
Beweisidee: (i) für q < 1 ist ‖Ḣ‖_F ≤ C p τ′^{−q} mit integrierbarem Faktor, also h, p beschränkt; (ii) Satz 5;
(iii) ‖Ḣ‖_F und |g| sind ≤ Cτ′^{1−q}, integrierbar, also konvergieren H und u; (iv) in den Variablen x = −τ′^{1/3},
s = σ/(t − T*), R = P/(t − T*) löst die Kurve (R) und setzt sich stetig nach x = 0 fort mit s(0) = j_T/T*,
R(0) = −γρ_{u_T}; (v) Eindeutigkeit stetiger Lösungen von (R) zu gleichem (u_T, H_T): aus (x³s)′ = x²φ und
(x³R)′ = x²ψ folgt s = x^{−3}∫₀^x ξ²φ dξ, R = x^{−3}∫₀^x ξ²ψ dξ, und für die Differenz Δ zweier Lösungen
sup|Δ| ≤ C|x| sup|Δ|, also Δ = 0 für kleine |x|.

**Was damit offen bleibt (keine Behauptung):** ob jede Nullstelle transversal ist (J ≥ cτ′) und ob h für q ≥ 1 von
selbst beschränkt bleibt. Für q > 1 wächst die Eigenfrequenz des Kompensators, √(2λ_Hσ^{1−q}/μ), für σ → 0 über alle
Grenzen; ein Ende mit unendlich vielen Schwingungen von P ist nicht ausgeschlossen.

## Kriterien
- **a (Ausnahme für s = +1, Zahlen blind; Daten aus k929 bekannt).** q = 5/3, Daten wie in k929 Teil d (Saat 654, beide
  dort gerechneten Lesarten: „n3“ = M, C des Laufs auf drei Moden gestaucht, „n16“ = M, C des Laufs; je drei Datensätze;
  T = 1, λ_H = ½, μ = 1, γ = 1, κ = 1). Regularisiertes System (R), Start bei x = ±ε mit **Y₀ + εY′(0)** (Vorzeichen von ε
  wie x), wobei für q = 5/3
  u′(0) = −3i G₀ C u_T, G₀ = −q Tr R₀²/(2μT|s₀|^{q+1}); H′(0) = 3R₀/(μ s₀^{(q)});
  s′(0) = (3/4) j′(0)/T, j′(0) = i Tr(u′†[M + γH_T, C]u_T + u_T†[M + γH_T, C]u′) + iγ Tr u_T†[H′, C]u_T;
  R′(0) = −(3/4)γ(u′u_T† + u_T u′†).
  ε = 10⁻⁴ und 10⁻⁵. Integrator: DOP853 (C-Fassung aus k929), rtol 10⁻¹², Zeitgrenze 300 s je Richtung; wird ein
  Ausgabepunkt so nicht erreicht, ist scipy Radau mit rtol 10⁻¹⁰ erlaubt (im Bericht je Fall nennen). Ausgabepunkte
  |x| = 0,01, 0,02, 0,05, 0,1.
  a1. J > 0 an allen Ausgabepunkten mit x < 0 und J < 0 an allen mit x > 0;
  a2. relativer Unterschied von J zwischen ε = 10⁻⁴ und 10⁻⁵ an allen erreichten Ausgabepunkten unter 10⁻⁵;
  a3. Rest der ursprünglichen Gleichungen (S) auf der regularisierten Lösung (analytisch über die Kettenregel) an 30
      Punkten mit 0,01 ≤ |x| ≤ 0,05 unter 10⁻⁶ relativ;
  a4. (S) von x = −0,05 in t vorwärts integriert (DOP853, rtol 10⁻¹²): relative Abweichung von J gegen die
      regularisierte Lösung unter 10⁻² an t − T = −10⁻⁵ (das ist x = −0,0215; (S) ist dort gegen Störungen instabil,
      deshalb die weite Schwelle). Bericht ohne Wertung an −10⁻⁶.
  **Erfüllt**, wenn alle sechs Fälle |x| = 0,05 auf beiden Seiten erreichen und a1 bis a4 bestehen. **Nicht erfüllt**,
  wenn ein Fall a1 verletzt oder a2 bis a4 bei einem erreichten Punkt um mehr als das Zehnfache verfehlt.
  **Nicht entschieden** sonst. Keine Schwelle wird nachträglich geändert.
- **b (Sätze 5 und 6, Beweis).** Zwei unabhängige Gegenleser prüfen `Beweis_H659.md`. **Erfüllt**, wenn keiner einen
  Fehler oder eine Lücke findet, die eine Aussage der Sätze 5 und 6 ändert. Erläuternde Sätze dieser Notiz zählen dabei
  mit (Lehre aus H654).
- **c (die eigentliche Lücke).** **Erfüllt** nur, wenn ein von beiden Gegenlesern bestätigter Beweis vorliegt, dass
  jede Lösung mit T* < ∞ die Voraussetzungen von Satz 6 erfüllt (für alle drei q), oder ein belegtes Gegenbeispiel (eine
  Lösung, die J = 0 erreicht und nicht zur Familie gehört). Die Gegenleser werden gebeten, beides zu versuchen.
  **Nicht erfüllt** sonst.
- **d (Probe zu Satz 6, Bericht ohne Wertung).** Für die Fälle aus a und je einen Fall mit q = 1/3 und q = 1: Formeln
  s = x^{−3}∫₀^x ξ²φ dξ und R = x^{−3}∫₀^x ξ²ψ dξ an x = ±0,02, ±0,05 numerisch gegen die integrierte Lösung.
- **Wolfram-Gegenprobe:** je Lesart ein Fall aus a mit NDSolve am regularisierten System mit demselben Taylor-Start,
  J an x = ±0,01, ±0,02, ±0,05 (höchstens 64 Paare), Schwelle relativ 10⁻⁵; ein FAIL bleibt stehen.

## Urteil
- **trägt:** a, b und c erfüllt.
- **trägt teilweise:** a und b erfüllt, c nicht (Lücke 1 geschlossen, Lücke 2 auf „transversal und H beschränkt“
  verkleinert); oder b erfüllt und a nicht entschieden.
- **widerlegt:** a nicht erfüllt, oder ein Gegenleser findet einen Fehler, der Satz 5 oder 6 zu Fall bringt.
- **nicht entschieden:** sonst.

**Erwartung:** trägt teilweise. Ich habe keinen Beweis für c.

## Was auch bei „trägt“ gesetzt oder offen bliebe
Wie in H654: M → M + γH, γ, λ_H, μ, Λ, s, isotrope Reduktion, Ablesung a³ = J/t; Maß der Ausnahmemenge; eine Schranke,
die die Tiefe der Täler erklärt; kleine μ. Keine Expansion, kein Wert für Λ. OP5 bleibt offen.

## Seed-Liste
Kein Eintrag kann durch diesen Test fallen.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; nichts übersetzt. Python (Code aus k929), Wolfram für
Wertepaare; Qiskit nicht nötig.

## Vorwissen geprüft
- H654 (k929): Sätze 1 bis 4; Gegenleser-Hinweis zum Taylor-Start; s = +1 in k929 sehr steif (J wird sehr klein);
  Proben der Gegenleser mit Taylor-Start (nicht im Repo).
- H652, H653: Läufe; Bestandssuche aus H654 (keine Stelle zu Hamilton-Form oder Schranke mit Kinetik).
- Nummern H659, k934 gegen origin/main und die offenen Zweige geprüft: frei; v5-r173 ist im Zweig des parallelen Threads
  belegt, daher v5-r174.
