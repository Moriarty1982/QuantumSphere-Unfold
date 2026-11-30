# Vorab-Notiz H304: Legt die Zähl-Lesart den Exponenten der Frame-Planck-Länge fest?

**Stand:** 30. November 2026, vor der Rechnung festgeschrieben. **Erkundung, überwiegend nicht blind:** Die Grenzwerte für große Flächen
stehen analytisch fest (unten vorgerechnet). Blind ist nur der Teil zu endlichen Flächen.
Anlass: Marc, 30.11.: „ja aber was ändert sich, wenn wir annehmen das die länge beim photon kleiner wäre“ → Vorschlag, aus der Zählung den
Exponenten zu bestimmen; Marc: „mach das“.

## Vorwissen geprüft
- `thm:planck-photon` (Companion, Teil v470/10): ℓ_P^(photon) = γ_L^(−3/2) ℓ_P^(matter) aus k(ħ) = 1, k(G_N) = 2, k(c) = 0 (r19); Status r24: gemeint ist R.
- r63.1 (H47, `notes/research/v4_10_0_r63_r64/`): γ löst Σ_j g(j) e^(−2πγ√(j(j+1))) = 1; nur j = ½ (T): γ_min = ln2/(π√3);
  alle Spins mit g = 2 (M): γ_BI = 0,2375330; γ_BI/γ_min = γ_L = 1,864700. P trägt keine Zählung.
- r64.1(b): In der Zähl-Lesart steckt der Frame-Unterschied ganz in γ; ħ, G_N, ℓ_P gehen in beide Zählungen gleich ein. γ_L^(−3/2) benutzt
  das Zählverhältnis ein zweites Mal (nicht gestützt, nicht widerlegt).
- H82 (Vorab-Notiz `predictions/Vorab_Notiz_H82_Massen_zweite_Lesart.md`, r85.1): zweite Lesart gibt ℓ_P mit √γ; H82b: passt nicht zu r19 (½ statt 3/2).
- H83: keine der drei Regeln trifft k(G_N) = 2.
- k525–k527: ℓ_P geht in keine Zeile des Registers v5.7.0 ein.

## Aufbau
Horizont mit fester physikalischer Fläche A (Fläche quer zur Boost-Richtung ist invariant). Flächenspektrum A = 8πγℓ_P² Σ_i √(j_i(j_i+1)).
Frame X zählt N_X(A) Zustände mit seiner Regel (T: nur j = ½, g = 2; M: alle j, g = 2). Zwei Lesarten, was „Planck-Länge eines Frames“ heißt:
- **L1 (Entropie-Zelle):** ein gemeinsames γ (Wert von M) für das Flächenspektrum; ℓ_X definiert durch S_X = ln N_X = A/(4ℓ_X²).
- **L2 (Flächenlücke):** jeder Frame nimmt sein eigenes γ_X so, dass S_X = A/(4ℓ_P²) (Bekenstein–Hawking in jedem Frame);
  ℓ_X definiert durch die kleinste Flächenlücke 8πγ_X ℓ_P² · √3/2 = 8πγ_M ℓ_X² · √3/2.

## Erwartung (analytisch, nicht blind)
ln N_X ≈ (γ_X⁰/γ)·A/(4ℓ_P²) für große A. Daraus
- L1: ℓ_T² / ℓ_M² = γ_BI/γ_min = γ_L, also ℓ_T = √γ_L · ℓ_M (**größer** im Dual-Frame).
- L2: ℓ_T² / ℓ_M² = γ_min/γ_BI = 1/γ_L, also ℓ_T = ℓ_M/√γ_L (**kleiner** im Dual-Frame).
In beiden Lesarten Betrag des Exponenten ½, nie 3/2. Der Ruheframe R und der Lichtpunkt P tragen keine Zählung; für sie liefert die Zählung
keinen Wert (jede Zuweisung wäre eine Setzung, etwa geometrisches Mittel über die Rapidität).

## Kriterium
- **trägt**, wenn die exakte Zählung für große A das Verhältnis der Steigungen von ln N mit γ_L auf < 10⁻³ trifft (Exponent |½|) und die
  Korrekturen für endliche A den Exponenten nicht in Richtung 3/2 verschieben (Abweichung des lokalen Exponenten < 0,05 für A/(4ℓ_P²) ≥ 50).
- **widerlegt**, wenn der Exponent aus der Zählung messbar von ½ abweicht oder 3/2 erreicht.
- Blind ist nur die Größe der Korrekturen bei endlichem A.

## Folge, vorab festgelegt
- Trägt: thm:planck-photon (3/2) bekommt aus der Zählung keine Stütze; H82 (½) passt zur Zählung. Ob ℓ_P beim Dual-Frame kleiner oder größer
  ist, hängt an der Lesart (L1/L2), nicht an einer Rechnung; das wird Marc als Weggabel vorgelegt. Für R/P keine Aussage.
- Register v5.7.0 unverändert (keine Zeile enthält ℓ_P).

Werkzeuge: Python `k528_zaehlung_planck.py` (exakte Zählung auf feinem Gitter), Wolfram-Gegenprobe `k528b_gegenprobe.wl` (γ-Werte, Grenzverhältnisse
symbolisch/numerisch). Vergeben: H304, k528.
