# Vorab-Notiz H504 · Gibt der Bestand einen gemeinsamen Rahmen der Sektoren, der die relative Lage 0 (also S statt T) festlegt, und schließt er C aus?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 10:30 MEZ, nach H503
die Karte „Gemeinsamer Rahmen der Sektoren? (H504)“. Hypothese, Kriterien, Vorwissen und Urteil: starkes Modell (Opus). Rechnung, Gegenprobe und Fundstellen:
kleines Modell. Skript `k735_gemeinsamer_rahmen_h504.py` (Python, sympy exakt, numpy; Bausteine aus k734, k732, k525), Gegenprobe `k735b_gegenprobe.wl`
(Wolfram).

## Frage
H503: Mit der Phase D_χ = exp(iχ(1 − U²)) auf dem umlauf-neutralen Zustand m = 0 gilt D_χ L_S(u) D_χ† = cos χ · L_S(u) + sin χ · L_T(R(90°)u). Das T-Modell
ist das S-Modell mit der Neutrino-Seite D_90°† U_ν. Offen blieb die benannte Wahl „der Rahmen der Neutrino-Setzungen ist der Rahmen, in dem die Kopplung
ein Strom ist“ (relative Lage 0), dazu die Darstellung (Spin 1 gegen Spin ½ ⊕ 0 für C). Gefragt: (1) Gibt eine geführte Setzung oder ein Befund des
Bestands diesen gemeinsamen Rahmen her, sodass T ausfällt? Kandidaten: S8 (ℂ-lineares Wörterbuch, „ein i“; H295, H342), S3/H273 (gemeinsamer Versatz),
„Kopie = Generation“ in beiden Sektoren (H263, H265, B4). (2) Schließt eine Bedingung des Bestands C aus, insbesondere „alle drei Generationen nehmen
teil“ (Wörterbuch Kopie k ↔ Kante gegenüber k, H263/H265; Zweck der θ₁₂-Störung, H246/H261)?

## Vorwissen geprüft
- H501 (`gsym_ausschluss_h501`): drei Geraden S, T, C; in der Umlauf-Eigenbasis A = a|+⟩⟨0| + b|0⟩⟨−| + c|−⟩⟨+|, S (2, 2, 0), T (2, −2, 0), C (0, 0, 2√2 i).
  K2: Prüfgleichung mit Umlauf-Anhang lässt S, T, C zu; S-Zweig: P_k = √2 j_(Kante k). K3: unter der Kopien-Konjugation K ist S ungerade, T und C gerade.
- H502: J_B wählt nicht. H503: siehe oben; zusätzlich K2 (b): N̂ reell nur bei χ ∈ {0, 180°}, Ein-Feld-Form und feste Spalte (1, 0, 1)/√2 nur bei χ = 0;
  das Spektrum von N̂ (also δ_ν) ist unter D_χ unverändert. K3 (a): unter C ist der Zustand m = 0 (am Registerpunkt das Elektron) exakt Eigenvektor.
- H499: Erzeuger der geladenen Störung X = ad(C₀)⁻¹ P = α (b·L) + β {n̂·L, b·L}, Stromteil 28,1 %, Tensorteil 71,9 %; C₀ allein gibt
  (s₁₂, s₁₃) = (0,323687; 0,014263). H497: kein Wörterbuch für M auf der Algebra-Seite.
- H263: Wörterbuch Kopie k ↔ Kante gegenüber Ort k wählt Z01, gesetzt; Kanten tragen Ströme. H265: N̂ (H173) und Knotenkopie (H255) legen „Kopie = Generation“
  (π = id) fest. H273: gemeinsamer Versatz φ beider Sektoren ist Setzung (S3). H295/S8: ℂ-lineares Wörterbuch, σ = ℓ. H246: θ₁₂-Störung im Raum G_anti.
- Seed-Liste: S3, S8, S11, B4; „nur Ströme“ ohne eigenen Eintrag.
- Gesamtbild: Mischung der Leptonen (OP4). Zurückgestellte Ideen: kein Auslöser.
- Das kleine Modell wiederholt die Stichwortsuche („gemeinsamer Rahmen“, „gleiche Basis“, „ein i“, „beide Sektoren“ zusammen mit „Kopie“, „alle drei
  Generationen“) in `notes/research/`, `sources/research/parts/v5-research-layers.tex` und trägt Fundstellen in `k735_fundstellen.md` ein. Beantwortet ein
  Fund die Frage schon, wird das vor der Rechnung gemeldet.

## Papier-Überlegung (Opus, nicht blind)
- **Lemma R (Rahmen):** Das S-Modell (Kopplung S, Neutrinos in der Kopienbasis) und das T-Modell (Kopplung T, Neutrinos in der Kopienbasis) stehen beide in
  derselben Kopienbasis. Eine Bedingung, die nur den Rahmen eines Sektors relativ zur Kopienbasis festlegt (und nicht die Art der Kopplung in dieser Basis),
  kann die beiden Modelle nicht trennen. Erwartung: Jeder Kandidat aus (1), soweit er eine Rahmen-Bedingung ist, legt χ = 0 relativ zur Kopienbasis fest
  (oder sieht χ nicht) und gilt im S- und im T-Modell gleich. Trennen kann nur ein Kandidat, der die Kopplung selbst in der Kopienbasis festlegt.
- **Lemma E (Elektron):** Unter C ist der Zustand m = 0 für jede Stärke und jedes u Eigenvektor von C₀ + L_C(u); die erste Zeile der Mischung (also s₁₂ und
  s₁₃) ist dann die von C₀ allein. Eine C-Kopplung kann θ₁₂ und θ₁₃ also gar nicht verschieben. Erwartung aus H503 K3 (a) und H499 K5, nicht blind.

## Aufbau
Kopplungen, Umlauf U, C₀, N̂, U_ν, Mischung und Fit wie k734/k732/k525. Torus des Kommutanten D(a₀, a₊, a₋) = diag(e^{ia₀}, e^{ia₊}, e^{ia₋}) in der
Umlauf-Eigenbasis, invariante Größe ψ = a₊ + a₋ − 2a₀ (H503: S bleibt S genau bei ψ = 0, wird T bei ψ = 180°).

## Hypothesen und Kriterien
- **K0 (Kontrolle):** S, T, C, die Formel von H503 K1 und die Registerwerte des S-Modells werden reproduziert (Reste < 10⁻¹²).
- **K1 (Kandidaten als Rahmen-Bedingungen; teils nicht blind):** Für jeden Kandidaten wird eine Bedingung an das Element D des Torus formuliert und die
  Lösungsmenge in ψ exakt bestimmt:
  (F1) „Kopie = Generation“ in beiden Sektoren: D ist eine monomiale Matrix der Kopienbasis (Permutation mal Phasen, mit Vorzeichen). Erwartung: Torus ∩
  monomial = Potenzen des Zyklus T mal Phase, ψ = 0.
  (F2) S8 „ein i“ in der Lesart „eine Konjugation K der Kopienbasis für beide Sektoren“: K D K = D bis auf eine Phase. Erwartung: ψ ∈ {0, 180°}?
  (blind, ob die Phase 180° hier zugelassen ist).
  (F3) H273 gemeinsamer Versatz, gelesen über die Spektren (δ_e, δ_ν): Erwartung: blind gegen D (Spektren unter D_χ fest, H503).
  Danach für jedes (F1)–(F3): Gilt die Bedingung im S-, im T- und im C-Modell (alle in der Kopienbasis)? Kriterium „trennt“: Die Bedingung ist für eines der
  Modelle erfüllt, für ein anderes nicht (Rest > 10⁻⁶).
- **K2 (blind): gemeinsamer Versatz als gemeinsamer Erzeuger.** Lesart von H273: Der Versatz φ wird in beiden Sektoren vom selben Erzeuger gedreht. Für die
  Neutrino-Seite wird dN̂/dδ_ν bei δ_ν = π/6 − φ in den Teil zerlegt, der das Spektrum ändert (diagonal in der Eigenbasis von N̂), und den Drehteil
  i[X_ν, N̂] (Lösung X_ν = ad(N̂)⁻¹ des außerdiagonalen Teils). X_ν und das geladene X aus H499 werden in die Klassen der Umlauf-Eigenbasis zerlegt
  (Klasse 0, ±1, ±2) und, soweit in Klasse 1, auf S, T, C projiziert. Gemessen: Anteile von S, T, C an X_ν und an X; Winkel zwischen X_ν und X (normiert,
  HS); Verhältnis Strom/Tensor. Kriterium „gemeinsamer Erzeuger trägt“: X_ν ∥ X (Winkel < 10⁻⁶ rad) oder gleicher S:T-Anteil (Abweichung < 10⁻⁶). Kriterium
  „Neutrino-Drehung ist reiner Strom“: T- und C-Anteil von X_ν < 10⁻⁹ relativ. Ist das zweite erfüllt und das erste nicht, wird es berichtet, aber nur als
  Rahmen-Aussage für die Neutrino-Seite gewertet (Lemma R).
- **K3 (C ausschließen):**
  (a) nicht blind: Lemma E exakt (sympy) für allgemeine Stärke und allgemeines u, numerisch an 200 Zufallspunkten; dazu für S und T die erste Ordnung von
  Δs₁₂, Δs₁₃ am Registerpunkt (ungleich null erwartet).
  (b) blind: Kanten-Wörterbuch H263 als Bedingung: Für Z ∈ {S, T, C} und jede Kopie k: Gibt es m mit L_Z(e_k) + mŨ, das nur auf der Kante gegenüber k wirkt
  (Kopie k im Kern und im Kokern, Bild in span{e_a, e_b})? Gemessen: kleinster Rest über m, je Z und k. Kriterium „Kante trennt“: Rest < 10⁻¹² für eine
  Gerade, > 10⁻⁶ für eine andere.
  (c) Fundstelle: Steht im Bestand (H246, H261, H263, Rundentext v4.10.0-r77/r78), dass die Störung θ₁₂ bzw. die erste Zeile verschiebt, als Bestimmung des
  Objekts (nicht als Datenanpassung)? Das kleine Modell zitiert den Wortlaut; das Urteil darüber trifft Opus.
- **K4 (Bericht, rückwärts bestimmt):** keine neue Mischungsrechnung außer den Kontrollen; die Abstände aus H501 K4 und H503 K4 werden nur zitiert.

## Urteil, vorab festgelegt
- **trägt:** Ein Kandidat des Bestands trennt S von T ohne neue Wahl (K1 oder K2), und C fällt durch eine Bedingung des Bestands (K3 (b) oder K3 (a) mit
  Fundstelle (c), die die Verschiebung von θ₁₂ als Bestimmung der Störung nennt).
- **trägt teilweise:** Genau eines von beiden (S gegen T entschieden, oder C ausgeschlossen); oder einer von beiden nur mit einer benannten Wahl.
- **widerlegt:** Kein Kandidat trennt S von T, und C fällt durch keine Bedingung des Bestands.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden. Ein Ausschluss von C allein über
Messwerte (θ₁₃) zählt nicht (rückwärts bestimmt, schon H501 K4).

Was nicht folgt: Linearität, Stärke (Z4), Zuordnung (B4) und der Abschluss bleiben gesetzt. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. „Nur Ströme“ hat keinen eigenen Eintrag (Einordnung Sache des Autors). Der Test kann zeigen, dass ein Teil der Wahl
(C oder T) aus geführten Einträgen (S3, S8, B4) oder aus der Bestimmung der θ₁₂-Störung folgt. Die Zahl der Einträge ändert er nicht.
