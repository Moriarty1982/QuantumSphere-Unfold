# Vorab-Notiz H560 (k829): Wörterbuch Wandkette ↔ Stelle, Wandlängen als Zeiten der Stelle

Stand 11.12.2026, vor der Rechnung. **Teil a nicht blind, Teile b und c blind.** Anlass: Entscheidung des Autors auf der Karte vom
11.12.2026 („Kette und Stelle verbinden“). Bezug: OP1, H543 (Bedingung T_U), H559, k797 W4, k776–k795, H283, H348.
Nummern H560, k829 gegen `main` und offene PRs geprüft (frei).

## Frage
H559: Am Deckel der Stelle steht u = (Δ/2)(j + i) mit Δ = sinh² 2η, eine Gleichung für η und ε. Die Wandkette hat u_eff = j + i in
Wandeinheiten (Spiegelstärke 1, H283/H348: der Wandsektor hat nur eine Länge). Setzt man beide gleich, dann ist die Spiegelstärke der
Wand in Einheiten der Stelle m = Δ/2 (in ω_T²), und jede Länge der Kette wird eine Zeit der Stelle. k797 W4 hatte festgehalten, dass
für die Bedingung (T_U) aus H543, γ_L·T_U ≡ τ₀ (mod 2π), genau dieser Posten fehlt („Umlauf-Dauer in ω_T-Einheiten“).
Frage: Wird (T_U) mit dem Wörterbuch zu einer geschlossenen Gleichung für η, und hat sie eine Lösung im m_W-Fenster?

## Vorwissen geprüft
- **H559 (k828):** Deckel ⇔ u² = 0; c1 (Δ/2 = 1 in ω_T²) gibt β = 0,5176, also sind Wandeinheit und ω_T nicht dieselbe Einheit.
- **k797 W4, H543:** T_U,req(m) = (τ₀ + 2πm)/γ_L; geprüft wurden nur Lesarten ohne Umrechnung (bester Abstand 0,1927 rad bei |τ₀|).
  **k798:** 2504 Perioden-Kandidaten des Bestands ohne Treffer. Eine Umrechnung Wandeinheit → ω_T über den Deckel gab es nicht.
- **k776/k777/k787:** Kräuselung und Monodromie sind Ad_d(θ) in der (j, k)-Ebene; Ad_d(π) bildet j auf −j ab.
- **k771:** die Stelle mit symmetrischer Kopplung (alle Energien positiv) hat die Kopplung auf der Nebendiagonale mit gleichem Vorzeichen.
- Längen der Kette in Wandeinheiten: Ganghöhe π (H283), Meridian 2π (r = 1, k784), Tiefe ½ ln 3 (H288), Ring L = 2π/β (H545),
  Blatt 2L (k781).
- Suche nach „Wandeinheit“ zusammen mit ω_T, T_H oder T_U unter `notes/research/`: kein Vorbefund für die Umrechnung.

## Aufbau
Allgemeine Zwei-Moden-Stelle: D = (S/2)·1 + (Δ/2)·j + ε_s·k + ε_a·i (ε_s symmetrische, ε_a antisymmetrische Kopplung; k771 hat
ε_a = 0, H74 hat ε_s = 0). Python (sympy, mpmath), Gegenprobe Wolfram.
- **Teil a (nicht blind, im Kopf hergeleitet).** u² = Δ²/4 + ε_s² − ε_a²; Wand ⇔ ε_a² = Δ²/4 + ε_s². Die Kräuselung Ad_d(θ) dreht
  (Δ/2, ε_s) und lässt ε_a fest; bei θ = π tauschen M- und T-Mode die Plätze (Blattwechsel der Kette = Tausch M ↔ T). Die Stelle mit
  ω_T = 1 fest ist unter der Drehung nicht abgeschlossen (S = Δ + 2 bleibt, die Frequenzen beider Moden ändern sich). Zu prüfen: exakt.
- **Teil b (blind).** Umrechnung: Wandlänge ℓ_w ↦ Zeit T = ℓ_w/√m mit m = Δ/2 (Lesart U2, zweite Ordnung) oder T = ℓ_w/m₁ mit
  m₁ = Δ/(4ω_w), ω_w² = S/2 (Lesart U1, Erzeuger erster Ordnung). Fünf Längen (π, 2π, ½ ln 3, 2π/β, 4π/β mit β = tanh η), zwei
  Umrechnungen, zwei Frequenzen (γ_L = cosh 2η wie in H543; ω_w, die Frequenz am Deckel): 20 Gleichungen
  F(η) = ω·T(η) − τ₀ ≡ 0 (mod 2π). Gesucht: Nullstellen mit β = tanh η im Fenster (0,54907; 0,54978). Für jede Gleichung wird die
  Zufallserwartung berichtet (Fensterbreite in F geteilt durch 2π).
- **Teil c (blind).** Dieselben 20 Größen an den Gitterpunkten der Kette β_k^s (k = 3, 4, 5, s = ±1): Abstand von F zu 2πℤ.
  Zeichnet eine Gleichung k = 4 mit s = +1 aus (Abstand dort kleiner als die Fensterbreite in F, an den anderen fünf Punkten nicht)?

## Kriterien und Urteilsregel
- **H560a:** Teil a gilt exakt.
- **H560b:** Mindestens eine der 20 Gleichungen hat eine Nullstelle im Fenster, **und** die Summe der Zufallserwartungen über alle 20
  ist höchstens 0,05, **und** die Länge und Umrechnung des Treffers ist die im Bestand ausgezeichnete (Ring oder Blatt, weil die
  Schließung der Kette am Ring steht).
- **trägt:** H560a und H560b. **trägt teilweise:** H560a und ein Treffer, der die Zusatzbedingungen von H560b nicht erfüllt (dann
  Fit-Status, kein Befund für η). **nur umbenannt:** H560a ohne Treffer; das Wörterbuch nennt dann nur ε um in „Wandeinheit in
  Einheiten von ω_T“. **widerlegt:** H560a gilt nicht.
Erwartung: nur umbenannt oder ein Zufallstreffer (20 Vergleiche). Weitere Längen, Umrechnungen oder Frequenzen werden nicht nachgeschoben.

## Frame und Versatz
Stelle in Einheiten ω_T = 1, ω_M/ω_T = cosh 2η (Abbildung M gegen T, Auslesefrequenz-Notiz); T-Mode negativer Energie gesetzt (H74).
Kette in Wandeinheiten, rahmenfrei. Neu und gesetzt ist die Gleichsetzung der zwei Spiegelstärken (Umrechnung der Einheit). β = tanh η.
Das Fenster ist Vergleich, keine Eingabe. Der Versatz ½ kommt nicht vor.

## Seed-Liste
Senken könnte der Test nur bei „trägt“ (η aus der Kette, S2/Z1). Erwartet: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Ressourcen
RAM frei 15 GB (Cloud-Container), Rechnung klein.
