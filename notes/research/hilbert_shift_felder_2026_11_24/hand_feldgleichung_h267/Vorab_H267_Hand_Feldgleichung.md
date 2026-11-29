# Vorab H267 (k484): Legt die Feldgleichung die Hand fest, mit der das Flavor-i auf die Kopien-Richtungen wirkt?

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (09:17 MEZ) nach H266. Spur: Wirkt der Flavor-Index in der Feldgleichung
wie die Richtungen über L(·) (H247)? Dann wäre „gleiche Hand“ vorgegeben. Mit Opus. Nummern H267/k484 gegen `origin/main` (8a31535) geprüft.
**Einstufung:** T1 blind (die Vorzeichen der Koeffizienten von G auf Kern und Richtungen in Einheiten von L(e₈) sind nicht vorab ausgerechnet), T2 blind,
T3 nicht blind (H265 T4).

## Vorwissen geprüft
- **H247:** D_θ = ∂₀ + Σ L(u_θ(eᵢ))∂ᵢ + L(e₈)∂₈; Kopienwechsel S(θ) = exp(θG), G = −½L(e₈) − R(e₈), eindeutig. Kern und Richtungen laufen 3 : 1;
  reine Richtungsdrehung (L − R)/2, auf dem Kern null.
- **H266:** L(e₈) = R(e₈) auf dem Kern, L(e₈) = −R(e₈) auf den Richtungen; unter der Matrix-Konvention gibt „gleiche Hand“ (Flavor-i als L(e₈) auf den
  Richtungen) die Daten.
- **H265 T4:** Kernphase des Ladungssektors arg(C01 C12 C20) = −3δ_e; die Eigenwerte von C tragen die Brannen-Phase +δ_e (1 + √2ρ cos(δ_e + 2πk/3)).
  In C steht **ein** i für beide.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Idee
Der einzige Flavor-Vorgang in der Feldgleichung ist der Kopienwechsel S(θ), erzeugt von G. Schreibt man G auf Kern und Richtungen jeweils als Vielfaches von
L(e₈), erhält man ein Phasenverhältnis Kern : Richtung. Der Ladungssektor C hat mit einem einzigen i das Verhältnis −3δ : +δ. Wird das Flavor-i auf dem Kern
als e₈ gelesen (eindeutig, L = R dort), legt die Forderung „dasselbe Verhältnis wie in C“ fest, ob das Flavor-i auf den Richtungen als L(e₈) oder R(e₈) wirkt.

## Tests und Kriterien
- **T1 (blind):** Sedenionen: G auf dem Kern und auf Kopien-Richtungen als c_K·L(e₈) bzw. c_R·L(e₈); Werte und Vorzeichen von c_K, c_R; Verhältnis c_K/c_R.
- **T2 (blind):** Verhältnis Kern : Richtung, wenn das Flavor-i auf den Richtungen als L(e₈) bzw. als R(e₈) gelesen wird (bei θ = 2δ, H247); Vergleich mit C
  (−3 : +1).
- **T3 (nicht blind):** C: Kernphase −3δ_e und Eigen-Phase +δ_e mit demselben i.
- **Urteil:** **trägt**, wenn genau eine Lesart (L oder R auf den Richtungen) das Verhältnis von C trifft und diese Lesart „gleiche Hand“ ist (dann folgt die Hand
  aus der Feldgleichung und dem Ladungssektor; das Bit hängt danach nur noch an der Matrix-Konvention aus H266). **Widerlegt**, wenn die treffende Lesart die
  Händigkeitsregel ist. **Trägt teilweise**, wenn beide oder keine treffen.

## Werkzeuge
Python (eigene Cayley-Dickson-Sedenionen), Wolfram symbolisch. Qiskit und HDL nicht einschlägig.
