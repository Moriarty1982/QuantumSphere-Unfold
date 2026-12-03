# H396 · Gibt eine Feld-Bilinearform mehrerer Kerne die gleiche Kopplung der vier Moden (S₄) am W-Punkt? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „Mehrkern-Ablesung“ (nach H395). Hypothese, Kriterium und Urteil: starkes Modell.
Katalog, Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
- H394/H395: Der W-Punkt (ε = g, χ = √2 g, Spektrum {3g, −g, −g, −g}) ist Ω = g(J₄ − 1) auf vier Moden (A, B, e₀, e₈), also volle S₄-Gleichheit
  aller Paarkopplungen mit Diagonale 0. Die Richtung (Kern-45°) folgt in der Kern-Lesart aus J_B-Invarianz; offen sind die **Beträge** (alle Paare gleich)
  und die **Diagonale** (−g gegenüber Rang eins, vgl. H383: Ω + g = 4g|v⟩⟨v|).
- Erkundung HC-Viertelphase und Erkundung W-Vermittler (`../kern_hc_halb_h380/`, PR #626–#628): W braucht eine gemeinsame Mehrkern-Ablesung; der
  ganzzahlige Vierkern-Generator H = 3S₁₂ + 3S₁₃ − 3S₁₄ − S₂₃ − S₂₄ − S₃₄ hat den Kreuzblock M = {{3, −3}, {−1, −1}} (Rang 2); ein separabler Vermittler
  gibt Rang ≤ 1. Bilanz dort: Der Feldbestand (H270, H359, r28.1) liefert keine Mehrkern-Wechselwirkung.
- Für eine Kernobservable M: getrennte Ablesung K₊†MK₊ + K₋†MK₋, Interferenz K₊†MK₋ + K₋†MK₊ (Faktoren (1, sech 2h) auf {I, σ_y}, (sech 2h, 1) auf
  {C, σ_x}).
- H147/H148: neutraler Skalar mit gleicher Kopplung an die Kopien; Mischwinkel π/4 zwischen HS(0)-Einheit und Kopienrichtung gibt K = ⅔.

## Hypothese
Eine im Bestand angelegte Bilinearform über mehrere Kerne (Kopien) koppelt jede Mode gleich an jede andere, weil sie nur von der Summe der Felder abhängt:
B(Ψ) = |Σ_a ⟨u, Ψ_a⟩|² − Σ_a |⟨u, Ψ_a⟩|² (Austauschteil eines Gesamtfelds) gibt genau g(J_N − 1). Für N = 4 ist das der W-Punkt einschließlich der Diagonale 0,
ohne eigene Wahl der Beträge. Kandidaten:
- **B1 (Gesamtfeld/Summenkern):** Austauschteil der Bilinearform des Summenfelds Σ_a Ψ_a (Eigenanteil abgezogen) → J_N − 1.
- **B2 (neutraler Skalar H147):** Austausch eines Skalars mit gleicher Kopplung an alle Kopien → λ J_N (Rang eins, Diagonale λ statt 0).
- **B3 (Interferenzablesung):** K₊†MK₋ + K₋†MK₊ über Paare von Kernen bzw. Kopien, mit M ∈ {1, C, σ_x = J_B, σ_y}.
- **B4 (Vierkern-Generator der Erkundung):** H = 3S₁₂ + 3S₁₃ − 3S₁₄ − S₂₃ − S₂₄ − S₃₄ und allgemein Σ c_ij S_ij: Ist g(J₄ − 1) = Σ_{i<j} S_ij − … darunter,
  und wie verhält sich der W-Generator zum S₄-Punkt?
Zusätzlich die Frage nach N: Welche Modenzahl gibt der Bestand für die gemeinsame Ablesung (2 Paare = 4 Hilfskerne in der Erkundung; 3 Kopien; 4 Kopien in
H147)? Der W-Punkt verlangt N = 4.

## Vorwissen geprüft
`../kern_hc_halb_h380/Erkundung_HC_Viertelphase.md` (Abschnitte Feldbilinearformen, Tauschsumme, Bilanz), `../kern_hc_halb_h380/Erkundung_W_Vermittler.md`
(Rang-Argument, H147, r50/H120c), H379–H385, H393–H395 (Bilanz der W-Setzungen in `../psi_perp_kern_h395/Ergebnis_H395.md`), H147/H148
(`../generationszahl_h138/`), H270 (Kopien-Dirac-Operator), H359 (Tiefenausgänge), v4.9.0-r28.1 (Austauschmodell), `v5-research-layers.tex:2861, 2935, 3041`
(beide Lücken von W offen, Mehrkern-Operationen ohne Herkunft).

## Test
- **A (Katalog, blind):** Fundstellen im Bestand (sources/research, notes/research, analysis), die eine Bilinearform oder Wechselwirkung über mehrere Kerne/Kopien
  angeben (Summenfeld, Gesamtnorm, gemeinsamer Skalar, Austauschterm, Gram-Form über Kopien, H270-Kopplungen zwischen Kopien). Je Fundstelle: Datei:Zeile,
  Form, Modenzahl N, ob Matrix gegeben.
- **B (Rechnung, blind):** Für B1–B4 und jede in A gefundene Form: Matrix auf N Moden, Zerlegung a·J_N + b·1 + Rest, S₄- bzw. S_N-Symmetrie, Spektrum,
  Verhältnis b/a (W-Punkt: b/a = −1, N = 4). Für B4: Projektion von H auf den S₄-invarianten Teil, Rest; enthält H den W-Punkt als S₄-Anteil?
- **B2 (Diagonale):** Was im Bestand legt b fest (Eigenanteil abgezogen oder nicht)? Für B1 gegen B2 die Diagonale explizit.
- **C:** Tabelle Form × (im Bestand? | N | a, b | b/a = −1? | Zusatzwahl).

## Kriterium
- **trägt:** Eine im Bestand angegebene Mehrkern-Bilinearform gibt ohne neue Wahl auf vier Moden g(J₄ − 1) (gleiche Beträge, Diagonale 0) und N = 4 ist
  durch den Bestand festgelegt. Dann sind die Beträge und die Diagonale von W hergeleitet; offen bliebe nur Ψ_⊥ = Kern (H395) und Z2.
- **trägt teilweise:** Die S₄-Gleichheit der Beträge folgt aus einer Bestandsform, aber die Diagonale (b) oder N = 4 oder die Zuordnung der vier Moden zu
  (A, B, e₀, e₈) bleibt gesetzt.
- **widerlegt:** Keine Bestandsform gibt gleiche Paarkopplungen, oder der Bestand hat keine Mehrkern-Bilinearform (nur Symbole/Modelle).

## Seed-Liste
Könnte senken: keinen gezählten Eintrag direkt (W hat keinen; Z2 bleibt). Zahl in jedem Fall gleich.

## Werkzeuge
Katalog `k624_katalog.md`; Python `k624_test_h396.py` → `k624_out.txt`; Wolfram-Gegenprobe `k624b_gegenprobe.wl` → `k624b_out.txt`. Qiskit nur, falls die
Interferenzablesung B3 als Schaltung (Hadamard-Test) eine unabhängige Kontrolle verlangt; sonst nicht.
