# Ergebnis H475 · Warum zählt M nur die Kern-Moden?

Datum 05.12.2026. Vorab `Vorab_H475.md` (Commit edcb8d3, vor der Rechnung). Rechnung `k705_nur_kern_h475.py` → `k705_out.txt` (Python, sympy/numpy),
Gegenprobe `k705b_gegenprobe.wl` → `k705b_out.txt` (Wolfram, exakt, n = 4). Modell: Opus.

## Urteil: widerlegt
Weder K1 noch K2 ist erfüllt. K3 (Kontrolle) bestätigt H363.

## Befunde
1. **K1 (Symmetrien) nicht erfüllt.** Für alle 15 Teilmengen von {c2 J_L, c3/c3′ J_B = ±1, c4 Kern-Stabilisator, c7 Zeitumkehr C} ist der Schnitt mit
   H_k für kein k ≥ 2 der Kern-Raum (n = 4, k ≤ 4; n = 8, k ≤ 3). Nur bei k = 1 geben c2 und c4 genau den Kern (trivial: Grad 1 = Koordinaten).
   - c4 (Stabilisator des Kerns, n = 4 so(2), n = 8 su(3)) lässt je Grad k + 1 Moden (Funktionen von x₀, x_e und ρ² der Richtungen), also k − 1 zu viele.
   - J_B, C und J_L sind Involutionen; sie halbieren grob, wählen aber keinen festen 2-dimensionalen Raum. Kombinationen mit C und J_B geben bei
     ungeradem k oft 0 (sie vertauschen z^k und z̄^k mit Vorzeichen i^k).
   - Wolfram bestätigt alle geprüften Dimensionen bei n = 4 exakt (k = 1..4: c2 2/5/8/13, c4 2/3/4/5, c3+c7 0/2/0/8, c2+c4 2/3/4/5).
2. **K2 (Grundzustand je Ladung) nicht erfüllt.** Die Regel „je G-Ladung q nur die Moden kleinsten Grades“ wählt außer den Kern-Moden (q = 3k/2) auch
   Richtungsmoden: schon bei k = 1 die Richtungs-Dubletts mit |q| = ½ (n = 4: 2, n = 8: 6 reelle Moden; Wolfram: Ladung von x₁ ± i x₃ ist ∓i/2),
   dazu q = 0, 1, 2 bei k = 2 usw. Die Kern-Moden sind je Grad die Spitze der Leiter (größte Ladung), nicht der Boden je Ladung.
3. **K3 (Kontrolle) erfüllt.** „Nur |q| = 3k/2“ gibt für alle geprüften k genau span(Re, Im w₀^k), in n = 4 und n = 8 (H363 bestätigt).

## Hergeleitet / gesetzt / nachträglich
- Hergeleitet (blind): keine Bestands-Symmetrie und keine Grundzustandsregel je Ladung wählt die Kern-Moden.
- Gesetzt bleibt C1 in der Form „M zählt je Grad nur die Moden größter G-Ladung“ (H363). Die Zahl 2 ist seit H474 hergeleitet.
- Nachträglich (nicht im Vorab): Die einzige trennende Größe ist die Ladung relativ zum Grad, |q| = 3k/2 (Höchstgewicht). Eine Regel der Form
  „Höchstgewicht je Grad“ wäre eine Umbenennung von C1, keine Herleitung; eine Begründung müsste erklären, warum M nur extremale Ladung sieht
  (offen; möglicher Anschluss: Spitze der Leiter = lichtartiger Rand, vgl. H471/H472 K = ⅔ ⇔ Kernprojektor).

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). S2 bleibt mit C1 (jetzt: „nur größte Ladung je Grad“) und C2.
