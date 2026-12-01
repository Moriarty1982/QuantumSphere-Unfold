# Vorab H247 (k464): Feldgleichung erster Ordnung auf dem Kreis der Kopien. Trägt das Feld den halben Winkel?

**Datum:** 2026-11-28, vor der Rechnung committet. **Anlass:** Marcs Warteschlange (21:53), Schritt 1: die Feldgleichung erster Ordnung aus k452 mit der
ℤ₃/ℤ₆-Struktur der drei Kopien (H237–H245) verbinden. Die φ-Ruheregel gilt nur ohne neue Idee; dies ist eine neue Idee. Nummern gegen `main` und den
parallelen OP4-Zweig geprüft (dort H246/k463).

## Vorwissen geprüft
- **k452:** D = ∂₀ + Σ eᵢ∂ᵢ ist genau dann Wurzel der Wellengleichung, wenn die Linksmultiplikationen eine Clifford-Menge bilden. Gesetzt: Feldwert in der
  Stufe selbst, Dirac-Prinzip.
- **H237/k453, k453c:** Für jeden Winkel θ bilden L(u_θ(eᵢ)), i = 1…7, zusammen mit L(e₈) eine volle Clifford-Menge aus 8 Richtungen auf ganz 𝕊
  (u_θ(p) = cos θ·p + sin θ·p·ℓ-Anteil, d. h. (cos θ·p, sin θ·p)). Die Wellenbedingung wählt die Kopien nicht aus.
- **H238/k454:** Leck-Energie L(θ) = 42 sin²3θ; Minima an den Kopien. Teil B setzte die Lesart Brannen-Phase δ = −θ (Amplituden 1 + w cos(θ − θ_k),
  K = ⅔ bei w = √2, w gesetzt). Nachträglich: Baumlagen π/12 und π/6 liegen bei L/max = ½ und 1.
- **H241/k457:** Produktregel u_α(p)u_β(q) = −(p·q)[cos(β−α) + sin(β−α)e₈] + u_{−(α+β)}(p×q).
- **H242/k458:** Einbettung i ↦ e₈ (gesetzt); Schluss bei Phasensumme 0.
- **H245/k462:** ℤ₂ von ℤ₆ ist die Spiegelung δ → π/3 − δ (Wurzeln r → 2 − r); Zweig aus √m ≥ 0 (δ ≤ π/12) und N̂ reell (δ_ν ≤ π/6).
- **H225/k439:** Sektortausch exakt: V_Re(−δ; π/4 − φ) = V_Im(δ; φ), also δ_Im ↔ −δ_Re. Jeder tauschsymmetrische Term legt φ auf π/8.
- **k459:** Leck-Energie mit δ = −θ gelesen legt φ auf π/8 (gleiche Gewichte), nicht auf x = 0,0395773.
- **H221, H224–H232:** φ ist ein Winkel, flache Richtung des Baumpotentials; keine der bisherigen Routen legt ihn fest.
- **k407:** Clifford-Uhr, 8 antikommutierende Einheiten in 𝕊; Cl(0,8) ≅ M₁₆(ℝ), 𝕊 ≅ ℝ¹⁶ ist also die irreduzible Darstellung.
- Nicht gefunden: eine Rechnung zum Spin-Lift der Kreisdrehung oder zur Lesart „Brannen-Phase = halber Kreiswinkel“.

## Idee
Die Feldgleichung D_θ = ∂₀ + Σ L(u_θ(eᵢ))∂ᵢ + L(e₈)∂₈ ist für jedes θ ein Dirac-Operator auf ℝ¹⁶ (H237). Die Drehung des Richtungsraums U₀ → U_θ ist
eine Drehung der 8 Clifford-Erzeuger. Weil die Darstellung irreduzibel ist, gibt es bis auf das Vorzeichen genau eine orthogonale Abbildung S(θ) der
Feldwerte mit S(θ)·γ_a(0)·S(θ)ᵀ = ±γ_a(θ). **Das Feld dreht sich also mit, und zwar als Spinor.** Die Frage ist, mit welchen Ladungen (Vielfachen von θ)
die Feldkomponenten laufen und was nach einem Schritt zur nächsten Kopie (θ = π/3, 2π/3) und nach einem vollen Umlauf herauskommt.

Vor der Rechnung von Hand festgestellt (**nicht blind**, wird nur bestätigt):
- N1: L(e₈)·u_θ(p) = u_{θ−π/2}(p). Die Tachyon-/Dual-Abbildung „mal i“ (mit i ↦ e₈ aus H242) ist auf dem Kreis eine Vierteldrehung.
- N2: Der Sektortausch aus H225 ist auf δ die Verschiebung um π/12 (bis auf δ → −δ). Eine Vierteldrehung auf dem Kreis ist modulo der Kopien-Symmetrie
  (π/3) gleich π/6. Beide passen zusammen, wenn die Brannen-Phase der **halbe** Kreiswinkel ist (θ = 2δ), nicht bei δ = −θ. Dabei tritt eine Spiegelung
  r → 2 − r (H245) auf; ob sie stört, gehört zu Teil C.
- N3: Mit θ = 2δ liegen die Bäume bei θ_Re = π/3 (eine Kopie, Leck 0) und θ_Im = π/6 (Leck-Maximum), und die Summe der Leck-Energien beider Sektoren ist
  für jeden gemeinsamen Versatz konstant: sin²(π/2 − 6φ) + sin²(π − 6φ) = 1. φ wäre dann eine exakt flache Richtung der Leck-Energie (passt zu H221),
  aber dadurch nicht festgelegt.
- N4: Mit halbem Winkel ist (r_k − 1)² = 1 + cos(θ − θ_k) = ½|u_θ + u_{θ_k}|², und K = ⅔ gilt identisch, wenn Skalar und normierte Überlagerung
  (u_θ + u_{θ_k})/√2 gleich gewichtet sind. Das ersetzt die Setzung w = √2 durch eine Normierung (weiterhin gesetzt).

## Tests und Kriterien
**Teil A (blind): Spin-Lift.** Berechne S(θ) numerisch (Intertwiner der beiden Clifford-Mengen, stetig fortgesetzt ab S(0) = 1) und den Erzeuger
G = S′Sᵀ.
- A1: Existiert S(θ) orthogonal mit S γ_a(0) Sᵀ = γ_a(θ) für a = 1…7 und S γ₈ Sᵀ = γ₈ (Rest < 10⁻⁹)? Falls nur mit Vorzeichen bei γ₈ oder gar nicht:
  berichten, welche Variante existiert.
- A2: Holonomie S(2π). **Kriterium:** S(2π) = −1 stützt die Halbwinkel-Lesart, S(2π) = +1 stützt sie nicht.
- A3: Ladungsspektrum (Eigenwerte von G/i, falls G konstant ist; sonst der Verlauf). Halbzahlige Ladungen stützen, ganzzahlige nicht.
- A4: S(2π/3) und S(π/3) im Vergleich mit dem Kopien-Automorphismus ψ der Ordnung 3 (H138) und mit L(e₈), R(e₈).

**Teil B (blind): gemischte Relation.** Berechne für zwei Winkel die Operatoren L(u_β(eᵢ))L(u_α(eⱼ)) + L(u_β(eⱼ))L(u_α(eᵢ)).
- **Kriterium:** Gilt = −2δᵢⱼ[cos(α−β)·1 + sin(α−β)·E] mit einem festen Operator E, E² = −1? Dann ist die Kopplung zweier Kopien in der Feldgleichung
  eine komplexe Zahl mit Einheit E, und E wird mit L(e₈), R(e₈) und G verglichen.

**Teil C (blind): Halbwinkel an den Daten.** Mit S(θ) aus A die Auslese der drei Kopien für das mitgedrehte Feld F(θ) = S(θ)·F₀ bilden
(F₀ ∈ span{1, e₈}, der Kern aus H237) und prüfen, ob die drei Auslesen exakt die Brannen-Form 1 + √2 cos(δ + 2πk/3) mit δ = θ/2 (oder einem anderen
festen Vielfachen) haben, einschließlich der negativen Wurzel des Re-Sektors (H99) ohne Zusatzannahme.
- **Kriterium C:** exakte Brannen-Form mit δ = θ/2 aus dem Spin-Lift (Rest < 10⁻⁹) ⇒ „trägt“ für die Halbwinkel-Lesart. Form nur mit δ = ±θ ⇒ H238-Lesart
  bleibt, Halbwinkel widerlegt. Keine Brannen-Form ⇒ widerlegt.

**Teil D (blind): φ.** Parameterfreie ausgezeichnete Winkel der Konstruktion sammeln: Nullstellen, Extrema und Kreuzungen der Komponenten von S(θ)·1 und
S(θ)·e₈ in span{1, e₈}, in den drei Kopien und im Komplement, je für θ ∈ [0, 2π). Jeden als δ = θ/2 und als δ = θ lesen.
- **Kriterium D:** Treffer, wenn ein solcher Winkel δ_Im = π/12 − x oder δ_Re = π/6 − x auf 1 % von x trifft (|Δδ| < 4·10⁻⁴). Die Zahl der Kandidaten wird
  mitgezählt; Zufallserwartung = Kandidaten × Fensterbreite / Bereich. Ein einzelner Treffer bei Erwartung > 0,05 zählt nicht.
- Erwartung vorab: kein Treffer (N3: flache Richtung). Dann bleibt φ Messzahl, und der Befund ist, **warum** der Versatz gemeinsam ist.

**Zufallskontrolle:** Dieselben Rechnungen A–C für 200 zufällige Clifford-Kreise in ℝ¹⁶ (zufällig gedrehte 7 Ebenen, die die Clifford-Bedingung für jedes θ
erfüllen, soweit konstruierbar; sonst zufällige orthogonale Konjugation plus zufällige ganzzahlige Ebenengewichte). Berichtet wird, wie oft Holonomie −1 und
die Brannen-Form zufällig auftreten.

**Gesamturteil:** trägt = A2 (−1) und C erfüllt; trägt teilweise = eines von beiden; widerlegt = keines. Teil D wird getrennt gewertet.

## Werkzeuge
Python (numerisch, `k464_test_h247.py` → `k464_out.txt`); Wolfram unabhängig und exakt (`k464b_gegenprobe.wl` → `k464b_out.txt`: Erzeuger G symbolisch,
Holonomie exakt, gemischte Relation symbolisch). Qiskit nicht einschlägig (keine Schaltung). HDL-Vergleich nicht einschlägig.

## Gesetzt
Feldwert in 𝕊, Dirac-Prinzip (k452); e₈ fest als achte Richtung; i ↦ e₈ (H242); Kern span{1, e₈} als Startwert F₀; Auslese einer Kopie als Projektion;
Baumlagen und Zirkulantenbild der Leptonen (H173, H221, H245). Kopien = Generationen bleibt ungezeigt. OP1–OP5 bleiben offen.
