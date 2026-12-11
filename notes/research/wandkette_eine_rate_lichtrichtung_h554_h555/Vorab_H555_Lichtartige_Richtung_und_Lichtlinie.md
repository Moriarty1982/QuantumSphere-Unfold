# Vorab-Notiz H555 (k824): Ist die Lichtlinie auf dem Ring eine lichtartige Richtung der Wand?

Stand 11.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass: Auftrag des Autors („weiter“, Kandidat B der Karte
vom 11.12.2026). Bezug: OP1, Wandkette, H552 (Nachtrag), H352, H354, k781. Nummern H555, k824 gegen `main` und offene PRs geprüft (frei).

## Frage
H552 notierte nachträglich: Im festen Rahmen hat der Erzeuger längs a∂_ρ + b∂_ℓ + c∂_m das Quadrat (a² − (bK + cK_perp)²/4)·1. Die
Richtungen a = ±(bK + cK_perp)/2 sind lichtartig. Der Bestand kennt auf dem Ring eine „Lichtlinie“, die (1,±1)-Kurve auf dem Schlauch
(H352, k781, k783). Ist die Lichtlinie eine solche lichtartige Richtung, oder zeichnet die lichtartige Richtung sonst eine geschlossene
Kurve aus, die k oder die Meridianrate festlegt?

## Vorwissen geprüft
- **H552 (k821):** Formel des Erzeugerquadrats, Nachtrag „ob eine solche Richtung im Bestand eine Rolle hat, ist nicht geprüft“.
- **H352 (k579):** Lichtlinie als (1,±1)-Kurve, Hopf-Schicht topologisch, Verdrehung w = 1 gewählt. **H354 (k582):** Drehregel auf der
  Bogenlänge der Linie gibt β = 0,6758, außerhalb des Fensters; der Treffer hängt an der Seele.
- **k781, k783:** Lichtlinie liftet als ein Kreis doppelter Länge, Halbverschiebung je Kopie. **k792:** die (1,1)-Kurve ist durch die
  Hintergrundphasen-Ausschlüsse gedeckt. **k793:** c = τ₀/2π irrational (cos τ₀ = −7/11).
- **k790, k795:** K_perp·r = z ∈ {1, 2}, r = 1; Ring: K·L = 2πk + τ₀.
- Suche nach „lichtartig“ zusammen mit „Lichtlinie“, „Meridian“ unter `notes/research/`: kein Vorbefund zur Frage.

## Aufbau (exakt in sympy, Gegenprobe Wolfram)
Wandalgebra wie k776/k821. θ = K_ρρ + Kℓ + K_perp m, ψ = d(θ)exp(ρu_eff)ψ₀.
- **Teil a.** Erzeugerquadrat Q(a, b, c) = a² − (bK + cK_perp)²/4 nachrechnen; auf der Wandfläche (a = 0) sind die lichtartigen
  Richtungen genau die Niveaulinien von θ.
- **Teil b.** Geschlossene Kurven (p, q) auf dem Schlauch (p Umläufe längs des Rings, q um den Schlauch), K = 2, k = 1 … 8,
  z ∈ {1, 2}: Gesamtdrehung Δθ = p(2πk + τ₀) + 2πqz. Lichtartig auf der Fläche ⇔ Δθ = 0. Lichtlinie = (1, ±1). Scan p ≤ 50, |q| ≤ 400:
  kleinstes |Δθ|.
- **Teil c.** Lichtartig mit Tiefenanteil: nötiger Tiefenhub je geschlossener Kurve Δρ = |Δθ|/2. Für k = 4, p ≤ 3, |q| ≤ 12, z ∈ {1, 2}:
  Vergleich mit den drei Längen des Bestands ½ ln 3 (Tiefe), 1 (Schlauchradius), ln 3. Schwelle relativ 10⁻³. Zahl der Vergleiche
  wird ausgegeben (Look-elsewhere).
- **Teil d (Bericht).** Ohne die Schließgleichung: Für welches β wäre die Lichtlinie (1, −1) lichtartig (K·2π/β = 2πz)?

## Entscheidungskriterien (fest)
- **H555a:** Die Lichtlinie (1, +1) oder (1, −1) ist am Ausgang (k = 4, z = 1 oder 2) lichtartig auf der Fläche (Δθ = 0 exakt).
- **H555b:** Irgendeine geschlossene Kurve (p, q) ist für genau ein k ≤ 8 lichtartig (dann wäre k ausgezeichnet).
- **H555c:** In Teil c trifft die Lichtlinie (p = 1, q = ±1) eine der drei Längen unter 10⁻³.
- **Urteil:** *trägt*, wenn a oder b gilt. *Trägt teilweise*, wenn nur c gilt (Zahlentreffer, braucht dann Zufallskontrolle).
  *Widerlegt* sonst.
- **Was nicht zählt:** Treffer anderer Kurven als der Lichtlinie in Teil c; β-Werte aus Teil d außerhalb des Fensters; nachträglich
  gewählte Längen.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind: Teil a (aus H552). Teil b: Δθ = 2π(p(k + c) + qz) kann für p ≠ 0 nicht null sein, weil c irrational ist (k793). Also
  ist keine geschlossene Kurve auf der Fläche lichtartig; a und b sind nicht erfüllt. Teil d: β = 2/z, also 2 oder 1.
- Blind: nur die Zahlen in Teil c (Überschlag: Δρ der Lichtlinie liegt bei mehreren Einheiten, kein Treffer erwartet).
- Erwartetes Urteil: widerlegt. Der Test wird trotzdem festgeschrieben, damit der Nachtrag aus H552 nicht offen bleibt.

## Seed-Liste
Kein Eintrag kann fallen; betroffen wären nur Restannahmen der Wandkette (k = 4, Meridianrate). Erwartet: Liste gleich.

## Frame und Versatz
Rahmenfreie Wandalgebra in Wandeinheiten, keine Frame-Abbildung, kein Vergleich mit Messwerten; das Fenster geht in kein Kriterium ein.

## Grenzen
Winkel linear in den drei Koordinaten (wie H552). Lichtlinie als (1, ±1)-Klasse mit Drehung längs der Seele gezählt (Wandkette),
nicht längs der Bogenlänge (H354).
