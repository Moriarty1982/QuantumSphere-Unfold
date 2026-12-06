# Ergebnis H509 · Eine Strom-Strom-Wirkung g⟨J, J⟩ enthält „Symbol = Strom“ als einen Teil, bringt aber über die Variation des Stroms T und C herein; der Winkel θ_ab folgt nicht

Datum 06.12.2026. Anlass: Wahl des Autors nach H508 (06.12.2026, 17:07 MEZ, Karte „Strom-Strom-Wirkung (H509)“). Vorab `Vorab_H509.md` (Commit 7642192 auf dem
Thread-Zweig, vor der Rechnung; unverändert). Rechnung `k740_strom_strom_h509.py` mit Ausgabe `k740_out.txt` und `k740_err.txt` (leer; Python, numpy, etwa 5 s),
Gegenprobe `k740b_gegenprobe.wl` mit Ausgabe `k740b_out.txt` (Wolfram Language über den Wolfram-Evaluator, exakt bei (N), δ = π/12, θ = π/5; von Hand übertragen),
Fundstellen `k740_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: Sonnet-Subagent. H509 gehört zu keiner Runde
(nächste v5-r32).

## Urteil: widerlegt (Klausel „T bzw. C > 10⁻⁶“)
- Die volle Linearisierung M = ∂²W_J/∂c̄∂c der Strom-Strom-Wirkung hat zwei Teile. **Teil 1** ist genau „Symbol = Strom“ (−2g·i·Kompression von L(u_θ(X))) und
  enthält nur S und Ũ (T, C < 10⁻³³), äquivariant. **Teil 2** (Variation des Stroms selbst, 2g Σ_μ v_μ v_μ†, v_μ = J_μ c) hat T- und C-Anteile (etwa T 0,3, C 0,2) und ist
  auch dort ungleich null, wo der Strom verschwindet. In der Summe stehen T und C bis 0,29 bzw. 0,18 (Brannen komplex) und 0,0025 bzw. 0,038 (ω-Zustand), weit über 10⁻⁶.
- Dazu: Für reelle Amplituden (S11, N̂ reell; Baum und Brannen reell) ist der Strom exakt null (K1, Wolfram gleich). Ein gemeinsames θ wird im ω-Zustand nicht gewählt
  (W konstant), im Brannen-Zustand nur der Winkel der stärksten Kante. θ_ab je Kopie folgt nur mit eigenem θ_c je Kopie, und dort trivial aus W_c ∝ cos²(θ − θ_ab).
- K4: Der Vier-Fermion-Term von W1 (L_4f = +(3/16)κ j·j, r01.2) trägt einen Raumzeit-Strom, summiert über die 16 Zustände einer Generation, ohne Generations- oder
  Kopienindex. Eine Abbildung auf J_ab steht nicht im Bestand.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K0 | Hesse = Teil 1 + Teil 2 (Rest ≤ 1,8·10⁻¹⁴; Wolfram exakt 0). Teil 1 = −2g·i·Kompression L(u_θ(X)), X = −iJ reell (Rest 3,6·10⁻¹⁵). Teil 2 = 2g Σ v v†, positiv semidefinit. | exakt |
| K1 | (a) reell: J = 0 exakt. (b) ω-Zustand: ‖X‖ = 1/√2 für alle θ, δ. (c) Brannen komplex: ‖X‖ 0 bis 0,433 (π/12), 0,025 bis 0,399 (π/12 − φ); Phase δ fällt heraus, Abhängigkeit nur über die Beträge. (d) zufällig: stets ≠ 0. | exakt / gerechnet |
| K2 | Je Kopie: Max bei θ_ab mod π (trivial, cos²). Gemeinsames θ: (b) W = g/2 konstant; (c) stationär bei 2θ = arg Σ κ_e² e^{2iθ_e}, bei π/12 Max 150° = θ der Kante (2,0), bei π/12 − φ 145,352° (0,113° neben θ_(2,0)). | exakt |
| K3 | Teil 1: S + Ũ, T, C < 10⁻³³, äquivariant (≤ 4,4·10⁻¹⁵), H1 = 2gκ_e cos²(θ − θ_ab)·R_ab; bei g = +3κ/16, κ_e > 0 gleiches Vorzeichen wie L(U_aU_b) (k738). Vorzeichen = sign(g)·sign Im(c̄_a c_b) (Orientierung der Phasen). Stärke nur g, |c|², Im(c̄_a c_b), Faktor 2. Teil 2 und Summe: T, C > 10⁻⁶. | gerechnet |
| K4 | W1-Strom j^a = Σ_s ψ_s†σ̄^aψ_s (16 Zustände einer Generation, `v4_10_0_w1/Wirkung_W1_Dixon_U1.md:8, :36`); kein Generationsindex, kein Wörterbuch Lorentz-Index ↔ Im 𝕆. | Wortlaut |

## Was das heißt
1. **„Symbol = Strom“ ist nicht die Euler-Lagrange-Gleichung eines Strom-Strom-Terms.** Ein Term g⟨J, J⟩ gibt die Regel aus H508 nur als ersten Teil. Der zweite Teil
   (der Strom hängt selbst vom Feld ab) ist eine Austauschkopplung v v†, die T und C enthält. Wer nur Ströme will, müsste den zweiten Teil weglassen, also das Feld im Strom
   festhalten (Hintergrund- oder Mittelfeld-Lesart). Das ist eine weitere Setzung, keine Herleitung.
2. **Der Strom braucht komplexe Amplituden.** Mit den reellen Amplituden des Bestands (S11) verschwindet er; die Kopplung käme dann allein aus Teil 2, also mit T und C.
3. **Vorzeichen:** Im ersten Teil folgt es aus g und der Umlaufrichtung der Phasen (Im c̄_a c_b), nicht aus einer festen Zahl. Mit dem W1-Vorzeichen (g > 0) und
   positivem Umlauf hat es das Vorzeichen von L(U_aU_b). **Stärke:** keine Zahl außer g und den Amplituden.
4. **Winkel:** θ_ab folgt nicht aus der Wirkung, nur wenn jede Kopie ihren eigenen Winkel hat, und dann schon aus H508.
5. OP4 bleibt offen und wird nicht als geschlossen dargestellt.

## Hergeleitet / gesetzt / nur umbenannt / rückwärts bestimmt / nicht blind
- Hergeleitet (exakt): Zerlegung der Hesse in Teil 1 und Teil 2; J = 0 für reelle Amplituden; Vorzeichen von Teil 1 = sign(g)·sign Im(c̄_a c_b).
- Gesetzt: Hermitesche Form W = g|J|² (statt J·J ohne Konjugation, das kehrt das Vorzeichen von g um; Wahl des Subagenten, offen), Amplitudenklassen, eigenes θ je Kopie.
- Nur umbenannt: nichts Neues.
- Rückwärts bestimmt: nichts.
- Nicht blind: K0 (Teil 1 erwartet), K2 je Kopie. Blind: K1, K2 gemeinsam, K3, K4.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Die Stärke der θ₁₂-Störung wird nicht berührt (keine Zahl außer g). Register unverändert.

## Grenzen
- Wolfram nur bei (N), δ = π/12, θ = π/5 (symbolisches θ zu langsam); eine Wolfram-Antisymmetrieprobe blieb als unvereinfachte Wurzelsumme stehen (Python 2·10⁻¹⁶).
- Brannen-Amplituden r_k = 1 + √2 cos(d + 2πk/3) mit d = δ der Lage; Phasen e^{i(δ ± 2πk/3)} als Lesart.
- Fundstellen durch Stichwortsuche; H281–H295 nur stichprobenhaft.

## Mögliche nächste Frage (nicht gerechnet)
Gibt es im Bestand einen Grund, den Strom als festen Hintergrund zu behandeln (Mittelfeld: Teil 2 fällt weg), etwa weil der Strom aus dem Kern oder einer anderen Kopie
kommt als das gekoppelte Feld? Dann bliebe genau „Symbol = Strom“ mit S + Ũ.
