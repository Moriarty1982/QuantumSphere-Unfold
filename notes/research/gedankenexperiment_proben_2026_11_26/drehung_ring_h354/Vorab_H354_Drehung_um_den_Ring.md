# Vorab H354 (k582): Hält die Drehregel aus k581 auf der echten Lichtlinie?

Stand 02.12.2026, vor jeder Rechnung zu diesem Test. Anlass: Erkundung k581 (nachträglich) gab mit drei Annahmen 1/β = 2 − arctan(3/√2)/(2π),
β = 0,5494175. Der Autor wählte am 02.12.2026 „Gründe suchen, dann blind H354“.

## 1. Gründe gesucht (Bestand, vor der Rechnung)

| Annahme aus k581 | Stand im Bestand | Urteil |
|---|---|---|
| (i-a) Ring = Hopf-Schicht mit r/R = β | Companion `18_op1_op2_mathematics.tex`: β_sym = sin(θ_H/2); die Faser-Torus-Schicht über θ_H hat |z₂| = sin χ, χ = θ_H/2; stereographisch ist r/R = sin χ exakt (hier nachgerechnet: r/R = sin χ, R = sec χ, r = tan χ). | **hergeleitet** (aus Companion + Projektion) |
| (i-b) Schlauchradius = 1 Wandeinheit | Im Bild ist der Schlauch die gestreckte Sphäre mit Radius 1 (Mitte bei P). Dass dieser Radius die Wandeinheit 1/m ist, steht nirgends; in stereographischen Einheiten wäre r = tan χ, und dann ergäbe die Regel β = 0,835 (kein Treffer). H283: die Wand hat keine eigene Länge, nur 1/m. | **gesetzt** (Identifikation Sphärenradius = 1/m) |
| (ii) Spiegelrichtung dreht mit K = 2 längs des Rings | K = 2 ist Setzung u² = 0 (H276/H280); dass die Tiefe der Wand längs der Ringachse A–B läuft, ist die Gleichsetzung aus H348/H353 (Linie = Wandtiefe). | **gesetzt** (zwei alte Setzungen) |
| (iii-a) Vorzeichen −2 arctan(3/√2) | Die glatte Torus-Klebung des Bestands ist τ₀ = ψ_A − ψ_B = −2 arctan(3/√2) (`ring_klebungen_3d_bild.py`, Fall c). Das Vorzeichen folgt aus der Geometrie, wenn Kräuselung und Lichtlinie denselben Drehsinn haben; der relative Drehsinn ist nicht festgelegt (Gegensinn gäbe β = 0,4587). | **teilweise** (Vorzeichen aus Geometrie, Drehsinn gesetzt) |
| (iii-b) Gesamtdrehung 8π, also 4 volle Drehungen | Die Spiegelrichtung kehrt nach 2π zurück (Erzeuger orientiert, H280: e^{−θ i/2} j e^{θ i/2}). Bedingung K·L ≡ τ₀ mod 2π hat die Lösungen 2/β = k − arctan(3/√2)/π. k = 2 gibt β > 1, k = 3 gibt β = 0,7577, k = 4 gibt 0,5494. Die Schichten χ und 90° − χ sind in S³ gleichwertig (Tausch z₁ ↔ z₂); wählt man den Grundbereich χ ≤ 45° (β ≤ 1/√2), ist k = 4 die kleinste Lösung. | **Auswahlregel nachträglich formuliert**, aber eindeutig |

Ergebnis der Suche: (i-a) ist hergeleitet, (iii-b) lässt sich als eindeutige Auswahl schreiben (Periode 2π, kleinste Lösung im Grundbereich), (iii-a)
hat ein geometrisches Vorzeichen. Ohne Grund bleiben (i-b) Sphärenradius = Wandeinheit, (ii) K = 2 längs der Ringachse und der gleiche Drehsinn. Die
Auswahlregel in (iii-b) wurde nach Sicht der Zahl formuliert und zählt nicht als Befund.

**Keine Messung trennt den Kandidaten vom Zählpostulat:** Δβ = 1,2·10⁻⁵ absolut entspricht etwa 0,5 MeV in m_W; vom Wert ½ ln 3 trennt er sich um etwa
5 MeV. Ein blinder Test muss daher strukturell sein.

## 2. Feste Regel R (wird hier festgeschrieben)
- R1: Ring = Torus mit Schlauchradius r = 1 und Ringradius R = 1/β (Hopf-Schicht, (i-a) + (i-b)).
- R2: Die Spiegelrichtung dreht mit K = 2 je Längeneinheit **längs des Weges der Lichtlinie** (Bogenlänge auf dem Torus).
- R3: Die aufgesammelte Drehung ist gleich τ₀ + 2πk (τ₀ = −2 arctan(3/√2), gleicher Drehsinn); gewählt wird die kleinste ganze Zahl k mit einer
  Lösung β ≤ 1/√2.
- Lichtlinie auf dem Torus wie H352/H353: Drehwinkel ψ(φ) aus der x³-Kurve (Ringwinkel φ proportional zu s, Hals vernachlässigt), Verdrehung w = 1
  (τ = 230,48°, Hopf-(1,1)-Kurve), linear in s aufgeteilt; ψ = 0 außen.

k581 hat statt der Bogenlänge den Umfang der Seele 2πR benutzt. Die Lichtlinie läuft aber auf der Oberfläche, wechselt zwischen innen und außen und
windet sich einmal um den Schlauch. Ob die Regel auf dem echten Weg hält, ist offen; das ist der blinde Teil.

## 3. Tests und Kriterien
- **T1 (blind):** Bogenlänge L(β) der Lichtlinie auf dem Torus aus R1; löse 2·L(β) = τ₀ + 2πk nach R3. Kriterium: β_T1 im m_W-Fenster
  [0,54907; 0,54978] ⇒ **trägt** (Regel hält auf der Linie); sonst **widerlegt** für die Linie (der Treffer aus k581 hängt dann an der Seele).
  Zusätzlich angegeben: Abstand zu β_sym und zu ½ ln 3.
- **T2 (nicht blind, Überschlag vorab im Kopf gemacht):** Selbstkonsistenz mit der Wand bei freiem K. K·2π/β = 8π − 2 arctan(3/√2) (Seele) und
  β = Lesart der Tiefe ½ ln 3 bei Rate K (H280: tanh(q d)/q bzw. tan, q² = 1 − K²/4). Ausgabe K_sc, β_sc, m_W. Erwartung aus dem Überschlag:
  K_sc ≈ 2 − 5·10⁻⁴, β_sc ≈ 0,54928. Nur verträglich, wenn K_sc im W-Fenster [1,99579; 2,00862] und β_sc im m_W-Fenster liegt.
- **T3 (Kontrolle):** Zufallskontrolle für T1 mit zufälligem Einlaufwinkel (gleichverteilt in (0°, 90°), gleiche Regel) ⇒ Trefferquote.

## 4. Folge (vorab festgelegt)
- Register bleibt beim Zählpostulat, egal wie T1 ausgeht. OP1 bleibt offen.
- Trägt T1: Kandidat als „Drehregel“ mit drei Setzungen ((i-b), (ii), Drehsinn) notieren; nächster Schritt wäre ein Grund für (i-b).
- Widerlegt T1: Kandidat k581 nur als Zahlennähe an der Seele festhalten; Strang „Grund für β aus dem Ring“ zur Ruhe vorschlagen.

## Vorwissen geprüft
H271 (½ ln 3 bei −0,68σ), H276/H277 (u² = 0 gesetzt), H280 (Kräuselung, K = 2, Lesart), H283 (Ganghöhe = π/m, keine Länge), H288 (Tiefe ½ ln 3 =
Rapidität von G), H348 (Linie = Wandtiefe, gesetzt), H352 (Ring, w = 1, Verdrehung 230,48°), H353 (π/β ≈ 2π/ln 3, Linie schichtblind), k581
(Erkundung), Companion `18_op1_op2_mathematics.tex` (β_sym = sin(θ_H/2)), `05_orbit_scan.tex` (bewachter Kern kein Hopf-Defekt).

## Werkzeuge
Python (`k582_test_h354.py`, numerische Quadratur und Nullstellen), Wolfram Language unabhängig (`k582b_gegenprobe.wl`, NIntegrate und FindRoot).
Qiskit und HDL nicht einschlägig.
