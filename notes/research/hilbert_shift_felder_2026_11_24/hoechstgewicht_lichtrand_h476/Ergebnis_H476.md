# Ergebnis H476 · Höchstgewicht je Grad als lichtartiger Rand der Ebene (1, J)

Datum 05.12.2026. Vorab `Vorab_H476.md` (Commit c981904, vor der Rechnung). Rechnung `k706_lichtrand_h476.py` → `k706_out.txt` (Python, sympy/numpy),
Gegenprobe `k706b_gegenprobe.wl` → `k706b_out.txt` (Wolfram, exakt n = 4, Dimensionsformeln n = 8). Modell: Opus.

## Urteil: widerlegt
K1 erfüllt (teils nicht blind), K2 verletzt (keine Bestandsregel schließt die Richtungsseite ohne Zirkel aus), K3 nur als neue Zuordnung.

## Abweichung von der Vorab-Notiz (offen gesagt)
Die Vorab-Notiz wollte J als Ableitung D_J f = ∇f·(Jx) auf H_k wirken lassen. D_J lässt H_k nicht invariant (J ist symmetrisch, keine Drehung; D_J
vertauscht nicht mit dem Laplace-Operator). Ersetzt durch die zugehörige invariante Zerlegung H_k = ⊕ H_a(Kern) ⊗ H_b(Richtungen) · ρ-Faktor
(Casimire von O(2) × O(n−2)), J-Grad λ = a − b, Spur k. Auf den Rändern λ = ±k stimmt das mit der Vorab-Fassung überein (reine Monome).

## Befunde
1. **K1 erfüllt.** Der Rand λ = +k ist für alle geprüften k (n = 4: k ≤ 5, n = 8: k ≤ 3) genau der Kern-Raum (dim 2) und genau der Raum größter
   Ladung |q| = 3k/2. Nicht blind für die Kernseite (nur Kernfaktoren).
2. **Ladung ist linear im J-Grad.** Größte Ladung je Komponente (a, b): |q| = (3a + b)/2 = k + λ/2, exakt (Python und Wolfram), weil G = −L(e)(½ + J)
   auf dem Kern 3/2 und auf den Richtungen ½ trägt. „Größte Ladung je Grad“ ist damit „größter J-Grad“: eine einseitige Bedingung.
3. **Lichtartig ist zweiseitig.** N = k² − λ² = 0 bei λ = +k (Kern) und λ = −k (Richtungsrand). Die Koide-Form K(k, λ) = ⅔ − N/(3k²) ist symmetrisch
   in λ und gibt auf beiden Seiten ⅔.
4. **K2 verletzt.** Ausschluss der Richtungsseite λ = −k:
   - (a) Kernprojektor (1 + J)/2 statt (1 − J)/2: beide sind lichtartig, Koide (K = ⅔) wählt nicht; die Wahl von (1 + J)/2 ist „Kern“ selbst.
   - (b) Gewicht konstant 2: n = 8 schließt aus (Richtungsrand 6, 20, 50, 105), n = 4 nicht (2, 2, 2, …). Zudem zirkulär: H474 leitet die 2 aus der
     Kern-Dimension 2 her; die 2 jetzt zur Wahl des Kerns zu nutzen, dreht dieselbe Aussage um.
   - (c) S6 / Vorzeichen der Ladung: die Richtungsseite hat ebenfalls positive und negative Frequenzen (|q| = k/2), S6 wählt nur das Vorzeichen.
   - (d) J_B: J_B J J_B⁻¹ = +J, J_B bildet jede Seite auf sich ab; trennt nicht.
5. **K3 nur Lesart.** K(k, λ) ist die Koide-Formel aus H471, angewandt auf die Koordinaten (Spur, J-Anteil) einer Mode; diese Zuordnung steht nicht im
   Bestand (Koide wirkt auf den √m-Vektor, nicht auf Moden).

## Hergeleitet / gesetzt / nachträglich
- Hergeleitet: Höchstgewicht je Grad ⇔ λ = +k ⇔ alle Faktoren im Kernprojektor (1 + J)/2; Ladung = k + λ/2.
- Gesetzt bleibt C1, jetzt gleichwertig in drei Formen: „größte G-Ladung je Grad“ = „größter J-Grad“ = „lichtartiger Rand auf der Seite (1 + J)/2“.
  Die Lichtbedingung von Z2 liefert nur den zweiseitigen Rand; die Seite bleibt die eigentliche Setzung.
- Nachträglich: In n ≥ 8 (Bestand) würde „Lichtrand + Gewicht für alle Spins gleich“ die Kernseite wählen; das ist mit H474 zirkulär und gilt in n = 4
  nicht. Ein nicht zirkulärer Grund für die Seite müsste erklären, warum M den Projektor (1 + J)/2 sieht (vgl. Spannung H471: m_W will w = 0 bei M).

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). S2 bleibt mit C1 (Seite (1 + J)/2 des Lichtrands) und C2.
