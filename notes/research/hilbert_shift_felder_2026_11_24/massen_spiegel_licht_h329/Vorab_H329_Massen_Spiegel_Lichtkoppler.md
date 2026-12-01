# Vorab-Notiz H329 (k556): Massen, wenn man jedes Teilchen im eigenen und gespiegelt im anderen Sektor liest, mit Licht als Koppler

Stand 01.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Autor, 01.12.2026, 14:56 MEZ: „Prüfe jetzt wie die massen
aussehen würden wenn man die teilchen einmal im eigenen und einmal transformiert im anderen sektor betrachten wieder mit licht als koppler“.
Bezug: OP3 (Quarkmassen), H328. Die Farben-Frage aus H328 ist zurückgestellt. Nummern H329 und k556 gegen `main` und die offenen Zweige
geprüft (frei).

## Vorwissen geprüft
- **H247:** Ablesung der Wurzeln a_k = Re z + cos(δ + 2πk/3); die Daten der geladenen Leptonen verlangen den Kern bei 45° (Re z = 1/√2) und
  δ = 0,2222; dann ist K = ⅓ + 1/(6·(Re z)²) = ⅔ für jedes δ. **H293:** Felder je Kopie F_k = z + U_k, U_k = u(2πk/3 − δ, n_k).
- **H325 (k552):** Im-Baum (Kern 45°, δ = π/12), Re-Baum (Kern 90°, δ = π/6); am Re-Baum ist Re z = 0, die Ablesung hat Summe null.
- **H328 (k555):** R(e_c) spiegelt die Familie; das Bild des Leptonblocks hat keinen Kernanteil.
- **H318, H327:** Lichtartige Mode mit Polarisation 1 ∓ i·e₈ = Kern-Anteil mit I = ±i, I = R(e₈). Der Faktor i zwischen dieser Polarisation
  und dem Koide-Kern (1 ± e₈)/√2 ist gesetzt (Annahme „t = it“). **H312:** Lichtanteil s = 0.
- **HC-Photonik (Erkundung vom 01.12.2026):** kalibrierte 50:50-Koppler, Ausgänge (E ± B)/√2. Das ist das einzige Stück im Bestand, in dem
  „Koppler“ als Rechenregel vorkommt; eine Regel „Licht koppelt zwei Sektoren“ für Massen gibt es im Bestand **nicht**.
- **k374 (nicht blind, angepasst):** Je Sektor zwei Stellgrößen (K, δ): geladene Leptonen (⅔; 0,222), Down (0,748; 0,100), Up (0,888; 0,052)
  bei M_Z. **H183 bis H194:** Sieben Versuche, die Quarkmassen aus dem Leptonvakuum zu erhalten, sind gescheitert oder trugen teilweise;
  keiner benutzte den Spiegel aus H328.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser trifft zu.

## Lesart der Idee (gewählt, weil der Bestand keine Regel vorgibt)
„Im eigenen Sektor“: die Ablesung a_k = ⟨1 + n_k, F_k⟩ = Re z + cos φ_k. „Transformiert im anderen Sektor“: dieselbe Ablesung am gespiegelten
Feld, b_k = ⟨1 + n_k, ψF_k⟩, mit ψ aus H328 (L(e_c) oder R(e_c), c farbig). „Licht als Koppler“: Die beiden Ablesungen werden wie an einem
Koppler zusammengeführt. Weil der Bestand die Regel nicht festlegt, wird eine **endliche Liste** fester Koppler geprüft, ohne freie Zahl:
- **L1** balancierter Koppler: √m_k ∝ |a_k + b_k| und |a_k − b_k| (zwei Ausgänge).
- **L2** balancierter Koppler mit der Lichtphase i (H318): √m_k ∝ |a_k + i·b_k|.
- **L3** Durchgang durch beide Sektoren: a_k·b_k, gelesen als √m_k (L3a) oder als m_k (L3b).
- **L4** über den Lichtanteil: A_k = ⟨1 + n_k, P₊F_k⟩ und B_k = ⟨1 + n_k, ψP₊F_k⟩ mit P₊ = ½(1 − i·I); √m_k ∝ |A_k + B_k| und |A_k − B_k|.
Eingaben (vier): Im-Sektor Daten (Kern 45°, δ = 0,2222), Im-Baum (45°, π/12), Re-Sektor Daten (45°, 0,480), Re-Baum (90°, π/6). Lage der
Kopien: n = (e₁, e₂, e₄) (Lage (N)) und (e₁, e₂, e₃) (Lage (G)).

## Aufbau (k556 Python, k556b Wolfram exakt)
- **Teil A (Spiegel-Ablesung).** b_k für alle 24 Spiegel und beide Lagen, symbolisch in Re z, Im z, φ_k. Welche Spiegel geben b_k ≠ 0?
- **Teil B (feste Koppler).** Für jede Kombination Koppler × Spiegel mit b ≠ 0 × Eingabe: die drei Massen (bis auf Skala), K, und die zwei
  Verhältnisse m₂/m₁, m₃/m₂ gegen Up und Down, je bei PDG-Skalen und bei M_Z (Werte wie k401).
- **Teil C (Kontrolle).** Dieselbe Trefferzählung gegen verschobene Ziele (jedes log-Verhältnis um ±1 und ±2 Dekaden verschoben, 24 Ziele).
- **Teil D (Bericht, angepasst).** Koppler mit freiem Winkel, √m_k ∝ cos χ·a_k + sin χ·b_k, und freiem δ: nötige (χ, δ) für Up und Down; das
  sind zwei Zahlen je Sektor, so viele wie (K, δ). Dazu das Verhältnis T = (Re z_eff / Re z_Lepton)² mit Fehlerband aus den Massenfehlern,
  gegen die vorab feste Liste {½, ⅓, ⅔, ¾, 3/5, 4/5, β², 2β², 1 − β², cos²(π/12)} mit β = 0,5494056.

## Entscheidungskriterien (fest)
- **K1 (Spiegel-Ablesung):** Mindestens ein Spiegel gibt b_k ≠ 0 mit geschlossener Form.
- **K2 (ohne freie Zahl):** Ein fester Koppler der Liste trifft für Up **oder** Down beide Verhältnisse m₂/m₁ und m₃/m₂ je auf einen Faktor 2,
  bei PDG-Skalen oder bei M_Z, und die Kontrolle (Teil C) hat im Mittel weniger als halb so viele Treffer je Ziel.
- **K3 (Richtung des Effekts):** Ein fester Koppler gibt mit einer der vier Eingaben einen Koide-Wert zwischen ⅔ und 1 (dort liegen Down und
  Up), also einen verkleinerten, aber nicht verschwundenen Kernanteil.
- **Urteil:** *trägt*, wenn K1 und K2 erfüllt sind. *Trägt teilweise*, wenn K1 und K3 erfüllt sind und K2 nicht. *Widerlegt*, wenn K1 scheitert
  oder weder K2 noch K3 erfüllt ist. Teil D zählt für das Urteil nicht: Ein freier Winkel je Sektor ist eine Umbenennung von K.

## Was nicht blind ist
Auf Papier vor dieser Notiz: Für ψ = R(n_k) (Spiegel mit der eigenen Richtung der Kopie) erwarte ich b_k = Re z − cos φ_k, für andere
Spiegel b_k = 0. Dann ist L1 entartet (Summe: alle Massen gleich; Differenz: Summe null). **Erwartung: K1 erfüllt, K2 nicht, K3 offen;
insgesamt eher widerlegt.** Die Zielwerte waren mir bekannt: K_Down = 0,748, K_Up = 0,888, daraus (Re z)² ≈ 0,402 und 0,300, T ≈ 0,80 und
0,60. Ich habe **vor** dieser Notiz gesehen, dass T nahe 4/5 und 3/5 liegt und (Re z)²_Up nahe β² = 0,302 (also T_Up nahe 2β²). Diese drei
Kandidaten der Liste in Teil D sind deshalb **nachträglich**; die übrigen sieben stehen als Vergleich dabei. **Blind** sind: b_k für alle
Spiegel in den Sedenionen, L2 bis L4, alle Zahlen in Teil B und C, die Fehlerbänder in Teil D.

## Folge, vorab festgelegt
Register v5.8.0 bleibt unverändert. Bei „trägt“ entsteht daraus **keine** Registerzeile; ein Treffer wäre ein Kandidat, der mit eigener
Vorab-Notiz an einer unabhängigen Größe geprüft werden müsste (so verlangt es H188). Treffer in Teil D sind Beobachtungen, keine Befunde.
Keine Companion-Runde ohne Entscheidung des Autors.
