# H419 · Sind die Lage (S4 ⇔ SÂ) und das Vorzeichen von δ dasselbe Bit? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H419.md` (Commit f5b8cb6f, vor der Rechnung). Rechnung `k649_lage_delta_h419.py` → `k649_out.txt`
(Modell k525 unverändert importiert, Feldbild aus k648); Gegenprobe Wolfram symbolisch `k649b_gegenprobe.wl` → `k649b_out.txt`.

**Urteil: widerlegt** (nach Vorab-Regel; so vorab erwartet, also nicht blind). Lage und Vorzeichen von δ sind zwei getrennte Bits; das
Feldbild sieht nur ihr Produkt. **Seed-Liste: Zahl gleich** (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde
1. **Feldbild (T1, Kontrolle):** σ·λ = 2ℓ sin 6δ für δ ∈ {±π/12, ±π/4} an allen 1344 (N)- und 336 (G)-Fällen (Abweichung 0). Das Bild von
   L(n₃) hat Lage G, −δ und σ = +1 (wie H418). Im Feldbild ist L(n₃) also unsichtbar: σ ändert sich nicht.
2. **Mischungsmodell (T2):** Alle vier Welten haben dieselben Massen (geladen und Neutrinos). Die Mischung unterscheidet:
   | Welt | V1: sin²θ₁₂ / sin²θ₁₃ / sin²θ₂₃ / δ_CP | Gleich mit |
   |---|---|---|
   | W0 unsere (+δ, s = +1) | 0,30405 / 0,02180 / 0,49449 / 101,5° | konj(W3) |
   | W1 Bild von L(n₃) (−δ, s = +1) | 0,34434 / 0,01012 / 0,50399 / 288,0° | konj(W2) |
   | W2 (+δ, s = −1) | 0,34434 / 0,01012 / 0,50399 / 72,0° | konj(W1) |
   | W3 (−δ, s = −1) | 0,30405 / 0,02180 / 0,49449 / 258,5° | konj(W0) |
   Mit mitgespiegelter Störung (V2, a → −a) sind die Zahlen anders, die Struktur ist dieselbe. W1 weicht von W0 relativ um 0,5 bis 2 ab
   (θ₁₃ halbiert): **Das Bild von L(n₃) ist eine andere Welt.**
3. **Einordnung (T3):** (δ, s) ↦ (−δ, −s) ist exakt die komplexe Konjugation (U ↦ Ū, δ_CP ↦ −δ_CP; Wolfram symbolisch:
   C(ρ, −d) + P(s) = conj(C(ρ, d) + P(−s)), auch mit a → −a; die Brannen-Menge ist unter δ ↦ −δ gleich). Das ist der Wechsel von i, den S6
   über die positive Frequenz festlegt (H404); für die Lage gibt es keine solche Festlegung.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** Konjugations-Identität; im Modell gibt es zu jeder Welt genau einen konjugierten Partner (8 Klassen aus 16 Fällen).
- **Gesetzt geblieben:** S4 (Lage ⇔ SÂ) und das Vorzeichen der Bäume in S3; das globale Vorzeichen von δ ist mit i verbunden und über S6
  festgelegt.
- **Nicht blind:** Ergebnis vorab aus der Papierrechnung erwartet. Blind waren die Zahlenwerte von W1/W2 und die Variante V2.
- **Nachträglich:** Der Operator L(n₃) aus H418 ist im Feldbild eine Symmetrie der Prüfgleichung (σ bleibt), im Mischungsmodell aber
  keine. Das Feldbild ist für diese Frage zu grob, es kennt nur das Produkt ℓ·sign(sin 6δ).

## Antwort auf Marcs Frage
Nein, es ist nicht dasselbe Bit. Die vierte Richtung verbindet zwar Lage und Vorzeichen von δ, aber die Welt auf der anderen Seite hat
andere Mischungswinkel (θ₁₃ etwa halb so groß). Physikalisch gleich ist nur der gemeinsame Wechsel von Lage-Bit **und** δ, und das ist die
schon bekannte Spiegelung (komplexe Konjugation, festgelegt durch die positive Frequenz).

## Seed-Liste
Zahl gleich. Kein Eintrag fällt weg.

## Weggabel für Marc
1. Strang „vierte Richtung / Lage“ anhalten (Empfehlung): H295, H298, H300, H418 und H419 geben der Lage nur Orte, keinen Grund.
2. Maß über die Landschaft aus H417 suchen (offen seit H417).
