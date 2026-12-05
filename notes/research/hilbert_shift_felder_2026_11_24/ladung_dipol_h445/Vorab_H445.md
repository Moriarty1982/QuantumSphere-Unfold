# Vorab H445 · Ladung und Dipol getrennt: Welcher Teil sieht den Chiralitätssprung, und trägt er eine Kraft?

Datum 04.12.2026, vor der Rechnung festgeschrieben. Rechnung k675 (Python, Qiskit), Gegenprobe k675b (Wolfram). Anlass: Entscheidung des Autors auf der Karte nach H444
(„Ladung und Dipol trennen“). Strang „Leck M ↔ T“ (H436, H438–H444).

## Frage
H444 (nachträglich): Die Felder des Strangs seit H441 kommen aus dem Tensor-Bilinear ψ̄σ^{μν}ψ (Dipolmoment), gekoppelt aber mit der Ladungsnorm κ = α und 1/r. Trennt man sauber
Ladungsfeld (Vektorstrom ψ̄γ^μψ, Coulomb) und Dipolfeld (Tensor-Bilinear mit dem Faktor der Gordon-Zerlegung): Welcher Teil sieht den Chiralitätssprung (H = mX)? Trägt dieser Teil
eine Bindung mit festem Vorzeichen, und was bleibt von der Länge α/(m₁ + m₂) (1,41 fm für zwei Elektronen) aus H443?

## Hypothese
Die Ladungsdichte ψ†ψ ist im Chiralitätsraum die Eins: Sie vertauscht mit H = mX und sieht den Sprung nicht (Coulomb, erste Ordnung, spinunabhängig, kein Leck). Den Sprung sieht nur der
Dipolteil. Die Gordon-Zerlegung legt seinen Faktor fest (Moment e/(2m), Magneton), das Abstandsgesetz ist das Dipolgesetz ∝ 1/r³. Die Leck-Bindung zweiter Ordnung skaliert dann wie
J²/m ∝ α²/(m⁵r⁶) (van-der-Waals-artig), und die Länge aus H443 wird zu einer Länge der Ordnung α^{1/3}/m statt α/m.

## Vorwissen geprüft
- H441 (Lesart Punktquelle, κ = α, ℓ = α/(2Γ)), H442 (chirale Drehung = Dualitätsdrehung; Bindung −J²/(2(Γ₁ + Γ₂))), H443 (E = −Y⊗σ, B = X⊗σ, H = mX, Kopplung (κ/r)(X₁X₂ + Y₁Y₂)(σ₁·σ₂),
  Länge α/(m₁ + m₂), Bindung 2. Ordnung bei positiver Energie abstoßend), H444 (Triplett bindet, Leck in der Summe sichtbar; Tensor = Dipolfeld).
- H296 (Feldtensor = Erzeuger der Wandalgebra), H270/H247 (Spinor, Dirac nativ). Gordon-Zerlegung und Dipolgesetz sind Lehrbuch, nicht Bestand.

## Rechnung
- **T1 Gordon-Zerlegung:** ψ̄γ^μψ = Konvektionsteil + (1/2m)∂_ν(ψ̄σ^{μν}ψ) symbolisch für ebene Wellen/Wellenpakete prüfen; daraus Magnetisierung M und Polarisation P mit Faktor
  (e/2m). Im Chiralitätsraum {L, R} ⊗ Spin: ψ†ψ, M, P als Operatoren; Vertauschung mit H = mX.
- **T2 Ladungsteil:** Kopplung zweier Ladungen e₁e₂/(4πr) als Operator: vertauscht mit H₀? Erste und zweite Ordnung, Spinabhängigkeit.
- **T3 Dipolteil:** Dipol-Dipol-Kopplung W_D = (Faktoren aus T1)·[σ-Struktur mit Tensor 3(·r̂)(·r̂) − (·)]/r³ für magnetischen (X-Teil) und elektrischen (Y-Teil) Anteil; im Zwei-Paar-Raum
  wie H443 (Sektor beider positiver Energie, Paarzweig, Mischsektor). Erste Ordnung, zweite Ordnung (Vorzeichen, Koeffizient, Mittel über Richtungen r̂ und Spins), Exponent in r.
  Qiskit-Kontrolle (exakte Diagonalisierung).
- **T4 Länge:** Abstand, an dem die Dipolkopplung die Lücke 2m erreicht; Vergleich mit 1,41 fm (H443), Compton-Länge 1/m und klassischem Radius α/m. Zahlen für e, μ, τ.

## Kriterien
- **K1 (Trennung ohne Wahl):** Gordon-Zerlegung legt beide Teile und den Faktor des Dipolteils fest; der Ladungsteil vertauscht exakt mit H = mX (sieht den Sprung nicht).
- **K2 (Leck trägt Kraft):** Der Dipolteil gibt im Sektor positiver Energie eine Bindung zweiter Ordnung mit festem Vorzeichen (anziehend), nach Mittel über Richtungen und Spins.
- **K3 (Skala):** Länge allein aus α und m, mit festem Koeffizienten und Exponent.

## Urteil (festgelegt)
- **trägt:** K1, K2 und K3 erfüllt.
- **trägt teilweise:** K1 erfüllt, K2 oder K3 verfehlt.
- **widerlegt:** K1 verfehlt (Trennung braucht eine Wahl, oder der Ladungsteil sieht den Sprung doch).
- Nicht blind: Gordon-Faktor e/(2m), Dipolgesetz 1/r³, Vertauschung ψ†ψ mit mX (Lehrbuch bzw. aus H443 ablesbar). Blind: Vorzeichen und Koeffizient der Bindung zweiter Ordnung des
  Dipolteils nach Richtungs- und Spinmittel, die Rolle des elektrischen Dipolteils (Y), die Länge.

## Seed-Liste
Kein Eintrag kann sinken. Ziel: die Lesart „Punktquelle mit κ = α“ (H441) als Setzung des Strangs ablösen. Gelingt das, bleibt die Zahl gleich, der Strang hat eine Setzung weniger.
