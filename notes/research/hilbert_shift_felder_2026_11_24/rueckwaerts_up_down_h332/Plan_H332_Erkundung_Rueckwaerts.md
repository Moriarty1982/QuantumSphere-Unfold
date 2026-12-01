# Plan H332 (k559): Erkundung rückwärts — gibt es im Bestand eine Beziehung zwischen den Kennzahlen von Up und Down?

Stand 01.12.2026, vor der Rechnung. **Das ist eine Erkundung, kein Test.** Sie hat kein Entscheidungskriterium und kann nichts bestätigen.
Anlass: Weggabel 2 aus H331; Autor, 01.12.2026, 22:12 MEZ: „dann mach den test bitte“ (vom Koordinator als Wahl von Weg 2 gelesen). Bezug:
OP3 (Quarkmassen). Nummern H332 und k559 gegen `main` und offene Zweige geprüft (frei).

## Warum trotzdem ein Plan vorab
Eine Rückwärtssuche findet immer etwas: Bei genug Kombinationen liegt irgendeine Zahl nahe an irgendeinem Bruch. Damit das Ergebnis lesbar
bleibt, stehen **Größen, Kombinationen, Kandidaten, Toleranz und Zufallskontrolle fest, bevor gerechnet wird.** Was die Kontrolle nicht
übertrifft, wird als Zufall berichtet. Was sie übertrifft, ist ein **Kandidat für einen späteren Test** an einer unabhängigen Größe, kein
Befund.

## Vorwissen geprüft
- **k374 (nicht blind, angepasst):** (K, δ) je Sektor: geladene Leptonen (⅔; 0,222), Down (0,748; 0,100), Up (0,888; 0,052) bei M_Z.
  Nachträgliche Beobachtung dort: δ halbiert sich grob von Sektor zu Sektor (0,480 / 0,222 / 0,100 / 0,052); „skalenabhängig, an vier
  Punkten abgelesen, nicht getestet“. **H177 (k375):** Test zur Phasenhalbierung mit gemeinsamer Skala (Ergebnis dort).
- **H329 bis H331:** T = (Re z_eff / Re z_Lepton)² = 0,804 (Down) und 0,601 (Up) bei M_Z, 0,838 und 0,647 bei PDG-Skalen; Nähe zu 4/5, 3/5 und
  2β² schon gesehen und als nachträglich und skalenabhängig eingestuft. (E, B)-Lösungen aus H331.
- **H183 bis H194:** Versuche, die Quarkmassen aus dem Leptonvakuum zu erhalten.
- **Zur Skala:** Die PDG-Werte stehen bei verschiedenen Skalen (leichte Quarks bei 2 GeV, c und b bei der eigenen Masse, t als Polmasse);
  Verhältnisse daraus sind keine Größen bei einer Skala. Die M_Z-Werte stehen bei einer gemeinsamen Skala. **Maßgeblich ist hier M_Z;** die
  PDG-Werte laufen als zweite Spalte mit, und eine Beziehung, die nur dort gilt, wird nicht gewertet.

## Was gerechnet wird (k559 Python, k559b Wolfram)
- **Teil A (Kennzahlen).** Aus den Massen (Daten wie k401) je Sektor: K, r (aus √m_k ∝ r + cos(δ + 2πk/3), also K = ⅓ + 1/(6r²)), T = 2r²,
  δ; mit Fehlern aus den Massenfehlern. Beide Vorzeichen der kleinsten Wurzel (+ und −) als getrennte Lesarten. Leptonen als Vergleich.
- **Teil B (Beziehungen).** Für X ∈ {K, K − ⅓, K − ⅔, T, r, δ}: X_Up/X_Down, X_Up − X_Down, X_Up + X_Down, X_Up·X_Down; dazu δ_Up/δ_e,
  δ_Down/δ_e, δ_Down/δ_Up/… gegen die Lepton-Werte δ_e = 0,2222 und δ_ν = 0,480 sowie T_Up, T_Down, r_Up, r_Down einzeln.
  **Kandidaten (fest):** alle Brüche p/q mit 1 ≤ p, q ≤ 6, dazu β = 0,5494056, β², 2β², 1 − β², ½ ln 3, π/12, π/6, 2/9, 1/9, 4/9, 1/√2, √2,
  √3/2, √3. **Toleranz:** 1 % relativ, bei M_Z. Berichtet wird zusätzlich, ob der Kandidat auch bei PDG-Skalen auf 1 % passt.
- **Teil C (Zufallskontrolle).** 2000 erfundene Sektorpaare: beide log-Massenverhältnisse von Up und Down je um eine gleichverteilte
  Zufallszahl zwischen −1 und +1 Dekade verschoben. Für jedes dieselbe Zählung wie in Teil B. Berichtet werden Mittel und Verteilung der
  Trefferzahl und der Rang der echten Zahl darin.
- **Teil D ((E, B)-Paare aus H331).** In den vier Fassungen mit Lösungen, bei M_Z: für alle Paare (Lösung Up, Lösung Down) die kleinste
  Abweichung von den festen Beziehungen B_Up = B_Down, E_Up = ±E_Down, E² − B² gleich, E² + B² gleich, B_Up = −B_Down, B_Up/B_Down ∈ {2, ½,
  −2, −½}, E_Up/E_Down ∈ {±2, ±½}. Kontrolle: dieselben kleinsten Abweichungen für acht verschobene Down-Ziele (je Verhältnis ±1 Dekade).
  Berichtet wird der Rang des echten Werts.

## Was nicht blind ist
Alles, was unter „Vorwissen“ steht: Ich kenne K, δ und T für beide Sektoren und die Nähe von T zu 4/5 und 3/5 bei M_Z sowie von δ zu einer
Halbierung. Diese Stellen werden in der Ergebnis-Notiz als **vorher gesehen** markiert und zählen auch dann nicht, wenn die Liste sie trifft.
Neu sind nur die übrigen Kombinationen, die Kontrolle und Teil D.

## Folge, vorab festgelegt
Kein Urteil „trägt“. Register v5.8.0 bleibt unverändert, keine Companion-Runde. Übertrifft eine **nicht vorher gesehene** Beziehung die
Kontrolle deutlich (echte Trefferzahl oberhalb von 95 % der erfundenen Paare, oder in Teil D Rang 1 von 9 in mindestens zwei Fassungen), wird
sie dem Autor als Kandidat für einen Test mit eigener Vorab-Notiz genannt. Sonst lautet das Ergebnis: keine Beziehung gefunden, die sich vom
Zufall abhebt.
