# Vorab-Notiz H509 · Legt eine Strom-Strom-Wirkung g⟨J, J⟩ den Winkel, das Vorzeichen und die Stärke der Kopplung der Generationen fest?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 17:07 MEZ, nach H508
die Karte „Strom-Strom-Wirkung (H509)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: kleines Modell.
Skript `k740_strom_strom_h509.py` (Python, numpy), Gegenprobe `k740b_gegenprobe.wl` (Wolfram). Nummern gegen main und offene PRs geprüft (keine offenen PRs;
H509/k740 nur als „nächste frei“ in `llm/Uebergabe.md`).

## Frage
H508: Der Strom der Feldgleichung zwischen zwei Generationen ist J_ab(θ) = ⟨U_a, Γ(θ) U_b⟩ = −cos(θ − θ_ab)(n_a × n_b); die Kopplung L(U_aU_b) aus H507 ist das
Symbol am eigenen Strom. Der Winkel θ_ab folgt nur aus der Regel „Symbol = Strom“. Ergibt sich diese Regel als Euler-Lagrange-Gleichung eines Strom-Strom-Terms
W_J = g⟨J, J⟩ in einer Wirkung, und legt der Term den Winkel θ_ab, das Vorzeichen und die Stärke der Kopplung fest?

## Aufbau
Feld ψ = Σ_k c_k U_k mit komplexen Amplituden c_k (S8: ein i; A ↦ iA wie k737/k738). Hermitescher Strom J^μ(θ) = Σ_{a,b} c̄_a c_b J^μ_ab(θ) (μ = 1…8, J_ab
antisymmetrisch ⇒ nur Im(c̄_a c_b) trägt). W_J = g Σ_μ J^μ J^μ. Variation nach c̄_a: M_ab = ∂W_J/∂c̄_a∂c_b-Anteil (linearisiert um einen Grundzustand c⁰).
Lagen (N), (G+), (G−); δ = π/12 und π/12 − φ. Zerlegung von M in S, T, C und Zirkulanten wie k737/k738; Kopien-Umlauf Π zyklisch.
Amplitudenklassen: (a) reell (S11: N̂ reell, Baum/Brannen-Amplituden o_k = cos(d + 2πk/3)); (b) gleiche Beträge mit Phasen 2πk/3 (ω-Zustand);
(c) Brannen komplex √m_k e^{i(δ + 2πk/3)} (geladene Leptonen, Register-δ); (d) zufällig komplex (≥ 10³ Ziehungen).

## Vorwissen geprüft
- H508 (k739): J_ab(θ) = −cos(θ − θ_ab)(n_a × n_b) exakt; Strom = Projektion auf U_aŪ_b; Richtung folgt aus der Kopplung, θ_ab nur aus „Symbol = Strom“.
- H507 (k738): L(U_a)L(U_b) = L(U_aU_b), äquivariant, S 5/9 + Ũ 4/9 (Dublett-Summe), T, C null. H506, H505: siehe dort.
- **W1 enthält einen Strom-Strom-Term:** Einstein–Cartan-Torsion, L_4f = +(3/16)κ j·j nach Entscheidung des Autors vom 6.11.2026 (r01.2, `notes/research/v4_10_0_r01/README.md`
  Zeilen 7–9; Methoden `w1_holst_frame_maps_2026_11_22/Methoden_Notiz.md:16`). Dort ist j der axiale Raumzeit-Strom der Weyl-Felder, ohne Generationsindex
  (H507-Fundstelle: W1 Ein-Feld-Wirkung). r82.4: Paarungskanal abstoßend.
- H258 :32–34: Lesart „Kopplung an einen Noether-Strom des Kopienkreises“. H390: „kein Noether-Satz“.
- H245/S11: N̂ reell (Setzung). Gesamtbild: OP4, Mastermodell. Zurückgestellte Ideen: kein Auslöser.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** Linearisiert ist M_ab = 2g Σ_μ J⁰^μ ⟨U_a, Γ_μ U_b⟩ + (Term aus der Variation des Stroms selbst); der erste Teil ist die Kompression
  von L(u_θ(J⁰)), also „Symbol = Strom“. Numerisch bestätigen und den zweiten Teil getrennt ausweisen (Rest < 10⁻¹²).
- **K1 (blind): Verschwindet der Strom für die Amplituden des Bestands?** ‖J⁰‖ für die Klassen (a)–(d). Erwartet nach Antisymmetrie: (a) J⁰ = 0 exakt. Berichtet wird,
  welche Klassen J⁰ ≠ 0 geben und wie J⁰ von δ abhängt.
- **K2 (teilweise nicht blind): Winkel.** Stationäre Punkte von W_J in θ (je Kopie eigenes θ_c, und gemeinsames θ): Liegen sie bei θ_ab(c) mod π, Maximum oder Minimum
  je nach Vorzeichen von g? Für ein gemeinsames θ: wo liegt der stationäre Punkt bei (b), (c)?
- **K3 (blind): Kopplung, Vorzeichen, Stärke.** Zerlegung von M in S, T, C, Ũ (T, C < 10⁻¹² gefordert), Äquivarianz (Rest < 10⁻¹²), Träger (Kante gegenüber?).
  Vorzeichen des S-Anteils bei g = +3κ/16 (W1-Vorzeichen) im Vergleich zum Vorzeichen von L(U_aU_b) in k738; ob die Stärke außer g und |c|² eine Zahl enthält.
- **K4 (Fundstellen):** Wird der axiale Strom j von W1 im Bestand auf den Kopien-/Generationsstrom abgebildet (Wörterbuch Raumzeit-Index ↔ Im 𝕆-Richtung, Flavor-Struktur
  des 4f-Terms)? Wörtlich mit Datei:Zeile.

## Urteil, vorab festgelegt
- **trägt:** J⁰ ≠ 0 für eine Amplitudenklasse des Bestands, K2 gibt θ_ab, K3 erfüllt (nur S + Ũ, äquivariant) mit festem Vorzeichen, **und** K4 findet die Abbildung des
  W1-Terms auf den Generationsstrom.
- **trägt teilweise:** K2 und K3 erfüllt, aber der Term steht im Bestand nur als Raumzeit-Strom ohne Abbildung auf die Generationen (K4 leer), oder Vorzeichen bzw. Stärke
  bleiben frei.
- **widerlegt:** J⁰ = 0 für alle Amplituden des Bestands und keine komplexe Amplitude im Bestand; oder der stationäre Punkt liegt nicht bei θ_ab; oder T bzw. C > 10⁻⁶.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Lage (N) (S4), B4, Orientierung (L/R-Bit). Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Der Test könnte die Stärke der θ₁₂-Störung (Teil von Z4 bzw. der Setzung H261) berühren, wenn K3 eine Zahl ohne freie Konstante gibt;
sonst ändert er die Zahl der Einträge nicht.
