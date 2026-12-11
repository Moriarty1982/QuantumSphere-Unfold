# Vorab-Notiz H554 (k823): Bindet die Feldgleichung D_θ die Ring- und die Meridianrate der Wand an die Tiefenrate („eine Rate“)?

Stand 11.12.2026, vor der Rechnung. Anlass: Auftrag des Autors („weiter“, Kandidat A der Karte vom 11.12.2026). Bezug: OP1, Wandkette
(v5-r48 bis v5-r59, v5-r79), H552, H545, H318. Nummern H554, k823 gegen `main` und offene PRs geprüft (frei).

## Frage
H552 ließ stehen: Rang 1 legt nur die Tiefenrate K_ρ = ±2 fest. Ringrate K und Meridianrate K_perp brauchen die gesetzte Lesart „eine Rate
in allen Richtungen“. Die Wandgleichung ∂_ρψ = u(θ)ψ kennt nur die Tiefe. Die Feldgleichung des Bestands,
D_θ = ∂₀ + Σ L(u_θ(eᵢ))∂ᵢ + L(e₈)∂₈ auf 𝕊 (k452, H247, H318), enthält dagegen alle Richtungen. Legt sie, mit einem Winkel
θ(x) = K_ρ·x₈ + K·x_ℓ + K_perp·x_m im Feldraum (wie in H545 längs des Rings), eine Beziehung zwischen den drei Raten fest?

## Vorwissen geprüft
- **H552 (k821):** u_eff² = 1 − K_ρ²/4; Transport längs Ring und Meridian als reine Drehung, alle Krümmungen null; keine Bindung der Raten.
  Mit Wandgleichung in allen Richtungen (Gewichte λ, μ) folgt K = λK_ρ, K_perp = μK_ρ; λ = μ = 1 ist die Annahme.
- **H318 (k542):** Tiefen-Erzeuger von D_θ für eine Exponential-Mode: M = −L(e₈)⁻¹(a + b·L(u)), M² = −(a² + b²); mit x₀ = it
  M² = ω² − k². u² = 0 ist der Lichtkegel. Zuordnung zur Wandalgebra: j ↔ i·L(e₈) (Spiegel, Stärke ω), i ↔ L(e₈)L(u) (Drehung, Stärke k).
  Teil D: Feldregel aus k253 längs jeder Koordinate gibt nur eine Verdrehung um e₈.
- **H545 (k814), H553 (k822):** θ(ℓ) = K·ℓ im Feldraum gibt H(p) = p·iΓ_n(0) + (K/2){Γ_n(0), G}; A{Γ, G}A = 0, der Zusatzterm verbindet
  nur Kern und Richtungen; Kern-Kanal ±(p ± K). Nur eine Richtung (Ring), keine Tiefe, kein Meridian.
- **k790, k793, k795:** K_perp = K „gesetzt, ohne Bestands-Eingang“; „eine Rate gegen zwei“ offene Lesart; K·r = 2w zirkulär (H548).
- **H284 bis H287:** kein Grund für K = 2 im Bestand. **H280:** Kräuselung mit einer Rate, Tiefe allein.
- Suche nach „∂_ℓ“, „K_perp“, „Meridian“ zusammen mit „D_θ“ oder „Feldgleichung“ unter `notes/research/`: kein Vorbefund zu einer Bindung
  der drei Raten über D_θ.

## Aufbau
𝕊 und Operatoren wie k814 (G = −½L₈ − R₈, S(θ) = exp(θG), J = −L₈R₈, A = ½(1 − J), C = ½(1 + J)). Ringrichtung n_ℓ und Meridianrichtung
n_m orthonormal in Im 𝕆 (Basisrichtungen und 10 zufällige Paare). x₀ = it mit Frequenz ω; die Spiegelstärke der Wandgleichung ist 1,
also ω = 1 (wie H318), ω wird zusätzlich frei geführt.

- **Teil 0 (Kontrollen).** S(θ)L(e₈)S(θ)ᵀ = L(e₈)? S(θ)L(n)S(θ)ᵀ = L(u_θ(n))? Clifford-Relationen der vier benutzten Einheiten. Aus
  f = S(θ(x))φ folgt Sᵀ D_θ(x) S φ = [∂₀ + L(n_ℓ)∂_ℓ + L(n_m)∂_m + L₈∂₈ + (K·L(n_ℓ) + K_perp·L(n_m) + K_ρ·L₈)·G] φ (Variante V1,
  aus der Produktregel). Variante V2 wie H545: Zusatzterm symmetrisiert, ½{Γ_a, G} statt Γ_a·G.
- **Teil a (Lesart Exponential-Mode, nicht blind).** Zwei Querrichtungen mit skalaren Raten: M = −L₈⁻¹(iω + k_ℓL(u_ℓ) + k_mL(u_m)),
  M² = ω² − k_ℓ² − k_m²? Null-Bedingung und Vergleich mit „eine Rate“ unter der Zuordnung K_a/2 ↔ k_a/ω.
- **Teil b (mitgedrehter Rahmen, blind).** Für in ℓ und m konstante Moden φ(x₈) (die ganze Abhängigkeit von ℓ und m steckt in S(θ)):
  Tiefen-Erzeuger M(ω; K_ρ, K, K_perp) = L₈·[iω + (K·L(n_ℓ) + K_perp·L(n_m) + K_ρ·L₈)·G] (V1) und die V2-Form. Gesucht: der Ort im
  Raum der Raten, an dem M einen nilpotenten Anteil zum Eigenwert 0 hat (Jordan-Block, Lösung linear in der Tiefe, das ist „Rang 1“
  bzw. u² = 0). Symbolisch (Wolfram: charakteristisches Polynom, Minimalpolynom, Rang von M und M²) und numerisch (Python) auf dem
  Gitter K_ρ, K, K_perp ∈ {0, ½, 1, 3/2, 2, 5/2, 3, 4} bei ω = 1, dazu ω frei. Getrennt nach Kern (C) und Richtungen (A).
- **Teil c (Punkte der Wandkette).** Liegen (K_ρ, K, K_perp) = (2, 2, 2) und (2, 2, 1) bei ω = 1 auf dem Ort aus Teil b? Liegt
  (2, 0, 0) darauf (Wand ohne Ring und Meridian, H552)?
- **Teil d (Integrabilität).** Lässt sich zusätzlich eine Abhängigkeit φ ∝ exp(i p_ℓ ℓ + i p_m m) zulassen, ohne den Ort zu ändern
  (Bericht, kein Kriterium)?

## Entscheidungskriterien (fest)
- **H554a:** Es gibt einen nichtleeren Ort mit Jordan-Block zum Eigenwert 0 (in V1 oder V2), und (2, 0, 0) bei ω = 1 gehört dazu oder
  der Ort reproduziert für K = K_perp = 0 die Bedingung K_ρ = ±2ω (Anschluss an H552). Ohne das ist der Aufbau kein Abbild der Wand.
- **H554b:** Auf dem Ort mit K_ρ = 2ω sind Ring- und Meridianrate festgelegt: K/K_ρ nimmt nur endlich viele Werte an, darunter 1, und
  (2, 2, 2) oder (2, 2, 1) liegt bei ω = 1 darauf.
- **H554c:** Dasselbe wie b, aber nur für die Ringrate (K_perp bleibt frei oder ist auf 0 festgelegt).
- **Urteil:** *trägt*, wenn a und b in derselben Variante gelten. *Trägt teilweise*, wenn a und c gelten. *Widerlegt*, wenn a gilt, der
  Ort aber K und K_perp frei lässt (Fläche im Raum der Raten), oder wenn er die Punkte der Wandkette ausschließt, oder wenn a nicht gilt.
  *Nur umbenannt*, wenn der Ort genau eine Gleichung der Form „Summe der Quadrate“ ist (Teil a wiederholt sich in Teil b); zählt wie
  widerlegt.
- **Was nicht zählt:** eine nachträglich gewählte Variante neben V1 und V2, andere Richtungs-Paare als orthonormale in Im 𝕆, Abgleich
  mit dem m_W-Fenster, ein Ort bei anderer Normierung als ω = 1, wenn er nicht aus der Rechnung selbst folgt.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind: Teil a. Bei Antikommutation ist M² = ω² − k_ℓ² − k_m²; die Null-Bedingung ist ein runder Kegel. Unter K_a/2 ↔ k_a/ω
  hieße das K_ρ² = K² + K_perp² in dieser Lesart, also nicht „eine Rate“ ((2, 2, 2) verletzt es).
- Blind: Teil b bis d. G ist kein Clifford-Element, das Spektrum von M ist nicht auf Papier bekannt. Aus H545 ist nur bekannt, dass
  A{Γ, G}A = 0 gilt.
- Erwartung: a erfüllt in der Form K_ρ = ±2ω bei K = K_perp = 0 unsicher; b nicht erfüllt. Erwartetes Urteil: widerlegt oder nur umbenannt.

## Seed-Liste
Der Test könnte die Zahl nicht direkt senken (die Wandkette ist Alternativlesart, das Register steht beim Zählpostulat Z1/S2). Er könnte
eine Restannahme der Wandkette („eine Rate“) auf die Feldgleichung zurückführen. Ohne „trägt“ bleibt die Liste gleich.

## Frame und Versatz
Rechnung rahmenfrei in 𝕊 und in Wandeinheiten; x₀ = it ist die Lesart aus H318 (Minkowski-Zeit). Es wird nichts nach M übersetzt und
nichts mit einem Messwert verglichen. Werkzeug D_θ: invariant sind Spektrum und Jordan-Struktur von M, übersetzt wird nichts.

## Grenzen
θ(x) linear im Feldraum ist gesetzt (wie H545). Nur Moden, die im mitgedrehten Rahmen von ℓ und m nicht abhängen (Teil d als Bericht).
D_θ ohne Massenterm und ohne Kopplung. Tiefe = x₈ ist die Lesart aus H276/H318.
