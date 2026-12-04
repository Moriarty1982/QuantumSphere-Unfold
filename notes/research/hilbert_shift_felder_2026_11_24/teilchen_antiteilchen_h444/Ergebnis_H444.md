# Ergebnis H444 · Bindet ein Teilchen-Antiteilchen-Paar über den Chiralitätssprung, und bleibt das Leck in der Summe unsichtbar?

Datum 04.12.2026. Vorab: `Vorab_H444.md` (Commit 2ada01d6, vor der Rechnung). Rechnung `k674_paar_h444.py` → `k674_out.txt` (Python, sympy, numpy, Qiskit),
Gegenprobe `k674b_gegenprobe.wl` → `k674b_out.txt` (Wolfram über MCP), Commit 6b3b8beb. Python, Qiskit (Abweichung 6e-13) und Wolfram (symbolische Differenzen exakt 0)
stimmen überein. Die Wolfram-Ausgabe ist zusammengezogen abgelegt (Dateikopf); Warnungen nur Symbol::undefined2, MinValue::lpsub, General::messages.

## Urteil: trägt teilweise (K1 und K2 erfüllt, K3 verfehlt)

Ein Teilchen-Antiteilchen-Paar bindet, aber nur im Triplett, und die Bindung kommt aus der ersten Ordnung, nicht aus dem Leck. Beide Lesarten geben dasselbe Vorzeichen. Das Leck
bleibt in der Summe beider Felder nicht unsichtbar: Die Energien der Partner schwanken im Gleichtakt, nicht gegeneinander.

## Antwort auf die Frage des Autors
1. **Bindet das Paar?** Ja, im Triplett (Spins parallel, σ₁·σ₂ = +1). Lesart Dirac-See: Teilchen und Loch sind bei gleichen Massen entartet, die Kopplung spaltet sie in erster
   Ordnung, −2α/r (Triplett) bzw. 0 und +6α/r (Singulett). Lesart Ladungskonjugation: −α/r im Triplett, genau Coulomb mit Faktor 1; +3α/r im Singulett. Die Bindung zweiter Ordnung
   (das eigentliche Leck aus H440–H443) bleibt in Lesart C abstoßend (+s²x²/(2M)).
2. **Ist das Leck in der Summe unsichtbar?** Nein. Die Energie je Partner schwankt im Gleichtakt (u₁ = u₂ exakt), nicht gegeneinander; es fließt keine Energie von einem zum anderen.
   Die Summe ist nur in Sonderfällen konstant (null durch Aufhebung), je nach Spinzustand und Lesart. E × B ist für ruhende Paare immer null und pendelt daher nie.

## Befunde in Zahlen
- **T1 (Lesart A):** Sektor {|+−⟩, |−+⟩}: [[D − sx, sx], [sx, −D − sx]], E = −sx ± √(D² + s²x²) (wie H443), D = m₁ − m₂, x = α/r. Gleiche Massen: Triplett {−2x, 0}, Singulett {0, 6x}.
  Ungleiche Massen: erste Ordnung −sx, zweite ±s²x²/(2|D|). Gesamtenergie im Loch-Bild 2m − 2x, positiv nur für r > α/m.
- **T2 (Lesart C):** C = iγ² reell, symmetrisch, Cγ^μ*C⁻¹ = −γ^μ. Die Bilineare E, B des C-Bilds sind als c-Zahlen gleich denen des Originals; das Vorzeichen −E, −B des Antiteilchens kommt
  nur aus dem Fermionen-Feldoperator (Tensor C-ungerade). Damit H_C = H₀ − W, E₊₊ = M − sx + s²x²/(2M); Vernichtungskanal im Zwei-Zustands-Modell nicht darstellbar.
- **T3:** ⟨E₁⟩ = ⟨E₂⟩ = 0, B_i = ⟨X⟩⟨σ_i⟩, u₁ − u₂ ≈ 1e-15 (Korrelation +1). A, ↑↑, Start |+−⟩: B₁z = cos 2xt, B₂z = −cos 2xt, u₁ = u₂ = cos² 2xt. Summe mit Antiteilchen-Vorzeichen
  (B₁ − B₂): 4cos² 2xt; roh: 0. In C ist es für ↑↑ und ↑↓ gerade umgekehrt.
- **T4 (e⁺e⁻):** r = 100 fm: Coulomb −14,40 keV, C-Triplett −14,30 keV, A-Triplett −28,80 keV, C-Singulett +44,1 keV. Bei r = α/(2m) = 1,409 fm ist x = 2m, Störungsreihe ungültig.
  μ⁺μ⁻ und τ⁺τ⁻ analog (Längen 6,81·10⁻³ fm, 4,05·10⁻⁴ fm).

## Kriterien
| | Ergebnis |
|---|---|
| K1 Lesart ohne Wahl | **erfüllt (Vorzeichen):** A und C geben beide Bindung im Triplett, Abstoßung im Singulett; Faktor verschieden (A 2, C 1 bei gleichen Massen). C braucht das Fermionen-Vorzeichen des Feldoperators (Standard der Feldtheorie, kein Bestandsbaustein) |
| K2 anziehend | **erfüllt:** Triplett, festes Vorzeichen, kein freier Faktor (Lesart C positive Gesamtenergie, Lesart A für r > α/m) |
| K3 Leck unsichtbar | **verfehlt:** u₁ = u₂ im Gleichtakt; Summe nur durch Aufhebung konstant, abhängig von Spin und Lesart |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt, drei Werkzeuge): Spektren beider Lesarten; C-Verhalten der Bilineare; H_C = H₀ − W; Gleichtakt der Partnerenergien.
- **Gesetzt bleibt:** Lesart Punktquelle mit κ = α (H441); für Lesart C das Fermionen-Vorzeichen.
- **Nachträglich (wichtig, nicht in der Vorab-Notiz):** Die Felder dieses Strangs kommen aus dem Tensor-Bilinear ψ̄σ^{μν}ψ. Das ist das Feld des magnetischen und elektrischen
  Dipolmoments, nicht das Feld der Ladung (die kommt aus dem Vektorstrom ψ̄γ^μψ). Deshalb ist die Kopplung eine Spin-Spin-Kopplung (σ₁·σ₂): Triplett gebunden, Singulett abgestoßen.
  Im echten Positronium binden beide Spinzustände über Coulomb, der Spin gibt nur die kleine Hyperfeinaufspaltung (~α⁴m, Triplett höher). Hier liegt das Triplett tiefer, mit Aufspaltung
  4α/r. Die Lesart „Punktquelle mit κ = α“ aus H441 passt also nicht zu Dipolfeldern; für Dipole fiele die Kopplung wie 1/r³ ab, mit dem magnetischen Moment statt α.
- **Nicht blind:** Mischsektor-Formel und Entartung (H443). Blind waren Lesart C, das C-Verhalten und T3.

## Bilanz H436 bis H444 (Strang „Leck M ↔ T“)
H436, H438, H442 widerlegt; H439, H440, H441, H443, H444 trägt teilweise. Die offene Wahl ist gewandert: Vorzeichen → Abstandsprofil → Γ → Art des Sprungs → Vorzeichen je Energiezweig →
(jetzt) **Art der Quelle**. Der Nachtrag zu H444 zeigt, dass der Strang seit H441 Ladung (Punktquelle, κ = α) und Dipolfeld (Tensor-Bilinear) zusammengelegt hat. Ein sauberer nächster
Schritt trennt beides. Ob das Ziel selbst gesetzt ist: Die Λ-Skala (r56) ist nicht berührt.

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg; Lesart A/C und das Fermionen-Vorzeichen werden nicht übernommen.
