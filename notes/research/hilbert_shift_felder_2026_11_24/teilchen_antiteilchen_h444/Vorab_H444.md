# Vorab H444 · Bindet ein Teilchen-Antiteilchen-Paar über den Chiralitätssprung, und bleibt das Leck in der Summe unsichtbar?

Datum 04.12.2026, vor der Rechnung festgeschrieben. Rechnung k674 (Python, Qiskit), Gegenprobe k674b (Wolfram). Anlass: Entscheidung des Autors auf der Karte nach H443
(„Teilchen-Antiteilchen-Paar“). Strang „Leck M ↔ T“ (H436, H438–H443).

## Frage
H443: Mit dem Chiralitätssprung (H = mX je Paar, E = −Y⊗σ, B = X⊗σ, Kopplung (κ/r)(X₁X₂ + Y₁Y₂)(σ₁·σ₂)) ist die Bindung zweiter Ordnung zweier Teilchen positiver Energie
abstoßend, anziehend nur im Paarzweig negativer Energie. Ist ein Teilchen-Antiteilchen-Paar der physikalische Fall, in dem die Bindung anziehend wird? Und ist dort das Leck des
Autors (Energie fließt von einem Partner zum anderen und zurück) in der Summe beider Felder unsichtbar?

## Hypothese
Im Mischsektor (ein Partner positive, einer negative Energie) sind die ungestörten Zustände |+−⟩ und |−+⟩ bei gleichen Massen entartet. Die Kopplung verbindet sie direkt
(Resonanz), die Aufspaltung ist erster Ordnung in κ/r, ein Zweig ist anziehend. Die Energie pendelt zwischen den Partnern; die Summe der Felder hält u fest.

## Zwei Lesarten (beide rechnen, nicht vorab wählen)
- **(A) Dirac-See:** Partner 2 im Zweig negativer Energie des Ein-Teilchen-Raums (Sektor |+−⟩, |−+⟩ aus H443).
- **(C) Ladungskonjugation:** Partner 2 = C-Bild eines Zustands positiver Energie (Energie +m); seine Bilineare nach C (Tensor-Bilinear ist C-ungerade). Sektor beider positiver Energie
  mit umgedrehtem Vorzeichen der Kopplung, dazu der Vernichtungskanal, soweit er im Zwei-Zustands-Modell darstellbar ist.

## Vorwissen geprüft
- H436 (Leck = Dualitätsdrehung, unsichtbar in u und E×B für ein Feld), H440 (Bindung −J²/(4Γ)), H441 (J = α/r, Lesart Punktquelle), H442 (chirale Drehung = Dualitätsdrehung;
  Bindung −J²/(2(Γ₁ + Γ₂))), H443 (Operatorform, Mischsektor E = −s·x ± √((m₁ − m₂)² + s²x²), Bindung bei positiver Energie abstoßend).
- H270 (D₋ nativ), H247 (Spinor), H245/H272 (Zweigvorzeichen), r51/r81 (Zeitumkehr vs. Tachyon-Abbildung nicht verwechseln: C ist hier Ladungskonjugation, keine der beiden).

## Rechnung
- **T1** Lesart A: Mischsektor exakt, gleiche und ungleiche Massen; Aufspaltung, anziehender Zweig, Abhängigkeit von s = σ₁·σ₂ (Singulett/Triplett), Ordnung in κ/r. Gesamtenergie
  des Zustands (2m-Bezug: Teilchen + Loch).
- **T2** Lesart C: C-Matrix (C = iγ²γ⁰ bzw. iγ² mit ψ*), Bilineare des C-Bilds gegen das Original (Vorzeichen); Zwei-Paar-Hamiltonian im Sektor beider positiver Energie; erste
  und zweite Ordnung; Vorzeichen der Bindung.
- **T3** Leck in der Summe: Zeitentwicklung des anziehenden Zustands bzw. eines Anfangszustands |+−⟩; Energie (u) je Partner und u der Summe E₁ + E₂, B₁ + B₂ am gemeinsamen Ort
  (Punktquellen übereinander) über t; Frequenz des Pendelns, E×B der Summe.
- **T4** Zahlen: Bindungsenergie bei r = r_J und Länge für e⁺e⁻, μ⁺μ⁻, τ⁺τ⁻; Vergleich (nur Form) mit dem Positronium-Bild (Coulomb −α/r, Hyperfein Singulett/Triplett).

## Kriterien
- **K1 (Lesart ohne Wahl):** A und C geben dasselbe Vorzeichen der Bindung, oder der Bestand (H270/H247) legt eine Lesart fest. Brauchen sie verschiedene Lesarten für das
  Ergebnis, ist K1 verfehlt.
- **K2 (anziehend):** Im physikalischen Paarzustand (Gesamtenergie positiv, Teilchen + Antiteilchen) gibt es einen anziehenden Zweig mit festem Vorzeichen, ohne freien Faktor.
- **K3 (Leck unsichtbar):** u der Summe beider Felder bleibt beim Pendeln konstant, während u je Partner schwankt (Energie fließt hin und zurück), oder E×B ist die einzige Größe, die
  pendelt.

## Urteil (festgelegt)
- **trägt:** K1, K2 und K3 erfüllt.
- **trägt teilweise:** K2 erfüllt, K1 oder K3 verfehlt.
- **widerlegt:** K2 verfehlt (keine anziehende Bindung im physikalischen Paarzustand).
- Nicht blind: Entartung von |+−⟩ und |−+⟩ bei gleichen Massen und die Mischsektor-Formel (aus H443). Blind: Lesart C, Vorzeichen nach C, Verhalten von u der Summe.

## Seed-Liste
Kein Eintrag kann sinken. Ziel: keine neue Setzung für den Strang (Lesart A/C nicht als Setzung übernehmen müssen). Ergebnis-Notiz nennt, ob die Zahl gleich bleibt.
