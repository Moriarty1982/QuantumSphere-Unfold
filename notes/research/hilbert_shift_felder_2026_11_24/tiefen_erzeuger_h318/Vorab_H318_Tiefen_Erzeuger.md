# Vorab-Notiz H318 (k542): Hat der Erzeuger quer zur äußeren Wand in der Feldgleichung D_θ die Form „Richtung mal Kern“?

Stand 01.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Weggabel 1 aus H317, vom Autor am 01.12.2026 auf der
Karte gewählt („Folgetest an der Feldgleichung“). Bezug: OP1, Koide; H247, k452, H317. Nummern H318, k542 gegen `main` und alle Zweige auf
GitHub geprüft (frei; ein paralleler Thread zu den Grenzfällen von β_sym läuft, er hat noch nichts gepusht).

## Frage
H317 ließ K3 offen: Der Null-Fluss folgt aus der Kern-Lage 45° nur, wenn der Erzeuger der Wand „Richtung mal Kern“ ist und die äußere
Einheit als Spiegel gelesen wird. Beides stand nicht im Bestand. Entscheidet die Feldgleichung
D_θ = ∂₀ + Σ L(u_θ(eᵢ))∂ᵢ + L(e₈)∂₈ auf 𝕊 (k452, H237, H247) diese beiden Punkte?

## Vorwissen geprüft
- **k452:** D̄D = Δ gilt für jedes Feld genau bei Clifford-Bedingung der Linksmultiplikationen; für 𝕊 mit allen 15 Einheiten ist sie verletzt
  (Abweichung 2). **k407:** größte antikommutierende Menge in 𝕊 hat 8 Einheiten. D_θ benutzt 8 Einheiten (sieben gedrehte und e₈).
- **H247:** D_θ = S(θ)D₀S(θ)ᵀ, G = −½L(e₈) − R(e₈). Kern bei 45° ⇔ K = ⅔; das Feld des Bestands ist ein Wert F = z + u_δ(p), ohne
  festgelegtes Profil in den Koordinaten.
- **H170:** Chiralitätsprojektor = Lichtkegel c′ = ±1; i·e₇ quadriert zu +1. **r07, thm:artqft:** Wick-Drehung t ↦ iτ_E am Biquaternion.
- **H296, H312:** u² = 0 als „Feld des Lichtpunkts“ bzw. Lichtanteil, je ohne Grund. **H317:** u² = n²(cos²κ − e²sin²κ).
- Suche nach „∂₈“, „Tiefe“ zusammen mit D_θ unter `notes/research/`: kein Vorbefund zum Erzeuger in der Tiefe x₈.

## Aufbau
Für ein Feld, das nur von x₀, einer inneren Richtung x_n (Einheit n ∈ Im 𝕆, u = u_θ(n)) und der Tiefe x₈ abhängt, löst D_θ f = 0 nach der
Tiefe auf: ∂₈f = M f mit dem Tiefen-Erzeuger
  **M(a, b) = −L(e₈)⁻¹(a + b·L(u))**, wobei a und b die Raten in x₀ und x_n sind (∂₀f = a f, ∂_n f = b f für eine Exponential-Mode).
Das hat die Gestalt „äußere Einheit mal Element der Ebene (1, u)“ mit den Gewichten (a, b).

Rechnung: k542 (Python, 𝕊 mit dem Produkt aus k253/k464), k542b (Wolfram, exakt).
- **Teil A (Struktur, blind in 𝕊).** Für θ auf dem Gitter 0, π/12, π/6, π/4, π/3, 0,7 und für alle sieben Basisrichtungen sowie 20 zufällige
  normierte n ∈ Im 𝕆: (i) L(u)² = −1? (ii) L(e₈)L(u) + L(u)L(e₈) = 0? (iii) M² = −(a² + b²)·1 für reelle a, b? Vergleich mit der Formel aus
  H317, n²(c² − e²s²), in der Zuordnung n ↦ e₈, e ↦ u, (c, s) ↦ (a, b).
- **Teil B (Zeit als it).** a = iω (ω reell, also x₀ = it, Wellengleichung statt Laplace-Gleichung), b = k reell, in 𝕊 ⊗ ℂ: M² = (ω² − k²)·1?
  Bei ω = ±k: Ist f = e^(iωt + k·x_n)·(1 + x₈M)f₀ für **jedes** f₀ eine exakte Lösung von D_θ f = 0 (Rest ≤ 10⁻¹² an 50 zufälligen Punkten),
  also linear in der Tiefe? Abseits des Lichtkegels: Verhältnis tanh bzw. tan wie in H276.
- **Teil C (Bindung an den Kern).** (i) Reelle Lösungen: Gibt es reelle (a, b) ≠ 0 mit M² = 0? (ii) Polarisation: Für die lichtartige Mode
  längs der Tiefe selbst (Symbol a + c·L(e₈), a = ±ic) ist f₀ im Kern von L(e₈) ± i. Kernanteile von f₀ = (1 ∓ i·L(e₈))·1: Verhältnis der
  Beträge und Phase. (iii) Legt D_θ für das Feld des Bestands F = z + u_δ(p), Kern bei 45°, die Gewichte (a, b) fest? Geprüft wird: Für
  welche (a, b, c) liegt F im Kern des Symbols a + b·L(u) + c·L(e₈) (reell und komplex), für δ = π/12 − φ und π/6 − φ, n = Richtung von p und
  drei dazu senkrechte Richtungen; Dimension und Lage der Lösungsmenge.
- **Teil D (Feldregel als Profil, blind).** Mit der Feldregel aus k253 längs jeder Koordinate, ∂₀f = w₀f und ∂_n f = w_n·L(u)f: Tiefen-Erzeuger
  und sein Quadrat.

## Entscheidungskriterien (fest)
- **K1 (Teil A):** (i) bis (iii) gelten in 𝕊 für alle θ und n mit Rest ≤ 10⁻¹² (Wolfram: symbolisch 0). Dann ist der Tiefen-Erzeuger der
  Feldgleichung multiplikativ und hat die Form aus H317 mit e² = −1.
- **K2 (Teil B):** Mit a = iω ist M² = (ω² − k²)·1, und auf dem Lichtkegel ist die Lösung exakt linear in der Tiefe. Dann ist die
  Spiegel-Lesart aus H276/H317 gleichbedeutend mit „x₀ ist die Minkowski-Zeit“, und u² = 0 mit „die Mode ist lichtartig“.
- **K3 (Teil C):** D_θ legt für das Feld des Bestands mit Kern bei 45° die Gewichte auf |a| = |b| fest (Lösungsmenge in C (iii) besteht nur
  aus lichtartigen Symbolen mit c = 0), **oder** es gibt eine reelle Null-Lösung (C (i)).
- **Urteil:** *trägt*, wenn K1, K2 und K3 erfüllt sind. *Trägt teilweise*, wenn K1 und K2 erfüllt sind, K3 nicht: Dann sind die Form des
  Erzeugers und die Spiegel-Lesart auf die Feldgleichung zurückgeführt, aber welche Mode die Wand zu M speist, bleibt gesetzt. *Widerlegt*,
  wenn K1 nicht erfüllt ist: Dann gibt es die Kopplung aus H317 in der Feldgleichung nicht, und der Strang ist wieder angehalten.
- **Was nicht zählt:** andere Profile als die genannten; eine nachträglich gewählte Richtung n; Abgleich mit m_W. Register unverändert.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind: Gilt die Antikommutation, dann ist M² = −(a² + b²) und mit a = iω gleich ω² − k² (auf Papier). C (i): dann keine reelle
  Null-Lösung. C (ii): Beträge 1 : 1, relative Phase i (Chiralitätsprojektor, H170).
- **Blind:** ob L(u)² = −1 und die Antikommutation in 𝕊 für gedrehte und für zufällige n gelten (𝕊 ist nicht alternativ; u_θ(n) ist für
  zufälliges n keine Basiseinheit), die Reste der Lösung in Teil B, die Lösungsmenge in C (iii), Teil D.
- Erwartung: K1 für Basisrichtungen erfüllt, für zufällige n unsicher; K2 erfüllt, falls K1; K3 nicht erfüllt. Erwartetes Urteil: trägt
  teilweise.

## Grenzen
Nur Exponential-Moden mit einer inneren Richtung; D_θ ohne Massenterm und ohne Kopplung. Ob die Tiefe x₈ die Wand zu M ist, bleibt die
Lesart aus H276.

## Folge
Trägt: Vorlage an den Autor (Alternativlesart). Trägt teilweise: Bilanz der Setzungen fortschreiben, Weggabel. Widerlegt: Strang angehalten.
