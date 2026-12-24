---
test: H646
blind: partial
not_blind: [Aussage a (Punkte 1 bis 6), Richtung von c2]
---
# Ergebnis H646: J fällt im Sonden-Lauf nicht unter den Startwert, weil die Kopplung früh schnell wächst und die Starts ausgewählt sind

**24.12.2026.** Vorab `Vorab_H646_J_ueber_Startwert.md` (Commit 9e9829b, vor der Rechnung). Beweis `Beweis_H646.md` (Commit 4cd02e3, danach Abschnitt „Nach dem Gegenlesen“).
Rechnung `k921_j_ueber_startwert.py` → `k921_out.txt` (Daten `k921_daten.json`); Wolfram `k921b_gegenprobe.wl` → `k921b_out.txt` (Commit 536e4fb). Bild `k921_bild.py` → `k921_startwert.png` (keine neue Rechnung).
Werkzeuge: Python (scipy, DOP853 in der Variablen θ), Wolfram (symbolisch, NDSolve in t); Qiskit nicht nötig. Modelle: Hypothese, Beweis, Urteil Claude Fable 5.2; Gegenleser zwei Opus-Instanzen; Rechnung Sonnet.

## Urteil: trägt nach Wortlaut der Vorab-Regel (a, b, c1, c2 und c3 erfüllt)
Der Grund ist damit benannt (wachsende Kopplung am frühen Start und Startauswahl) und numerisch belegt, **nicht bewiesen**. Kein Mensch hat den Beweis geprüft.

- **a erfüllt (nicht blind):** Identität d ln J/dt = −(λ/f) d⟨M₀⟩/dt; Energie E = ⟨M₀⟩ + (f/λ) ln J mit E′ = (f′/λ) ln J; für wachsendes f gilt |ln J − ln J₀| ≤ 2λ‖M₀‖N²/f(t₀) für alle t, im Lauf 8λ ohne ln t (H645 gab mindestens 27,1λ und ein Wachstum mit ln t). Die Schranke braucht die Eigenwertdifferenzen von C nicht; allgemein enthält keine der beiden Schranken die andere. Kriterium: J ≥ J₀ ⇔ ∫ m′/f ≤ 0 mit m = ⟨M₀⟩. Zwei unabhängige Gegenleser (Modell-Instanzen) fanden keinen Fehler und keine Lücke; der Wortlaut wurde präzisiert.
- **b erfüllt (blind in den Zahlen):** Saat 646, 124 ausgewählte Starts (Gruppe S): die integrierte Identität gilt in 124 von 124 Läufen an t = 1, 2, 4, 8, 16, 32 (größte Abweichung 5,0·10⁻⁸ absolut), die Schranke 8λ in 124 von 124 (|L|/(8λ) höchstens 0,016). Wolfram: 40 von 40 Wertepaaren gleich.
- **c1 erfüllt (blind):** Gruppe S, f = t: 0 von 124 Läufen unterschreiten J₀. Das kleinste spätere Minimum ist J/J₀ = 1,207, der Median 1,977.
- **c2 erfüllt (blind in den Zahlen, Richtung nicht blind):** dieselben Starts mit festem f ≡ t₀ fallen in 124 von 124 Läufen unter J₀ (Median t = 2,27). Für f_τ = t₀ + (t − t₀)/τ: τ = 2: 0 %, τ = 4: 17,7 %, τ = 16: 100 %.
- **c3 erfüllt (blind):** nicht ausgewählte Starts mit J′₀ > 0 und ä ≤ 0 (U_a, 300 Läufe), f = t: 226 von 300 unterschreiten J₀ (75,3 %). Ohne Kriterium: U_H (J′₀ > 0, ä > 0, H ≤ 0, 300 Läufe): 228 von 300 (76,0 %).

**Folge:** „J fällt nie unter J₀“ ist kein Satz für beliebige Starts. Es braucht die schnell wachsende Kopplung am frühen Start **und** die Startauswahl (H > 0 und ä > 0).

## Abweichungen und Grenzen aus der Rechnung
- Die Toleranz der Wertepaare (rel 10⁻⁵, abs 10⁻⁸) wurde nach Sicht der Werte gewählt.
- Die fünf Gegenprobe-Läufe wurden mit rtol 10⁻¹³ nachgerechnet, weil ein Wertepaar bei 10⁻¹¹ um 4,8·10⁻⁵ relativ abwich (die θ-Integration war nicht auskonvergiert).
- Zwei U_a-Läufe (Index 30 und 200) brachen mit numerischem J ≤ 0 ab, nachdem sie J₀ schon unterschritten hatten. Sie zählen als Unterschreitung; ohne sie sind es 224 von 298 (75,2 %).
- In U_a verfehlen zwei Läufe (Index 158 und 290, λ = 655 und 7053) die Identität (bis 2,8 % relativ), vermutlich durch Integrationsfehler; das ist nicht belegt.
- b gilt nach der Vorab-Notiz nur für die Gruppe S.
- Die Schwellen 50 % und 20 % waren geschätzt.
- **Mangel der Vorab-Notiz:** c3 trennt nicht, ob H > 0 oder ä > 0 den Ausschlag gibt. Die Gruppe U_H zeigt, dass beide Bedingungen zählen.
- Der Mechanismus (i)/(ii) der Vorab-Notiz ist eine Beschreibung, kein Beweis. Gerechnet ist ein Lauf mit einer Kopplungsform.

## Nachträglich (nach der Vorab-Notiz, von einem Gegenleser vorgeschlagen, kein Befund der Vorab-Regel)
- **Z1 (Grenzwert).** J(t) konvergiert für f → ∞ gegen J_∞ > 0, im Lauf |ln J − ln J_∞| ≤ 4λ/t. In der Ablesung a³ = λJ/t fällt a damit schließlich wie t^{−1/3} (H → −1/(3t)). Gegen den Bestand nicht geprüft.
- **Z2.** Mittelwertform und einseitige Schranken (`Beweis_H646.md`).
- **Präzisierung zu H645** (dessen Urteil bleibt): Für p > 1 gilt die Sperre für jeden Start, für p < 1 nur bei J₀^{1−p} > (1 − p)Λ mit Λ = 2λ‖M₀‖N²/f(t₀); dort steht „für p < 1 keine Aussage“.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (bewiesen):** Identität, Energie, integrierte Form, gleichmäßige Schranke, Kriterium, Exponent p (Punkte 1 bis 6).
- **Numerisch belegt, nicht bewiesen:** der Mechanismus (c1, c2, c3).
- **Gesetzt:** die Rückwirkung a³ = λJ/t als Gleichung, λ, die Klasse der Starts.
- **Nachträglich:** Z1, Z2, Z3 und die Präzisierung zu H645.
- **Nicht folgt:** ein Wert für Λ, ein Grund für die Rückwirkung oder dass die Expansion anhält. OP5 bleibt offen.

## Kontrollen
Normdrift aller Hauptläufe höchstens 5,2·10⁻⁷. rtol 10⁻¹¹ gegen 10⁻⁹ an je 10 Läufen: gleiche Entscheidung in allen. Saat 645 reproduziert „0 Unterschreitungen in 112“. Für festes f bleibt E auf 10⁻⁹ erhalten.

## Frame und Versatz
Rechen-Frame M (Sonden-Lauf), kein Transport, kein Datenvergleich. Die Übersetzung ändert das Urteil nicht.

## Seed-Liste
**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Kein Eintrag betroffen; die Rückwirkung bleibt eine Setzung des Sonden-Laufs. Register v5.16.0 unverändert, OP1–OP5 offen.
